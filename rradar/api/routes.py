from __future__ import annotations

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
from rradar.config import SETTINGS, WATCHLIST_PRESETS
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
    clear_portfolio,
    get_holding_for_symbol,
    import_csv_to_sqlite,
    list_holdings_raw,
)
from rradar.providers.alpaca_paper import (
    is_alpaca_configured,
    submit_alpaca_bracket_order,
)
from rradar.providers.fx import get_fx_rate_to_eur
from rradar.providers.market_data import fetch_ohlcv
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

    # Convert OHLC prices to EUR when Trade-Republic EUR mode is active
    if currency_mode == "EUR" and native_ccy != "EUR":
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
        df, last_close, atr, strategy=strategy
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
        holding_snap = HoldingSnapshot(
            isin=raw_hold["isin"],
            ticker=raw_hold["ticker"],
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
        s = raw.strip().upper()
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
    raw_list = list_holdings_raw()
    if not raw_list:
        return {
            "count": 0,
            "total_invested_eur": 0.0,
            "total_market_value_eur": 0.0,
            "total_pnl_eur": 0.0,
            "total_pnl_pct": 0.0,
            "loss_harvest_pot_eur": 0.0,
            "total_dividends_eur": 0.0,
            "holdings": [],
        }

    def _enrich(h: dict[str, Any]) -> HoldingSnapshot:
        cur_p_eur = 0.0
        if h["isin"] != "KY30744W1070":  # Skip known dead/non-tradable Farfetch
            try:
                df_h, meta_h = fetch_ohlcv(h["ticker"], timeframe="1d", period_override="1mo")
                last_c = float(df_h["Close"].iloc[-1])
                fx = get_fx_rate_to_eur(meta_h["currency"])
                cur_p_eur = round(last_c * fx, 4)
            except Exception:
                cur_p_eur = 0.0

        mkt_val = round(h["shares"] * cur_p_eur, 2)
        pnl_e = round(mkt_val - h["invested_eur"], 2) if cur_p_eur > 0 or h["isin"] == "KY30744W1070" else 0.0
        pnl_p = round((pnl_e / h["invested_eur"]) * 100.0, 2) if h["invested_eur"] > 0 else 0.0

        badge = "HOLD"
        if h["isin"] == "KY30744W1070" or (cur_p_eur == 0 and h["invested_eur"] > 0):
            badge = "UNQUOTED"
        elif pnl_e <= -35.0:
            badge = "LOSS_HARVEST"
        elif abs(pnl_e) < 60.0 and mkt_val < 1500.0:
            badge = "CLEANUP_0"
        elif pnl_p >= 30.0:
            badge = "WINNER"

        return HoldingSnapshot(
            isin=h["isin"],
            ticker=h["ticker"],
            name=h["name"],
            asset_class=h["asset_class"],
            shares=round(h["shares"], 4),
            buy_in_eur=round(h["buy_in_eur"], 2),
            invested_eur=round(h["invested_eur"], 2),
            current_price_eur=round(cur_p_eur, 2),
            market_value_eur=mkt_val,
            pnl_eur=pnl_e,
            pnl_pct=pnl_p,
            dividends_eur=round(h.get("dividends_eur", 0.0), 2),
            signal_badge=badge,
        )

    with ThreadPoolExecutor(max_workers=8) as pool:
        enriched = list(pool.map(_enrich, raw_list))

    tot_mkt = round(sum(x.market_value_eur for x in enriched), 2)
    tot_inv = round(sum(x.invested_eur for x in enriched), 2)
    for x in enriched:
        x.weight_pct = round((x.market_value_eur / tot_mkt) * 100.0, 2) if tot_mkt > 0 else 0.0
        if x.weight_pct >= 12.0:
            x.signal_badge = "CLUSTER_RISK"

    enriched.sort(key=lambda x: x.market_value_eur, reverse=True)
    tot_pnl = round(tot_mkt - tot_inv, 2)
    tot_pnl_pct = round((tot_pnl / tot_inv) * 100.0, 2) if tot_inv > 0 else 0.0
    loss_pot = round(sum(x.pnl_eur for x in enriched if x.pnl_eur < 0 and x.asset_class == "STOCK"), 2)
    tot_div = round(sum(x.dividends_eur for x in enriched), 2)

    return {
        "count": len(enriched),
        "total_invested_eur": tot_inv,
        "total_market_value_eur": tot_mkt,
        "total_pnl_eur": tot_pnl,
        "total_pnl_pct": tot_pnl_pct,
        "loss_harvest_pot_eur": loss_pot,
        "total_dividends_eur": tot_div,
        "holdings": [x.model_dump() for x in enriched],
    }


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
