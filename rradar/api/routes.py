from __future__ import annotations

import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pandas as pd
from fastapi import Body, FastAPI, Header, HTTPException, Query, Response
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from rradar import __version__
from rradar.ai.analyst import fetch_openrouter_models, run_ai_catalyst_check
from rradar.ai.guardrails import build_guardrails
from rradar.config import SETTINGS, WATCHLIST_PRESETS, get_display_symbol, resolve_symbol_alias
from rradar.engine.backtester import run_walk_forward_backtest
from rradar.engine.buy_zones import detect_potential_buy_zones
from rradar.engine.indicators import (
    compute_auto_fibonacci,
    compute_indicators,
    detect_support_resistance,
    detect_trend_channel,
)
from rradar.engine.setups import evaluate_setup
from rradar.mcp_server import (
    MCP_RESOURCES,
    MCP_TOOLS,
    execute_mcp_tool,
    handle_mcp_jsonrpc,
)
from rradar.models import (
    AICheckResult,
    BacktestResult,
    BilingualText,
    Candle,
    CurrencyMode,
    HoldingSnapshot,
    PaperOrderRequest,
    ScanRow,
    StrategyMode,
    TickerAnalysis,
)
from rradar.portfolio import (
    build_portfolio_news_and_briefing,
    build_portfolio_overview,
    clear_portfolio,
    delete_holding,
    delete_schedule_item,
    delete_wishlist_item,
    enrich_plan_steps,
    export_holdings_csv,
    get_holding_for_symbol,
    get_plans_map,
    import_csv_to_sqlite,
    list_holdings_raw,
    list_wishlist_raw,
    mark_target_order_placed,
    patch_schedule_item,
    save_holding_plan,
    set_cash_eur,
    update_holding_plan_action,
    update_holding_plan_notes,
    upsert_holding_manual,
    upsert_schedule_item,
    upsert_wishlist_item,
)
from rradar.providers.alpaca_paper import (
    is_alpaca_configured,
    submit_alpaca_bracket_order,
)
from rradar.providers.fx import get_fx_rate_to_eur
from rradar.providers.market_data import fetch_ohlcv, fetch_portfolio_history_curve
from rradar.providers.news_earnings import fetch_earnings_and_news

WEB_DIR = Path(__file__).resolve().parent.parent / "web"

app = FastAPI(
    title="rradar API & MCP Server",
    description="Open-Source Multi-Strategy Buy-Zone, CRV & S/R Radar with EUR Conversion, OpenRouter AI & MCP Server",
    version=__version__,
)


def _format_candle_time(ts: Any, timeframe: str) -> str | int:
    if timeframe in ("1d", "1w"):
        if hasattr(ts, "strftime"):
            return ts.strftime("%Y-%m-%d")
        return str(ts)[:10]
    if hasattr(ts, "timestamp"):
        return int(ts.timestamp())
    return str(ts)


def _opt_float(val: Any) -> float | None:
    if val is None or pd.isna(val):
        return None
    return round(float(val), 4)


