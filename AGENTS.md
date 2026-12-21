# AGENTS.md — Autonomous Setup & Portfolio Co-Pilot Playbook for AI Agents

Welcome, AI Agent (**Google Antigravity, Claude Code, Cursor, Windsurf, Codex, or any MCP-capable assistant**)!

This document gives you everything required to **autonomously install, launch, connect via MCP, import a user's local broker portfolio, and co-design a quantitative Buy-Zone & Portfolio Execution Plan** inside **`rradar`** — while strictly protecting the user's financial privacy.

---

## 💬 Quick Prompts for End Users

Users can paste either prompt into their AI coding agent after cloning this repository:

* **English:**  
  > *"Read `AGENTS.md`, set up and start `rradar` locally, connect the `rradar` MCP server, and walk me through importing my broker CSV and building my portfolio target-zone plan."*
* **Deutsch:**  
  > *„Lies `AGENTS.md`, richte `rradar` lokal für mich ein, verbinde den MCP-Server und hilf mir Schritt für Schritt mein Depot (z. B. Trade Republic / Portfolio Performance CSV) zu importieren und meinen Kauf-/Verkaufszonen-Plan einzurichten.“*

---

## 🔒 Rule #0 — Strict Financial Privacy & Zero-PII Policy (MANDATORY)

1. **NEVER commit personal financial data to Git.** All user databases (`data/*.db`), broker exports (`*.csv`, `*.pdf`), API keys (`.env`), share counts, buy-ins, cash balances, names, or IBANs must remain strictly local and untracked.
2. Default personal storage is `data/portfolio.local.db` (already excluded via `.gitignore`).
3. When testing or taking screenshots, **always** use `--demo` (`python run.py --demo --port 8011`), which creates an isolated fictional `data/demo.local.db` without touching `data/portfolio.local.db`.
4. Before running `git commit` or `git push` on forks, always run `git status` and `git diff` to verify zero PII or database files are staged.

---

## ⚙️ Phase 1 — Environment Bootstrap & Server Launch

`rradar` requires **Python 3.10+** and **zero API keys** to run out of the box (global market data, FX conversion to `EUR`, and multi-source news scraping work immediately).

### Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }

# Start live local server (uses gitignored data/portfolio.local.db):
.\.venv\Scripts\python.exe run.py

# Or launch with the isolated fictional ~50k EUR showcase portfolio:
# .\.venv\Scripts\python.exe run.py --demo --port 8011
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
[ -f .env ] || cp .env.example .env

python run.py
```

Once running, the Web UI is live at **`http://127.0.0.1:8000`** and health/capabilities can be checked at `GET http://127.0.0.1:8000/api/status`.

### Optional `.env` Upgrades (Ask User Only If Desired)
* `OPENROUTER_API_KEY` — Enables in-app Multi-Model AI Buy-Zone & Radar-Agent synthesis across **Google Gemini, Anthropic Claude, and OpenAI** models.
* `FINNHUB_API_KEY` — Adds extra company news depth on top of the built-in zero-key Google News RSS (DE/EN) + Yahoo Finance scraper.
* `ALPACA_API_KEY` + `ALPACA_SECRET_KEY` — Enables 1-click bracket orders on an Alpaca Paper Trading account.

---

## 🔌 Phase 2 — Connect the `rradar` MCP Server

`rradar` ships with a built-in **Model Context Protocol (MCP)** server over **both**:
1. **Streamable HTTP (`POST http://127.0.0.1:8000/mcp`)** — works automatically whenever `run.py` is running.
2. **Stdio (`python -m rradar.mcp_server`)** — standalone subprocess mode for desktop MCP clients.

### Streamable HTTP Config (Antigravity / Cursor / Windsurf)
```json
{
  "mcpServers": {
    "rradar": {
      "url": "http://127.0.0.1:8000/mcp"
    }
  }
}
```

### Stdio Config (Claude Desktop / Claude Code / Local Clients)
```json
{
  "mcpServers": {
    "rradar": {
      "command": "/absolute/path/to/rradar/.venv/bin/python",
      "args": ["-m", "rradar.mcp_server"]
    }
  }
}
```
*(On Windows, point `"command"` to `C:\\path\\to\\rradar\\.venv\\Scripts\\python.exe`.)*

