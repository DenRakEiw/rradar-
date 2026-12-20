from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
from email.utils import parsedate_to_datetime
import re
import threading
import time
from typing import Any
import xml.etree.ElementTree as ET

import httpx
import yfinance as yf

from rradar.config import SETTINGS, get_display_symbol
from rradar.models import NewsHeadline

_META_LOCK = threading.Lock()
_NEWS_CACHE: dict[str, tuple[float, str | None, int | None, list[NewsHeadline]]] = {}
_RSS_CACHE: dict[str, tuple[float, list[dict[str, Any]]]] = {}

_CLEAN_CORP_RE = re.compile(
    r"\b(inc\.?|corp\.?|corporation|ltd\.?|limited|plc|n\.?v\.?|s\.?e\.?|ag|a\.?g\.?|co\.?|company|holdings?|group|adr|gdr|\(c\)|\(a\)|class [abc])\b",
    re.IGNORECASE,
)


def classify_headline_tag(title: str) -> str:
    t = title.lower()
    if any(w in t for w in ("earnings", "quartalszahlen", "zahlen", "umsatz", "gewinn", "eps", "guidance", "prognose", "bilanz", "q1", "q2", "q3", "q4")):
        return "EARNINGS"
    if any(w in t for w in ("dividend", "dividende", "ausschüttung", "buyback", "aktienrückkauf")):
        return "DIVIDEND"
    if any(w in t for w in ("upgrade", "downgrade", "kursziel", "price target", "analyst", "rating", "kaufempfehlung", "overweight", "outperform")):
        return "ANALYST"
    if any(w in t for w in ("ai ", " ki ", "ki-", "robot", "chip", "gpu", "cloud", "launch", "deal", "partnership", "auftrag", "milliarden")):
        return "CATALYST"
    if any(w in t for w in ("lawsuit", "klage", "zoll", "tariff", "strafe", "warnung", "absturz", "crash", "probe", "antitrust", "kartell", "risiko")):
        return "RISK"
    return "NEWS"


def _clean_company_query(symbol: str, company_name: str = "") -> str:
    disp = get_display_symbol(symbol)
    base = company_name.strip() or disp
    base = _CLEAN_CORP_RE.sub("", base)
    base = re.sub(r"\s+", " ", base).strip(" -.,()")
    if len(base) < 2:
        base = disp
    return base


