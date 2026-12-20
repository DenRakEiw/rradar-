from __future__ import annotations

import numpy as np
import pandas as pd

from rradar.ai.analyst import _extract_json_dict, fetch_openrouter_models
from rradar.engine.buy_zones import detect_potential_buy_zones
from rradar.engine.indicators import compute_indicators, detect_support_resistance


def _sample_uptrend_df(n: int = 260) -> pd.DataFrame:
    rng = np.random.default_rng(19)
    dates = pd.date_range("2025-01-01", periods=n, freq="B")
    base = np.linspace(80.0, 150.0, n) + 9.0 * np.sin(np.linspace(0, 8 * np.pi, n))
    close = base + rng.normal(0, 0.5, n)
    open_p = close - rng.normal(0, 0.3, n)
    high = np.maximum(open_p, close) + 1.4
    low = np.minimum(open_p, close) - 1.4
    vol = rng.integers(900_000, 3_500_000, n).astype(float)
    return pd.DataFrame(
        {"Open": open_p, "High": high, "Low": low, "Close": close, "Volume": vol},
        index=dates,
    )


def test_potential_buy_zones_detected_for_all_strategies():
    df = compute_indicators(_sample_uptrend_df(260))
    last_close = float(df["Close"].iloc[-1])
    atr = float(df["ATR14"].iloc[-1])

    for strat in ("swing", "position", "longterm"):
        sup, res = detect_support_resistance(df, last_close, atr, strategy=strat)
        zones = detect_potential_buy_zones(df, sup, res, strategy=strat)
        assert len(zones) >= 1
        for s_item in sup + res:
            assert s_item.origin_time is not None
            assert s_item.zone_low < s_item.zone_high
        for z in zones:
            assert z.zone_low <= z.entry_price <= z.zone_high
            assert z.origin_time is not None
            assert z.stop_loss < z.zone_low
            assert z.entry_price < z.target_1 < z.target_2
            assert z.rr_ratio > 0
            assert z.status in ("IN_ZONE", "APPROACHING", "LIMIT_WAIT")

        if len(zones) == 2:
            assert zones[0].entry_price > zones[1].entry_price


def test_openrouter_models_and_json_parser():
    models = fetch_openrouter_models(live_refresh=False)
    providers = {m["provider"] for m in models}
    assert {"Google", "Anthropic", "OpenAI"}.issubset(providers)

    wrapped = '```json\n{"verdict":"LIMIT_ORDER","recommended_zone":"ZONE_1","headline":{"en":"ok","de":"ok"}}\n```'
    parsed = _extract_json_dict(wrapped)
    assert parsed["verdict"] == "LIMIT_ORDER"
    assert parsed["recommended_zone"] == "ZONE_1"
