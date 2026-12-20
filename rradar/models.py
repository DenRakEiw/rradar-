from __future__ import annotations

from typing import Literal
from pydantic import BaseModel, Field

StrategyMode = Literal["swing", "position", "longterm"]
BuyZoneStatus = Literal["IN_ZONE", "APPROACHING", "LIMIT_WAIT"]
CurrencyMode = Literal["NATIVE", "EUR"]
PlanAction = Literal["HOLD", "SELL", "REBUY", "SELL_REBUY"]
PlanStepSide = Literal["SELL", "BUY", "STOP"]
WishlistIntent = Literal["NEW", "ADD", "SPEC"]
ScheduleOrderType = Literal["SELL", "BUY", "LIMIT_SELL", "LIMIT_BUY", "SPARPLAN"]


class BilingualText(BaseModel):
    en: str
    de: str


class Candle(BaseModel):
    time: str | int
    open: float
    high: float
    low: float
    close: float
    volume: float
    ema20: float | None = None
    ema50: float | None = None
    ema200: float | None = None
    rsi14: float | None = None
    atr14: float | None = None


class PriceZone(BaseModel):
    price: float
    zone_low: float
    zone_high: float
    origin_time: str | int | None = None
    last_touch_time: str | int | None = None
    touches: int = 1
    strength: int = 1
    strength_score: int = Field(default=50, ge=0, le=100)
    tier: Literal["FORTRESS", "STRONG", "MODERATE"] = "MODERATE"
    distance_pct: float = 0.0
    is_polarity_flip: bool = False
    is_high_volume_node: bool = False
    ema200_confluence: bool = False
    tags: list[BilingualText] = Field(default_factory=list)
    kind: Literal["support", "resistance"]


class FibLevel(BaseModel):
    ratio: float
    label: str
    price: float
    is_golden_pocket: bool = False


class AutoFibonacci(BaseModel):
    direction: Literal["UP_IMPULSE", "DOWN_IMPULSE"]
    swing_low: float
    swing_high: float
    swing_low_time: str | int
    swing_high_time: str | int
    levels: list[FibLevel] = Field(default_factory=list)


class LinePoint(BaseModel):
    time: str | int
    value: float


class TrendChannel(BaseModel):
    direction: Literal["UPTREND", "DOWNTREND", "SIDEWAYS"]
    slope_pct_per_month: float
    r_squared: float
    channel_position_pct: float
    summary: BilingualText
    center_line: list[LinePoint] = Field(default_factory=list)
    upper_line: list[LinePoint] = Field(default_factory=list)
    lower_line: list[LinePoint] = Field(default_factory=list)


class PlanStep(BaseModel):
    id: int | None = None
    step_order: int = 1
    side: PlanStepSide = "SELL"
    shares: float
    target_price_eur: float
    display_target_price: float = 0.0
    order_placed: bool = False
    note: str = ""
    distance_pct: float = 0.0
    triggered: bool = False
    near_trigger: bool = False
    est_value_eur: float = 0.0
    est_pnl_eur: float = 0.0


class HoldingSnapshot(BaseModel):
    isin: str
    ticker: str
    display_symbol: str = ""
    name: str
    asset_class: str = "STOCK"
    asset_type: Literal["STOCK", "ETF", "COMMODITY"] = "STOCK"
    shares: float
    buy_in_eur: float
    invested_eur: float
    current_price_eur: float = 0.0
    prev_close_eur: float = 0.0
    market_value_eur: float = 0.0
    day_change_eur: float = 0.0
    day_change_pct: float = 0.0
    pnl_eur: float = 0.0
    pnl_pct: float = 0.0
    realized_pnl_eur: float = 0.0
    weight_pct: float = 0.0
    dividends_eur: float = 0.0
    quote_currency: str = "EUR"
    sector: BilingualText = Field(
        default_factory=lambda: BilingualText(en="Other Equities", de="Sonstige Aktien")
    )
    region: BilingualText = Field(
        default_factory=lambda: BilingualText(en="Global", de="Global")
    )
    signal_badge: str = "HOLD"
    plan_action: PlanAction = "HOLD"
    plan_notes: str = ""
    plan_steps: list[PlanStep] = Field(default_factory=list)


