from __future__ import annotations

import csv
import io
import sqlite3
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yfinance as yf

from rradar.providers.fx import get_fx_rate_to_eur

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DB_PATH = DATA_DIR / "portfolio.local.db"

# Common European / US / Asian ISIN -> Yahoo Finance Ticker mappings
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
    "US78392B1070": "000660.KS",
    "KYG875721634": "0700.HK",
    "DE0005200000": "BEI.DE",
    "US67066G1040": "NVDA",
    "IE00BFY0GT14": "XDWD.DE",
    "IE000BI8OT95": "LCUW.DE",
    "DE0007037129": "RWE.DE",
    "US02079K1079": "GOOG",
    "US02079K3059": "GOOGL",
    "US78440P3064": "SKM",
    "DE000A0WMPJ6": "AIXA.DE",
    "US9113121068": "UPS",
    "KYG8068L1086": "SN",
    "KYG017191142": "9988.HK",
    "US01609W1027": "BABA",
    "IE00BKM4GZ66": "EIMI.L",
    "US11135F1012": "AVGO",
    "US0420682058": "ARM",
    "DE0005557508": "DTE.DE",
    "US0079031078": "AMD",
    "DE0006070006": "HOT.DE",
    "DE0008404005": "ALV.DE",
    "GB0002875804": "BATS.L",
    "US64110L1061": "NFLX",
    "IE00B8GKDB10": "VGWD.DE",
    "IE00B4ND3602": "IGLN.L",
    "DE000EWG2LD7": "EWG2.DE",
    "US21037T1097": "CEG",
    "DE000A1EWWW0": "ADS.DE",
    "US6092071058": "MDLZ",
    "KYG9830T1067": "1810.HK",
    "DE0008430026": "MUV2.DE",
    "DE0008402215": "HNR1.DE",
    "IE00BJ5JNZ06": "XDWH.DE",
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


