from __future__ import annotations

import numpy as np
import pandas as pd

from rradar.engine.indicators import compute_indicators, detect_support_resistance
from rradar.engine.setups import evaluate_setup
from rradar.models import BacktestResult, BacktestTrade, EquityPoint, StrategyMode


def _format_bar_date(idx_val: object) -> str:
    if hasattr(idx_val, "strftime"):
        return idx_val.strftime("%Y-%m-%d")
    return str(idx_val)[:10]


def run_walk_forward_backtest(
    df_raw: pd.DataFrame,
    symbol: str,
    period_label: str = "3Y",
    strategy: StrategyMode = "swing",
    min_rr: float = 2.0,
    risk_pct: float = 1.0,
    max_position_pct: float = 25.0,
    fee_bps: float = 10.0,
    max_hold_bars: int | None = None,
) -> BacktestResult:
    """
    Causal bar-by-bar walk-forward backtester calibrated to selected strategy ('swing', 'position', 'longterm').
    """
    if max_hold_bars is None:
        max_hold_bars = {"swing": 25, "position": 90, "longterm": 220}.get(strategy, 25)

    lookback_bars = {"swing": 140, "position": 260, "longterm": 420}.get(strategy, 160)

    df = compute_indicators(df_raw)
    n = len(df)
    start_idx = min(65, max(25, n // 5))

    if n <= start_idx + 5:
        return BacktestResult(
            symbol=symbol,
            strategy=strategy,
            period=period_label,
            total_trades=0,
            wins=0,
            losses=0,
            win_rate_pct=0.0,
            profit_factor=0.0,
            avg_r_multiple=0.0,
            strategy_return_pct=0.0,
            buy_hold_return_pct=0.0,
            max_drawdown_pct=0.0,
        )

    fee_rate = fee_bps / 10000.0
    equity = 10000.0
    initial_equity = equity
    peak_equity = equity
    max_dd = 0.0

    first_close = float(df["Close"].iloc[start_idx])
    trades: list[BacktestTrade] = []
    equity_curve: list[EquityPoint] = []

    in_pos = False
    pos_shares = 0.0
    pos_entry = 0.0
    pos_stop = 0.0
    pos_target = 0.0
    pos_risk_per_share = 0.0
    pos_entry_idx = 0
    pos_entry_date = ""
    pos_setup = ""

    opens = df["Open"].to_numpy(dtype=float)
    highs = df["High"].to_numpy(dtype=float)
    lows = df["Low"].to_numpy(dtype=float)
    closes = df["Close"].to_numpy(dtype=float)
    rsi_arr = df["RSI14"].to_numpy(dtype=float)
    ema20_arr = df["EMA20"].to_numpy(dtype=float)
    ema50_arr = df["EMA50"].to_numpy(dtype=float)
    ema200_arr = df["EMA200"].to_numpy(dtype=float)
    atr_arr = df["ATR14"].to_numpy(dtype=float)
    rvol_arr = df["RVOL20"].to_numpy(dtype=float)
    idx_list = list(df.index)

    pending_signal: tuple[str, float, float] | None = None
    step_stride = 1 if strategy == "swing" else (2 if strategy == "position" else 3)

    for i in range(start_idx, n):
        bar_date = _format_bar_date(idx_list[i])

        # 1. Execute pending entry at today's Open
        if not in_pos and pending_signal is not None:
            sig_type, sig_stop, sig_target = pending_signal
            pending_signal = None
            fill_entry = opens[i] * (1.0 + fee_rate)
            risk_ps = fill_entry - sig_stop
            reward_ps = sig_target - fill_entry

            if risk_ps > 0 and (reward_ps / risk_ps) >= (min_rr * 0.85):
                risk_budget = equity * (risk_pct / 100.0)
                max_alloc = equity * (max_position_pct / 100.0)
                shares = min(risk_budget / risk_ps, max_alloc / fill_entry)
                if shares > 0:
                    in_pos = True
                    pos_shares = shares
                    pos_entry = fill_entry
                    pos_stop = sig_stop
                    pos_target = sig_target
                    pos_risk_per_share = risk_ps
                    pos_entry_idx = i
                    pos_entry_date = bar_date
                    pos_setup = sig_type

        # 2. Manage active position
        if in_pos:
            exit_price: float | None = None
            outcome: str | None = None

            if lows[i] <= pos_stop:
                raw_exit = min(opens[i], pos_stop)
                exit_price = raw_exit * (1.0 - fee_rate)
                outcome = "WIN" if exit_price > pos_entry * 1.001 else "LOSS"
            elif highs[i] >= pos_target:
                raw_exit = max(opens[i], pos_target)
                exit_price = raw_exit * (1.0 - fee_rate)
                outcome = "WIN"
            elif (i - pos_entry_idx) >= max_hold_bars or i == n - 1:
                exit_price = closes[i] * (1.0 - fee_rate)
                outcome = "WIN" if exit_price > pos_entry else "TIME_EXIT"
            else:
                if highs[i] >= pos_entry + 1.4 * pos_risk_per_share:
                    pos_stop = max(pos_stop, pos_entry + 0.2 * pos_risk_per_share)

            if exit_price is not None and outcome is not None:
                pnl = (exit_price - pos_entry) * pos_shares
                equity += pnl
                r_mult = (exit_price - pos_entry) / max(pos_risk_per_share, 1e-6)
                ret_pct = ((exit_price / pos_entry) - 1.0) * 100.0
                trades.append(
                    BacktestTrade(
                        entry_date=pos_entry_date,
                        exit_date=bar_date,
                        setup_type=pos_setup,
                        entry_price=round(pos_entry, 2),
                        stop_loss=round(pos_stop, 2),
                        target_price=round(pos_target, 2),
                        exit_price=round(exit_price, 2),
                        outcome="WIN"
                        if pnl > 0 and outcome == "WIN"
                        else ("LOSS" if pnl <= 0 and outcome == "LOSS" else "TIME_EXIT"),
                        r_multiple=round(r_mult, 2),
                        return_pct=round(ret_pct, 2),
                    )
                )
                in_pos = False
                pos_shares = 0.0

        mtm_equity = equity + ((closes[i] - pos_entry) * pos_shares if in_pos else 0.0)
        peak_equity = max(peak_equity, mtm_equity)
        dd = ((peak_equity - mtm_equity) / peak_equity) * 100.0 if peak_equity > 0 else 0.0
        max_dd = max(max_dd, dd)

        norm_strat = round((mtm_equity / initial_equity) * 100.0, 2)
        norm_bh = round((closes[i] / first_close) * 100.0, 2) if first_close > 0 else 100.0
        equity_curve.append(
            EquityPoint(time=bar_date, strategy=norm_strat, buy_hold=norm_bh)
        )

        # 3. Evaluate candidate entry at bar i close
        if not in_pos and i < n - 1 and (i % step_stride == 0):
            c = closes[i]
            atr = atr_arr[i]
            rsi = rsi_arr[i]
            e20 = ema20_arr[i]
            e50 = ema50_arr[i]
            e200 = ema200_arr[i] if not np.isnan(ema200_arr[i]) else e50

            if strategy == "swing":
                candidate = (
                    (c > e200 and abs(c - e20) <= 1.4 * atr and 32 <= rsi <= 58)
                    or (rsi < 40.0)
                    or (rvol_arr[i] >= 1.15 and c >= np.max(highs[max(0, i - 20) : i]) * 0.995)
                )
            elif strategy == "position":
                candidate = (
                    (abs(c - e50) <= 1.6 * atr and rsi <= 56)
                    or (abs(c - e200) <= 2.0 * atr and rsi <= 54)
                    or (rvol_arr[i] >= 1.10 and c >= np.max(highs[max(0, i - 55) : i]) * 0.992)
                )
            else:  # longterm
                hi_1y = float(np.max(highs[max(0, i - 252) : i + 1]))
                dd_1y = ((c / hi_1y) - 1.0) * 100.0 if hi_1y > 0 else 0.0
                candidate = (dd_1y <= -10.0 and rsi <= 50.0) or (c > e200 and rsi <= 52.0 and ((c / e200) - 1.0) <= 0.15)

            if candidate:
                causal_slice = df.iloc[max(0, i - lookback_bars) : i + 1]
                sup, res = detect_support_resistance(
                    causal_slice, c, atr, strategy=strategy, lookback=lookback_bars
                )
                _, ticket = evaluate_setup(
                    causal_slice,
                    supports=sup,
                    resistances=res,
                    account_size=equity,
                    risk_pct=risk_pct,
                    max_position_pct=max_position_pct,
                    min_rr=min_rr,
                    strategy=strategy,
                )
                if ticket.actionable:
                    pending_signal = (
                        ticket.setup_type,
                        ticket.stop_loss,
                        ticket.target_2,
                    )

    total_trades = len(trades)
    wins_list = [t for t in trades if t.r_multiple > 0]
    losses_list = [t for t in trades if t.r_multiple <= 0]
    win_rate = (len(wins_list) / total_trades * 100.0) if total_trades > 0 else 0.0

    gross_win = sum(t.r_multiple for t in wins_list)
    gross_loss = abs(sum(t.r_multiple for t in losses_list))
    profit_factor = (
        round(gross_win / gross_loss, 2)
        if gross_loss > 0
        else (round(gross_win, 2) if gross_win > 0 else 0.0)
    )
    avg_r = (
        round(sum(t.r_multiple for t in trades) / total_trades, 2)
        if total_trades > 0
        else 0.0
    )

    strat_ret = round(((equity / initial_equity) - 1.0) * 100.0, 2)
    bh_ret = (
        round(((closes[-1] / first_close) - 1.0) * 100.0, 2)
        if first_close > 0
        else 0.0
    )

    return BacktestResult(
        symbol=symbol,
        strategy=strategy,
        period=period_label,
        total_trades=total_trades,
        wins=len(wins_list),
        losses=len(losses_list),
        win_rate_pct=round(win_rate, 1),
        profit_factor=profit_factor,
        avg_r_multiple=avg_r,
        strategy_return_pct=strat_ret,
        buy_hold_return_pct=bh_ret,
        max_drawdown_pct=round(max_dd, 2),
        equity_curve=equity_curve,
        trades=list(reversed(trades[-25:])),
    )