class WishlistItem(BaseModel):
    symbol: str
    display_symbol: str = ""
    name: str
    intent: WishlistIntent = "NEW"
    theme: str = ""
    target_budget_eur: float = 0.0
    current_price_eur: float = 0.0
    day_change_pct: float = 0.0
    zone1_low_eur: float = 0.0
    zone1_high_eur: float = 0.0
    limit1_eur: float = 0.0
    zone2_low_eur: float = 0.0
    zone2_high_eur: float = 0.0
    limit2_eur: float = 0.0
    stop_loss_eur: float = 0.0
    target_sell_eur: float = 0.0
    distance_to_z1_pct: float = 0.0
    distance_to_limit1_pct: float = 0.0
    z1_status: Literal["IN_ZONE", "NEAR", "WAIT"] = "WAIT"
    est_shares_z1: float = 0.0
    rr_est: float = 0.0
    owned_shares: float = 0.0
    owned_value_eur: float = 0.0
    owned_buy_in_eur: float = 0.0
    notes: str = ""


class ScheduleItem(BaseModel):
    id: int
    exec_date: str
    time_window: str = ""
    wave: str = ""
    order_type: ScheduleOrderType = "SELL"
    symbol: str
    display_symbol: str = ""
    name: str = ""
    shares: float = 0.0
    target_price_eur: float = 0.0
    stop_loss_eur: float = 0.0
    budget_eur: float = 0.0
    current_price_eur: float = 0.0
    distance_pct: float = 0.0
    est_total_eur: float = 0.0
    status: Literal["PENDING", "ORDER_ACTIVE", "DONE"] = "PENDING"
    notes: str = ""
    sort_order: int = 0


class AllocationSlice(BaseModel):
    key: str
    label: BilingualText
    value_eur: float
    weight_pct: float
    pnl_eur: float = 0.0
    pnl_pct: float = 0.0
    day_change_eur: float = 0.0
    count: int = 1
    color: str = "#3b82f6"


class BuyZone(BaseModel):
    zone_id: str  # e.g. "ZONE_1", "ZONE_2", "MARKET"
    rank: int
    label: BilingualText
    status: BuyZoneStatus
    zone_low: float
    zone_high: float
    entry_price: float
    origin_time: str | int | None = None
    distance_pct: float
    stop_loss: float
    target_1: float
    target_2: float
    rr_ratio: float
    rr_target_1: float
    breakeven_winrate_pct: float
    quality_score: int = Field(ge=0, le=100)
    support_tier: Literal["FORTRESS", "STRONG", "MODERATE", "DYNAMIC_EMA"] = "STRONG"
    shares: int = 0
    position_value: float = 0.0
    position_pct: float = 0.0
    risk_amount: float = 0.0
    reward_amount: float = 0.0
    confluence_tags: list[BilingualText] = Field(default_factory=list)
    rationale: BilingualText


SetupKind = Literal[
    "TREND_PULLBACK",
    "SUPPORT_REVERSAL",
    "VOLUME_BREAKOUT",
    "DEEP_VALUE_DIP",
    "STAGE2_BASE_BREAKOUT",
    "ACCUMULATION_ZONE",
    "BUY_ZONE_WATCH",
    "WAIT_NO_EDGE",
]


class TradeTicket(BaseModel):
    strategy: StrategyMode = "swing"
    holding_horizon: BilingualText = Field(
        default_factory=lambda: BilingualText(en="Days to 6 Weeks", de="Tage bis 6 Wochen")
    )
    setup_type: SetupKind
    actionable: bool
    score: int = Field(ge=0, le=100)
    entry: float
    tranche_2_entry: float | None = None
    stop_loss: float
    target_1: float
    target_2: float
    rr_ratio: float
    rr_target_1: float
    breakeven_winrate_pct: float
    optimal_pullback_entry: float
    shares: int
    position_value: float
    position_pct: float
    risk_amount: float
    reward_amount: float
    atr: float
    atr_pct: float
    summary: BilingualText
    reasons: list[BilingualText] = Field(default_factory=list)


