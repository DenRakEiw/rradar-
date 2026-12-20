from __future__ import annotations

from rradar.mcp_server import handle_mcp_jsonrpc
from rradar.providers.fx import get_fx_rate_to_eur


def test_fx_eur_identity_and_positive_rates():
    assert get_fx_rate_to_eur("EUR") == 1.0
    usd_rate = get_fx_rate_to_eur("USD")
    hkd_rate = get_fx_rate_to_eur("HKD")
    assert 0.5 < usd_rate < 1.5
    assert 0.05 < hkd_rate < 0.30


def test_mcp_jsonrpc_initialize_and_tools_list():
    init_resp = handle_mcp_jsonrpc({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
    assert init_resp is not None
    assert init_resp["result"]["serverInfo"]["name"] == "rradar-mcp"

    tools_resp = handle_mcp_jsonrpc({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    assert tools_resp is not None
    tool_names = {t["name"] for t in tools_resp["result"]["tools"]}
    assert {
        "rradar_scan_watchlist",
        "rradar_analyze_buy_zones",
        "rradar_backtest_strategy",
        "rradar_check_guardrails_and_news",
        "rradar_get_portfolio_overview",
        "rradar_get_portfolio_news",
        "rradar_generate_depot_news_report",
        "rradar_run_radar_agent",
    }.issubset(tool_names)

    res_resp = handle_mcp_jsonrpc(
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "resources/read",
            "params": {"uri": "rradar://presets"},
        }
    )
    assert res_resp is not None
    assert "robotics_ai" in res_resp["result"]["contents"][0]["text"]
