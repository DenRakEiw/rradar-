from __future__ import annotations

import math
import threading
import time
from typing import Any

import numpy as np
import pandas as pd
import yfinance as yf

from rradar.config import SETTINGS, get_display_symbol, resolve_symbol_alias
from rradar.providers.fx import get_fx_rate_to_eur

_CACHE_LOCK = threading.Lock()
_OHLCV_CACHE: dict[tuple[str, str, str], tuple[float, pd.DataFrame, dict[str, Any]]] = {}
_QUOTE_CACHE: dict[str, tuple[float, dict[str, Any]]] = {}
_HISTORY_CURVE_CACHE: dict[tuple[str, str, str], tuple[float, dict[str, Any]]] = {}
_SYMBOL_CCY_CACHE: dict[str, str] = {}

_EUR_SUFFIXES = (
    ".DE", ".F", ".SG", ".MU", ".DU", ".HM", ".HA", ".BE",
    ".PA", ".AS", ".MI", ".MC", ".VI", ".BR", ".HE", ".IR", ".LS",
)
_DEAD_TICKERS = {"FTCHQ"}

TIMEFRAME_MAP: dict[str, tuple[str, str]] = {
    # timeframe -> (default_period, yf_interval)
    "1w": ("5y", "1wk"),
    "1d": ("5y", "1d"),
    "4h": ("6mo", "1h"),
    "1h": ("3mo", "1h"),
}

HISTORY_PERIOD_MAP: dict[str, str] = {
    "1m": "1mo",
    "3m": "3mo",
    "6m": "6mo",
    "1y": "1y",
    "3y": "3y",
}


def infer_symbol_currency_fast(symbol: str) -> str:
    """Fast currency inference by exchange suffix with one-time cached lookup for LSE (.L) symbols."""
    sym = symbol.strip().upper()
    with _CACHE_LOCK:
        if sym in _SYMBOL_CCY_CACHE:
            return _SYMBOL_CCY_CACHE[sym]

    ccy = "USD"
    if sym.endswith(_EUR_SUFFIXES):
        ccy = "EUR"
    elif sym.endswith(".HK"):
        ccy = "HKD"
    elif sym.endswith((".KS", ".KQ")):
        ccy = "KRW"
    elif sym.endswith(".SW"):
        ccy = "CHF"
    elif sym.endswith((".TO", ".V")):
        ccy = "CAD"
    elif sym.endswith(".AX"):
        ccy = "AUD"
    elif sym.endswith(".T"):
        ccy = "JPY"
    elif sym.endswith(".L"):
        # LSE listings can be GBp (pence), GBP, USD, or EUR -> inspect once & cache
        ccy = "GBp"
        try:
            info = yf.Ticker(sym).info or {}
            if info.get("currency"):
                ccy = str(info["currency"])
        except Exception:
            pass

    with _CACHE_LOCK:
        _SYMBOL_CCY_CACHE[sym] = ccy
    return ccy


def _infer_exchange_and_currency(symbol: str, fast_info: Any) -> tuple[str, str]:
    sym = symbol.upper()
    currency = "USD"
    exchange = "US"
    try:
        if isinstance(fast_info, dict):
            if fast_info.get("currency"):
                currency = str(fast_info["currency"])
            if fast_info.get("exchange"):
                exchange = str(fast_info["exchange"]).upper()
    except Exception:
        pass

    if sym.endswith(".HK"):
        currency = "HKD" if currency.upper() == "USD" else currency
        exchange = "HKEX"
    elif sym.endswith(_EUR_SUFFIXES):
        currency = "EUR" if currency.upper() == "USD" else currency
        exchange = "XETRA" if sym.endswith(".DE") else "EU"
    elif sym.endswith(".L"):
        exchange = "LSE"
    elif sym.endswith(".SW"):
        currency = "CHF" if currency.upper() == "USD" else currency
        exchange = "SIX"
    elif sym.endswith((".KS", ".KQ")):
        currency = "KRW" if currency.upper() == "USD" else currency
        exchange = "KRX"
    return exchange, currency


def _extract_close_series(raw_df: pd.DataFrame | None, sym: str, is_single: bool) -> pd.Series:
    if raw_df is None or raw_df.empty:
        return pd.Series(dtype=float)
    if isinstance(raw_df.columns, pd.MultiIndex):
        if (sym, "Close") in raw_df.columns:
            return raw_df[(sym, "Close")].dropna()
        if ("Close", sym) in raw_df.columns:
            return raw_df[("Close", sym)].dropna()
        # Case-insensitive ticker match
        lvl0 = [str(c[0]).upper() for c in raw_df.columns]
        lvl1 = [str(c[1]).upper() for c in raw_df.columns]
        for idx, col in enumerate(raw_df.columns):
            if lvl0[idx] == sym and lvl1[idx] == "CLOSE":
                return raw_df[col].dropna()
            if lvl1[idx] == sym and lvl0[idx] == "CLOSE":
                return raw_df[col].dropna()
        return pd.Series(dtype=float)
    if is_single and "Close" in raw_df.columns:
        return raw_df["Close"].dropna()
    return pd.Series(dtype=float)


