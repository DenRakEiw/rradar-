from __future__ import annotations

import json
import sys
from typing import Any

from rradar import __version__
from rradar.ai.analyst import fetch_openrouter_models
from rradar.config import WATCHLIST_PRESETS
from rradar.engine.backtester import run_walk_forward_backtest
from rradar.providers.fx import get_fx_rate_to_eur
from rradar.providers.market_data import fetch_ohlcv

MCP_PROTOCOL_VERSION = "2024-11-05"

MCP_TOOLS: list[dict[str, Any]] = [
    {
        "name": "rradar_scan_watchlist",
        "description": (
            "Scan a list of stock symbols for Potential Buy Zones (Kaufzonen), Risk/Reward (CRV), "
            "and institutional Support/Resistance strength across Swing, Position, or Long-Term Investor strategies. "
            "Supports EUR conversion for European brokers like Trade Republic."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "symbols": {
                    "type": "string",
                    "description": "Comma-separated ticker symbols, e.g. 'NVDA,GOOGL,SYM,9880.HK,HOT.DE'",
                },
                "strategy": {
                    "type": "string",
                    "enum": ["swing", "position", "longterm"],
                    "default": "swing",
                },
                "timeframe": {
                    "type": "string",
                    "enum": ["1w", "1d", "4h", "1h"],
                    "default": "1d",
                },
                "currency_mode": {
                    "type": "string",
                    "enum": ["NATIVE", "EUR"],
                    "default": "EUR",
                    "description": "Set to 'EUR' for Trade Republic / European broker Euro prices.",
                },
                "account_size": {"type": "number", "default": 10000.0},
                "risk_pct": {"type": "number", "default": 1.0},
                "min_rr": {"type": "number", "default": 2.0},
            },
            "required": ["symbols"],
        },
    },
    {
        "name": "rradar_analyze_buy_zones",
        "description": (
            "Deep-dive a single stock symbol: returns Potential Buy Zones 1 & 2 (exact limit band, distance %, "
            "Stop-Loss, Targets, CRV, Position Size) plus 5-factor FORTRESS/STRONG Support & Resistance zones."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "symbol": {"type": "string", "description": "Ticker symbol, e.g. 'NVDA' or '9880.HK'"},
                "strategy": {
                    "type": "string",
                    "enum": ["swing", "position", "longterm"],
                    "default": "swing",
                },
                "timeframe": {
                    "type": "string",
                    "enum": ["1w", "1d", "4h", "1h"],
                    "default": "1d",
                },
                "currency_mode": {
                    "type": "string",
                    "enum": ["NATIVE", "EUR"],
                    "default": "EUR",
                },
                "account_size": {"type": "number", "default": 10000.0},
                "risk_pct": {"type": "number", "default": 1.0},
                "min_rr": {"type": "number", "default": 2.0},
            },
            "required": ["symbol"],
        },
    },
    {
        "name": "rradar_backtest_strategy",
        "description": (
            "Run a causal bar-by-bar Walk-Forward Backtest (zero lookahead bias, 10 bps fee/slippage) "
            "for a stock symbol and strategy ('swing', 'position', 'longterm') over 1y, 2y, 3y, or 5y."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "symbol": {"type": "string"},
                "strategy": {
                    "type": "string",
                    "enum": ["swing", "position", "longterm"],
                    "default": "swing",
                },
                "period": {
                    "type": "string",
                    "enum": ["1y", "2y", "3y", "5y"],
                    "default": "3y",
                },
                "min_rr": {"type": "number", "default": 2.0},
                "risk_pct": {"type": "number", "default": 1.0},
            },
            "required": ["symbol"],
        },
    },
    {
        "name": "rradar_check_guardrails_and_news",
        "description": (
            "Check upcoming Earnings Gap risk countdown, optimal exchange trading hours / spread warnings "
            "(HKEX, Xetra, US), volatility guardrails, and recent news headlines for a ticker."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "symbol": {"type": "string"},
                "currency_mode": {
                    "type": "string",
                    "enum": ["NATIVE", "EUR"],
                    "default": "EUR",
                },
            },
            "required": ["symbol"],
        },
    },
    {
        "name": "rradar_get_portfolio_overview",
        "description": (
            "Read the user's local gitignored SQLite portfolio overview (FIFO Buy-In, live EUR price, "
            "daily & total P&L, all-time received Dividends, sector/region allocation, Wishlist buy zones, "
            "chronological Execution Schedule, cluster risk, and German loss-harvesting pot)."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {},
        },
    },
    {
        "name": "rradar_get_portfolio_news",
        "description": (
            "Scrape and aggregate fresh multi-source news headlines (Google News RSS DE/EN + Yahoo Finance + "
            "Earnings Calendar) across the user's Depot holdings, Planned Wave stocks, or Buy-Wishlist."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "scope": {
                    "type": "string",
                    "enum": ["top", "all", "planned", "wishlist"],
                    "default": "top",
                    "description": "'top' (largest holdings), 'all' (up to 25 holdings), 'planned' (active sell/rebuy waves), or 'wishlist'.",
                },
                "lang": {
                    "type": "string",
                    "enum": ["both", "de", "en"],
                    "default": "both",
                },
                "limit_tickers": {"type": "integer", "default": 15},
                "per_ticker": {"type": "integer", "default": 3},
                "symbol": {
                    "type": "string",
                    "default": "",
                    "description": "Optional single ticker filter, e.g. 'NVDA' or 'RWE.DE'.",
                },
            },
        },
    },
    {
        "name": "rradar_generate_depot_news_report",
        "description": (
            "One-shot MCP tool for AI agents to generate a comprehensive Depot & News Briefing Report: "
            "combines total wealth, FIFO P&L, total received dividends, active sell/rebuy target alerts, "
            "chronological order execution schedule, upcoming earnings countdowns, and latest news headlines "
            "with a ready-to-present Markdown report."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "scope": {
                    "type": "string",
                    "enum": ["top", "all", "planned", "wishlist"],
                    "default": "top",
                },
                "lang": {
                    "type": "string",
                    "enum": ["both", "de", "en"],
                    "default": "both",
                },
                "limit_tickers": {"type": "integer", "default": 15},
            },
        },
    },
    {
        "name": "rradar_run_radar_agent",
        "description": (
            "Run the autonomous Radar-Agent: checks all Depot holdings' target sell/rebuy zones and Buy-Wishlist "
            "entries to alert WHICH orders must be placed in Trade Republic right now (managing TR's 100% cash-block "
            "rule), and scans external market leaders for new high-CRV Buy-Zone opportunities."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "universe": {
                    "type": "string",
                    "enum": ["all_leaders", "ai_semis_robotics", "moats_dax_europe"],
                    "default": "all_leaders",
                },
                "strategy": {
                    "type": "string",
                    "enum": ["swing", "position", "longterm"],
                    "default": "position",
                },
                "alert_threshold_pct": {"type": "number", "default": 4.5},
                "min_rr": {"type": "number", "default": 2.0},
            },
        },
    },
]

