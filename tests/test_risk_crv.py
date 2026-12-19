from __future__ import annotations

import pytest
from rradar.engine.risk import calculate_risk_metrics
from rradar.models import PriceZone


def test_crv_and_position_size_1pct_rule():
    supports = [PriceZone(price=96.0, strength=3, kind="support")]
    resistances = [
        PriceZone(price=108.0, strength=2, kind="resistance"),
        PriceZone(price=116.0, strength=3, kind="resistance"),
    ]
    res = calculate_risk_metrics(
        last_price=100.0,
        atr=2.0,
        supports=supports,
        resistances=resistances,
        account_size=10000.0,
        risk_pct=1.0,
        max_position_pct=50.0,
        min_rr=2.0,
    )

    assert res["entry"] == 100.0
    assert res["stop_loss"] < 96.0
    assert res["target_1"] == 108.0
    assert res["target_2"] == 116.0

    expected_rr = round((116.0 - 100.0) / (100.0 - res["stop_loss"]), 2)
    assert res["rr_ratio"] == pytest.approx(expected_rr, abs=0.02)

    # Risk amount must never exceed 1% of 10,000 = 100.0
    assert res["risk_amount"] <= 100.01
    assert res["shares"] > 0


def test_max_position_cap_enforced():
    # Very tight stop would suggest huge share count, but 20% position cap must cap at 2,000 / 100 = 20 shares
    supports = [PriceZone(price=99.0, strength=2, kind="support")]
    resistances = [PriceZone(price=110.0, strength=2, kind="resistance")]
    res = calculate_risk_metrics(
        last_price=100.0,
        atr=0.8,
        supports=supports,
        resistances=resistances,
        account_size=10000.0,
        risk_pct=2.0,
        max_position_pct=20.0,
        min_rr=2.0,
    )
    assert res["shares"] <= 20
    assert res["position_value"] <= 2000.01


def test_optimal_pullback_formula_when_rr_low():
    # Tight overhead resistance at 103 & 105 with stop near 95 -> current R:R = 5 / 5 = 1.0 (< 2.5)
    supports = [PriceZone(price=96.0, strength=2, kind="support")]
    resistances = [
        PriceZone(price=103.0, strength=2, kind="resistance"),
        PriceZone(price=105.0, strength=2, kind="resistance"),
    ]
    res = calculate_risk_metrics(
        last_price=100.0,
        atr=2.0,
        supports=supports,
        resistances=resistances,
        min_rr=2.5,
    )
    assert res["rr_ratio"] < 2.5
    assert res["optimal_pullback_entry"] < res["entry"]
    # At optimal_pullback_entry, R:R to target_2 against stop_loss equals ~2.5
    opt_rr = (res["target_2"] - res["optimal_pullback_entry"]) / (
        res["optimal_pullback_entry"] - res["stop_loss"]
    )
    assert opt_rr == pytest.approx(2.5, abs=0.05)