def fetch_quotes_batch(tickers: list[str], ttl_seconds: int = 120) -> dict[str, dict[str, Any]]:
    """
    Fetch live price, previous close, daily % change, and EUR-converted prices for many tickers in one fast batch.
    Eliminates the >=30-bar chart constraint and handles weekend NaN rows cleanly.
    """
    cleaned: list[str] = []
    alias_to_orig: dict[str, list[str]] = {}
    seen: set[str] = set()
    for raw in tickers:
        orig = (raw or "").strip().upper()
        if not orig:
            continue
        s = resolve_symbol_alias(orig)
        alias_to_orig.setdefault(s, []).append(orig)
        if s not in seen:
            seen.add(s)
            cleaned.append(s)

    now = time.time()
    out: dict[str, dict[str, Any]] = {}
    missing: list[str] = []

    with _CACHE_LOCK:
        for s in cleaned:
            if s in _DEAD_TICKERS:
                out[s] = {
                    "ticker": s,
                    "currency": "USD",
                    "last_price": 0.0,
                    "prev_close": 0.0,
                    "price_eur": 0.0,
                    "prev_close_eur": 0.0,
                    "day_change_pct": 0.0,
                }
                continue
            cached = _QUOTE_CACHE.get(s)
            if cached and (now - cached[0]) < ttl_seconds:
                out[s] = dict(cached[1])
            else:
                missing.append(s)

    if missing:
        batch_df: pd.DataFrame | None = None
        try:
            batch_df = yf.download(
                tickers=missing if len(missing) > 1 else missing[0],
                period="10d",
                interval="1d",
                auto_adjust=True,
                group_by="ticker",
                threads=True,
                progress=False,
            )
        except Exception:
            batch_df = None

        is_single = len(missing) == 1
        for s in missing:
            closes = _extract_close_series(batch_df, s, is_single=is_single)
            if closes.empty:
                try:
                    fallback_h = yf.Ticker(s).history(period="10d", interval="1d", auto_adjust=True)
                    if fallback_h is not None and not fallback_h.empty and "Close" in fallback_h.columns:
                        closes = fallback_h["Close"].dropna()
                except Exception:
                    closes = pd.Series(dtype=float)

            if closes.empty:
                q = {
                    "ticker": s,
                    "currency": "EUR",
                    "last_price": 0.0,
                    "prev_close": 0.0,
                    "price_eur": 0.0,
                    "prev_close_eur": 0.0,
                    "day_change_pct": 0.0,
                }
            else:
                last_c = float(closes.iloc[-1])
                prev_c = float(closes.iloc[-2]) if len(closes) >= 2 else last_c
                ccy = infer_symbol_currency_fast(s)
                fx = get_fx_rate_to_eur(ccy)
                p_eur = last_c * fx
                prev_eur = prev_c * fx
                chg_pct = ((last_c / prev_c) - 1.0) * 100.0 if prev_c > 0 else 0.0
                q = {
                    "ticker": s,
                    "currency": ccy,
                    "last_price": round(last_c, 4),
                    "prev_close": round(prev_c, 4),
                    "price_eur": round(p_eur, 4),
                    "prev_close_eur": round(prev_eur, 4),
                    "day_change_pct": round(chg_pct, 2),
                }

            out[s] = q
            for orig_alias in alias_to_orig.get(s, []):
                out[orig_alias] = q
            if q["price_eur"] > 0:
                with _CACHE_LOCK:
                    _QUOTE_CACHE[s] = (now, dict(q))

    for s, orig_list in alias_to_orig.items():
        if s in out:
            for orig_alias in orig_list:
                out[orig_alias] = out[s]

    return out


