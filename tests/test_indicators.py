from __future__ import annotations

import numpy as np
import pandas as pd

from rradar.engine.indicators import compute_indicators, detect_support_resistance
from rradar.engine.setups import evaluate_setup


def _make_sample_df(n: int = 280) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    dates = pd.date_range("2025-01-01", periods=n, freq="B")
    trend = np.linspace(95.0, 145.0, n) + 8.0 * np.sin(np.linspace(0, 8 * np.pi, n))
    close = trend + rng.normal(0, 0.5, n)
    open_p = close - rng.normal(0, 0.4, n)
    high = np.maximum(open_p, close) + rng.uniform(0.4, 1.8, n)
    low = np.minimum(open_p, close) - rng.uniform(0.4, 1.8, n)
    vol = rng.integers(800_000, 3_500_000, n).astype(float)
    return pd.DataFrame(
        {"Open": open_p, "High": high, "Low": low, "Close": close, "Volume": vol},
        index=dates,
    )


def test_compute_indicators_columns_and_bounds():
    df = _make_sample_df(160)
    out = compute_indicators(df)

    for col in ["EMA20", "EMA50", "EMA200", "RSI14", "MACD", "MACD_HIST", "ATR14", "RVOL20"]:
        assert col in out.columns

    assert out["RSI14"].between(0.0, 100.0).all()
    assert (out["ATR14"] > 0.0).all()
    assert not out["EMA20"].isna().any()


def test_multi_factor_support_resistance_scores_and_tiers():
    df = compute_indicators(_make_sample_df(280))
    last_close = float(df["Close"].iloc[-1])
    atr = float(df["ATR14"].iloc[-1])

    for strat in ("swing", "position", "longterm"):
        supports, resistances = detect_support_resistance(df, last_close, atr, strategy=strat)
        for s in supports:
            assert s.price < last_close
            assert s.zone_low <= s.price <= s.zone_high
            assert 0 <= s.strength_score <= 100
            assert s.tier in ("FORTRESS", "STRONG", "MODERATE")
            assert len(s.tags) >= 1
        for r in resistances:
            assert r.price > last_close
            assert r.zone_low <= r.price <= r.zone_high
            assert 0 <= r.strength_score <= 100

        if len(supports) >= 2:
            assert supports[0].price >= supports[1].price
        if len(resistances) >= 2:
            assert resistances[0].price <= resistances[1].price


def test_all_three_strategy_modes_evaluate_cleanly():
    df = compute_indicators(_make_sample_df(280))
    last_close = float(df["Close"].iloc[-1])
    atr = float(df["ATR14"].iloc[-1])

    tickets = {}
    for strat in ("swing", "position", "longterm"):
        sup, res = detect_support_resistance(df, last_close, atr, strategy=strat)
        _, ticket = evaluate_setup(df, sup, res, strategy=strat)
        assert ticket.strategy == strat
        assert 0 <= ticket.score <= 100
        assert ticket.stop_loss < ticket.entry < ticket.target_1 < ticket.target_2
        tickets[strat] = ticket

    # Long-term stops give wider structural room than short-term swing stops
    assert (tickets["longterm"].entry - tickets["longterm"].stop_loss) >= (
        tickets["swing"].entry - tickets["swing"].stop_loss
    )
