from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
import pytest

from rradar.engine.indicators import (
    compute_auto_fibonacci,
    compute_indicators,
    detect_trend_channel,
)
from rradar.portfolio import import_csv_to_sqlite, list_holdings_raw


def _uptrend_df(n: int = 120) -> pd.DataFrame:
    dates = pd.date_range("2026-01-01", periods=n, freq="B")
    close = np.linspace(100.0, 160.0, n)
    return pd.DataFrame(
        {
            "Open": close - 0.5,
            "High": close + 1.0,
            "Low": close - 1.0,
            "Close": close,
            "Volume": np.full(n, 1_000_000.0),
        },
        index=dates,
    )


def test_auto_fibonacci_levels_and_golden_pocket():
    df = compute_indicators(_uptrend_df(120))
    fib = compute_auto_fibonacci(df, strategy="swing", timeframe="1d")
    assert fib is not None
    assert fib.direction == "UP_IMPULSE"
    assert fib.swing_high > fib.swing_low
    golden = [lv for lv in fib.levels if lv.is_golden_pocket]
    assert len(golden) == 1
    expected_gp = fib.swing_high - 0.618 * (fib.swing_high - fib.swing_low)
    assert golden[0].price == pytest.approx(expected_gp, abs=0.05)


def test_trend_channel_regression_uptrend():
    df = compute_indicators(_uptrend_df(120))
    ch = detect_trend_channel(df, strategy="swing", timeframe="1d")
    assert ch is not None
    assert ch.direction == "UPTREND"
    assert ch.r_squared > 0.95
    assert len(ch.center_line) == 2
    assert ch.upper_line[1].value > ch.center_line[1].value > ch.lower_line[1].value


def test_fifo_sqlite_csv_import_isolated(tmp_path: Path):
    db_file = tmp_path / "test_pf.db"
    synthetic_csv = (
        '"datetime","date","category","type","asset_class","name","symbol","shares","price","amount","fee"\n'
        '"2026-01-10T10:00:00Z","2026-01-10","TRADING","BUY","STOCK","DemoCorp","US5949181045","10","100.0","-1000.0","-1.0"\n'
        '"2026-02-10T10:00:00Z","2026-02-10","TRADING","BUY","STOCK","DemoCorp","US5949181045","10","200.0","-2000.0","-1.0"\n'
        '"2026-03-10T10:00:00Z","2026-03-10","TRADING","SELL","STOCK","DemoCorp","US5949181045","-10","250.0","2500.0","-1.0"\n'
    )
    res = import_csv_to_sqlite(synthetic_csv, db_path=db_file)
    assert res["positions_imported"] == 1
    rows = list_holdings_raw(db_path=db_file)
    assert len(rows) == 1
    # Under FIFO, first 10 @ ~100.10 were sold, leaving second lot of 10 @ ~200.10!
    assert rows[0]["shares"] == 10.0
    assert rows[0]["buy_in_eur"] == pytest.approx(200.1, abs=0.05)