def fetch_portfolio_history_curve(
    holdings: list[dict[str, Any]],
    period: str = "1y",
    benchmark: str = "SPPW.DE",
    current_total_mkt_eur: float | None = None,
) -> dict[str, Any]:
    """
    Compute chain-linked historical performance curve (%) & anchored EUR value curve of the portfolio
    vs. a benchmark ETF (default: SPPW.DE = SPDR MSCI World EUR).
    Handles holidays across HKEX/Xetra/US and mid-period IPOs without jumps.
    """
    p_key = period.lower() if period.lower() in HISTORY_PERIOD_MAP else "1y"
    yf_period = HISTORY_PERIOD_MAP[p_key]
    bench_sym = (benchmark or "SPPW.DE").strip().upper()

    valid_holdings = [
        h for h in holdings
        if h.get("ticker") and h["ticker"].upper() not in _DEAD_TICKERS and float(h.get("shares", 0)) > 0
    ]
    if not valid_holdings:
        return {
            "period": p_key,
            "benchmark": bench_sym,
            "period_return_pct": 0.0,
            "period_gain_eur": 0.0,
            "benchmark_return_pct": 0.0,
            "alpha_pct": 0.0,
            "volatility_pct": 0.0,
            "max_drawdown_pct": 0.0,
            "points": [],
        }

    sig = ",".join(sorted(f"{h['ticker'].upper()}:{round(float(h['shares']),4)}" for h in valid_holdings))
    cache_key = (sig, p_key, bench_sym)
    now = time.time()
    with _CACHE_LOCK:
        cached = _HISTORY_CURVE_CACHE.get(cache_key)
        if cached and (now - cached[0]) < 300:
            return dict(cached[1])

    shares_by_sym: dict[str, float] = {}
    for h in valid_holdings:
        s = h["ticker"].strip().upper()
        shares_by_sym[s] = shares_by_sym.get(s, 0.0) + float(h["shares"])

    all_syms = list(shares_by_sym.keys())
    if bench_sym not in all_syms:
        all_syms.append(bench_sym)

    raw_df = yf.download(
        tickers=all_syms if len(all_syms) > 1 else all_syms[0],
        period=yf_period,
        interval="1d",
        auto_adjust=True,
        group_by="ticker",
        threads=True,
        progress=False,
    )

    is_single = len(all_syms) == 1
    series_dict: dict[str, pd.Series] = {}
    for sym in all_syms:
        ser = _extract_close_series(raw_df, sym, is_single=is_single)
        if ser.empty:
            continue
        ser.index = pd.to_datetime(ser.index).tz_localize(None).normalize()
        ser = ser[~ser.index.duplicated(keep="last")]
        ccy = infer_symbol_currency_fast(sym)
        fx = get_fx_rate_to_eur(ccy)
        series_dict[sym] = ser * fx

    # Benchmark fallback if European ETF symbol unavailable
    if bench_sym not in series_dict or series_dict[bench_sym].empty:
        fallback_bench = "URTH" if "SPPW" in bench_sym else ("SPY" if "SXR8" in bench_sym else "QQQ")
        try:
            fb_h = yf.Ticker(fallback_bench).history(period=yf_period, interval="1d", auto_adjust=True)
            if fb_h is not None and not fb_h.empty:
                b_ser = fb_h["Close"].dropna()
                b_ser.index = pd.to_datetime(b_ser.index).tz_localize(None).normalize()
                b_ser = b_ser[~b_ser.index.duplicated(keep="last")]
                series_dict[bench_sym] = b_ser * get_fx_rate_to_eur("USD")
        except Exception:
            pass

    pf_syms = [s for s in shares_by_sym if s in series_dict and not series_dict[s].empty]
    if not pf_syms:
        return {
            "period": p_key,
            "benchmark": bench_sym,
            "period_return_pct": 0.0,
            "period_gain_eur": 0.0,
            "benchmark_return_pct": 0.0,
            "alpha_pct": 0.0,
            "volatility_pct": 0.0,
            "max_drawdown_pct": 0.0,
            "points": [],
        }

    # Combine daily EUR close prices; forward-fill holidays ONLY (keep pre-IPO dates NaN!)
    price_df = pd.DataFrame({s: series_dict[s] for s in pf_syms}).sort_index().ffill()
    val_df = price_df.mul(pd.Series({s: shares_by_sym[s] for s in pf_syms}), axis=1)

    # Chain-linked daily portfolio return across assets valid on both t-1 and t
    prev_val_df = val_df.shift(1)
    valid_both = val_df.notna() & prev_val_df.notna()
    num = val_df.where(valid_both, 0.0).sum(axis=1)
    den = prev_val_df.where(valid_both, 0.0).sum(axis=1)

    daily_ret = pd.Series(0.0, index=val_df.index)
    mask = den > 0
    daily_ret.loc[mask] = (num.loc[mask] / den.loc[mask]) - 1.0
    daily_ret.iloc[0] = 0.0

    cum_idx = (1.0 + daily_ret).cumprod()
    anchor_eur = (
        float(current_total_mkt_eur)
        if current_total_mkt_eur and current_total_mkt_eur > 0
        else float(val_df.iloc[-1].dropna().sum())
    )
    end_idx = float(cum_idx.iloc[-1]) if float(cum_idx.iloc[-1]) > 0 else 1.0
    pf_eur_series = anchor_eur * (cum_idx / end_idx)
    pf_pct_series = (cum_idx - 1.0) * 100.0

    # Align benchmark series
    if bench_sym in series_dict and not series_dict[bench_sym].empty:
        b_aligned = series_dict[bench_sym].reindex(val_df.index).ffill().bfill()
        b0 = float(b_aligned.iloc[0]) if float(b_aligned.iloc[0]) > 0 else 1.0
        bench_pct_series = ((b_aligned / b0) - 1.0) * 100.0
    else:
        bench_pct_series = pd.Series(0.0, index=val_df.index)

    points = []
    for dt_idx in val_df.index:
        points.append(
            {
                "time": dt_idx.strftime("%Y-%m-%d"),
                "portfolio_pct": round(float(pf_pct_series.loc[dt_idx]), 2),
                "benchmark_pct": round(float(bench_pct_series.loc[dt_idx]), 2),
                "portfolio_eur": round(float(pf_eur_series.loc[dt_idx]), 2),
            }
        )

    period_ret = round(float(pf_pct_series.iloc[-1]), 2)
    bench_ret = round(float(bench_pct_series.iloc[-1]), 2)
    period_gain_eur = round(float(pf_eur_series.iloc[-1] - pf_eur_series.iloc[0]), 2)
    vol_pct = round(float(daily_ret.iloc[1:].std() * math.sqrt(252) * 100.0), 2) if len(daily_ret) > 3 else 0.0
    dd_series = ((cum_idx / cum_idx.cummax()) - 1.0) * 100.0
    max_dd_pct = round(abs(float(dd_series.min())), 2) if len(dd_series) else 0.0

    result = {
        "period": p_key,
        "benchmark": bench_sym,
        "period_return_pct": period_ret,
        "period_gain_eur": period_gain_eur,
        "benchmark_return_pct": bench_ret,
        "alpha_pct": round(period_ret - bench_ret, 2),
        "volatility_pct": vol_pct if not np.isnan(vol_pct) else 0.0,
        "max_drawdown_pct": max_dd_pct,
        "points": points,
    }
    with _CACHE_LOCK:
        _HISTORY_CURVE_CACHE[cache_key] = (now, dict(result))
    return result


