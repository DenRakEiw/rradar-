from __future__ import annotations

import numpy as np
import pandas as pd

from rradar.models import PriceZone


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


def _cluster_levels(levels: list[float], tolerance: float) -> list[tuple[float, int]]:
    """Cluster nearby pivot prices within tolerance; returns (mean_price, touch_count)."""
    if not levels:
        return []
    sorted_lvls = sorted(levels)
    clusters: list[list[float]] = [[sorted_lvls[0]]]
    for price in sorted_lvls[1:]:
        if abs(price - float(np.mean(clusters[-1]))) <= tolerance:
            clusters[-1].append(price)
        else:
            clusters.append([price])
    return [(float(np.mean(c)), len(c)) for c in clusters]


def detect_support_resistance(
    df: pd.DataFrame,
    last_price: float,
    atr: float,
    lookback: int = 180,
    pivot_window: int = 6,
) -> tuple[list[PriceZone], list[PriceZone]]:
    """Detect major structural fractal support & resistance zones around current price."""
    sub = df.tail(lookback)
    highs = sub["High"].to_numpy(dtype=float)
    lows = sub["Low"].to_numpy(dtype=float)
    n = len(sub)

    pivot_highs: list[float] = []
    pivot_lows: list[float] = []

    eff_win = min(pivot_window, max(2, n // 8))
    for i in range(eff_win, n - eff_win):
        h_slice = highs[i - eff_win : i + eff_win + 1]
        l_slice = lows[i - eff_win : i + eff_win + 1]
        if highs[i] >= np.max(h_slice):
            pivot_highs.append(float(highs[i]))
        if lows[i] <= np.min(l_slice):
            pivot_lows.append(float(lows[i]))

    # Include 30-bar and 90-bar swing range extremes as structural anchors
    if n >= 30:
        pivot_highs.append(float(np.max(highs[-30:])))
        pivot_lows.append(float(np.min(lows[-30:])))
    if n >= 90:
        pivot_highs.append(float(np.max(highs[-90:])))
        pivot_lows.append(float(np.min(lows[-90:])))

    tol = max(atr * 1.05, last_price * 0.018)
    sup_clusters = _cluster_levels(pivot_lows, tol)
    res_clusters = _cluster_levels(pivot_highs, tol)

    supports: list[PriceZone] = [
        PriceZone(price=round(p, 4), strength=t, kind="support")
        for p, t in sup_clusters
        if p < last_price * 0.995
    ]
    resistances: list[PriceZone] = [
        PriceZone(price=round(p, 4), strength=t, kind="resistance")
        for p, t in res_clusters
        if p > last_price * 1.005
    ]

    # Nearest support first (descending), nearest resistance first (ascending)
    supports.sort(key=lambda z: z.price, reverse=True)
    resistances.sort(key=lambda z: z.price)

    return supports[:5], resistances[:5]
