from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from typing import Any

import httpx

from rradar.config import SETTINGS, WATCHLIST_PRESETS, get_display_symbol
from rradar.models import CurrencyMode, StrategyMode
from rradar.portfolio import build_portfolio_overview
from rradar.providers.news_earnings import fetch_google_news_rss

# Curated liquid universe across US Tech, Semis, Robotics, Moats, DAX & Europe for external opportunity discovery
AGENT_DISCOVERY_PRESETS: dict[str, list[str]] = {
    "all_leaders": [
        "AAPL", "NVDA", "MSFT", "GOOGL", "AMZN", "META", "TSM", "AVGO", "ASML.AS", "AMD",
        "ISRG", "SYM", "9880.HK", "ABBN.SW", "PLTR", "CRWD", "PANW", "ANET", "VRT", "ETN",
        "BRK-B", "V", "MA", "COST", "SPGI", "LLY", "NVO", "SAP.DE", "SIE.DE", "MUV2.DE",
        "RHM.DE", "MC.PA", "VVSM.DE", "2B76.DE", "ANT", "RKLB",
    ],
    "ai_semis_robotics": [
        "NVDA", "TSM", "AVGO", "ASML.AS", "AMD", "AMAT", "LRCX", "KLAC", "MU", "ANET",
        "PLTR", "CRWD", "PANW", "SNOW", "VRT", "ETN", "ISRG", "SYM", "9880.HK", "ABBN.SW",
        "ROK", "TER", "SERV", "ANT", "VVSM.DE", "2B76.DE",
    ],
    "moats_dax_europe": [
        "BRK-B", "V", "MA", "COST", "SPGI", "MCO", "BKNG", "LIN", "JPM", "LLY",
        "SAP.DE", "SIE.DE", "ALV.DE", "MUV2.DE", "DTE.DE", "RHM.DE", "IFX.DE",
        "ASML.AS", "MC.PA", "SU.PA", "AIR.PA", "RACE.MI", "INVE-B.ST", "BN",
    ],
}


