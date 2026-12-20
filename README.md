# rradar — Risk/Reward & Technical Swing-Setup Radar

**`rradar`** is an open-source technical swing-trading scanner, Risk/Reward (**CRV / R:R**) calculator, causal walk-forward backtester, and AI risk co-pilot.

Built around a strict separation of concerns:
1. **Deterministic Quant Math (Python / NumPy / Pandas):** Trend structure (`EMA 20/50/200`), Wilder `RSI(14)`, `MACD`, Wilder `ATR(14)` volatility-buffered Stop-Losses, fractal Support/Resistance clustering, honest R:R filtering (anti-FOMO `Optimal Pullback Entry` calculation), and `1%` account-risk position sizing.
2. **Causal Walk-Forward Backtester:** Bar-by-bar historical simulation (`1Y`–`5Y`) with zero lookahead bias, conservative intrabar stop priority, and slippage/commission modeling (`10 bps` per leg).
3. **Contextual Risk Guardrails & Optional AI Co-Pilot:** Flags imminent **Earnings Gap Risks**, exchange spread windows (e.g., Hong Kong `.HK` vs. Xetra `.DE` vs. US market overlap), and optionally synthesizes news catalysts via Google Gemini, OpenAI, or local Ollama.

---

## Features

- **3 Selectable Strategy Horizons:**
  - **Swing (Short-Term, Days–6 Weeks):** Tactical EMA 20/50 pullbacks, oversold bounces, and 20-bar volume breakouts.
  - **Position (Medium-Term, 2–9 Months):** Institutional EMA 50/200 demand zones, Stage-2 multi-month base breakouts, and Tranche-2 scale-in levels.
  - **Investor (Long-Term, 1–5+ Years):** Secular Buy-the-Dip zones (52-week high discount + EMA 200 / multi-year Fortress Support confluence) and core tranche accumulation.
- **5-Factor Institutional Support & Resistance Matrix (`0–100` Strength Score):** Ranks demand/supply zones into `FORTRESS`, `STRONG`, and `MODERATE` using distinct bar-separated tests, 24-bin Volume Profile High-Volume Nodes (HVN), post-touch reaction power (in ATRs), Polarity Flips (S/R role reversals), and EMA 200 confluence.
- **Potential Buy-Zone Hunter (`Kaufzonen 1 & 2`):** Instead of only scoring current market prices, `rradar` detects and ranks concrete **Potential Buy Zones** (confluence of Fortress/Strong Supports, Volume-Profile HVNs, Polarity Flips & EMA 20/50/200), calculates the exact **CRV (R:R)**, Stop-Loss, and Position Size *from each Buy Zone*, and flags whether price is `LIVE IN ZONE`, `APPROACHING`, or `LIMIT WATCH`.
- **OpenRouter Multi-Model AI Integration:** Paste an `OPENROUTER_API_KEY` (in `.env` or browser-only local field) and switch directly between the latest **Google Gemini** (`gemini-3.1-pro-preview`, `gemini-helium`, `gemini-4-argon`), **Anthropic Claude** (`claude-sonnet-5.5`, `claude-opus-5.5`), and **OpenAI** (`gpt-5.5`, `gpt-5.4`, `gpt-6-sol`) models — plus live OpenRouter model list refresh — to evaluate the detected Buy Zones against news & earnings risks.
- **EUR Currency Switch (`Orig. | EUR €`):** One-click live FX conversion (`USD`, `HKD`, `CHF`, `GBP`, `KRW` → `EUR`) across all candlesticks, Buy Zones, Support/Resistance levels, and share-size calculations so limit zones match European brokers (like Trade Republic / L&S) directly.
- **Full-Screen Portfolio & Wealth Command Center (`💼 Depotübersicht`, inspired by *Portfolio Performance* & *Ghostfolio*):**
  - Import **Trade Republic `Transaktionsexport.csv`** (full FIFO + splits/mergers + dividends, zero PII stored) or **Portfolio Performance CSV** into a local gitignored SQLite database (`data/portfolio.local.db`).
  - **6 Hero KPIs:** Total Wealth (incl. editable Cash reserve), FIFO Invested Capital, Total Change (`€` & `%` + Total Return incl. Dividends), Intraday/Daily Change (`€` & `%` + Top/Flop Movers), German Stock Loss-Harvesting Pot (`26.375%` tax shield), and Top-3 Concentration / Mini-Position diagnostics.
  - **4-Mode Interactive Donut Pie Chart:** Toggle allocation across **Positions**, **Asset Classes**, **Sectors/Themes**, and **Economic Regions**.
  - **Historical Portfolio Curve vs. Benchmark (`1M | 3M | 6M | 1Y | 3Y`):** Chain-linked performance (`%` and `€`) compared against `MSCI World`, `S&P 500`, or `NASDAQ 100` with Alpha, Volatility, and Max Drawdown metrics.
  - **Squarified Holdings Heatmap (Treemap) & Tax/Sell Simulator:** Area-proportional portfolio heatmap colored by Day `%` or Total `%`, sortable/filterable holdings table, and interactive checkbox simulator for restructuring cash & German *Abgeltungsteuer*.
