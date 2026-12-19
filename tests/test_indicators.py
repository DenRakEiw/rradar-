from __future__ import annotations

import numpy as np
import pandas as pd

from rradar.engine.indicators import compute_indicators, detect_support_resistance


def _make_sample_df(n: int = 120) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    dates = pd.date_range("2026-01-01", periods=n, freq="B")
    trend = np.linspace(100.0, 140.0, n) + 4.0 * np.sin(np.linspace(0, 6 * np.pi, n))
    close = trend + rng.normal(0, 0.5, n)
    open_p = close - rng.normal(0, 0.4, n)
    high = np.maximum(open_p, close) + rng.uniform(0.3, 1.5, n)
    low = np.minimum(open_p, close) - rng.uniform(0.3, 1.5, n)
    vol = rng.integers(800_000, 2_500_000, n).astype(float)
    return pd.DataFrame(
        {"Open": open_p, "High": high, "Low": low, "Close": close, "Volume": vol},
        index=dates,
    )


def test_compute_indicators_columns_and_bounds():
    df = _make_sample_df(120)
    out = compute_indicators(df)

    for col in ["EMA20", "EMA50", "EMA200", "RSI14", "MACD", "MACD_HIST", "ATR14", "RVOL20"]:
        assert col in out.columns

    assert out["RSI14"].between(0.0, 100.0).all()
    assert (out["ATR14"] > 0.0).all()
    assert not out["EMA20"].isna().any()


def test_detect_support_resistance_ordering():
    df = compute_indicators(_make_sample_df(150))
    last_close = float(df["Close"].iloc[-1])
    atr = float(df["ATR14"].iloc[-1])
    supports, resistances = detect_support_resistance(df, last_close, atr)

    for s in supports:
        assert s.price < last_close
        assert s.kind == "support"
    for r in resistances:
        assert r.price > last_close
        assert r.kind == "resistance"

    # Nearest support first (descending), nearest resistance first (ascending)
    if len(supports) >= 2:
        assert supports[0].price >= supports[1].price
    if len(resistances) >= 2:
        assert resistances[0].price <= resistances[1].price