def run_radar_agent_scan(
    universe: str = "all_leaders",
    strategy: StrategyMode = "position",
    alert_threshold_pct: float = 4.5,
    min_rr: float = 2.0,
    max_opportunities: int = 10,
    db_path: Any = None,
) -> dict[str, Any]:
    """
    Autonomous / On-Demand Portfolio Zone Guardian & Opportunity Discovery Agent:
    1) Checks all local Depot holdings' Sell/Rebuy steps, Buy-Wishlist targets, and Execution Schedule alarms
       to notify the user WHICH limit orders to place in Trade Republic right now (solving TR's 100% cash block!).
    2) Scans external market leaders for high-CRV Buy Zones not yet in the user's Depot or Wishlist.
    3) Pulls fresh news headlines for the hottest actionable triggers & builds an executive briefing.
    """
    from rradar.api.routes import build_ticker_analysis

    ov = build_portfolio_overview(db_path=db_path)
    holdings = ov.get("holdings") or []
    wishlist = ov.get("wishlist") or []
    schedule = ov.get("schedule") or []
    cash_eur = float(ov.get("cash_eur") or 0.0)

    # Calculate Cash vs. Blocked TR Order Cash
    blocked_buy_cash = 0.0
    for s in schedule:
        if s.get("status") == "ORDER_ACTIVE" and s.get("order_type") in ("BUY", "LIMIT_BUY"):
            blocked_buy_cash += float(s.get("est_total_eur") or 0.0)
    for h in holdings:
        for st in h.get("plan_steps") or []:
            if st.get("order_placed") and st.get("side") == "BUY":
                blocked_buy_cash += float(st.get("est_value_eur") or 0.0)

    free_unblocked_cash = round(max(0.0, cash_eur - blocked_buy_cash), 2)

    # 1. COLLECT ZONE ALERTS ACROSS HOLDINGS, WISHLIST & SCHEDULE
    alerts: list[dict[str, Any]] = []
    seen_alert_keys: set[str] = set()

    # A) Per-Holding Planned Sell / Rebuy / Stop Steps
    for h in holdings:
        cur_p = float(h.get("current_price_eur") or 0.0)
        if cur_p <= 0 or h.get("ticker") == "FTCHQ":
            continue
        for st in h.get("plan_steps") or []:
            dist = float(st.get("distance_pct") or 0.0)
            trig = bool(st.get("triggered"))
            placed = bool(st.get("order_placed"))
            if trig or abs(dist) <= alert_threshold_pct:
                urgency = "ACTION_NOW" if (trig or abs(dist) <= 1.5) else "APPROACHING"
                key = f"{h['ticker']}:{st['side']}:{round(float(st['target_price_eur']), 1)}"
                if key in seen_alert_keys:
                    continue
                seen_alert_keys.add(key)
                alerts.append(
                    {
                        "source": "DEPOT_STEP",
                        "urgency": urgency,
                        "symbol": h["ticker"],
                        "display_symbol": h.get("display_symbol") or h["ticker"],
                        "name": h["name"],
                        "isin": h["isin"],
                        "side": st["side"],
                        "shares": st["shares"],
                        "current_price_eur": cur_p,
                        "target_price_eur": st["target_price_eur"],
                        "distance_pct": dist,
                        "est_value_eur": st["est_value_eur"],
                        "est_pnl_eur": st.get("est_pnl_eur", 0.0),
                        "order_placed": placed,
                        "schedule_id": None,
                        "wave": h.get("plan_notes") or "",
                        "note": st.get("note") or h.get("plan_notes") or "",
                        "tr_instruction": (
                            "Limit-Order ist bereits in TR aktiv ✓"
                            if placed
                            else (
                                f"JETZT Verkaufs-Order ({st['shares']}× @ {st['target_price_eur']:.2f} €) in TR einstellen! (Blockiert 0 € Cash)"
                                if st["side"] == "SELL"
                                else f"JETZT Kauf-Limit ({st['shares']}× @ {st['target_price_eur']:.2f} € = {st['est_value_eur']:.0f} €) in TR scharfschalten!"
                            )
                        ),
                    }
                )

    # B) Buy-Wishlist Alerts (New Entries, Core Top-Ups & Speculative Slots)
    for w in wishlist:
        cur_p = float(w.get("current_price_eur") or 0.0)
        lim1 = float(w.get("limit1_eur") or 0.0)
        if cur_p <= 0 or lim1 <= 0:
            continue
        dist_z1 = float(w.get("distance_to_z1_pct") or 0.0)
        dist_lim = float(w.get("distance_to_limit1_pct") or 0.0)
        z_stat = w.get("z1_status")
        if z_stat in ("IN_ZONE", "NEAR") or abs(dist_z1) <= alert_threshold_pct or abs(dist_lim) <= alert_threshold_pct:
            key = f"{w['symbol']}:BUY:{round(lim1, 1)}"
            if key in seen_alert_keys:
                continue
            seen_alert_keys.add(key)
            urgency = "ACTION_NOW" if (z_stat == "IN_ZONE" or abs(dist_lim) <= 1.8) else "APPROACHING"
            sh_est = w.get("est_shares_z1") or round(float(w.get("target_budget_eur") or 0.0) / max(lim1, 0.01), 2)
            # Check if matching schedule item exists so user can 1-click mark ORDER_ACTIVE
            match_sched = next(
                (s for s in schedule if s["symbol"].upper() == w["symbol"].upper() and "BUY" in s["order_type"] and s["status"] != "DONE"),
                None,
            )
            placed = bool(match_sched and match_sched.get("status") == "ORDER_ACTIVE")
            alerts.append(
                {
                    "source": f"WISHLIST_{w['intent']}",
                    "urgency": urgency,
                    "symbol": w["symbol"],
                    "display_symbol": w.get("display_symbol") or w["symbol"],
                    "name": w["name"],
                    "isin": "",
                    "side": "BUY",
                    "shares": sh_est,
                    "current_price_eur": cur_p,
                    "target_price_eur": lim1,
                    "distance_pct": dist_lim,
                    "est_value_eur": float(w.get("target_budget_eur") or 0.0),
                    "est_pnl_eur": 0.0,
                    "order_placed": placed,
                    "schedule_id": match_sched["id"] if match_sched else None,
                    "wave": w.get("theme") or w["intent"],
                    "note": w.get("notes") or f"Kaufzone 1: {w['zone1_low_eur']:.2f}–{w['zone1_high_eur']:.2f} €",
                    "tr_instruction": (
                        "Kauf-Order bereits in TR aktiv ✓"
                        if placed
                        else f"Zielzone erreicht/nah! Jetzt Limit-Buy @ {lim1:.2f} € (~{w.get('target_budget_eur', 0):.0f} € Cash-Reservierung) in TR einstellen."
                    ),
                }
            )

    # Sort alerts: unplaced ACTION_NOW first, then APPROACHING, by tightest absolute distance %
    alerts.sort(
        key=lambda a: (
            1 if a["order_placed"] else 0,
            0 if a["urgency"] == "ACTION_NOW" else 1,
            abs(float(a["distance_pct"])),
        )
    )

    # 2. EXTERNAL MARKET OPPORTUNITY DISCOVERY (Stocks NOT yet in Depot or Wishlist!)
    owned_or_watched = {h["ticker"].upper() for h in holdings} | {w["symbol"].upper() for w in wishlist}
    raw_pool = AGENT_DISCOVERY_PRESETS.get(universe) or AGENT_DISCOVERY_PRESETS["all_leaders"]
    # Also supplement from presets if universe matches a WATCHLIST_PRESETS key
    if universe in WATCHLIST_PRESETS:
        from rradar.config import resolve_symbol_alias
        raw_pool = [resolve_symbol_alias(s) for s in WATCHLIST_PRESETS[universe]["symbols"]]

    candidate_syms = []
    seen_c = set()
    for s in raw_pool:
        up = s.strip().upper()
        if up and up not in owned_or_watched and up not in seen_c and not up.startswith("^"):
            seen_c.add(up)
            candidate_syms.append(up)
    candidate_syms = candidate_syms[:26]

    def _scan_candidate(sym: str) -> dict[str, Any] | None:
        try:
            ta = build_ticker_analysis(
                symbol=sym,
                timeframe="1d",
                strategy=strategy,
                currency_mode="EUR",
                min_rr=min_rr,
                include_news=False,
                max_candles=0,
            )
            if not ta.buy_zones:
                return None
            bz1 = ta.buy_zones[0]
            # Filter for high-conviction setups near or inside Buy Zone 1 with strong CRV
            if bz1.rr_ratio < min_rr:
                return None
            if bz1.status not in ("IN_ZONE", "APPROACHING") and abs(bz1.distance_pct) > 6.5:
                return None
            return {
                "symbol": ta.symbol,
                "display_symbol": ta.display_symbol or get_display_symbol(ta.symbol),
                "name": ta.name,
                "last_price_eur": ta.last_price,
                "change_pct": ta.change_pct,
                "drawdown_52w_pct": ta.drawdown_52w_pct,
                "rsi14": ta.rsi14,
                "trend_regime": ta.trend_regime,
                "zone_status": bz1.status,
                "zone_low_eur": bz1.zone_low,
                "zone_high_eur": bz1.zone_high,
                "limit_entry_eur": bz1.entry_price,
                "distance_pct": bz1.distance_pct,
                "stop_loss_eur": bz1.stop_loss,
                "target_1_eur": bz1.target_1,
                "target_2_eur": bz1.target_2,
                "rr_ratio": bz1.rr_ratio,
                "quality_score": bz1.quality_score,
                "support_tier": bz1.support_tier,
                "tags": [t.de for t in (bz1.confluence_tags or [])[:3]],
                "rationale_de": bz1.rationale.de,
                "rationale_en": bz1.rationale.en,
            }
        except Exception:
            return None

    opportunities: list[dict[str, Any]] = []
    if candidate_syms:
        with ThreadPoolExecutor(max_workers=8) as pool:
            for item in pool.map(_scan_candidate, candidate_syms):
                if item is not None:
                    opportunities.append(item)

    stat_rank = {"IN_ZONE": 2, "APPROACHING": 1, "LIMIT_WAIT": 0}
    opportunities.sort(
        key=lambda o: (
            stat_rank.get(o["zone_status"], 0),
            o["quality_score"],
            o["rr_ratio"],
        ),
        reverse=True,
    )
    opportunities = opportunities[:max_opportunities]

    # 3. QUICK CATALYST HEADLINES FOR TOP 4 ACTIONABLE ALERTS
    hot_syms = []
    for a in alerts[:4]:
        if a["symbol"] not in hot_syms:
            hot_syms.append((a["symbol"], a["name"]))
    catalyst_notes: list[dict[str, str]] = []
    for sym, nm in hot_syms:
        rss = fetch_google_news_rss(sym, nm, lang="de", max_items=1)
        if rss:
            catalyst_notes.append(
                {
                    "symbol": get_display_symbol(sym),
                    "raw_symbol": sym,
                    "title": rss[0]["title"],
                    "publisher": rss[0]["publisher"],
                    "link": rss[0]["link"],
                    "tag": rss[0]["tag"],
                }
            )

    action_now_cnt = sum(1 for a in alerts if a["urgency"] == "ACTION_NOW" and not a["order_placed"])
    approaching_cnt = sum(1 for a in alerts if a["urgency"] == "APPROACHING" and not a["order_placed"])
    req_buy_cash_now = round(
        sum(a["est_value_eur"] for a in alerts if a["urgency"] == "ACTION_NOW" and a["side"] == "BUY" and not a["order_placed"]),
        2,
    )

    # 4. BUILD DETERMINISTIC EXECUTIVE BRIEFING
    md: list[str] = [
        f"### 🤖 Radar-Agent Status-Report ({datetime.now(timezone.utc).strftime('%d.%m.%Y %H:%M UTC')})",
        f"- **Akute TR-Orders (`JETZT HANDELN`):** **{action_now_cnt}** · **Vorwarnungen (`≤ {alert_threshold_pct:.1f} %`):** **{approaching_cnt}** · **Neue Markt-Chancen:** **{len(opportunities)}**",
        f"- **TR Cash-Management:** Verfügbar frei: **`{free_unblocked_cash:,.2f} €`** (Gesamt-Cash `{cash_eur:,.2f} €`, davon `{blocked_buy_cash:,.2f} €` durch aktive Buy-Limits reserviert · Akute Kaufzonen benötigen aktuell `{req_buy_cash_now:,.2f} €`).",
        "",
    ]
    if alerts:
        md.append("#### 🎯 1. Deine Favoriten & Depot-Marken an der Zielzone")
        for a in alerts[:8]:
            icon = "🔴 JETZT" if a["urgency"] == "ACTION_NOW" else "🟠 NAH DRAN"
            if a["order_placed"]:
                icon = "📌 AKTIV IN TR"
            md.append(
                f"- **{icon} — {a['name']} (`{a['display_symbol']}`)**: Kurs `{a['current_price_eur']:.2f} €` vs. `{a['side']}`-Marke **`{a['target_price_eur']:.2f} €`** (`{a['distance_pct']:+.2f} %`) → *{a['tr_instruction']}*"
            )
        md.append("")
    if opportunities:
        md.append("#### 🔭 2. Top neue Markt-Chancen außerhalb deiner Liste (EUR)")
        for o in opportunities[:5]:
            z_icon = "🟢 IN KAUFZONE" if o["zone_status"] == "IN_ZONE" else f"🟠 {o['distance_pct']:+.1f} %"
            md.append(
                f"- **{o['name']} (`{o['display_symbol']}`)** [{z_icon}]: Kurs `{o['last_price_eur']:.2f} €` · **Kaufzone 1: `{o['zone_low_eur']:.2f}–{o['zone_high_eur']:.2f} €`** (Limit `{o['limit_entry_eur']:.2f} €` · SL `{o['stop_loss_eur']:.2f} €` · Ziel `{o['target_2_eur']:.2f} €` · **CRV `{o['rr_ratio']:.2f}:1`** · Score `{o['quality_score']}/100`)"
            )

    return {
        "scanned_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "universe": universe,
        "strategy": strategy,
        "cash_overview": {
            "total_cash_eur": cash_eur,
            "blocked_in_tr_orders_eur": round(blocked_buy_cash, 2),
            "free_unblocked_cash_eur": free_unblocked_cash,
            "needed_for_acute_buys_eur": req_buy_cash_now,
        },
        "counts": {
            "action_now": action_now_cnt,
            "approaching": approaching_cnt,
            "total_alerts": len(alerts),
            "new_opportunities": len(opportunities),
        },
        "alerts": alerts,
        "opportunities": opportunities,
        "catalysts": catalyst_notes,
        "briefing_markdown": "\n".join(md),
    }