def build_ticker_analysis(
    symbol: str,
    timeframe: str = "1d",
    strategy: StrategyMode = "swing",
    currency_mode: CurrencyMode = "NATIVE",
    account_size: float = 10000.0,
    risk_pct: float = 1.0,
    max_position_pct: float = 20.0,
    min_rr: float = 2.0,
    include_news: bool = True,
    max_candles: int = 320,
) -> TickerAnalysis:
    df_raw, meta = fetch_ohlcv(symbol, timeframe=timeframe)
    native_ccy = meta["currency"]
    display_ccy = native_ccy
    fx_rate = 1.0

    # Convert OHLC prices to EUR when Trade-Republic EUR mode is active (skip index point tickers like ^NDX, ^GSPC, ^DJI)
    is_index_points = meta["symbol"].startswith("^")
    if is_index_points:
        native_ccy = "PTS"
        display_ccy = "PTS"
    elif currency_mode == "EUR" and native_ccy != "EUR":
        fx_rate = get_fx_rate_to_eur(native_ccy)
        df_raw = df_raw.copy()
        for price_col in ("Open", "High", "Low", "Close"):
            df_raw[price_col] = df_raw[price_col] * fx_rate
        display_ccy = "EUR"

    df = compute_indicators(df_raw)

    last = df.iloc[-1]
    prev = df.iloc[-2] if len(df) >= 2 else last
    last_close = float(last["Close"])
    prev_close = float(prev["Close"])
    change_pct = (
        round(((last_close / prev_close) - 1.0) * 100.0, 2) if prev_close > 0 else 0.0
    )

    bars_1y = min(len(df), 52 if meta["timeframe"] == "1w" else 252)
    high_52w = float(df["High"].iloc[-bars_1y:].max())
    drawdown_52w_pct = (
        round(((last_close / high_52w) - 1.0) * 100.0, 2) if high_52w > 0 else 0.0
    )

    atr = float(last["ATR14"])
    supports, resistances = detect_support_resistance(
        df, last_close, atr, strategy=strategy, timeframe=meta["timeframe"]
    )
    regime, ticket = evaluate_setup(
        df,
        supports=supports,
        resistances=resistances,
        account_size=account_size,
        risk_pct=risk_pct,
        max_position_pct=max_position_pct,
        min_rr=min_rr,
        strategy=strategy,
    )

    buy_zones = detect_potential_buy_zones(
        df=df,
        supports=supports,
        resistances=resistances,
        strategy=strategy,
        account_size=account_size,
        risk_pct=risk_pct,
        max_position_pct=max_position_pct,
        min_rr=min_rr,
        timeframe=meta["timeframe"],
    )

    if buy_zones:
        bz1 = buy_zones[0]
        bz2 = buy_zones[1] if len(buy_zones) > 1 else None
        if not ticket.actionable:
            in_zone_now = bz1.status == "IN_ZONE" and bz1.rr_ratio >= min_rr
            ticket.entry = bz1.entry_price
            ticket.stop_loss = bz1.stop_loss
            ticket.target_1 = bz1.target_1
            ticket.target_2 = bz1.target_2
            ticket.rr_ratio = bz1.rr_ratio
            ticket.rr_target_1 = bz1.rr_target_1
            ticket.breakeven_winrate_pct = bz1.breakeven_winrate_pct
            ticket.optimal_pullback_entry = bz1.entry_price
            ticket.tranche_2_entry = bz2.entry_price if bz2 else ticket.tranche_2_entry
            ticket.shares = bz1.shares
            ticket.position_value = bz1.position_value
            ticket.position_pct = bz1.position_pct
            ticket.risk_amount = bz1.risk_amount
            ticket.reward_amount = bz1.reward_amount
            ticket.score = max(ticket.score, bz1.quality_score)
            ticket.actionable = in_zone_now
            ticket.setup_type = "SUPPORT_REVERSAL" if in_zone_now else "BUY_ZONE_WATCH"
            ticket.summary = (
                BilingualText(
                    en=f"LIVE in Buy Zone 1 ({bz1.zone_low:.2f}–{bz1.zone_high:.2f}) · {bz1.rr_ratio:.2f}R",
                    de=f"JETZT in Kaufzone 1 ({bz1.zone_low:.2f}–{bz1.zone_high:.2f}) · CRV {bz1.rr_ratio:.2f}:1",
                )
                if in_zone_now
                else BilingualText(
                    en=f"Buy Zone 1 @ {bz1.entry_price:.2f} ({bz1.distance_pct:+.1f}%) · {bz1.rr_ratio:.2f}R",
                    de=f"Kaufzone 1 @ {bz1.entry_price:.2f} ({bz1.distance_pct:+.1f} %) · CRV {bz1.rr_ratio:.2f}:1",
                )
            )
            ticket.reasons.insert(0, bz1.rationale)

    earnings_date = None
    days_to_earnings = None
    headlines = []
    if include_news:
        earnings_date, days_to_earnings, headlines = fetch_earnings_and_news(
            meta["symbol"]
        )

    ema200_val = _opt_float(last["EMA200"])
    guardrails = build_guardrails(
        symbol=meta["symbol"],
        last_price=last_close,
        ema200=ema200_val,
        ticket=ticket,
        days_to_earnings=days_to_earnings,
        earnings_date=earnings_date,
    )

    fib_data = compute_auto_fibonacci(df, strategy=strategy, timeframe=meta["timeframe"])
    trend_ch = detect_trend_channel(df, strategy=strategy, timeframe=meta["timeframe"])

    holding_snap: HoldingSnapshot | None = None
    raw_hold = get_holding_for_symbol(meta["symbol"])
    if raw_hold and raw_hold["shares"] > 0:
        eur_rate = 1.0 if display_ccy == "EUR" else get_fx_rate_to_eur(display_ccy)
        cur_p_eur = round(last_close * eur_rate, 4)
        mkt_val = round(raw_hold["shares"] * cur_p_eur, 2)
        pnl_e = round(mkt_val - raw_hold["invested_eur"], 2)
        pnl_p = round((pnl_e / raw_hold["invested_eur"]) * 100.0, 2) if raw_hold["invested_eur"] > 0 else 0.0
        # Express buy_in in chart's active display currency so chart price line aligns 1:1!
        buy_in_display = (
            raw_hold["buy_in_eur"]
            if display_ccy == "EUR"
            else round(raw_hold["buy_in_eur"] / max(eur_rate, 1e-6), 4)
        )
        p_info = get_plans_map().get(raw_hold["isin"].upper()) or {}
        p_steps = enrich_plan_steps(
            raw_steps=p_info.get("steps") or [],
            current_price_eur=cur_p_eur,
            buy_in_eur=float(raw_hold["buy_in_eur"]),
            eur_to_display_rate=eur_rate,
        )
        holding_snap = HoldingSnapshot(
            isin=raw_hold["isin"],
            ticker=raw_hold["ticker"],
            display_symbol=get_display_symbol(raw_hold["ticker"]),
            name=raw_hold["name"],
            asset_class=raw_hold["asset_class"],
            shares=raw_hold["shares"],
            buy_in_eur=round(buy_in_display, 3 if buy_in_display < 10 else 2),
            invested_eur=raw_hold["invested_eur"],
            current_price_eur=round(cur_p_eur, 2),
            market_value_eur=mkt_val,
            pnl_eur=pnl_e,
            pnl_pct=pnl_p,
            dividends_eur=raw_hold.get("dividends_eur", 0.0),
            plan_action=p_info.get("action", "HOLD"),
            plan_notes=str(p_info.get("notes") or ""),
            plan_steps=p_steps,
        )

    candles: list[Candle] = []
    if max_candles > 0:
        candle_count = (
            450
            if strategy == "longterm"
            else (320 if strategy == "position" else max_candles)
        )
        tail = df.tail(candle_count)
        for idx_ts, row in tail.iterrows():
            candles.append(
                Candle(
                    time=_format_candle_time(idx_ts, meta["timeframe"]),
                    open=round(float(row["Open"]), 4),
                    high=round(float(row["High"]), 4),
                    low=round(float(row["Low"]), 4),
                    close=round(float(row["Close"]), 4),
                    volume=round(float(row["Volume"]), 2),
                    ema20=_opt_float(row["EMA20"]),
                    ema50=_opt_float(row["EMA50"]),
                    ema200=_opt_float(row["EMA200"]),
                    rsi14=_opt_float(row["RSI14"]),
                    atr14=_opt_float(row["ATR14"]),
                )
            )

    return TickerAnalysis(
        symbol=meta["symbol"],
        display_symbol=meta.get("display_symbol") or get_display_symbol(meta["symbol"]),
        name=meta["name"],
        currency=display_ccy,
        native_currency=native_ccy,
        fx_rate_applied=round(fx_rate, 6),
        exchange=meta["exchange"],
        timeframe=meta["timeframe"],
        strategy=strategy,
        last_price=round(last_close, 3 if last_close < 10 else 2),
        change_pct=change_pct,
        drawdown_52w_pct=drawdown_52w_pct,
        rsi14=round(float(last["RSI14"]), 1),
        rvol=round(float(last["RVOL20"]), 2),
        ema20=_opt_float(last["EMA20"]),
        ema50=_opt_float(last["EMA50"]),
        ema200=ema200_val,
        trend_regime=regime,
        ticket=ticket,
        buy_zones=buy_zones,
        supports=supports,
        resistances=resistances,
        fibonacci=fib_data,
        trend_channel=trend_ch,
        holding=holding_snap,
        guardrails=guardrails,
        earnings_date=earnings_date,
        days_to_earnings=days_to_earnings,
        headlines=headlines,
        candles=candles,
    )


