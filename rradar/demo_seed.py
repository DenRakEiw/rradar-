from __future__ import annotations

from pathlib import Path
from typing import Any

from rradar.portfolio import (
    _get_conn,
    get_active_db_path,
    save_holding_plan,
    set_cash_eur,
    set_meta_float,
    upsert_holding_manual,
    upsert_schedule_item,
    upsert_wishlist_item,
)


def seed_demo_portfolio(db_path: Path | None = None, force: bool = True) -> dict[str, Any]:
    """
    Populate a 100% fictional ~50,000 EUR showcase portfolio for `--demo` mode,
    screenshots, and first-time open-source evaluation.
    """
    target_db = get_active_db_path(db_path)
    conn = _get_conn(target_db)
    try:
        existing = int(conn.execute("SELECT COUNT(*) AS c FROM holdings").fetchone()["c"])
        if existing > 0 and not force:
            return {"seeded": False, "reason": "non_empty", "count": existing, "db_path": str(target_db)}

        for tbl in ("holdings", "holding_plans", "holding_plan_steps", "wishlist", "execution_schedule", "portfolio_meta"):
            conn.execute(f"DELETE FROM {tbl}")
        conn.commit()
    finally:
        conn.close()

    # Fictional ~50k EUR international sample holdings (round showcase numbers)
    fictional_holdings = [
        ("IE00B4L5Y983", "EUNL.DE", "iShares Core MSCI World UCITS ETF", 115, 84.50, "ETF", 0.0),
        ("US0378331005", "AAPL", "Apple Inc.", 28, 174.00, "STOCK", 86.40),
        ("NL0010273215", "ASML.AS", "ASML Holding N.V.", 9, 640.00, "STOCK", 112.50),
        ("DE0007236101", "SIE.DE", "Siemens AG", 24, 158.00, "STOCK", 198.00),
        ("US92826C8394", "V", "Visa Inc.", 15, 242.00, "STOCK", 64.20),
        ("US46120E6023", "ISRG", "Intuitive Surgical Inc.", 8, 360.00, "STOCK", 0.0),
        ("DE0007164600", "SAP.DE", "SAP SE", 14, 182.00, "STOCK", 89.40),
        ("US22788C1053", "CRWD", "CrowdStrike Holdings", 10, 290.00, "STOCK", 0.0),
        ("DK0062498333", "NOVO-B.CO", "Novo Nordisk B", 32, 98.00, "STOCK", 74.00),
        ("US6541061031", "NKE", "Nike Inc.", 25, 82.00, "STOCK", 60.00),
    ]

    for isin, ticker, name, shares, buy_in, aclass, div_eur in fictional_holdings:
        upsert_holding_manual(
            isin_or_symbol=isin,
            ticker=ticker,
            name=name,
            shares=shares,
            buy_in_eur=buy_in,
            asset_class=aclass,
            dividends_eur=div_eur,
            db_path=target_db,
        )

    set_cash_eur(5250.00, db_path=target_db)
    set_meta_float("all_time_dividends_eur", 684.50, db_path=target_db)
    set_meta_float("dividend_payouts_count", 34, db_path=target_db)
    set_meta_float("all_time_interest_eur", 310.00, db_path=target_db)

    # Fictional multi-step HOLD / REBUY / SELL plans
    save_holding_plan(
        "IE00B4L5Y983",
        "HOLD",
        [],
        notes="Core 90% · Global ETF Anchor (0 Sell-Limit · Monthly Savings Plan)",
        ticker="EUNL.DE",
        db_path=target_db,
    )
    save_holding_plan(
        "US0378331005",
        "HOLD",
        [],
        notes="Core 90% · Long-Term Compounder (Story-Hold · 0 Sell-Limit)",
        ticker="AAPL",
        db_path=target_db,
    )
    save_holding_plan(
        "NL0010273215",
        "REBUY",
        [{"side": "BUY", "shares": 3, "target_price_eur": 610.00, "order_placed": False, "note": "🔔 Price Alarm: Add in Fortress Support Zone 1"}],
        notes="Core 90% · EUV Lithography Monopoly · Dip-Rebuy @ 610 €",
        ticker="ASML.AS",
        db_path=target_db,
    )
    save_holding_plan(
        "US46120E6023",
        "REBUY",
        [{"side": "BUY", "shares": 3, "target_price_eur": 372.00, "order_placed": False, "note": "🔔 Price Alarm: Pullback into Buy Zone 1"}],
        notes="Core 90% · Surgical Robotics Leader · Add on Pullback",
        ticker="ISRG",
        db_path=target_db,
    )
    save_holding_plan(
        "DE0007164600",
        "SELL",
        [{"side": "SELL", "shares": 5, "target_price_eur": 268.00, "order_placed": True, "note": "1Y Limit-Sell before R1 Fortress Wall"}],
        notes="Welle B · Partial Profit Lock above Resistance",
        ticker="SAP.DE",
        db_path=target_db,
    )
    save_holding_plan(
        "US22788C1053",
        "SELL",
        [{"side": "SELL", "shares": 4, "target_price_eur": 395.00, "order_placed": False, "note": "Trim 40% before upper Resistance"}],
        notes="Welle B · Tactical Momentum Trim",
        ticker="CRWD",
        db_path=target_db,
    )
    save_holding_plan(
        "US6541061031",
        "SELL",
        [{"side": "SELL", "shares": 25, "target_price_eur": 72.50, "order_placed": False, "note": "Tax-Loss Harvest -> Rotate into Core ETF"}],
        notes="Welle A · Tax-Loss Harvest Candidate",
        ticker="NKE",
        db_path=target_db,
    )

    # Fictional Wishlist items
    demo_wishlist = [
        ("SYM", "Symbotic Inc.", "NEW", "90% Core · Warehouse Robotics", 2400.0, 26.20, 28.40, 27.10, 22.00, 24.00, 23.00, 20.50, 39.00, "🔔 Watch Fortress Support Zone 1 (R:R 4.6:1)"),
        ("VVSM.DE", "VanEck Semiconductor UCITS ETF", "NEW", "90% Core · Sector Pullback Basket", 3000.0, 72.00, 75.50, 73.50, 63.00, 66.00, 64.50, 0.0, 0.0, "🔔 Deploy cash reserve on -15% Semi pullback"),
        ("BRK-B", "Berkshire Hathaway Inc. (B)", "NEW", "90% Core · Defensive Value Anchor", 2800.0, 405.00, 418.00, 410.00, 382.00, 394.00, 388.00, 0.0, 0.0, "Low-Beta fortress balance sheet"),
        ("ASML.AS", "ASML Holding N.V.", "ADD", "90% Core · Monopoly Top-Up", 1830.0, 600.00, 622.00, 610.00, 545.00, 568.00, 555.00, 0.0, 0.0, "Add +3 shares on pullback into Buy Zone 1"),
        ("PLTR", "Palantir Technologies Inc.", "SPEC", "10% Speculative · AI Software Swing", 1500.0, 54.00, 58.00, 55.80, 46.00, 49.50, 47.50, 49.20, 78.00, "Strict 10% sleeve setup with hard Stop-Loss"),
    ]
    for sym, name, intent, theme, budget, z1l, z1h, lim1, z2l, z2h, lim2, sl, tp, note in demo_wishlist:
        upsert_wishlist_item(
            symbol=sym,
            name=name,
            intent=intent,
            theme=theme,
            target_budget_eur=budget,
            zone1_low_eur=z1l,
            zone1_high_eur=z1h,
            limit1_eur=lim1,
            zone2_low_eur=z2l,
            zone2_high_eur=z2h,
            limit2_eur=lim2,
            stop_loss_eur=sl,
            target_sell_eur=tp,
            notes=note,
            db_path=target_db,
        )

    # Fictional Chronological Schedule
    demo_sched = [
        ("2027-01-05", "15:40 US-Open", "Welle A", "SELL", "NKE", "Nike Inc.", 25, 72.50, 0.0, 0.0, "PENDING", "Step 1: Realize stock loss pot first before profit trims", 1),
        ("2027-01-06", "09:30 Xetra", "Welle B", "LIMIT_SELL", "SAP.DE", "SAP SE — Partial Trim", 5, 268.00, 0.0, 0.0, "ORDER_ACTIVE", "1-Year Limit-Sell placed below R1 resistance wall", 2),
        ("2027-01-06", "15:45 US-Open", "Welle B", "LIMIT_SELL", "CRWD", "CrowdStrike — Resistance Trim", 4, 395.00, 0.0, 0.0, "PENDING", "1-Year Limit-Sell (0 € cash blocked)", 3),
        ("2027-01-07", "10:00 Xetra", "Core 90%", "BUY", "EUNL.DE", "iShares Core MSCI World ETF", 20, 99.50, 0.0, 1990.0, "PENDING", "Reinvest Welle A proceeds into accumulating Core ETF", 4),
        ("2027-01-08", "🔔 Price Alarm", "Core 90%", "LIMIT_BUY", "ISRG", "Intuitive Surgical — Pullback Entry", 3, 372.00, 0.0, 1116.0, "PENDING", "🔔 Set broker price alarm @ 378 € first (0 € cash blocked!)", 5),
        ("2027-01-08", "🔔 Price Alarm", "Core 90%", "LIMIT_BUY", "ASML.AS", "ASML Holding — Zone 1 Top-Up", 3, 610.00, 0.0, 1830.0, "PENDING", "🔔 Set broker price alarm @ 620 € first (0 € cash blocked!)", 6),
        ("2027-02-01", "Monthly 01.", "Core 90%", "SPARPLAN", "EUNL.DE", "iShares Core MSCI World — Monthly Plan", 0, 0.0, 0.0, 500.0, "PENDING", "Automated monthly Core ETF accumulation (0% fee)", 7),
    ]
    for r in demo_sched:
        upsert_schedule_item(
            exec_date=r[0],
            time_window=r[1],
            wave=r[2],
            order_type=r[3],
            symbol=r[4],
            name=r[5],
            shares=r[6],
            target_price_eur=r[7],
            stop_loss_eur=r[8],
            budget_eur=r[9],
            status=r[10],
            notes=r[11],
            sort_order=r[12],
            db_path=target_db,
        )

    return {
        "seeded": True,
        "holdings_count": len(fictional_holdings),
        "wishlist_count": len(demo_wishlist),
        "schedule_count": len(demo_sched),
        "db_path": str(target_db),
    }