def fetch_google_news_rss(
    symbol: str,
    company_name: str = "",
    lang: str = "de",
    max_items: int = 4,
) -> list[dict[str, Any]]:
    """
    Scrape public Google News RSS XML feed (zero API key required, supports DE & EN press:
    Handelsblatt, Finanzen.net, FAZ, Der Aktionär, Reuters, Yahoo Finance, etc.).
    """
    clean_lang = "de" if lang.lower().startswith("de") else "en"
    cache_key = f"{symbol.upper()}:{clean_lang}:{max_items}"
    now = time.time()

    with _META_LOCK:
        cached = _RSS_CACHE.get(cache_key)
        if cached and (now - cached[0]) < max(300, SETTINGS.cache_ttl_seconds):
            return list(cached[1])

    q_name = _clean_company_query(symbol, company_name)
    if clean_lang == "de":
        query = f'"{q_name}" Aktie' if len(q_name) <= 22 else f"{q_name} Aktie"
        params = {"q": query, "hl": "de", "gl": "DE", "ceid": "DE:de"}
    else:
        query = f'"{q_name}" stock' if len(q_name) <= 22 else f"{q_name} stock"
        params = {"q": query, "hl": "en-US", "gl": "US", "ceid": "US:en"}

    results: list[dict[str, Any]] = []
    try:
        resp = httpx.get(
            "https://news.google.com/rss/search",
            params=params,
            timeout=4.5,
            follow_redirects=True,
            headers={"User-Agent": "Mozilla/5.0 (compatible; rradar/1.1; +https://github.com/DenRakEiw/rradar-)"},
        )
        if resp.status_code == 200 and resp.text:
            root = ET.fromstring(resp.text)
            for item in root.findall(".//item")[:max_items]:
                raw_title = (item.findtext("title") or "").strip()
                if not raw_title:
                    continue
                source_el = item.find("source")
                publisher = (source_el.text.strip() if source_el is not None and source_el.text else "").strip()
                title = raw_title
                if " - " in raw_title:
                    head, tail = raw_title.rsplit(" - ", 1)
                    if not publisher:
                        publisher = tail.strip()
                    if head.strip():
                        title = head.strip()
                link = (item.findtext("link") or "").strip()
                raw_pub = (item.findtext("pubDate") or "").strip()
                iso_pub = ""
                sort_ts = 0.0
                if raw_pub:
                    try:
                        dt = parsedate_to_datetime(raw_pub)
                        if dt.tzinfo is None:
                            dt = dt.replace(tzinfo=timezone.utc)
                        dt_utc = dt.astimezone(timezone.utc)
                        iso_pub = dt_utc.strftime("%Y-%m-%d %H:%M UTC")
                        sort_ts = dt_utc.timestamp()
                    except Exception:
                        iso_pub = raw_pub[:22]

                results.append(
                    {
                        "title": title,
                        "publisher": publisher or ("Google News DE" if clean_lang == "de" else "Google News"),
                        "link": link,
                        "published_at": iso_pub,
                        "sort_ts": sort_ts,
                        "source_engine": f"Google News RSS ({clean_lang.upper()})",
                        "lang": clean_lang,
                        "tag": classify_headline_tag(title),
                    }
                )
    except Exception:
        pass

    with _META_LOCK:
        _RSS_CACHE[cache_key] = (now, list(results))

    return results