def scan_symbols_internal(
    symbols: str,
    timeframe: str = "1d",
    strategy: StrategyMode = "swing",
    currency_mode: CurrencyMode = "NATIVE",
    account_size: float = 10000.0,
    risk_pct: float = 1.0,
    max_position_pct: float = 20.0,
    min_rr: float = 2.0,
) -> list[ScanRow]:
    sym_list = []
    seen = set()
    for raw in symbols.split(","):
        s = resolve_symbol_alias(raw)
        if s and s not in seen:
            seen.add(s)
            sym_list.append(s)
    sym_list = sym_list[:25]

    def _worker(sym: str) -> ScanRow | None:
        try:
            a = build_ticker_analysis(
                symbol=sym,
                timeframe=timeframe,
                strategy=strategy,
                currency_mode=currency_mode,
                account_size=account_size,
                risk_pct=risk_pct,
                max_position_pct=max_position_pct,
                min_rr=min_rr,
                include_news=False,
                max_candles=0,
            )
            has_warn = any(g.level in ("block", "warn") for g in a.guardrails)
            sup0 = a.supports[0] if a.supports else None
            res0 = a.resistances[0] if a.resistances else None
            bz1 = a.buy_zones[0] if a.buy_zones else None
            return ScanRow(
                symbol=a.symbol,
                display_symbol=a.display_symbol or get_display_symbol(a.symbol),
                name=a.name,
                currency=a.currency,
                native_currency=a.native_currency,
                fx_rate_applied=a.fx_rate_applied,
                strategy=a.strategy,
                last_price=a.last_price,
                change_pct=a.change_pct,
                drawdown_52w_pct=a.drawdown_52w_pct,
                rsi14=a.rsi14,
                rvol=a.rvol,
                trend_regime=a.trend_regime,
                setup_type=a.ticket.setup_type,
                actionable=a.ticket.actionable,
                score=a.ticket.score,
                entry=a.ticket.entry,
                stop_loss=a.ticket.stop_loss,
                target_2=a.ticket.target_2,
                rr_ratio=a.ticket.rr_ratio,
                optimal_pullback_entry=a.ticket.optimal_pullback_entry,
                best_zone_low=bz1.zone_low if bz1 else None,
                best_zone_high=bz1.zone_high if bz1 else None,
                best_zone_entry=bz1.entry_price if bz1 else None,
                best_zone_rr=bz1.rr_ratio if bz1 else None,
                best_zone_distance_pct=bz1.distance_pct if bz1 else None,
                best_zone_status=bz1.status if bz1 else None,
                best_zone_score=bz1.quality_score if bz1 else None,
                nearest_support=sup0.price if sup0 else None,
                nearest_support_score=sup0.strength_score if sup0 else None,
                nearest_resistance=res0.price if res0 else None,
                nearest_resistance_score=res0.strength_score if res0 else None,
                shares=a.ticket.shares,
                risk_amount=a.ticket.risk_amount,
                reward_amount=a.ticket.reward_amount,
                has_warning=has_warn,
                summary=a.ticket.summary,
            )
        except Exception:
            return None

    with ThreadPoolExecutor(max_workers=6) as pool:
        results = [r for r in pool.map(_worker, sym_list) if r is not None]

    status_prio = {"IN_ZONE": 2, "APPROACHING": 1, "LIMIT_WAIT": 0, None: 0}
    results.sort(
        key=lambda r: (
            1 if r.actionable else 0,
            status_prio.get(r.best_zone_status, 0),
            r.score,
            r.rr_ratio,
        ),
        reverse=True,
    )
    return results