def fetch_ohlcv(
    symbol: str,
    timeframe: str = "1d",
    period_override: str | None = None,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Fetch OHLCV DataFrame + metadata for a symbol with thread-safe TTL caching."""
    clean_sym = resolve_symbol_alias(symbol)
    tf = timeframe.lower() if timeframe.lower() in TIMEFRAME_MAP else "1d"
    default_period, yf_interval = TIMEFRAME_MAP[tf]
    period = period_override or default_period

    cache_key = (clean_sym, tf, period)
    now = time.time()

    with _CACHE_LOCK:
        cached = _OHLCV_CACHE.get(cache_key)
        if cached and (now - cached[0]) < SETTINGS.cache_ttl_seconds:
            return cached[1].copy(), dict(cached[2])

    ticker = yf.Ticker(clean_sym)
    df = ticker.history(period=period, interval=yf_interval, auto_adjust=True)

    if df is None or df.empty:
        raise ValueError(f"No market data found for symbol '{clean_sym}'.")

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [col[0] for col in df.columns]

    required_cols = ["Open", "High", "Low", "Close", "Volume"]
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing column '{col}' in market data for '{clean_sym}'.")

    df = df[required_cols].dropna(subset=["Open", "High", "Low", "Close"]).copy()
    df["Volume"] = df["Volume"].fillna(0.0)

    if tf == "4h":
        df = (
            df.resample("4h")
            .agg(
                {
                    "Open": "first",
                    "High": "max",
                    "Low": "min",
                    "Close": "last",
                    "Volume": "sum",
                }
            )
            .dropna(subset=["Open", "High", "Low", "Close"])
        )

    if len(df) < 30:
        raise ValueError(
            f"Insufficient historical bars ({len(df)}) for symbol '{clean_sym}'."
        )

    short_name = clean_sym
    raw_cur = None
    raw_ex = None
    try:
        info = ticker.info or {}
        short_name = info.get("shortName") or info.get("longName") or clean_sym
        raw_cur = info.get("currency")
        raw_ex = info.get("exchange")
    except Exception:
        pass

    exchange, currency = _infer_exchange_and_currency(
        clean_sym, {"currency": raw_cur, "exchange": raw_ex}
    )

    with _CACHE_LOCK:
        _SYMBOL_CCY_CACHE[clean_sym] = currency

    meta = {
        "symbol": clean_sym,
        "display_symbol": get_display_symbol(clean_sym),
        "name": str(short_name),
        "currency": currency,
        "exchange": exchange,
        "timeframe": tf,
    }

    with _CACHE_LOCK:
        _OHLCV_CACHE[cache_key] = (now, df.copy(), dict(meta))

    return df, meta