def fetch_earnings_and_news(
    symbol: str,
) -> tuple[str | None, int | None, list[NewsHeadline]]:
    """Return (earnings_date_iso, days_to_earnings, headlines) using yfinance + Google News RSS fallback + optional Finnhub."""
    clean_sym = symbol.strip().upper()
    now = time.time()

    with _META_LOCK:
        cached = _NEWS_CACHE.get(clean_sym)
        if cached and (now - cached[0]) < SETTINGS.cache_ttl_seconds:
            return cached[1], cached[2], list(cached[3])

    earnings_iso: str | None = None
    days_to_earnings: int | None = None
    headlines: list[NewsHeadline] = []

    ticker = yf.Ticker(clean_sym)
    today = datetime.now(timezone.utc).date()

    # 1. Earnings date lookup
    try:
        cal = ticker.calendar
        candidates: list[date] = []
        if isinstance(cal, dict):
            raw_dates = cal.get("Earnings Date") or cal.get("earningsDate") or []
            if not isinstance(raw_dates, (list, tuple)):
                raw_dates = [raw_dates]
            for d in raw_dates:
                if isinstance(d, datetime):
                    candidates.append(d.date())
                elif isinstance(d, date):
                    candidates.append(d)
        elif hasattr(cal, "to_dict"):
            cal_dict = cal.to_dict()
            for val in cal_dict.values():
                if isinstance(val, dict):
                    for v in val.values():
                        if isinstance(v, datetime):
                            candidates.append(v.date())
                        elif isinstance(v, date):
                            candidates.append(v)
        future_dates = sorted([d for d in candidates if d >= today])
        if future_dates:
            nxt = future_dates[0]
            earnings_iso = nxt.isoformat()
            days_to_earnings = (nxt - today).days
    except Exception:
        pass

    # 2. Headlines via yfinance
    try:
        raw_news = ticker.news or []
        for item in raw_news[:6]:
            content: dict[str, Any] = (
                item.get("content", {}) if isinstance(item, dict) else {}
            )
            title = item.get("title") or content.get("title") or ""
            if not title:
                continue
            publisher = (
                item.get("publisher")
                or (content.get("provider") or {}).get("displayName")
                or "Yahoo Finance"
            )
            link = (
                item.get("link")
                or (content.get("canonicalUrl") or {}).get("url")
                or ""
            )
            pub_time = ""
            ts = item.get("providerPublishTime")
            if isinstance(ts, (int, float)):
                pub_time = datetime.fromtimestamp(ts, tz=timezone.utc).strftime(
                    "%Y-%m-%d %H:%M UTC"
                )
            elif content.get("pubDate"):
                pub_time = str(content["pubDate"])[:16].replace("T", " ") + " UTC"

            headlines.append(
                NewsHeadline(
                    title=str(title),
                    publisher=str(publisher),
                    link=str(link),
                    published_at=pub_time,
                )
            )
    except Exception:
        pass

    # 3. Optional Finnhub enrichment for US symbols if key is configured
    if SETTINGS.finnhub_api_key and "." not in clean_sym and len(headlines) < 3:
        try:
            from_str = date.fromordinal(today.toordinal() - 7).isoformat()
            to_str = today.isoformat()
            resp = httpx.get(
                "https://finnhub.io/api/v1/company-news",
                params={
                    "symbol": clean_sym,
                    "from": from_str,
                    "to": to_str,
                    "token": SETTINGS.finnhub_api_key,
                },
                timeout=4.0,
            )
            if resp.status_code == 200:
                for row in resp.json()[:5]:
                    if row.get("headline"):
                        headlines.append(
                            NewsHeadline(
                                title=row["headline"],
                                publisher=row.get("source", "Finnhub"),
                                link=row.get("url", ""),
                                published_at=datetime.fromtimestamp(
                                    row.get("datetime", 0), tz=timezone.utc
                                ).strftime("%Y-%m-%d"),
                            )
                        )
        except Exception:
            pass

    # 4. Fallback / enrichment via Google News RSS when Yahoo returns 0 headlines (common on some EU/HK tickers)
    if len(headlines) < 2:
        rss_items = fetch_google_news_rss(clean_sym, "", lang="de", max_items=4)
        seen_t = {h.title.lower()[:45] for h in headlines}
        for ri in rss_items:
            if ri["title"].lower()[:45] not in seen_t:
                seen_t.add(ri["title"].lower()[:45])
                headlines.append(
                    NewsHeadline(
                        title=ri["title"],
                        publisher=ri["publisher"],
                        link=ri["link"],
                        published_at=ri["published_at"],
                    )
                )

    with _META_LOCK:
        _NEWS_CACHE[clean_sym] = (now, earnings_iso, days_to_earnings, list(headlines))

    return earnings_iso, days_to_earnings, headlines


