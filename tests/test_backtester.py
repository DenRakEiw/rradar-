from __future__ import annotations

import numpy as np
import pandas as pd

from rradar.ai.guardrails import build_guardrails
from rradar.engine.backtester import run_walk_forward_backtest
from rradar.models import BilingualText, TradeTicket


def test_walk_forward_backtest_runs_cleanly():
    rng = np.random.default_rng(7)
    n = 260
    dates = pd.date_range("2025-01-01", periods=n, freq="B")
    # Uptrend with periodic pullbacks
    base = np.linspace(50.0, 95.0, n) + 5.5 * np.sin(np.linspace(0, 10 * np.pi, n))
    close = np.maximum(10.0, base + rng.normal(0, 0.4, n))
    open_p = close - rng.normal(0, 0.3, n)
    high = np.maximum(open_p, close) + 1.2
    low = np.minimum(open_p, close) - 1.2
    vol = rng.integers(500_000, 3_000_000, n).astype(float)

    df = pd.DataFrame(
        {"Open": open_p, "High": high, "Low": low, "Close": close, "Volume": vol},
        index=dates,
    )
    res = run_walk_forward_backtest(df, symbol="TEST", period_label="1Y", min_rr=1.8)
    assert res.symbol == "TEST"
    assert len(res.equity_curve) > 100
    assert res.max_drawdown_pct >= 0.0


def test_hkex_and_earnings_guardrails():
    dummy_ticket = TradeTicket(
        setup_type="TREND_PULLBACK",
        actionable=True,
        score=80,
        entry=80.0,
        stop_loss=74.0,
        target_1=90.0,
        target_2=98.0,
        rr_ratio=3.0,
        rr_target_1=1.67,
        breakeven_winrate_pct=25.0,
        optimal_pullback_entry=80.0,
        shares=16,
        position_value=1280.0,
        position_pct=12.8,
        risk_amount=96.0,
        reward_amount=288.0,
        atr=3.8,
        atr_pct=4.75,
        summary=BilingualText(en="Test", de="Test"),
    )
    guards = build_guardrails(
        symbol="9880.HK",
        last_price=80.0,
        ema200=55.0,
        ticket=dummy_ticket,
        days_to_earnings=3,
        earnings_date="2026-12-22",
    )
    codes = {g.code for g in guards}
    assert "EARNINGS_IMMINENT" in codes
    assert "HKEX_SPREAD_WINDOW" in codes
    assert "HIGH_VOLATILITY" in codes
    assert "ASYMMETRY_STRONG" in codes
