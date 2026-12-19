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

    openrouter_api_key: str = os.getenv("OPENROUTER_API_KEY", "").strip()
    openrouter_model: str = os.getenv(
        "OPENROUTER_MODEL", "google/gemini-3.1-pro-preview"
    ).strip()

    gemini_api_key: str = os.getenv("GEMINI_API_KEY", "").strip()
    gemini_model: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()

    openai_api_key: str = os.getenv("OPENAI_API_KEY", "").strip()
    openai_base_url: str = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").strip()
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-5.4").strip()

    alpaca_api_key: str = os.getenv("ALPACA_API_KEY", "").strip()
    alpaca_secret_key: str = os.getenv("ALPACA_SECRET_KEY", "").strip()
    alpaca_base_url: str = os.getenv(
        "ALPACA_BASE_URL", "https://paper-api.alpaca.markets"
    ).strip()


SETTINGS = Settings()

# Curated up-to-date OpenRouter models across Google Gemini, Anthropic Claude, and OpenAI
# Users can also dynamically load live models from OpenRouter (/api/openrouter/models) or enter any custom slug.
DEFAULT_OPENROUTER_MODELS: list[dict[str, str]] = [
    # Google Gemini
    {"id": "google/gemini-3.1-pro-preview", "provider": "Google", "label": "Gemini 3.1 Pro Preview"},
    {"id": "google/gemini-3.1-flash-lite", "provider": "Google", "label": "Gemini 3.1 Flash Lite (Fast)"},
    {"id": "google/gemini-helium", "provider": "Google", "label": "Gemini Helium"},
    {"id": "google/gemini-4-argon", "provider": "Google", "label": "Gemini 4 Argon (Reasoning)"},
    {"id": "google/gemini-2.5-pro", "provider": "Google", "label": "Gemini 2.5 Pro"},
    {"id": "google/gemini-2.5-flash", "provider": "Google", "label": "Gemini 2.5 Flash"},
    # Anthropic Claude
    {"id": "anthropic/claude-sonnet-5.5", "provider": "Anthropic", "label": "Claude Sonnet 5.5"},
    {"id": "anthropic/claude-opus-5.5", "provider": "Anthropic", "label": "Claude Opus 5.5 (Flagship)"},
    {"id": "anthropic/claude-fable-5.2", "provider": "Anthropic", "label": "Claude Fable 5.2"},
    {"id": "anthropic/claude-sonnet-4.5", "provider": "Anthropic", "label": "Claude Sonnet 4.5"},
    # OpenAI
    {"id": "openai/gpt-5.5", "provider": "OpenAI", "label": "GPT-5.5"},
    {"id": "openai/gpt-5.5-pro", "provider": "OpenAI", "label": "GPT-5.5 Pro"},
    {"id": "openai/gpt-5.4", "provider": "OpenAI", "label": "GPT-5.4"},
    {"id": "openai/gpt-5", "provider": "OpenAI", "label": "GPT-5"},
    {"id": "openai/gpt-6-luna", "provider": "OpenAI", "label": "GPT-6 Luna (Fast)"},
    {"id": "openai/gpt-6-sol", "provider": "OpenAI", "label": "GPT-6 Sol (Reasoning)"},
]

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
