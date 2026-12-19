from __future__ import annotations

import threading
import time
from typing import Any

import pandas as pd
import yfinance as yf

from rradar.config import SETTINGS

_CACHE_LOCK = threading.Lock()
_OHLCV_CACHE: dict[tuple[str, str, str], tuple[float, pd.DataFrame, dict[str, Any]]] = {}

TIMEFRAME_MAP: dict[str, tuple[str, str]] = {
    # timeframe -> (default_period, yf_interval)
    "1d": ("2y", "1d"),
    "4h": ("6mo", "1h"),
    "1h": ("3mo", "1h"),
}


def _infer_exchange_and_currency(symbol: str, fast_info: Any) -> tuple[str, str]:
    sym = symbol.upper()
    currency = "USD"
    exchange = "US"
    try:
        if fast_info:
            c = getattr(fast_info, "currency", None) or (
                fast_info.get("currency") if isinstance(fast_info, dict) else None
            )
            ex = getattr(fast_info, "exchange", None) or (
                fast_info.get("exchange") if isinstance(fast_info, dict) else None
            )
            if c:
                currency = str(c).upper()
            if ex:
                exchange = str(ex).upper()
    except Exception:
        pass

    if sym.endswith(".HK"):
        currency = "HKD" if currency == "USD" else currency
        exchange = "HKEX"
    elif sym.endswith(".DE") or sym.endswith(".F"):
        currency = "EUR" if currency == "USD" else currency
        exchange = "XETRA"
    elif sym.endswith(".L"):
        exchange = "LSE"
    elif sym.endswith(".SW"):
        currency = "CHF" if currency == "USD" else currency
        exchange = "SIX"
    return exchange, currency


def fetch_ohlcv(
    symbol: str,
    timeframe: str = "1d",
    period_override: str | None = None,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Fetch OHLCV DataFrame + metadata for a symbol with thread-safe TTL caching."""
    clean_sym = symbol.strip().upper()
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

    # Flatten MultiIndex columns if returned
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

    if len(df) < 35:
        raise ValueError(
            f"Insufficient historical bars ({len(df)}) for symbol '{clean_sym}'."
        )

    exchange, currency = _infer_exchange_and_currency(clean_sym, None)
    short_name = clean_sym
    try:
        info = ticker.info or {}
        short_name = (
            info.get("shortName")
            or info.get("longName")
            or clean_sym
        )
        if info.get("currency"):
            currency = str(info["currency"]).upper()
        if info.get("exchange"):
            exchange = str(info["exchange"]).upper()
    except Exception:
        pass
    exchange, currency = _infer_exchange_and_currency(clean_sym, {"currency": currency, "exchange": exchange})

    meta = {
        "symbol": clean_sym,
        "name": str(short_name),
        "currency": currency,
        "exchange": exchange,
        "timeframe": tf,
    }

    with _CACHE_LOCK:
        _OHLCV_CACHE[cache_key] = (now, df.copy(), dict(meta))

    return df, meta