def fetch_portfolio_news_feed(
    targets: list[dict[str, Any]],
    lang: str = "both",
    per_ticker: int = 3,
) -> dict[str, Any]:
    """
    Parallel multi-source Depot News scraper across holdings / wishlist:
    - Google News RSS (DE: Handelsblatt, Finanzen.net, FAZ, Der Aktionär, dpa-AFX)
    - Yahoo Finance Ticker News JSON + Earnings Calendar (Global / US / Reuters)
    - Optional Finnhub API (if FINNHUB_API_KEY configured)
    """
    clean_targets = [t for t in targets if t.get("symbol") and t.get("symbol") != "FTCHQ"][:25]
    per_t = max(1, min(int(per_ticker or 3), 8))
    mode = lang.lower().strip()

    def _fetch_one(t_info: dict[str, Any]) -> tuple[dict[str, Any] | None, list[dict[str, Any]]]:
        sym = str(t_info["symbol"]).strip().upper()
        cname = str(t_info.get("name") or get_display_symbol(sym))
        disp = str(t_info.get("display_symbol") or get_display_symbol(sym))
        items: list[dict[str, Any]] = []
        earn_entry: dict[str, Any] | None = None

        # A) Google News RSS DE (excellent for DAX, Xetra, Trade Republic & big US/China names in German)
        if mode in ("de", "both", "all"):
            rss_de = fetch_google_news_rss(sym, cname, lang="de", max_items=per_t)
            items.extend(rss_de)

        # B) Yahoo Finance + Earnings Calendar (+ English Google RSS fallback if needed)
        earn_iso, earn_days, yf_heads = fetch_earnings_and_news(sym)
        if earn_iso and earn_days is not None and 0 <= earn_days <= 60:
            earn_entry = {
                "symbol": sym,
                "display_symbol": disp,
                "name": cname,
                "earnings_date": earn_iso,
                "days_to_earnings": earn_days,
                "weight_pct": t_info.get("weight_pct", 0.0),
            }

        if mode in ("en", "both", "all") or not items:
            for h in yf_heads[:per_t]:
                sort_ts = 0.0
                if h.published_at:
                    try:
                        dt = datetime.strptime(h.published_at[:16], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
                        sort_ts = dt.timestamp()
                    except Exception:
                        sort_ts = 0.0
                items.append(
                    {
                        "title": h.title,
                        "publisher": h.publisher or "Yahoo Finance",
                        "link": h.link,
                        "published_at": h.published_at,
                        "sort_ts": sort_ts,
                        "source_engine": "Yahoo Finance",
                        "lang": "en",
                        "tag": classify_headline_tag(h.title),
                    }
                )

        # Deduplicate per ticker & enrich with portfolio context
        deduped: list[dict[str, Any]] = []
        seen_keys: set[str] = set()
        items.sort(key=lambda x: float(x.get("sort_ts") or 0.0), reverse=True)
        for it in items:
            norm = re.sub(r"[^a-z0-9äöüß]", "", it["title"].lower())[:42]
            if not norm or norm in seen_keys:
                continue
            seen_keys.add(norm)
            deduped.append(
                {
                    "symbol": sym,
                    "display_symbol": disp,
                    "name": cname,
                    "weight_pct": round(float(t_info.get("weight_pct") or 0.0), 2),
                    "market_value_eur": round(float(t_info.get("market_value_eur") or 0.0), 2),
                    "day_change_pct": round(float(t_info.get("day_change_pct") or 0.0), 2),
                    "pnl_pct": round(float(t_info.get("pnl_pct") or 0.0), 2),
                    "plan_action": str(t_info.get("plan_action") or "HOLD"),
                    "plan_notes": str(t_info.get("plan_notes") or ""),
                    "title": it["title"],
                    "publisher": it["publisher"],
                    "link": it["link"],
                    "published_at": it["published_at"],
                    "sort_ts": float(it.get("sort_ts") or 0.0),
                    "source_engine": it["source_engine"],
                    "tag": it["tag"],
                }
            )
            if len(deduped) >= per_t:
                break

        return earn_entry, deduped

    all_articles: list[dict[str, Any]] = []
    upcoming_earnings: list[dict[str, Any]] = []

    if clean_targets:
        with ThreadPoolExecutor(max_workers=8) as pool:
            for earn_e, arts in pool.map(_fetch_one, clean_targets):
                if earn_e:
                    upcoming_earnings.append(earn_e)
                all_articles.extend(arts)

    # Global deduplication & chronological sort
    global_seen: set[str] = set()
    unique_articles: list[dict[str, Any]] = []
    all_articles.sort(key=lambda x: (float(x.get("sort_ts") or 0.0), float(x.get("weight_pct") or 0.0)), reverse=True)
    for art in all_articles:
        key = f"{art['symbol']}:{re.sub(r'[^a-z0-9äöüß]', '', art['title'].lower())[:45]}"
        if key in global_seen:
            continue
        global_seen.add(key)
        unique_articles.append(art)

    upcoming_earnings.sort(key=lambda e: int(e["days_to_earnings"]))

    return {
        "tickers_scanned": len(clean_targets),
        "articles_count": len(unique_articles),
        "sources_used": ["Google News RSS (DE/EN)", "Yahoo Finance API"] + (["Finnhub API"] if SETTINGS.finnhub_api_key else []),
        "upcoming_earnings": upcoming_earnings,
        "articles": unique_articles,
    }
