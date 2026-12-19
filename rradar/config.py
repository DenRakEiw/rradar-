from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    host: str = os.getenv("RRADAR_HOST", "127.0.0.1")
    port: int = int(os.getenv("RRADAR_PORT", "8000"))
    cache_ttl_seconds: int = int(os.getenv("RRADAR_CACHE_TTL_SECONDS", "300"))

    finnhub_api_key: str = os.getenv("FINNHUB_API_KEY", "").strip()

    gemini_api_key: str = os.getenv("GEMINI_API_KEY", "").strip()
    gemini_model: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()

    openai_api_key: str = os.getenv("OPENAI_API_KEY", "").strip()
    openai_base_url: str = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").strip()
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()

    alpaca_api_key: str = os.getenv("ALPACA_API_KEY", "").strip()
    alpaca_secret_key: str = os.getenv("ALPACA_SECRET_KEY", "").strip()
    alpaca_base_url: str = os.getenv(
        "ALPACA_BASE_URL", "https://paper-api.alpaca.markets"
    ).strip()


SETTINGS = Settings()

# Generic, public open-source watchlist presets (zero personal portfolio data)
WATCHLIST_PRESETS: dict[str, dict] = {
    "us_tech": {
        "label": {"en": "US Big Tech & Cloud", "de": "US Big Tech & Cloud"},
        "symbols": ["NVDA", "GOOGL", "MSFT", "AMZN", "META", "AAPL", "AVGO", "NFLX"],
    },
    "robotics_ai": {
        "label": {"en": "Robotics & Physical AI", "de": "Robotik & Physical AI"},
        "symbols": ["SYM", "ISRG", "TER", "TSLA", "9880.HK", "ABBN.SW", "NVDA", "GOOGL"],
    },
    "semiconductors": {
        "label": {"en": "Global Semiconductors", "de": "Globale Halbleiter"},
        "symbols": ["NVDA", "TSM", "AMD", "AVGO", "ASML", "AMAT", "ARM", "MU"],
    },
    "global_moats": {
        "label": {"en": "Global Moats & Compounders", "de": "Globale Burggräben & Substanz"},
        "symbols": ["BRK-B", "MUV2.DE", "SAP.DE", "SIE.DE", "HOT.DE", "COST", "V", "UNH"],
    },
}
