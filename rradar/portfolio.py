from __future__ import annotations

import csv
import io
import os
import sqlite3
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

import yfinance as yf

from rradar.config import get_display_symbol, resolve_symbol_alias
from rradar.models import (
    AllocationSlice,
    BilingualText,
    HoldingSnapshot,
    PlanAction,
    PlanStep,
    ScheduleItem,
    ScheduleOrderType,
    WishlistIntent,
    WishlistItem,
)
from rradar.providers.market_data import fetch_quotes_batch

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DB_PATH = DATA_DIR / "portfolio.local.db"

# Public ISIN -> canonical Yahoo Finance ticker mappings (preferring direct EUR Xetra/EU listings for UCITS ETFs & GDRs)
KNOWN_ISIN_MAP: dict[str, str] = {
    "US5949181045": "MSFT",
    "US0231351067": "AMZN",
    "US7134481081": "PEP",
    "US5801351017": "MCD",
    "US8740391003": "TSM",
    "CNE100000296": "1211.HK",
    "LU2458332611": "ALVO",
    "KY30744W1070": "FTCHQ",
    "CNE100000304": "1072.HK",
    "US78392B1070": "HY9H.F",
    "KYG875721634": "0700.HK",
    "DE0005200000": "BEI.DE",
    "US67066G1040": "NVDA",
    "IE00BFY0GT14": "SPPW.DE",
    "IE000BI8OT95": "MWRD.PA",
    "DE0007037129": "RWE.DE",
    "US02079K1079": "GOOG",
    "US02079K3059": "GOOGL",
    "US78440P3064": "SKM",
    "DE000A0WMPJ6": "AIXA.DE",
    "US9113121068": "UPS",
    "KYG8068L1086": "SN",
    "KYG017191142": "9988.HK",
    "KYG596691041": "3690.HK",
    "US01609W1027": "BABA",
    "IE00BKM4GZ66": "IS3N.DE",
    "US11135F1012": "AVGO",
    "US0420682058": "ARM",
    "DE0005557508": "DTE.DE",
    "US0079031078": "AMD",
    "DE0006070006": "HOT.DE",
    "DE0008404005": "ALV.DE",
    "GB0002875804": "BATS.L",
    "US64110L1061": "NFLX",
    "IE00B8GKDB10": "VGWD.DE",
    "IE00B4ND3602": "PPFB.DE",
    "DE000EWG2LD7": "EWG2.SG",
    "US21037T1097": "CEG",
    "DE000A1EWWW0": "ADS.DE",
    "US6092071058": "MDLZ",
    "KYG9830T1067": "1810.HK",
    "DE0008430026": "MUV2.DE",
    "DE0008402215": "HNR1.DE",
    "IE00BJ5JNZ06": "36B3.DE",
    "US30303M1027": "META",
    "US21873S1087": "CRWV",
    "US81762P1021": "NOW",
    "CNE100006CQ4": "9880.HK",
    "US87151X1019": "SYM",
    "US46120E6023": "ISRG",
    "US8807701029": "TER",
    "US88160R1014": "TSLA",
    "US0846707026": "BRK-B",
}

PALETTE: list[str] = [
    "#ea580c", "#0f766e", "#2563eb", "#d97706", "#059669",
    "#4f46e5", "#0284c7", "#b45309", "#7c3aed", "#be123c",
    "#4d7c0f", "#57534e", "#78716c",
]

_SECTOR_LABELS: dict[str, tuple[str, str]] = {
    "SEMIS_AI": ("Semiconductors & AI Chips", "Halbleiter & KI-Chips"),
    "BIG_TECH": ("Big Tech, Cloud & Software", "Big Tech, Cloud & Software"),
    "ROBOTICS": ("Robotics & Physical AI", "Robotik & Physical AI"),
    "ASIA_TECH": ("China & Asia Tech / EV", "China & Asien Tech / EV"),
    "FINANCIALS": ("Insurance & Financials", "Versicherungen & Finanzen"),
    "CONSUMER": ("Consumer Brands & Staples", "Konsum & Marken"),
    "INDUSTRIALS": ("Industrials & Infrastructure", "Industrie, Bau & Logistik"),
    "ENERGY_TELCO": ("Energy, Utilities & Telecom", "Energie, Versorger & Telekom"),
    "HEALTH": ("Healthcare & Biotech", "Gesundheit & Biotech"),
    "ETF_WORLD": ("Global & Sector ETFs", "Welt- & Sektor-ETFs"),
    "GOLD": ("Gold & Precious Metals", "Gold & Edelmetalle"),
    "OTHER": ("Other Equities", "Sonstige Aktien"),
}

_REGION_LABELS: dict[str, tuple[str, str]] = {
    "USA": ("United States", "USA"),
    "DE": ("Germany", "Deutschland"),
    "EU": ("Europe (ex DE)", "Europa (ex DE)"),
    "CHINA": ("China & Hong Kong", "China & Hongkong"),
    "ASIA_DEV": ("Taiwan & South Korea", "Taiwan & Südkorea"),
    "GLOBAL_ETF": ("Global / World ETFs", "Welt / Global-ETFs"),
    "GOLD": ("Commodities / Gold", "Rohstoffe / Gold"),
    "OTHER": ("Other Regions", "Sonstige Regionen"),
}

_TICKER_SECTOR_HINT: dict[str, str] = {
    "NVDA": "SEMIS_AI", "AMD": "SEMIS_AI", "TSM": "SEMIS_AI", "AVGO": "SEMIS_AI",
    "ARM": "SEMIS_AI", "HY9H.F": "SEMIS_AI", "000660.KS": "SEMIS_AI", "AIXA.DE": "SEMIS_AI",
    "ASML": "SEMIS_AI", "ASML.AS": "SEMIS_AI", "INTC": "SEMIS_AI", "MU": "SEMIS_AI", "QCOM": "SEMIS_AI",
    "MSFT": "BIG_TECH", "GOOG": "BIG_TECH", "GOOGL": "BIG_TECH", "AMZN": "BIG_TECH",
    "META": "BIG_TECH", "AAPL": "BIG_TECH", "NFLX": "BIG_TECH", "NOW": "BIG_TECH",
    "CRWV": "BIG_TECH", "ORCL": "BIG_TECH", "CRM": "BIG_TECH", "SAP.DE": "BIG_TECH", "PLTR": "BIG_TECH",
    "9880.HK": "ROBOTICS", "SYM": "ROBOTICS", "ISRG": "ROBOTICS", "TER": "ROBOTICS",
    "TSLA": "ROBOTICS", "ABBN.SW": "ROBOTICS", "1810.HK": "ROBOTICS", "FANUY": "ROBOTICS",
    "9988.HK": "ASIA_TECH", "BABA": "ASIA_TECH", "0700.HK": "ASIA_TECH", "1211.HK": "ASIA_TECH",
    "3690.HK": "ASIA_TECH", "JD": "ASIA_TECH", "PDD": "ASIA_TECH",
    "MUV2.DE": "FINANCIALS", "HNR1.DE": "FINANCIALS", "ALV.DE": "FINANCIALS", "BRK-B": "FINANCIALS",
    "JPM": "FINANCIALS", "V": "FINANCIALS", "MA": "FINANCIALS",
    "PEP": "CONSUMER", "KO": "CONSUMER", "MCD": "CONSUMER", "MDLZ": "CONSUMER",
    "BEI.DE": "CONSUMER", "ADS.DE": "CONSUMER", "BATS.L": "CONSUMER", "SN": "CONSUMER", "FTCHQ": "CONSUMER",
    "HOT.DE": "INDUSTRIALS", "UPS": "INDUSTRIALS", "1072.HK": "INDUSTRIALS", "SIE.DE": "INDUSTRIALS",
    "CAT": "INDUSTRIALS", "ETN": "INDUSTRIALS",
    "RWE.DE": "ENERGY_TELCO", "CEG": "ENERGY_TELCO", "DTE.DE": "ENERGY_TELCO", "SKM": "ENERGY_TELCO",
    "ALVO": "HEALTH", "LLY": "HEALTH", "NVO": "HEALTH", "UNH": "HEALTH", "JNJ": "HEALTH",
}

_ADR_REGION_OVERRIDE: dict[str, str] = {
    "TSM": "ASIA_DEV",
    "HY9H.F": "ASIA_DEV",
    "000660.KS": "ASIA_DEV",
    "SKM": "ASIA_DEV",
    "BABA": "CHINA",
    "JD": "CHINA",
    "PDD": "CHINA",
    "ARM": "EU",
}


