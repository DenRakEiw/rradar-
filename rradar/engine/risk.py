from __future__ import annotations

from typing import Any
from rradar.models import PriceZone, StrategyMode


def _round_price(val: float) -> float:
    if val >= 100:
        return round(val, 2)
    if val >= 10:
        return round(val, 2)
    return round(val, 3)


def calculate_risk_metrics(
    last_price: float,
    atr: float,
    supports: list[PriceZone],
    resistances: list[PriceZone],
    account_size: float = 10000.0,
    risk_pct: float = 1.0,
    max_position_pct: float = 20.0,
    min_rr: float = 2.0,
    strategy: StrategyMode = "swing",
    ema200: float | None = None,
    high_52w: float | None = None,
    entry_override: float | None = None,
) -> dict[str, Any]:
    """Compute strategy-calibrated Stop-Loss, Targets, Tranche-2 level, CRV (R:R), and Position Size."""
    entry = float(entry_override if entry_override and entry_override > 0 else last_price)
    safe_atr = max(float(atr), entry * 0.008)

    # Strategy calibration parameters
    if strategy == "swing":
        sup_min_atr, sup_max_atr = 0.35, 3.2
        stop_buf_atr, fallback_stop_atr = 0.45, 1.80
        min_stop_dist_atr = 1.15
        min_res_atr, cap_t2_atr = 0.85, 8.5
        proj_t1_atr, proj_t2_atr = 2.0, 3.6
        min_sup_score = 0
    elif strategy == "position":
        sup_min_atr, sup_max_atr = 0.70, 5.8
        stop_buf_atr, fallback_stop_atr = 0.75, 2.85
        min_stop_dist_atr = 1.90
        min_res_atr, cap_t2_atr = 1.80, 14.0
        proj_t1_atr, proj_t2_atr = 3.5, 6.8
        min_sup_score = 45
    else:  # longterm (1 - 5+ years)
        sup_min_atr, sup_max_atr = 1.20, 9.5
        stop_buf_atr, fallback_stop_atr = 1.10, 4.60
        min_stop_dist_atr = 2.90
        min_res_atr, cap_t2_atr = 2.80, 22.0
        proj_t1_atr, proj_t2_atr = 5.5, 11.5
        min_sup_score = 50

    # 1. Structural + ATR-buffered Stop-Loss (prefer STRONG/FORTRESS supports for medium/long-term)
    strong_supports = [
        s
        for s in supports
        if (entry - sup_max_atr * safe_atr) <= s.price <= (entry - sup_min_atr * safe_atr)
        and s.strength_score >= min_sup_score
    ]
    any_supports = [
        s
        for s in supports
        if (entry - sup_max_atr * safe_atr) <= s.price <= (entry - sup_min_atr * safe_atr)
    ]
    chosen_sup = (strong_supports[0] if strong_supports else (any_supports[0] if any_supports else None))

    if chosen_sup is not None:
        anchor_low = min(chosen_sup.zone_low, chosen_sup.price)
        raw_stop = min(anchor_low - stop_buf_atr * safe_atr, entry - min_stop_dist_atr * safe_atr)
    else:
        raw_stop = entry - fallback_stop_atr * safe_atr

    stop_loss = max(raw_stop, entry * 0.45)
    risk_per_share = max(entry - stop_loss, entry * 0.005)

    # Tranche-2 deeper accumulation zone (useful for position & longterm modes)
    deeper_supports = [
        s.price for s in supports if s.price <= entry - 0.9 * safe_atr and s.price > stop_loss * 1.02
    ]
    tranche_2: float | None = None
    if deeper_supports:
        tranche_2 = _round_price(deeper_supports[0])
    elif ema200 and stop_loss < ema200 < entry * 0.97:
        tranche_2 = _round_price(ema200)
    elif strategy in ("position", "longterm"):
        tranche_2 = _round_price(entry - 0.55 * risk_per_share)

    # 2. Structural Targets calibrated to strategy horizon
    meaningful_res = [r.price for r in resistances if r.price >= entry + min_res_atr * safe_atr]

    if strategy == "longterm":
        # Long-term looks toward 52W-high recovery + secular multi-year expansion
        ref_52w = high_52w if (high_52w and high_52w > entry * 1.04) else None
        if meaningful_res:
            target_1 = meaningful_res[0]
            highest_res = meaningful_res[-1]
            sec_proj = max(highest_res * 1.12, entry + proj_t2_atr * safe_atr)
            target_2 = min(sec_proj, entry + cap_t2_atr * safe_atr)
        elif ref_52w:
            target_1 = ref_52w
            target_2 = min(max(ref_52w * 1.18, entry + proj_t2_atr * safe_atr), entry + cap_t2_atr * safe_atr)
        else:
            target_1 = entry + proj_t1_atr * safe_atr
            target_2 = entry + proj_t2_atr * safe_atr
    else:
        if len(meaningful_res) >= 2:
            target_1 = meaningful_res[0]
            raw_t2 = meaningful_res[1]
            if strategy == "position" and len(meaningful_res) >= 3:
                raw_t2 = meaningful_res[min(2, len(meaningful_res) - 1)]
            elif (raw_t2 - entry) < 2.2 * safe_atr and len(meaningful_res) >= 3:
                raw_t2 = meaningful_res[2]
            target_2 = min(raw_t2, entry + cap_t2_atr * safe_atr)
        elif len(meaningful_res) == 1:
            target_1 = meaningful_res[0]
            target_2 = min(
                max(target_1 + (1.6 if strategy == "swing" else 3.0) * safe_atr, entry + proj_t2_atr * safe_atr),
                entry + cap_t2_atr * safe_atr,
            )
        else:
            target_1 = entry + proj_t1_atr * safe_atr
            target_2 = entry + proj_t2_atr * safe_atr

    if target_2 <= target_1:
        target_2 = target_1 + 1.5 * safe_atr

    reward_t1 = max(target_1 - entry, 0.0)
    reward_t2 = max(target_2 - entry, 0.0)

    rr_target_1 = round(reward_t1 / risk_per_share, 2)
    rr_ratio = round(reward_t2 / risk_per_share, 2)
    breakeven_winrate = round((1.0 / (1.0 + rr_ratio)) * 100.0, 1) if rr_ratio > 0 else 100.0

    # 3. Optimal Pullback Watch Price (where R:R reaches max(min_rr, 2.5))
    desired_rr = max(float(min_rr), 2.5)
    if rr_ratio >= desired_rr:
        optimal_pullback = entry
    else:
        optimal_pullback = (target_2 + desired_rr * stop_loss) / (1.0 + desired_rr)
        optimal_pullback = min(optimal_pullback, entry)

    # 4. Position Sizing
    safe_account = max(float(account_size), 100.0)
    safe_risk_pct = max(min(float(risk_pct), 10.0), 0.1)
    safe_max_pos_pct = max(min(float(max_position_pct), 100.0), 1.0)

    max_risk_cash = safe_account * (safe_risk_pct / 100.0)
    max_position_cash = safe_account * (safe_max_pos_pct / 100.0)

    shares_by_risk = int(max_risk_cash // risk_per_share)
    shares_by_cap = int(max_position_cash // entry) if entry > 0 else 0
    shares = max(0, min(shares_by_risk, shares_by_cap))

    position_value = round(shares * entry, 2)
    position_pct = round((position_value / safe_account) * 100.0, 2)
    actual_risk_amount = round(shares * risk_per_share, 2)
    actual_reward_amount = round(shares * reward_t2, 2)

    return {
        "entry": _round_price(entry),
        "tranche_2_entry": tranche_2,
        "stop_loss": _round_price(stop_loss),
        "target_1": _round_price(target_1),
        "target_2": _round_price(target_2),
        "rr_ratio": rr_ratio,
        "rr_target_1": rr_target_1,
        "breakeven_winrate_pct": breakeven_winrate,
        "optimal_pullback_entry": _round_price(optimal_pullback),
        "shares": shares,
        "position_value": position_value,
        "position_pct": position_pct,
        "risk_amount": actual_risk_amount,
        "reward_amount": actual_reward_amount,
        "atr": _round_price(safe_atr),
        "atr_pct": round((safe_atr / entry) * 100.0, 2) if entry > 0 else 0.0,
    }