def run_radar_agent_llm_commentary(
    agent_data: dict[str, Any],
    openrouter_key_override: str | None = None,
    model_override: str | None = None,
    lang: str = "de",
) -> dict[str, Any]:
    """Optional OpenRouter LLM tactical synthesis on top of the quantitative Radar-Agent scan."""
    api_key = (openrouter_key_override or SETTINGS.openrouter_api_key or "").strip()
    model = (model_override or SETTINGS.openrouter_model or "google/gemini-3.1-pro-preview").strip()
    if not api_key:
        return {
            "provider": "rradar Quant-Rule-Engine (Zero-Key)",
            "model": "deterministic",
            "commentary": agent_data.get("briefing_markdown") or "",
        }

    lang_instr = "Antworte prägnant, taktisch scharf und auf Deutsch (Markdown)." if lang == "de" else "Reply concisely and tactically in English (Markdown)."
    prompt = (
        f"{lang_instr}\n"
        "Du bist ein quantitativer Portfolio- & Order-Manager für einen Trade-Republic-Anleger "
        "(Hinweis: Limit-Buy-Orders blockieren bei TR sofort 100% Cash, deshalb sollen nur akute Kaufzonen als echte Order eingestellt werden, Rest per Preisalarm).\n"
        "Analysiere diesen aktuellen Live-Scan aus Depot-Marken, Wishlist-Zonen und neuen Markt-Chancen:\n\n"
        f"{agent_data.get('briefing_markdown', '')}\n\n"
        "Liefere:\n"
        "1. **Sofort-Priorität heute für Trade Republic** (welche Verkaufs- und Kauf-Orders jetzt konkret rein müssen vs. wo ein Preisalarm reicht, unter Beachtung des freien Cashs).\n"
        "2. **Beste 2 externe Chancen** aus dem Chancen-Scanner (warum CRV/Zone überzeugt & welches Risiko zu beachten ist).\n"
        "Maximal 220 Wörter, kein Fülltext, konkrete Euro-Marken nennen."
    )

    resp = httpx.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/DenRakEiw/rradar-",
            "X-Title": "rradar Quantitative Agent",
        },
        json={
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.25,
            "max_tokens": 700,
        },
        timeout=28.0,
    )
    if resp.status_code != 200:
        raise RuntimeError(f"OpenRouter HTTP {resp.status_code}: {resp.text[:200]}")
    body = resp.json()
    text = (
        ((body.get("choices") or [{}])[0].get("message") or {}).get("content")
        or agent_data.get("briefing_markdown")
        or ""
    )
    return {
        "provider": "OpenRouter AI",
        "model": model,
        "commentary": str(text).strip(),
    }
