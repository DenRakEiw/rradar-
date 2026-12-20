from __future__ import annotations

import threading
import time
import yfinance as yf

from rradar.config import SETTINGS

_FX_LOCK = threading.Lock()
# Maps source currency (e.g. "USD", "HKD") -> (timestamp, rate_to_eur) where price_in_eur = price_in_ccy * rate_to_eur
_FX_CACHE: dict[str, tuple[float, float]] = {}

# Fallback rates if Yahoo FX endpoint is briefly unreachable
_FALLBACK_TO_EUR: dict[str, float] = {
    "EUR": 1.0,
    "USD": 0.9336,  # ~1.0711 USD per EUR
    "HKD": 0.1200,  # ~8.33 HKD per EUR
    "CHF": 1.0650,
    "GBP": 1.1950,
    "GBX": 0.01195,
    "JPY": 0.0062,
    "KRW": 0.00068,
    "CAD": 0.6650,
    "AUD": 0.6000,
}


def get_fx_rate_to_eur(currency: str) -> float:
    """
    Return multiplier `rate` such that `amount_in_eur = amount_in_currency * rate`.
    Uses cached live Yahoo Finance FX quotes (e.g. EURUSD=X -> rate = 1 / eur_per_ccy).
    """
    ccy = (currency or "USD").strip().upper()
    if ccy == "EUR":
        return 1.0

    # British pence (GBp / GBX)
    is_pence = currency == "GBp" or ccy == "GBX"
    lookup_ccy = "GBP" if is_pence else ccy

    now = time.time()
    with _FX_LOCK:
        cached = _FX_CACHE.get(ccy)
        if cached and (now - cached[0]) < max(SETTINGS.cache_ttl_seconds, 600):
            return cached[1]

    rate: float | None = None
    try:
        pair = f"EUR{lookup_ccy}=X"
        hist = yf.Ticker(pair).history(period="5d", interval="1d")
        if hist is not None and not hist.empty:
            eur_to_ccy = float(hist["Close"].dropna().iloc[-1])
            if eur_to_ccy > 0:
                rate = 1.0 / eur_to_ccy
    except Exception:
        rate = None

    if rate is None:
        rate = _FALLBACK_TO_EUR.get(lookup_ccy, 1.0)

    if is_pence:
        rate = rate / 100.0

    with _FX_LOCK:
        _FX_CACHE[ccy] = (now, rate)

    return rate