MCP_RESOURCES: list[dict[str, Any]] = [
    {
        "uri": "rradar://presets",
        "name": "rradar Watchlist Presets",
        "description": "Curated stock & index universes (NASDAQ 100, S&P 500, Dow 30, DAX, Robotics, Semis, Moats).",
        "mimeType": "application/json",
    },
    {
        "uri": "rradar://models/openrouter",
        "name": "rradar OpenRouter Models",
        "description": "Supported Google Gemini, Anthropic Claude, and OpenAI model slugs for OpenRouter.",
        "mimeType": "application/json",
    },
    {
        "uri": "rradar://portfolio/briefing",
        "name": "rradar Local Depot & News Briefing",
        "description": "Live Depot KPIs, Dividends, Wave Plans, Wishlist & Aggregated News Report (local SQLite).",
        "mimeType": "application/json",
    },
]


def execute_mcp_tool(name: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
    """Execute one of rradar's quantitative MCP tools and return structured dictionary data."""
    # Lazy import to avoid circular import with routes.py
    from rradar.api.routes import build_ticker_analysis, scan_symbols_internal

    args = arguments or {}

    if name == "rradar_scan_watchlist":
        rows = scan_symbols_internal(
            symbols=str(args.get("symbols", "NVDA,GOOGL,SYM")),
            timeframe=str(args.get("timeframe", "1d")),
            strategy=args.get("strategy", "swing"),
            currency_mode=args.get("currency_mode", "EUR"),
            account_size=float(args.get("account_size", 10000.0)),
            risk_pct=float(args.get("risk_pct", 1.0)),
            max_position_pct=20.0,
            min_rr=float(args.get("min_rr", 2.0)),
        )
        return {
            "tool": name,
            "count": len(rows),
            "results": [r.model_dump() for r in rows],
        }

    if name == "rradar_analyze_buy_zones":
        analysis = build_ticker_analysis(
            symbol=str(args["symbol"]),
            timeframe=str(args.get("timeframe", "1d")),
            strategy=args.get("strategy", "swing"),
            currency_mode=args.get("currency_mode", "EUR"),
            account_size=float(args.get("account_size", 10000.0)),
            risk_pct=float(args.get("risk_pct", 1.0)),
            max_position_pct=20.0,
            min_rr=float(args.get("min_rr", 2.0)),
            include_news=True,
            max_candles=0,
        )
        data = analysis.model_dump()
        data.pop("candles", None)
        return data

    if name == "rradar_backtest_strategy":
        sym = str(args["symbol"]).strip().upper()
        period = str(args.get("period", "3y")).lower()
        if period not in {"1y", "2y", "3y", "5y"}:
            period = "3y"
        df_raw, meta = fetch_ohlcv(sym, timeframe="1d", period_override=period)
        bt = run_walk_forward_backtest(
            df_raw=df_raw,
            symbol=meta["symbol"],
            period_label=period.upper(),
            strategy=args.get("strategy", "swing"),
            min_rr=float(args.get("min_rr", 2.0)),
            risk_pct=float(args.get("risk_pct", 1.0)),
        )
        out = bt.model_dump()
        # Trim equity curve for compact LLM token budget
        out["equity_curve"] = out["equity_curve"][-15:]
        out["trades"] = out["trades"][:10]
        return out

    if name == "rradar_check_guardrails_and_news":
        analysis = build_ticker_analysis(
            symbol=str(args["symbol"]),
            timeframe="1d",
            strategy="swing",
            currency_mode=args.get("currency_mode", "EUR"),
            include_news=True,
            max_candles=0,
        )
        return {
            "symbol": analysis.symbol,
            "name": analysis.name,
            "currency": analysis.currency,
            "native_currency": analysis.native_currency,
            "fx_rate_to_eur": get_fx_rate_to_eur(analysis.native_currency),
            "last_price": analysis.last_price,
            "earnings_date": analysis.earnings_date,
            "days_to_earnings": analysis.days_to_earnings,
            "guardrails": [g.model_dump() for g in analysis.guardrails],
            "headlines": [h.model_dump() for h in analysis.headlines],
        }

    if name == "rradar_get_portfolio_overview":
        from rradar.portfolio import build_portfolio_overview

        return build_portfolio_overview()

    if name == "rradar_get_portfolio_news":
        from rradar.portfolio import build_portfolio_news_and_briefing

        res = build_portfolio_news_and_briefing(
            scope=str(args.get("scope", "top")),
            lang=str(args.get("lang", "both")),
            limit_tickers=int(args.get("limit_tickers", 15)),
            per_ticker=int(args.get("per_ticker", 3)),
            symbol_filter=str(args.get("symbol", "")),
        )
        return {"portfolio_summary": res["portfolio_summary"], **res["news_feed"]}

    if name == "rradar_generate_depot_news_report":
        from rradar.portfolio import build_portfolio_news_and_briefing

        return build_portfolio_news_and_briefing(
            scope=str(args.get("scope", "top")),
            lang=str(args.get("lang", "both")),
            limit_tickers=int(args.get("limit_tickers", 15)),
            per_ticker=3,
        )

    if name == "rradar_run_radar_agent":
        from rradar.agent import run_radar_agent_scan

        return run_radar_agent_scan(
            universe=str(args.get("universe", "all_leaders")),
            strategy=args.get("strategy", "position"),
            alert_threshold_pct=float(args.get("alert_threshold_pct", 4.5)),
            min_rr=float(args.get("min_rr", 2.0)),
        )

    raise ValueError(f"Unknown MCP tool: '{name}'")


def read_mcp_resource(uri: str) -> dict[str, Any]:
    if uri == "rradar://presets":
        return WATCHLIST_PRESETS
    if uri == "rradar://models/openrouter":
        return {"models": fetch_openrouter_models(live_refresh=False)}
    if uri == "rradar://portfolio/briefing":
        from rradar.portfolio import build_portfolio_news_and_briefing

        return build_portfolio_news_and_briefing(scope="top", lang="both", limit_tickers=12, per_ticker=2)
    raise ValueError(f"Unknown MCP resource URI: '{uri}'")


def handle_mcp_jsonrpc(payload: dict[str, Any]) -> dict[str, Any] | None:
    """Process a single MCP JSON-RPC 2.0 message (works identically over Stdio and Streamable HTTP)."""
    method = payload.get("method", "")
    req_id = payload.get("id")
    params = payload.get("params") or {}

    # Notifications (no id) require no response
    if req_id is None and method.startswith("notifications/"):
        return None

    try:
        if method == "initialize":
            result = {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {
                    "tools": {"listChanged": False},
                    "resources": {"subscribe": False, "listChanged": False},
                },
                "serverInfo": {
                    "name": "rradar-mcp",
                    "version": __version__,
                },
            }
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": MCP_TOOLS}
        elif method == "tools/call":
            tool_name = params.get("name", "")
            tool_args = params.get("arguments") or {}
            data = execute_mcp_tool(tool_name, tool_args)
            result = {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(data, ensure_ascii=False, indent=2),
                    }
                ],
                "isError": False,
            }
        elif method == "resources/list":
            result = {"resources": MCP_RESOURCES}
        elif method == "resources/read":
            uri = params.get("uri", "")
            res_data = read_mcp_resource(uri)
            result = {
                "contents": [
                    {
                        "uri": uri,
                        "mimeType": "application/json",
                        "text": json.dumps(res_data, ensure_ascii=False, indent=2),
                    }
                ]
            }
        else:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            }

        return {"jsonrpc": "2.0", "id": req_id, "result": result}

    except Exception as exc:
        if method == "tools/call":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": f"Error: {exc}"}],
                    "isError": True,
                },
            }
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32000, "message": str(exc)},
        }


def run_stdio_server() -> None:
    """Run rradar as a standard Stdio MCP Server for Claude Desktop, Antigravity, Cursor, etc."""
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = handle_mcp_jsonrpc(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    run_stdio_server()
