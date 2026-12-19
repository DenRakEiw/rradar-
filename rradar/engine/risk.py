from __future__ import annotations

from typing import Any
from rradar.models import PriceZone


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
    entry_override: float | None = None,
) -> dict[str, Any]:
    """Compute volatility-buffered structural Stop-Loss, Targets, CRV (R:R), and Position Size."""
    entry = float(entry_override if entry_override and entry_override > 0 else last_price)
    safe_atr = max(float(atr), entry * 0.008)

    # 1. Structural + ATR-buffered Stop-Loss
    # Look for nearest structural support within [0.5 * ATR, 3.2 * ATR] below entry
    valid_supports = [
        s.price
        for s in supports
        if (entry - 3.2 * safe_atr) <= s.price <= (entry - 0.35 * safe_atr)
    ]
    if valid_supports:
        anchor_support = valid_supports[0]
        raw_stop = min(anchor_support - 0.45 * safe_atr, entry - 1.15 * safe_atr)
    else:
        raw_stop = entry - 1.80 * safe_atr

    stop_loss = max(raw_stop, entry * 0.50)
    risk_per_share = max(entry - stop_loss, entry * 0.005)

    # 2. Structural Swing Targets (Target 1 = first barrier, Target 2 = next swing resistance)
    meaningful_res = [r.price for r in resistances if r.price >= entry + 0.85 * safe_atr]

    if len(meaningful_res) >= 2:
        target_1 = meaningful_res[0]
        raw_t2 = meaningful_res[1]
        if (raw_t2 - entry) < 2.2 * safe_atr and len(meaningful_res) >= 3:
            raw_t2 = meaningful_res[2]
        target_2 = min(raw_t2, entry + 8.5 * safe_atr)
    elif len(meaningful_res) == 1:
        target_1 = meaningful_res[0]
        target_2 = min(max(target_1 + 1.6 * safe_atr, entry + 3.2 * safe_atr), entry + 8.5 * safe_atr)
    else:
        # Blue-sky 52-week / all-time high breakout (no overhead supply) -> measured volatility projection
        target_1 = entry + 2.0 * safe_atr
        target_2 = entry + 3.6 * safe_atr

    if target_2 <= target_1:
        target_2 = target_1 + 1.2 * safe_atr

    reward_t1 = max(target_1 - entry, 0.0)
    reward_t2 = max(target_2 - entry, 0.0)

    rr_target_1 = round(reward_t1 / risk_per_share, 2)
    rr_ratio = round(reward_t2 / risk_per_share, 2)
    breakeven_winrate = round((1.0 / (1.0 + rr_ratio)) * 100.0, 1) if rr_ratio > 0 else 100.0

    # 3. Optimal Pullback Watch Price (exact limit price where R:R reaches max(min_rr, 2.5) against same structural stop)
    desired_rr = max(float(min_rr), 2.5)
    if rr_ratio >= desired_rr:
        optimal_pullback = entry
    else:
        optimal_pullback = (target_2 + desired_rr * stop_loss) / (1.0 + desired_rr)
        optimal_pullback = min(optimal_pullback, entry)

    # 4. Position Sizing (1% Account Risk Rule + Max Single-Position Cap)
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
