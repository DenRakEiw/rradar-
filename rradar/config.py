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

# Smart input aliases: typing "BYD" resolves to BYD Company (1211.HK) instead of Boyd Gaming (NYSE: BYD)
SYMBOL_ALIASES: dict[str, str] = {
    "BYD": "1211.HK",
    "BYD.HK": "1211.HK",
    "UBTECH": "9880.HK",
    "TENCENT": "0700.HK",
    "XIAOMI": "1810.HK",
    "MEITUAN": "3690.HK",
    "ALIBABA.HK": "9988.HK",
    "BAIDU.HK": "9888.HK",
    "SKHYNIX": "HY9H.F",
    "RHEINMETALL": "RHM.DE",
    "BRK.B": "BRK-B",
    "BERKSHIRE": "BRK-B",
    "INVE-B": "INVE-B.ST",
    "INVESTOR": "INVE-B.ST",
    "EWG2": "EWG2.SG",
    "EUWAX": "EWG2.SG",
    "ANTHROPIC": "ANT",
    "CLAUDE": "ANT",
    "NASDAQ": "^NDX",
    "NASDAQ100": "^NDX",
    "NDX": "^NDX",
    "SP500": "^GSPC",
    "S&P500": "^GSPC",
    "SPX": "^GSPC",
    "DOW": "^DJI",
    "DOWJONES": "^DJI",
    "DJI": "^DJI",
    "DAX": "^GDAXI",
    "RUSSELL": "^RUT",
}

# Clean human-readable display symbols for numeric HKEX codes, indices, and Xetra/European tickers
SYMBOL_DISPLAY_NAMES: dict[str, str] = {
    "^NDX": "NASDAQ 100",
    "^IXIC": "NASDAQ Comp.",
    "^GSPC": "S&P 500",
    "^DJI": "Dow Jones 30",
    "^RUT": "Russell 2000",
    "^GDAXI": "DAX 40",
    "^STOXX50E": "Euro Stoxx 50",
    "^N225": "Nikkei 225",
    "^HSI": "Hang Seng",
    "GC=F": "Gold (USD/oz)",
    "BTC-USD": "Bitcoin",
    "1211.HK": "BYD",
    "9880.HK": "UBTECH",
    "INVE-B.ST": "Investor AB",
    "BRK-B": "Berkshire B",
    "9988.HK": "Alibaba",
    "0700.HK": "Tencent",
    "1810.HK": "Xiaomi",
    "3690.HK": "Meituan",
    "9888.HK": "Baidu",
    "1072.HK": "Dongfang",
    "HY9H.F": "SK Hynix",
    "000660.KS": "SK Hynix",
    "SPPW.DE": "MSCI World",
    "MWRD.PA": "MSCI World (Amundi)",
    "IS3N.DE": "MSCI EM",
    "SXR8.DE": "S&P 500 ETF",
    "SXRV.DE": "NASDAQ 100 ETF",
    "VGWD.DE": "All-World Div",
    "PPFB.DE": "Physical Gold",
    "EWG2.SG": "Euwax Gold II",
    "36B3.DE": "World Health",
    "2B76.DE": "Robotics ETF",
    "XAIX.DE": "AI & Big Data ETF",
    "XDEW.DE": "S&P 500 Equal Wt",
    "EXUS.DE": "World ex-USA ETF",
    "IS3S.DE": "World Value ETF",
    "VVSM.DE": "Semiconductor ETF",
    "MUV2.DE": "Münchener Rück",
    "HNR1.DE": "Hannover Rück",
    "ALV.DE": "Allianz",
    "RHM.DE": "Rheinmetall",
    "HOT.DE": "Hochtief",
    "DTE.DE": "Dt. Telekom",
    "BEI.DE": "Beiersdorf",
    "ADS.DE": "Adidas",
    "SIE.DE": "Siemens",
    "SAP.DE": "SAP",
    "IFX.DE": "Infineon",
    "RWE.DE": "RWE",
    "AIXA.DE": "Aixtron",
    "ABBN.SW": "ABB",
    "ASML.AS": "ASML",
    "MC.PA": "LVMH",
    "OR.PA": "L'Oréal",
    "SU.PA": "Schneider El.",
    "AIR.PA": "Airbus",
    "RMS.PA": "Hermès",
    "RACE.MI": "Ferrari",
    "BATS.L": "BAT",
    "AZN.L": "AstraZeneca",
    "SHEL.L": "Shell",
}


