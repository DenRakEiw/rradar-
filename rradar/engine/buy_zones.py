from __future__ import annotations

import pandas as pd

from rradar.models import (
    BilingualText,
    BuyZone,
    BuyZoneStatus,
    PriceZone,
    StrategyMode,
)


def _round_p(val: float) -> float:
    if val >= 100:
        return round(val, 2)
    if val >= 10:
        return round(val, 2)
    return round(val, 3)


def _size_position(
    entry: float,
    stop_loss: float,
    target_2: float,
    account_size: float,
    risk_pct: float,
    max_position_pct: float,
) -> tuple[int, float, float, float, float]:
    risk_ps = max(entry - stop_loss, entry * 0.005)
    reward_ps = max(target_2 - entry, 0.0)
    safe_acc = max(float(account_size), 100.0)
    max_risk_cash = safe_acc * (max(min(float(risk_pct), 10.0), 0.1) / 100.0)
    max_pos_cash = safe_acc * (max(min(float(max_position_pct), 100.0), 1.0) / 100.0)

    by_risk = int(max_risk_cash // risk_ps)
    by_cap = int(max_pos_cash // entry) if entry > 0 else 0
    shares = max(0, min(by_risk, by_cap))
    pos_val = round(shares * entry, 2)
    pos_pct = round((pos_val / safe_acc) * 100.0, 2)
    return (
        shares,
        pos_val,
        pos_pct,
        round(shares * risk_ps, 2),
        round(shares * reward_ps, 2),
    )


def _pick_targets_for_zone(
    zone_entry: float,
    safe_atr: float,
    resistances: list[PriceZone],
    all_supports_above_zone: list[PriceZone],
    last_price: float,
    high_52w: float,
    strategy: StrategyMode,
) -> tuple[float, float]:
    """Select realistic structural Target 1 & Target 2 starting FROM the Buy Zone's entry price."""
    # Any level significantly above zone_entry acts as upside target (including broken supports / current range high + resistances)
    min_dist = {"swing": 1.4, "position": 2.6, "longterm": 4.2}.get(strategy, 1.6) * safe_atr
    cap_dist = {"swing": 8.5, "position": 15.0, "longterm": 24.0}.get(strategy, 9.0) * safe_atr
    proj_t1 = {"swing": 2.2, "position": 4.0, "longterm": 6.5}.get(strategy, 2.2) * safe_atr
    proj_t2 = {"swing": 3.8, "position": 7.2, "longterm": 12.0}.get(strategy, 3.8) * safe_atr

    candidates: list[float] = []
    for z in all_supports_above_zone:
        if z.price >= zone_entry + min_dist:
            candidates.append(z.price)
    if last_price >= zone_entry + min_dist * 1.15:
        candidates.append(last_price)
    for r in resistances:
        if r.price >= zone_entry + min_dist:
            candidates.append(r.price)
    if high_52w >= zone_entry + min_dist:
        candidates.append(high_52w)

    candidates = sorted(set(round(c, 4) for c in candidates))
    # Deduplicate close candidates within 0.8 * ATR
    dedup: list[float] = []
    for c in candidates:
        if not dedup or (c - dedup[-1]) >= 0.85 * safe_atr:
            dedup.append(c)

    if strategy == "longterm":
        target_1 = dedup[0] if dedup else (zone_entry + proj_t1)
        upper_anchor = max(dedup[-1], high_52w) if dedup else max(high_52w, zone_entry + proj_t2)
        target_2 = min(max(upper_anchor * 1.10, zone_entry + proj_t2), zone_entry + cap_dist)
    else:
        if len(dedup) >= 2:
            target_1 = dedup[0]
            raw_t2 = dedup[1] if strategy == "swing" else dedup[min(2, len(dedup) - 1)]
            if (raw_t2 - zone_entry) < 2.4 * safe_atr and len(dedup) >= 3:
                raw_t2 = dedup[2]
            target_2 = min(raw_t2, zone_entry + cap_dist)
        elif len(dedup) == 1:
            target_1 = dedup[0]
            target_2 = min(max(target_1 + 1.8 * safe_atr, zone_entry + proj_t2), zone_entry + cap_dist)
        else:
            target_1 = zone_entry + proj_t1
            target_2 = zone_entry + proj_t2

    if target_2 <= target_1:
        target_2 = target_1 + 1.5 * safe_atr
    return _round_p(target_1), _round_p(target_2)


def detect_potential_buy_zones(
    df: pd.DataFrame,
    supports: list[PriceZone],
    resistances: list[PriceZone],
    strategy: StrategyMode = "swing",
    account_size: float = 10000.0,
    risk_pct: float = 1.0,
    max_position_pct: float = 20.0,
    min_rr: float = 2.0,
    timeframe: str = "1d",
) -> list[BuyZone]:
    """
    Identify and evaluate up to 3 concrete Potential Buy Zones (Kaufzonen) for the selected strategy:
    - Evaluates CRV (R:R), Stop-Loss, Targets, and Confluence Score AT EACH BUY ZONE (not just at current market price!).
    - Classifies each zone as IN_ZONE (price is inside/touching right now), APPROACHING (within ~4%), or LIMIT_WAIT.
    """
    last = df.iloc[-1]
    last_price = float(last["Close"])
    atr = max(float(last["ATR14"]), last_price * 0.01)
    ema20 = float(last["EMA20"])
    ema50 = float(last["EMA50"])
    ema200 = float(last["EMA200"]) if not pd.isna(last["EMA200"]) else None
    rsi = float(last["RSI14"])

    bars_1y = min(len(df), 52 if len(df) < 120 else 252)
    high_52w = float(df["High"].iloc[-bars_1y:].max())

    stop_buf_mult = {"swing": 0.55, "position": 0.90, "longterm": 1.35}.get(strategy, 0.65)
    min_stop_atr = {"swing": 1.15, "position": 1.90, "longterm": 2.90}.get(strategy, 1.25)
    band_half_mult = {"swing": 0.30, "position": 0.45, "longterm": 0.65}.get(strategy, 0.35)

    # Gather candidate demand anchors (structural supports + dynamic institutional EMAs below/near price)
    raw_candidates: list[dict] = []

    for s in supports:
        # Check EMA confluences near this support
        tags = list(s.tags)
        bonus = 0
        if abs(s.price - ema50) <= 0.8 * atr:
            tags.append(BilingualText(en="EMA 50 Confluence", de="EMA-50-Konfluenz"))
            bonus += 8
        elif strategy == "swing" and abs(s.price - ema20) <= 0.6 * atr:
            tags.append(BilingualText(en="EMA 20 Pullback", de="EMA-20-Pullback"))
            bonus += 6
        raw_candidates.append(
            {
                "center": s.price,
                "low": s.zone_low,
                "high": s.zone_high,
                "origin_time": s.origin_time,
                "base_score": min(99, s.strength_score + bonus),
                "tier": s.tier,
                "tags": tags,
            }
        )

    # Add dynamic EMA pullback anchors if no structural support already sits right on top of them
    ema_anchors: list[tuple[str, float, int, BilingualText]] = []
    if strategy == "swing":
        if ema20 <= last_price * 1.015:
            ema_anchors.append(
                ("EMA20", ema20, 56, BilingualText(en="Dynamic EMA 20 Trend Support", de="Dynamischer EMA-20-Trendsupport"))
            )
        if ema50 <= last_price * 1.01:
            ema_anchors.append(
                ("EMA50", ema50, 64, BilingualText(en="Dynamic EMA 50 Swing Support", de="Dynamischer EMA-50-Swingsupport"))
            )
    elif strategy == "position":
        if ema50 <= last_price * 1.015:
            ema_anchors.append(
                ("EMA50", ema50, 64, BilingualText(en="Institutional EMA 50 Zone", de="Institutionelle EMA-50-Zone"))
            )
        if ema200 and ema200 <= last_price * 1.02:
            ema_anchors.append(
                ("EMA200", ema200, 76, BilingualText(en="Major 200-Period EMA Line", de="Übergeordnete EMA-200-Linie"))
            )
    else:  # longterm
        if ema200 and ema200 <= last_price * 1.03:
            ema_anchors.append(
                ("EMA200", ema200, 80, BilingualText(en="Secular EMA 200 Value Line", de="Langfristige EMA-200-Wertlinie"))
            )

    ema_origin_idx = df.index[-min(len(df), 55)]
    if timeframe in ("1d", "1w"):
        ema_origin_ts: str | int = ema_origin_idx.strftime("%Y-%m-%d") if hasattr(ema_origin_idx, "strftime") else str(ema_origin_idx)[:10]
    else:
        ema_origin_ts = int(ema_origin_idx.timestamp()) if hasattr(ema_origin_idx, "timestamp") else str(ema_origin_idx)

    for _, ema_val, ema_score, ema_tag in ema_anchors:
        already_covered = any(abs(c["center"] - ema_val) <= 0.85 * atr for c in raw_candidates)
        if not already_covered and ema_val > 0:
            bh = max(atr * band_half_mult, ema_val * 0.006)
            raw_candidates.append(
                {
                    "center": _round_p(ema_val),
                    "low": _round_p(ema_val - bh),
                    "high": _round_p(ema_val + bh),
                    "origin_time": ema_origin_ts,
                    "base_score": ema_score,
                    "tier": "DYNAMIC_EMA",
                    "tags": [ema_tag],
                }
            )

    # Sort candidates from highest price (closest to current price) downwards
    raw_candidates.sort(key=lambda c: c["center"], reverse=True)

    # Filter & space out candidates so Zone 1 and Zone 2 represent genuinely distinct levels (at least 1.5*ATR apart)
    min_zone_gap = {"swing": 1.35, "position": 2.2, "longterm": 3.2}.get(strategy, 1.5) * atr
    max_depth_pct = {"swing": -22.0, "position": -35.0, "longterm": -52.0}.get(strategy, -25.0)

    evaluated: list[dict] = []
    for cand in raw_candidates:
        dist_pct = ((cand["center"] / last_price) - 1.0) * 100.0
        if dist_pct < max_depth_pct or dist_pct > 2.0:
            continue
        # For position & longterm, skip weak moderate micro-supports unless nothing else exists
        if strategy in ("position", "longterm") and cand["base_score"] < 48 and len(raw_candidates) > 2:
            continue

        # Entry is placed in the upper half of the demand band for realistic limit fill probability
        z_low = cand["low"]
        z_high = cand["high"]
        entry_p = _round_p(z_low + 0.65 * (z_high - z_low))

        # Place Stop-Loss cleanly below this zone (or below an immediately adjacent support if very close)
        raw_stop = min(z_low - stop_buf_mult * atr, entry_p - min_stop_atr * atr)
        stop_p = _round_p(max(raw_stop, entry_p * 0.45))
        risk_ps = max(entry_p - stop_p, entry_p * 0.005)

        supports_above = [s for s in supports if s.price > z_high + 0.5 * atr]
        t1, t2 = _pick_targets_for_zone(
            zone_entry=entry_p,
            safe_atr=atr,
            resistances=resistances,
            all_supports_above_zone=supports_above,
            last_price=last_price,
            high_52w=high_52w,
            strategy=strategy,
        )

        rr_t1 = round(max(t1 - entry_p, 0.0) / risk_ps, 2)
        rr_t2 = round(max(t2 - entry_p, 0.0) / risk_ps, 2)

        # Quality score blends structural strength + resulting R:R asymmetry + proximity bonus
        rr_bonus = min(18, max(0, int((rr_t2 - 1.5) * 6)))
        prox_bonus = 8 if abs(dist_pct) <= 2.5 else (4 if abs(dist_pct) <= 5.5 else 0)
        if rsi < 42 and abs(dist_pct) <= 3.0:
            prox_bonus += 6
        q_score = int(max(25, min(99, round(cand["base_score"] * 0.76 + rr_bonus + prox_bonus))))

        evaluated.append(
            {
                **cand,
                "entry_price": entry_p,
                "distance_pct": round(((entry_p / last_price) - 1.0) * 100.0, 2),
                "stop_loss": stop_p,
                "target_1": t1,
                "target_2": t2,
                "rr_t1": rr_t1,
                "rr_t2": rr_t2,
                "q_score": q_score,
            }
        )

    # Pick Zone 1 (best high-CRV nearby zone) and Zone 2 (deeper fortress / safety-net zone)
    selected: list[dict] = []
    # Prefer candidates that meet min_rr for Zone 1
    viable = [e for e in evaluated if e["rr_t2"] >= min_rr] or evaluated
    if viable:
        # Rank nearby viable zones by combination of proximity and structural quality
        viable.sort(
            key=lambda e: (
                1 if e["distance_pct"] >= -5.5 else 0,
                e["q_score"],
                e["rr_t2"],
            ),
            reverse=True,
        )
        z1 = viable[0]
        selected.append(z1)

        # Find Zone 2 deeper below Zone 1 (at least min_zone_gap lower, prioritizing highest structural strength)
        deeper = [
            e
            for e in evaluated
            if e["entry_price"] <= z1["low"] - min_zone_gap * 0.75
        ]
        if deeper:
            deeper.sort(key=lambda e: (e["base_score"], e["rr_t2"]), reverse=True)
            selected.append(deeper[0])

    # Order selected zones from highest entry price (Zone 1 = primary pullback) to deepest (Zone 2 = deep value)
    selected.sort(key=lambda e: e["entry_price"], reverse=True)

    zones_out: list[BuyZone] = []
    for idx, item in enumerate(selected[:2], start=1):
        entry_p = item["entry_price"]
        z_low = item["low"]
        z_high = item["high"]
        dist = item["distance_pct"]

        # Is current price already inside or touching the Buy Zone?
        in_band = (z_low * 0.992) <= last_price <= (z_high * 1.015) or abs(dist) <= 1.35
        approaching = not in_band and dist >= -4.8

        status: BuyZoneStatus = (
            "IN_ZONE" if in_band else ("APPROACHING" if approaching else "LIMIT_WAIT")
        )

        shares, pos_val, pos_pct, risk_amt, rew_amt = _size_position(
            entry=entry_p,
            stop_loss=item["stop_loss"],
            target_2=item["target_2"],
            account_size=account_size,
            risk_pct=risk_pct,
            max_position_pct=max_position_pct,
        )
        be_wr = round((1.0 / (1.0 + item["rr_t2"])) * 100.0, 1) if item["rr_t2"] > 0 else 100.0

        if idx == 1:
            lbl = BilingualText(
                en="Buy Zone 1 (Primary Entry)",
                de="Kaufzone 1 (Primärer Einstieg)",
            )
        else:
            lbl = BilingualText(
                en="Buy Zone 2 (Deep Fortress Dip)",
                de="Kaufzone 2 (Tiefe Festungs-Zone)",
            )

        status_de = (
            "JETZT IN KAUFZONE"
            if status == "IN_ZONE"
            else (f"Fast erreicht ({dist:+.1f} %)" if status == "APPROACHING" else f"Limit-Abstauber ({dist:+.1f} %)")
        )
        status_en = (
            "LIVE IN BUY ZONE"
            if status == "IN_ZONE"
            else (f"Approaching ({dist:+.1f}%)" if status == "APPROACHING" else f"Limit Watch ({dist:+.1f}%)")
        )

        rationale = BilingualText(
            en=f"{status_en}: Zone {z_low:.2f}–{z_high:.2f} offers {item['rr_t2']:.2f}:1 R:R (Quality {item['q_score']}/100).",
            de=f"{status_de}: Zone {z_low:.2f}–{z_high:.2f} bietet ein CRV von {item['rr_t2']:.2f}:1 (Qualität {item['q_score']}/100).",
        )

        zones_out.append(
            BuyZone(
                zone_id=f"ZONE_{idx}",
                rank=idx,
                label=lbl,
                status=status,
                zone_low=z_low,
                zone_high=z_high,
                entry_price=entry_p,
                origin_time=item.get("origin_time"),
                distance_pct=dist,
                stop_loss=item["stop_loss"],
                target_1=item["target_1"],
                target_2=item["target_2"],
                rr_ratio=item["rr_t2"],
                rr_target_1=item["rr_t1"],
                breakeven_winrate_pct=be_wr,
                quality_score=item["q_score"],
                support_tier=item["tier"],
                shares=shares,
                position_value=pos_val,
                position_pct=pos_pct,
                risk_amount=risk_amt,
                reward_amount=rew_amt,
                confluence_tags=item["tags"],
                rationale=rationale,
            )
        )

    return zones_out
