from __future__ import annotations

from dataclasses import dataclass
import numpy as np
import pandas as pd

from rradar.models import (
    AutoFibonacci,
    BilingualText,
    FibLevel,
    LinePoint,
    PriceZone,
    StrategyMode,
    TrendChannel,
)


def compute_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Compute vectorized technical indicators without lookahead bias."""
    out = df.copy()
    close = out["Close"].astype(float)
    high = out["High"].astype(float)
    low = out["Low"].astype(float)
    volume = out["Volume"].astype(float)

    # Exponential Moving Averages
    out["EMA20"] = close.ewm(span=20, adjust=False).mean()
    out["EMA50"] = close.ewm(span=50, adjust=False).mean()
    out["EMA200"] = close.ewm(span=200, min_periods=40, adjust=False).mean()

    # Wilder's RSI (14)
    delta = close.diff()
    gain = delta.clip(lower=0.0)
    loss = -delta.clip(upper=0.0)
    avg_gain = gain.ewm(alpha=1.0 / 14.0, min_periods=14, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1.0 / 14.0, min_periods=14, adjust=False).mean()

    rs = avg_gain / avg_loss.replace(0.0, np.nan)
    rsi = 100.0 - (100.0 / (1.0 + rs))
    rsi = np.where((avg_loss == 0.0) & (avg_gain > 0.0), 100.0, rsi)
    rsi = np.where((avg_loss == 0.0) & (avg_gain == 0.0), 50.0, rsi)
    out["RSI14"] = pd.Series(rsi, index=out.index).bfill().fillna(50.0)

    # MACD (12, 26, 9)
    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()
    out["MACD"] = ema12 - ema26
    out["MACD_SIGNAL"] = out["MACD"].ewm(span=9, adjust=False).mean()
    out["MACD_HIST"] = out["MACD"] - out["MACD_SIGNAL"]

    # Wilder's ATR (14)
    prev_close = close.shift(1)
    tr = pd.concat(
        [
            (high - low),
            (high - prev_close).abs(),
            (low - prev_close).abs(),
        ],
        axis=1,
    ).max(axis=1)
    out["ATR14"] = (
        tr.ewm(alpha=1.0 / 14.0, min_periods=14, adjust=False)
        .mean()
        .bfill()
        .fillna((high - low).mean())
    )

    # Bollinger Bands (20, 2)
    sma20 = close.rolling(window=20, min_periods=10).mean()
    std20 = close.rolling(window=20, min_periods=10).std().fillna(0.0)
    out["BB_MID"] = sma20
    out["BB_UPPER"] = sma20 + 2.0 * std20
    out["BB_LOWER"] = sma20 - 2.0 * std20

    # Relative Volume (20-bar)
    vol_avg20 = volume.rolling(window=20, min_periods=5).mean().replace(0.0, np.nan)
    out["RVOL20"] = (volume / vol_avg20).fillna(1.0)

    return out


@dataclass
class _PivotEvent:
    bar_idx: int
    price: float
    origin: str  # "low" or "high"
    rvol: float
    reaction_atr: float
    recency_weight: float


def _round_zone(val: float) -> float:
    if val >= 100:
        return round(val, 2)
    if val >= 10:
        return round(val, 2)
    return round(val, 3)


def _fmt_ts(idx_val: object, timeframe: str) -> str | int:
    if timeframe in ("1d", "1w"):
        if hasattr(idx_val, "strftime"):
            return idx_val.strftime("%Y-%m-%d")
        return str(idx_val)[:10]
    if hasattr(idx_val, "timestamp"):
        return int(idx_val.timestamp())
    return str(idx_val)


def detect_support_resistance(
    df: pd.DataFrame,
    last_price: float,
    atr: float,
    strategy: StrategyMode = "swing",
    lookback: int | None = None,
    pivot_window: int | None = None,
    timeframe: str = "1d",
) -> tuple[list[PriceZone], list[PriceZone]]:
    """
    Multi-Factor Institutional Support & Resistance Detector (0-100 Strength Score):
    1. Distinct Swing Pivots (minimum bar separation enforced so adjacent bars aren't double-counted)
    2. Volume-at-Price (24-bin Volume Profile High-Volume Nodes + pivot RVOL)
    3. Reaction Magnitude (subsequent move away from pivot measured in ATR multiples)
    4. Polarity Flip / Role Reversal (level tested as both Resistance AND Support)
    5. Structural Confluence (EMA 200 & 52-Week High/Low anchors)
    """
    # Calibrate horizon parameters per strategy
    if lookback is None:
        lookback = {"swing": 180, "position": 420, "longterm": 900}.get(strategy, 220)
    if pivot_window is None:
        pivot_window = {"swing": 5, "position": 9, "longterm": 14}.get(strategy, 6)

    sub = df.tail(lookback)
    n = len(sub)
    if n < 15:
        return [], []

    highs = sub["High"].to_numpy(dtype=float)
    lows = sub["Low"].to_numpy(dtype=float)
    closes = sub["Close"].to_numpy(dtype=float)
    volumes = sub["Volume"].to_numpy(dtype=float)
    rvols = (
        sub["RVOL20"].to_numpy(dtype=float)
        if "RVOL20" in sub.columns
        else np.ones(n, dtype=float)
    )
    atrs = (
        sub["ATR14"].to_numpy(dtype=float)
        if "ATR14" in sub.columns
        else np.full(n, max(atr, last_price * 0.015), dtype=float)
    )
    ema200_last = (
        float(sub["EMA200"].iloc[-1])
        if ("EMA200" in sub.columns and not pd.isna(sub["EMA200"].iloc[-1]))
        else None
    )

    safe_atr = max(float(atr), last_price * 0.01)

    # 1. Build 24-bin Volume Profile to detect institutional High-Volume Nodes (HVN)
    p_min, p_max = float(np.min(lows)), float(np.max(highs))
    num_bins = 24
    bin_edges = np.linspace(p_min, max(p_max, p_min + 1e-4), num_bins + 1)
    typical_prices = (highs + lows + closes) / 3.0
    bin_indices = np.clip(np.digitize(typical_prices, bin_edges) - 1, 0, num_bins - 1)
    vol_by_bin = np.zeros(num_bins, dtype=float)
    for b_idx, v in zip(bin_indices, volumes):
        vol_by_bin[b_idx] += v
    vol_70th = float(np.percentile(vol_by_bin, 70)) if np.sum(vol_by_bin) > 0 else 0.0

    def _is_hvn(price_lvl: float) -> bool:
        if vol_70th <= 0:
            return False
        b = int(np.clip(np.digitize([price_lvl], bin_edges)[0] - 1, 0, num_bins - 1))
        return bool(vol_by_bin[b] >= vol_70th)

    # 2. Extract Swing High & Swing Low pivot events with reaction power
    eff_win = min(pivot_window, max(2, n // 7))
    reaction_horizon = min(max(eff_win * 2, 8), 20)
    events: list[_PivotEvent] = []

    for i in range(eff_win, n - eff_win):
        local_atr = max(float(atrs[i]), safe_atr * 0.5, 1e-6)
        recency = 0.65 + 0.35 * (i / max(n - 1, 1))
        fwd_end = min(n, i + reaction_horizon + 1)

        if highs[i] >= np.max(highs[i - eff_win : i + eff_win + 1]):
            drop_after = highs[i] - float(np.min(lows[i:fwd_end]))
            events.append(
                _PivotEvent(
                    bar_idx=i,
                    price=float(highs[i]),
                    origin="high",
                    rvol=float(rvols[i]),
                    reaction_atr=drop_after / local_atr,
                    recency_weight=recency,
                )
            )

        if lows[i] <= np.min(lows[i - eff_win : i + eff_win + 1]):
            rally_after = float(np.max(highs[i:fwd_end])) - lows[i]
            events.append(
                _PivotEvent(
                    bar_idx=i,
                    price=float(lows[i]),
                    origin="low",
                    rvol=float(rvols[i]),
                    reaction_atr=rally_after / local_atr,
                    recency_weight=recency,
                )
            )

    # Add major range extremes (60-bar and 252-bar / 52-week High & Low) as structural anchors
    for win_bars, bonus_react in ((min(60, n), 2.5), (min(252, n), 4.0)):
        if win_bars >= 15:
            idx_hi = int(n - win_bars + np.argmax(highs[-win_bars:]))
            idx_lo = int(n - win_bars + np.argmin(lows[-win_bars:]))
            events.append(
                _PivotEvent(idx_hi, float(highs[idx_hi]), "high", 1.3, bonus_react, 1.0)
            )
            events.append(
                _PivotEvent(idx_lo, float(lows[idx_lo]), "low", 1.3, bonus_react, 1.0)
            )

    if not events:
        return [], []

    # 3. Cluster events by price proximity (calibrated to strategy width)
    tol_mult = {"swing": 0.95, "position": 1.35, "longterm": 1.85}.get(strategy, 1.05)
    pct_mult = {"swing": 0.016, "position": 0.025, "longterm": 0.035}.get(strategy, 0.018)
    tol = max(safe_atr * tol_mult, last_price * pct_mult)

    events.sort(key=lambda e: e.price)
    clusters: list[list[_PivotEvent]] = [[events[0]]]
    for ev in events[1:]:
        mean_p = float(np.mean([x.price for x in clusters[-1]]))
        if abs(ev.price - mean_p) <= tol:
            clusters[-1].append(ev)
        else:
            clusters.append([ev])

    # 4. Score each cluster (0-100) using distinct bar-separated touches, reaction, volume, polarity & EMA200
    min_bar_sep = max(eff_win, 5)
    supports: list[PriceZone] = []
    resistances: list[PriceZone] = []

    for cl in clusters:
        # Enforce minimum bar separation so the same week's anchor + pivot isn't double-counted
        by_time = sorted(cl, key=lambda e: e.bar_idx)
        distinct: list[_PivotEvent] = []
        for ev in by_time:
            if not distinct or (ev.bar_idx - distinct[-1].bar_idx) >= min_bar_sep:
                distinct.append(ev)
            else:
                # Keep the stronger reaction event
                if ev.reaction_atr > distinct[-1].reaction_atr:
                    distinct[-1] = ev

        touches = len(distinct)
        weights = np.array([max(0.5, e.reaction_atr * e.recency_weight) for e in distinct])
        center_price = float(np.average([e.price for e in distinct], weights=weights))
        band_mult = {"swing": 0.36, "position": 0.50, "longterm": 0.68}.get(strategy, 0.38)
        pct_band = {"swing": 0.007, "position": 0.011, "longterm": 0.015}.get(strategy, 0.008)
        band_half = max(safe_atr * band_mult, center_price * pct_band)
        zone_low = _round_zone(center_price - band_half)
        zone_high = _round_zone(center_price + band_half)
        origin_ts = _fmt_ts(sub.index[distinct[0].bar_idx], timeframe)
        last_ts = _fmt_ts(sub.index[distinct[-1].bar_idx], timeframe)

        origins = {e.origin for e in distinct}
        has_low = "low" in origins
        has_high = "high" in origins
        is_polarity = has_low and has_high and touches >= 2

        # Additional wick/body tests across full history for accuracy
        extra_tests = 0
        last_touch_bar = -999
        for b_i in range(n):
            if lows[b_i] <= zone_high and highs[b_i] >= zone_low:
                if (b_i - last_touch_bar) >= min_bar_sep * 2:
                    extra_tests += 1
                    last_touch_bar = b_i
        effective_touches = max(touches, min(touches + max(0, extra_tests - touches) // 2, 8))

        max_reaction = max(e.reaction_atr for e in distinct)
        avg_rvol = float(np.mean([e.rvol for e in distinct]))
        avg_recency = float(np.mean([e.recency_weight for e in distinct]))
        hvn = _is_hvn(center_price)
        ema200_conf = bool(
            ema200_last and abs(center_price - ema200_last) <= max(safe_atr * 0.9, center_price * 0.015)
        )

        # Multi-factor 0-100 Strength Score
        touch_pts = min(36.0, effective_touches * 11.0)
        reaction_pts = min(24.0, max_reaction * 4.2)
        vol_pts = (11.0 if hvn else 0.0) + min(9.0, max(0.0, (avg_rvol - 0.9) * 8.0))
        polarity_pts = 14.0 if is_polarity else 0.0
        ema_pts = 8.0 if ema200_conf else 0.0
        raw_score = (touch_pts + reaction_pts + vol_pts + polarity_pts + ema_pts) * (
            0.82 + 0.18 * avg_recency
        )
        score = int(round(max(22.0, min(99.0, raw_score))))

        if score >= 75:
            tier = "FORTRESS"
        elif score >= 52:
            tier = "STRONG"
        else:
            tier = "MODERATE"

        tags: list[BilingualText] = [
            BilingualText(
                en=f"{effective_touches}x tested",
                de=f"{effective_touches}x getestet",
            )
        ]
        if is_polarity:
            tags.append(
                BilingualText(en="Polarity Flip (S/R)", de="Rollenwechsel (S/R-Flip)")
            )
        if hvn:
            tags.append(
                BilingualText(en="High-Volume Node", de="Hohes Volumen-Cluster")
            )
        if max_reaction >= 3.5:
            tags.append(
                BilingualText(
                    en=f"Strong Bounce ({max_reaction:.1f} ATR)",
                    de=f"Starker Abprall ({max_reaction:.1f} ATR)",
                )
            )
        if ema200_conf:
            tags.append(
                BilingualText(en="EMA 200 Confluence", de="EMA-200-Konfluenz")
            )

        dist_pct = round(((center_price / last_price) - 1.0) * 100.0, 2) if last_price > 0 else 0.0

        if center_price < last_price * 0.994:
            supports.append(
                PriceZone(
                    price=_round_zone(center_price),
                    zone_low=zone_low,
                    zone_high=zone_high,
                    origin_time=origin_ts,
                    last_touch_time=last_ts,
                    touches=effective_touches,
                    strength=effective_touches,
                    strength_score=score,
                    tier=tier,
                    distance_pct=dist_pct,
                    is_polarity_flip=is_polarity,
                    is_high_volume_node=hvn,
                    ema200_confluence=ema200_conf,
                    tags=tags,
                    kind="support",
                )
            )
        elif center_price > last_price * 1.006:
            resistances.append(
                PriceZone(
                    price=_round_zone(center_price),
                    zone_low=zone_low,
                    zone_high=zone_high,
                    origin_time=origin_ts,
                    last_touch_time=last_ts,
                    touches=effective_touches,
                    strength=effective_touches,
                    strength_score=score,
                    tier=tier,
                    distance_pct=dist_pct,
                    is_polarity_flip=is_polarity,
                    is_high_volume_node=hvn,
                    ema200_confluence=ema200_conf,
                    tags=tags,
                    kind="resistance",
                )
            )

    # Keep top zones by quality, then order by proximity to current price (nearest first)
    supports.sort(key=lambda z: (z.strength_score, z.price), reverse=True)
    supports = sorted(supports[:6], key=lambda z: z.price, reverse=True)

    resistances.sort(key=lambda z: (z.strength_score, -z.price), reverse=True)
    resistances = sorted(resistances[:6], key=lambda z: z.price)

    return supports, resistances


def compute_auto_fibonacci(
    df: pd.DataFrame,
    strategy: StrategyMode = "swing",
    timeframe: str = "1d",
) -> AutoFibonacci | None:
    """
    Automatically detect the dominant Swing High & Swing Low impulse for the active strategy horizon
    and compute Fibonacci Retracements (23.6%, 38.2%, 50.0%, 61.8% Golden Pocket, 78.6%) + 127.2% Extension.
    """
    lookback = {"swing": 95, "position": 220, "longterm": 420}.get(strategy, 120)
    sub = df.tail(min(len(df), lookback))
    if len(sub) < 20:
        return None

    highs = sub["High"].to_numpy(dtype=float)
    lows = sub["Low"].to_numpy(dtype=float)
    idx_list = list(sub.index)

    hi_pos = int(np.argmax(highs))
    lo_pos = int(np.argmin(lows))
    swing_high = float(highs[hi_pos])
    swing_low = float(lows[lo_pos])
    span = swing_high - swing_low
    if span <= 0 or swing_low <= 0:
        return None

    # If low occurred before high -> UP_IMPULSE (retracements measured downward from High toward Low)
    # If high occurred before low -> DOWN_IMPULSE (recovery retracements measured upward from Low toward High)
    direction = "UP_IMPULSE" if lo_pos <= hi_pos else "DOWN_IMPULSE"
    ratios = [0.0, 0.236, 0.382, 0.500, 0.618, 0.786, 1.0, 1.272]
    levels: list[FibLevel] = []

    for r in ratios:
        if direction == "UP_IMPULSE":
            # 0% = Swing High, 61.8% = pullback 61.8% of the rally, 100% = Swing Low, 127.2% = upside extension above High
            if r <= 1.0:
                p = swing_high - r * span
                lbl = f"Fib {r*100:.1f}%"
            else:
                p = swing_low + r * span
                lbl = f"Ext {r*100:.1f}%"
        else:
            # Crash/Correction recovery: 0% = Swing Low, 50% = halfway back, 61.8% = Golden Pocket resistance, 100% = Swing High
            p = swing_low + r * span
            lbl = f"Fib {r*100:.1f}%" if r <= 1.0 else f"Ext {r*100:.1f}%"

        levels.append(
            FibLevel(
                ratio=r,
                label=lbl + (" (Golden)" if abs(r - 0.618) < 1e-4 else ""),
                price=_round_zone(p),
                is_golden_pocket=abs(r - 0.618) < 1e-4,
            )
        )

    return AutoFibonacci(
        direction=direction,
        swing_low=_round_zone(swing_low),
        swing_high=_round_zone(swing_high),
        swing_low_time=_fmt_ts(idx_list[lo_pos], timeframe),
        swing_high_time=_fmt_ts(idx_list[hi_pos], timeframe),
        levels=levels,
    )


def detect_trend_channel(
    df: pd.DataFrame,
    strategy: StrategyMode = "swing",
    timeframe: str = "1d",
) -> TrendChannel | None:
    """
    Fit a Linear Regression Trend Channel (Center Line +/- 2 StdDev) over the active strategy window,
    quantifying trend slope (%/month), trend cleanliness (R²), and current position inside the channel (0-100%).
    """
    window = {"swing": 65, "position": 150, "longterm": 260}.get(strategy, 80)
    sub = df.tail(min(len(df), window))
    m = len(sub)
    if m < 20:
        return None

    closes = sub["Close"].to_numpy(dtype=float)
    x = np.arange(m, dtype=float)
    slope, intercept = np.polyfit(x, closes, 1)
    fitted = intercept + slope * x
    residuals = closes - fitted
    std_dev = float(np.std(residuals))

    ss_res = float(np.sum(residuals**2))
    ss_tot = float(np.sum((closes - np.mean(closes)) ** 2))
    r2 = round(max(0.0, min(1.0, 1.0 - (ss_res / ss_tot))) if ss_tot > 0 else 0.0, 2)

    bars_per_month = {"1w": 4.33, "1d": 21.0, "4h": 42.0, "1h": 130.0}.get(timeframe, 21.0)
    mean_price = max(float(np.mean(closes)), 1e-6)
    slope_pct_month = round((slope * bars_per_month / mean_price) * 100.0, 2)

    if slope_pct_month >= 1.25:
        direction = "UPTREND"
    elif slope_pct_month <= -1.25:
        direction = "DOWNTREND"
    else:
        direction = "SIDEWAYS"

    band_width = max(1.85 * std_dev, mean_price * 0.015)
    y_start = float(fitted[0])
    y_end = float(fitted[-1])

    lower_end = y_end - band_width
    upper_end = y_end + band_width
    pos_pct = (
        round(((float(closes[-1]) - lower_end) / max(upper_end - lower_end, 1e-6)) * 100.0, 1)
    )
    pos_pct = max(0.0, min(100.0, pos_pct))

    t_start = _fmt_ts(sub.index[0], timeframe)
    t_end = _fmt_ts(sub.index[-1], timeframe)

    dir_de = {"UPTREND": "Aufwärtstrend-Kanal", "DOWNTREND": "Abwärtstrend-Kanal", "SIDEWAYS": "Seitwärts-Kanal"}[direction]
    dir_en = {"UPTREND": "Uptrend Channel", "DOWNTREND": "Downtrend Channel", "SIDEWAYS": "Sideways Channel"}[direction]

    summary = BilingualText(
        en=f"{dir_en} ({slope_pct_month:+.1f}%/mo · R² {int(r2*100)}% · Pos {pos_pct:.0f}%)",
        de=f"{dir_de} ({slope_pct_month:+.1f} %/Mo. · R² {int(r2*100)} % · Kanal-Pos. {pos_pct:.0f} %)",
    )

    return TrendChannel(
        direction=direction,
        slope_pct_per_month=slope_pct_month,
        r_squared=r2,
        channel_position_pct=pos_pct,
        summary=summary,
        center_line=[
            LinePoint(time=t_start, value=_round_zone(y_start)),
            LinePoint(time=t_end, value=_round_zone(y_end)),
        ],
        upper_line=[
            LinePoint(time=t_start, value=_round_zone(y_start + band_width)),
            LinePoint(time=t_end, value=_round_zone(upper_end)),
        ],
        lower_line=[
            LinePoint(time=t_start, value=_round_zone(y_start - band_width)),
            LinePoint(time=t_end, value=_round_zone(lower_end)),
        ],
    )
