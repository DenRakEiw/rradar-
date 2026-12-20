from __future__ import annotations

from pathlib import Path

from rradar.portfolio import (
    build_portfolio_overview,
    classify_holding,
    delete_holding,
    export_holdings_csv,
    get_cash_eur,
    import_csv_to_sqlite,
    set_cash_eur,
    upsert_holding_manual,
)


def test_classify_holding_asset_types_and_adr_regions() -> None:
    atype, sec, reg = classify_holding("US8740391003", "TSM", "Taiwan Semiconductor", "STOCK")
    assert atype == "STOCK"
    assert "Semiconductors" in sec.en
    assert "Taiwan" in reg.en

    atype_etf, sec_etf, reg_etf = classify_holding("IE00BFY0GT14", "SPPW.DE", "SPDR MSCI World UCITS ETF", "FUND")
    assert atype_etf == "ETF"
    assert "ETF" in sec_etf.en
    assert "Global" in reg_etf.en

    atype_gold, _, reg_gold = classify_holding("DE000EWG2LD7", "EWG2.SG", "EUWAX Gold II", "STOCK")
    assert atype_gold == "COMMODITY"
    assert "Gold" in reg_gold.en


def test_portfolio_overview_daily_pnl_allocations_cash_and_tax_shield(tmp_path: Path) -> None:
    db_file = tmp_path / "synthetic_test.db"
    csv_sample = (
        "ISIN;Ticker;Name;Typ;Stück;Einstandskurs;Dividenden\n"
        "US67066G1040;NVDA;NVIDIA Corp;STOCK;10;100.00;12.50\n"
        "US01609W1027;BABA;Alibaba ADR;STOCK;20;90.00;0.00\n"
        "IE00BFY0GT14;SPPW.DE;SPDR MSCI World;ETF;50;40.00;0.00\n"
    )
    res = import_csv_to_sqlite(csv_sample, db_path=db_file)
    assert res["positions_imported"] == 3

    set_cash_eur(500.0, db_path=db_file)
    assert get_cash_eur(db_path=db_file) == 500.0

    fake_quotes = {
        "NVDA": {"price_eur": 150.0, "prev_close_eur": 145.0, "day_change_pct": 3.45, "currency": "USD"},
        "BABA": {"price_eur": 75.0, "prev_close_eur": 77.0, "day_change_pct": -2.60, "currency": "USD"},
        "SPPW.DE": {"price_eur": 44.0, "prev_close_eur": 43.5, "day_change_pct": 1.15, "currency": "EUR"},
    }

    ov = build_portfolio_overview(db_path=db_file, quote_map_override=fake_quotes)
    assert ov["count"] == 3
    # Market values: NVDA=1500, BABA=1500, SPPW=2200 => 5200 EUR; + 500 cash = 5700 EUR wealth
    assert ov["total_market_value_eur"] == 5200.0
    assert ov["total_wealth_eur"] == 5700.0
    # Invested: NVDA=1000, BABA=1800, SPPW=2000 => 4800 EUR => Total PnL = +400 EUR
    assert ov["total_invested_eur"] == 4800.0
    assert ov["total_pnl_eur"] == 400.0
    # Day PnL: NVDA = 10*(+5)=+50, BABA = 20*(-2)=-40, SPPW = 50*(+0.5)=+25 => +35 EUR
    assert ov["day_pnl_eur"] == 35.0
    # Loss harvest pot (red STOCK only): BABA = 1500 - 1800 = -300 EUR
    assert ov["loss_harvest_pot_eur"] == -300.0
    assert ov["tax_shield_est_eur"] == round(300.0 * 0.26375, 2)
    assert ov["total_dividends_eur"] == 12.50
    assert ov["total_return_eur"] == 412.50

    # 4-way pie chart allocations exist and sum to ~100%
    for mode in ("by_position", "by_asset_class", "by_sector", "by_region"):
        slices = ov["allocations"][mode]
        assert len(slices) >= 2
        total_w = sum(s["weight_pct"] for s in slices)
        assert 99.5 <= total_w <= 100.5

    # Manual upsert, CSV export & delete
    upsert_holding_manual("DE0007037129", "RWE.DE", "RWE AG", 5, 32.0, "STOCK", db_path=db_file)
    exported = export_holdings_csv(db_path=db_file)
    assert "RWE.DE" in exported
    assert delete_holding("DE0007037129", db_path=db_file) is True