### Available MCP Tools (8 Tools + 1 Briefing Resource)
| MCP Tool / Resource | Purpose |
| :--- | :--- |
| `rradar_scan_watchlist` | Scan ticker lists or presets (`swing`, `position`, `longterm`, in `NATIVE` or `EUR`) for high-R:R buy zones. |
| `rradar_analyze_buy_zones` | Deep 5-factor institutional Support/Resistance (`FORTRESS / STRONG / MODERATE`), Buy Zones 1 & 2, Auto-Fibonacci, Trend Channel & CRV sizing for one symbol. |
| `rradar_backtest_strategy` | Causal walk-forward historical backtest (`1Y`–`5Y`) with zero lookahead bias and `10 bps` slippage/fees. |
| `rradar_check_guardrails_and_news` | Check earnings gap risk, exchange spread hours (e.g. `.HK` vs `.DE` vs US overlap), and recent catalysts. |
| `rradar_get_portfolio_overview` | Read the user's local SQLite portfolio (`FIFO buy-ins`, `EUR market values`, `allocation`, `loss-harvest pot`, `dividends`, `saved plans`, `wishlist`, `schedule`). |
| `rradar_get_portfolio_news` | Scrape live DE/EN news & upcoming earnings dates across the user's actual holdings or wishlist. |
| `rradar_generate_depot_news_report` | Generate a structured Executive Markdown Briefing across portfolio news, earnings risks, and target-zone alerts. |
| `rradar_run_radar_agent` | Run the autonomous Zone Guardian (`ACTION_NOW` / `APPROACHING` alerts, unblocked vs. blocked broker cash math, and external high-CRV market opportunities). |
| `rradar://portfolio/briefing` | MCP Resource returning the latest combined portfolio & news markdown briefing. |

---

## 📥 Phase 3 — Guided Portfolio Onboarding (CSV Import & Cash)

Ask the user how they would like to populate their local database:

1. **Trade Republic `Transaktionsexport.csv` (Full FIFO + Splits + Dividends, Privacy-Filtered):**
   * *How the user exports it:* In Trade Republic (or via third-party TR export tools / account statement CSV export with columns `date, category, type, symbol, name, asset_class, shares, price, amount, fee`), save `Transaktionsexport.csv` locally.
   * *How `rradar` processes it:* Reconstructs exact German **FIFO (*First-In, First-Out*)** cost basis across buys, partial sells, stock splits/mergers, and sums all-time dividends — while **discarding** personal card transactions, names, and IBANs.
2. **Portfolio Performance / Simple Holdings CSV:**
   * Any CSV (`;` or `,` delimited) with columns for `ISIN` or `Ticker/Symbol`, `Shares/Stück/Bestand`, and `Buy-In/Einstandskurs` (or `Invested/Einstandswert`).
3. **Import via API or Python:**
   * UI: Click **`↑ TR / PP CSV importieren`** in `Depotübersicht`.
   * REST API:
     ```bash
     curl -X POST http://127.0.0.1:8000/api/portfolio/import-csv \
       -H "Content-Type: application/json" \
       -d '{"csv_text": "<CSV_FILE_CONTENTS>"}'
     ```
   * Set current broker cash balance (`EUR`):
     ```bash
     curl -X PATCH http://127.0.0.1:8000/api/portfolio/cash \
       -H "Content-Type: application/json" \
       -d '{"cash_eur": 5000.00}'
     ```

---

## 🧠 Phase 4 — Co-Designing & Seeding the User's Strategy into `rradar`