@app.get("/api/status")
def api_status() -> dict[str, Any]:
    return {
        "version": __version__,
        "openrouter_env_enabled": bool(SETTINGS.openrouter_api_key),
        "default_openrouter_model": SETTINGS.openrouter_model,
        "llm_enabled": bool(
            SETTINGS.openrouter_api_key
            or SETTINGS.gemini_api_key
            or SETTINGS.openai_api_key
        ),
        "finnhub_enabled": bool(SETTINGS.finnhub_api_key),
        "alpaca_paper_enabled": is_alpaca_configured(),
        "mcp_enabled": True,
        "mcp_tools_count": len(MCP_TOOLS),
        "demo_mode": os.getenv("RRADAR_DEMO_MODE") == "1",
    }


@app.get("/api/openrouter/models")
def api_openrouter_models(refresh: bool = Query(False)) -> list[dict[str, str]]:
    return fetch_openrouter_models(live_refresh=refresh)


@app.get("/api/presets")
def api_presets() -> dict[str, Any]:
    return WATCHLIST_PRESETS


@app.get("/api/scan", response_model=list[ScanRow])
def api_scan(
    symbols: str = Query(..., description="Comma-separated ticker symbols"),
    timeframe: str = Query("1d"),
    strategy: StrategyMode = Query("swing"),
    currency_mode: CurrencyMode = Query("NATIVE"),
    account_size: float = Query(10000.0, gt=0),
    risk_pct: float = Query(1.0, gt=0, le=10),
    max_position_pct: float = Query(20.0, gt=0, le=100),
    min_rr: float = Query(2.0, gt=0.5, le=10),
) -> list[ScanRow]:
    return scan_symbols_internal(
        symbols=symbols,
        timeframe=timeframe,
        strategy=strategy,
        currency_mode=currency_mode,
        account_size=account_size,
        risk_pct=risk_pct,
        max_position_pct=max_position_pct,
        min_rr=min_rr,
    )


