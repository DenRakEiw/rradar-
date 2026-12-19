from __future__ import annotations

from typing import Literal
import numpy as np
import pandas as pd

from rradar.engine.risk import calculate_risk_metrics
from rradar.models import BilingualText, PriceZone, SetupKind, TradeTicket


def classify_trend_regime(
    close: float,
    ema20: float,
    ema50: float,
    ema200: float | None,
) -> Literal["BULLISH", "NEUTRAL", "BEARISH"]:
    anchor_200 = ema200 if (ema200 is not None and not np.isnan(ema200)) else ema50
    if close > anchor_200 and ema50 >= anchor_200 * 0.99:
        return "BULLISH"
    if close < anchor_200 and ema20 < ema50:
        return "BEARISH"
    return "NEUTRAL"


def evaluate_setup(
    df: pd.DataFrame,
    supports: list[PriceZone],
    resistances: list[PriceZone],
    account_size: float = 10000.0,
    risk_pct: float = 1.0,
    max_position_pct: float = 20.0,
    min_rr: float = 2.0,
) -> tuple[Literal["BULLISH", "NEUTRAL", "BEARISH"], TradeTicket]:
    """Evaluate technical swing setup, score (0-100), and risk/reward ticket."""
    last = df.iloc[-1]
    prev = df.iloc[-2] if len(df) >= 2 else last

    close = float(last["Close"])
    open_p = float(last["Open"])
    low_p = float(last["Low"])
    high_p = float(last["High"])
    ema20 = float(last["EMA20"])
    ema50 = float(last["EMA50"])
    ema200_val = float(last["EMA200"]) if not pd.isna(last["EMA200"]) else None
    rsi = float(last["RSI14"])
    prev_rsi = float(prev["RSI14"])
    macd_hist = float(last["MACD_HIST"])
    prev_macd_hist = float(prev["MACD_HIST"])
    atr = float(last["ATR14"])
    bb_lower = float(last["BB_LOWER"]) if not pd.isna(last["BB_LOWER"]) else close * 0.95
    rvol = float(last["RVOL20"])

    regime = classify_trend_regime(close, ema20, ema50, ema200_val)

    risk_data = calculate_risk_metrics(
        last_price=close,
        atr=atr,
        supports=supports,
        resistances=resistances,
        account_size=account_size,
        risk_pct=risk_pct,
        max_position_pct=max_position_pct,
        min_rr=min_rr,
    )
    rr = risk_data["rr_ratio"]

    # Check proximity metrics
    dist_ema20_atr = (close - ema20) / max(atr, 1e-6)
    dist_ema50_atr = (close - ema50) / max(atr, 1e-6)
    near_support = bool(supports and (close - supports[0].price) <= 1.25 * atr)
    prev_20d_high = float(df["High"].iloc[-21:-1].max()) if len(df) >= 22 else high_p
    momentum_turning_up = (macd_hist > prev_macd_hist) or (rsi > prev_rsi and close >= open_p)
    bullish_wick = (min(open_p, close) - low_p) >= 0.35 * max(high_p - low_p, 1e-6)

    reasons: list[BilingualText] = []
    setup_type: SetupKind = "WAIT_NO_EDGE"
    score = 35

    # 1. TREND PULLBACK DETECTION
    if (
        regime == "BULLISH"
        and (-1.3 <= dist_ema20_atr <= 1.1 or -1.0 <= dist_ema50_atr <= 1.2 or near_support)
        and 32.0 <= rsi <= 58.0
    ):
        setup_type = "TREND_PULLBACK"
        score = 62
        reasons.append(
            BilingualText(
                en="Primary uptrend intact (price above EMA 200) with controlled pullback into EMA/support zone.",
                de="Übergeordneter Aufwärtstrend intakt (Kurs über EMA 200) mit gesundem Rücksetzer in die EMA-/Support-Zone.",
            )
        )
        if momentum_turning_up:
            score += 12
            reasons.append(
                BilingualText(
                    en=f"Short-term momentum stabilizing (RSI {rsi:.1f}, MACD histogram improving).",
                    de=f"Kurzfristiges Momentum stabilisiert sich (RSI {rsi:.1f}, MACD-Histogramm dreht nach oben).",
                )
            )
        if near_support and supports:
            score += 8
            reasons.append(
                BilingualText(
                    en=f"Backed by nearby structural support at {supports[0].price:.2f} ({supports[0].strength}x tested).",
                    de=f"Abgesichert durch nahe Struktur-Unterstützung bei {supports[0].price:.2f} ({supports[0].strength}x getestet).",
                )
            )

    # 2. SUPPORT REVERSAL / OVERSOLD BOUNCE DETECTION
    elif (rsi < 40.0 or low_p <= bb_lower * 1.01) and (near_support or bullish_wick):
        setup_type = "SUPPORT_REVERSAL"
        score = 56
        reasons.append(
            BilingualText(
                en=f"Oversold condition near support / lower Bollinger Band (RSI {rsi:.1f}).",
                de=f"Überverkaufte Lage an Unterstützung / unterem Bollinger-Band (RSI {rsi:.1f}).",
            )
        )
        if momentum_turning_up or bullish_wick:
            score += 12
            reasons.append(
                BilingualText(
                    en="Demand reaction visible via buyer wick / stabilizing momentum.",
                    de="Käuferreaktion durch Lunte / drehendes Momentum sichtbar.",
                )
            )
        if regime == "BEARISH":
            score -= 8
            reasons.append(
                BilingualText(
                    en="Counter-trend bounce (price below EMA 200) — enforce strict stop-loss.",
                    de="Antizyklischer Rebound unterhalb der EMA 200 — Stop-Loss strikt einhalten.",
                )
            )

    # 3. VOLUME BREAKOUT DETECTION
    elif (
        regime in ("BULLISH", "NEUTRAL")
        and close >= prev_20d_high * 0.995
        and rvol >= 1.15
        and dist_ema20_atr <= 2.6
        and rsi <= 74.0
    ):
        setup_type = "VOLUME_BREAKOUT"
        score = 64
        reasons.append(
            BilingualText(
                en=f"Breakout / test of 20-bar high ({prev_20d_high:.2f}) with elevated volume ({rvol:.2f}x RVOL).",
                de=f"Ausbruch / Test des 20-Kerzen-Hochs ({prev_20d_high:.2f}) mit erhöhtem Volumen ({rvol:.2f}x RVOL).",
            )
        )
        if macd_hist > 0 and macd_hist >= prev_macd_hist:
            score += 8
            reasons.append(
                BilingualText(
                    en="Positive and expanding MACD momentum confirms breakout strength.",
                    de="Positives, steigendes MACD-Momentum bestätigt die Ausbruchsstärke.",
                )
            )

    # CRV (R:R) Quality Adjustment & Anti-FOMO Filter
    if rr >= min_rr + 1.0:
        score += 15
    elif rr >= min_rr:
        score += 8
    else:
        # Downgrade to WAIT_NO_EDGE if R:R does not meet minimum asymmetry requirement!
        score = min(score, 48)
        reasons.insert(
            0,
            BilingualText(
                en=f"Current R:R ({rr:.2f}:1) is below your {min_rr:.1f}:1 threshold. Wait for pullback near {risk_data['optimal_pullback_entry']:.2f}.",
                de=f"Aktuelles CRV ({rr:.2f}:1) liegt unter deinem Mindestfilter von {min_rr:.1f}:1. Auf Rücksetzer Richtung {risk_data['optimal_pullback_entry']:.2f} warten.",
            ),
        )
        setup_type = "WAIT_NO_EDGE"

    if setup_type == "WAIT_NO_EDGE" and not reasons:
        if dist_ema20_atr > 2.2 or rsi > 70:
            reasons.append(
                BilingualText(
                    en=f"Price is extended above EMA 20 (RSI {rsi:.1f}). Chasing here offers poor asymmetry.",
                    de=f"Kurs ist nach oben überdehnt (RSI {rsi:.1f}). Hinterherlaufen bietet aktuell ein schlechtes CRV.",
                )
            )
        elif regime == "BEARISH":
            reasons.append(
                BilingualText(
                    en="Downtrend structure below EMA 200 without confirmed reversal base yet.",
                    de="Abwärtstrend unterhalb der EMA 200 ohne bestätigte Bodenbildung.",
                )
            )
        else:
            reasons.append(
                BilingualText(
                    en=f"Mid-range price action. Better asymmetry (2.5:1 R:R) starts near {risk_data['optimal_pullback_entry']:.2f}.",
                    de=f"Kurs steht im Niemandsland der Spanne. Gutes CRV (2,5:1) beginnt ab ca. {risk_data['optimal_pullback_entry']:.2f}.",
                )
            )

    score = int(max(5, min(98, score)))
    actionable = (setup_type != "WAIT_NO_EDGE") and (rr >= min_rr)

    summary_map: dict[SetupKind, BilingualText] = {
        "TREND_PULLBACK": BilingualText(
            en=f"Actionable Trend Pullback · R:R {rr:.2f}:1",
            de=f"Aktives Trend-Pullback-Setup · CRV {rr:.2f}:1",
        ),
        "SUPPORT_REVERSAL": BilingualText(
            en=f"Oversold Support Bounce · R:R {rr:.2f}:1",
            de=f"Support-Rebound (Überverkauft) · CRV {rr:.2f}:1",
        ),
        "VOLUME_BREAKOUT": BilingualText(
            en=f"Momentum Volume Breakout · R:R {rr:.2f}:1",
            de=f"Volumen-Ausbruch · CRV {rr:.2f}:1",
        ),
        "WAIT_NO_EDGE": BilingualText(
            en=f"Wait / Watch Pullback @ {risk_data['optimal_pullback_entry']:.2f}",
            de=f"Abwarten / Limit-Zone @ {risk_data['optimal_pullback_entry']:.2f}",
        ),
    }

    ticket = TradeTicket(
        setup_type=setup_type,
        actionable=actionable,
        score=score,
        summary=summary_map[setup_type],
        reasons=reasons,
        **risk_data,
    )
    return regime, ticket
