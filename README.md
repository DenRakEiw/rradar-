# rradar — Quantitative Buy-Zone, CRV & Portfolio Command Center

**`rradar`** (`v1.3.0`) is a local-first, open-source technical **Buy-Zone & Risk/Reward (CRV / R:R) Scanner**, **Causal Walk-Forward Backtester**, **Portfolio Performance–inspired Wealth Dashboard**, **Autonomous Zone-Guardian Agent**, and **Model Context Protocol (MCP) Server**.

 Zero API keys required to start · 100% local gitignored SQLite privacy · Live `EUR €` broker conversion (ideal for European brokers such as Trade Republic, Scalable, ING, Interactive Brokers) · Bilingual UI (`EN | DE`) · Dual Theme (`Warm Stone Paper` & `Carbon Dark`).

![rradar Chart & CRV Radar](docs/screenshots/01-chart-crv-radar.png)

> **⚠️ Wichtiger Hinweis (Fiktive Musterwerte & Haftungsausschluss / Fictional Data & Disclaimer):**  
> **DE:** Sämtliche in den Screenshots und im `--demo`-Modus gezeigten Depotwerte, Stückzahlen, Kurse, Dividenden und Zielzonen sind **zu 100 % frei erfundene, fiktive Musterdaten** zur technischen Demonstration der Oberfläche. `rradar` ist ein unentgeltliches Open-Source-Analyse- und Visualisierungswerkzeug – **keine Anlage-, Finanz- oder Steuerberatung**. Der Autor übernimmt **keinerlei Haftung** für Rechen-/Kursfehler, Handelsentscheidungen oder finanzielle Verluste (siehe [DISCLAIMER.md](DISCLAIMER.md) & [LICENSE](LICENSE)).  
> **EN:** All portfolio figures, share counts, prices, and target zones shown in screenshots and `--demo` mode are **100% fictional showcase values**. `rradar` is an educational open-source tool — **not financial, investment, or tax advice**. The author assumes **zero liability** for data inaccuracies or trading losses (see [DISCLAIMER.md](DISCLAIMER.md) & [LICENSE](LICENSE)).

---

## 🤖 Set Up in 60 Seconds with Your AI Agent (`AGENTS.md`)

`rradar` ships with a full **[`AGENTS.md`](AGENTS.md)** playbook for **Google Antigravity, Claude Code, Cursor, Windsurf, and Codex**. Clone the repo, open it in your AI coding workspace, and paste one prompt:

> *"Read `AGENTS.md`, set up and start `rradar` locally, connect the `rradar` MCP server, and walk me through importing my broker CSV and building my portfolio target-zone plan."*

Your AI agent will bootstrap the Python environment, connect the **8 built-in MCP tools**, import your local **Trade Republic `Transaktionsexport.csv`** or **Portfolio Performance CSV** into `data/portfolio.local.db` (zero PII ever committed), and populate your custom Buy/Sell target zones, Wishlist, and chronological Order Schedule directly into the app.

---

## 🧭 Integrated Workspaces

1. **Chart & CRV Radar (`2D Zone Boxes`, `Auto-Fibonacci`, `Trend Channels` & `%` Ruler):**  
   Detects institutional **5-Factor Support & Resistance Zones** (`FORTRESS`, `STRONG`, `MODERATE` via distinct touches, 24-bin Volume Profile HVNs, ATR bounce power, S/R Polarity Flips, and `EMA 200` confluence), draws 2D Buy/Sell Zone boxes across time & price, and computes exact **CRV (R:R)**, Stop-Loss, and position sizing across **Swing**, **Position**, and **Long-Term Investor** horizons.
2. **Local Portfolio & Wealth Dashboard (`Depotübersicht` — Stone Light & Carbon Dark):**  
   100% local gitignored SQLite database (`data/portfolio.local.db`) with **Trade Republic / Portfolio Performance CSV** FIFO import, 7 Hero KPIs, 4-Mode Allocation Donut, Historical Performance Curve vs. `MSCI World / S&P 500 / NASDAQ 100`, Squarified Holdings Heatmap, German Tax/Sell Simulator, and multi-step `HOLD / SELL / REBUY` target planner.
3. **Dedicated Buy-Wishlist & Rebuy Target Zones (`Wishlist`):**  
   Track new entry candidates, `90% Core` top-ups, and `10% Tactical/Speculative` setups with auto-computed `EUR` Buy Zones 1 & 2, Stop-Loss, CRV, and live proximity badges (`🟢 IN BUY ZONE` / `🟠 NEAR`) without locking broker cash.
4. **Chronological Order & Execution Schedule (`Order- & Zeitplan`):**  
   Date-, exchange-window-, and wave-grouped execution table separating immediate rebalance orders from conditional upper `1Y` Limit-Sells and `🔔` Dip-Buy alarms.
5. **Autonomous Zone Guardian & News Scraper (`🤖 Radar-Agent` + `Depot-News`):**  
   Monitors portfolio & wishlist target zones (with optional background auto-scan and desktop notifications `🔔`), reconciles free vs. reserved cash, scans 35+ market leaders for fresh High-CRV entries, scrapes zero-key **DE/EN News + Earnings Dates**, and optionally synthesizes commentary via **OpenRouter** (Gemini / Claude / OpenAI).