- **Auto-Fibonacci, Regression Trend Channels & Interactive `%` Ruler:** Automatic Fibonacci retracements (`61.8% Golden Pocket`), linear regression trend channels (`slope %/mo`, `R²`), yellow `MY BUY-IN` chart price line, and interactive `Shift+Click` `% & bars` chart ruler.
- **Built-in Model Context Protocol (MCP) Server:** Connect Claude Desktop, Antigravity, Cursor, or Windsurf directly via Streamable HTTP (`POST http://127.0.0.1:8000/mcp`) or Stdio (`python -m rradar.mcp_server`) to invoke `rradar_scan_watchlist`, `rradar_analyze_buy_zones`, `rradar_backtest_strategy`, `rradar_check_guardrails_and_news`, and `rradar_get_portfolio_overview` — plus an interactive in-app MCP Playground tab.
- **Zero API Keys Required to Start:** Out-of-the-box global market coverage across `1W`, `1D`, `4H`, and `1H` timeframes (US, Xetra `.DE`, Hong Kong `.HK`, London `.L`, Switzerland `.SW`) powered by cached `yfinance` feeds.
- **Interactive TradingView Chart (`Lightweight Charts`):** Visualizes candlesticks, volume, `EMA 20/50/200`, and plots **Entry**, **Stop-Loss**, **Target 1**, **Target 2**, and **Pullback Watch** lines directly onto the chart.
- **Bilingual UI (`EN | DE`):** Instant toggle between English and German in the header.
- **100% Local Privacy:** Account size, risk percentage, and custom watchlists live exclusively in your browser's `localStorage`. API keys (if used) stay in your untracked local `.env`.
- **Optional Upgrades via `.env`:**
  - `FINNHUB_API_KEY` for enriched company news
  - `GEMINI_API_KEY` or `OPENAI_API_KEY` (or local Ollama URL) for LLM news-risk synthesis
  - `ALPACA_API_KEY` + `ALPACA_SECRET_KEY` for 1-click bracket orders on a free Alpaca Paper Trading account

---

## Quickstart

```bash
git clone https://github.com/DenRakEiw/rradar-.git
cd rradar-

python -m venv .venv
# Windows:
.venv\Scripts\python -m pip install -r requirements.txt
# macOS / Linux:
# source .venv/bin/activate && pip install -r requirements.txt

# Optional: configure .env for Finnhub / Gemini / OpenAI / Alpaca Paper
cp .env.example .env

# Launch server (http://127.0.0.1:8000)
.venv\Scripts\python run.py --open
```

## Running Tests

```bash
.venv\Scripts\python -m pytest -v
```

---

## Disclaimer

`rradar` is an open-source educational and quantitative research tool. Nothing produced by this software constitutes financial, investment, or tax advice. Past backtest performance does not guarantee future results. Always verify corporate actions, liquidity, and spreads before placing real orders.

## License

MIT License — see [LICENSE](LICENSE).
