from __future__ import annotations

from datetime import date, datetime, timezone
import threading
import time
from typing import Any

import httpx
import yfinance as yf

from rradar.config import SETTINGS
from rradar.models import NewsHeadline

_META_LOCK = threading.Lock()
_NEWS_CACHE: dict[str, tuple[float, str | None, int | None, list[NewsHeadline]]] = {}


def fetch_earnings_and_news(
    symbol: str,
) -> tuple[str | None, int | None, list[NewsHeadline]]:
    """Return (earnings_date_iso, days_to_earnings, headlines) using yfinance + optional Finnhub."""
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
            title = (
                item.get("title")
                or content.get("title")
                or ""
            )
            if not title:
                continue
            publisher = (
                item.get("publisher")
                or (content.get("provider") or {}).get("displayName")
                or ""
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
                pub_time = str(content["pubDate"])[:16].replace("T", " ")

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

    with _META_LOCK:
        _NEWS_CACHE[clean_sym] = (now, earnings_iso, days_to_earnings, list(headlines))

    return earnings_iso, days_to_earnings, headlines
