from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from rradar import __version__
from rradar.ai.analyst import run_ai_catalyst_check
from rradar.ai.guardrails import build_guardrails
from rradar.config import SETTINGS, WATCHLIST_PRESETS
from rradar.engine.backtester import run_walk_forward_backtest
from rradar.engine.indicators import compute_indicators, detect_support_resistance
from rradar.engine.setups import evaluate_setup
from rradar.models import (
    AICheckResult,
    BacktestResult,
    Candle,
    PaperOrderRequest,
    ScanRow,
    StrategyMode,
    TickerAnalysis,
)
from rradar.providers.alpaca_paper import (
    is_alpaca_configured,
    submit_alpaca_bracket_order,
)
from rradar.providers.market_data import fetch_ohlcv
from rradar.providers.news_earnings import fetch_earnings_and_news

WEB_DIR = Path(__file__).resolve().parent.parent / "web"

app = FastAPI(
    title="rradar API",
    description="Open-Source Risk/Reward (CRV), Multi-Strategy & Institutional Support/Resistance Radar",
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
    account_size: float = 10000.0,
    risk_pct: float = 1.0,
    max_position_pct: float = 20.0,
    min_rr: float = 2.0,
    include_news: bool = True,
    max_candles: int = 320,
) -> TickerAnalysis:
    df_raw, meta = fetch_ohlcv(symbol, timeframe=timeframe)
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

    candles: list[Candle] = []
    if max_candles > 0:
        candle_count = 450 if strategy == "longterm" else (320 if strategy == "position" else max_candles)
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
        currency=meta["currency"],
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
        supports=supports,
        resistances=resistances,
        guardrails=guardrails,
        earnings_date=earnings_date,
        days_to_earnings=days_to_earnings,
        headlines=headlines,
        candles=candles,
    )


@app.get("/api/status")
def api_status() -> dict[str, Any]:
    return {
        "version": __version__,
        "llm_enabled": bool(SETTINGS.gemini_api_key or SETTINGS.openai_api_key),
        "finnhub_enabled": bool(SETTINGS.finnhub_api_key),
        "alpaca_paper_enabled": is_alpaca_configured(),
    }


@app.get("/api/presets")
def api_presets() -> dict[str, Any]:
    return WATCHLIST_PRESETS


@app.get("/api/scan", response_model=list[ScanRow])
def api_scan(
    symbols: str = Query(..., description="Comma-separated ticker symbols"),
    timeframe: str = Query("1d"),
    strategy: StrategyMode = Query("swing"),
    account_size: float = Query(10000.0, gt=0),
    risk_pct: float = Query(1.0, gt=0, le=10),
    max_position_pct: float = Query(20.0, gt=0, le=100),
    min_rr: float = Query(2.0, gt=0.5, le=10),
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
            return ScanRow(
                symbol=a.symbol,
                name=a.name,
                currency=a.currency,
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

    results.sort(
        key=lambda r: (1 if r.actionable else 0, r.score, r.rr_ratio),
        reverse=True,
    )
    return results


@app.get("/api/ticker/{symbol}", response_model=TickerAnalysis)
def api_ticker_detail(
    symbol: str,
    timeframe: str = Query("1d"),
    strategy: StrategyMode = Query("swing"),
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
    period: str = Query("3y", description="yfinance period, e.g. 2y, 3y, 5y"),
    strategy: StrategyMode = Query("swing"),
    min_rr: float = Query(2.0, gt=0.5, le=10),
    risk_pct: float = Query(1.0, gt=0.1, le=10),
) -> BacktestResult:
    allowed_periods = {"1y", "2y", "3y", "5y"}
    p = period.lower() if period.lower() in allowed_periods else ("5y" if strategy == "longterm" else "3y")
    try:
        df_raw, meta = fetch_ohlcv(symbol, timeframe="1d", period_override=p)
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
    min_rr: float = Query(2.0, gt=0.5, le=10),
) -> AICheckResult:
    try:
        analysis = build_ticker_analysis(
            symbol=symbol,
            timeframe=timeframe,
            strategy=strategy,
            min_rr=min_rr,
            include_news=True,
            max_candles=0,
        )
        return run_ai_catalyst_check(analysis)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"AI check failed: {exc}") from exc


@app.post("/api/paper-order")
def api_paper_order(req: PaperOrderRequest) -> dict[str, Any]:
    try:
        order = submit_alpaca_bracket_order(req)
        return {"status": "submitted", "order": order}
    except RuntimeError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


app.mount("/static", StaticFiles(directory=str(WEB_DIR)), name="static")


@app.get("/")
def serve_index() -> FileResponse:
    return FileResponse(str(WEB_DIR / "index.html"))