def classify_holding(
    isin: str, ticker: str, name: str, raw_asset_class: str = "STOCK"
) -> tuple[Literal["STOCK", "ETF", "COMMODITY"], BilingualText, BilingualText]:
    """Classify a security into (asset_type, sector, economic_region) without external API latency."""
    sym = (ticker or "").strip().upper()
    isn = (isin or "").strip().upper()
    nm = (name or "").upper()
    ac = (raw_asset_class or "STOCK").strip().upper()

    # 1. Commodity / Gold ETCs
    if sym in {"PPFB.DE", "IGLN.L", "EWG2.SG", "EWG2.DE", "4GLD.DE", "GLD", "IAU"} or "GOLD" in nm or "SILVER" in nm:
        s_en, s_de = _SECTOR_LABELS["GOLD"]
        r_en, r_de = _REGION_LABELS["GOLD"]
        return "COMMODITY", BilingualText(en=s_en, de=s_de), BilingualText(en=r_en, de=r_de)

    # 2. ETFs & Index Funds
    is_etf = (
        ac == "FUND"
        or sym in {"SPPW.DE", "MWRD.PA", "IS3N.DE", "EIMI.L", "VGWD.DE", "36B3.DE", "XDWD.DE", "XDWH.DE", "LCUW.DE"}
        or any(k in nm for k in ("ETF", "MSCI", "FTSE", "UCITS", "S&P 500", "STOXX", "CORE "))
    )
    if is_etf:
        s_en, s_de = _SECTOR_LABELS["ETF_WORLD"]
        r_en, r_de = _REGION_LABELS["GLOBAL_ETF"]
        return "ETF", BilingualText(en=s_en, de=s_de), BilingualText(en=r_en, de=r_de)

    # 3. Individual Stocks -> Sector
    sec_key = _TICKER_SECTOR_HINT.get(sym, "OTHER")
    if sec_key == "OTHER":
        if any(w in nm for w in ("SEMI", "CHIP", "SILICON", "MICRO")):
            sec_key = "SEMIS_AI"
        elif any(w in nm for w in ("ROBOT", "AUTOMAT")):
            sec_key = "ROBOTICS"
        elif any(w in nm for w in ("CLOUD", "SOFTWARE", "TECH", "CYBER")):
            sec_key = "BIG_TECH"
        elif any(w in nm for w in ("INSUR", "RÜCK", "BANK", "FINANC", "ALLIANZ")):
            sec_key = "FINANCIALS"
        elif any(w in nm for w in ("PHARMA", "BIO", "HEALTH", "MED")):
            sec_key = "HEALTH"
        elif any(w in nm for w in ("ENERGY", "POWER", "SOLAR", "ELECTRIC", "TELEKOM", "TELECOM")):
            sec_key = "ENERGY_TELCO"

    # 4. Economic Region
    if sym in _ADR_REGION_OVERRIDE:
        reg_key = _ADR_REGION_OVERRIDE[sym]
    elif sym.endswith(".HK") or isn.startswith("CN") or any(w in nm for w in ("ALIBABA", "TENCENT", "XIAOMI", "BYD", "MEITUAN", "DONGFANG")):
        reg_key = "CHINA"
    elif sym.endswith((".KS", ".KQ")) or "HYNIX" in nm or "TAIWAN" in nm:
        reg_key = "ASIA_DEV"
    elif isn.startswith("DE") or sym.endswith(".DE"):
        reg_key = "DE"
    elif isn.startswith("US"):
        reg_key = "USA"
    elif isn.startswith(("GB", "FR", "NL", "CH", "LU", "IE", "IT", "ES", "SE", "DK")) or sym.endswith((".L", ".PA", ".AS", ".SW", ".MI")):
        reg_key = "EU"
    elif isn.startswith("KY"):
        # Cayman-incorporated US operating companies (e.g. SharkNinja) vs China ADR/HK
        reg_key = "USA" if not sym.endswith(".HK") and sec_key != "ASIA_TECH" else "CHINA"
    else:
        reg_key = "OTHER"

    s_en, s_de = _SECTOR_LABELS[sec_key]
    r_en, r_de = _REGION_LABELS[reg_key]
    return "STOCK", BilingualText(en=s_en, de=s_de), BilingualText(en=r_en, de=r_de)


def get_active_db_path(db_path: Path | None = None) -> Path:
    if db_path is not None:
        return db_path
    env_db = os.getenv("RRADAR_DB_PATH", "").strip()
    if env_db:
        return Path(env_db)
    return DB_PATH