def test_presets_clean_thematic_separation_and_byd_alias() -> None:
    from rradar.config import WATCHLIST_PRESETS, get_display_symbol, resolve_symbol_alias

    assert len(WATCHLIST_PRESETS) >= 13
    assert resolve_symbol_alias("BYD") == "1211.HK"
    assert resolve_symbol_alias("UBTECH") == "9880.HK"
    assert get_display_symbol("1211.HK") == "BYD"
    assert get_display_symbol("9880.HK") == "UBTECH"

    # Robotics preset must be pure-play (no GOOGL/NVDA filler)
    rob = WATCHLIST_PRESETS["robotics_ai"]["symbols"]
    assert "GOOGL" not in rob
    assert "NVDA" not in rob
    assert "UBTECH" in rob

    # China/Asia preset uses BYD directly without duplicate BABA+9988.HK
    china = WATCHLIST_PRESETS["china_asia_tech"]["symbols"]
    assert "BYD" in china
    assert not ("BABA" in china and "9988.HK" in china)

    for key, preset in WATCHLIST_PRESETS.items():
        assert "category" in preset and "label" in preset and "desc" in preset
        syms = preset["symbols"]
        assert len(syms) >= 8, f"Preset {key} too small"
        assert len(syms) == len(set(syms)), f"Duplicate symbols in {key}"


def test_holding_plan_multi_step_sell_rebuy_survives_csv_reimport(tmp_path: Path) -> None:
    from rradar.portfolio import save_holding_plan, update_holding_plan_action

    db_file = tmp_path / "plans_test.db"
    csv_sample = (
        "ISIN;Ticker;Name;Typ;Stück;Einstandskurs\n"
        "US67066G1040;NVDA;NVIDIA Corp;STOCK;100;120.00\n"
    )
    import_csv_to_sqlite(csv_sample, db_path=db_file)

    res = save_holding_plan(
        isin="US67066G1040",
        ticker="NVDA",
        action="SELL_REBUY",
        notes="Keep 50 core, trade 50 in steps",
        steps=[
            {"side": "SELL", "shares": 25, "target_price_eur": 170.0, "order_placed": True, "note": "Step 1"},
            {"side": "SELL", "shares": 25, "target_price_eur": 185.0, "order_placed": False, "note": "Step 2"},
            {"side": "BUY", "shares": 20, "target_price_eur": 130.0, "order_placed": False, "note": "Rebuy dip"},
        ],
        db_path=db_file,
    )
    assert res["steps_saved"] == 3

    # Re-import updated CSV -> saved plan & steps must survive intact!
    import_csv_to_sqlite(csv_sample, db_path=db_file)

    ov = build_portfolio_overview(
        db_path=db_file,
        quote_map_override={"NVDA": {"price_eur": 168.0, "prev_close_eur": 165.0, "day_change_pct": 1.82, "currency": "USD"}},
    )
    assert ov["active_plans_count"] == 1
    assert ov["planned_sell_proceeds_eur"] == 25 * 170.0 + 25 * 185.0
    assert ov["planned_buy_cost_eur"] == 20 * 130.0

    nv = ov["holdings"][0]
    assert nv["plan_action"] == "SELL_REBUY"
    assert len(nv["plan_steps"]) == 3
    # At 168 EUR, 170 EUR sell target is within 3.5% (+1.19%) -> near_trigger = True!
    assert nv["plan_steps"][0]["near_trigger"] is True
    assert nv["plan_steps"][0]["est_pnl_eur"] == 25 * (170.0 - 120.0)

    update_holding_plan_action("US67066G1040", "HOLD", ticker="NVDA", db_path=db_file)