class GuardrailItem(BaseModel):
    level: Literal["ok", "info", "warn", "block"]
    code: str
    title: BilingualText
    detail: BilingualText


class NewsHeadline(BaseModel):
    title: str
    publisher: str = ""
    link: str = ""
    published_at: str = ""


class TickerAnalysis(BaseModel):
    symbol: str
    display_symbol: str = ""
    name: str
    currency: str
    native_currency: str = "USD"
    fx_rate_applied: float = 1.0
    exchange: str
    timeframe: str
    strategy: StrategyMode = "swing"
    last_price: float
    change_pct: float
    drawdown_52w_pct: float = 0.0
    rsi14: float
    rvol: float
    ema20: float | None = None
    ema50: float | None = None
    ema200: float | None = None
    trend_regime: Literal["BULLISH", "NEUTRAL", "BEARISH"]
    ticket: TradeTicket
    buy_zones: list[BuyZone] = Field(default_factory=list)
    supports: list[PriceZone] = Field(default_factory=list)
    resistances: list[PriceZone] = Field(default_factory=list)
    fibonacci: AutoFibonacci | None = None
    trend_channel: TrendChannel | None = None
    holding: HoldingSnapshot | None = None
    guardrails: list[GuardrailItem] = Field(default_factory=list)
    earnings_date: str | None = None
    days_to_earnings: int | None = None
    headlines: list[NewsHeadline] = Field(default_factory=list)
    candles: list[Candle] = Field(default_factory=list)


class ScanRow(BaseModel):
    symbol: str
    display_symbol: str = ""
    name: str
    currency: str
    native_currency: str = "USD"
    fx_rate_applied: float = 1.0
    strategy: StrategyMode = "swing"
    last_price: float
    change_pct: float
    drawdown_52w_pct: float = 0.0
    rsi14: float
    rvol: float
    trend_regime: Literal["BULLISH", "NEUTRAL", "BEARISH"]
    setup_type: SetupKind
    actionable: bool
    score: int
    entry: float
    stop_loss: float
    target_2: float
    rr_ratio: float
    optimal_pullback_entry: float
    best_zone_low: float | None = None
    best_zone_high: float | None = None
    best_zone_entry: float | None = None
    best_zone_rr: float | None = None
    best_zone_distance_pct: float | None = None
    best_zone_status: BuyZoneStatus | None = None
    best_zone_score: int | None = None
    nearest_support: float | None = None
    nearest_support_score: int | None = None
    nearest_resistance: float | None = None
    nearest_resistance_score: int | None = None
    shares: int
    risk_amount: float
    reward_amount: float
    has_warning: bool
    summary: BilingualText


class BacktestTrade(BaseModel):
    entry_date: str
    exit_date: str
    setup_type: str
    entry_price: float
    stop_loss: float
    target_price: float
    exit_price: float
    outcome: Literal["WIN", "LOSS", "TIME_EXIT"]
    r_multiple: float
    return_pct: float


class EquityPoint(BaseModel):
    time: str
    strategy: float
    buy_hold: float


class BacktestResult(BaseModel):
    symbol: str
    strategy: StrategyMode = "swing"
    period: str
    total_trades: int
    wins: int
    losses: int
    win_rate_pct: float
    profit_factor: float
    avg_r_multiple: float
    strategy_return_pct: float
    buy_hold_return_pct: float
    max_drawdown_pct: float
    equity_curve: list[EquityPoint] = Field(default_factory=list)
    trades: list[BacktestTrade] = Field(default_factory=list)


class AICheckResult(BaseModel):
    provider: str
    verdict: Literal["GO", "LIMIT_ORDER", "CAUTION", "AVOID"]
    recommended_zone: str = "ZONE_1"
    headline: BilingualText
    zone_evaluation: BilingualText | None = None
    bull_points: list[BilingualText] = Field(default_factory=list)
    risk_points: list[BilingualText] = Field(default_factory=list)


class PaperOrderRequest(BaseModel):
    symbol: str
    qty: int = Field(gt=0)
    limit_price: float = Field(gt=0)
    stop_loss: float = Field(gt=0)
    take_profit: float = Field(gt=0)
