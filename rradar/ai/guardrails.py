from __future__ import annotations

from rradar.models import BilingualText, GuardrailItem, TradeTicket


def build_guardrails(
    symbol: str,
    last_price: float,
    ema200: float | None,
    ticket: TradeTicket,
    days_to_earnings: int | None,
    earnings_date: str | None,
) -> list[GuardrailItem]:
    """Generate deterministic, practical risk guardrails (Earnings, Spreads, Volatility, Asymmetry)."""
    sym = symbol.upper()
    items: list[GuardrailItem] = []

    # 1. Earnings Gap Check
    if days_to_earnings is not None and 0 <= days_to_earnings <= 7:
        items.append(
            GuardrailItem(
                level="block",
                code="EARNINGS_IMMINENT",
                title=BilingualText(
                    en=f"Earnings Gap Risk in {days_to_earnings}d ({earnings_date})",
                    de=f"Akutes Quartalszahlen-Risiko in {days_to_earnings}T ({earnings_date})",
                ),
                detail=BilingualText(
                    en="Overnight earnings gaps can skip your Stop-Loss completely. Wait until post-earnings reaction.",
                    de="Overnight-Gaps bei Quartalszahlen können deinen Stop-Loss überspringen. Besser Zahlen abwarten.",
                ),
            )
        )
    elif days_to_earnings is not None and 8 <= days_to_earnings <= 16:
        items.append(
            GuardrailItem(
                level="warn",
                code="EARNINGS_SOON",
                title=BilingualText(
                    en=f"Upcoming Earnings in {days_to_earnings}d ({earnings_date})",
                    de=f"Quartalszahlen in {days_to_earnings} Tagen ({earnings_date})",
                ),
                detail=BilingualText(
                    en="Plan partial profit-taking or tighten risk before the earnings release.",
                    de="Teilgewinnmitnahme oder Risiko-Anpassung vor dem Termin einplanen.",
                ),
            )
        )

    # 2. Exchange Liquidity & Spread Window Radar
    if sym.endswith(".HK"):
        items.append(
            GuardrailItem(
                level="warn",
                code="HKEX_SPREAD_WINDOW",
                title=BilingualText(
                    en="HKEX Spread Trap: Trade 07:35–08:55 CET via Limit Only",
                    de="Hongkong-Spread-Warnung: Nur 07:35–08:55 MEZ per Limit handeln",
                ),
                detail=BilingualText(
                    en="Outside Hong Kong trading hours, European market makers widen spreads to 3–6%. Always place Limit orders.",
                    de="Nach Börsenschluss in Hongkong (09:00 MEZ) steigen Spreads in Europa oft auf 3–6 %. Streng mit Limit-Order arbeiten!",
                ),
            )
        )
    elif sym.endswith(".DE") or sym.endswith(".F"):
        items.append(
            GuardrailItem(
                level="info",
                code="XETRA_WINDOW",
                title=BilingualText(
                    en="Optimal Liquidity: Xetra 09:00–17:30 CET",
                    de="Optimales Handelsfenster: Xetra 09:00–17:30 MEZ",
                ),
                detail=BilingualText(
                    en="Execute during main Xetra session for tightest bid/ask spreads.",
                    de="Engste Kauf-/Verkaufsspannen während der regulären Xetra-Kernhandelszeit.",
                ),
            )
        )
    else:
        items.append(
            GuardrailItem(
                level="info",
                code="US_OVERLAP_WINDOW",
                title=BilingualText(
                    en="Optimal Liquidity: US Overlap 15:30–22:00 CET",
                    de="Optimales Handelsfenster: US-Börsenöffnung 15:30–22:00 MEZ",
                ),
                detail=BilingualText(
                    en="For European brokers, spreads on US stocks are tightest between 15:30 and 17:30 CET.",
                    de="Auf europäischen Handelsplätzen sind US-Spreads zwischen 15:30 und 17:30 Uhr MEZ am engsten.",
                ),
            )
        )

    # 3. High Volatility Warning (ATR %)
    if ticket.atr_pct >= 4.5:
        items.append(
            GuardrailItem(
                level="warn",
                code="HIGH_VOLATILITY",
                title=BilingualText(
                    en=f"High Daily Volatility (ATR {ticket.atr_pct:.1f}%)",
                    de=f"Hohe Tagesschwankung (ATR {ticket.atr_pct:.1f} %)",
                ),
                detail=BilingualText(
                    en="Wide daily swings automatically reduce position size to keep account risk capped.",
                    de="Große Tagesschwankungen: Stückzahl wird automatisch reduziert, um das Depotrisiko konstant zu halten.",
                ),
            )
        )

    # 4. Trend Extension Check
    if ema200 and ema200 > 0:
        ext_pct = ((last_price / ema200) - 1.0) * 100.0
        if ext_pct >= 35.0:
            items.append(
                GuardrailItem(
                    level="warn",
                    code="EMA200_EXTENDED",
                    title=BilingualText(
                        en=f"Extended +{ext_pct:.1f}% Above EMA 200",
                        de=f"Stark gedehnt (+{ext_pct:.1f} % über EMA 200)",
                    ),
                    detail=BilingualText(
                        en="Strong momentum stock, but vulnerable to mean-reversion snaps. Scale out at Target 1 & 2.",
                        de="Starker Trendläufer, aber rückschlagsanfällig. Teilgewinne konsequent per Limit sichern.",
                    ),
                )
            )

    # 5. Asymmetry Check
    if ticket.rr_ratio >= 2.5:
        items.append(
            GuardrailItem(
                level="ok",
                code="ASYMMETRY_STRONG",
                title=BilingualText(
                    en=f"Strong Asymmetry ({ticket.rr_ratio:.2f}:1 · Breakeven {ticket.breakeven_winrate_pct:.0f}%)",
                    de=f"Starkes CRV ({ticket.rr_ratio:.2f}:1 · Trefferquote ab {ticket.breakeven_winrate_pct:.0f} % profitabel)",
                ),
                detail=BilingualText(
                    en="Even a 35–40% win rate produces net profits at this reward-to-risk ratio.",
                    de="Bei diesem Chance-Risiko-Verhältnis reicht schon eine Trefferquote von 35–40 % für langfristigen Gewinn.",
                ),
            )
        )

    return items