@app.get("/api/ticker/{symbol}", response_model=TickerAnalysis)
def api_ticker_detail(
    symbol: str,
    timeframe: str = Query("1d"),
    strategy: StrategyMode = Query("swing"),
    currency_mode: CurrencyMode = Query("NATIVE"),
    account_size: float = Query(10000.0, gt=0),
    risk_pct: float = Query(1.0, gt=0, le=10),
    max_position_pct: float = Query(20.0, gt=0, le=100),
    min_rr: float = Query(2.0, gt=0.5, le=10),
) -> TickerAnalysis:
    try:
        return build_ticker_analysis(
            symbol=symbol,
            timeframe=timeframe,
            strategy=strategy,
            currency_mode=currency_mode,
            account_size=account_size,
            risk_pct=risk_pct,
            max_position_pct=max_position_pct,
            min_rr=min_rr,
            include_news=True,
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {exc}") from exc


@app.get("/api/backtest/{symbol}", response_model=BacktestResult)
def api_backtest(
    symbol: str,
    period: str = Query("3y"),
    strategy: StrategyMode = Query("swing"),
    currency_mode: CurrencyMode = Query("NATIVE"),
    min_rr: float = Query(2.0, gt=0.5, le=10),
    risk_pct: float = Query(1.0, gt=0.1, le=10),
) -> BacktestResult:
    allowed_periods = {"1y", "2y", "3y", "5y"}
    p = period.lower() if period.lower() in allowed_periods else ("5y" if strategy == "longterm" else "3y")
    try:
        df_raw, meta = fetch_ohlcv(symbol, timeframe="1d", period_override=p)
        if currency_mode == "EUR" and meta["currency"] != "EUR":
            fx_rate = get_fx_rate_to_eur(meta["currency"])
            df_raw = df_raw.copy()
            for col in ("Open", "High", "Low", "Close"):
                df_raw[col] = df_raw[col] * fx_rate
        return run_walk_forward_backtest(
            df_raw=df_raw,
            symbol=meta["symbol"],
            period_label=p.upper(),
            strategy=strategy,
            min_rr=min_rr,
            risk_pct=risk_pct,
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Backtest failed: {exc}") from exc


@app.get("/api/ai/{symbol}", response_model=AICheckResult)
def api_ai_check(
    symbol: str,
    timeframe: str = Query("1d"),
    strategy: StrategyMode = Query("swing"),
    currency_mode: CurrencyMode = Query("NATIVE"),
    min_rr: float = Query(2.0, gt=0.5, le=10),
    model: str | None = Query(None),
    x_openrouter_key: str | None = Header(default=None),
) -> AICheckResult:
    try:
        analysis = build_ticker_analysis(
            symbol=symbol,
            timeframe=timeframe,
            strategy=strategy,
            currency_mode=currency_mode,
            min_rr=min_rr,
            include_news=True,
            max_candles=0,
        )
        return run_ai_catalyst_check(
            analysis,
            openrouter_key_override=x_openrouter_key,
            model_override=model,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"AI check failed: {exc}") from exc


# =============================================================================
# MODEL CONTEXT PROTOCOL (MCP) ENDPOINTS (Streamable HTTP JSON-RPC + UI Hub)
# =============================================================================

@app.post("/mcp")
def mcp_http_jsonrpc(payload: dict[str, Any] = Body(...)) -> Any:
    """Streamable HTTP JSON-RPC 2.0 endpoint for MCP clients (Claude, Antigravity, Cursor, etc.)."""
    resp = handle_mcp_jsonrpc(payload)
    if resp is None:
        return Response(status_code=202)
    return resp


@app.get("/api/mcp/info")
def api_mcp_info() -> dict[str, Any]:
    """Return MCP tools, resources, and ready-to-copy client configuration snippets."""
    return {
        "server_name": "rradar-mcp",
        "version": __version__,
        "http_endpoint": f"http://{SETTINGS.host}:{SETTINGS.port}/mcp",
        "stdio_command": "python -m rradar.mcp_server",
        "tools": MCP_TOOLS,
        "resources": MCP_RESOURCES,
        "config_stdio_example": {
            "mcpServers": {
                "rradar": {
                    "command": "python",
                    "args": ["-m", "rradar.mcp_server"],
                    "cwd": "/path/to/rradar",
                }
            }
        },
        "config_http_example": {
            "mcpServers": {
                "rradar": {
                    "serverUrl": f"http://{SETTINGS.host}:{SETTINGS.port}/mcp"
                }
            }
        },
    }


@app.post("/api/mcp/call")
def api_mcp_playground_call(body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    """In-App MCP Tool Playground endpoint to test MCP tools directly inside the web dashboard."""
    tool_name = str(body.get("name", ""))
    arguments = body.get("arguments") or {}
    try:
        output = execute_mcp_tool(tool_name, arguments)
        return {"ok": True, "tool": tool_name, "result": output}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/paper-order")
def api_paper_order(req: PaperOrderRequest) -> dict[str, Any]:
    try:
        order = submit_alpaca_bracket_order(req)
        return {"status": "submitted", "order": order}
    except RuntimeError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


# =============================================================================
# LOCAL SQLITE PORTFOLIO ENDPOINTS (100% gitignored local DB)
# =============================================================================

@app.get("/api/portfolio")
def api_get_portfolio() -> dict[str, Any]:
    return build_portfolio_overview()


@app.post("/api/portfolio/demo")
def api_load_demo_portfolio(force: bool = Query(False)) -> dict[str, Any]:
    from rradar.demo_seed import seed_demo_portfolio

    res = seed_demo_portfolio(force=force)
    if not res.get("seeded"):
        raise HTTPException(
            status_code=409,
            detail="Portfolio database already contains holdings. Launch with `python run.py --demo` to inspect the isolated showcase DB without touching your personal portfolio.",
        )
    return {"ok": True, **res}


@app.get("/api/portfolio/history")
def api_get_portfolio_history(
    period: str = Query("1y", description="1m, 3m, 6m, 1y, or 3y"),
    benchmark: str = Query("SPPW.DE", description="Benchmark ticker, e.g. SPPW.DE, SXR8.DE, SXRV.DE"),
) -> dict[str, Any]:
    raw_list = list_holdings_raw()
    ov = build_portfolio_overview() if raw_list else None
    mkt_eur = ov["total_market_value_eur"] if ov else None
    return fetch_portfolio_history_curve(
        holdings=raw_list,
        period=period,
        benchmark=benchmark,
        current_total_mkt_eur=mkt_eur,
    )


@app.patch("/api/portfolio/cash")
def api_set_portfolio_cash(body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    cash_val = float(body.get("cash_eur", 0.0))
    saved = set_cash_eur(cash_val)
    return {"ok": True, "cash_eur": saved}


@app.post("/api/portfolio/holding")
def api_upsert_portfolio_holding(body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    try:
        res = upsert_holding_manual(
            isin_or_symbol=str(body.get("isin") or body.get("ticker") or ""),
            ticker=str(body.get("ticker") or ""),
            name=str(body.get("name") or ""),
            shares=float(body.get("shares", 0)),
            buy_in_eur=float(body.get("buy_in_eur", 0)),
            asset_class=str(body.get("asset_class") or "STOCK"),
            dividends_eur=float(body.get("dividends_eur", 0)),
        )
        return {"ok": True, **res}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.delete("/api/portfolio/holding/{isin}")
def api_delete_portfolio_holding(isin: str) -> dict[str, Any]:
    removed = delete_holding(isin)
    return {"ok": True, "removed": removed}


@app.put("/api/portfolio/plan/{isin}")
def api_save_holding_plan(isin: str, body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    try:
        res = save_holding_plan(
            isin=isin,
            action=str(body.get("action") or "HOLD"),
            steps=list(body.get("steps") or []),
            notes=str(body.get("notes") or ""),
            ticker=str(body.get("ticker") or ""),
        )
        return {"ok": True, **res}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.patch("/api/portfolio/plan/{isin}/action")
def api_patch_holding_plan_action(isin: str, body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    try:
        res = update_holding_plan_action(
            isin=isin,
            action=str(body.get("action") or "HOLD"),
            ticker=str(body.get("ticker") or ""),
        )
        return {"ok": True, **res}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.patch("/api/portfolio/plan/{isin}/notes")
def api_patch_holding_plan_notes(isin: str, body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    try:
        res = update_holding_plan_notes(
            isin=isin,
            notes=str(body.get("notes") or ""),
            ticker=str(body.get("ticker") or ""),
        )
        return {"ok": True, **res}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


def _compute_auto_wishlist_zones_eur(symbol: str, strategy: StrategyMode = "position") -> dict[str, Any]:
    ta = build_ticker_analysis(
        symbol=symbol,
        timeframe="1d",
        strategy=strategy,
        currency_mode="EUR",
        include_news=False,
        max_candles=0,
    )
    bz1 = ta.buy_zones[0] if ta.buy_zones else None
    bz2 = ta.buy_zones[1] if len(ta.buy_zones) > 1 else None
    res1 = ta.resistances[0] if ta.resistances else None
    return {
        "symbol": ta.symbol,
        "name": ta.name,
        "zone1_low_eur": bz1.zone_low if bz1 else round(ta.last_price * 0.94, 3),
        "zone1_high_eur": bz1.zone_high if bz1 else round(ta.last_price * 0.96, 3),
        "limit1_eur": bz1.entry_price if bz1 else round(ta.last_price * 0.95, 3),
        "zone2_low_eur": bz2.zone_low if bz2 else ( round(bz1.zone_low * 0.91, 3) if bz1 else round(ta.last_price * 0.86, 3) ),
        "zone2_high_eur": bz2.zone_high if bz2 else ( round(bz1.zone_low * 0.93, 3) if bz1 else round(ta.last_price * 0.88, 3) ),
        "limit2_eur": bz2.entry_price if bz2 else ( round(bz1.zone_low * 0.92, 3) if bz1 else round(ta.last_price * 0.87, 3) ),
        "stop_loss_eur": bz1.stop_loss if bz1 else ta.ticket.stop_loss,
        "target_sell_eur": (round(res1.zone_low * 0.995, 3) if res1 and res1.zone_low > ta.last_price * 1.04 else (bz1.target_2 if bz1 else ta.ticket.target_2)),
    }


@app.get("/api/portfolio/wishlist")
def api_get_wishlist() -> list[dict[str, Any]]:
    ov = build_portfolio_overview()
    return ov.get("wishlist") or []


@app.post("/api/portfolio/wishlist")
def api_upsert_wishlist(body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    raw_sym = str(body.get("symbol") or "").strip()
    if not raw_sym:
        raise HTTPException(status_code=400, detail="Symbol is required.")
    sym = resolve_symbol_alias(raw_sym)
    auto_zones = bool(body.get("auto_zones"))
    z1_hi = float(body.get("zone1_high_eur") or 0.0)
    lim1 = float(body.get("limit1_eur") or 0.0)

    auto_data: dict[str, Any] = {}
    if auto_zones or (z1_hi <= 0 and lim1 <= 0):
        try:
            strat: StrategyMode = "swing" if str(body.get("intent") or "").upper() == "SPEC" else "position"
            auto_data = _compute_auto_wishlist_zones_eur(sym, strategy=strat)
        except Exception:
            auto_data = {}

    try:
        saved = upsert_wishlist_item(
            symbol=auto_data.get("symbol") or sym,
            name=str(body.get("name") or auto_data.get("name") or ""),
            intent=str(body.get("intent") or "NEW"),
            theme=str(body.get("theme") or ""),
            target_budget_eur=float(body.get("target_budget_eur") or 0.0),
            zone1_low_eur=float(body.get("zone1_low_eur") or auto_data.get("zone1_low_eur") or 0.0),
            zone1_high_eur=float(body.get("zone1_high_eur") or auto_data.get("zone1_high_eur") or 0.0),
            limit1_eur=float(body.get("limit1_eur") or auto_data.get("limit1_eur") or 0.0),
            zone2_low_eur=float(body.get("zone2_low_eur") or auto_data.get("zone2_low_eur") or 0.0),
            zone2_high_eur=float(body.get("zone2_high_eur") or auto_data.get("zone2_high_eur") or 0.0),
            limit2_eur=float(body.get("limit2_eur") or auto_data.get("limit2_eur") or 0.0),
            stop_loss_eur=float(body.get("stop_loss_eur") or auto_data.get("stop_loss_eur") or 0.0),
            target_sell_eur=float(body.get("target_sell_eur") or auto_data.get("target_sell_eur") or 0.0),
            notes=str(body.get("notes") or ""),
        )
        return {"ok": True, **saved}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/portfolio/wishlist/{symbol}/autofill")
def api_autofill_wishlist_zones(symbol: str) -> dict[str, Any]:
    sym = resolve_symbol_alias(symbol)
    existing = next((w for w in list_wishlist_raw() if w["symbol"].upper() == sym.upper()), None)
    if not existing:
        raise HTTPException(status_code=404, detail=f"Wishlist item {sym} not found.")
    try:
        strat: StrategyMode = "swing" if existing.get("intent") == "SPEC" else "position"
        auto_data = _compute_auto_wishlist_zones_eur(sym, strategy=strat)
        saved = upsert_wishlist_item(
            symbol=sym,
            name=existing.get("name") or auto_data.get("name") or sym,
            intent=existing.get("intent") or "NEW",
            theme=existing.get("theme") or "",
            target_budget_eur=float(existing.get("target_budget_eur") or 0.0),
            zone1_low_eur=float(auto_data.get("zone1_low_eur") or 0.0),
            zone1_high_eur=float(auto_data.get("zone1_high_eur") or 0.0),
            limit1_eur=float(auto_data.get("limit1_eur") or 0.0),
            zone2_low_eur=float(auto_data.get("zone2_low_eur") or 0.0),
            zone2_high_eur=float(auto_data.get("zone2_high_eur") or 0.0),
            limit2_eur=float(auto_data.get("limit2_eur") or 0.0),
            stop_loss_eur=float(auto_data.get("stop_loss_eur") or 0.0),
            target_sell_eur=float(auto_data.get("target_sell_eur") or 0.0),
            notes=existing.get("notes") or "",
        )
        return {"ok": True, **saved}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.delete("/api/portfolio/wishlist/{symbol}")
def api_delete_wishlist(symbol: str) -> dict[str, Any]:
    removed = delete_wishlist_item(symbol)
    return {"ok": True, "removed": removed}


@app.get("/api/portfolio/schedule")
def api_get_schedule() -> list[dict[str, Any]]:
    ov = build_portfolio_overview()
    return ov.get("schedule") or []


@app.post("/api/portfolio/schedule")
def api_upsert_schedule(body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    try:
        res = upsert_schedule_item(
            exec_date=str(body.get("exec_date") or ""),
            time_window=str(body.get("time_window") or ""),
            wave=str(body.get("wave") or ""),
            order_type=str(body.get("order_type") or "SELL"),
            symbol=str(body.get("symbol") or ""),
            name=str(body.get("name") or ""),
            shares=float(body.get("shares") or 0.0),
            target_price_eur=float(body.get("target_price_eur") or 0.0),
            stop_loss_eur=float(body.get("stop_loss_eur") or 0.0),
            budget_eur=float(body.get("budget_eur") or 0.0),
            status=str(body.get("status") or "PENDING"),
            notes=str(body.get("notes") or ""),
            sort_order=int(body.get("sort_order") or 0),
            item_id=int(body["id"]) if body.get("id") else None,
        )
        return {"ok": True, **res}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.patch("/api/portfolio/schedule/{item_id}")
def api_patch_schedule(item_id: int, body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    try:
        res = patch_schedule_item(
            item_id=item_id,
            status=body.get("status"),
            notes=body.get("notes"),
            target_price_eur=float(body["target_price_eur"]) if body.get("target_price_eur") is not None else None,
            exec_date=body.get("exec_date"),
        )
        return {"ok": True, **res}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.delete("/api/portfolio/schedule/{item_id}")
def api_delete_schedule(item_id: int) -> dict[str, Any]:
    removed = delete_schedule_item(item_id)
    return {"ok": True, "removed": removed}


@app.get("/api/portfolio/news")
def api_get_portfolio_news(
    scope: str = Query("top", description="top, all, planned, or wishlist"),
    lang: str = Query("both", description="de, en, or both"),
    limit_tickers: int = Query(15, ge=1, le=25),
    per_ticker: int = Query(3, ge=1, le=8),
    symbol: str = Query("", description="Optional single ticker filter"),
) -> dict[str, Any]:
    return build_portfolio_news_and_briefing(
        scope=scope,
        lang=lang,
        limit_tickers=limit_tickers,
        per_ticker=per_ticker,
        symbol_filter=symbol,
    )


# =============================================================================
# RADAR-AGENT ENDPOINTS (ZONE GUARDIAN, TR CASH MANAGER & OPPORTUNITY SCANNER)
# =============================================================================

@app.get("/api/agent/run")
def api_run_radar_agent(
    universe: str = Query("all_leaders"),
    strategy: StrategyMode = Query("position"),
    alert_threshold_pct: float = Query(4.5, ge=0.5, le=15.0),
    min_rr: float = Query(2.0, ge=1.0, le=8.0),
) -> dict[str, Any]:
    from rradar.agent import run_radar_agent_scan

    return run_radar_agent_scan(
        universe=universe,
        strategy=strategy,
        alert_threshold_pct=alert_threshold_pct,
        min_rr=min_rr,
    )


@app.post("/api/agent/ai")
def api_run_radar_agent_ai(
    body: dict[str, Any] = Body(...),
    x_openrouter_key: str | None = Header(default=None),
) -> dict[str, Any]:
    from rradar.agent import run_radar_agent_llm_commentary, run_radar_agent_scan

    agent_data = body.get("agent_data") or run_radar_agent_scan(
        universe=str(body.get("universe") or "all_leaders"),
        strategy=body.get("strategy") or "position",
        alert_threshold_pct=float(body.get("alert_threshold_pct") or 4.5),
        min_rr=float(body.get("min_rr") or 2.0),
    )
    try:
        res = run_radar_agent_llm_commentary(
            agent_data=agent_data,
            openrouter_key_override=x_openrouter_key,
            model_override=str(body.get("model") or ""),
            lang=str(body.get("lang") or "de"),
        )
        return {"ok": True, **res}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/agent/mark-placed")
def api_agent_mark_order_placed(body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    res = mark_target_order_placed(
        symbol=str(body.get("symbol") or ""),
        side=str(body.get("side") or ""),
        target_price_eur=float(body.get("target_price_eur") or 0.0),
        isin=str(body.get("isin") or ""),
        schedule_id=int(body["schedule_id"]) if body.get("schedule_id") else None,
        placed=bool(body.get("placed", True)),
    )
    return {"ok": True, **res}


@app.get("/api/portfolio/export.csv")
def api_export_portfolio_csv() -> Response:
    csv_data = export_holdings_csv()
    return Response(
        content=csv_data,
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="rradar_portfolio_export.csv"'},
    )


@app.post("/api/portfolio/import")
def api_import_portfolio(body: dict[str, Any] = Body(...)) -> dict[str, Any]:
    csv_text = str(body.get("csv_text") or "")
    if not csv_text.strip():
        raise HTTPException(status_code=400, detail="Empty CSV content.")
    try:
        res = import_csv_to_sqlite(csv_text)
        return {"ok": True, **res}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.delete("/api/portfolio")
def api_clear_portfolio() -> dict[str, Any]:
    clear_portfolio()
    return {"ok": True}


app.mount("/static", StaticFiles(directory=str(WEB_DIR)), name="static")


@app.get("/")
def serve_index() -> FileResponse:
    return FileResponse(str(WEB_DIR / "index.html"))
