from __future__ import annotations

from typing import Literal
import numpy as np
import pandas as pd

from rradar.engine.risk import calculate_risk_metrics
from rradar.models import (
    BilingualText,
    PriceZone,
    SetupKind,
    StrategyMode,
    TradeTicket,
)

HORIZON_LABELS: dict[StrategyMode, BilingualText] = {
    "swing": BilingualText(
        en="Short-Term Swing (Days to 6 Weeks)",
        de="Kurzfristig / Swing (Tage bis 6 Wochen)",
    ),
    "position": BilingualText(
        en="Medium-Term Position (2 to 9 Months)",
        de="Mittelfristig / Position (2 bis 9 Monate)",
    ),
    "longterm": BilingualText(
        en="Long-Term Core / Dip (1 to 5+ Years)",
        de="Langfristig / Buy-the-Dip (1 bis 5+ Jahre)",
    ),
}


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
    strategy: StrategyMode = "swing",
) -> tuple[Literal["BULLISH", "NEUTRAL", "BEARISH"], TradeTicket]:
    """Evaluate technical setup according to selected horizon strategy ('swing', 'position', 'longterm')."""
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

    bars_1y = min(len(df), 252)
    high_52w = float(df["High"].iloc[-bars_1y:].max())
    drawdown_52w_pct = ((close / high_52w) - 1.0) * 100.0 if high_52w > 0 else 0.0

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
        strategy=strategy,
        ema200=ema200_val,
        high_52w=high_52w,
    )
    rr = risk_data["rr_ratio"]

    dist_ema20_atr = (close - ema20) / max(atr, 1e-6)
    dist_ema50_atr = (close - ema50) / max(atr, 1e-6)
    dist_ema200_pct = ((close / ema200_val) - 1.0) * 100.0 if (ema200_val and ema200_val > 0) else 0.0

    nearest_sup = supports[0] if supports else None
    near_support = bool(nearest_sup and (close - nearest_sup.zone_high) <= 1.35 * atr)
    near_strong_support = bool(
        nearest_sup
        and nearest_sup.strength_score >= 52
        and (close - nearest_sup.zone_high) <= 1.85 * atr
    )

    momentum_turning_up = (macd_hist > prev_macd_hist) or (rsi > prev_rsi and close >= open_p)
    bullish_wick = (min(open_p, close) - low_p) >= 0.35 * max(high_p - low_p, 1e-6)

    reasons: list[BilingualText] = []
    setup_type: SetupKind = "WAIT_NO_EDGE"
    score = 35

    # =========================================================================
    # MODE 1: SHORT-TERM SWING (Days to ~6 Weeks)
    # =========================================================================
    if strategy == "swing":
        prev_20d_high = float(df["High"].iloc[-21:-1].max()) if len(df) >= 22 else high_p
        if (
            regime == "BULLISH"
            and (-1.3 <= dist_ema20_atr <= 1.1 or -1.0 <= dist_ema50_atr <= 1.2 or near_support)
            and 32.0 <= rsi <= 58.0
        ):
            setup_type = "TREND_PULLBACK"
            score = 62
            reasons.append(
                BilingualText(
                    en="Uptrend intact (above EMA 200) with tactical pullback into EMA 20/50 / support.",
                    de="Aufwärtstrend intakt (über EMA 200) mit taktischem Rücksetzer an EMA 20/50 / Unterstützung.",
                )
            )
            if momentum_turning_up:
                score += 11
                reasons.append(
                    BilingualText(
                        en=f"Short-term momentum stabilizing (RSI {rsi:.1f}, MACD improving).",
                        de=f"Kurzfristiges Momentum dreht nach oben (RSI {rsi:.1f}, MACD verbessert sich).",
                    )
                )
            if near_strong_support and nearest_sup:
                score += 10
                reasons.append(
                    BilingualText(
                        en=f"Backed by {nearest_sup.tier} support at {nearest_sup.price:.2f} (Strength {nearest_sup.strength_score}/100).",
                        de=f"Gestützt durch {nearest_sup.tier}-Unterstützung bei {nearest_sup.price:.2f} (Stärke {nearest_sup.strength_score}/100).",
                    )
                )
        elif (rsi < 40.0 or low_p <= bb_lower * 1.01) and (near_support or bullish_wick):
            setup_type = "SUPPORT_REVERSAL"
            score = 56 + (10 if near_strong_support else 0) + (8 if momentum_turning_up else 0)
            reasons.append(
                BilingualText(
                    en=f"Oversold bounce setup at support / lower Bollinger Band (RSI {rsi:.1f}).",
                    de=f"Überverkaufter Rebound an Unterstützung / unterem Bollinger-Band (RSI {rsi:.1f}).",
                )
            )
            if nearest_sup:
                reasons.append(
                    BilingualText(
                        en=f"Nearest support {nearest_sup.price:.2f} rated {nearest_sup.strength_score}/100 ({nearest_sup.tier}).",
                        de=f"Nächste Unterstützung {nearest_sup.price:.2f} mit Stärke {nearest_sup.strength_score}/100 ({nearest_sup.tier}).",
                    )
                )
        elif (
            regime in ("BULLISH", "NEUTRAL")
            and close >= prev_20d_high * 0.995
            and rvol >= 1.15
            and dist_ema20_atr <= 2.6
            and rsi <= 74.0
        ):
            setup_type = "VOLUME_BREAKOUT"
            score = 64 + (8 if macd_hist > prev_macd_hist else 0)
            reasons.append(
                BilingualText(
                    en=f"20-bar breakout ({prev_20d_high:.2f}) confirmed by relative volume ({rvol:.2f}x).",
                    de=f"Ausbruch über 20-Kerzen-Hoch ({prev_20d_high:.2f}) mit erhöhtem Volumen ({rvol:.2f}x RVOL).",
                )
            )

    # =========================================================================
    # MODE 2: MEDIUM-TERM POSITION (2 to 9 Months)
    # =========================================================================
    elif strategy == "position":
        prev_55d_high = float(df["High"].iloc[-56:-1].max()) if len(df) >= 57 else high_p
        near_ema50_or_200 = (-1.6 <= dist_ema50_atr <= 1.4) or (-4.0 <= dist_ema200_pct <= 6.0)

        if regime in ("BULLISH", "NEUTRAL") and (near_ema50_or_200 or near_strong_support) and rsi <= 57.0:
            setup_type = "TREND_PULLBACK"
            score = 64
            reasons.append(
                BilingualText(
                    en=f"Medium-term pullback into institutional EMA 50/200 zone ({drawdown_52w_pct:.1f}% from 52W high).",
                    de=f"Mittelfristiger Rücksetzer in die institutionelle EMA-50/200-Zone ({drawdown_52w_pct:.1f} % vom 52W-Hoch).",
                )
            )
            if near_strong_support and nearest_sup:
                score += 13
                reasons.append(
                    BilingualText(
                        en=f"Sitting near {nearest_sup.tier} demand zone {nearest_sup.zone_low:.2f}–{nearest_sup.zone_high:.2f} (Strength {nearest_sup.strength_score}/100).",
                        de=f"Nahe starker {nearest_sup.tier}-Nachfragezone {nearest_sup.zone_low:.2f}–{nearest_sup.zone_high:.2f} (Stärke {nearest_sup.strength_score}/100).",
                    )
                )
            if momentum_turning_up:
                score += 8
                reasons.append(
                    BilingualText(
                        en=f"Multi-week momentum resetting higher (RSI {rsi:.1f}).",
                        de=f"Mehrwöchiges Momentum stabilisiert sich wieder nach oben (RSI {rsi:.1f}).",
                    )
                )
        elif (
            regime == "BULLISH"
            and close >= prev_55d_high * 0.992
            and rvol >= 1.10
            and dist_ema200_pct <= 32.0
            and rsi <= 73.0
        ):
            setup_type = "STAGE2_BASE_BREAKOUT"
            score = 68
            reasons.append(
                BilingualText(
                    en=f"Stage-2 multi-month base breakout above {prev_55d_high:.2f} ({rvol:.2f}x volume).",
                    de=f"Mittelfristiger Stage-2-Basisausbruch über {prev_55d_high:.2f} ({rvol:.2f}x Volumen).",
                )
            )
        elif near_strong_support and nearest_sup and rsi <= 43.0:
            setup_type = "SUPPORT_REVERSAL"
            score = 60 + (8 if nearest_sup.tier == "FORTRESS" else 0)
            reasons.append(
                BilingualText(
                    en=f"Testing major multi-month {nearest_sup.tier} support at {nearest_sup.price:.2f} (Strength {nearest_sup.strength_score}/100).",
                    de=f"Test der übergeordneten {nearest_sup.tier}-Unterstützung bei {nearest_sup.price:.2f} (Stärke {nearest_sup.strength_score}/100).",
                )
            )

    # =========================================================================
    # MODE 3: LONG-TERM INVESTOR / BUY-THE-DIP (1 to 5+ Years)
    # =========================================================================
    else:  # longterm
        in_value_discount = -45.0 <= drawdown_52w_pct <= -10.0
        near_200_line = -12.0 <= dist_ema200_pct <= 7.0
        fortress_below = next((s for s in supports if s.strength_score >= 65), nearest_sup)

        if (in_value_discount and (near_200_line or near_strong_support)) or (
            near_strong_support and rsi <= 45.0
        ):
            setup_type = "DEEP_VALUE_DIP"
            score = 68
            reasons.append(
                BilingualText(
                    en=f"Attractive long-term discount ({drawdown_52w_pct:.1f}% off 52W high, {dist_ema200_pct:+.1f}% vs EMA 200).",
                    de=f"Attraktiver Langfrist-Rabatt ({drawdown_52w_pct:.1f} % unter 52W-Hoch, {dist_ema200_pct:+.1f} % zur EMA 200).",
                )
            )
            if nearest_sup and nearest_sup.strength_score >= 55:
                score += 14 if nearest_sup.tier == "FORTRESS" else 9
                reasons.append(
                    BilingualText(
                        en=f"Anchored by {nearest_sup.tier} multi-year support {nearest_sup.price:.2f} (Strength {nearest_sup.strength_score}/100, {nearest_sup.touches}x tested).",
                        de=f"Abgesichert durch mehrjährige {nearest_sup.tier}-Unterstützung bei {nearest_sup.price:.2f} (Stärke {nearest_sup.strength_score}/100, {nearest_sup.touches}x getestet).",
                    )
                )
            if rsi <= 42.0:
                score += 8
                reasons.append(
                    BilingualText(
                        en=f"Washed-out sentiment (RSI {rsi:.1f}) historically favors long-term tranche accumulation.",
                        de=f"Abgekühltes Sentiment (RSI {rsi:.1f}) begünstigt antizyklischen Tranchen-Aufbau.",
                    )
                )
        elif regime == "BULLISH" and dist_ema200_pct <= 22.0 and rsi <= 60.0:
            setup_type = "ACCUMULATION_ZONE"
            score = 62
            reasons.append(
                BilingualText(
                    en=f"Healthy secular uptrend without extreme overextension ({dist_ema200_pct:+.1f}% above EMA 200).",
                    de=f"Intakter langfristiger Aufwärtstrend ohne extreme Überdehnung ({dist_ema200_pct:+.1f} % über EMA 200).",
                )
            )
            if risk_data.get("tranche_2_entry"):
                reasons.append(
                    BilingualText(
                        en=f"Scale-in plan: Tranche 1 now ({close:.2f}), reserve Tranche 2 near {risk_data['tranche_2_entry']:.2f}.",
                        de=f"Tranchen-Plan: Tranche 1 bei {close:.2f}, Tranche 2 als Nachkauf-Limit nahe {risk_data['tranche_2_entry']:.2f} bereithalten.",
                    )
                )
        elif dist_ema200_pct > 25.0 or rsi > 65.0:
            setup_type = "WAIT_NO_EDGE"
            score = 42
            watch_lvl = fortress_below.price if fortress_below else risk_data["optimal_pullback_entry"]
            reasons.append(
                BilingualText(
                    en=f"Extended +{dist_ema200_pct:.1f}% above EMA 200 (RSI {rsi:.1f}). For long-term lump-sum entries, wait for dip toward {watch_lvl:.2f}.",
                    de=f"Aktuell +{dist_ema200_pct:.1f} % über der EMA 200 heißgelaufen (RSI {rsi:.1f}). Für Langfrist-Käufe auf Rücksetzer Richtung {watch_lvl:.2f} warten.",
                )
            )

    # CRV (R:R) Quality Adjustment & Anti-FOMO Filter
    if rr >= min_rr + 1.0:
        score += 12
    elif rr >= min_rr:
        score += 6
    else:
        score = min(score, 48)
        reasons.insert(
            0,
            BilingualText(
                en=f"Current R:R ({rr:.2f}:1) is below your {min_rr:.1f}:1 threshold. Better limit zone near {risk_data['optimal_pullback_entry']:.2f}.",
                de=f"Aktuelles CRV ({rr:.2f}:1) liegt unter deinem Filter ({min_rr:.1f}:1). Bessere Limit-Zone ab ca. {risk_data['optimal_pullback_entry']:.2f}.",
            ),
        )
        setup_type = "WAIT_NO_EDGE"

    if setup_type == "WAIT_NO_EDGE" and not reasons:
        reasons.append(
            BilingualText(
                en=f"No high-conviction {strategy} trigger right now. Watch support / limit zone near {risk_data['optimal_pullback_entry']:.2f}.",
                de=f"Aktuell kein klares {strategy.upper()}-Einstiegssignal. Unterstützungs-/Limitzone bei {risk_data['optimal_pullback_entry']:.2f} beobachten.",
            )
        )

    score = int(max(5, min(98, score)))
    actionable = (setup_type != "WAIT_NO_EDGE") and (rr >= min_rr)

    summary_map: dict[SetupKind, BilingualText] = {
        "TREND_PULLBACK": BilingualText(
            en=f"Trend Pullback ({strategy.capitalize()}) · R:R {rr:.2f}:1",
            de=f"Trend-Pullback ({'Swing' if strategy=='swing' else 'Mittelfristig'}) · CRV {rr:.2f}:1",
        ),
        "SUPPORT_REVERSAL": BilingualText(
            en=f"Strong Support Bounce · R:R {rr:.2f}:1",
            de=f"Starker Support-Abprall · CRV {rr:.2f}:1",
        ),
        "VOLUME_BREAKOUT": BilingualText(
            en=f"Volume Breakout · R:R {rr:.2f}:1",
            de=f"Volumen-Ausbruch · CRV {rr:.2f}:1",
        ),
        "STAGE2_BASE_BREAKOUT": BilingualText(
            en=f"Stage-2 Base Breakout · R:R {rr:.2f}:1",
            de=f"Stage-2-Basisausbruch · CRV {rr:.2f}:1",
        ),
        "DEEP_VALUE_DIP": BilingualText(
            en=f"Long-Term Buy-the-Dip Zone · R:R {rr:.2f}:1",
            de=f"Langfrist-Kaufzone (Buy-the-Dip) · CRV {rr:.2f}:1",
        ),
        "ACCUMULATION_ZONE": BilingualText(
            en=f"Long-Term Tranche Accumulation · R:R {rr:.2f}:1",
            de=f"Langfrist-Tranchen-Einstieg · CRV {rr:.2f}:1",
        ),
        "WAIT_NO_EDGE": BilingualText(
            en=f"Wait / Limit Zone @ {risk_data['optimal_pullback_entry']:.2f}",
            de=f"Abwarten / Limit-Zone @ {risk_data['optimal_pullback_entry']:.2f}",
        ),
    }

    ticket = TradeTicket(
        strategy=strategy,
        holding_horizon=HORIZON_LABELS[strategy],
        setup_type=setup_type,
        actionable=actionable,
        score=score,
        summary=summary_map[setup_type],
        reasons=reasons,
        **risk_data,
    )
    return regime, ticket