def resolve_symbol_alias(symbol: str) -> str:
    clean = (symbol or "").strip().upper()
    if clean == "BYD.US":
        return "BYD"
    return SYMBOL_ALIASES.get(clean, clean)


def get_display_symbol(symbol: str) -> str:
    clean = (symbol or "").strip().upper()
    return SYMBOL_DISPLAY_NAMES.get(clean, clean)


# Curated up-to-date OpenRouter models across Google Gemini, Anthropic Claude, and OpenAI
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

# 13 Thematically Pure, Live-Verified Open-Source Watchlist Presets (zero personal data)
WATCHLIST_PRESETS: dict[str, dict] = {
    # --- GROUP 0: BENCHMARK INDICES & INDEX LEADERS ---
    "major_indices": {
        "category": {"en": "Major Indices & Benchmarks", "de": "Leitindizes & Markt-Radar"},
        "label": {"en": "Global Benchmark Indices (NASDAQ, S&P 500, Dow, DAX)", "de": "Welt-Leitindizes (NASDAQ 100, S&P 500, Dow, DAX)"},
        "desc": {
            "en": "Key global equity indices, small caps, Gold & Bitcoin for macro trend & pullback zones",
            "de": "NASDAQ 100, S&P 500, Dow Jones, Russell 2000, DAX 40, Euro Stoxx 50, Nikkei, Hang Seng, Gold & BTC",
        },
        "symbols": ["^NDX", "^GSPC", "^DJI", "^RUT", "^GDAXI", "^STOXX50E", "^N225", "^HSI", "GC=F", "BTC-USD"],
    },
    "nasdaq100_leaders": {
        "category": {"en": "Major Indices & Benchmarks", "de": "Leitindizes & Markt-Radar"},
        "label": {"en": "NASDAQ 100 — Top 15 Heavyweights", "de": "NASDAQ 100 — Top 15 Schwergewichte"},
        "desc": {
            "en": "Largest non-financial growth & technology leaders driving the NASDAQ 100",
            "de": "Die 15 größten Wachstums- & Technologie-Schwergewichte aus dem NASDAQ 100",
        },
        "symbols": ["AAPL", "MSFT", "NVDA", "AMZN", "AVGO", "META", "GOOGL", "TSLA", "COST", "NFLX", "AMD", "PEP", "LIN", "ADBE", "ISRG"],
    },
    "sp500_leaders": {
        "category": {"en": "Major Indices & Benchmarks", "de": "Leitindizes & Markt-Radar"},
        "label": {"en": "S&P 500 — Top 15 Market Leaders", "de": "S&P 500 — Top 15 Marktführer"},
        "desc": {
            "en": "Top 15 S&P 500 index heavyweights across Tech, Financials, Pharma, Energy & Retail",
            "de": "Die 15 größten S&P-500-Konzerne über Tech, Finanzen, Pharma, Energie & Handel",
        },
        "symbols": ["NVDA", "AAPL", "MSFT", "AMZN", "GOOGL", "META", "BRK-B", "AVGO", "LLY", "JPM", "V", "UNH", "XOM", "WMT", "MA"],
    },
    "dow30_leaders": {
        "category": {"en": "Major Indices & Benchmarks", "de": "Leitindizes & Markt-Radar"},
        "label": {"en": "Dow Jones 30 — Top Industrial & Blue Chips", "de": "Dow Jones 30 — Top Blue-Chips"},
        "desc": {
            "en": "Core Dow Jones Industrial Average heavyweights across Industrials, Finance, Tech & Consumer",
            "de": "Führende Traditions- & Qualitätskonzerne aus dem Dow Jones Industrial Average",
        },
        "symbols": ["GS", "MSFT", "UNH", "HD", "CAT", "V", "AMGN", "MCD", "CRM", "AXP", "JPM", "AAPL", "WMT", "IBM", "HON"],
    },
    # --- GROUP 1: TECH, AI & FRONTIER ---
    "us_tech": {
        "category": {"en": "Tech, AI & Frontier", "de": "Tech, KI & Zukunft"},
        "label": {"en": "Magnificent 7 & US Mega-Tech", "de": "Magnificent 7 & US Big Tech"},
        "desc": {
            "en": "Dominant US consumer & cloud hyperscale platforms",
            "de": "Dominante US-Plattformen & Cloud-Hyperscaler",
        },
        "symbols": ["AAPL", "MSFT", "GOOGL", "AMZN", "META", "NVDA", "TSLA", "NFLX", "ORCL"],
    },
    "semiconductors": {
        "category": {"en": "Tech, AI & Frontier", "de": "Tech, KI & Zukunft"},
        "label": {"en": "Semiconductors & Chip Equipment", "de": "Halbleiter & Chip-Ausrüster"},
        "desc": {
            "en": "Pure-play AI accelerators, foundries, memory & lithography equipment",
            "de": "Reine KI-Chips, Foundries, Speicher & Lithografie-Maschinen",
        },
        "symbols": ["NVDA", "TSM", "AVGO", "AMD", "ASML", "AMAT", "LRCX", "KLAC", "ARM", "MU", "QCOM", "MRVL"],
    },
    "ai_cloud_cyber": {
        "category": {"en": "Tech, AI & Frontier", "de": "Tech, KI & Zukunft"},
        "label": {"en": "AI Models, Cloud & Cybersecurity (incl. Anthropic)", "de": "KI-Modelle, Cloud & Cybersecurity (inkl. Anthropic)"},
        "desc": {
            "en": "Frontier AI labs (Anthropic), enterprise AI platforms, cloud data & zero-trust security",
            "de": "Frontier-KI-Labs (Anthropic), Enterprise-KI, Cloud-Datenbanken & Cybersecurity-Marktführer",
        },
        "symbols": ["ANT", "PLTR", "NOW", "CRWD", "PANW", "ANET", "SNOW", "DDOG", "NET", "CRM", "MDB"],
    },
    "ai_power_infra": {
        "category": {"en": "Tech, AI & Frontier", "de": "Tech, KI & Zukunft"},
        "label": {"en": "AI Data Centers, Grid & Nuclear", "de": "KI-Rechenzentren, Stromnetz & Nuklear"},
        "desc": {
            "en": "Liquid cooling, nuclear baseload power, transformers & GPU cloud infra",
            "de": "Flüssigkühlung, Atomstrom-Versorger, Trafos & GPU-Rechenzentren",
        },
        "symbols": ["VRT", "CEG", "VST", "GEV", "ETN", "PWR", "DELL", "CRWV", "EQIX", "NEE"],
    },
    "robotics_ai": {
        "category": {"en": "Tech, AI & Frontier", "de": "Tech, KI & Zukunft"},
        "label": {"en": "Robotics, Humanoids & Automation", "de": "Robotik, Humanoide & Automation"},
        "desc": {
            "en": "Pure-play surgical, warehouse, industrial & humanoid robotics + LiDAR vision",
            "de": "Reine OP-, Lager-, Industrie- & Humanoid-Robotik + Machine Vision / LiDAR",
        },
        "symbols": ["ISRG", "SYM", "UBTECH", "ROK", "TER", "ABBN.SW", "CGNX", "ZBRA", "HSAI", "SERV"],
    },
    "space_defense": {
        "category": {"en": "Tech, AI & Frontier", "de": "Tech, KI & Zukunft"},
        "label": {"en": "Space, Defense & Next-Gen Tech", "de": "Raumfahrt, Rüstung & Next-Gen"},
        "desc": {
            "en": "Orbital launch, satellite constellations, European/US defense & quantum",
            "de": "Raketen, Satelliten-Netze, Luftfahrt/Rüstung & Quantencomputing",
        },
        "symbols": ["RKLB", "ASTS", "RHM.DE", "AXON", "GE", "LMT", "RTX", "AIR.PA", "IONQ", "JOBY"],
    },
    # --- GROUP 2: REGIONS & INDICES ---
    "dax_germany": {
        "category": {"en": "Regions & Indices", "de": "Regionen & Indizes"},
        "label": {"en": "DAX 40 & German Champions (.DE)", "de": "DAX 40 & Deutsche Champions (.DE)"},
        "desc": {
            "en": "Leading German Xetra blue chips & industrial exporters in native EUR",
            "de": "Führende deutsche Xetra-Schwergewichte direkt in Original-EUR",
        },
        "symbols": ["SAP.DE", "SIE.DE", "ALV.DE", "MUV2.DE", "DTE.DE", "RHM.DE", "IFX.DE", "ADS.DE", "RWE.DE", "HOT.DE"],
    },
    "europe_leaders": {
        "category": {"en": "Regions & Indices", "de": "Regionen & Indizes"},
        "label": {"en": "European Blue Chips (GRANOLAS)", "de": "Europäische Blue Chips (GRANOLAS)"},
        "desc": {
            "en": "Europe's highest-margin global luxury, semiconductor, pharma & energy giants",
            "de": "Europas margenstärkste Weltmarktführer (Luxus, Halbleiter, Pharma, Industrie)",
        },
        "symbols": ["ASML.AS", "MC.PA", "OR.PA", "SU.PA", "AIR.PA", "RMS.PA", "RACE.MI", "NVO", "AZN.L", "SHEL.L"],
    },
    "china_asia_tech": {
        "category": {"en": "Regions & Indices", "de": "Regionen & Indizes"},
        "label": {"en": "China & Asia Tech / EV Leaders", "de": "China & Asien Tech / E-Auto (inkl. BYD)"},
        "desc": {
            "en": "Major Chinese & Asian internet ecosystems, e-commerce & EV manufacturers",
            "de": "Führende E-Auto-, Cloud- & Plattform-Champions aus China/Hongkong",
        },
        "symbols": ["BYD", "9988.HK", "0700.HK", "1810.HK", "3690.HK", "PDD", "JD", "NTES", "9888.HK"],
    },
    # --- GROUP 3: STRATEGY, MOATS, DIVIDENDS & ETFS ---
    "global_moats": {
        "category": {"en": "Quality, Dividends & ETFs", "de": "Qualität, Dividenden & ETFs"},
        "label": {"en": "Buffett / Munger Wide-Moat Quality", "de": "Buffett / Munger Burggraben-Qualität"},
        "desc": {
            "en": "High-ROIC tollbooth monopolies, payment networks, ratings & reinsurance",
            "de": "Monopolartige Mautstellen, Zahlungsnetzwerke, Rating-Agenturen & Rückversicherer",
        },
        "symbols": ["BRK-B", "V", "MA", "COST", "SPGI", "MCO", "BKNG", "LIN", "MSFT", "MUV2.DE"],
    },
    "dividend_staples": {
        "category": {"en": "Quality, Dividends & ETFs", "de": "Qualität, Dividenden & ETFs"},
        "label": {"en": "Dividend Aristocrats & Staples", "de": "Dividenden-Aristokraten & Basiskonsum"},
        "desc": {
            "en": "Recession-resilient dividend compounders, beverages, REITs & household brands",
            "de": "Krisenfeste Dividendenzahler, Getränke, Basiskonsum & monatlicher REIT",
        },
        "symbols": ["KO", "PEP", "MCD", "PG", "JNJ", "ABBV", "WMT", "MDLZ", "CL", "O"],
    },
    "healthcare_biotech": {
        "category": {"en": "Quality, Dividends & ETFs", "de": "Qualität, Dividenden & ETFs"},
        "label": {"en": "Pharma, GLP-1 & MedTech", "de": "Pharma, GLP-1 & Medizintechnik"},
        "desc": {
            "en": "Obesity/GLP-1 leaders, robotic surgery, life-science tools & biotech",
            "de": "GLP-1-Marktführer, OP-Robotik, Labor-Ausrüster & profitable Biotech-Konzerne",
        },
        "symbols": ["LLY", "NVO", "ISRG", "VRTX", "REGN", "TMO", "SYK", "UNH", "ABT", "AMGN"],
    },
    "ucits_etfs_eur": {
        "category": {"en": "Quality, Dividends & ETFs", "de": "Qualität, Dividenden & ETFs"},
        "label": {"en": "Core & Thematic UCITS ETFs (EUR)", "de": "Welt-, Themen- & Gold-ETFs (Xetra EUR)"},
        "desc": {
            "en": "European Xetra UCITS ETFs & Physical Gold for long-term core pullbacks",
            "de": "Direkt auf Trade Republic / Xetra handelbare Basis-, KI-, Robotik- & Gold-ETFs",
        },
        "symbols": ["SPPW.DE", "IS3N.DE", "SXR8.DE", "SXRV.DE", "VGWD.DE", "XAIX.DE", "2B76.DE", "PPFB.DE"],
    },
}