def _get_conn(db_path: Path | None = None) -> sqlite3.Connection:
    target = db_path or DB_PATH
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
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS isin_map (
            isin TEXT PRIMARY KEY,
            ticker TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def resolve_isin_to_ticker(isin: str, conn: sqlite3.Connection | None = None) -> str:
    clean = isin.strip().upper()
    if not clean:
        return ""
    # If already a Yahoo ticker (not a 12-char ISIN), return directly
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

        # Fallback: Yahoo Finance Search API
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
    # Handle German number format "1.234,56" vs standard "1234.56"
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
    # Detect delimiter
    first_line = csv_text.splitlines()[0] if csv_text.strip() else ""
    delimiter = ";" if first_line.count(";") > first_line.count(",") else ","
    reader = csv.DictReader(io.StringIO(csv_text), delimiter=delimiter)
    headers = {h.strip().lower(): h for h in (reader.fieldnames or []) if h}

    rows = list(reader)
    if not rows:
        raise ValueError("CSV file is empty.")

    conn = _get_conn(db_path)
    try:
        # Format A: Trade Republic Transaction Export
        if "category" in headers and "type" in headers and "shares" in headers:
            return _import_trade_republic_transactions(rows, conn)
        # Format B: Portfolio Performance Vermögensaufstellung / Generic Holdings CSV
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
    # Sort chronologically by datetime/date
    sorted_rows = sorted(rows, key=lambda r: (r.get("datetime") or r.get("date") or ""))

    lots_by_isin: dict[str, list[_Lot]] = defaultdict(list)
    names_by_isin: dict[str, str] = {}
    class_by_isin: dict[str, str] = {}
    realized_by_isin: dict[str, float] = defaultdict(float)
    dividends_by_isin: dict[str, float] = defaultdict(float)

    # Track pending split/merger cost transfers on same date when ISIN changes
    pending_out_cost_by_date: dict[str, list[tuple[str, float]]] = defaultdict(list)

    for r in sorted_rows:
        cat = (r.get("category") or "").strip().upper()
        typ = (r.get("type") or "").strip().upper()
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
            # Note: in TR CSV, `amount` is share value without fee, `fee` is e.g. `-1.00`
            if amt < 0 and abs(abs(amt) - sh * price) < 0.15:
                total_cost = abs(amt) + fee
            cps = total_cost / sh
            lots_by_isin[isin].append(_Lot(shares=sh, cost_per_share=cps))

        elif cat == "TRADING" and typ == "SELL" and sh != 0:
            sell_qty = abs(sh)
            proceeds = amt - fee if amt > 0 else (sell_qty * price - fee)
            sell_cps = proceeds / sell_qty if sell_qty > 0 else 0.0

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
                # Position extinguished / redeemed
                rem = abs(sh)
                while rem > 1e-9 and q_lots:
                    head = q_lots[0]
                    take = min(rem, head.shares)
                    head.shares -= take
                    rem -= take
                    if head.shares <= 1e-9:
                        q_lots.pop(0)

            elif sh > 0 and cur_shares > 1e-9 and typ in ("BONUS_ISSUE", "SPLIT", "STOCK_DIVIDEND"):
                # Same-ISIN split / bonus shares: total cost stays identical, distributed over new share count
                new_total = cur_shares + sh
                for l in q_lots:
                    l.shares = l.shares * (new_total / cur_shares)
                    l.cost_per_share = (
                        (cur_cost / new_total) if cur_cost > 0 else 0.0
                    )

            elif sh < 0 and typ in ("SPLIT", "MERGER", "EXCHANGE", "BONUS_ISSUE_CANCELLED", "SPLIT_CANCELLED", "STOCK_DIVIDEND_CANCELLED", "UNBUNDLING"):
                remove_qty = abs(sh)
                if remove_qty >= cur_shares - 1e-6 and cur_shares > 0:
                    # Full ISIN migration (e.g. ETF merger LU -> IE or Betsson ISIN change)
                    pending_out_cost_by_date[dt_day].append((names_by_isin.get(isin, ""), cur_cost))
                    lots_by_isin[isin].clear()
                elif cur_shares > remove_qty > 0:
                    # Reverse split or partial cancellation
                    new_total = cur_shares - remove_qty
                    for l in q_lots:
                        l.shares = l.shares * (new_total / cur_shares)
                        l.cost_per_share = cur_cost / new_total if new_total > 0 else 0.0

            elif sh > 0 and cur_shares <= 1e-9:
                # Incoming shares on a new ISIN (from Merger, Split-ISIN change, or Spin-Off like SharkNinja)
                transferred_cost = 0.0
                day_pool = pending_out_cost_by_date.get(dt_day, [])
                if day_pool:
                    _, transferred_cost = day_pool.pop(0)
                lots_by_isin[isin].append(
                    _Lot(shares=sh, cost_per_share=(transferred_cost / sh) if sh > 0 else 0.0)
                )

    # Persist open positions (shares > 0.0001) to local SQLite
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
            INSERT INTO holdings (isin, ticker, name, asset_class, shares, buy_in_eur, invested_eur, realized_pnl_eur, dividends_eur)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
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

    conn.commit()
    return {"format": "trade_republic_transactions", "positions_imported": imported_count}


def _import_holdings_snapshot(
    rows: list[dict[str, str]], headers: dict[str, str], conn: sqlite3.Connection
) -> dict[str, Any]:
    """Import Portfolio Performance Vermögensaufstellung CSV or simple Symbol,Shares,BuyIn CSV."""
    sym_col = next((headers[k] for k in ("symbol", "ticker", "ticker-symbol", "isin") if k in headers), None)
    isin_col = next((headers[k] for k in ("isin", "wkn") if k in headers), sym_col)
    name_col = next((headers[k] for k in ("name", "wertpapier", "bezeichnung") if k in headers), sym_col)
    sh_col = next((headers[k] for k in ("shares", "stück", "stueck", "anteile", "bestand", "qty") if k in headers), None)
    bi_col = next(
        (headers[k] for k in ("buy_in", "buy-in", "einstandskurs", "einstandspreis", "purchase price", "avg_price") if k in headers),
        None,
    )
    inv_col = next(
        (headers[k] for k in ("invested", "einstandswert", "purchase value") if k in headers),
        None,
    )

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

        conn.execute(
            """
            INSERT OR REPLACE INTO holdings (isin, ticker, name, asset_class, shares, buy_in_eur, invested_eur)
            VALUES (?, ?, ?, 'STOCK', ?, ?, ?)
            """,
            (raw_isin, ticker, (r.get(name_col) or raw_isin).strip(), sh, buy_in, invested),
        )
        count += 1

    conn.commit()
    return {"format": "portfolio_performance_snapshot", "positions_imported": count}


def get_holding_for_symbol(symbol: str, db_path: Path | None = None) -> dict[str, Any] | None:
    clean = symbol.strip().upper()
    conn = _get_conn(db_path)
    try:
        row = conn.execute(
            "SELECT * FROM holdings WHERE UPPER(ticker) = ? OR UPPER(isin) = ? LIMIT 1",
            (clean, clean),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def list_holdings_raw(db_path: Path | None = None) -> list[dict[str, Any]]:
    conn = _get_conn(db_path)
    try:
        rows = conn.execute(
            "SELECT * FROM holdings ORDER BY invested_eur DESC"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def clear_portfolio(db_path: Path | None = None) -> None:
    conn = _get_conn(db_path)
    try:
        conn.execute("DELETE FROM holdings")
        conn.commit()
    finally:
        conn.close()