Once the user's holdings are loaded, inspect `rradar_get_portfolio_overview` and interview the user about:
1. **Core vs. Tactical Split** (e.g. `90%` long-term Core Compounders & low-TER accumulating ETFs vs. `10%` tactical/speculative setups with hard Stop-Losses).
2. **Cluster & Valuation Check:** Identify single-stock overweight clusters (`>12–15%` of total wealth) or stagnant mini-positions (`<1%` weight).
3. **Broker Mechanics & Tax Rules (Especially important for European / German brokers like Trade Republic):**
   * **Never cap true Long-Term Compounders with low upper sell limits:** Selling a great winner at `+25%` triggers immediate capital gains tax (e.g. `26.375%` German *Abgeltungsteuer*, requiring a `>15%` drop just to buy back the same share count break-even!) and risks missing multi-year breakouts. Keep true compounders on `HOLD` with **`0` upper sell steps**; only attach lower `BUY` dip-zones.
   * **Front-run major resistances on Tactical / Overweight Trims:** Use `rradar_analyze_buy_zones` in `EUR` mode to place `1-Year Limit-Sell` steps slightly *below* `FORTRESS / STRONG` resistance bands (`0 €` cash blocked at the broker!).
   * **Avoid 100% Cash-Blocking on Deep Limit-Buys:** Many neobrokers (including Trade Republic) immediately lock `100%` of cash when a `Limit-Buy` order is placed. Store deep dip targets in **`rradar` Wishlist / Holding `BUY` Steps** + free broker **Price Alarms (`🔔`)** and let the **`🤖 Radar-Agent`** alert when price approaches within `≤ 3.5–4.5%`!
   * **FIFO & Loss-Pot Sequencing:** Under FIFO, the *oldest* share lot is always sold first (check lot-specific tax impact, not just average buy-in!). When restructuring, execute loss-generating sales *first*, verify the updated broker loss pot, and *only then* realize offsetting gains.
   * **Exchange Spread Windows:** Trade US stocks/ETFs during the **EU + US overlap (`15:35 – 17:25 CET`)** and Hong Kong (`.HK`) stocks during **HK live hours (`08:00 – 09:00 CET`)** or strictly via limit orders.

### Local API Endpoints to Seed the User's Plan Directly into the UI

1. **Save a Holding's `HOLD / SELL / REBUY / SELL_REBUY` Plan & Target Steps:**
   ```http
   PUT http://127.0.0.1:8000/api/portfolio/plan/{isin}
   Content-Type: application/json

   {
     "ticker": "ASML.AS",
     "action": "REBUY",
     "notes": "Core 90% · Story-Hold (0 Sell-Limit) · Add on pullback into Zone 1",
     "steps": [
       {
         "side": "BUY",
         "shares": 3,
         "target_price_eur": 610.00,
         "order_placed": false,
         "note": "🔔 Broker price alarm @ 620 € -> arm Limit-Buy in Zone 1"
       }
     ]
   }
   ```
2. **Add Candidates to the Dedicated `Wishlist` Tab (`auto_zones: true` computes EUR Buy Zones 1 & 2 automatically!):**
   ```http
   POST http://127.0.0.1:8000/api/portfolio/wishlist
   Content-Type: application/json

   {
     "symbol": "SYM",
     "intent": "NEW",
     "theme": "90% Core · Warehouse Robotics",
     "target_budget_eur": 2500.0,
     "auto_zones": true,
     "notes": "Wait for pullback into Fortress Zone 1"
   }
   ```
3. **Populate the Chronological `Order- & Zeitplan` Tab (1 unbundled order per row):**
   ```http
   POST http://127.0.0.1:8000/api/portfolio/schedule
   Content-Type: application/json

   {
     "exec_date": "2027-01-05",
     "time_window": "15:40 US-Open",
     "wave": "Welle A",
     "order_type": "LIMIT_SELL",
     "symbol": "CRWD",
     "shares": 4,
     "target_price_eur": 395.00,
     "stop_loss_eur": 0.0,
     "status": "PENDING",
     "notes": "1-Year Limit-Sell below R1 resistance wall (0 € cash blocked)"
   }
   ```
   *(Supported `order_type`: `SELL`, `LIMIT_SELL`, `BUY`, `LIMIT_BUY`, `SPARPLAN`. Supported `status`: `PENDING`, `ORDER_ACTIVE`, `DONE`.)*

---

## 🧪 Verification Before Finishing Any Code Modification

```bash
pytest -q
```
Ensure all tests pass and `git status` shows zero untracked personal `.db`, `.csv`, or `.env` files.
