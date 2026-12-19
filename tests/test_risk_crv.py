from __future__ import annotations

import pytest
from rradar.engine.risk import calculate_risk_metrics
from rradar.models import PriceZone


def _mk_zone(price: float, kind: str, score: int = 70) -> PriceZone:
    return PriceZone(
        price=price,
        zone_low=price - 0.5,
        zone_high=price + 0.5,
        touches=3,
        strength=3,
        strength_score=score,
        tier="STRONG",
        kind=kind,
    )


def test_crv_and_position_size_1pct_rule():
    supports = [_mk_zone(96.0, "support", 75)]
    resistances = [
        _mk_zone(108.0, "resistance", 65),
        _mk_zone(116.0, "resistance", 80),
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
        strategy="swing",
    )

    assert res["entry"] == 100.0
    assert res["stop_loss"] < 96.0
    assert res["target_1"] == 108.0
    assert res["target_2"] == 116.0

    expected_rr = round((116.0 - 100.0) / (100.0 - res["stop_loss"]), 2)
    assert res["rr_ratio"] == pytest.approx(expected_rr, abs=0.02)
    assert res["risk_amount"] <= 100.01
    assert res["shares"] > 0


def test_max_position_cap_enforced():
    supports = [_mk_zone(99.0, "support")]
    resistances = [_mk_zone(110.0, "resistance")]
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
    supports = [_mk_zone(96.0, "support")]
    resistances = [
        _mk_zone(103.0, "resistance"),
        _mk_zone(105.0, "resistance"),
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
    opt_rr = (res["target_2"] - res["optimal_pullback_entry"]) / (
        res["optimal_pullback_entry"] - res["stop_loss"]
    )
    assert opt_rr == pytest.approx(2.5, abs=0.05)


def test_longterm_tranche_2_generated():
    supports = [_mk_zone(94.0, "support", 82), _mk_zone(86.0, "support", 90)]
    resistances = [_mk_zone(120.0, "resistance", 75)]
    res = calculate_risk_metrics(
        last_price=100.0,
        atr=2.2,
        supports=supports,
        resistances=resistances,
        strategy="longterm",
        ema200=92.0,
        high_52w=125.0,
    )
    assert res["tranche_2_entry"] is not None
    assert res["stop_loss"] < res["tranche_2_entry"] < res["entry"]