---

## ✨ Key Capabilities

* **17 Curated Market & Index Presets:** Major Global Indices (`^NDX`, `^GSPC`, `^DJI`, `^RUT`, `^GDAXI`, `^STOXX50E`, `^N225`, `^HSI`, Gold, BTC), NASDAQ 100 / S&P 500 / Dow 30 Leaders, AI & Semiconductors, Pure-Play Robotics & Physical AI, Cybersecurity, European Moats, Global Dividend Fortresses, and dynamic live Depot/Wishlist presets.
* **One-Click `EUR € (TR)` Currency Conversion:** Converts `USD`, `HKD`, `GBP`, `CHF`, `DKK`, and `JPY` candlesticks, Buy/Sell zones, and position sizes into live `EUR` so limit levels match European broker order books directly (while keeping index points in `PTS`).
* **Clickable Deep-Links Everywhere:** Click any stock name or ticker across `Depotübersicht`, `Wishlist`, `Order- & Zeitplan`, `Depot-News`, `Earnings-Radar`, or `Radar-Agent` to jump straight into its interactive `Chart & CRV Radar` with a 1-click `← Back` pill.
* **Causal Walk-Forward Backtester:** Bar-by-bar historical simulation (`1Y`–`5Y`) with zero lookahead bias, conservative intrabar stop priority, and `10 bps` fee/slippage modeling.
* **Built-in MCP Server (`POST /mcp` & `python -m rradar.mcp_server`):** Exposes 8 structured tools + `rradar://portfolio/briefing` resource to Claude, Antigravity, Cursor, and Windsurf (see [`AGENTS.md`](AGENTS.md) for ready-to-paste JSON configs).

---

## 🚀 Quickstart

```bash
git clone https://github.com/DenRakEiw/rradar-.git
cd rradar-

python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
# macOS / Linux:
# source .venv/bin/activate && pip install -r requirements.txt

# Optional: configure .env for OpenRouter / Finnhub / Alpaca Paper
cp .env.example .env

# Option A: Launch your personal local instance (gitignored data/portfolio.local.db)
.\.venv\Scripts\python.exe run.py --open

# Option B: Try the isolated fictional ~50,000 € showcase portfolio first
.\.venv\Scripts\python.exe run.py --demo --open
```

---

## 🧪 Running Tests

```bash
.\.venv\Scripts\python.exe -m pytest -v
```

---

## ⚠️ Haftungsausschluss & Rechtliche Hinweise / Disclaimer & Attribution

### 🇩🇪 Deutsch (Kurzfassung — Details in [DISCLAIMER.md](DISCLAIMER.md))
* **Fiktive Werte in allen Screenshots:** Alle in den Screenshots, Beispielen und im `--demo`-Modus sichtbaren Bestände, Beträge und Zielmarken sind **frei erfundene Musterwerte** und stellen keinerlei Kauf- oder Verkaufsempfehlung dar.
* **Keine Anlage- oder Steuerberatung & Keine Haftung:** Dieses Projekt dient ausschließlich privaten Bildungs-, Forschungs- und Visualisierungszwecken (keine Beratung nach KWG / WpHG / WpIG / StBerG). Kurs-, Währungs-, FIFO- und Steuerberechnungen können fehlerhaft oder verzögert sein. Die Bereitstellung erfolgt unentgeltlich **„wie besehen“ (*AS IS*) unter Ausschluss jeglicher Gewährleistung und Haftung** für Börsenverluste, Folgeschäden oder Fehlentscheidungen im Rahmen der MIT-Lizenz und der gesetzlichen Bestimmungen (§§ 521, 523, 524 BGB).
* **Unabhängigkeit (Non-Affiliation):** `rradar` steht in keinerlei geschäftlicher oder offizieller Verbindung zu *Trade Republic*, *Portfolio Performance*, *Yahoo Finance* oder sonstigen genannten Marken.

### 🇬🇧 English (Summary — Full text in [DISCLAIMER.md](DISCLAIMER.md))
* **Fictional Showcase Values:** All portfolio numbers, positions, and target prices visible in screenshots and `--demo` mode are **100% fictional** and never constitute investment recommendations.
* **No Financial/Tax Advice & Zero Liability:** Provided free of charge **"AS IS"** under the [MIT License](LICENSE) for educational and research purposes only. Nothing generated by `rradar` constitutes financial, investment, legal, or tax advice. The author assumes **no liability whatsoever** for trading losses, data/calculation errors, or damages of any kind.
* **Third-Party Attribution:** Interactive financial charts are powered by **[TradingView Lightweight Charts™](https://www.tradingview.com/lightweight-charts/)** (Copyright © TradingView, Inc., Apache License 2.0). `rradar` is an independent project unaffiliated with Trade Republic, Portfolio Performance, or Yahoo Finance.

## 📄 License

MIT License — see [LICENSE](LICENSE) and [DISCLAIMER.md](DISCLAIMER.md).