def _get_conn(db_path: Path | None = None) -> sqlite3.Connection:
    target = get_active_db_path(db_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(target))
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS holdings (
            isin TEXT PRIMARY KEY,
            ticker TEXT NOT NULL,
            name TEXT NOT NULL,
            asset_class TEXT NOT NULL DEFAULT 'STOCK',
            shares REAL NOT NULL,
            buy_in_eur REAL NOT NULL,
            invested_eur REAL NOT NULL,
            realized_pnl_eur REAL NOT NULL DEFAULT 0.0,
            dividends_eur REAL NOT NULL DEFAULT 0.0,
            manual_ticker INTEGER NOT NULL DEFAULT 0,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    try:
        conn.execute("ALTER TABLE holdings ADD COLUMN manual_ticker INTEGER NOT NULL DEFAULT 0")
    except sqlite3.OperationalError:
        pass

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS isin_map (
            isin TEXT PRIMARY KEY,
            ticker TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS portfolio_meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS holding_plans (
            isin TEXT PRIMARY KEY,
            ticker TEXT NOT NULL DEFAULT '',
            action TEXT NOT NULL DEFAULT 'HOLD',
            notes TEXT NOT NULL DEFAULT '',
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS holding_plan_steps (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            isin TEXT NOT NULL,
            step_order INTEGER NOT NULL DEFAULT 1,
            side TEXT NOT NULL DEFAULT 'SELL',
            shares REAL NOT NULL,
            target_price_eur REAL NOT NULL,
            order_placed INTEGER NOT NULL DEFAULT 0,
            note TEXT NOT NULL DEFAULT ''
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS wishlist (
            symbol TEXT PRIMARY KEY,
            name TEXT NOT NULL DEFAULT '',
            intent TEXT NOT NULL DEFAULT 'NEW',
            theme TEXT NOT NULL DEFAULT '',
            target_budget_eur REAL NOT NULL DEFAULT 0.0,
            zone1_low_eur REAL NOT NULL DEFAULT 0.0,
            zone1_high_eur REAL NOT NULL DEFAULT 0.0,
            limit1_eur REAL NOT NULL DEFAULT 0.0,
            zone2_low_eur REAL NOT NULL DEFAULT 0.0,
            zone2_high_eur REAL NOT NULL DEFAULT 0.0,
            limit2_eur REAL NOT NULL DEFAULT 0.0,
            stop_loss_eur REAL NOT NULL DEFAULT 0.0,
            target_sell_eur REAL NOT NULL DEFAULT 0.0,
            notes TEXT NOT NULL DEFAULT '',
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS execution_schedule (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            exec_date TEXT NOT NULL,
            time_window TEXT NOT NULL DEFAULT '',
            wave TEXT NOT NULL DEFAULT '',
            order_type TEXT NOT NULL DEFAULT 'SELL',
            symbol TEXT NOT NULL,
            name TEXT NOT NULL DEFAULT '',
            shares REAL NOT NULL DEFAULT 0.0,
            target_price_eur REAL NOT NULL DEFAULT 0.0,
            stop_loss_eur REAL NOT NULL DEFAULT 0.0,
            budget_eur REAL NOT NULL DEFAULT 0.0,
            status TEXT NOT NULL DEFAULT 'PENDING',
            notes TEXT NOT NULL DEFAULT '',
            sort_order INTEGER NOT NULL DEFAULT 0,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    # Auto-upgrade any non-manual ticker when KNOWN_ISIN_MAP provides a more accurate EUR listing
    rows = conn.execute("SELECT isin, ticker, manual_ticker FROM holdings").fetchall()
    for r in rows:
        if not r["manual_ticker"] and r["isin"] in KNOWN_ISIN_MAP:
            better = KNOWN_ISIN_MAP[r["isin"]]
            if r["ticker"] != better:
                conn.execute("UPDATE holdings SET ticker = ? WHERE isin = ?", (better, r["isin"]))

    conn.commit()
    return conn


def get_meta_float(key: str, db_path: Path | None = None) -> float:
    conn = _get_conn(db_path)
    try:
        row = conn.execute("SELECT value FROM portfolio_meta WHERE key = ?", (key,)).fetchone()
        return round(float(row["value"]), 2) if row else 0.0
    except Exception:
        return 0.0
    finally:
        conn.close()


def set_meta_float(key: str, val_eur: float, db_path: Path | None = None) -> float:
    val = round(float(val_eur), 2)
    conn = _get_conn(db_path)
    try:
        conn.execute(
            "INSERT OR REPLACE INTO portfolio_meta (key, value) VALUES (?, ?)",
            (key, str(val)),
        )
        conn.commit()
        return val
    finally:
        conn.close()


def get_cash_eur(db_path: Path | None = None) -> float:
    return get_meta_float("cash_eur", db_path)


def set_cash_eur(cash_eur: float, db_path: Path | None = None) -> float:
    return set_meta_float("cash_eur", max(0.0, float(cash_eur)), db_path)


def resolve_isin_to_ticker(isin: str, conn: sqlite3.Connection | None = None) -> str:
    clean = isin.strip().upper()
    if not clean:
        return ""
    if len(clean) != 12 or "." in clean or "-" in clean:
        return clean
    if clean in KNOWN_ISIN_MAP:
        return KNOWN_ISIN_MAP[clean]

    own_conn = False
    if conn is None:
        conn = _get_conn()
        own_conn = True

    try:
        row = conn.execute("SELECT ticker FROM isin_map WHERE isin = ?", (clean,)).fetchone()
        if row and row["ticker"]:
            return str(row["ticker"])

        found_ticker = clean
        try:
            s = yf.Search(clean, max_results=3)
            quotes = getattr(s, "quotes", None) or []
            if quotes:
                found_ticker = str(quotes[0].get("symbol") or clean)
        except Exception:
            pass

        conn.execute(
            "INSERT OR REPLACE INTO isin_map (isin, ticker) VALUES (?, ?)",
            (clean, found_ticker),
        )
        conn.commit()
        return found_ticker
    finally:
        if own_conn:
            conn.close()


def _parse_num(raw: str | None) -> float:
    if not raw:
        return 0.0
    s = str(raw).strip().replace("\xa0", "").replace(" ", "")
    if "," in s and "." in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return 0.0


@dataclass
class _Lot:
    shares: float
    cost_per_share: float


def import_csv_to_sqlite(csv_text: str, db_path: Path | None = None) -> dict[str, Any]:
    """
    Import either:
    A) Trade Republic `Transaktionsexport.csv` (full FIFO + Corporate Actions + Dividends, zero PII saved!)
    B) Portfolio Performance / Generic Holdings CSV (`Symbol/ISIN`, `Stück/Shares`, `Einstandskurs/Buy-In`)
    """
    first_line = csv_text.splitlines()[0] if csv_text.strip() else ""
    delimiter = ";" if first_line.count(";") > first_line.count(",") else ","
    reader = csv.DictReader(io.StringIO(csv_text), delimiter=delimiter)
    headers = {h.strip().lower(): h for h in (reader.fieldnames or []) if h}

    rows = list(reader)
    if not rows:
        raise ValueError("CSV file is empty.")

    conn = _get_conn(db_path)
    try:
        if "category" in headers and "type" in headers and "shares" in headers:
            return _import_trade_republic_transactions(rows, conn)
        return _import_holdings_snapshot(rows, headers, conn)
    finally:
        conn.close()


def _import_trade_republic_transactions(
    rows: list[dict[str, str]], conn: sqlite3.Connection
) -> dict[str, Any]:
    """
    Reconstruct current open positions and exact German FIFO Buy-Ins from Trade Republic transactions.
    Privacy-by-Design: ignores all CASH/CUSTOMER_INBOUND, CARD_TRANSACTION, names, and IBANs.
    """
    sorted_rows = sorted(rows, key=lambda r: (r.get("datetime") or r.get("date") or ""))

    lots_by_isin: dict[str, list[_Lot]] = defaultdict(list)
    names_by_isin: dict[str, str] = {}
    class_by_isin: dict[str, str] = {}
    realized_by_isin: dict[str, float] = defaultdict(float)
    dividends_by_isin: dict[str, float] = defaultdict(float)
    all_time_dividends = 0.0
    all_time_interest = 0.0
    dividend_payouts_count = 0

    pending_out_cost_by_date: dict[str, list[tuple[str, float]]] = defaultdict(list)

    for r in sorted_rows:
        cat = (r.get("category") or "").strip().upper()
        typ = (r.get("type") or "").strip().upper()
        amt_raw = _parse_num(r.get("amount"))
        if cat == "CASH" and typ == "INTEREST_PAYMENT":
            all_time_interest += max(0.0, amt_raw)
            continue
        if cat == "CASH" and typ in ("DIVIDEND", "EARNINGS"):
            all_time_dividends += max(0.0, amt_raw)
            dividend_payouts_count += 1

        isin = (r.get("symbol") or "").strip().upper()
        if not isin:
            continue

        name = (r.get("name") or "").strip()
        if name:
            names_by_isin[isin] = name
        aclass = (r.get("asset_class") or "").strip().upper()
        if aclass in ("STOCK", "FUND"):
            class_by_isin[isin] = aclass

        sh = _parse_num(r.get("shares"))
        price = _parse_num(r.get("price"))
        amt = _parse_num(r.get("amount"))
        fee = abs(_parse_num(r.get("fee")))
        dt_day = (r.get("date") or "")[:10]

        if cat == "CASH" and typ in ("DIVIDEND", "EARNINGS"):
            dividends_by_isin[isin] += max(0.0, amt)
            continue

        if cat == "TRADING" and typ == "BUY" and sh > 0:
            total_cost = abs(amt) if amt != 0 else (sh * price + fee)
            if amt < 0 and abs(abs(amt) - sh * price) < 0.15:
                total_cost = abs(amt) + fee
            cps = total_cost / sh
            lots_by_isin[isin].append(_Lot(shares=sh, cost_per_share=cps))

        elif cat == "TRADING" and typ == "SELL" and sh != 0:
            sell_qty = abs(sh)
            proceeds = amt - fee if amt > 0 else (sell_qty * price - fee)

            rem = sell_qty
            q_lots = lots_by_isin[isin]
            cost_removed = 0.0
            while rem > 1e-9 and q_lots:
                head = q_lots[0]
                take = min(rem, head.shares)
                cost_removed += take * head.cost_per_share
                head.shares -= take
                rem -= take
                if head.shares <= 1e-9:
                    q_lots.pop(0)
            realized_by_isin[isin] += proceeds - cost_removed

        elif cat == "CORPORATE_ACTION" and sh != 0:
            q_lots = lots_by_isin[isin]
            cur_shares = sum(l.shares for l in q_lots)
            cur_cost = sum(l.shares * l.cost_per_share for l in q_lots)

            if typ in ("WORTHLESS", "REDEMPTION", "SETTLEMENT_CASH_INTERMEDIATE_SHARES") and sh < 0:
                rem = abs(sh)
                while rem > 1e-9 and q_lots:
                    head = q_lots[0]
                    take = min(rem, head.shares)
                    head.shares -= take
                    rem -= take
                    if head.shares <= 1e-9:
                        q_lots.pop(0)

            elif sh > 0 and cur_shares > 1e-9 and typ in ("BONUS_ISSUE", "SPLIT", "STOCK_DIVIDEND"):
                new_total = cur_shares + sh
                for l in q_lots:
                    l.shares = l.shares * (new_total / cur_shares)
                    l.cost_per_share = (cur_cost / new_total) if cur_cost > 0 else 0.0

            elif sh < 0 and typ in (
                "SPLIT", "MERGER", "EXCHANGE", "BONUS_ISSUE_CANCELLED",
                "SPLIT_CANCELLED", "STOCK_DIVIDEND_CANCELLED", "UNBUNDLING",
            ):
                remove_qty = abs(sh)
                if remove_qty >= cur_shares - 1e-6 and cur_shares > 0:
                    pending_out_cost_by_date[dt_day].append((names_by_isin.get(isin, ""), cur_cost))
                    lots_by_isin[isin].clear()
                elif cur_shares > remove_qty > 0:
                    new_total = cur_shares - remove_qty
                    for l in q_lots:
                        l.shares = l.shares * (new_total / cur_shares)
                        l.cost_per_share = cur_cost / new_total if new_total > 0 else 0.0

            elif sh > 0 and cur_shares <= 1e-9:
                transferred_cost = 0.0
                day_pool = pending_out_cost_by_date.get(dt_day, [])
                if day_pool:
                    _, transferred_cost = day_pool.pop(0)
                lots_by_isin[isin].append(
                    _Lot(shares=sh, cost_per_share=(transferred_cost / sh) if sh > 0 else 0.0)
                )

    conn.execute("DELETE FROM holdings")
    imported_count = 0
    for isin, q_lots in lots_by_isin.items():
        tot_shares = round(sum(l.shares for l in q_lots), 6)
        if tot_shares <= 0.0005:
            continue
        invested = round(sum(l.shares * l.cost_per_share for l in q_lots), 2)
        buy_in = round(invested / tot_shares, 4) if tot_shares > 0 else 0.0
        ticker = resolve_isin_to_ticker(isin, conn=conn)
        name = names_by_isin.get(isin, isin)
        aclass = class_by_isin.get(isin, "STOCK")

        conn.execute(
            """
            INSERT INTO holdings (isin, ticker, name, asset_class, shares, buy_in_eur, invested_eur, realized_pnl_eur, dividends_eur, manual_ticker)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0)
            """,
            (
                isin,
                ticker,
                name,
                aclass,
                tot_shares,
                buy_in,
                invested,
                round(realized_by_isin.get(isin, 0.0), 2),
                round(dividends_by_isin.get(isin, 0.0), 2),
            ),
        )
        imported_count += 1

    conn.execute(
        "INSERT OR REPLACE INTO portfolio_meta (key, value) VALUES ('all_time_dividends_eur', ?)",
        (str(round(all_time_dividends, 2)),),
    )
    conn.execute(
        "INSERT OR REPLACE INTO portfolio_meta (key, value) VALUES ('dividend_payouts_count', ?)",
        (str(int(dividend_payouts_count)),),
    )
    conn.execute(
        "INSERT OR REPLACE INTO portfolio_meta (key, value) VALUES ('all_time_interest_eur', ?)",
        (str(round(all_time_interest, 2)),),
    )
    conn.commit()
    return {
        "format": "trade_republic_transactions",
        "positions_imported": imported_count,
        "all_time_dividends_eur": round(all_time_dividends, 2),
        "dividend_payouts_count": dividend_payouts_count,
    }


def _import_holdings_snapshot(
    rows: list[dict[str, str]], headers: dict[str, str], conn: sqlite3.Connection
) -> dict[str, Any]:
    """Import Portfolio Performance Vermögensaufstellung CSV or simple Symbol,Shares,BuyIn CSV."""
    sym_col = next((headers[k] for k in ("ticker", "ticker-symbol", "symbol", "isin") if k in headers), None)
    isin_col = next((headers[k] for k in ("isin", "wkn") if k in headers), sym_col)
    name_col = next((headers[k] for k in ("name", "wertpapier", "bezeichnung") if k in headers), sym_col)
    type_col = next((headers[k] for k in ("asset_class", "typ", "type") if k in headers), None)
    sh_col = next((headers[k] for k in ("shares", "stück", "stueck", "anteile", "bestand", "qty") if k in headers), None)
    bi_col = next(
        (headers[k] for k in ("buy_in", "buy-in", "einstandskurs", "einstandspreis", "purchase price", "avg_price") if k in headers),
        None,
    )
    inv_col = next(
        (headers[k] for k in ("invested", "einstandswert", "purchase value") if k in headers),
        None,
    )
    div_col = next((headers[k] for k in ("dividends", "dividenden") if k in headers), None)

    if not sym_col or not sh_col:
        raise ValueError("CSV requires at least Symbol/ISIN and Shares/Stück columns.")

    conn.execute("DELETE FROM holdings")
    count = 0
    for r in rows:
        sh = _parse_num(r.get(sh_col))
        if sh <= 0:
            continue
        raw_isin = (r.get(isin_col) or r.get(sym_col) or "").strip().upper()
        raw_sym = (r.get(sym_col) or raw_isin).strip().upper()
        if not raw_isin:
            continue
        ticker = resolve_isin_to_ticker(raw_sym, conn=conn)
        buy_in = _parse_num(r.get(bi_col)) if bi_col else 0.0
        invested = _parse_num(r.get(inv_col)) if inv_col else round(sh * buy_in, 2)
        if buy_in <= 0 and invested > 0:
            buy_in = round(invested / sh, 4)
        aclass = (r.get(type_col) or "STOCK").strip().upper() if type_col else "STOCK"
        if aclass not in ("STOCK", "FUND"):
            aclass = "FUND" if aclass == "ETF" else "STOCK"
        divs = _parse_num(r.get(div_col)) if div_col else 0.0

        conn.execute(
            """
            INSERT OR REPLACE INTO holdings (isin, ticker, name, asset_class, shares, buy_in_eur, invested_eur, dividends_eur, manual_ticker)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0)
            """,
            (raw_isin, ticker, (r.get(name_col) or raw_isin).strip(), aclass, sh, buy_in, invested, divs),
        )
        count += 1

    conn.commit()
    return {"format": "portfolio_performance_snapshot", "positions_imported": count}


def upsert_holding_manual(
    isin_or_symbol: str,
    ticker: str,
    name: str,
    shares: float,
    buy_in_eur: float,
    asset_class: str = "STOCK",
    dividends_eur: float = 0.0,
    db_path: Path | None = None,
) -> dict[str, Any]:
    clean_key = (isin_or_symbol or ticker).strip().upper()
    clean_ticker = (ticker or resolve_isin_to_ticker(clean_key)).strip().upper()
    if not clean_key or not clean_ticker or shares <= 0:
        raise ValueError("Valid ISIN/Symbol, Yahoo Ticker, and positive shares are required.")
    clean_ac = "FUND" if asset_class.strip().upper() in ("FUND", "ETF") else "STOCK"
    invested = round(float(shares) * max(0.0, float(buy_in_eur)), 2)

    conn = _get_conn(db_path)
    try:
        existing = conn.execute("SELECT realized_pnl_eur, dividends_eur FROM holdings WHERE isin = ?", (clean_key,)).fetchone()
        realized = float(existing["realized_pnl_eur"]) if existing else 0.0
        divs = float(dividends_eur) if dividends_eur > 0 else (float(existing["dividends_eur"]) if existing else 0.0)
        conn.execute(
            """
            INSERT OR REPLACE INTO holdings
            (isin, ticker, name, asset_class, shares, buy_in_eur, invested_eur, realized_pnl_eur, dividends_eur, manual_ticker)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
            """,
            (clean_key, clean_ticker, (name or clean_ticker).strip(), clean_ac, float(shares), float(buy_in_eur), invested, realized, divs),
        )
        conn.execute("INSERT OR REPLACE INTO isin_map (isin, ticker) VALUES (?, ?)", (clean_key, clean_ticker))
        conn.commit()
        return {"isin": clean_key, "ticker": clean_ticker, "shares": shares, "buy_in_eur": buy_in_eur}
    finally:
        conn.close()


def delete_holding(isin: str, db_path: Path | None = None) -> bool:
    clean = isin.strip().upper()
    conn = _get_conn(db_path)
    try:
        cur = conn.execute("DELETE FROM holdings WHERE UPPER(isin) = ? OR UPPER(ticker) = ?", (clean, clean))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()


def export_holdings_csv(db_path: Path | None = None) -> str:
    """Export current local holdings as a clean Portfolio Performance compatible semicolon CSV."""
    rows = list_holdings_raw(db_path)
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter=";")
    writer.writerow(["ISIN", "Ticker", "Name", "Typ", "Stück", "Einstandskurs", "Einstandswert", "Dividenden"])
    for r in rows:
        writer.writerow([
            r["isin"],
            r["ticker"],
            r["name"],
            "ETF" if r["asset_class"] == "FUND" else "STOCK",
            f"{r['shares']:.4f}".rstrip("0").rstrip("."),
            f"{r['buy_in_eur']:.4f}",
            f"{r['invested_eur']:.2f}",
            f"{r.get('dividends_eur', 0.0):.2f}",
        ])
    return buf.getvalue()


def get_plans_map(db_path: Path | None = None) -> dict[str, dict[str, Any]]:
    """Load all persisted per-holding strategy actions & multi-step target levels keyed by ISIN."""
    conn = _get_conn(db_path)
    try:
        plans: dict[str, dict[str, Any]] = {}
        for r in conn.execute("SELECT isin, ticker, action, notes FROM holding_plans").fetchall():
            plans[r["isin"].upper()] = {
                "isin": r["isin"].upper(),
                "ticker": r["ticker"],
                "action": r["action"] if r["action"] in ("HOLD", "SELL", "REBUY", "SELL_REBUY") else "HOLD",
                "notes": r["notes"] or "",
                "steps": [],
            }
        step_rows = conn.execute(
            "SELECT id, isin, step_order, side, shares, target_price_eur, order_placed, note "
            "FROM holding_plan_steps ORDER BY step_order ASC, id ASC"
        ).fetchall()
        for sr in step_rows:
            k = sr["isin"].upper()
            if k not in plans:
                plans[k] = {"isin": k, "ticker": "", "action": "SELL" if sr["side"] == "SELL" else "REBUY", "notes": "", "steps": []}
            plans[k]["steps"].append(dict(sr))
        return plans
    finally:
        conn.close()


def enrich_plan_steps(
    raw_steps: list[dict[str, Any]],
    current_price_eur: float,
    buy_in_eur: float,
    eur_to_display_rate: float = 1.0,
) -> list[PlanStep]:
    """Enrich raw SQLite plan steps with live distance %, trigger flags, EUR proceeds/cost, and FIFO/avg P&L."""
    out: list[PlanStep] = []
    for idx, s in enumerate(raw_steps, start=1):
        side = str(s.get("side") or "SELL").upper()
        if side not in ("SELL", "BUY", "STOP"):
            side = "SELL"
        sh = round(max(0.0, float(s.get("shares") or 0.0)), 4)
        t_eur = round(max(0.0, float(s.get("target_price_eur") or 0.0)), 4)
        if sh <= 0 or t_eur <= 0:
            continue
        disp_p = t_eur if eur_to_display_rate == 1.0 else round(t_eur / max(eur_to_display_rate, 1e-6), 4)
        dist_pct = round(((t_eur / current_price_eur) - 1.0) * 100.0, 2) if current_price_eur > 0 else 0.0
        if side == "SELL":
            triggered = bool(current_price_eur > 0 and current_price_eur >= t_eur)
        else:
            triggered = bool(current_price_eur > 0 and current_price_eur <= t_eur)
        near = bool(not triggered and current_price_eur > 0 and abs(dist_pct) <= 3.5)
        est_val = round(sh * t_eur, 2)
        est_pnl = round(sh * (t_eur - buy_in_eur), 2) if side in ("SELL", "STOP") else 0.0

        out.append(
            PlanStep(
                id=s.get("id"),
                step_order=int(s.get("step_order") or idx),
                side=side,  # type: ignore[arg-type]
                shares=sh,
                target_price_eur=round(t_eur, 2 if t_eur >= 10 else 3),
                display_target_price=round(disp_p, 2 if disp_p >= 10 else 3),
                order_placed=bool(s.get("order_placed")),
                note=str(s.get("note") or "").strip(),
                distance_pct=dist_pct,
                triggered=triggered,
                near_trigger=near,
                est_value_eur=est_val,
                est_pnl_eur=est_pnl,
            )
        )
    return out


def save_holding_plan(
    isin: str,
    action: str,
    steps: list[dict[str, Any]],
    notes: str = "",
    ticker: str = "",
    db_path: Path | None = None,
) -> dict[str, Any]:
    clean_isin = isin.strip().upper()
    if not clean_isin:
        raise ValueError("ISIN is required.")
    clean_action: PlanAction = (
        action.strip().upper()  # type: ignore[assignment]
        if action.strip().upper() in ("HOLD", "SELL", "REBUY", "SELL_REBUY")
        else "HOLD"
    )

    conn = _get_conn(db_path)
    try:
        conn.execute(
            """
            INSERT OR REPLACE INTO holding_plans (isin, ticker, action, notes, updated_at)
            VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
            """,
            (clean_isin, ticker.strip().upper(), clean_action, notes.strip()),
        )
        conn.execute("DELETE FROM holding_plan_steps WHERE UPPER(isin) = ?", (clean_isin,))
        saved_steps = 0
        for idx, st in enumerate(steps or [], start=1):
            side = str(st.get("side") or "SELL").strip().upper()
            if side not in ("SELL", "BUY", "STOP"):
                side = "SELL"
            sh = float(st.get("shares") or 0.0)
            tp = float(st.get("target_price_eur") or 0.0)
            if sh <= 0 or tp <= 0:
                continue
            placed = 1 if st.get("order_placed") else 0
            note = str(st.get("note") or "").strip()[:120]
            conn.execute(
                """
                INSERT INTO holding_plan_steps (isin, step_order, side, shares, target_price_eur, order_placed, note)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (clean_isin, idx, side, sh, tp, placed, note),
            )
            saved_steps += 1
        conn.commit()
        return {"isin": clean_isin, "action": clean_action, "steps_saved": saved_steps}
    finally:
        conn.close()


def update_holding_plan_action(
    isin: str,
    action: str,
    ticker: str = "",
    db_path: Path | None = None,
) -> dict[str, Any]:
    clean_isin = isin.strip().upper()
    clean_action = action.strip().upper() if action.strip().upper() in ("HOLD", "SELL", "REBUY", "SELL_REBUY") else "HOLD"
    conn = _get_conn(db_path)
    try:
        existing = conn.execute("SELECT notes, ticker FROM holding_plans WHERE UPPER(isin) = ?", (clean_isin,)).fetchone()
        notes = existing["notes"] if existing else ""
        tk = ticker.strip().upper() or (existing["ticker"] if existing else "")
        conn.execute(
            """
            INSERT OR REPLACE INTO holding_plans (isin, ticker, action, notes, updated_at)
            VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
            """,
            (clean_isin, tk, clean_action, notes),
        )
        conn.commit()
        return {"isin": clean_isin, "action": clean_action}
    finally:
        conn.close()


def update_holding_plan_notes(
    isin: str,
    notes: str,
    ticker: str = "",
    db_path: Path | None = None,
) -> dict[str, Any]:
    clean_isin = isin.strip().upper()
    if not clean_isin:
        raise ValueError("ISIN is required.")
    clean_notes = notes.strip()[:280]
    conn = _get_conn(db_path)
    try:
        existing = conn.execute(
            "SELECT action, ticker FROM holding_plans WHERE UPPER(isin) = ?",
            (clean_isin,),
        ).fetchone()
        act = existing["action"] if existing and existing["action"] in ("HOLD", "SELL", "REBUY", "SELL_REBUY") else "HOLD"
        tk = ticker.strip().upper() or (existing["ticker"] if existing else "")
        conn.execute(
            """
            INSERT OR REPLACE INTO holding_plans (isin, ticker, action, notes, updated_at)
            VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
            """,
            (clean_isin, tk, act, clean_notes),
        )
        conn.commit()
        return {"isin": clean_isin, "action": act, "notes": clean_notes}
    finally:
        conn.close()


def list_wishlist_raw(db_path: Path | None = None) -> list[dict[str, Any]]:
    conn = _get_conn(db_path)
    try:
        rows = conn.execute(
            "SELECT * FROM wishlist ORDER BY CASE intent WHEN 'NEW' THEN 1 WHEN 'ADD' THEN 2 ELSE 3 END, target_budget_eur DESC, symbol ASC"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def upsert_wishlist_item(
    symbol: str,
    name: str = "",
    intent: str = "NEW",
    theme: str = "",
    target_budget_eur: float = 0.0,
    zone1_low_eur: float = 0.0,
    zone1_high_eur: float = 0.0,
    limit1_eur: float = 0.0,
    zone2_low_eur: float = 0.0,
    zone2_high_eur: float = 0.0,
    limit2_eur: float = 0.0,
    stop_loss_eur: float = 0.0,
    target_sell_eur: float = 0.0,
    notes: str = "",
    db_path: Path | None = None,
) -> dict[str, Any]:
    sym = resolve_symbol_alias(symbol)
    if not sym:
        raise ValueError("Ticker symbol is required.")
    clean_intent: WishlistIntent = (
        intent.strip().upper()  # type: ignore[assignment]
        if intent.strip().upper() in ("NEW", "ADD", "SPEC")
        else "NEW"
    )
    z1_lo = round(max(0.0, float(zone1_low_eur or 0.0)), 4)
    z1_hi = round(max(0.0, float(zone1_high_eur or 0.0)), 4)
    lim1 = round(max(0.0, float(limit1_eur or 0.0)), 4)
    if lim1 > 0 and z1_lo == 0 and z1_hi == 0:
        z1_lo = round(lim1 * 0.985, 4)
        z1_hi = round(lim1 * 1.01, 4)
    elif lim1 == 0 and z1_hi > 0:
        lim1 = round((z1_lo + z1_hi) * 0.5 if z1_lo > 0 else z1_hi, 4)

    z2_lo = round(max(0.0, float(zone2_low_eur or 0.0)), 4)
    z2_hi = round(max(0.0, float(zone2_high_eur or 0.0)), 4)
    lim2 = round(max(0.0, float(limit2_eur or 0.0)), 4)
    if lim2 > 0 and z2_lo == 0 and z2_hi == 0:
        z2_lo = round(lim2 * 0.985, 4)
        z2_hi = round(lim2 * 1.01, 4)
    elif lim2 == 0 and z2_hi > 0:
        lim2 = round((z2_lo + z2_hi) * 0.5 if z2_lo > 0 else z2_hi, 4)

    conn = _get_conn(db_path)
    try:
        existing = conn.execute("SELECT * FROM wishlist WHERE UPPER(symbol) = ?", (sym,)).fetchone()
        final_name = name.strip() or (existing["name"] if existing and existing["name"] else get_display_symbol(sym))
        conn.execute(
            """
            INSERT OR REPLACE INTO wishlist (
                symbol, name, intent, theme, target_budget_eur,
                zone1_low_eur, zone1_high_eur, limit1_eur,
                zone2_low_eur, zone2_high_eur, limit2_eur,
                stop_loss_eur, target_sell_eur, notes, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            """,
            (
                sym,
                final_name,
                clean_intent,
                theme.strip()[:80],
                round(max(0.0, float(target_budget_eur or 0.0)), 2),
                z1_lo,
                z1_hi,
                lim1,
                z2_lo,
                z2_hi,
                lim2,
                round(max(0.0, float(stop_loss_eur or 0.0)), 4),
                round(max(0.0, float(target_sell_eur or 0.0)), 4),
                notes.strip()[:280],
            ),
        )
        conn.commit()
        return {"symbol": sym, "intent": clean_intent, "name": final_name}
    finally:
        conn.close()


def delete_wishlist_item(symbol: str, db_path: Path | None = None) -> bool:
    sym = resolve_symbol_alias(symbol)
    raw = symbol.strip().upper()
    conn = _get_conn(db_path)
    try:
        cur = conn.execute("DELETE FROM wishlist WHERE UPPER(symbol) IN (?, ?)", (sym, raw))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()


def _enrich_wishlist_items(
    raw_wish: list[dict[str, Any]],
    quotes: dict[str, dict[str, Any]],
    holdings_by_ticker: dict[str, HoldingSnapshot],
) -> list[WishlistItem]:
    items: list[WishlistItem] = []
    for w in raw_wish:
        sym = str(w["symbol"]).strip().upper()
        q = quotes.get(sym) or {}
        cur_p = float(q.get("price_eur", 0.0))
        day_pct = float(q.get("day_change_pct", 0.0))

        z1_lo = float(w.get("zone1_low_eur") or 0.0)
        z1_hi = float(w.get("zone1_high_eur") or 0.0)
        lim1 = float(w.get("limit1_eur") or 0.0)
        z2_lo = float(w.get("zone2_low_eur") or 0.0)
        z2_hi = float(w.get("zone2_high_eur") or 0.0)
        lim2 = float(w.get("limit2_eur") or 0.0)
        sl = float(w.get("stop_loss_eur") or 0.0)
        tp = float(w.get("target_sell_eur") or 0.0)
        budget = float(w.get("target_budget_eur") or 0.0)

        ref_top = z1_hi if z1_hi > 0 else lim1
        ref_lim = lim1 if lim1 > 0 else ref_top
        dist_z1 = round(((ref_top / cur_p) - 1.0) * 100.0, 2) if (cur_p > 0 and ref_top > 0) else 0.0
        dist_lim1 = round(((ref_lim / cur_p) - 1.0) * 100.0, 2) if (cur_p > 0 and ref_lim > 0) else 0.0

        status: Literal["IN_ZONE", "NEAR", "WAIT"] = "WAIT"
        if cur_p > 0 and ref_top > 0:
            if cur_p <= ref_top * 1.003:
                status = "IN_ZONE"
            elif cur_p <= ref_top * 1.045:
                status = "NEAR"

        entry_for_calc = ref_lim if ref_lim > 0 else cur_p
        est_sh = round(budget / entry_for_calc, 2) if (budget > 0 and entry_for_calc > 0) else 0.0
        rr = 0.0
        if entry_for_calc > 0 and sl > 0 and tp > entry_for_calc and sl < entry_for_calc:
            rr = round((tp - entry_for_calc) / max(entry_for_calc - sl, 1e-4), 2)

        owned = holdings_by_ticker.get(sym)
        p_dec = 3 if (0 < cur_p < 10) else 2
        items.append(
            WishlistItem(
                symbol=sym,
                display_symbol=get_display_symbol(sym),
                name=str(w.get("name") or get_display_symbol(sym)),
                intent=w.get("intent") if w.get("intent") in ("NEW", "ADD", "SPEC") else "NEW",
                theme=str(w.get("theme") or ""),
                target_budget_eur=round(budget, 2),
                current_price_eur=round(cur_p, p_dec),
                day_change_pct=round(day_pct, 2),
                zone1_low_eur=round(z1_lo, p_dec),
                zone1_high_eur=round(z1_hi, p_dec),
                limit1_eur=round(lim1, p_dec),
                zone2_low_eur=round(z2_lo, p_dec),
                zone2_high_eur=round(z2_hi, p_dec),
                limit2_eur=round(lim2, p_dec),
                stop_loss_eur=round(sl, p_dec),
                target_sell_eur=round(tp, p_dec),
                distance_to_z1_pct=dist_z1,
                distance_to_limit1_pct=dist_lim1,
                z1_status=status,
                est_shares_z1=est_sh,
                rr_est=rr,
                owned_shares=owned.shares if owned else 0.0,
                owned_value_eur=owned.market_value_eur if owned else 0.0,
                owned_buy_in_eur=owned.buy_in_eur if owned else 0.0,
                notes=str(w.get("notes") or ""),
            )
        )
    status_order = {"IN_ZONE": 0, "NEAR": 1, "WAIT": 2}
    intent_order = {"NEW": 0, "ADD": 1, "SPEC": 2}
    items.sort(key=lambda x: (status_order.get(x.z1_status, 2), intent_order.get(x.intent, 0), -x.target_budget_eur))
    return items


def list_schedule_raw(db_path: Path | None = None) -> list[dict[str, Any]]:
    conn = _get_conn(db_path)
    try:
        rows = conn.execute(
            "SELECT * FROM execution_schedule ORDER BY exec_date ASC, sort_order ASC, id ASC"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def upsert_schedule_item(
    exec_date: str,
    symbol: str,
    order_type: str = "SELL",
    time_window: str = "",
    wave: str = "",
    name: str = "",
    shares: float = 0.0,
    target_price_eur: float = 0.0,
    stop_loss_eur: float = 0.0,
    budget_eur: float = 0.0,
    status: str = "PENDING",
    notes: str = "",
    sort_order: int = 0,
    item_id: int | None = None,
    db_path: Path | None = None,
) -> dict[str, Any]:
    sym = resolve_symbol_alias(symbol)
    if not sym:
        raise ValueError("Symbol is required.")
    dt = exec_date.strip() or "2027-01-05"
    otype: ScheduleOrderType = (
        order_type.strip().upper()  # type: ignore[assignment]
        if order_type.strip().upper() in ("SELL", "BUY", "LIMIT_SELL", "LIMIT_BUY", "SPARPLAN")
        else "SELL"
    )
    st = status.strip().upper() if status.strip().upper() in ("PENDING", "ORDER_ACTIVE", "DONE") else "PENDING"
    final_name = name.strip() or get_display_symbol(sym)

    conn = _get_conn(db_path)
    try:
        if item_id is not None and int(item_id) > 0:
            conn.execute(
                """
                UPDATE execution_schedule
                SET exec_date=?, time_window=?, wave=?, order_type=?, symbol=?, name=?,
                    shares=?, target_price_eur=?, stop_loss_eur=?, budget_eur=?, status=?, notes=?, sort_order=?, updated_at=CURRENT_TIMESTAMP
                WHERE id=?
                """,
                (
                    dt,
                    time_window.strip()[:60],
                    wave.strip()[:60],
                    otype,
                    sym,
                    final_name,
                    round(max(0.0, float(shares or 0.0)), 4),
                    round(max(0.0, float(target_price_eur or 0.0)), 4),
                    round(max(0.0, float(stop_loss_eur or 0.0)), 4),
                    round(max(0.0, float(budget_eur or 0.0)), 2),
                    st,
                    notes.strip()[:300],
                    int(sort_order or 0),
                    int(item_id),
                ),
            )
            new_id = int(item_id)
        else:
            cur = conn.execute(
                """
                INSERT INTO execution_schedule (
                    exec_date, time_window, wave, order_type, symbol, name,
                    shares, target_price_eur, stop_loss_eur, budget_eur, status, notes, sort_order
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    dt,
                    time_window.strip()[:60],
                    wave.strip()[:60],
                    otype,
                    sym,
                    final_name,
                    round(max(0.0, float(shares or 0.0)), 4),
                    round(max(0.0, float(target_price_eur or 0.0)), 4),
                    round(max(0.0, float(stop_loss_eur or 0.0)), 4),
                    round(max(0.0, float(budget_eur or 0.0)), 2),
                    st,
                    notes.strip()[:300],
                    int(sort_order or 0),
                ),
            )
            new_id = int(cur.lastrowid or 0)
        conn.commit()
        return {"id": new_id, "symbol": sym, "exec_date": dt, "status": st}
    finally:
        conn.close()


def patch_schedule_item(
    item_id: int,
    status: str | None = None,
    notes: str | None = None,
    target_price_eur: float | None = None,
    exec_date: str | None = None,
    db_path: Path | None = None,
) -> dict[str, Any]:
    conn = _get_conn(db_path)
    try:
        row = conn.execute("SELECT * FROM execution_schedule WHERE id = ?", (int(item_id),)).fetchone()
        if not row:
            raise ValueError(f"Schedule item {item_id} not found.")
        st = (
            status.strip().upper()
            if (status and status.strip().upper() in ("PENDING", "ORDER_ACTIVE", "DONE"))
            else row["status"]
        )
        nt = notes.strip()[:300] if notes is not None else row["notes"]
        tp = round(max(0.0, float(target_price_eur)), 4) if target_price_eur is not None else row["target_price_eur"]
        dt = exec_date.strip() if (exec_date and exec_date.strip()) else row["exec_date"]
        conn.execute(
            "UPDATE execution_schedule SET status=?, notes=?, target_price_eur=?, exec_date=?, updated_at=CURRENT_TIMESTAMP WHERE id=?",
            (st, nt, tp, dt, int(item_id)),
        )
        conn.commit()
        return {"id": int(item_id), "status": st, "notes": nt, "target_price_eur": tp, "exec_date": dt}
    finally:
        conn.close()


def delete_schedule_item(item_id: int, db_path: Path | None = None) -> bool:
    conn = _get_conn(db_path)
    try:
        cur = conn.execute("DELETE FROM execution_schedule WHERE id = ?", (int(item_id),))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()


def mark_target_order_placed(
    symbol: str,
    side: str = "",
    target_price_eur: float = 0.0,
    isin: str = "",
    schedule_id: int | None = None,
    placed: bool = True,
    db_path: Path | None = None,
) -> dict[str, Any]:
    """Mark a holding plan step and/or execution schedule row as active in Trade Republic (ORDER_ACTIVE)."""
    sym = resolve_symbol_alias(symbol)
    conn = _get_conn(db_path)
    updated = 0
    try:
        if schedule_id:
            conn.execute(
                "UPDATE execution_schedule SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                ("ORDER_ACTIVE" if placed else "PENDING", int(schedule_id)),
            )
            updated += 1
        elif sym:
            conn.execute(
                "UPDATE execution_schedule SET status = ?, updated_at = CURRENT_TIMESTAMP "
                "WHERE UPPER(symbol) = ? AND status != 'DONE' AND ABS(target_price_eur - ?) <= MAX(0.5, ? * 0.015)",
                ("ORDER_ACTIVE" if placed else "PENDING", sym.upper(), float(target_price_eur), float(target_price_eur)),
            )

        target_isin = isin.strip().upper()
        if not target_isin and sym:
            hrow = conn.execute("SELECT isin FROM holdings WHERE UPPER(ticker) = ? LIMIT 1", (sym.upper(),)).fetchone()
            if hrow:
                target_isin = hrow["isin"].upper()
        if target_isin and target_price_eur > 0:
            cur = conn.execute(
                "UPDATE holding_plan_steps SET order_placed = ? "
                "WHERE UPPER(isin) = ? AND (? = '' OR UPPER(side) = ?) AND ABS(target_price_eur - ?) <= MAX(0.5, ? * 0.015)",
                (1 if placed else 0, target_isin, side.upper(), side.upper(), float(target_price_eur), float(target_price_eur)),
            )
            updated += cur.rowcount
        conn.commit()
        return {"symbol": sym, "placed": placed, "updated": updated}
    finally:
        conn.close()


def _enrich_schedule_items(
    raw_sched: list[dict[str, Any]],
    quotes: dict[str, dict[str, Any]],
) -> list[ScheduleItem]:
    out: list[ScheduleItem] = []
    for r in raw_sched:
        sym = str(r["symbol"]).strip().upper()
        q = quotes.get(sym) or {}
        cur_p = float(q.get("price_eur", 0.0))
        tp = float(r.get("target_price_eur") or 0.0)
        sh = float(r.get("shares") or 0.0)
        bud = float(r.get("budget_eur") or 0.0)
        sl = float(r.get("stop_loss_eur") or 0.0)

        p_for_tot = tp if tp > 0 else cur_p
        est_tot = round(sh * p_for_tot, 2) if (sh > 0 and p_for_tot > 0) else round(bud, 2)
        dist = round(((tp / cur_p) - 1.0) * 100.0, 2) if (cur_p > 0 and tp > 0) else 0.0
        p_dec = 3 if (0 < (cur_p or tp) < 10) else 2

        out.append(
            ScheduleItem(
                id=int(r["id"]),
                exec_date=str(r.get("exec_date") or ""),
                time_window=str(r.get("time_window") or ""),
                wave=str(r.get("wave") or ""),
                order_type=r.get("order_type") if r.get("order_type") in ("SELL", "BUY", "LIMIT_SELL", "LIMIT_BUY", "SPARPLAN") else "SELL",
                symbol=sym,
                display_symbol=get_display_symbol(sym),
                name=str(r.get("name") or get_display_symbol(sym)),
                shares=round(sh, 4),
                target_price_eur=round(tp, p_dec),
                stop_loss_eur=round(sl, p_dec),
                budget_eur=round(bud, 2),
                current_price_eur=round(cur_p, p_dec),
                distance_pct=dist,
                est_total_eur=est_tot,
                status=r.get("status") if r.get("status") in ("PENDING", "ORDER_ACTIVE", "DONE") else "PENDING",
                notes=str(r.get("notes") or ""),
                sort_order=int(r.get("sort_order") or 0),
            )
        )
    return out


def get_holding_for_symbol(symbol: str, db_path: Path | None = None) -> dict[str, Any] | None:
    clean = resolve_symbol_alias(symbol)
    raw = symbol.strip().upper()
    conn = _get_conn(db_path)
    try:
        row = conn.execute(
            "SELECT * FROM holdings WHERE UPPER(ticker) IN (?, ?) OR UPPER(isin) IN (?, ?) LIMIT 1",
            (clean, raw, clean, raw),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def list_holdings_raw(db_path: Path | None = None) -> list[dict[str, Any]]:
    conn = _get_conn(db_path)
    try:
        rows = conn.execute("SELECT * FROM holdings ORDER BY invested_eur DESC").fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def clear_portfolio(db_path: Path | None = None) -> None:
    conn = _get_conn(db_path)
    try:
        conn.execute("DELETE FROM holdings")
        conn.execute("DELETE FROM portfolio_meta")
        conn.commit()
    finally:
        conn.close()


def _build_slices(
    buckets: dict[str, dict[str, Any]],
    denom_eur: float,
    max_items: int | None = None,
) -> list[AllocationSlice]:
    items = sorted(buckets.values(), key=lambda b: b["value_eur"], reverse=True)
    if max_items and len(items) > max_items:
        head = items[: max_items - 1]
        tail = items[max_items - 1 :]
        other_val = round(sum(x["value_eur"] for x in tail), 2)
        other_inv = sum(x["invested_eur"] for x in tail)
        other_pnl = round(sum(x["pnl_eur"] for x in tail), 2)
        other_day = round(sum(x["day_change_eur"] for x in tail), 2)
        other_cnt = sum(x["count"] for x in tail)
        head.append(
            {
                "key": "OTHER_POSITIONS",
                "label": BilingualText(en=f"Other ({other_cnt} Pos.)", de=f"Sonstige ({other_cnt} Pos.)"),
                "value_eur": other_val,
                "invested_eur": other_inv,
                "pnl_eur": other_pnl,
                "day_change_eur": other_day,
                "count": other_cnt,
            }
        )
        items = head

    slices: list[AllocationSlice] = []
    for idx, b in enumerate(items):
        val = round(float(b["value_eur"]), 2)
        if val <= 0:
            continue
        inv = float(b["invested_eur"])
        pnl = round(float(b["pnl_eur"]), 2)
        pnl_p = round((pnl / inv) * 100.0, 2) if inv > 0 else 0.0
        w_pct = round((val / denom_eur) * 100.0, 2) if denom_eur > 0 else 0.0
        slices.append(
            AllocationSlice(
                key=b["key"],
                label=b["label"],
                value_eur=val,
                weight_pct=w_pct,
                pnl_eur=pnl,
                pnl_pct=pnl_p,
                day_change_eur=round(float(b["day_change_eur"]), 2),
                count=int(b["count"]),
                color=b.get("color") or PALETTE[idx % len(PALETTE)],
            )
        )
    return slices


def build_portfolio_overview(
    db_path: Path | None = None,
    quote_map_override: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """
    Build the complete Portfolio Performance & Ghostfolio inspired Depot overview:
    Live EUR quotes, intraday/daily P&L (€ & %), total FIFO P&L (€ & %), 4-way pie allocations,
    tax loss-harvesting shield, and concentration diagnostics.
    """
    raw_list = list_holdings_raw(db_path)
    raw_wish = list_wishlist_raw(db_path)
    raw_sched = list_schedule_raw(db_path)
    cash_eur = get_cash_eur(db_path)
    plans_map = get_plans_map(db_path)

    all_quote_syms = list(
        {h["ticker"].strip().upper() for h in raw_list}
        | {w["symbol"].strip().upper() for w in raw_wish}
        | {s["symbol"].strip().upper() for s in raw_sched}
    )
    quotes = (
        quote_map_override
        if quote_map_override is not None
        else (fetch_quotes_batch(all_quote_syms) if all_quote_syms else {})
    )

    if not raw_list:
        wish_only = _enrich_wishlist_items(raw_wish, quotes, {})
        sched_only = _enrich_schedule_items(raw_sched, quotes)
        return {
            "count": 0,
            "cash_eur": cash_eur,
            "total_wealth_eur": cash_eur,
            "total_invested_eur": 0.0,
            "total_market_value_eur": 0.0,
            "total_pnl_eur": 0.0,
            "total_pnl_pct": 0.0,
            "day_pnl_eur": 0.0,
            "day_pnl_pct": 0.0,
            "total_dividends_eur": 0.0,
            "total_realized_pnl_eur": 0.0,
            "total_return_eur": 0.0,
            "loss_harvest_pot_eur": 0.0,
            "tax_shield_est_eur": 0.0,
            "top3_concentration_pct": 0.0,
            "mini_positions_count": 0,
            "active_plans_count": 0,
            "near_or_triggered_steps_count": 0,
            "planned_sell_proceeds_eur": 0.0,
            "planned_buy_cost_eur": 0.0,
            "wishlist_count": len(wish_only),
            "wishlist_budget_eur": round(sum(x.target_budget_eur for x in wish_only), 2),
            "schedule_count": len(sched_only),
            "best_day_mover": None,
            "worst_day_mover": None,
            "allocations": {
                "by_position": [],
                "by_asset_class": [],
                "by_sector": [],
                "by_region": [],
            },
            "holdings": [],
            "wishlist": [x.model_dump() for x in wish_only],
            "schedule": [x.model_dump() for x in sched_only],
        }

    enriched: list[HoldingSnapshot] = []
    for h in raw_list:
        sym = h["ticker"].strip().upper()
        q = quotes.get(sym) or {}
        cur_p_eur = float(q.get("price_eur", 0.0))
        prev_p_eur = float(q.get("prev_close_eur", cur_p_eur))
        day_pct = float(q.get("day_change_pct", 0.0))
        q_ccy = str(q.get("currency", "EUR"))

        sh = float(h["shares"])
        inv_eur = round(float(h["invested_eur"]), 2)
        is_dead = h["isin"] == "KY30744W1070" or sym == "FTCHQ"

        mkt_val = round(sh * cur_p_eur, 2)
        day_eur = round(sh * (cur_p_eur - prev_p_eur), 2) if cur_p_eur > 0 else 0.0

        if cur_p_eur > 0 or is_dead:
            pnl_e = round(mkt_val - inv_eur, 2)
        else:
            # If quote provider temporarily unreachable for a ticker, preserve cost basis without fake -100% loss
            mkt_val = inv_eur
            pnl_e = 0.0
        pnl_p = round((pnl_e / inv_eur) * 100.0, 2) if inv_eur > 0 else 0.0

        asset_type, sec_bi, reg_bi = classify_holding(
            isin=h["isin"],
            ticker=sym,
            name=h["name"],
            raw_asset_class=h["asset_class"],
        )

        badge = "HOLD"
        if is_dead or cur_p_eur == 0:
            badge = "UNQUOTED"
        elif pnl_e <= -35.0 and asset_type == "STOCK":
            badge = "LOSS_HARVEST"
        elif abs(pnl_e) < 65.0 and mkt_val < 1500.0:
            badge = "CLEANUP_0"
        elif pnl_p >= 30.0 or (inv_eur == 0 and mkt_val > 200):
            badge = "WINNER"

        p_info = plans_map.get(h["isin"].upper()) or {}
        p_action: PlanAction = p_info.get("action", "HOLD")
        p_notes = str(p_info.get("notes") or "")
        p_steps = enrich_plan_steps(
            raw_steps=p_info.get("steps") or [],
            current_price_eur=cur_p_eur,
            buy_in_eur=float(h["buy_in_eur"]),
        )

        enriched.append(
            HoldingSnapshot(
                isin=h["isin"],
                ticker=sym,
                display_symbol=get_display_symbol(sym),
                name=h["name"],
                asset_class=h["asset_class"],
                asset_type=asset_type,
                shares=round(sh, 4),
                buy_in_eur=round(float(h["buy_in_eur"]), 2),
                invested_eur=inv_eur,
                current_price_eur=round(cur_p_eur, 2),
                prev_close_eur=round(prev_p_eur, 2),
                market_value_eur=mkt_val,
                day_change_eur=day_eur,
                day_change_pct=round(day_pct, 2),
                pnl_eur=pnl_e,
                pnl_pct=pnl_p,
                realized_pnl_eur=round(float(h.get("realized_pnl_eur", 0.0)), 2),
                dividends_eur=round(float(h.get("dividends_eur", 0.0)), 2),
                quote_currency=q_ccy,
                sector=sec_bi,
                region=reg_bi,
                signal_badge=badge,
                plan_action=p_action,
                plan_notes=p_notes,
                plan_steps=p_steps,
            )
        )

    tot_mkt = round(sum(x.market_value_eur for x in enriched), 2)
    tot_inv = round(sum(x.invested_eur for x in enriched), 2)
    tot_wealth = round(tot_mkt + cash_eur, 2)

    for x in enriched:
        x.weight_pct = round((x.market_value_eur / tot_mkt) * 100.0, 2) if tot_mkt > 0 else 0.0
        if x.weight_pct >= 12.0 and x.asset_type == "STOCK":
            x.signal_badge = "CLUSTER_RISK"

    enriched.sort(key=lambda x: x.market_value_eur, reverse=True)

    tot_pnl = round(tot_mkt - tot_inv, 2)
    tot_pnl_pct = round((tot_pnl / tot_inv) * 100.0, 2) if tot_inv > 0 else 0.0

    day_pnl = round(sum(x.day_change_eur for x in enriched), 2)
    prev_tot_mkt = tot_mkt - day_pnl
    day_pnl_pct = round((day_pnl / prev_tot_mkt) * 100.0, 2) if prev_tot_mkt > 0 else 0.0

    open_div = round(sum(x.dividends_eur for x in enriched), 2)
    meta_all_div = get_meta_float("all_time_dividends_eur", db_path)
    tot_div = round(max(open_div, meta_all_div), 2)
    closed_div = round(max(0.0, tot_div - open_div), 2)
    div_payouts_cnt = int(get_meta_float("dividend_payouts_count", db_path))
    tot_interest = get_meta_float("all_time_interest_eur", db_path)
    tot_realized = round(sum(x.realized_pnl_eur for x in enriched), 2)
    tot_return = round(tot_pnl + tot_div + tot_realized, 2)
    top_div_payers = [
        {"ticker": x.display_symbol or x.ticker, "name": x.name, "dividends_eur": x.dividends_eur}
        for x in sorted([h for h in enriched if h.dividends_eur > 0], key=lambda h: h.dividends_eur, reverse=True)[:5]
    ]

    loss_pot = round(sum(x.pnl_eur for x in enriched if x.pnl_eur < 0 and x.asset_type == "STOCK"), 2)
    tax_shield = round(abs(loss_pot) * 0.26375, 2)

    top3_pct = round(sum(x.weight_pct for x in enriched[:3]), 1)
    mini_cnt = sum(1 for x in enriched if 0 < x.weight_pct < 1.0)

    active_plans_cnt = sum(1 for x in enriched if x.plan_action != "HOLD" or len(x.plan_steps) > 0)
    alert_steps_cnt = sum(1 for x in enriched for st in x.plan_steps if st.triggered or st.near_trigger)
    planned_sell_eur = round(sum(st.est_value_eur for x in enriched for st in x.plan_steps if st.side == "SELL"), 2)
    planned_buy_eur = round(sum(st.est_value_eur for x in enriched for st in x.plan_steps if st.side == "BUY"), 2)

    quoted_items = [x for x in enriched if x.current_price_eur > 0]
    best_day = max(quoted_items, key=lambda x: x.day_change_eur) if quoted_items else None
    worst_day = min(quoted_items, key=lambda x: x.day_change_eur) if quoted_items else None

    # Build 4-way allocations (denominator = total wealth incl. cash when cash > 0, else tot_mkt)
    alloc_denom = tot_wealth if cash_eur > 0 else tot_mkt

    pos_buckets: dict[str, dict[str, Any]] = {}
    cls_buckets: dict[str, dict[str, Any]] = {}
    sec_buckets: dict[str, dict[str, Any]] = {}
    reg_buckets: dict[str, dict[str, Any]] = {}

    cls_label_map = {
        "STOCK": BilingualText(en="Individual Stocks", de="Einzelaktien"),
        "ETF": BilingualText(en="ETFs & Index Funds", de="ETFs & Indexfonds"),
        "COMMODITY": BilingualText(en="Gold & Commodities", de="Gold & Rohstoffe"),
    }

    def _acc(d: dict[str, dict[str, Any]], key: str, label: BilingualText, item: HoldingSnapshot) -> None:
        if key not in d:
            d[key] = {
                "key": key,
                "label": label,
                "value_eur": 0.0,
                "invested_eur": 0.0,
                "pnl_eur": 0.0,
                "day_change_eur": 0.0,
                "count": 0,
            }
        d[key]["value_eur"] += item.market_value_eur
        d[key]["invested_eur"] += item.invested_eur
        d[key]["pnl_eur"] += item.pnl_eur
        d[key]["day_change_eur"] += item.day_change_eur
        d[key]["count"] += 1

    for x in enriched:
        if x.market_value_eur <= 0:
            continue
        disp = x.display_symbol or x.ticker
        pos_lbl = f"{x.name}" if disp.upper() == x.name.upper() else f"{x.name} ({disp})"
        _acc(pos_buckets, x.ticker, BilingualText(en=pos_lbl, de=pos_lbl), x)
        _acc(cls_buckets, x.asset_type, cls_label_map[x.asset_type], x)
        _acc(sec_buckets, x.sector.en, x.sector, x)
        _acc(reg_buckets, x.region.en, x.region, x)

    if cash_eur > 0:
        cash_lbl = BilingualText(en="Cash Reserve (EUR)", de="Cash-Bestand (EUR)")
        for target_d in (pos_buckets, cls_buckets, sec_buckets, reg_buckets):
            target_d["CASH"] = {
                "key": "CASH",
                "label": cash_lbl,
                "value_eur": cash_eur,
                "invested_eur": cash_eur,
                "pnl_eur": 0.0,
                "day_change_eur": 0.0,
                "count": 1,
                "color": "#475569",
            }

    holdings_by_ticker = {x.ticker.upper(): x for x in enriched}
    enriched_wishlist = _enrich_wishlist_items(raw_wish, quotes, holdings_by_ticker)
    enriched_schedule = _enrich_schedule_items(raw_sched, quotes)

    return {
        "count": len(enriched),
        "cash_eur": cash_eur,
        "total_wealth_eur": tot_wealth,
        "total_invested_eur": tot_inv,
        "total_market_value_eur": tot_mkt,
        "total_pnl_eur": tot_pnl,
        "total_pnl_pct": tot_pnl_pct,
        "day_pnl_eur": day_pnl,
        "day_pnl_pct": day_pnl_pct,
        "total_dividends_eur": tot_div,
        "open_holdings_dividends_eur": open_div,
        "closed_holdings_dividends_eur": closed_div,
        "dividend_payouts_count": div_payouts_cnt,
        "total_interest_eur": tot_interest,
        "top_dividend_payers": top_div_payers,
        "total_realized_pnl_eur": tot_realized,
        "total_return_eur": tot_return,
        "loss_harvest_pot_eur": loss_pot,
        "tax_shield_est_eur": tax_shield,
        "top3_concentration_pct": top3_pct,
        "mini_positions_count": mini_cnt,
        "active_plans_count": active_plans_cnt,
        "near_or_triggered_steps_count": alert_steps_cnt,
        "planned_sell_proceeds_eur": planned_sell_eur,
        "planned_buy_cost_eur": planned_buy_eur,
        "wishlist_count": len(enriched_wishlist),
        "wishlist_budget_eur": round(sum(x.target_budget_eur for x in enriched_wishlist), 2),
        "schedule_count": len(enriched_schedule),
        "best_day_mover": (
            {"ticker": best_day.display_symbol or best_day.ticker, "raw_ticker": best_day.ticker, "name": best_day.name, "day_change_eur": best_day.day_change_eur, "day_change_pct": best_day.day_change_pct}
            if best_day else None
        ),
        "worst_day_mover": (
            {"ticker": worst_day.display_symbol or worst_day.ticker, "raw_ticker": worst_day.ticker, "name": worst_day.name, "day_change_eur": worst_day.day_change_eur, "day_change_pct": worst_day.day_change_pct}
            if worst_day else None
        ),
        "allocations": {
            "by_position": [s.model_dump() for s in _build_slices(pos_buckets, alloc_denom, max_items=11)],
            "by_asset_class": [s.model_dump() for s in _build_slices(cls_buckets, alloc_denom)],
            "by_sector": [s.model_dump() for s in _build_slices(sec_buckets, alloc_denom)],
            "by_region": [s.model_dump() for s in _build_slices(reg_buckets, alloc_denom)],
        },
        "holdings": [x.model_dump() for x in enriched],
        "wishlist": [x.model_dump() for x in enriched_wishlist],
        "schedule": [x.model_dump() for x in enriched_schedule],
    }


def build_portfolio_news_and_briefing(
    scope: str = "top",
    lang: str = "both",
    limit_tickers: int = 15,
    per_ticker: int = 3,
    symbol_filter: str = "",
    db_path: Path | None = None,
) -> dict[str, Any]:
    """
    Aggregate live multi-source News & Earnings for the local Depot/Wishlist AND generate
    a structured Executive Markdown Briefing ready for MCP AI agents and the Web News Tab.
    """
    from rradar.providers.news_earnings import fetch_portfolio_news_feed

    ov = build_portfolio_overview(db_path=db_path)
    holdings = ov.get("holdings") or []
    wishlist = ov.get("wishlist") or []
    schedule = ov.get("schedule") or []

    clean_sym_flt = resolve_symbol_alias(symbol_filter) if symbol_filter.strip() else ""
    sc = scope.lower().strip()

    targets: list[dict[str, Any]] = []
    if clean_sym_flt:
        match_h = next((h for h in holdings if h["ticker"].upper() == clean_sym_flt.upper()), None)
        match_w = next((w for w in wishlist if w["symbol"].upper() == clean_sym_flt.upper()), None)
        if match_h:
            targets = [{**match_h, "symbol": match_h["ticker"]}]
        elif match_w:
            targets = [match_w]
        else:
            targets = [{"symbol": clean_sym_flt, "name": get_display_symbol(clean_sym_flt)}]
    elif sc == "wishlist":
        targets = wishlist[: max(1, min(limit_tickers, 25))]
    elif sc == "planned":
        planned_h = [
            {**h, "symbol": h["ticker"]}
            for h in holdings
            if h.get("plan_action") != "HOLD" or len(h.get("plan_steps") or []) > 0
        ]
        targets = (planned_h or [{**h, "symbol": h["ticker"]} for h in holdings])[: max(1, min(limit_tickers, 25))]
    elif sc == "all":
        targets = [{**h, "symbol": h["ticker"]} for h in holdings[:25]]
    else:
        targets = [{**h, "symbol": h["ticker"]} for h in holdings[: max(1, min(limit_tickers, 20))]]

    feed = fetch_portfolio_news_feed(targets=targets, lang=lang, per_ticker=per_ticker)

    # Build crisp Executive Markdown Report for MCP Agents & UI
    lines: list[str] = [
        f"# Depot- & News-Briefing ({ov['count']} Positionen)",
        "",
        "## 1. Vermögens- & Dividenden-Status",
        f"- **Gesamtvermögen:** `{ov['total_wealth_eur']:,.2f} €` (Wertpapiere: `{ov['total_market_value_eur']:,.2f} €` · Cash: `{ov['cash_eur']:,.2f} €`)",
        f"- **Veränderung Gesamt (FIFO):** `{ov['total_pnl_eur']:+,.2f} €` (`{ov['total_pnl_pct']:+.2f} %`) · **Heute:** `{ov['day_pnl_eur']:+,.2f} €` (`{ov['day_pnl_pct']:+.2f} %`)",
        f"- **Erhaltene Dividenden (Gesamt):** **`{ov['total_dividends_eur']:,.2f} €`** (davon aktuelle Positionen: `{ov.get('open_holdings_dividends_eur', 0.0):,.2f} €` · Alt-Positionen: `{ov.get('closed_holdings_dividends_eur', 0.0):,.2f} €`)",
        f"- **Aktien-Verlusttopf-Potenzial:** `{ov['loss_harvest_pot_eur']:,.2f} €` (Steuer-Schild: `~{ov['tax_shield_est_eur']:,.2f} €`)",
        "",
    ]

    near_steps = [
        f"- **{h['name']} ({h['display_symbol'] or h['ticker']})** [{h['plan_action']}]: "
        + ", ".join(
            f"`{st['side']} {st['shares']}× @ {st['target_price_eur']:.2f} € ({st['distance_pct']:+.1f} %)`"
            for st in (h.get("plan_steps") or [])
            if st.get("triggered") or st.get("near_trigger")
        )
        + (f" — *{h['plan_notes']}*" if h.get("plan_notes") else "")
        for h in holdings
        if any(st.get("triggered") or st.get("near_trigger") for st in (h.get("plan_steps") or []))
    ]
    if near_steps:
        lines.append("## 2. Akute Zielzonen & Trigger im Depot (≤ 3,5 % Abstand)")
        lines.extend(near_steps[:12])
        lines.append("")

    active_wish = [
        f"- **{w['name']} ({w['display_symbol'] or w['symbol']})** [{w['intent']}]: Kurs `{w['current_price_eur']:.2f} €` vs. Kaufzone 1 `{w['zone1_low_eur']:.2f}–{w['zone1_high_eur']:.2f} €` (`{w['z1_status']}`)"
        for w in wishlist
        if w.get("z1_status") in ("IN_ZONE", "NEAR")
    ]
    if active_wish:
        lines.append("## 3. Kauf-Wishlist Treffer (Jetzt in / nahe Kaufzone)")
        lines.extend(active_wish[:10])
        lines.append("")

    open_sched = [s for s in schedule if s.get("status") != "DONE"][:10]
    if open_sched:
        lines.append("## 4. Nächste geplante Orders im Zeitplan")
        for s in open_sched:
            lines.append(
                f"- **`{s['exec_date']}` {s.get('time_window', '')}** [{s.get('wave', '')}] **{s['order_type']} {s['name']}**: `{s['shares']}× @ {s['target_price_eur']:.2f} €` — {s.get('notes', '')}"
            )
        lines.append("")

    if feed["upcoming_earnings"]:
        lines.append("## 5. Anstehende Quartalszahlen (Earnings Radar)")
        for e in feed["upcoming_earnings"][:8]:
            lines.append(
                f"- **{e['name']} ({e['display_symbol']})**: `{e['earnings_date']}` (in **{e['days_to_earnings']} Tagen** · Depotgewicht `{e['weight_pct']:.1f} %`)"
            )
        lines.append("")

    lines.append(f"## 6. Aktuelle Schlagzeilen ({feed['articles_count']} News aus {', '.join(feed['sources_used'])})")
    for art in feed["articles"][:20]:
        lines.append(
            f"- **[{art['display_symbol']}]** [{art['tag']}] {art['title']} *(Quelle: {art['publisher']} · {art['published_at']})*"
        )

    return {
        "portfolio_summary": {
            "count": ov["count"],
            "total_wealth_eur": ov["total_wealth_eur"],
            "total_market_value_eur": ov["total_market_value_eur"],
            "cash_eur": ov["cash_eur"],
            "total_pnl_eur": ov["total_pnl_eur"],
            "total_pnl_pct": ov["total_pnl_pct"],
            "day_pnl_eur": ov["day_pnl_eur"],
            "day_pnl_pct": ov["day_pnl_pct"],
            "total_dividends_eur": ov["total_dividends_eur"],
            "open_holdings_dividends_eur": ov.get("open_holdings_dividends_eur", 0.0),
            "closed_holdings_dividends_eur": ov.get("closed_holdings_dividends_eur", 0.0),
            "loss_harvest_pot_eur": ov["loss_harvest_pot_eur"],
            "near_or_triggered_steps_count": ov["near_or_triggered_steps_count"],
        },
        "news_feed": feed,
        "markdown_report": "\n".join(lines),
    }
