/* rradar v0.6 Frontend — Full Depot Command Center (PP & Ghostfolio Inspired) + Chart/CRV Radar + MCP */

const I18N = {
  en: {
    navRadar: "Chart & CRV Radar",
    navDepot: "Portfolio Overview",
    navWishlist: "Wishlist",
    openFullDepotBtn: "Full Depot Dashboard",
    depotHeroTitle: "Portfolio & Wealth Command Center",
    depotHeroSub: "100% local SQLite database (gitignored) · Live EUR quotes · FIFO Buy-In, Allocation & Tax Simulator",
    btnAddEditPos: "Position / Cash",
    btnExportCsv: "PP-CSV Export",
    btnRefreshQuotes: "Refresh",
    btnSavePos: "Save Position",
    lblCashReserve: "Broker Cash Reserve (€)",
    btnSaveCash: "Save Cash",
    kpiWealth: "Total Wealth",
    kpiInvested: "Invested Capital",
    kpiTotalPnl: "Total Change",
    kpiDayPnl: "Day Change (Today)",
    kpiTaxPot: "Stock Loss Pot (DE)",
    kpiStructure: "Cluster & Structure",
    pieCardTitle: "Allocation Pie Chart",
    piePositions: "Positions",
    pieClasses: "Classes",
    pieSectors: "Sectors",
    pieRegions: "Regions",
    curveCardTitle: "Historical Performance vs. Benchmark",
    heatmapCardTitle: "Holdings Heatmap (Area = €)",
    hmToday: "Day %",
    hmTotal: "Total %",
    simTitle: "Tax & Sell Simulator:",
    simSelectLosses: "Select Red Stocks",
    simSelectMinis: "Select Minis (< 1,500 €)",
    simClear: "× Reset",
    simEmptyHint: "Tick checkboxes in the table below to simulate freed cash & German Abgeltungsteuer (26.375%).",
    fltAll: "All",
    fltPlanned: "Planned Orders",
    fltStocks: "Stocks",
    fltEtfGold: "ETFs & Gold",
    fltWinners: "Winners (+)",
    fltLosses: "Loss-Harvest (-)",
    fltMinis: "Minis (< 1,500 €)",
    pfColDay: "Day Change",
    pfColDiv: "Dividends",
    pfColPlan: "Strategy & Steps (Targets)",
    pfColActions: "Signal & Actions",
    subtitle: "Buy-Zone, CRV & Chart Radar",
    stratSwing: "Swing (Short)",
    stratPosition: "Position (Medium)",
    stratLongterm: "Investor (Long-Term)",
    ccyNative: "Native",
    watchlistRadar: "Buy-Zone Radar",
    scanNow: "Scan",
    presetLabel: "Preset Universe (17 Themes & Indices)",
    customTickersLabel: "Tickers (e.g. ^NDX, NVDA, BYD, UBTECH)",
    loadingScan: "Scanning potential buy zones...",
    srZones: "Zone Boxes",
    crvBoxToggle: "CRV Box",
    sellZoneWord: "SELL ZONE",
    buyZoneWord: "BUY ZONE",
    supZoneWord: "SUPPORT ZONE",
    trendToggle: "Trend",
    measureBtn: "Measure %",
    tabPortfolio: "Portfolio Quick-List",
    tabRiskAi: "AI Buy-Zone Check (OpenRouter)",
    tabSRMatrix: "Support & Resistance Matrix",
    tabBacktest: "Walk-Forward Backtest",
    tabMcp: "MCP Server",
    tabNews: "News",
    importCsvBtn: "Import TR / PP CSV",
    scanPfBtn: "Send Top Holdings to Radar",
    pfColAsset: "Security",
    pfColShares: "Shares",
    pfColBuyIn: "Buy-In (€)",
    pfColPrice: "Price (€)",
    pfColValue: "Value & Weight",
    pfColPnl: "Total Change",
    pfColWeight: "Weight",
    pfColStatus: "Tax / Risk Tag",
    mcpServerTitle: "rradar MCP Server (Claude / Antigravity / Cursor)",
    copyMcpBtn: "Copy JSON Config",
    mcpDesc: "Connect any MCP-compatible AI agent via HTTP (POST /mcp) or Stdio (python -m rradar.mcp_server):",
    mcpPlayTitle: "Live MCP Tool Playground",
    runMcpBtn: "Execute MCP Tool",
    lblOrModel: "Model (Gemini / Anthropic / OpenAI)",
    lblOrKey: "OpenRouter API Key (Browser-Only)",
    lblOrKeyEnv: "OpenRouter API Key (.env active ✓)",
    srSupportsTitle: "Key Support Zones (Institutional Demand)",
    srResistancesTitle: "Key Resistance Zones (Overhead Supply)",
    noSupports: "Price at multi-year lows — no historical support below.",
    noResistances: "Blue-sky breakout (52W/All-Time High) — no overhead resistance.",
    zoneBand: "Zone",
    setupReasonsTitle: "Buy-Zone & Setup Rationale",
    guardrailsTitle: "Execution & Event Guardrails",
    aiCopilotTitle: "AI Buy-Zone Analyst (OpenRouter)",
    runAiBtn: "Analyze Buy Zones",
    aiPlaceholder: "Paste an OpenRouter key (or use Zero-Key Rule Mode), choose Gemini / Claude / GPT, and click \"Analyze Buy Zones\".",
    btHorizon: "Horizon:",
    runBacktestBtn: "Run Strategy Backtest",
    thEntry: "Entry",
    thExit: "Exit",
    thResult: "Result",
    ticketTitle: "Potential Buy Zones & CRV",
    clickZoneHint: "Select Potential Buy Zone (updates Chart & CRV):",
    rrRatioLabel: "Zone CRV / R:R",
    winrateNeeded: "Breakeven Win-Rate",
    lblTarget2: "Target 2 (Main)",
    lblTarget1: "Target 1 (Partial)",
    lblEntry: "Zone Limit Entry",
    lblZoneRange: "Buy Zone Band",
    lblStop: "Zone Stop-Loss",
    riskParamsTitle: "Local Risk Parameters (Browser Only)",
    lblAccount: "Account Size",
    lblRiskPct: "Max Risk / Trade (%)",
    lblMaxPosPct: "Max Position Cap (%)",
    lblMinRR: "Min CRV (R:R) Filter",
    lblShares: "Suggested Shares",
    lblCapital: "Position Value",
    lblMaxLoss: "Max Loss at Stop",
    lblTargetGain: "Reward at Target 2",
    btnPaperOrder: "Send Zone Bracket Order to Alpaca Paper",
    disclaimer: "Open-source tool (AS IS) — no financial/tax advice, zero liability for calculation errors or losses. Unaffiliated with mentioned brokers.",
    lineTarget2: "TARGET 2",
    lineTarget1: "TARGET 1",
    lineZoneEntry: "BUY ZONE ENTRY",
    lineZoneLow: "BUY ZONE LOW",
    lineStop: "STOP-LOSS",
    lineBuyIn: "MY BUY-IN",
    btTrades: "Trades",
    btWinRate: "Win Rate",
    btPF: "Profit Factor",
    btStrat: "Strategy",
    btBH: "Buy & Hold",
    btDD: "Max DD",
    noNews: "No recent headlines found for this symbol.",
    bullPoints: "Buy-Zone Strengths",
    riskPoints: "Key Risks & Guardrails",
    supShort: "Sup",
    resShort: "Res",
    inZoneBadge: "LIVE IN ZONE",
    nearZoneBadge: "NEAR ZONE",
    limitZoneBadge: "LIMIT ZONE",
    barsWord: "bars",
    navPlan: "Order & Time Plan",
    navNews: "Depot News",
    kpiDividends: "Dividends Received",
    btnWishlistJump: "Buy-Wishlist",
    fltNearTarget: "⚡ Near Target",
    wishTitle: "🎯 Buy-Wishlist & Rebuy Target Zones",
    wishSub: "Target entry zones (EUR) for new positions, 90% Core top-ups & 10% speculative setups with Stop-Loss & Sell zones.",
    wishFltNew: "🚀 New Entries",
    wishFltAdd: "➕ Core Top-Ups",
    wishFltSpec: "🎲 10% Spec Slots",
    wishFltActive: "🟢 In / Near Zone",
    wishOptNew: "🚀 New Entry (90% Core)",
    wishOptAdd: "➕ Top-Up (Existing)",
    wishOptSpec: "🎲 10% Spec Slot (SL/TP)",
    wishToRadarBtn: "Scan Wishlist in Radar",
    wishAddBtn: "+ Add with Auto-Zones",
    wishColAsset: "Candidate & Sleeve",
    wishColBudget: "Target Budget",
    wishColZone1: "Buy Zone 1 & Limit 1 (€)",
    wishColZone2: "Deep Buy Zone 2 (€)",
    wishColRisk: "Stop-Loss & Sell Target (€)",
    wishColNotes: "Comment / Execution Plan",
    planHeroTitle: "Chronological Order & Restructuring Plan",
    planHeroSub: "Step-by-step execution timeline by Date, Exchange Window & Wave · 90% Core Plan + 10% Spec Sleeve + Monthly Savings",
    planFltOpen: "⏳ Open / To Do",
    planFltActive: "📌 Limit Active in Broker",
    planFltSells: "🔴 Sells & Exits",
    planFltBuys: "🟢 Buys & Rebuys",
    planFltDone: "✓ Completed",
    planAddBtn: "+ Add to Schedule",
    planColStatus: "Status",
    planColDate: "Date & Window",
    planColWave: "Wave / Block",
    planColType: "Order Type",
    planColOrder: "Shares × Target (€)",
    planColLive: "Live Price & Dist.",
    newsHeroTitle: "Depot News, Earnings Radar & MCP Report",
    newsHeroSub: "Live multi-source feed via Google News RSS (DE/EN) + Yahoo Finance + Earnings Calendar · MCP Agent ready",
    nscopeTop: "Top 15 Depot",
    nscopePlanned: "Active Waves",
    nscopeWishlist: "Buy-Wishlist",
    nscopeAll: "All (Top 25)",
    btnShowMcpReport: "📋 View MCP Agent Report",
    navAgent: "Radar-Agent",
    agentHeroTitle: "🤖 Radar-Agent — Zone Guardian & Opportunity Scanner",
    agentHeroSub: "Monitors your Depot & Wishlist target zones (solves TR's 100% cash-block!) and discovers fresh High-CRV market setups",
    btnStartAgent: "Start Agent Scan",
  },
  de: {
    navRadar: "Chart & CRV Radar",
    navDepot: "Depotübersicht",
    navWishlist: "Wishlist",
    openFullDepotBtn: "Vollbild-Depot öffnen",
    depotHeroTitle: "Depot- & Vermögensübersicht",
    depotHeroSub: "100 % lokale SQLite-Datenbank (.gitignore) · Live-EUR-Kurse · FIFO-Einstandskurs, Allokation & Steuer-Simulator",
    btnAddEditPos: "Position / Cash",
    btnExportCsv: "PP-CSV Export",
    btnRefreshQuotes: "Aktualisieren",
    btnSavePos: "Position speichern",
    lblCashReserve: "Cash-Bestand / Verrechnungskonto (€)",
    btnSaveCash: "Cash speichern",
    kpiWealth: "Gesamtvermögen",
    kpiInvested: "Einstandswert",
    kpiTotalPnl: "Veränderung Gesamt",
    kpiDayPnl: "Veränderung Tag (Heute)",
    kpiTaxPot: "Verlusttopf-Potenzial",
    kpiStructure: "Klumpen & Struktur",
    pieCardTitle: "Allokation (Kuchendiagramm)",
    piePositions: "Positionen",
    pieClasses: "Klassen",
    pieSectors: "Sektoren",
    pieRegions: "Regionen",
    curveCardTitle: "Wertentwicklung vs. Benchmark",
    heatmapCardTitle: "Bestands-Heatmap (Fläche = €)",
    hmToday: "Tag %",
    hmTotal: "Gesamt %",
    simTitle: "Umbau- & Steuer-Simulator:",
    simSelectLosses: "Verlust-Aktien wählen",
    simSelectMinis: "Minis (< 1.500 €) wählen",
    simClear: "× Zurücksetzen",
    simEmptyHint: "Hake unten Positionen an, um freiwerdendes Cash & Abgeltungsteuer (26,375 %) für deinen Umbau zu simulieren.",
    fltAll: "Alle",
    fltPlanned: "Aktive Pläne / Marken",
    fltStocks: "Aktien",
    fltEtfGold: "ETFs & Gold",
    fltWinners: "Gewinner (+)",
    fltLosses: "Verlust-Ernte (-)",
    fltMinis: "Minis (< 1.500 €)",
    pfColDay: "Veränd. Tag",
    pfColDiv: "Dividenden",
    pfColPlan: "Strategie & Marken (Steps)",
    pfColActions: "Signal & Aktion",
    subtitle: "Kaufzonen-, CRV- & Chart-Radar",
    stratSwing: "Swing (Kurzfristig)",
    stratPosition: "Position (Mittelfristig)",
    stratLongterm: "Investor (Langfristig)",
    ccyNative: "Orig.",
    watchlistRadar: "Kaufzonen-Radar",
    scanNow: "Scannen",
    presetLabel: "Preset-Auswahl (17 Themen & Indizes)",
    customTickersLabel: "Ticker (z. B. NASDAQ, NVDA, BYD, UBTECH)",
    loadingScan: "Scanne potentielle Kaufzonen...",
    srZones: "Zonen-Boxen",
    crvBoxToggle: "CRV-Box",
    sellZoneWord: "VERKAUFSZONE",
    buyZoneWord: "KAUFZONE",
    supZoneWord: "SUPPORT-ZONE",
    trendToggle: "Trendkanal",
    measureBtn: "Messen %",
    tabPortfolio: "Depot-Schnellliste",
    tabRiskAi: "AI-Kaufzonen-Check (OpenRouter)",
    tabSRMatrix: "Starke Unterstützungen & Widerstände",
    tabBacktest: "Walk-Forward-Backtest",
    tabMcp: "MCP-Server",
    tabNews: "News",
    importCsvBtn: "TR / PP CSV importieren",
    scanPfBtn: "Top-Depotwerte in Radar laden",
    pfColAsset: "Wertpapier",
    pfColShares: "Stück",
    pfColBuyIn: "Einstandskurs",
    pfColPrice: "Kurs (€)",
    pfColValue: "Wert & Gewicht",
    pfColPnl: "Veränd. Gesamt",
    pfColWeight: "Gewicht",
    pfColStatus: "Steuer / Risiko",
    mcpServerTitle: "rradar MCP-Server (Claude / Antigravity / Cursor)",
    copyMcpBtn: "JSON-Config kopieren",
    mcpDesc: "Jeden MCP-fähigen KI-Agenten per HTTP (POST /mcp) oder Stdio (python -m rradar.mcp_server) verbinden:",
    mcpPlayTitle: "Live MCP-Tool-Playground",
    runMcpBtn: "MCP-Tool ausführen",
    lblOrModel: "Modell-Auswahl (Gemini / Anthropic / OpenAI)",
    lblOrKey: "OpenRouter API-Key (nur lokal im Browser)",
    lblOrKeyEnv: "OpenRouter API-Key (.env aktiv ✓)",
    srSupportsTitle: "Starke Unterstützungen (Kaufzonen)",
    srResistancesTitle: "Starke Widerstände (Verkaufszonen)",
    noSupports: "Mehrjahrestief — keine historische Unterstützung darunter.",
    noResistances: "Freier Ausbruch (52W-/Allzeithoch) — kein Widerstand darüber.",
    zoneBand: "Zone",
    setupReasonsTitle: "Kaufzonen- & Setup-Begründung",
    guardrailsTitle: "Ausführungs- & Event-Guardrails",
    aiCopilotTitle: "AI-Kaufzonen-Analyst (OpenRouter)",
    runAiBtn: "Kaufzonen prüfen",
    aiPlaceholder: "OpenRouter-Key eintragen (oder Zero-Key-Regelmodus nutzen), Gemini / Claude / GPT wählen und auf \"Kaufzonen prüfen\" klicken.",
    btHorizon: "Zeitraum:",
    runBacktestBtn: "Strategie-Backtest starten",
    thEntry: "Einstieg",
    thExit: "Ausstieg",
    thResult: "Ergebnis",
    ticketTitle: "Potentielle Kaufzonen & CRV",
    clickZoneHint: "Kaufzone auswählen (aktualisiert Chart & CRV):",
    rrRatioLabel: "Zonen-CRV (R:R)",
    winrateNeeded: "Nötige Trefferquote",
    lblTarget2: "Kursziel 2 (Hauptziel)",
    lblTarget1: "Kursziel 1 (Teilgewinn)",
    lblEntry: "Limit-Einstieg in Zone",
    lblZoneRange: "Kaufzonen-Spanne",
    lblStop: "Zonen-Stop-Loss",
    riskParamsTitle: "Lokale Risiko-Parameter (nur im Browser)",
    lblAccount: "Kontogröße",
    lblRiskPct: "Max. Risiko / Trade (%)",
    lblMaxPosPct: "Max. Positionsgröße (%)",
    lblMinRR: "Mindest-CRV-Filter",
    lblShares: "Empfohlene Stückzahl",
    lblCapital: "Positionswert",
    lblMaxLoss: "Max. Verlust am Stop",
    lblTargetGain: "Gewinn bei Ziel 2",
    btnPaperOrder: "Zonen-Bracket-Order an Alpaca Paper senden",
    disclaimer: "Open-Source-Tool (ohne Gewähr) — keine Anlage-/Steuerberatung, keine Haftung für Kurs-/Rechenfehler oder Verluste. Unabhängig von genannten Brokern.",
    lineTarget2: "ZIEL 2",
    lineTarget1: "ZIEL 1",
    lineZoneEntry: "KAUFZONE LIMIT",
    lineZoneLow: "KAUFZONE UNTEN",
    lineStop: "STOP-LOSS",
    lineBuyIn: "MEIN BUY-IN",
    btTrades: "Trades",
    btWinRate: "Trefferquote",
    btPF: "Profit-Faktor",
    btStrat: "Strategie",
    btBH: "Buy & Hold",
    btDD: "Max. Drawdown",
    noNews: "Keine aktuellen Schlagzeilen für dieses Symbol gefunden.",
    bullPoints: "Stärken der Kaufzone",
    riskPoints: "Risiken & Guardrails",
    supShort: "Unt.",
    resShort: "Wid.",
    inZoneBadge: "JETZT IN ZONE",
    nearZoneBadge: "FAST ERREICHT",
    limitZoneBadge: "LIMIT-ZONE",
    barsWord: "Kerzen",
    navPlan: "Order- & Zeitplan",
    navNews: "Depot-News",
    kpiDividends: "Erhaltene Dividenden",
    btnWishlistJump: "Kauf-Wishlist",
    fltNearTarget: "⚡ Nahe Zielzone",
    wishTitle: "🎯 Kauf-Wishlist & Nachkauf-Zielzonen",
    wishSub: "Ziel-Kaufzonen (EUR) für Neu-Einstiege, 90%-Core-Nachkäufe & 10%-Zocker-Slots mit Stop-Loss & Verkaufsziel.",
    wishFltNew: "🚀 Neu-Einstieg",
    wishFltAdd: "➕ Nachkauf (Bestand)",
    wishFltSpec: "🎲 10% Zocker-Slot",
    wishFltActive: "🟢 In / Nahe Kaufzone",
    wishOptNew: "🚀 Neu-Einstieg (90% Core)",
    wishOptAdd: "➕ Nachkauf (Bestand)",
    wishOptSpec: "🎲 10% Zocker-Slot (SL/TP)",
    wishToRadarBtn: "Wishlist im Chart-Radar scannen",
    wishAddBtn: "+ Mit Auto-Kaufzonen anlegen",
    wishColAsset: "Kandidat & Topf",
    wishColBudget: "Ziel-Budget",
    wishColZone1: "Kaufzone 1 & Limit 1 (€)",
    wishColZone2: "Tiefe Kaufzone 2 (€)",
    wishColRisk: "Stop-Loss & Zielzone (€)",
    wishColNotes: "Kommentar / Strategie",
    planHeroTitle: "Order- & Ausführungs-Fahrplan (Datum & Wellen)",
    planHeroSub: "Chronologischer Umbau- & Limit-Plan · 90 % Struktur-Depot + 10 % Zocker-Sleeve + 500–1.000 € monatliche Sparrate",
    planFltOpen: "⏳ Offen / Zu erledigen",
    planFltActive: "📌 Limit in TR aktiv",
    planFltSells: "🔴 Verkäufe",
    planFltBuys: "🟢 Käufe & Nachkäufe",
    planFltDone: "✓ Erledigt",
    planAddBtn: "+ In Plan eintragen",
    planColStatus: "Status",
    planColDate: "Datum & Börsenfenster",
    planColWave: "Welle / Block",
    planColType: "Order-Typ",
    planColOrder: "Stück × Zielkurs (€)",
    planColLive: "Live-Kurs & Abstand",
    newsHeroTitle: "Depot-News, Earnings-Radar & MCP-Bericht",
    newsHeroSub: "Live-Scraping über Google News RSS (DE/EN) + Yahoo Finance + Earnings-Kalender · Direkt per MCP für KI-Agenten abrufbar",
    nscopeTop: "Top 15 Depot",
    nscopePlanned: "Aktive Wellen / Marken",
    nscopeWishlist: "Kauf-Wishlist",
    nscopeAll: "Alle (Top 25)",
    btnShowMcpReport: "📋 MCP-Agenten-Bericht anzeigen",
    navAgent: "Radar-Agent",
    agentHeroTitle: "🤖 Radar-Agent — Zielzonen-Wächter & Chancen-Scanner",
    agentHeroSub: "Überwacht alle Depot- & Wishlist-Marken (löst das TR-Cash-Block-Problem!) und entdeckt neue High-CRV-Chancen am Markt",
    btnStartAgent: "Agent jetzt starten",
  },
};

const state = {
  theme: localStorage.getItem("rradar_theme") || "microduck",
  view: localStorage.getItem("rradar_view") || "radar",
  lang: localStorage.getItem("rradar_lang") || "de",
  strategy: localStorage.getItem("rradar_strategy") || "swing",
  timeframe: localStorage.getItem("rradar_tf") || "1d",
  currencyMode: localStorage.getItem("rradar_ccy") || "EUR",
  activePresetKey: localStorage.getItem("rradar_preset") || "robotics_ai",
  presets: {},
  portfolio: null,
  portfolioHistory: null,
  pieMode: "by_position",
  curvePeriod: "1y",
  curveBenchmark: "SPPW.DE",
  curveUnit: "pct",
  heatmapMode: "day",
  depotFilter: "ALL",
  depotSearch: "",
  depotSortCol: "market_value_eur",
  depotSortAsc: false,
  simSelectedIsins: new Set(),
  expandedPlanIsin: null,
  draftPlan: null,
  wishlistFilter: "ALL",
  scheduleFilter: "ALL",
  scheduleSearch: "",
  depotNewsData: null,
  newsScope: "top",
  newsLang: "both",
  newsTag: "ALL",
  newsSymbolFilter: "",
  newsSearch: "",
  returnView: null,
  agentData: null,
  agentUniverse: "all_leaders",
  agentThresholdPct: 4.5,
  agentAutoMinutes: parseInt(localStorage.getItem("rradar_agent_auto_min") || "0", 10),
  agentTimerId: null,
  notifiedAlertKeys: new Set(),
  orModels: [],
  mcpInfo: null,
  orEnvEnabled: false,
  orKey: localStorage.getItem("rradar_or_key") || "",
  orModel: localStorage.getItem("rradar_or_model") || "google/gemini-3.1-pro-preview",
  selectedSymbol: null,
  selectedZoneId: "ZONE_1",
  scanRows: [],
  activeAnalysis: null,
  activeAiResult: null,
  activeBacktest: null,
  measureMode: false,
  rulerAnchor: null,
  rulerLocked: false,
  accountSize: parseFloat(localStorage.getItem("rradar_account") || "10000"),
  riskPct: parseFloat(localStorage.getItem("rradar_risk_pct") || "1.0"),
  maxPosPct: parseFloat(localStorage.getItem("rradar_max_pos_pct") || "20"),
  minRR: parseFloat(localStorage.getItem("rradar_min_rr") || "2.0"),
};

let mainChart = null;
let candleSeries = null;
let volumeSeries = null;
let ema20Series = null;
let ema50Series = null;
let ema200Series = null;
let trendCenterSeries = null;
let trendUpperSeries = null;
let trendLowerSeries = null;
let priceLines = [];

let btChart = null;
let btStratSeries = null;
let btBhSeries = null;

let depotCurveChartObj = null;
let depotPfLineSeries = null;
let depotBenchLineSeries = null;

function t(key) {
  return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
}

function bi(obj) {
  if (!obj) return "";
  if (typeof obj === "string") return obj;
  return obj[state.lang] || obj.en || "";
}

function fmtEur(v, withSign = false) {
  if (v === null || v === undefined || Number.isNaN(v)) return "--";
  const num = Number(v);
  const sign = withSign && num > 0 ? "+" : "";
  const loc = state.lang === "de" ? "de-DE" : "en-US";
  return `${sign}${num.toLocaleString(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 })} €`;
}

function fmtPct(v, withSign = true) {
  if (v === null || v === undefined || Number.isNaN(v)) return "--";
  const num = Number(v);
  const sign = withSign && num > 0 ? "+" : "";
  return `${sign}${num.toFixed(2)}%`;
}

function fmtPrice(v, cur = "") {
  if (v === null || v === undefined || Number.isNaN(v)) return "--";
  const decimals = Math.abs(v) < 10 ? 3 : 2;
  const sym = cur === "EUR" ? "€" : cur;
  return `${Number(v).toFixed(decimals)}${sym ? " " + sym : ""}`;
}

function tierLabel(tier) {
  if (state.lang === "de") {
    return { FORTRESS: "FESTUNG", STRONG: "STARK", MODERATE: "MODERAT", DYNAMIC_EMA: "EMA-TREND" }[tier] || tier;
  }
  return tier;
}

function badgeLabel(badge) {
  if (state.lang === "de") {
    return {
      CLUSTER_RISK: "KLUMPEN >12%",
      LOSS_HARVEST: "VERLUST-ERNTE",
      CLEANUP_0: "+/-0 CLEANUP",
      WINNER: "TOP-GEWINNER",
      HOLD: "CORE / HALTEN",
      UNQUOTED: "UNNOTIERT",
    }[badge] || badge;
  }
  return badge;
}

function statusBadgeText(status, distPct) {
  const d = distPct !== null && distPct !== undefined ? ` (${distPct >= 0 ? "+" : ""}${distPct.toFixed(1)}%)` : "";
  if (status === "IN_ZONE") return t("inZoneBadge");
  if (status === "APPROACHING") return `${t("nearZoneBadge")}${d}`;
  return `${t("limitZoneBadge")}${d}`;
}

function extractWaveTag(text) {
  const s = String(text || "");
  const m = s.match(/\b(Welle\s*[A-E]|Wave\s*[A-E]|Core\s*90%|10%\s*Zocker)\b/i);
  if (!m) return null;
  const lbl = m[1].replace(/\s+/g, " ").trim();
  const up = lbl.toUpperCase();
  let cls = "wave-CORE";
  if (up.includes("WELLE A") || up.includes("WAVE A")) cls = "wave-A";
  else if (up.includes("WELLE B") || up.includes("WAVE B")) cls = "wave-B";
  else if (up.includes("WELLE C") || up.includes("WAVE C")) cls = "wave-C";
  else if (up.includes("WELLE D") || up.includes("WAVE D") || up.includes("WELLE E")) cls = "wave-D";
  else if (up.includes("ZOCKER")) cls = "wave-SPEC";
  return { label: lbl, cls };
}

/* ============================================================================
   WORKSPACE SWITCHER: RADAR <-> DEPOT <-> ORDER PLAN <-> DEPOT NEWS <-> AGENT
   ============================================================================ */
function switchView(viewName) {
  const allowed = new Set(["radar", "depot", "wishlist", "plan", "news", "agent"]);
  state.view = allowed.has(viewName) ? viewName : "radar";
  localStorage.setItem("rradar_view", state.view);

  document.querySelectorAll(".view-btn").forEach((b) => {
    b.classList.toggle("active", b.dataset.view === state.view);
  });

  const radarEl = document.getElementById("radarWorkspace");
  const depotEl = document.getElementById("depotWorkspace");
  const wishEl = document.getElementById("wishlistWorkspace");
  const planEl = document.getElementById("planWorkspace");
  const newsEl = document.getElementById("newsWorkspace");
  const agentEl = document.getElementById("agentWorkspace");

  [radarEl, depotEl, wishEl, planEl, newsEl, agentEl].forEach((el) => el && el.classList.add("hidden"));

  if (state.view === "depot") {
    depotEl.classList.remove("hidden");
    renderDepotDashboard();
    loadPortfolioHistory();
  } else if (state.view === "wishlist") {
    wishEl.classList.remove("hidden");
    renderWishlistTable();
  } else if (state.view === "plan") {
    planEl.classList.remove("hidden");
    renderScheduleWorkspace();
  } else if (state.view === "news") {
    newsEl.classList.remove("hidden");
    if (!state.depotNewsData) {
      loadDepotNews();
    } else {
      renderDepotNewsWorkspace();
    }
  } else if (state.view === "agent") {
    agentEl.classList.remove("hidden");
    if (!state.agentData) {
      runRadarAgent(false);
    } else {
      renderRadarAgentWorkspace();
    }
  } else {
    radarEl.classList.remove("hidden");
    if (mainChart) {
      const c = document.getElementById("tvChart");
      mainChart.applyOptions({ width: c.clientWidth, height: c.clientHeight });
    }
  }
}

function updateBackButtonLabel() {
  const btn = document.getElementById("btnBackFromChart");
  if (!btn) return;
  if (!state.returnView || state.view !== "radar") {
    btn.classList.add("hidden");
    return;
  }
  const mapDe = { depot: "← Depotübersicht", wishlist: "← Wishlist", plan: "← Order- & Zeitplan", news: "← Depot-News", agent: "← Radar-Agent" };
  const mapEn = { depot: "← Portfolio", wishlist: "← Wishlist", plan: "← Order Plan", news: "← Depot News", agent: "← Radar-Agent" };
  const lbl = (state.lang === "de" ? mapDe : mapEn)[state.returnView];
  if (!lbl) {
    btn.classList.add("hidden");
    return;
  }
  btn.textContent = lbl;
  btn.classList.remove("hidden");
}

function openSymbolInChartRadar(symbol) {
  if (!symbol || symbol === "FTCHQ") return;
  if (state.view && state.view !== "radar") {
    state.returnView = state.view;
  }
  switchView("radar");
  updateBackButtonLabel();
  const symEl = document.getElementById("activeSymbol");
  if (symEl) symEl.textContent = `${symbol} …`;
  window.scrollTo({ top: 0, behavior: "smooth" });
  loadTicker(symbol);
}

/* ============================================================================
   PORTFOLIO DASHBOARD: KPIs, SVG DONUT PIE, CURVE, SQUARIFIED TREEMAP, TABLE
   ============================================================================ */
function toInputAlias(holding) {
  const map = { "1211.HK": "BYD", "9880.HK": "UBTECH" };
  return map[holding.ticker] || holding.ticker;
}

function getCombinedPresets() {
  const all = {};
  const pf = state.portfolio;
  if (pf && pf.holdings && pf.holdings.length) {
    const valid = pf.holdings.filter((h) => h.ticker && h.ticker !== "FTCHQ" && h.current_price_eur > 0);
    const cat = { en: "My Local Depot (SQLite)", de: "Mein lokales Depot (SQLite)" };
    if (valid.length) {
      all.local_depot_top = {
        category: cat,
        label: { en: `★ My Depot: Top ${Math.min(15, valid.length)} Holdings`, de: `★ Mein Depot: Top ${Math.min(15, valid.length)} Positionen` },
        desc: { en: "Largest positions from your local gitignored SQLite portfolio", de: "Größte Positionen aus deiner lokalen SQLite-Datenbank" },
        symbols: valid.slice(0, 15).map(toInputAlias),
      };
    }
    const dips = valid.filter((h) => h.pnl_eur < 0);
    if (dips.length) {
      all.local_depot_dips = {
        category: cat,
        label: { en: `★ My Depot: Dip / Pullback Positions (${Math.min(15, dips.length)})`, de: `★ Mein Depot: Rote Nachkauf- / Dip-Werte (${Math.min(15, dips.length)})` },
        desc: { en: "Holdings currently below your FIFO Buy-In", de: "Eigene Positionen unter Einstandskurs — Prüfung auf starke Kaufzonen" },
        symbols: dips.slice(0, 15).map(toInputAlias),
      };
    }
    const winners = valid.filter((h) => h.pnl_eur > 0);
    if (winners.length) {
      all.local_depot_winners = {
        category: cat,
        label: { en: `★ My Depot: Trend Winners (${Math.min(15, winners.length)})`, de: `★ Mein Depot: Grüne Trend-Gewinner (${Math.min(15, winners.length)})` },
        desc: { en: "Profitable holdings — check overhead resistance / sell zones", de: "Positionen im Gewinn — Prüfung auf Trendkanal & obere Verkaufszonen" },
        symbols: winners.slice(0, 15).map(toInputAlias),
      };
    }
    if (pf.wishlist && pf.wishlist.length) {
      all.local_wishlist = {
        category: cat,
        label: { en: `🎯 My Buy-Wishlist & Rebuys (${Math.min(20, pf.wishlist.length)})`, de: `🎯 Meine Kauf-Wishlist & Nachkäufe (${Math.min(20, pf.wishlist.length)})` },
        desc: { en: "Target new entries, Core top-ups & 10% Spec slots from your local Wishlist", de: "Geplante Neu-Einstiege, 90%-Core-Nachkäufe & 10%-Zocker-Slots auf Kaufzonen prüfen" },
        symbols: pf.wishlist.slice(0, 20).map((w) => toInputAlias({ ticker: w.symbol })),
      };
    }
  }
  Object.entries(state.presets || {}).forEach(([k, v]) => {
    all[k] = v;
  });
  return all;
}

function populatePresetDropdown() {
  const sel = document.getElementById("presetSelect");
  const hint = document.getElementById("presetDescHint");
  if (!sel) return;
  const combined = getCombinedPresets();
  const prevVal = sel.value || state.activePresetKey;
  sel.innerHTML = "";

  const groups = new Map();
  Object.entries(combined).forEach(([key, val]) => {
    const catName = val.category ? bi(val.category) : (state.lang === "de" ? "Themen" : "Themes");
    if (!groups.has(catName)) groups.set(catName, []);
    groups.get(catName).push([key, val]);
  });

  groups.forEach((entries, catName) => {
    const og = document.createElement("optgroup");
    og.label = catName;
    entries.forEach(([key, val]) => {
      const opt = document.createElement("option");
      opt.value = key;
      opt.textContent = `${bi(val.label)} (${val.symbols.length})`;
      og.appendChild(opt);
    });
    sel.appendChild(og);
  });

  const targetKey = combined[prevVal] ? prevVal : (combined[state.activePresetKey] ? state.activePresetKey : Object.keys(combined)[0]);
  if (targetKey) {
    sel.value = targetKey;
    state.activePresetKey = targetKey;
    if (hint && combined[targetKey]?.desc) {
      hint.textContent = bi(combined[targetKey].desc);
    }
  }
}

async function loadPortfolio() {
  const res = await fetch("/api/portfolio");
  if (!res.ok) return;
  const pf = await res.json();
  state.portfolio = pf;
  document.getElementById("navDepotCount").textContent = String(pf.count || 0);
  const openPlanCnt = (pf.schedule || []).filter((s) => s.status !== "DONE").length;
  const navPlanEl = document.getElementById("navPlanCount");
  if (navPlanEl) navPlanEl.textContent = String(openPlanCnt);
  const wlCnt = (pf.wishlist || []).length;
  const wlJumpEl = document.getElementById("wishlistJumpCount");
  if (wlJumpEl) wlJumpEl.textContent = String(wlCnt);
  const navWishEl = document.getElementById("navWishlistCount");
  if (navWishEl) navWishEl.textContent = String(wlCnt);

  // Live Alert Counter Badge on Radar-Agent Nav Tab (unplaced steps/wishlist within 3.5%)
  const navAgentBadge = document.getElementById("navAgentCount");
  if (navAgentBadge) {
    let hotCnt = 0;
    (pf.holdings || []).forEach((h) => {
      (h.plan_steps || []).forEach((st) => {
        if (!st.order_placed && (st.triggered || st.near_trigger)) hotCnt += 1;
      });
    });
    (pf.wishlist || []).forEach((w) => {
      if (w.z1_status === "IN_ZONE" || w.z1_status === "NEAR") hotCnt += 1;
    });
    navAgentBadge.textContent = String(hotCnt);
    navAgentBadge.classList.toggle("hidden", hotCnt <= 0);
  }

  document.getElementById("edCashEur").value = pf.cash_eur || 0;
  populatePresetDropdown();
  renderPortfolioQuickTable();
  if (state.view === "depot") {
    renderDepotDashboard();
  } else if (state.view === "wishlist") {
    renderWishlistTable();
  } else if (state.view === "plan") {
    renderScheduleWorkspace();
  }
}

async function loadPortfolioHistory() {
  if (!state.portfolio || !state.portfolio.count) return;
  const params = new URLSearchParams({
    period: state.curvePeriod,
    benchmark: state.curveBenchmark,
  });
  const res = await fetch(`/api/portfolio/history?${params}`);
  if (!res.ok) return;
  state.portfolioHistory = await res.json();
  renderDepotHistoryChart();
}

function renderPortfolioQuickTable() {
  const pf = state.portfolio;
  const tbody = document.getElementById("pfTableBody");
  const chips = document.getElementById("pfSummaryChips");
  if (!pf || !pf.count) {
    chips.innerHTML = `<span class="muted">0 Pos. — CSV importieren!</span>`;
    tbody.innerHTML = `<tr><td colspan="8" class="muted">No local portfolio imported yet.</td></tr>`;
    return;
  }

  const pnlCls = pf.total_pnl_eur >= 0 ? "text-success" : "text-danger";
  const dayCls = pf.day_pnl_eur >= 0 ? "text-success" : "text-danger";
  chips.innerHTML = `
    <span class="metric-chip">Pos: <strong>${pf.count}</strong></span>
    <span class="metric-chip">Wert: <strong>${fmtEur(pf.total_market_value_eur)}</strong></span>
    <span class="metric-chip">Heute: <strong class="${dayCls}">${fmtEur(pf.day_pnl_eur, true)} (${fmtPct(pf.day_pnl_pct)})</strong></span>
    <span class="metric-chip">Gesamt: <strong class="${pnlCls}">${fmtEur(pf.total_pnl_eur, true)} (${fmtPct(pf.total_pnl_pct)})</strong></span>
  `;

  tbody.innerHTML = pf.holdings
    .map((h) => {
      const cls = h.pnl_eur >= 0 ? "text-success" : "text-danger";
      const dCls = h.day_change_eur >= 0 ? "text-success" : "text-danger";
      const disp = h.display_symbol || h.ticker;
      const subSym = disp.toUpperCase() === h.name.toUpperCase() ? (disp !== h.ticker ? h.ticker : "") : disp;
      return `
        <tr class="pf-row-click" data-sym="${h.ticker}">
          <td><strong>${h.name}</strong> ${subSym ? `<span class="muted">(${subSym})</span>` : ""}</td>
          <td>${h.shares}</td>
          <td>${fmtEur(h.buy_in_eur)}</td>
          <td>${h.current_price_eur > 0 ? fmtEur(h.current_price_eur) : "--"}</td>
          <td class="${dCls}">${fmtEur(h.day_change_eur, true)} (${fmtPct(h.day_change_pct)})</td>
          <td><strong>${fmtEur(h.market_value_eur)}</strong></td>
          <td class="${cls}"><strong>${fmtEur(h.pnl_eur, true)}</strong> (${fmtPct(h.pnl_pct)})</td>
          <td>${h.weight_pct.toFixed(1)}%</td>
        </tr>
      `;
    })
    .join("");

  tbody.querySelectorAll(".pf-row-click").forEach((tr) => {
    tr.addEventListener("click", () => {
      const sym = tr.dataset.sym;
      if (sym && sym !== "FTCHQ") loadTicker(sym);
    });
  });
}

function renderDepotDashboard() {
  renderDepotKpis();
  renderDepotPieChart();
  renderDepotTreemap();
  renderSimulatorBar();
  renderDepotFullTable();
  renderWishlistTable();
  if (state.portfolioHistory) {
    renderDepotHistoryChart();
  }
}

function renderDepotKpis() {
  const pf = state.portfolio;
  const grid = document.getElementById("depotKpiGrid");
  if (!pf) return;

  const totCls = pf.total_pnl_eur >= 0 ? "text-success" : "text-danger";
  const dayCls = pf.day_pnl_eur >= 0 ? "text-success" : "text-danger";
  const cashPct = pf.total_wealth_eur > 0 ? ((pf.cash_eur / pf.total_wealth_eur) * 100).toFixed(1) : "0.0";

  const bestTxt = pf.best_day_mover
    ? `<span class="sec-chart-link" data-open-chart="${escapeXml(pf.best_day_mover.raw_ticker || pf.best_day_mover.ticker)}">▲ ${escapeXml(pf.best_day_mover.ticker)} (${fmtEur(pf.best_day_mover.day_change_eur, true)})</span>`
    : "--";
  const worstTxt = pf.worst_day_mover
    ? `<span class="sec-chart-link" data-open-chart="${escapeXml(pf.worst_day_mover.raw_ticker || pf.worst_day_mover.ticker)}">▼ ${escapeXml(pf.worst_day_mover.ticker)} (${fmtEur(pf.worst_day_mover.day_change_eur, true)})</span>`
    : "--";

  const openDiv = pf.open_holdings_dividends_eur ?? pf.total_dividends_eur ?? 0;
  const closedDiv = pf.closed_holdings_dividends_eur ?? 0;
  const payoutsCnt = pf.dividend_payouts_count || 0;
  const topDivTip = (pf.top_dividend_payers || [])
    .map((d) => `${d.ticker}: +${d.dividends_eur.toFixed(0)}€`)
    .join(" · ");
  const divSubTxt = closedDiv > 0
    ? `Aktuell: +${fmtEur(openDiv)} · Alt-Pos: +${fmtEur(closedDiv)}${payoutsCnt ? ` (${payoutsCnt}×)` : ""}`
    : (topDivTip || `Auf Einstand: ${pf.total_invested_eur > 0 ? ((pf.total_dividends_eur / pf.total_invested_eur) * 100).toFixed(2) : "0.00"}%`);

  grid.innerHTML = `
    <div class="kpi-card">
      <div class="kpi-label"><span>${t("kpiWealth")}</span> <span>EUR</span></div>
      <div class="kpi-val">${fmtEur(pf.total_wealth_eur)}</div>
      <div class="kpi-sub">Depot: ${fmtEur(pf.total_market_value_eur)} · Cash: ${fmtEur(pf.cash_eur)}</div>
    </div>

    <div class="kpi-card">
      <div class="kpi-label"><span>${t("kpiInvested")}</span> <span>FIFO</span></div>
      <div class="kpi-val">${fmtEur(pf.total_invested_eur)}</div>
      <div class="kpi-sub">${pf.count} Pos. · Cash-Quote: ${cashPct}%</div>
    </div>

    <div class="kpi-card">
      <div class="kpi-label"><span>${t("kpiTotalPnl")}</span> <span class="${totCls}">${fmtPct(pf.total_pnl_pct)}</span></div>
      <div class="kpi-val ${totCls}">${fmtEur(pf.total_pnl_eur, true)}</div>
      <div class="kpi-sub">Gesamtertrag inkl. Div.: <strong>${fmtEur(pf.total_return_eur, true)}</strong></div>
    </div>

    <div class="kpi-card" title="${escapeXml(topDivTip)}">
      <div class="kpi-label"><span>${t("kpiDividends")}</span> <span>CASHFLOW</span></div>
      <div class="kpi-val text-success">+${fmtEur(pf.total_dividends_eur || 0)}</div>
      <div class="kpi-sub">${divSubTxt}</div>
    </div>

    <div class="kpi-card">
      <div class="kpi-label"><span>${t("kpiDayPnl")}</span> <span class="${dayCls}">${fmtPct(pf.day_pnl_pct)}</span></div>
      <div class="kpi-val ${dayCls}">${fmtEur(pf.day_pnl_eur, true)}</div>
      <div class="kpi-sub">${bestTxt} · ${worstTxt}</div>
    </div>

    <div class="kpi-card">
      <div class="kpi-label"><span>${t("kpiTaxPot")}</span> <span>26.38%</span></div>
      <div class="kpi-val text-danger">${fmtEur(pf.loss_harvest_pot_eur)}</div>
      <div class="kpi-sub">Steuer-Schild: <strong class="text-success">~${fmtEur(pf.tax_shield_est_eur)}</strong></div>
    </div>

    <div class="kpi-card">
      <div class="kpi-label"><span>${t("kpiStructure")}</span> <span>90 / 10</span></div>
      <div class="kpi-val">Top 3: ${pf.top3_concentration_pct.toFixed(1)}%</div>
      <div class="kpi-sub">Mini-Splitter (&lt; 1%): <strong>${pf.mini_positions_count} Pos.</strong></div>
    </div>
  `;
}

/* 1. INTERACTIVE SVG DONUT PIE CHART */
function polarToCartesian(cx, cy, r, angleDeg) {
  const rad = ((angleDeg - 90) * Math.PI) / 180.0;
  return { x: cx + r * Math.cos(rad), y: cy + r * Math.sin(rad) };
}

function describeDonutArc(cx, cy, rOuter, rInner, startAngle, endAngle) {
  const clampedEnd = Math.min(endAngle, startAngle + 359.85);
  const p1 = polarToCartesian(cx, cy, rOuter, clampedEnd);
  const p2 = polarToCartesian(cx, cy, rOuter, startAngle);
  const p3 = polarToCartesian(cx, cy, rInner, startAngle);
  const p4 = polarToCartesian(cx, cy, rInner, clampedEnd);
  const largeArc = clampedEnd - startAngle <= 180 ? "0" : "1";
  return [
    "M", p1.x, p1.y,
    "A", rOuter, rOuter, 0, largeArc, 0, p2.x, p2.y,
    "L", p3.x, p3.y,
    "A", rInner, rInner, 0, largeArc, 1, p4.x, p4.y,
    "Z",
  ].join(" ");
}

function renderDepotPieChart() {
  const pf = state.portfolio;
  const svg = document.getElementById("depotPieSvg");
  const leg = document.getElementById("depotPieLegend");
  const center = document.getElementById("pieCenterInfo");
  if (!pf || !pf.allocations) return;

  const slices = pf.allocations[state.pieMode] || [];
  const totalVal = slices.reduce((acc, s) => acc + s.value_eur, 0);

  const setCenter = (lbl, valEur, subTxt) => {
    center.innerHTML = `
      <span class="pie-center-lbl">${lbl}</span>
      <strong class="pie-center-val">${fmtEur(valEur)}</strong>
      <span class="pie-center-sub">${subTxt}</span>
    `;
  };

  setCenter(state.lang === "de" ? "Gesamt" : "Total", totalVal, `${slices.length} Segmente`);

  if (!slices.length || totalVal <= 0) {
    svg.innerHTML = "";
    leg.innerHTML = `<span class="muted">No data</span>`;
    return;
  }

  let curAngle = 0;
  svg.innerHTML = "";
  slices.forEach((s) => {
    const sweep = (s.value_eur / totalVal) * 360.0;
    if (sweep < 0.4) return;
    const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
    path.setAttribute("d", describeDonutArc(110, 110, 96, 60, curAngle, curAngle + Math.max(sweep - 0.8, 0.35)));
    path.setAttribute("fill", s.color);
    path.setAttribute("class", "pie-slice");
    path.addEventListener("mouseenter", () => {
      setCenter(bi(s.label), s.value_eur, `${s.weight_pct.toFixed(1)}% · ${fmtPct(s.pnl_pct)}`);
    });
    path.addEventListener("mouseleave", () => {
      setCenter(state.lang === "de" ? "Gesamt" : "Total", totalVal, `${slices.length} Segmente`);
    });
    if (state.pieMode === "by_position" && s.key !== "OTHER_POSITIONS" && s.key !== "CASH") {
      path.addEventListener("click", () => openSymbolInChartRadar(s.key));
    }
    svg.appendChild(path);
    curAngle += sweep;
  });

  leg.innerHTML = slices
    .map((s) => {
      const pCls = s.pnl_pct >= 0 ? "text-success" : "text-danger";
      return `
        <div class="pie-leg-row" data-key="${s.key}" data-val="${s.value_eur}" data-w="${s.weight_pct}" data-pnl="${s.pnl_pct}" data-lbl="${bi(s.label).replace(/"/g, "&quot;")}">
          <div class="pie-leg-left">
            <span class="pie-dot" style="background:${s.color}"></span>
            <span class="pie-leg-name" title="${bi(s.label)}">${bi(s.label)}</span>
          </div>
          <div style="text-align:right;white-space:nowrap;">
            <strong>${s.weight_pct.toFixed(1)}%</strong>
            <span class="${pCls}" style="font-size:10.5px;margin-left:4px;">${fmtPct(s.pnl_pct)}</span>
          </div>
        </div>
      `;
    })
    .join("");

  leg.querySelectorAll(".pie-leg-row").forEach((row) => {
    row.addEventListener("mouseenter", () => {
      setCenter(row.dataset.lbl, parseFloat(row.dataset.val), `${parseFloat(row.dataset.w).toFixed(1)}% · ${fmtPct(parseFloat(row.dataset.pnl))}`);
    });
    row.addEventListener("click", () => {
      if (state.pieMode === "by_position" && row.dataset.key !== "OTHER_POSITIONS" && row.dataset.key !== "CASH") {
        openSymbolInChartRadar(row.dataset.key);
      }
    });
  });
}

/* 2. HISTORICAL PERFORMANCE CURVE vs. BENCHMARK */
function renderDepotHistoryChart() {
  const h = state.portfolioHistory;
  const statsBar = document.getElementById("curveStatsBar");
  const container = document.getElementById("depotCurveChart");
  if (!h || !h.points || !h.points.length || !container) return;

  const pCls = h.period_return_pct >= 0 ? "text-success" : "text-danger";
  const bCls = h.benchmark_return_pct >= 0 ? "text-success" : "text-danger";
  const aCls = h.alpha_pct >= 0 ? "text-success" : "text-danger";

  statsBar.innerHTML = `
    <span class="metric-chip">Depot: <strong class="${pCls}">${fmtPct(h.period_return_pct)} (${fmtEur(h.period_gain_eur, true)})</strong></span>
    <span class="metric-chip">Benchmark: <strong class="${bCls}">${fmtPct(h.benchmark_return_pct)}</strong></span>
    <span class="metric-chip">Alpha: <strong class="${aCls}">${fmtPct(h.alpha_pct)}</strong></span>
    <span class="metric-chip">Vol: <strong>${h.volatility_pct.toFixed(1)}%</strong></span>
    <span class="metric-chip">Max DD: <strong class="text-danger">-${h.max_drawdown_pct.toFixed(1)}%</strong></span>
  `;

  if (!depotCurveChartObj) {
    const isNight = state.theme === "night";
    depotCurveChartObj = LightweightCharts.createChart(container, {
      layout: {
        background: { type: "solid", color: isNight ? "#1c1a17" : "#ffffff" },
        textColor: isNight ? "#d6cfc2" : "#141414",
      },
      grid: {
        vertLines: { color: isNight ? "#2a2723" : "#ece6d8" },
        horzLines: { color: isNight ? "#2a2723" : "#ece6d8" },
      },
      rightPriceScale: { borderColor: isNight ? "#443e36" : "#141414" },
      timeScale: { borderColor: isNight ? "#443e36" : "#141414" },
      crosshair: { mode: LightweightCharts.CrosshairMode.Normal },
    });
    depotPfLineSeries = depotCurveChartObj.addAreaSeries({
      lineColor: "#f47b34",
      topColor: "rgba(244, 123, 52, 0.34)",
      bottomColor: "rgba(244, 123, 52, 0.03)",
      lineWidth: 2,
      title: "Depot",
    });
    depotBenchLineSeries = depotCurveChartObj.addLineSeries({
      color: isNight ? "#ffd230" : "#141414",
      lineWidth: 2,
      lineStyle: LightweightCharts.LineStyle.Dashed,
      title: "Benchmark",
    });
    new ResizeObserver(() => {
      if (container.clientWidth > 0 && container.clientHeight > 0) {
        depotCurveChartObj.applyOptions({ width: container.clientWidth, height: container.clientHeight });
      }
    }).observe(container);
  }

  depotCurveChartObj.applyOptions({ width: container.clientWidth, height: Math.max(container.clientHeight, 190) });

  if (state.curveUnit === "eur") {
    depotPfLineSeries.applyOptions({ title: "Depot (€)" });
    depotPfLineSeries.setData(h.points.map((p) => ({ time: p.time, value: p.portfolio_eur })));
    depotBenchLineSeries.setData([]);
  } else {
    depotPfLineSeries.applyOptions({ title: "Depot (%)" });
    depotBenchLineSeries.applyOptions({ title: `${h.benchmark} (%)` });
    depotPfLineSeries.setData(h.points.map((p) => ({ time: p.time, value: p.portfolio_pct })));
    depotBenchLineSeries.setData(h.points.map((p) => ({ time: p.time, value: p.benchmark_pct })));
  }
  depotCurveChartObj.timeScale().fitContent();
}

/* 3. PORTFOLIO PERFORMANCE SQUARIFIED TREEMAP HEATMAP */
function heatColor(pct, mode) {
  const scale = mode === "day" ? 3.5 : 35.0;
  const norm = Math.max(-1, Math.min(1, pct / scale));
  if (Math.abs(norm) < 0.04) return "#3f3a33";
  if (norm > 0) {
    const g = Math.round(108 + norm * 82);
    return `rgb(10, ${g}, ${Math.round(72 + norm * 42)})`;
  }
  const r = Math.round(135 + Math.abs(norm) * 98);
  return `rgb(${r}, 32, 42)`;
}

function layoutTreemapRecursive(items, x, y, w, h, out) {
  if (!items.length || w <= 1 || h <= 1) return;
  if (items.length === 1) {
    out.push({ item: items[0], x, y, w, h });
    return;
  }
  const total = items.reduce((s, it) => s + it.market_value_eur, 0);
  if (total <= 0) return;

  let acc = 0;
  let splitIdx = 1;
  for (let i = 0; i < items.length - 1; i++) {
    acc += items[i].market_value_eur;
    splitIdx = i + 1;
    if (acc >= total * 0.5) break;
  }
  const ratio = acc / total;
  const left = items.slice(0, splitIdx);
  const right = items.slice(splitIdx);

  if (w >= h) {
    const w1 = w * ratio;
    layoutTreemapRecursive(left, x, y, w1, h, out);
    layoutTreemapRecursive(right, x + w1, y, w - w1, h, out);
  } else {
    const h1 = h * ratio;
    layoutTreemapRecursive(left, x, y, w, h1, out);
    layoutTreemapRecursive(right, x, y + h1, w, h - h1, out);
  }
}

function renderDepotTreemap() {
  const pf = state.portfolio;
  const box = document.getElementById("depotTreemap");
  if (!pf || !box) return;

  const valid = (pf.holdings || [])
    .filter((h) => h.market_value_eur > 0)
    .sort((a, b) => b.market_value_eur - a.market_value_eur)
    .slice(0, 28);

  if (!valid.length) {
    box.innerHTML = `<div class="empty-state">No holdings</div>`;
    return;
  }

  const W = Math.max(box.clientWidth || 360, 280);
  const H = Math.max(box.clientHeight || 225, 210);
  const rects = [];
  layoutTreemapRecursive(valid, 0, 0, W, H, rects);

  box.innerHTML = rects
    .map(({ item, x, y, w, h }) => {
      const pct = state.heatmapMode === "day" ? item.day_change_pct : item.pnl_pct;
      const bg = heatColor(pct, state.heatmapMode);
      const showPct = w > 42 && h > 28;
      const fontSym = w > 85 && h > 52 ? 12.5 : (w > 50 ? 10.5 : 9);
      const dispSym = item.display_symbol || item.ticker;
      const title = `${item.name} (${dispSym}${dispSym !== item.ticker ? " / " + item.ticker : ""})\nWert: ${fmtEur(item.market_value_eur)} (${item.weight_pct.toFixed(1)}%)\nHeute: ${fmtEur(item.day_change_eur, true)} (${fmtPct(item.day_change_pct)})\nGesamt: ${fmtEur(item.pnl_eur, true)} (${fmtPct(item.pnl_pct)})`;
      return `
        <div class="tm-tile" data-sym="${item.ticker}" title="${title.replace(/"/g, "&quot;")}"
             style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${Math.max(w, 1).toFixed(1)}px;height:${Math.max(h, 1).toFixed(1)}px;background:${bg};">
          <span class="tm-sym" style="font-size:${fontSym}px;">${dispSym}</span>
          ${showPct ? `<span class="tm-pct" style="font-size:${Math.max(fontSym - 1.5, 8.5)}px;">${fmtPct(pct)}</span>` : ""}
        </div>
      `;
    })
    .join("");

  box.querySelectorAll(".tm-tile").forEach((tile) => {
    tile.addEventListener("click", () => openSymbolInChartRadar(tile.dataset.sym));
  });
}

/* 4. RESTRUCTURING & GERMAN ABGELTUNGSTEUER SIMULATOR */
function renderSimulatorBar() {
  const pf = state.portfolio;
  const out = document.getElementById("simReadout");
  if (!pf || !out) return;

  const selected = (pf.holdings || []).filter((h) => state.simSelectedIsins.has(h.isin));
  if (!selected.length) {
    out.innerHTML = `<span class="muted">${t("simEmptyHint")}</span>`;
    return;
  }

  const cashFreed = selected.reduce((s, h) => s + h.market_value_eur, 0);
  const netPnl = selected.reduce((s, h) => s + h.pnl_eur, 0);
  const estTax = netPnl > 0 ? netPnl * 0.26375 : 0.0;
  const netAfterTax = cashFreed - estTax;
  const pnlCls = netPnl >= 0 ? "text-success" : "text-danger";

  const taxText =
    netPnl > 0
      ? `<span class="metric-chip">Abgeltungsteuer (26,375%): <strong class="text-danger">-${fmtEur(estTax)}</strong></span>`
      : `<span class="metric-chip">Steuer: <strong class="text-success">0,00 €</strong> (Verlusttopf +${fmtEur(Math.abs(netPnl))})</span>`;

  out.innerHTML = `
    <span class="metric-chip">Auswahl: <strong>${selected.length} Pos.</strong></span>
    <span class="metric-chip">Brutto-Erlös: <strong>${fmtEur(cashFreed)}</strong></span>
    <span class="metric-chip">Verrechneter G/V: <strong class="${pnlCls}">${fmtEur(netPnl, true)}</strong></span>
    ${taxText}
    <span class="metric-chip" style="border:1px solid var(--green);">Netto frei für Re-Invest: <strong class="text-success">${fmtEur(netAfterTax)}</strong></span>
  `;
}

/* 5. FULL SORTABLE & FILTERABLE HOLDINGS TABLE */
function getFilteredSortedHoldings() {
  const pf = state.portfolio;
  if (!pf || !pf.holdings) return [];
  const q = state.depotSearch.trim().toLowerCase();

  const filtered = pf.holdings.filter((h) => {
    if (state.depotFilter === "NEAR_TARGET") {
      const hasNear = (h.plan_steps || []).some((st) => st.triggered || st.near_trigger || Math.abs(st.distance_pct) <= 4.0);
      if (!hasNear) return false;
    } else if (state.depotFilter.startsWith("WAVE:")) {
      const targetWave = state.depotFilter.slice(5).toUpperCase();
      const wt = extractWaveTag(h.plan_notes);
      if (!wt || wt.label.toUpperCase() !== targetWave) return false;
    } else {
      if (state.depotFilter === "PLANNED" && h.plan_action === "HOLD" && (!h.plan_steps || !h.plan_steps.length) && !h.plan_notes) return false;
      if (state.depotFilter === "STOCK" && h.asset_type !== "STOCK") return false;
      if (state.depotFilter === "ETF_GOLD" && h.asset_type === "STOCK") return false;
      if (state.depotFilter === "WINNERS" && h.pnl_eur <= 0) return false;
      if (state.depotFilter === "LOSSES" && h.pnl_eur >= 0) return false;
      if (state.depotFilter === "MINIS" && h.market_value_eur >= 1500) return false;
    }

    if (q) {
      const stepNotes = (h.plan_steps || []).map((s) => s.note || "").join(" ");
      const hay = `${h.name} ${h.ticker} ${h.display_symbol || ""} ${h.isin} ${bi(h.sector)} ${bi(h.region)} ${h.plan_action} ${h.plan_notes || ""} ${stepNotes}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  const col = state.depotSortCol;
  const dir = state.depotSortAsc ? 1 : -1;
  filtered.sort((a, b) => {
    const va = a[col];
    const vb = b[col];
    if (typeof va === "string") return va.localeCompare(vb) * dir;
    return ((Number(va) || 0) - (Number(vb) || 0)) * dir;
  });

  return filtered;
}

function initDraftPlanForHolding(h, overrideAction = null) {
  const act = overrideAction || h.plan_action || "HOLD";
  const basePrice = h.current_price_eur > 0 ? h.current_price_eur : h.buy_in_eur;
  let steps = (h.plan_steps || []).map((s) => ({
    side: s.side,
    shares: s.shares,
    target_price_eur: s.target_price_eur,
    order_placed: Boolean(s.order_placed),
    note: s.note || "",
  }));

  if (!steps.length && act !== "HOLD") {
    if (act === "SELL") {
      const half = Math.max(1, Math.round(h.shares * 0.5 * 100) / 100);
      steps = [
        { side: "SELL", shares: half, target_price_eur: Number((Math.max(basePrice, h.buy_in_eur) * 1.15).toFixed(2)), order_placed: false, note: "Tranche 1" },
      ];
    } else if (act === "REBUY") {
      const addQty = Math.max(1, Math.round(h.shares * 0.25 * 100) / 100);
      steps = [
        { side: "BUY", shares: addQty, target_price_eur: Number((basePrice * 0.92).toFixed(2)), order_placed: false, note: "Rebuy Zone 1" },
      ];
    } else if (act === "SELL_REBUY") {
      const half = Math.max(1, Math.round(h.shares * 0.5 * 100) / 100);
      steps = [
        { side: "SELL", shares: half, target_price_eur: Number((Math.max(basePrice, h.buy_in_eur) * 1.15).toFixed(2)), order_placed: false, note: "Sell Target" },
        { side: "BUY", shares: half, target_price_eur: Number((basePrice * 0.92).toFixed(2)), order_placed: false, note: "Rebuy Target" },
      ];
    }
  }

  state.draftPlan = {
    isin: h.isin,
    ticker: h.ticker,
    action: act,
    notes: h.plan_notes || "",
    steps,
  };
}

function buildPlanEditorRowHtml(h) {
  const dp = state.draftPlan;
  if (!dp || dp.isin !== h.isin) return "";
  const de = state.lang === "de";
  const curP = h.current_price_eur || 0;

  let totSellSh = 0;
  let totSellVal = 0;
  let totSellPnl = 0;
  let totBuySh = 0;
  let totBuyVal = 0;

  const stepRowsHtml = dp.steps.length
    ? dp.steps
        .map((st, idx) => {
          const sh = Number(st.shares) || 0;
          const tp = Number(st.target_price_eur) || 0;
          const val = sh * tp;
          const dist = curP > 0 && tp > 0 ? ((tp / curP - 1) * 100) : 0;
          const pnl = st.side === "BUY" ? 0 : sh * (tp - h.buy_in_eur);
          if (st.side === "SELL") {
            totSellSh += sh;
            totSellVal += val;
            totSellPnl += pnl;
          } else if (st.side === "BUY") {
            totBuySh += sh;
            totBuyVal += val;
          }

          const distCls = dist >= 0 ? "text-success" : "text-danger";
          const pnlTxt = st.side === "BUY"
            ? `${de ? "Invest" : "Cost"}: ${fmtEur(val)}`
            : `${de ? "Erlös" : "Proceeds"}: ${fmtEur(val)} · G/V: ${fmtEur(pnl, true)}`;

          return `
            <div class="plan-step-row" data-sidx="${idx}">
              <select class="input step-inp-side" data-sidx="${idx}">
                <option value="SELL" ${st.side === "SELL" ? "selected" : ""}>${de ? "SELL (Verkauf)" : "SELL (Exit)"}</option>
                <option value="BUY" ${st.side === "BUY" ? "selected" : ""}>${de ? "BUY / REBUY (Kauf)" : "BUY / REBUY"}</option>
                <option value="STOP" ${st.side === "STOP" ? "selected" : ""}>STOP-LOSS</option>
              </select>

              <div style="display:flex;align-items:center;gap:5px;">
                <input type="number" step="0.01" min="0" class="input step-inp-shares" data-sidx="${idx}" value="${sh}" placeholder="${de ? "Stück" : "Shares"}" style="width:82px;font-family:'JetBrains Mono',monospace;" />
                <div class="pct-quick-btns">
                  <button type="button" class="pct-qbtn" data-sidx="${idx}" data-pct="0.25">25%</button>
                  <button type="button" class="pct-qbtn" data-sidx="${idx}" data-pct="0.3333">33%</button>
                  <button type="button" class="pct-qbtn" data-sidx="${idx}" data-pct="0.5">50%</button>
                  <button type="button" class="pct-qbtn" data-sidx="${idx}" data-pct="1">100%</button>
                </div>
              </div>

              <input type="number" step="0.01" min="0" class="input step-inp-price" data-sidx="${idx}" value="${tp}" placeholder="${de ? "Marke (€)" : "Target (€)"}" style="font-family:'JetBrains Mono',monospace;" />

              <div class="plan-step-preview">
                <span class="${distCls}"><strong>${fmtPct(dist)}</strong></span> · ${pnlTxt}
              </div>

              <label style="display:flex;align-items:center;gap:5px;font-size:11.5px;cursor:pointer;white-space:nowrap;">
                <input type="checkbox" class="step-inp-placed" data-sidx="${idx}" ${st.order_placed ? "checked" : ""} />
                <span>${de ? "Limit in TR aktiv" : "Order live"}</span>
              </label>

              <input type="text" class="input step-inp-note" data-sidx="${idx}" value="${escapeXml(st.note || "")}" placeholder="${de ? "Notiz (z.B. Vor $200 Wand)" : "Note (e.g. Pre-resistance)"}" />

              <button type="button" class="btn btn-xs btn-ghost step-btn-remove" data-sidx="${idx}" title="Remove step">×</button>
            </div>
          `;
        })
        .join("")
    : `<div class="muted" style="padding:6px 2px;">${de ? "Noch keine Marken eingetragen — klicke auf '+ Sell-Step', '+ Rebuy-Step' oder 'Auto-Zonen aus Chart'." : "No target steps yet — click '+ Sell Step', '+ Rebuy Step', or 'Auto-Fill from Chart'."}</div>`;

  const summaryChips = [];
  if (totSellSh > 0) {
    const remSh = Math.max(0, Number((h.shares - totSellSh).toFixed(4)));
    const avgExit = totSellVal / totSellSh;
    const pCls = totSellPnl >= 0 ? "text-success" : "text-danger";
    summaryChips.push(
      `<span class="metric-chip">${de ? "Verkauf" : "Sell"}: <strong>${Number(totSellSh.toFixed(2))} / ${h.shares} Stk.</strong> (${de ? "Rest-Hold" : "Keep"}: ${remSh})</span>`,
      `<span class="metric-chip">Ø Exit: <strong>${fmtEur(avgExit)}</strong></span>`,
      `<span class="metric-chip">${de ? "Erlös" : "Proceeds"}: <strong>${fmtEur(totSellVal)}</strong> (<strong class="${pCls}">${fmtEur(totSellPnl, true)}</strong>)</span>`
    );
  }
  if (totBuySh > 0) {
    const newTotSh = h.shares + totBuySh;
    const newBuyIn = newTotSh > 0 ? (h.invested_eur + totBuyVal) / newTotSh : 0;
    summaryChips.push(
      `<span class="metric-chip">${de ? "Nachkauf" : "Rebuy"}: <strong>+${Number(totBuySh.toFixed(2))} Stk.</strong> (${fmtEur(totBuyVal)})</span>`,
      `<span class="metric-chip">${de ? "Neuer Ø Buy-In" : "New Avg Buy-In"}: <strong>${fmtEur(newBuyIn)}</strong></span>`
    );
  }

  return `
    <tr class="plan-editor-tr" data-editor-isin="${h.isin}">
      <td colspan="10">
        <div class="plan-editor-box">
          <div class="plan-editor-head">
            <div>
              <strong>${h.name} (${h.display_symbol || h.ticker})</strong>
              <span class="muted" style="margin-left:8px;">
                ${de ? "Bestand" : "Owned"}: <strong>${h.shares} Stk.</strong> · Buy-In: <strong>${fmtEur(h.buy_in_eur)}</strong> · ${de ? "Aktuell" : "Live"}: <strong>${fmtEur(curP)}</strong>
              </span>
            </div>
            <div class="plan-editor-tools">
              <button type="button" class="btn btn-xs btn-ghost" id="btnAddSellStep">+ Sell-Step</button>
              <button type="button" class="btn btn-xs btn-ghost" id="btnAddBuyStep">+ Buy / Rebuy-Step</button>
              <button type="button" class="btn btn-xs btn-ghost" id="btnAddStopStep">+ Stop-Loss</button>
              <button type="button" class="btn btn-xs btn-accent" id="btnAutoChartSteps">${de ? "Auto-Zonen aus Chart laden" : "Auto-Fill from Chart S/R"}</button>
            </div>
          </div>

          <div class="plan-steps-list">
            ${stepRowsHtml}
          </div>

          <div class="plan-editor-foot">
            <div class="plan-summary-metrics">
              ${summaryChips.join("")}
              <input type="text" id="inpPlanNotes" class="input" style="width:260px;" value="${escapeXml(dp.notes)}" placeholder="${de ? "Strategie-Notiz (z.B. 50% Langfrist halten)" : "Strategy note (e.g. Keep 50% core)"}" />
            </div>
            <div style="display:flex;gap:7px;">
              <button type="button" class="btn btn-sm btn-ghost" id="btnResetPlanHold">${de ? "Auf Hold zurücksetzen" : "Reset to Hold"}</button>
              <button type="button" class="btn btn-sm btn-ghost" id="btnCancelPlanEdit">${de ? "Schließen" : "Close"}</button>
              <button type="button" class="btn btn-sm btn-primary" id="btnSavePlanSteps">${de ? "Marken & Plan speichern" : "Save Plan & Steps"}</button>
            </div>
          </div>
        </div>
      </td>
    </tr>
  `;
}

function renderDepotFullTable() {
  const tbody = document.getElementById("depotFullTableBody");
  if (!tbody) return;
  const de = state.lang === "de";

  const fltPlannedBtn = document.querySelector('#depotFilterPills [data-pfilter="PLANNED"]');
  if (fltPlannedBtn && state.portfolio) {
    const cnt = state.portfolio.active_plans_count || 0;
    fltPlannedBtn.textContent = `${t("fltPlanned")}${cnt > 0 ? ` (${cnt})` : ""}`;
  }
  const fltNearBtn = document.querySelector('#depotFilterPills [data-pfilter="NEAR_TARGET"]');
  if (fltNearBtn && state.portfolio) {
    const nCnt = (state.portfolio.holdings || []).filter((h) =>
      (h.plan_steps || []).some((st) => st.triggered || st.near_trigger || Math.abs(st.distance_pct) <= 4.0)
    ).length;
    fltNearBtn.textContent = `${t("fltNearTarget")}${nCnt > 0 ? ` (${nCnt})` : ""}`;
  }

  // Dynamic Wave filter pills parsed from local comments (e.g. Welle A, Welle B, Welle C, Welle D, Core 90%)
  const dynWaveWrap = document.getElementById("dynamicWavePills");
  if (dynWaveWrap && state.portfolio) {
    const waveCounts = new Map();
    (state.portfolio.holdings || []).forEach((h) => {
      const wt = extractWaveTag(h.plan_notes);
      if (wt) {
        const key = wt.label.toUpperCase();
        const cur = waveCounts.get(key) || { label: wt.label, count: 0 };
        cur.count += 1;
        waveCounts.set(key, cur);
      }
    });
    const sortedWaves = Array.from(waveCounts.entries()).sort((a, b) => a[0].localeCompare(b[0]));
    dynWaveWrap.innerHTML = sortedWaves
      .map(([k, info]) => {
        const fKey = `WAVE:${k}`;
        const act = state.depotFilter === fKey ? "active" : "";
        return `<button type="button" class="filter-pill dyn-wave-pill ${act}" data-pfilter="${escapeXml(fKey)}">${escapeXml(info.label)} (${info.count})</button>`;
      })
      .join("");
    dynWaveWrap.querySelectorAll(".dyn-wave-pill").forEach((b) => {
      b.addEventListener("click", () => {
        state.depotFilter = b.dataset.pfilter;
        document.querySelectorAll("#depotFilterPills .filter-pill").forEach((x) => x.classList.toggle("active", x === b));
        renderDepotFullTable();
      });
    });
  }

  document.querySelectorAll(".depot-table th.sortable").forEach((th) => {
    const isAct = th.dataset.sort === state.depotSortCol;
    th.classList.toggle("active-sort", isAct);
    const ind = th.querySelector(".sort-ind");
    if (ind) ind.textContent = isAct ? (state.depotSortAsc ? "▲" : "▼") : "";
  });

  const rows = getFilteredSortedHoldings();
  if (!rows.length) {
    const isEmptyDb = !pf.holdings || pf.holdings.length === 0;
    if (isEmptyDb) {
      tbody.innerHTML = `
        <tr>
          <td colspan="10" class="empty-state" style="padding:28px 16px;">
            <div style="margin-bottom:10px;">
              ${de
                ? "Noch kein lokales Depot importiert — lade oben deine <strong>Trade Republic / Portfolio Performance CSV</strong> hoch oder teste alle Features mit dem fiktiven Muster-Depot:"
                : "No local portfolio imported yet — upload your <strong>Trade Republic / Portfolio Performance CSV</strong> above or explore all features with the fictional sample portfolio:"}
            </div>
            <button type="button" class="btn btn-sm btn-accent" id="btnLoadDemoPortfolio">
              ✨ ${de ? "Fiktives Demo-Depot laden (50.000 € Sample)" : "Load Fictional Demo Portfolio (50,000 € Sample)"}
            </button>
          </td>
        </tr>`;
      document.getElementById("btnLoadDemoPortfolio")?.addEventListener("click", async (ev) => {
        ev.currentTarget.disabled = true;
        const r = await fetch("/api/portfolio/demo", { method: "POST" });
        if (r.ok) {
          await loadPortfolio();
          await loadPortfolioHistory();
        }
      });
    } else {
      tbody.innerHTML = `<tr><td colspan="10" class="empty-state">${de ? "Keine passenden Positionen im aktuellen Filter." : "No matching positions."}</td></tr>`;
    }
    return;
  }

  tbody.innerHTML = rows
    .map((h) => {
      const dayCls = h.day_change_eur >= 0 ? "text-success" : "text-danger";
      const totCls = h.pnl_eur >= 0 ? "text-success" : "text-danger";
      const checked = state.simSelectedIsins.has(h.isin) ? "checked" : "";
      const barW = Math.min(100, Math.max(3, h.weight_pct * 4.5));
      const pAct = h.plan_action || "HOLD";
      const steps = h.plan_steps || [];
      const isOpen = state.expandedPlanIsin === h.isin;

      const stepPillsHtml = steps
        .map((st, idx) => {
          const prefix = st.side === "SELL" ? `S${idx + 1}` : (st.side === "BUY" ? `B${idx + 1}` : "SL");
          const trigCls = st.triggered ? "is-triggered" : (st.near_trigger ? "is-near" : "");
          const checkMark = st.order_placed ? " ✓" : "";
          const tip = `${st.side} ${st.shares} Stk. @ ${fmtEur(st.target_price_eur)} (${fmtPct(st.distance_pct)})${st.note ? " — " + st.note : ""}`;
          return `<span class="step-pill side-${st.side} ${trigCls}" title="${escapeXml(tip)}">${prefix}: ${st.shares}× @ ${st.target_price_eur.toFixed(2)}€ (${fmtPct(st.distance_pct)})${checkMark}</span>`;
        })
        .join("");

      const mainTr = `
        <tr>
          <td><input type="checkbox" class="chk-sim-row" data-isin="${h.isin}" ${checked} /></td>
          <td>
            <div class="sec-cell-main">
              <span class="type-pill ${h.asset_type}">${h.asset_type}</span>
              ${h.ticker && h.ticker !== "FTCHQ"
                ? `<span class="sec-chart-link" data-open-chart="${escapeXml(h.ticker)}" title="Chart &amp; CRV Radar öffnen">${escapeXml(h.name)} <span class="chart-jump-ico">↗</span></span>`
                : `<span>${escapeXml(h.name)}</span>`}
            </div>
            <div class="sec-cell-sub">
              ${h.ticker && h.ticker !== "FTCHQ"
                ? `<strong class="sec-chart-link" data-open-chart="${escapeXml(h.ticker)}">${escapeXml(h.display_symbol || h.ticker)}</strong>`
                : `<strong>${escapeXml(h.display_symbol || h.ticker)}</strong>`}${h.display_symbol && h.display_symbol !== h.ticker ? ` <span class="muted">(${escapeXml(h.ticker)})</span>` : ""} · ${h.isin} · ${bi(h.sector)} · ${bi(h.region)}
            </div>
          </td>
          <td class="num">${h.shares}</td>
          <td class="num">
            <div><strong>${fmtEur(h.buy_in_eur)}</strong></div>
            <div class="sec-cell-sub">${fmtEur(h.invested_eur)}</div>
          </td>
          <td class="num"><strong>${h.current_price_eur > 0 ? fmtEur(h.current_price_eur) : "--"}</strong></td>
          <td class="num ${dayCls}">
            <div><strong>${fmtEur(h.day_change_eur, true)}</strong></div>
            <div style="font-size:11px;">${fmtPct(h.day_change_pct)}</div>
          </td>
          <td class="num">
            <div><strong>${fmtEur(h.market_value_eur)}</strong> <span class="muted">(${h.weight_pct.toFixed(1)}%)</span></div>
            <div class="weight-bar-bg"><div class="weight-bar-fill" style="width:${barW.toFixed(0)}%;"></div></div>
          </td>
          <td class="num ${totCls}">
            <div><strong>${fmtEur(h.pnl_eur, true)}</strong></div>
            <div style="font-size:11px;">${fmtPct(h.pnl_pct)}${h.dividends_eur > 0 ? ` · <span class="text-success">Div +${h.dividends_eur.toFixed(0)}€</span>` : ""}</div>
          </td>
          <td>
            <div class="plan-cell-top">
              <select class="plan-select mode-${pAct}" data-isin="${h.isin}" data-ticker="${h.ticker}">
                <option value="HOLD" ${pAct === "HOLD" ? "selected" : ""}>${de ? "Hold (Halten)" : "Hold (Core)"}</option>
                <option value="SELL" ${pAct === "SELL" ? "selected" : ""}>${de ? "Sell (Verkauf / Steps)" : "Sell (Exit / Steps)"}</option>
                <option value="REBUY" ${pAct === "REBUY" ? "selected" : ""}>${de ? "Rebuy / Buy (Steps)" : "Rebuy / Buy (Steps)"}</option>
                <option value="SELL_REBUY" ${pAct === "SELL_REBUY" ? "selected" : ""}>Sell ⇄ Rebuy</option>
              </select>
              <button type="button" class="btn btn-xs ${isOpen ? "btn-primary" : "btn-ghost"} btn-toggle-steps" data-isin="${h.isin}">
                ${steps.length ? `${de ? "Marken" : "Steps"} (${steps.length})` : `+ ${de ? "Marken" : "Steps"}`}
              </button>
              ${(() => {
                const wt = extractWaveTag(h.plan_notes);
                return wt ? `<span class="wave-badge ${wt.cls}">${escapeXml(wt.label)}</span>` : "";
              })()}
            </div>
            ${stepPillsHtml ? `<div class="step-pills-wrap">${stepPillsHtml}</div>` : ""}
            <div class="plan-inline-note-wrap">
              <input type="text" class="plan-inline-note" data-isin="${h.isin}" data-ticker="${h.ticker}" value="${escapeXml(h.plan_notes || "")}" placeholder="${de ? "Kommentar / Welle (z.B. Welle A, Core 90%)..." : "Comment / Wave..."}" />
            </div>
          </td>
          <td>
            <div class="row-actions">
              <span class="pf-tag tag-${h.signal_badge}">${badgeLabel(h.signal_badge)}</span>
              <button class="btn btn-xs btn-primary btn-open-chart" data-sym="${h.ticker}" title="Open in TradingView Chart Radar">Chart ↗</button>
              <button class="btn btn-xs btn-ghost btn-edit-row" data-isin="${h.isin}" title="Edit position or remap Yahoo ticker">Edit</button>
              <button class="btn btn-xs btn-ghost btn-del-row" data-isin="${h.isin}" title="Remove position">×</button>
            </div>
          </td>
        </tr>
      `;

      return isOpen ? mainTr + buildPlanEditorRowHtml(h) : mainTr;
    })
    .join("");

  tbody.querySelectorAll(".chk-sim-row").forEach((chk) => {
    chk.addEventListener("change", () => {
      if (chk.checked) state.simSelectedIsins.add(chk.dataset.isin);
      else state.simSelectedIsins.delete(chk.dataset.isin);
      renderSimulatorBar();
    });
  });

  // Strategy Dropdown change (Hold / Sell / Rebuy / Sell ⇄ Rebuy)
  tbody.querySelectorAll(".plan-select").forEach((sel) => {
    sel.addEventListener("change", async () => {
      const isin = sel.dataset.isin;
      const ticker = sel.dataset.ticker;
      const newAction = sel.value;
      await fetch(`/api/portfolio/plan/${encodeURIComponent(isin)}/action`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: newAction, ticker }),
      });
      const h = state.portfolio.holdings.find((x) => x.isin === isin);
      if (h) h.plan_action = newAction;
      if (newAction !== "HOLD" && h && (!h.plan_steps || !h.plan_steps.length)) {
        state.expandedPlanIsin = isin;
        initDraftPlanForHolding(h, newAction);
      } else if (state.expandedPlanIsin === isin && state.draftPlan) {
        state.draftPlan.action = newAction;
      }
      await loadPortfolio();
    });
  });

  // Toggle Inline Multi-Step Target Editor
  tbody.querySelectorAll(".btn-toggle-steps").forEach((btn) => {
    btn.addEventListener("click", () => {
      const isin = btn.dataset.isin;
      if (state.expandedPlanIsin === isin) {
        state.expandedPlanIsin = null;
        state.draftPlan = null;
      } else {
        const h = state.portfolio.holdings.find((x) => x.isin === isin);
        if (!h) return;
        state.expandedPlanIsin = isin;
        initDraftPlanForHolding(h);
      }
      renderDepotFullTable();
    });
  });

  // Bind events inside open Step-Editor Row
  if (state.expandedPlanIsin && state.draftPlan) {
    const activeH = state.portfolio.holdings.find((x) => x.isin === state.expandedPlanIsin);
    const dp = state.draftPlan;
    const baseP = activeH ? (activeH.current_price_eur > 0 ? activeH.current_price_eur : activeH.buy_in_eur) : 100;

    const syncInputsToDraft = () => {
      const noteEl = document.getElementById("inpPlanNotes");
      if (noteEl) dp.notes = noteEl.value;
      tbody.querySelectorAll(".plan-step-row").forEach((rEl) => {
        const i = Number(rEl.dataset.sidx);
        if (!dp.steps[i]) return;
        dp.steps[i].side = rEl.querySelector(".step-inp-side").value;
        dp.steps[i].shares = parseFloat(rEl.querySelector(".step-inp-shares").value || "0");
        dp.steps[i].target_price_eur = parseFloat(rEl.querySelector(".step-inp-price").value || "0");
        dp.steps[i].order_placed = rEl.querySelector(".step-inp-placed").checked;
        dp.steps[i].note = rEl.querySelector(".step-inp-note").value;
      });
    };

    tbody.querySelectorAll(".step-inp-side, .step-inp-shares, .step-inp-price, .step-inp-placed, .step-inp-note").forEach((inp) => {
      inp.addEventListener("change", () => {
        syncInputsToDraft();
        renderDepotFullTable();
      });
    });

    tbody.querySelectorAll(".pct-qbtn").forEach((qb) => {
      qb.addEventListener("click", () => {
        syncInputsToDraft();
        const i = Number(qb.dataset.sidx);
        const pct = parseFloat(qb.dataset.pct);
        if (activeH && dp.steps[i]) {
          dp.steps[i].shares = pct >= 0.99 ? activeH.shares : Math.max(1, Math.round(activeH.shares * pct * 100) / 100);
          renderDepotFullTable();
        }
      });
    });

    tbody.querySelectorAll(".step-btn-remove").forEach((rb) => {
      rb.addEventListener("click", () => {
        syncInputsToDraft();
        dp.steps.splice(Number(rb.dataset.sidx), 1);
        renderDepotFullTable();
      });
    });

    document.getElementById("btnAddSellStep")?.addEventListener("click", () => {
      syncInputsToDraft();
      const mult = 1.10 + dp.steps.filter((s) => s.side === "SELL").length * 0.10;
      const defSh = activeH ? Math.max(1, Math.round(activeH.shares * 0.25 * 100) / 100) : 10;
      if (dp.action === "HOLD") dp.action = "SELL";
      dp.steps.push({ side: "SELL", shares: defSh, target_price_eur: Number((baseP * mult).toFixed(2)), order_placed: false, note: `Sell Step ${dp.steps.length + 1}` });
      renderDepotFullTable();
    });

    document.getElementById("btnAddBuyStep")?.addEventListener("click", () => {
      syncInputsToDraft();
      const mult = 0.93 - dp.steps.filter((s) => s.side === "BUY").length * 0.06;
      const defSh = activeH ? Math.max(1, Math.round(activeH.shares * 0.25 * 100) / 100) : 10;
      if (dp.action === "HOLD") dp.action = "REBUY";
      else if (dp.action === "SELL") dp.action = "SELL_REBUY";
      dp.steps.push({ side: "BUY", shares: defSh, target_price_eur: Number((baseP * Math.max(0.5, mult)).toFixed(2)), order_placed: false, note: `Rebuy Step ${dp.steps.length + 1}` });
      renderDepotFullTable();
    });

    document.getElementById("btnAddStopStep")?.addEventListener("click", () => {
      syncInputsToDraft();
      const defSh = activeH ? activeH.shares : 10;
      dp.steps.push({ side: "STOP", shares: defSh, target_price_eur: Number((baseP * 0.90).toFixed(2)), order_placed: false, note: "Stop-Loss" });
      renderDepotFullTable();
    });

    document.getElementById("btnAutoChartSteps")?.addEventListener("click", async (ev) => {
      if (!activeH) return;
      syncInputsToDraft();
      const btnEl = ev.currentTarget;
      btnEl.disabled = true;
      try {
        const r = await fetch(`/api/ticker/${encodeURIComponent(activeH.ticker)}?currency_mode=EUR&strategy=position`);
        if (!r.ok) return;
        const ta = await r.json();
        const newSteps = [];
        const wantSell = dp.action === "SELL" || dp.action === "SELL_REBUY" || dp.action === "HOLD";
        const wantBuy = dp.action === "REBUY" || dp.action === "SELL_REBUY";

        if (wantSell && ta.resistances && ta.resistances.length) {
          const resList = ta.resistances.slice(0, 3);
          const sellPool = Math.max(1, Math.round(activeH.shares * 0.5));
          const perStep = Math.max(1, Math.floor(sellPool / resList.length));
          resList.forEach((rz, idx) => {
            const qty = idx === resList.length - 1 ? Math.max(1, sellPool - perStep * idx) : perStep;
            newSteps.push({
              side: "SELL",
              shares: qty,
              target_price_eur: Number((rz.zone_low * 0.996).toFixed(2)),
              order_placed: false,
              note: `Front-Run Widerstand ${idx + 1} (${rz.strength_score}%)`,
            });
          });
          if (dp.action === "HOLD") dp.action = "SELL";
        }

        if (wantBuy && ta.buy_zones && ta.buy_zones.length) {
          ta.buy_zones.slice(0, 2).forEach((bz) => {
            newSteps.push({
              side: "BUY",
              shares: Math.max(1, Math.round(activeH.shares * 0.25)),
              target_price_eur: Number(bz.entry_price.toFixed(2)),
              order_placed: false,
              note: `Kaufzone ${bz.rank} (CRV ${bz.rr_ratio.toFixed(1)}:1)`,
            });
          });
        }

        if (newSteps.length) {
          dp.steps = newSteps;
          renderDepotFullTable();
        }
      } finally {
        btnEl.disabled = false;
      }
    });

    document.getElementById("btnCancelPlanEdit")?.addEventListener("click", () => {
      state.expandedPlanIsin = null;
      state.draftPlan = null;
      renderDepotFullTable();
    });

    document.getElementById("btnResetPlanHold")?.addEventListener("click", async () => {
      await fetch(`/api/portfolio/plan/${encodeURIComponent(dp.isin)}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ticker: dp.ticker, action: "HOLD", notes: "", steps: [] }),
      });
      state.expandedPlanIsin = null;
      state.draftPlan = null;
      await loadPortfolio();
    });

    document.getElementById("btnSavePlanSteps")?.addEventListener("click", async () => {
      syncInputsToDraft();
      const autoAction = dp.action === "HOLD" && dp.steps.length
        ? (dp.steps.some((s) => s.side === "SELL") && dp.steps.some((s) => s.side === "BUY")
            ? "SELL_REBUY"
            : (dp.steps.some((s) => s.side === "BUY") ? "REBUY" : "SELL"))
        : dp.action;

      await fetch(`/api/portfolio/plan/${encodeURIComponent(dp.isin)}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ticker: dp.ticker,
          action: autoAction,
          notes: dp.notes,
          steps: dp.steps,
        }),
      });
      state.expandedPlanIsin = null;
      state.draftPlan = null;
      await loadPortfolio();
      if (state.selectedSymbol && activeH && state.selectedSymbol.toUpperCase() === activeH.ticker.toUpperCase()) {
        await loadTicker(state.selectedSymbol);
      }
    });
  }

  tbody.querySelectorAll(".btn-open-chart").forEach((btn) => {
    btn.addEventListener("click", () => openSymbolInChartRadar(btn.dataset.sym));
  });

  tbody.querySelectorAll(".btn-edit-row").forEach((btn) => {
    btn.addEventListener("click", () => {
      const h = state.portfolio.holdings.find((x) => x.isin === btn.dataset.isin);
      if (!h) return;
      document.getElementById("depotEditDrawer").classList.remove("hidden");
      document.getElementById("edIsin").value = h.isin;
      document.getElementById("edTicker").value = h.ticker;
      document.getElementById("edName").value = h.name;
      document.getElementById("edShares").value = h.shares;
      document.getElementById("edBuyIn").value = h.buy_in_eur;
      document.getElementById("edType").value = h.asset_type === "ETF" ? "ETF" : "STOCK";
      document.getElementById("depotWorkspace").scrollTo({ top: 0, behavior: "smooth" });
    });
  });

  tbody.querySelectorAll(".btn-del-row").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const isin = btn.dataset.isin;
      await fetch(`/api/portfolio/holding/${encodeURIComponent(isin)}`, { method: "DELETE" });
      state.simSelectedIsins.delete(isin);
      await loadPortfolio();
      await loadPortfolioHistory();
    });
  });

  // Inline Comment / Wave Field Auto-Save
  tbody.querySelectorAll(".plan-inline-note").forEach((inp) => {
    inp.addEventListener("change", async () => {
      const isin = inp.dataset.isin;
      const ticker = inp.dataset.ticker;
      const notes = inp.value.trim();
      const r = await fetch(`/api/portfolio/plan/${encodeURIComponent(isin)}/notes`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ notes, ticker }),
      });
      if (r.ok) {
        const h = state.portfolio.holdings.find((x) => x.isin === isin);
        if (h) h.plan_notes = notes;
        inp.classList.add("saved-flash");
        setTimeout(() => inp.classList.remove("saved-flash"), 900);
        renderDepotFullTable();
      }
    });
  });
}

/* 6. BUY-WISHLIST & REBUY TARGET ZONES TABLE (90% CORE + 10% SPECULATIVE SLOTS) */
function renderWishlistTable() {
  const pf = state.portfolio;
  const tbody = document.getElementById("wishlistTableBody");
  const chipsEl = document.getElementById("wishlistSummaryChips");
  const kpiGrid = document.getElementById("wishlistKpiGrid");
  if (!tbody) return;
  const de = state.lang === "de";
  const allItems = (pf && pf.wishlist) || [];

  const inZoneCnt = allItems.filter((w) => w.z1_status === "IN_ZONE").length;
  const nearCnt = allItems.filter((w) => w.z1_status === "NEAR").length;
  const totBudget = allItems.reduce((s, w) => s + (w.target_budget_eur || 0), 0);
  const newCnt = allItems.filter((w) => w.intent === "NEW").length;
  const addCnt = allItems.filter((w) => w.intent === "ADD").length;
  const specCnt = allItems.filter((w) => w.intent === "SPEC").length;

  if (kpiGrid) {
    kpiGrid.innerHTML = `
      <div class="kpi-card">
        <div class="kpi-label"><span>${de ? "WISHLIST-KANDIDATEN" : "WISHLIST ITEMS"}</span> <span>RADAR</span></div>
        <div class="kpi-val">${allItems.length}</div>
        <div class="kpi-sub">${newCnt} ${de ? "Neu" : "New"} · ${addCnt} ${de ? "Nachkauf" : "Top-Up"} · ${specCnt} ${de ? "10% Zocker" : "Spec"}</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>${de ? "JETZT IN KAUFZONE" : "IN BUY ZONE NOW"}</span> <span>SIGNAL</span></div>
        <div class="kpi-val text-success">${inZoneCnt}</div>
        <div class="kpi-sub">${nearCnt} ${de ? "weitere Kandidaten ≤ 4% vor Zone 1" : "more within 4% of Zone 1"}</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>${de ? "SUMME ZIEL-BUDGETS" : "TOTAL TARGET BUDGET"}</span> <span>WATCHPOOL</span></div>
        <div class="kpi-val">${fmtEur(totBudget)}</div>
        <div class="kpi-sub">${de ? "Beobachtungs-Budgets (0 € Cash blockiert in TR!)" : "Watched target budgets (0 € cash blocked)"}</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>${de ? "AKTUELLES DEPOT-CASH" : "BROKER CASH"}</span> <span>LIQUID</span></div>
        <div class="kpi-val">${fmtEur((pf && pf.cash_eur) || 0)}</div>
        <div class="kpi-sub">${de ? "Verfügbares Verrechnungskonto" : "Available cash balance"}</div>
      </div>
    `;
  }

  if (chipsEl) {
    chipsEl.innerHTML = `
      <span class="metric-chip">${de ? "Kandidaten" : "Items"}: <strong>${allItems.length}</strong></span>
      <span class="metric-chip">${de ? "Ziel-Budget gesamt" : "Target Budget"}: <strong>${fmtEur(totBudget)}</strong></span>
      <span class="metric-chip">${de ? "Jetzt in Kaufzone" : "In Buy Zone"}: <strong class="text-success">${inZoneCnt}</strong>${nearCnt ? ` (+${nearCnt} ${de ? "nah" : "near"})` : ""}</span>
    `;
  }

  const filtered = allItems.filter((w) => {
    if (state.wishlistFilter === "NEW" && w.intent !== "NEW") return false;
    if (state.wishlistFilter === "ADD" && w.intent !== "ADD") return false;
    if (state.wishlistFilter === "SPEC" && w.intent !== "SPEC") return false;
    if (state.wishlistFilter === "ACTIVE" && w.z1_status === "WAIT") return false;
    return true;
  });

  if (!filtered.length) {
    tbody.innerHTML = `<tr><td colspan="8" class="empty-state">${de ? "Keine Wishlist-Einträge in diesem Filter — oben Ticker eingeben und mit Auto-Kaufzonen anlegen." : "No wishlist entries for this filter."}</td></tr>`;
    return;
  }

  const intentLabel = (it) => {
    if (it === "ADD") return de ? "➕ NACHKAUF (90% CORE)" : "➕ CORE TOP-UP";
    if (it === "SPEC") return de ? "🎲 10% ZOCKER-SLOT" : "🎲 10% SPEC SLOT";
    return de ? "🚀 NEU-EINSTIEG" : "🚀 NEW ENTRY";
  };

  const zStatLabel = (w) => {
    const dTxt = fmtPct(w.distance_to_z1_pct);
    if (w.z1_status === "IN_ZONE") return `<span class="zstat-pill zstat-IN_ZONE">🟢 ${de ? "IN KAUFZONE" : "IN ZONE"} (${dTxt})</span>`;
    if (w.z1_status === "NEAR") return `<span class="zstat-pill zstat-NEAR">🟠 ${de ? "FAST DA" : "NEAR"} (${dTxt})</span>`;
    return `<span class="zstat-pill zstat-WAIT">⏳ ${dTxt}</span>`;
  };

  tbody.innerHTML = filtered
    .map((w) => {
      const dayCls = w.day_change_pct >= 0 ? "text-success" : "text-danger";
      const ownedTxt = w.owned_shares > 0
        ? `<span class="text-success" style="font-weight:600;">${de ? "Bestand" : "Owned"}: ${w.owned_shares} Stk. (${fmtEur(w.owned_value_eur)} · BI ${fmtEur(w.owned_buy_in_eur)})</span>`
        : `<span class="muted">${de ? "Noch 0 Stk. im Depot" : "0 shares owned"}</span>`;

      return `
        <tr data-wsym="${escapeXml(w.symbol)}">
          <td>
            <div class="sec-cell-main">
              <span class="intent-pill intent-${w.intent}">${intentLabel(w.intent)}</span>
              <span class="sec-chart-link" data-open-chart="${escapeXml(w.symbol)}" title="Chart &amp; CRV Radar öffnen">${escapeXml(w.name)} <span class="chart-jump-ico">↗</span></span>
            </div>
            <div class="sec-cell-sub">
              <strong class="sec-chart-link" data-open-chart="${escapeXml(w.symbol)}">${escapeXml(w.display_symbol || w.symbol)}</strong>${w.display_symbol && w.display_symbol !== w.symbol ? ` <span class="muted">(${escapeXml(w.symbol)})</span>` : ""}
              ${w.theme ? ` · <span>${escapeXml(w.theme)}</span>` : ""} · ${ownedTxt}
            </div>
          </td>
          <td class="num">
            <div><strong>${w.current_price_eur > 0 ? fmtEur(w.current_price_eur) : "--"}</strong></div>
            <div class="${dayCls}" style="font-size:11px;">${fmtPct(w.day_change_pct)}</div>
          </td>
          <td class="num">
            <input type="number" step="100" class="wl-num-inp wl-edit-budget" data-wsym="${escapeXml(w.symbol)}" value="${w.target_budget_eur}" />
            <div class="sec-cell-sub">${w.est_shares_z1 > 0 ? `≈ ${w.est_shares_z1} Stk.` : "--"}</div>
          </td>
          <td>
            <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
              <span style="font-size:11px;" class="muted">Limit 1:</span>
              <input type="number" step="0.01" class="wl-num-inp wl-edit-lim1" data-wsym="${escapeXml(w.symbol)}" value="${w.limit1_eur}" />
              ${zStatLabel(w)}
            </div>
            <div class="sec-cell-sub">Zone 1: <strong>${fmtEur(w.zone1_low_eur)} – ${fmtEur(w.zone1_high_eur)}</strong></div>
          </td>
          <td>
            <div style="display:flex;align-items:center;gap:6px;">
              <span style="font-size:11px;" class="muted">Limit 2:</span>
              <input type="number" step="0.01" class="wl-num-inp wl-edit-lim2" data-wsym="${escapeXml(w.symbol)}" value="${w.limit2_eur}" />
            </div>
            <div class="sec-cell-sub">Zone 2: ${fmtEur(w.zone2_low_eur)} – ${fmtEur(w.zone2_high_eur)}</div>
          </td>
          <td>
            <div style="display:flex;align-items:center;gap:4px;flex-wrap:wrap;">
              <span style="font-size:10.5px;" class="text-danger">SL:</span>
              <input type="number" step="0.01" class="wl-num-inp wl-edit-sl" style="width:68px;" data-wsym="${escapeXml(w.symbol)}" value="${w.stop_loss_eur}" />
              <span style="font-size:10.5px;" class="text-success">TP:</span>
              <input type="number" step="0.01" class="wl-num-inp wl-edit-tp" style="width:68px;" data-wsym="${escapeXml(w.symbol)}" value="${w.target_sell_eur}" />
            </div>
            <div class="sec-cell-sub">${w.rr_est > 0 ? `CRV: <strong class="text-success">${w.rr_est.toFixed(1)} : 1</strong>` : (de ? "SL + TP für CRV" : "Set SL + TP")}</div>
          </td>
          <td>
            <input type="text" class="plan-inline-note wl-edit-notes" data-wsym="${escapeXml(w.symbol)}" value="${escapeXml(w.notes || "")}" placeholder="${de ? "Kaufplan / Tranchen / Quelle..." : "Entry plan..."}" />
          </td>
          <td>
            <div class="row-actions">
              <button type="button" class="btn btn-xs btn-ghost wl-btn-autofill" data-wsym="${escapeXml(w.symbol)}" title="EUR-Kaufzonen neu aus Chart berechnen">↻ Zonen</button>
              <button type="button" class="btn btn-xs btn-primary wl-btn-chart" data-wsym="${escapeXml(w.symbol)}">Chart ↗</button>
              <button type="button" class="btn btn-xs btn-ghost wl-btn-del" data-wsym="${escapeXml(w.symbol)}">×</button>
            </div>
          </td>
        </tr>
      `;
    })
    .join("");

  const saveWishlistRow = async (sym) => {
    const item = allItems.find((x) => x.symbol === sym);
    if (!item) return;
    const tr = tbody.querySelector(`tr[data-wsym="${CSS.escape(sym)}"]`);
    if (!tr) return;
    const payload = {
      symbol: item.symbol,
      name: item.name,
      intent: item.intent,
      theme: item.theme,
      target_budget_eur: parseFloat(tr.querySelector(".wl-edit-budget")?.value || "0"),
      zone1_low_eur: item.zone1_low_eur,
      zone1_high_eur: item.zone1_high_eur,
      limit1_eur: parseFloat(tr.querySelector(".wl-edit-lim1")?.value || "0"),
      zone2_low_eur: item.zone2_low_eur,
      zone2_high_eur: item.zone2_high_eur,
      limit2_eur: parseFloat(tr.querySelector(".wl-edit-lim2")?.value || "0"),
      stop_loss_eur: parseFloat(tr.querySelector(".wl-edit-sl")?.value || "0"),
      target_sell_eur: parseFloat(tr.querySelector(".wl-edit-tp")?.value || "0"),
      notes: tr.querySelector(".wl-edit-notes")?.value || "",
      auto_zones: false,
    };
    await fetch("/api/portfolio/wishlist", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    await loadPortfolio();
  };

  tbody.querySelectorAll(".wl-edit-budget, .wl-edit-lim1, .wl-edit-lim2, .wl-edit-sl, .wl-edit-tp, .wl-edit-notes").forEach((inp) => {
    inp.addEventListener("change", () => saveWishlistRow(inp.dataset.wsym));
  });
  tbody.querySelectorAll(".wl-btn-autofill").forEach((btn) => {
    btn.addEventListener("click", async () => {
      btn.disabled = true;
      try {
        await fetch(`/api/portfolio/wishlist/${encodeURIComponent(btn.dataset.wsym)}/autofill`, { method: "POST" });
        await loadPortfolio();
      } finally {
        btn.disabled = false;
      }
    });
  });
  tbody.querySelectorAll(".wl-btn-chart").forEach((btn) => {
    btn.addEventListener("click", () => openSymbolInChartRadar(btn.dataset.wsym));
  });
  tbody.querySelectorAll(".wl-btn-del").forEach((btn) => {
    btn.addEventListener("click", async () => {
      await fetch(`/api/portfolio/wishlist/${encodeURIComponent(btn.dataset.wsym)}`, { method: "DELETE" });
      await loadPortfolio();
    });
  });
}

/* ============================================================================
   VIEW 3: CHRONOLOGICAL ORDER & EXECUTION SCHEDULE WORKSPACE
   ============================================================================ */
function formatGermanDateHeading(isoDate, de) {
  if (!isoDate) return de ? "Ohne festes Datum" : "Unscheduled";
  const d = new Date(`${isoDate}T12:00:00`);
  if (Number.isNaN(d.getTime())) return isoDate;
  return d.toLocaleDateString(de ? "de-DE" : "en-US", {
    weekday: "long",
    day: "2-digit",
    month: "2-digit",
    year: "numeric",
  });
}

function renderScheduleWorkspace() {
  const pf = state.portfolio;
  const kpiGrid = document.getElementById("planKpiGrid");
  const tbody = document.getElementById("scheduleTableBody");
  if (!pf || !tbody) return;
  const de = state.lang === "de";
  const allSched = pf.schedule || [];

  const wealth = pf.total_wealth_eur || 0;
  const core90 = wealth * 0.9;
  const spec10 = wealth * 0.1;
  const openItems = allSched.filter((s) => s.status !== "DONE");
  const activeOrders = allSched.filter((s) => s.status === "ORDER_ACTIVE");
  const doneItems = allSched.filter((s) => s.status === "DONE");
  const directSellTotal = openItems
    .filter((s) => s.order_type === "SELL")
    .reduce((acc, s) => acc + (s.est_total_eur || 0), 0);
  const limitSellTotal = openItems
    .filter((s) => s.order_type === "LIMIT_SELL")
    .reduce((acc, s) => acc + (s.est_total_eur || 0), 0);
  const directBuyTotal = openItems
    .filter((s) => s.order_type === "BUY")
    .reduce((acc, s) => acc + (s.est_total_eur || 0), 0);
  const dipBuyTotal = openItems
    .filter((s) => s.order_type === "LIMIT_BUY")
    .reduce((acc, s) => acc + (s.est_total_eur || 0), 0);
  const curCash = pf.cash_eur || 0;
  const projImmediateCash = curCash + directSellTotal - directBuyTotal;

  if (kpiGrid) {
    kpiGrid.innerHTML = `
      <div class="kpi-card">
        <div class="kpi-label"><span>90% STRUKTUR-DEPOT</span> <span>CORE</span></div>
        <div class="kpi-val">${fmtEur(core90)}</div>
        <div class="kpi-sub">Langfrist-Basis (${fmtEur(spec10)} max. 10% Zocker-Sleeve)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>1. SOFORT-VERKÄUFE</span> <span>WELLE A/B/C</span></div>
        <div class="kpi-val text-danger">${fmtEur(directSellTotal)}</div>
        <div class="kpi-sub">Direkte Exits Dez/Jan (+ ${fmtEur(curCash)} Cash im Depot)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>2. SOFORT-KÄUFE</span> <span>JANUAR-REINVEST</span></div>
        <div class="kpi-val text-success">${fmtEur(directBuyTotal)}</div>
        <div class="kpi-sub">Direkte ETF-/Basis-Aufstockung Anfang Januar</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>ZIEL-CASH NACH UMBAU</span> <span>RESERVE</span></div>
        <div class="kpi-val">${fmtEur(projImmediateCash)}</div>
        <div class="kpi-sub">${de ? "Aus Bestandscash + Sofort-Umbau · 🔔 Dip-Alarme:" : "From cash + direct rebalance · 🔔 Dip alarms:"} <strong>${fmtEur(dipBuyTotal)}</strong></div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>BEDINGTE LIMIT-SELLS</span> <span>OBERE ZIELE</span></div>
        <div class="kpi-val" style="color:var(--amber);">${fmtEur(limitSellTotal)}</div>
        <div class="kpi-sub">${de ? "Löst erst an oberen Widerstandszonen aus (bei Treffer Re-Invest)" : "Triggers only at upper resistance targets"}</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>ORDER-FORTSCHRITT</span> <span>STATUS</span></div>
        <div class="kpi-val">${doneItems.length} / ${allSched.length}</div>
        <div class="kpi-sub">Offen: <strong>${openItems.length}</strong> · In TR aktiv: <strong>${activeOrders.length}</strong></div>
      </div>
    `;
  }

  // Dynamic Wave filter pills in Plan Tab
  const dynWrap = document.getElementById("dynamicSchedWavePills");
  if (dynWrap) {
    const wMap = new Map();
    allSched.forEach((s) => {
      const w = (s.wave || "").trim();
      if (w) wMap.set(w, (wMap.get(w) || 0) + 1);
    });
    dynWrap.innerHTML = Array.from(wMap.entries())
      .map(([w, cnt]) => {
        const fk = `SWAVE:${w}`;
        return `<button type="button" class="filter-pill dyn-swave-pill ${state.scheduleFilter === fk ? "active" : ""}" data-sfilter="${escapeXml(fk)}">${escapeXml(w)} (${cnt})</button>`;
      })
      .join("");
    dynWrap.querySelectorAll(".dyn-swave-pill").forEach((b) => {
      b.addEventListener("click", () => {
        state.scheduleFilter = b.dataset.sfilter;
        document.querySelectorAll("#planFilterPills .filter-pill").forEach((x) => x.classList.toggle("active", x === b));
        renderScheduleWorkspace();
      });
    });
  }

  const q = state.scheduleSearch.trim().toLowerCase();
  const filtered = allSched.filter((s) => {
    if (state.scheduleFilter === "OPEN" && s.status === "DONE") return false;
    if (state.scheduleFilter === "ACTIVE" && s.status !== "ORDER_ACTIVE") return false;
    if (state.scheduleFilter === "DONE" && s.status !== "DONE") return false;
    if (state.scheduleFilter === "SELLS" && !s.order_type.includes("SELL")) return false;
    if (state.scheduleFilter === "BUYS" && !s.order_type.includes("BUY") && s.order_type !== "SPARPLAN") return false;
    if (state.scheduleFilter.startsWith("SWAVE:") && s.wave !== state.scheduleFilter.slice(6)) return false;

    if (q) {
      const hay = `${s.exec_date} ${s.time_window} ${s.wave} ${s.order_type} ${s.symbol} ${s.display_symbol} ${s.name} ${s.notes}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  if (!filtered.length) {
    tbody.innerHTML = `<tr><td colspan="9" class="empty-state">${de ? "Keine Orders in diesem Filter." : "No scheduled orders in this filter."}</td></tr>`;
    return;
  }

  const otypeLabel = (ot) => {
    const map = de
      ? { SELL: "🔴 DIREKT-VERKAUF", LIMIT_SELL: "🟠 TR LIMIT-SELL", BUY: "🟢 DIREKT-KAUF", LIMIT_BUY: "🎯 TR LIMIT-BUY", SPARPLAN: "🔄 SPARPLAN" }
      : { SELL: "🔴 SELL", LIMIT_SELL: "🟠 LIMIT SELL", BUY: "🟢 BUY", LIMIT_BUY: "🎯 LIMIT BUY", SPARPLAN: "🔄 SAVINGS PLAN" };
    return map[ot] || ot;
  };

  let lastDate = null;
  const htmlRows = [];
  filtered.forEach((s) => {
    if (s.exec_date !== lastDate) {
      lastDate = s.exec_date;
      const dayCount = filtered.filter((x) => x.exec_date === lastDate).length;
      htmlRows.push(`
        <tr class="sched-group-tr">
          <td colspan="9">📅 ${escapeXml(formatGermanDateHeading(s.exec_date, de))} <span class="muted" style="font-weight:500;margin-left:8px;">(${dayCount} ${dayCount === 1 ? "Order / Aktion" : "Orders / Aktionen"})</span></td>
        </tr>
      `);
    }

    const wt = extractWaveTag(s.wave) || { label: s.wave || "--", cls: "wave-CORE" };
    const distCls = Math.abs(s.distance_pct) <= 3.5 ? "text-success" : "muted";
    const qtyPriceTxt = s.shares > 0
      ? `${s.shares} Stk. × <input type="number" step="0.01" class="wl-num-inp sc-edit-price" data-sid="${s.id}" value="${s.target_price_eur}" />`
      : `${fmtEur(s.budget_eur)} (${de ? "Budget" : "Budget"})`;

    htmlRows.push(`
      <tr class="sched-row-${s.status}" data-sid="${s.id}">
        <td>
          <select class="sched-status-sel st-${s.status}" data-sid="${s.id}">
            <option value="PENDING" ${s.status === "PENDING" ? "selected" : ""}>⏳ ${de ? "Offen" : "Pending"}</option>
            <option value="ORDER_ACTIVE" ${s.status === "ORDER_ACTIVE" ? "selected" : ""}>📌 ${de ? "In TR aktiv" : "Order Live"}</option>
            <option value="DONE" ${s.status === "DONE" ? "selected" : ""}>✓ ${de ? "Erledigt" : "Done"}</option>
          </select>
        </td>
        <td>
          <input type="date" class="input sc-edit-date" data-sid="${s.id}" value="${escapeXml(s.exec_date)}" style="padding:2px 5px;font-size:11.5px;width:126px;font-family:'JetBrains Mono',monospace;" />
          ${s.time_window ? `<div class="sec-cell-sub">⏰ ${escapeXml(s.time_window)}</div>` : ""}
        </td>
        <td><span class="wave-badge ${wt.cls}">${escapeXml(s.wave || "--")}</span></td>
        <td><span class="otype-badge otype-${s.order_type}">${otypeLabel(s.order_type)}</span></td>
        <td>
          <div class="sec-cell-main">
            <span class="sec-chart-link" data-open-chart="${escapeXml(s.symbol)}" title="Chart &amp; CRV Radar öffnen">${escapeXml(s.name)} <span class="chart-jump-ico">↗</span></span>
          </div>
          <div class="sec-cell-sub"><strong class="sec-chart-link" data-open-chart="${escapeXml(s.symbol)}">${escapeXml(s.display_symbol || s.symbol)}</strong>${s.stop_loss_eur > 0 ? ` · <span class="text-danger">SL: ${fmtEur(s.stop_loss_eur)}</span>` : ""}</div>
        </td>
        <td class="num">
          <div>${qtyPriceTxt}</div>
          <div class="sec-cell-sub">Volumen: <strong>${fmtEur(s.est_total_eur)}</strong></div>
        </td>
        <td class="num">
          <div><strong>${s.current_price_eur > 0 ? fmtEur(s.current_price_eur) : "--"}</strong></div>
          <div class="${distCls}" style="font-size:11px;">${s.current_price_eur > 0 && s.target_price_eur > 0 ? `${de ? "Abstand" : "Dist"}: ${fmtPct(s.distance_pct)}` : "--"}</div>
        </td>
        <td>
          <input type="text" class="plan-inline-note sc-edit-notes" data-sid="${s.id}" value="${escapeXml(s.notes || "")}" />
        </td>
        <td>
          <div class="row-actions">
            <button type="button" class="btn btn-xs btn-primary sc-btn-chart" data-sym="${escapeXml(s.symbol)}">Chart ↗</button>
            <button type="button" class="btn btn-xs btn-ghost sc-btn-del" data-sid="${s.id}">×</button>
          </div>
        </td>
      </tr>
    `);
  });

  tbody.innerHTML = htmlRows.join("");

  tbody.querySelectorAll(".sched-status-sel").forEach((sel) => {
    sel.addEventListener("change", async () => {
      await fetch(`/api/portfolio/schedule/${sel.dataset.sid}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ status: sel.value }),
      });
      await loadPortfolio();
    });
  });
  tbody.querySelectorAll(".sc-edit-price").forEach((inp) => {
    inp.addEventListener("change", async () => {
      await fetch(`/api/portfolio/schedule/${inp.dataset.sid}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ target_price_eur: parseFloat(inp.value || "0") }),
      });
      await loadPortfolio();
    });
  });
  tbody.querySelectorAll(".sc-edit-date").forEach((inp) => {
    inp.addEventListener("change", async () => {
      await fetch(`/api/portfolio/schedule/${inp.dataset.sid}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ exec_date: inp.value }),
      });
      await loadPortfolio();
    });
  });
  tbody.querySelectorAll(".sc-edit-notes").forEach((inp) => {
    inp.addEventListener("change", async () => {
      await fetch(`/api/portfolio/schedule/${inp.dataset.sid}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ notes: inp.value }),
      });
      inp.classList.add("saved-flash");
      setTimeout(() => inp.classList.remove("saved-flash"), 900);
    });
  });
  tbody.querySelectorAll(".sc-btn-chart").forEach((btn) => {
    btn.addEventListener("click", () => openSymbolInChartRadar(btn.dataset.sym));
  });
  tbody.querySelectorAll(".sc-btn-del").forEach((btn) => {
    btn.addEventListener("click", async () => {
      await fetch(`/api/portfolio/schedule/${btn.dataset.sid}`, { method: "DELETE" });
      await loadPortfolio();
    });
  });
}

/* ============================================================================
   VIEW 4: MULTI-SOURCE DEPOT NEWS & MCP AGENT REPORT WORKSPACE
   ============================================================================ */
async function loadDepotNews() {
  const grid = document.getElementById("depotNewsGrid");
  const strip = document.getElementById("newsEarningsStrip");
  const btn = document.getElementById("btnRefreshDepotNews");
  if (btn) btn.disabled = true;
  if (grid) grid.innerHTML = `<div class="empty-state">Scanne Live-Schlagzeilen über Google News RSS &amp; Yahoo Finance...</div>`;
  try {
    const params = new URLSearchParams({
      scope: state.newsScope,
      lang: state.newsLang,
      limit_tickers: state.newsScope === "all" ? "25" : "15",
      per_ticker: "3",
    });
    const res = await fetch(`/api/portfolio/news?${params}`);
    if (!res.ok) return;
    state.depotNewsData = await res.json();
    renderDepotNewsWorkspace();
  } finally {
    if (btn) btn.disabled = false;
  }
}

function renderDepotNewsWorkspace() {
  const data = state.depotNewsData;
  const grid = document.getElementById("depotNewsGrid");
  const strip = document.getElementById("newsEarningsStrip");
  const pre = document.getElementById("newsBriefingPre");
  const symSel = document.getElementById("newsSymbolSelect");
  if (!data || !grid) return;

  const feed = data.news_feed || { articles: [], upcoming_earnings: [], sources_used: [] };
  if (pre) pre.textContent = data.markdown_report || "";

  // Populate Ticker Dropdown
  if (symSel) {
    const prev = state.newsSymbolFilter;
    const seen = new Map();
    (feed.articles || []).forEach((a) => {
      if (!seen.has(a.symbol)) seen.set(a.symbol, `${a.display_symbol || a.symbol} — ${a.name}`);
    });
    symSel.innerHTML = `<option value="">Alle gescannten Aktien (${seen.size})</option>` +
      Array.from(seen.entries()).map(([sym, lbl]) => `<option value="${escapeXml(sym)}" ${sym === prev ? "selected" : ""}>${escapeXml(lbl)}</option>`).join("");
  }

  // Earnings Strip
  if (strip) {
    const earns = feed.upcoming_earnings || [];
    const srcTxt = `<span class="metric-chip">Quellen: <strong>${escapeXml((feed.sources_used || []).join(" + "))}</strong> (${feed.articles_count || 0} Artikel)</span>`;
    if (!earns.length) {
      strip.innerHTML = `${srcTxt} <span class="muted">Keine unmittelbar bevorstehenden Quartalszahlen in den nächsten 60 Tagen gemeldet.</span>`;
    } else {
      const chips = earns.slice(0, 7).map((e) => {
        const urgent = e.days_to_earnings <= 7 ? `style="border:1px solid var(--red);"` : "";
        return `<span class="metric-chip sec-chart-link" data-open-chart="${escapeXml(e.symbol)}" ${urgent}>📅 <strong>${escapeXml(e.display_symbol)}</strong>: ${e.earnings_date} (<strong>in ${e.days_to_earnings}d</strong>)</span>`;
      }).join("");
      strip.innerHTML = `<div style="display:flex;gap:7px;flex-wrap:wrap;align-items:center;"><strong>Earnings-Radar:</strong> ${chips} ${srcTxt}</div>`;
    }
  }

  const q = state.newsSearch.trim().toLowerCase();
  const articles = (feed.articles || []).filter((a) => {
    if (state.newsTag !== "ALL" && a.tag !== state.newsTag) return false;
    if (state.newsSymbolFilter && a.symbol !== state.newsSymbolFilter) return false;
    if (q && !`${a.title} ${a.name} ${a.display_symbol} ${a.publisher}`.toLowerCase().includes(q)) return false;
    return true;
  });

  if (!articles.length) {
    grid.innerHTML = `<div class="empty-state">Keine passenden News für diesen Filter gefunden.</div>`;
    return;
  }

  grid.innerHTML = articles
    .map((a) => {
      const dayCls = a.day_change_pct >= 0 ? "text-success" : "text-danger";
      const wt = extractWaveTag(a.plan_notes);
      return `
        <article class="dnews-card">
          <div>
            <div class="dnews-top">
              <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
                <strong class="sec-chart-link" data-open-chart="${escapeXml(a.symbol)}" style="font-size:12px;color:var(--text-strong);" title="Chart &amp; CRV Radar öffnen">${escapeXml(a.display_symbol)} <span class="chart-jump-ico">↗</span></strong>
                <span class="${dayCls}" style="font-family:'JetBrains Mono',monospace;font-size:11px;font-weight:600;">${fmtPct(a.day_change_pct)}</span>
                ${a.weight_pct > 0 ? `<span class="muted" style="font-size:11px;">(${a.weight_pct.toFixed(1)}% Depot)</span>` : ""}
                ${wt ? `<span class="wave-badge ${wt.cls}">${escapeXml(wt.label)}</span>` : ""}
              </div>
              <span class="ntag-pill ntag-${a.tag}">${a.tag}</span>
            </div>
            <div style="margin-top:6px;">
              <a href="${escapeXml(a.link || "#")}" target="_blank" rel="noopener noreferrer" class="dnews-title">${escapeXml(a.title)}</a>
            </div>
          </div>
          <div class="dnews-foot">
            <span><strong>${escapeXml(a.publisher)}</strong> · ${escapeXml(a.published_at || "")}</span>
            <button type="button" class="btn btn-xs btn-ghost dn-btn-chart" data-sym="${escapeXml(a.symbol)}">Chart ↗</button>
          </div>
        </article>
      `;
    })
    .join("");

  grid.querySelectorAll(".dn-btn-chart").forEach((btn) => {
    btn.addEventListener("click", () => openSymbolInChartRadar(btn.dataset.sym));
  });
}

/* ============================================================================
   VIEW 5: AUTONOMOUS / ON-DEMAND RADAR-AGENT (ZONE GUARDIAN & CHANCE SCANNER)
   ============================================================================ */
function updateNotifyButtonLabel() {
  const lbl = document.getElementById("lblNotifyBtn");
  if (!lbl || typeof Notification === "undefined") return;
  if (Notification.permission === "granted") {
    lbl.textContent = state.lang === "de" ? "Desktop-Alarm aktiv ✓" : "Alerts ON ✓";
  } else if (Notification.permission === "denied") {
    lbl.textContent = state.lang === "de" ? "Alarm blockiert" : "Alerts Blocked";
  } else {
    lbl.textContent = state.lang === "de" ? "Desktop-Alarm" : "Desktop Alerts";
  }
}

function maybeSendDesktopNotifications(alerts) {
  if (typeof Notification === "undefined" || Notification.permission !== "granted") return;
  const freshHot = (alerts || []).filter((a) => !a.order_placed && a.urgency === "ACTION_NOW");
  freshHot.slice(0, 3).forEach((a) => {
    const key = `${a.symbol}:${a.side}:${a.target_price_eur}`;
    if (state.notifiedAlertKeys.has(key)) return;
    state.notifiedAlertKeys.add(key);
    try {
      const n = new Notification(`🎯 rradar Zielzone: ${a.display_symbol} (${a.side})`, {
        body: `Kurs ${a.current_price_eur.toFixed(2)} € @ Ziel ${a.target_price_eur.toFixed(2)} € (${fmtPct(a.distance_pct)}) — ${a.tr_instruction}`,
      });
      n.onclick = () => {
        window.focus();
        openSymbolInChartRadar(a.symbol);
      };
    } catch (_) {}
  });
}

function setupAgentAutoTimer(minutes) {
  if (state.agentTimerId) {
    clearInterval(state.agentTimerId);
    state.agentTimerId = null;
  }
  state.agentAutoMinutes = Number(minutes) || 0;
  localStorage.setItem("rradar_agent_auto_min", String(state.agentAutoMinutes));
  if (state.agentAutoMinutes > 0) {
    state.agentTimerId = setInterval(() => {
      runRadarAgent(true);
    }, state.agentAutoMinutes * 60 * 1000);
  }
}

async function runRadarAgent(isBackground = false) {
  const btn = document.getElementById("btnRunAgentNow");
  const alertsWrap = document.getElementById("agentAlertsList");
  const oppsWrap = document.getElementById("agentOppsList");
  if (btn && !isBackground) btn.disabled = true;
  if (!isBackground && alertsWrap && !state.agentData) {
    alertsWrap.innerHTML = `<div class="empty-state">Prüfe alle Depot-Marken &amp; Wishlist-Zielzonen...</div>`;
    if (oppsWrap) oppsWrap.innerHTML = `<div class="empty-state">Scanne externe Qualitäts-Leader nach High-CRV-Kaufzonen...</div>`;
  }
  try {
    const params = new URLSearchParams({
      universe: state.agentUniverse,
      strategy: state.strategy === "longterm" ? "longterm" : "position",
      alert_threshold_pct: String(state.agentThresholdPct),
      min_rr: String(state.minRR),
    });
    const res = await fetch(`/api/agent/run?${params}`);
    if (!res.ok) return;
    const data = await res.json();
    state.agentData = data;

    // Update top nav red alert counter
    const navBadge = document.getElementById("navAgentCount");
    const unplacedAlerts = (data.counts?.action_now || 0) + (data.counts?.approaching || 0);
    if (navBadge) {
      navBadge.textContent = String(unplacedAlerts);
      navBadge.classList.toggle("hidden", unplacedAlerts <= 0);
    }

    maybeSendDesktopNotifications(data.alerts || []);
    if (state.view === "agent") {
      renderRadarAgentWorkspace();
    }
  } finally {
    if (btn) btn.disabled = false;
  }
}

async function runRadarAgentAi() {
  const btn = document.getElementById("btnRunAgentAi");
  const out = document.getElementById("agentCommentaryOut");
  if (!state.agentData) {
    await runRadarAgent(false);
  }
  if (!state.agentData) return;
  if (btn) btn.disabled = true;
  if (out) out.textContent = `Generiere taktischen KI-Bericht (${state.orModel})...`;
  try {
    const headers = { "Content-Type": "application/json" };
    if (state.orKey) headers["X-OpenRouter-Key"] = state.orKey;
    const res = await fetch("/api/agent/ai", {
      method: "POST",
      headers,
      body: JSON.stringify({
        agent_data: state.agentData,
        model: state.orModel,
        lang: state.lang,
      }),
    });
    const data = await res.json();
    if (!res.ok) {
      if (out) out.textContent = `Fehler: ${data.detail || "AI request failed"}`;
      return;
    }
    const titleEl = document.getElementById("agentBriefingTitle");
    if (titleEl) titleEl.textContent = `🧠 KI-Taktik (${data.provider} · ${data.model})`;
    if (out) {
      out.classList.remove("muted");
      out.textContent = data.commentary || "";
    }
  } finally {
    if (btn) btn.disabled = false;
  }
}

function renderRadarAgentWorkspace() {
  const data = state.agentData;
  const kpiGrid = document.getElementById("agentKpiGrid");
  const alertsWrap = document.getElementById("agentAlertsList");
  const oppsWrap = document.getElementById("agentOppsList");
  const commOut = document.getElementById("agentCommentaryOut");
  const scanTimeEl = document.getElementById("agentLastScanTime");
  updateNotifyButtonLabel();
  if (!data || !alertsWrap || !oppsWrap) return;
  const de = state.lang === "de";

  if (scanTimeEl) {
    scanTimeEl.textContent = `Letzter Scan: ${data.scanned_at}${state.agentAutoMinutes > 0 ? ` · Auto-Wächter alle ${state.agentAutoMinutes} Min. aktiv` : ""}`;
  }
  if (commOut) {
    commOut.classList.remove("muted");
    commOut.textContent = data.briefing_markdown || "";
  }

  const co = data.cash_overview || {};
  const cnt = data.counts || {};
  if (kpiGrid) {
    kpiGrid.innerHTML = `
      <div class="kpi-card">
        <div class="kpi-label"><span>🔴 JETZT HANDELN</span> <span>TR ORDER</span></div>
        <div class="kpi-val" style="color:var(--accent);">${cnt.action_now || 0}</div>
        <div class="kpi-sub">Zielzone erreicht (≤ 1,5 % Abstand)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>🟠 VORWARNUNGEN</span> <span>≤ ${state.agentThresholdPct}%</span></div>
        <div class="kpi-val" style="color:var(--amber);">${cnt.approaching || 0}</div>
        <div class="kpi-sub">Laufen auf Kauf-/Verkaufszone zu</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>VERFÜGBARES FREIES CASH</span> <span>UNBLOCKED</span></div>
        <div class="kpi-val text-success">${fmtEur(co.free_unblocked_cash_eur || 0)}</div>
        <div class="kpi-sub">Gesamt-Cash: ${fmtEur(co.total_cash_eur || 0)}</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>IN TR GEBLOCKTES CASH</span> <span>LIMIT-BUYS</span></div>
        <div class="kpi-val">${fmtEur(co.blocked_in_tr_orders_eur || 0)}</div>
        <div class="kpi-sub">Durch aktive Kauf-Orders reserviert</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>BEDARF AKUTE KAUFZONEN</span> <span>HEUTE</span></div>
        <div class="kpi-val">${fmtEur(co.needed_for_acute_buys_eur || 0)}</div>
        <div class="kpi-sub">Nur akute Käufe in TR scharfschalten!</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label"><span>🔭 NEUE MARKT-CHANCEN</span> <span>HIGH CRV</span></div>
        <div class="kpi-val text-success">${cnt.new_opportunities || 0}</div>
        <div class="kpi-sub">Externe Leader in / nahe Kaufzone 1</div>
      </div>
    `;
  }

  // 1. Render Alerts List
  const alerts = data.alerts || [];
  if (!alerts.length) {
    alertsWrap.innerHTML = `<div class="empty-state">Aktuell keine Position innerhalb von ±${state.agentThresholdPct} % an einer Zielzone — dein Cash bleibt unverblockt verzinst!</div>`;
  } else {
    alertsWrap.innerHTML = alerts
      .map((a, idx) => {
        const cardCls = a.order_placed ? "urg-PLACED" : `urg-${a.urgency}`;
        const sideCls = a.side === "SELL" ? "otype-SELL" : "otype-BUY";
        const urgBadge = a.order_placed
          ? `<span class="zstat-pill zstat-WAIT">📌 IN TR AKTIV ✓</span>`
          : (a.urgency === "ACTION_NOW"
              ? `<span class="zstat-pill zstat-IN_ZONE">🔴 JETZT IN TR EINSTELLEN</span>`
              : `<span class="zstat-pill zstat-NEAR">🟠 LÄUFT AUF ZONE ZU (${fmtPct(a.distance_pct)})</span>`);

        return `
          <div class="agent-card ${cardCls}">
            <div class="agent-card-top">
              <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap;">
                <span class="otype-badge ${sideCls}">${a.side} ${a.shares ? a.shares + "×" : ""}</span>
                <strong class="sec-chart-link" data-open-chart="${escapeXml(a.symbol)}" style="font-size:13.5px;color:var(--text-strong);">${escapeXml(a.name)} (${escapeXml(a.display_symbol)}) <span class="chart-jump-ico">↗</span></strong>
              </div>
              ${urgBadge}
            </div>
            <div class="agent-card-mid">
              <span>Live: <strong>${fmtEur(a.current_price_eur)}</strong> → Ziel: <strong>${fmtEur(a.target_price_eur)}</strong> (<strong>${fmtPct(a.distance_pct)}</strong>)</span>
              <span>Volumen: <strong>${fmtEur(a.est_value_eur)}</strong>${a.side === "SELL" && a.est_pnl_eur ? ` · G/V: <strong>${fmtEur(a.est_pnl_eur, true)}</strong>` : ""}</span>
            </div>
            <div class="agent-tr-callout">${escapeXml(a.tr_instruction)}</div>
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
              <span class="muted" style="font-size:11px;">${escapeXml(a.note || "")}</span>
              <div style="display:flex;gap:6px;">
                <button type="button" class="btn btn-xs ${a.order_placed ? "btn-ghost" : "btn-primary"} ag-btn-placed" data-aidx="${idx}">
                  ${a.order_placed ? "↺ Als offen markieren" : "📌 Jetzt in TR eingestellt ✓"}
                </button>
                <button type="button" class="btn btn-xs btn-ghost" data-open-chart="${escapeXml(a.symbol)}">Chart ↗</button>
              </div>
            </div>
          </div>
        `;
      })
      .join("");

    alertsWrap.querySelectorAll(".ag-btn-placed").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const a = alerts[Number(btn.dataset.aidx)];
        if (!a) return;
        btn.disabled = true;
        try {
          await fetch("/api/agent/mark-placed", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              symbol: a.symbol,
              side: a.side,
              target_price_eur: a.target_price_eur,
              isin: a.isin,
              schedule_id: a.schedule_id,
              placed: !a.order_placed,
            }),
          });
          await loadPortfolio();
          await runRadarAgent(true);
        } finally {
          btn.disabled = false;
        }
      });
    });
  }

  // 2. Render External Market Opportunities List
  const opps = data.opportunities || [];
  if (!opps.length) {
    oppsWrap.innerHTML = `<div class="empty-state">Keine externen Kandidaten erfüllen aktuell die strengen Kaufzonen- &amp; CRV-Filter.</div>`;
  } else {
    oppsWrap.innerHTML = opps
      .map((o, idx) => {
        const zPill = o.zone_status === "IN_ZONE"
          ? `<span class="zstat-pill zstat-IN_ZONE">🟢 IN KAUFZONE (${fmtPct(o.distance_pct)})</span>`
          : `<span class="zstat-pill zstat-NEAR">🟠 NAHE ZONE (${fmtPct(o.distance_pct)})</span>`;
        const tagsHtml = (o.tags || []).map((tg) => `<span class="sr-tag">${escapeXml(tg)}</span>`).join("");

        return `
          <div class="agent-card opp-${o.zone_status}">
            <div class="agent-card-top">
              <div>
                <strong class="sec-chart-link" data-open-chart="${escapeXml(o.symbol)}" style="font-size:13.5px;color:var(--text-strong);">${escapeXml(o.name)} (${escapeXml(o.display_symbol)}) <span class="chart-jump-ico">↗</span></strong>
                <span class="muted" style="font-size:11px;margin-left:6px;">52W: ${o.drawdown_52w_pct.toFixed(1)}% · RSI ${o.rsi14.toFixed(0)}</span>
              </div>
              ${zPill}
            </div>
            <div class="agent-card-mid">
              <span>Kurs: <strong>${fmtEur(o.last_price_eur)}</strong> · Zone 1: <strong>${fmtEur(o.zone_low_eur)}–${fmtEur(o.zone_high_eur)}</strong></span>
              <strong class="text-success">CRV ${o.rr_ratio.toFixed(2)} : 1 (${o.quality_score}/100)</strong>
            </div>
            <div style="font-size:11.5px;font-family:'JetBrains Mono',monospace;" class="muted">
              Limit: <strong>${fmtEur(o.limit_entry_eur)}</strong> · SL: <span class="text-danger">${fmtEur(o.stop_loss_eur)}</span> · Ziel 2: <span class="text-success">${fmtEur(o.target_2_eur)}</span>
            </div>
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
              <div class="sr-tags">${tagsHtml}</div>
              <div style="display:flex;gap:6px;">
                <button type="button" class="btn btn-xs btn-primary ag-btn-addwl" data-oidx="${idx}">+ Auf Wishlist</button>
                <button type="button" class="btn btn-xs btn-ghost" data-open-chart="${escapeXml(o.symbol)}">Chart ↗</button>
              </div>
            </div>
          </div>
        `;
      })
      .join("");

    oppsWrap.querySelectorAll(".ag-btn-addwl").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const o = opps[Number(btn.dataset.oidx)];
        if (!o) return;
        btn.disabled = true;
        try {
          await fetch("/api/portfolio/wishlist", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              symbol: o.symbol,
              name: o.name,
              intent: "NEW",
              theme: `Radar-Agent Chance (CRV ${o.rr_ratio.toFixed(1)}:1)`,
              target_budget_eur: 2000,
              zone1_low_eur: o.zone_low_eur,
              zone1_high_eur: o.zone_high_eur,
              limit1_eur: o.limit_entry_eur,
              stop_loss_eur: o.stop_loss_eur,
              target_sell_eur: o.target_2_eur,
              notes: `Vom Radar-Agenten entdeckt (${o.rationale_de || ""})`,
              auto_zones: false,
            }),
          });
          btn.textContent = "✓ In Wishlist";
          await loadPortfolio();
        } finally {
          setTimeout(() => runRadarAgent(true), 500);
        }
      });
    });
  }
}

/* ============================================================================
   CHART RADAR FUNCTIONS (TRADINGVIEW + RULER + BUY ZONES + AI + MCP)
   ============================================================================ */
function getSelectedZonePlan(analysis) {
  if (!analysis) return null;
  if (analysis.buy_zones && analysis.buy_zones.length) {
    const found = analysis.buy_zones.find((z) => z.zone_id === state.selectedZoneId);
    if (found) return found;
    return analysis.buy_zones[0];
  }
  const tk = analysis.ticket;
  return {
    zone_id: "TICKET",
    zone_low: tk.entry,
    zone_high: tk.entry,
    entry_price: tk.entry,
    stop_loss: tk.stop_loss,
    target_1: tk.target_1,
    target_2: tk.target_2,
    rr_ratio: tk.rr_ratio,
    breakeven_winrate_pct: tk.breakeven_winrate_pct,
    quality_score: tk.score,
  };
}

function populateModelDropdown(models) {
  state.orModels = models;
  const sel = document.getElementById("orModelSelect");
  sel.innerHTML = "";
  const groups = { Google: [], Anthropic: [], OpenAI: [], Other: [] };
  models.forEach((m) => (groups[m.provider] || groups.Other).push(m));
  Object.entries(groups).forEach(([prov, list]) => {
    if (!list.length) return;
    const og = document.createElement("optgroup");
    og.label = prov === "Google" ? "Google Gemini" : (prov === "Anthropic" ? "Anthropic Claude" : prov);
    list.forEach((m) => {
      const opt = document.createElement("option");
      opt.value = m.id;
      opt.textContent = `${m.label} (${m.id})`;
      og.appendChild(opt);
    });
    sel.appendChild(og);
  });
  if (models.some((m) => m.id === state.orModel)) {
    sel.value = state.orModel;
  } else if (models.length) {
    state.orModel = models[0].id;
    sel.value = state.orModel;
  }
}

function updateMcpDefaultArgs() {
  const toolName = document.getElementById("mcpToolSelect")?.value;
  const sym = state.selectedSymbol || "NVDA";
  let sample = { symbol: sym, strategy: state.strategy, currency_mode: state.currencyMode };
  if (toolName === "rradar_scan_watchlist") {
    sample = { symbols: "NVDA,GOOGL,SYM,9880.HK", strategy: state.strategy, currency_mode: state.currencyMode };
  } else if (toolName === "rradar_backtest_strategy") {
    sample = { symbol: sym, strategy: state.strategy, period: "3y" };
  } else if (toolName === "rradar_check_guardrails_and_news") {
    sample = { symbol: sym, currency_mode: state.currencyMode };
  } else if (toolName === "rradar_get_portfolio_overview") {
    sample = {};
  } else if (toolName === "rradar_get_portfolio_news") {
    sample = { scope: "top", lang: "both", limit_tickers: 12, per_ticker: 3 };
  } else if (toolName === "rradar_generate_depot_news_report") {
    sample = { scope: "top", lang: "both", limit_tickers: 15 };
  } else if (toolName === "rradar_run_radar_agent") {
    sample = { universe: "all_leaders", strategy: "position", alert_threshold_pct: 4.5, min_rr: 2.0 };
  }
  const inp = document.getElementById("mcpArgsInput");
  if (inp) inp.value = JSON.stringify(sample);
}

function clearRuler() {
  state.rulerAnchor = null;
  state.rulerLocked = false;
  document.getElementById("rulerSvg").classList.add("hidden");
  document.getElementById("rulerLabel").classList.add("hidden");
}

function updateRulerOverlay(ptB) {
  const ptA = state.rulerAnchor;
  if (!ptA || !ptB || !state.activeAnalysis) return;

  const svg = document.getElementById("rulerSvg");
  const rect = document.getElementById("rulerRect");
  const line = document.getElementById("rulerLine");
  const lbl = document.getElementById("rulerLabel");

  const x = Math.min(ptA.x, ptB.x);
  const y = Math.min(ptA.y, ptB.y);
  const w = Math.max(Math.abs(ptB.x - ptA.x), 2);
  const h = Math.max(Math.abs(ptB.y - ptA.y), 2);

  const deltaPrice = ptB.price - ptA.price;
  const pct = ptA.price > 0 ? (deltaPrice / ptA.price) * 100.0 : 0.0;
  const isUp = pct >= 0;
  const strokeCol = isUp ? "#10b981" : "#ef4444";
  const fillCol = isUp ? "rgba(16, 185, 129, 0.16)" : "rgba(239, 68, 68, 0.16)";

  rect.setAttribute("x", x);
  rect.setAttribute("y", y);
  rect.setAttribute("width", w);
  rect.setAttribute("height", h);
  rect.setAttribute("fill", fillCol);
  rect.setAttribute("stroke", strokeCol);
  rect.setAttribute("stroke-dasharray", "4 3");

  line.setAttribute("x1", ptA.x);
  line.setAttribute("y1", ptA.y);
  line.setAttribute("x2", ptB.x);
  line.setAttribute("y2", ptB.y);
  line.setAttribute("stroke", strokeCol);
  line.setAttribute("stroke-width", "2");

  const barsDiff = Math.abs(Math.round((ptB.logical ?? 0) - (ptA.logical ?? 0)));
  const curSym = state.activeAnalysis.currency === "EUR" ? "€" : state.activeAnalysis.currency;
  const sign = isUp ? "+" : "";

  lbl.style.borderColor = strokeCol;
  lbl.innerHTML = `<span style="color:${strokeCol};font-size:13.5px;">${sign}${pct.toFixed(2)}%</span> &nbsp;(${sign}${deltaPrice.toFixed(2)} ${curSym} · ${barsDiff} ${t("barsWord")})`;

  const stage = document.getElementById("chartStage");
  const leftPos = Math.min(Math.max(ptB.x + 12, 10), stage.clientWidth - 230);
  const topPos = Math.min(Math.max(ptB.y - 34, 8), stage.clientHeight - 36);
  lbl.style.left = `${leftPos}px`;
  lbl.style.top = `${topPos}px`;

  svg.classList.remove("hidden");
  lbl.classList.remove("hidden");
}

function initCharts() {
  const container = document.getElementById("tvChart");
  mainChart = LightweightCharts.createChart(container, {
    layout: { background: { type: "solid", color: "#111215" }, textColor: "#d6cfc2" },
    grid: { vertLines: { color: "#1e1e22" }, horzLines: { color: "#1e1e22" } },
    crosshair: { mode: LightweightCharts.CrosshairMode.Normal },
    rightPriceScale: { borderColor: "#332f29" },
    timeScale: { borderColor: "#332f29", timeVisible: true, rightOffset: 18 },
  });

  candleSeries = mainChart.addCandlestickSeries({
    upColor: "#22c55e",
    downColor: "#f43f5e",
    borderVisible: false,
    wickUpColor: "#22c55e",
    wickDownColor: "#f43f5e",
  });

  volumeSeries = mainChart.addHistogramSeries({ priceFormat: { type: "volume" }, priceScaleId: "" });
  volumeSeries.priceScale().applyOptions({ scaleMargins: { top: 0.82, bottom: 0 } });

  ema20Series = mainChart.addLineSeries({ color: "#38bdf8", lineWidth: 1, priceLineVisible: false, crosshairMarkerVisible: false });
  ema50Series = mainChart.addLineSeries({ color: "#f59e0b", lineWidth: 1, priceLineVisible: false, crosshairMarkerVisible: false });
  ema200Series = mainChart.addLineSeries({ color: "#a855f7", lineWidth: 2, priceLineVisible: false, crosshairMarkerVisible: false });

  trendCenterSeries = mainChart.addLineSeries({
    color: "rgba(56, 189, 248, 0.85)",
    lineWidth: 2,
    lineStyle: LightweightCharts.LineStyle.Dashed,
    priceLineVisible: false,
    lastValueVisible: false,
    crosshairMarkerVisible: false,
  });
  trendUpperSeries = mainChart.addLineSeries({
    color: "rgba(248, 113, 113, 0.55)",
    lineWidth: 1,
    lineStyle: LightweightCharts.LineStyle.Dotted,
    priceLineVisible: false,
    lastValueVisible: false,
    crosshairMarkerVisible: false,
  });
  trendLowerSeries = mainChart.addLineSeries({
    color: "rgba(52, 211, 153, 0.55)",
    lineWidth: 1,
    lineStyle: LightweightCharts.LineStyle.Dotted,
    priceLineVisible: false,
    lastValueVisible: false,
    crosshairMarkerVisible: false,
  });

  mainChart.subscribeClick((param) => {
    if (!param.point) return;
    const shiftHeld = window._lastShiftKey === true;
    if (!state.measureMode && !shiftHeld) {
      if (state.rulerLocked) clearRuler();
      return;
    }
    const price = candleSeries.coordinateToPrice(param.point.y);
    if (price === null) return;
    const pt = { x: param.point.x, y: param.point.y, price, logical: param.logical };

    if (!state.rulerAnchor || state.rulerLocked) {
      state.rulerAnchor = pt;
      state.rulerLocked = false;
      updateRulerOverlay(pt);
    } else {
      updateRulerOverlay(pt);
      state.rulerLocked = true;
    }
  });

  mainChart.subscribeCrosshairMove((param) => {
    if (!state.rulerAnchor || state.rulerLocked || !param.point) return;
    const price = candleSeries.coordinateToPrice(param.point.y);
    if (price === null) return;
    updateRulerOverlay({ x: param.point.x, y: param.point.y, price, logical: param.logical });
  });

  window.addEventListener("keydown", (e) => {
    if (e.key === "Shift") window._lastShiftKey = true;
    if (e.key === "Escape") {
      clearRuler();
      state.measureMode = false;
      document.getElementById("btnMeasure").classList.remove("active");
    }
  });
  window.addEventListener("keyup", (e) => {
    if (e.key === "Shift") window._lastShiftKey = false;
  });

  new ResizeObserver(() => {
    if (container.clientWidth > 0 && container.clientHeight > 0) {
      mainChart.applyOptions({ width: container.clientWidth, height: container.clientHeight });
      clearRuler();
      scheduleZoneBoxesRedraw();
    }
  }).observe(container);

  mainChart.timeScale().subscribeVisibleLogicalRangeChange(() => {
    scheduleZoneBoxesRedraw();
  });
  container.addEventListener("wheel", () => scheduleZoneBoxesRedraw(), { passive: true });
  container.addEventListener("pointermove", (e) => {
    if (e.buttons) scheduleZoneBoxesRedraw();
  });
}

let _zoneRafPending = false;
function scheduleZoneBoxesRedraw() {
  if (_zoneRafPending) return;
  _zoneRafPending = true;
  requestAnimationFrame(() => {
    _zoneRafPending = false;
    renderZoneBoxesSvg();
  });
}

function timeToLogicalIndex(targetTime, candles) {
  if (!candles || !candles.length) return 0;
  if (targetTime === null || targetTime === undefined) return Math.max(0, candles.length - 55);
  for (let i = 0; i < candles.length; i++) {
    if (candles[i].time >= targetTime) return i;
  }
  return Math.max(0, candles.length - 20);
}

function escapeXml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function renderZoneBoxesSvg() {
  const svg = document.getElementById("zonesSvg");
  const container = document.getElementById("tvChart");
  const a = state.activeAnalysis;
  if (!svg || !container || !mainChart || !candleSeries || !a || !a.candles || !a.candles.length) {
    if (svg) svg.innerHTML = "";
    return;
  }

  const priceAxisW = (mainChart.priceScale("right") && mainChart.priceScale("right").width()) || 66;
  const timeAxisH = (mainChart.timeScale() && mainChart.timeScale().height()) || 28;
  const plotW = Math.max(50, container.clientWidth - priceAxisW);
  const plotH = Math.max(50, container.clientHeight - timeAxisH);

  const showZones = document.getElementById("chkZones")?.checked ?? true;
  const showCrvBox = document.getElementById("chkCrvBox")?.checked ?? true;
  if (!showZones && !showCrvBox) {
    svg.innerHTML = "";
    return;
  }

  const ts = mainChart.timeScale();
  const candles = a.candles;
  const len = candles.length;
  const curSym = a.currency === "EUR" ? "€" : a.currency;

  const coordX = (logicalIdx, fallbackX) => {
    const x = ts.logicalToCoordinate(logicalIdx);
    return x !== null && x !== undefined ? x : fallbackX;
  };

  const xRightZones = Math.min(plotW - 2, coordX(len - 1 + 11, plotW - 16));
  const shapes = [];

  const pushZoneBox = ({ originTime, zLow, zHigh, entryLine, fill, stroke, strokeW, label, badgeBg, textCol, showOriginTick }) => {
    const yHiRaw = candleSeries.priceToCoordinate(zHigh);
    const yLoRaw = candleSeries.priceToCoordinate(zLow);
    if (yHiRaw === null || yLoRaw === null) return;

    let yTop = Math.min(yHiRaw, yLoRaw);
    let boxH = Math.abs(yLoRaw - yHiRaw);
    if (boxH < 10) {
      const mid = (yHiRaw + yLoRaw) * 0.5;
      yTop = mid - 5;
      boxH = 10;
    }
    if (yTop > plotH + 12 || yTop + boxH < -12) return;

    const startIdx = timeToLogicalIndex(originTime, candles);
    const rawX1 = coordX(startIdx, 4);
    const isClampedLeft = rawX1 < 4;
    const x1 = Math.max(3, rawX1);
    const x2 = Math.max(x1 + 24, xRightZones);
    if (x1 >= plotW - 8) return;
    const boxW = Math.max(12, Math.min(x2, plotW - 2) - x1);

    // Shaded 2D zone rectangle
    shapes.push(
      `<rect x="${x1.toFixed(1)}" y="${yTop.toFixed(1)}" width="${boxW.toFixed(1)}" height="${boxH.toFixed(1)}" rx="3" fill="${fill}" stroke="${stroke}" stroke-width="${strokeW}" />`
    );

    // Left origin anchor marker showing where on the time axis the zone began
    if (showOriginTick && !isClampedLeft && startIdx > 0) {
      shapes.push(
        `<line x1="${x1.toFixed(1)}" y1="${(yTop - 3).toFixed(1)}" x2="${x1.toFixed(1)}" y2="${(yTop + boxH + 3).toFixed(1)}" stroke="${stroke}" stroke-width="2.2" />`
      );
    }

    // Optional inner Limit-Entry dashed line inside Buy Zone box
    if (entryLine !== null && entryLine !== undefined) {
      const yEnt = candleSeries.priceToCoordinate(entryLine);
      if (yEnt !== null && yEnt >= yTop && yEnt <= yTop + boxH) {
        shapes.push(
          `<line x1="${x1.toFixed(1)}" y1="${yEnt.toFixed(1)}" x2="${(x1 + boxW).toFixed(1)}" y2="${yEnt.toFixed(1)}" stroke="#60a5fa" stroke-width="1.3" stroke-dasharray="5 3" />`
        );
      }
    }

    // Crisp pill label anchored near left/inside of the box
    if (boxW > 95) {
      const pillTxt = escapeXml(label);
      const estPillW = Math.min(boxW - 8, pillTxt.length * 6.1 + 14);
      const pillX = x1 + 6;
      const pillY = boxH >= 20 ? yTop + 3 : Math.max(2, yTop - 15);
      shapes.push(
        `<rect x="${pillX.toFixed(1)}" y="${pillY.toFixed(1)}" width="${estPillW.toFixed(1)}" height="15" rx="3" fill="${badgeBg}" />`,
        `<text x="${(pillX + 6).toFixed(1)}" y="${(pillY + 11).toFixed(1)}" fill="${textCol}" font-size="10.5" font-weight="700">${pillTxt}</text>`
      );
    }
  };

  if (showZones) {
    // 1. SELL / RESISTANCE ZONE BOXES (Upper Supply Rectangles)
    (a.resistances || []).slice(0, 3).forEach((r, idx) => {
      const isFortress = r.tier === "FORTRESS";
      const dSign = r.distance_pct >= 0 ? "+" : "";
      pushZoneBox({
        originTime: r.origin_time,
        zLow: r.zone_low,
        zHigh: r.zone_high,
        entryLine: null,
        fill: isFortress ? "rgba(239, 68, 68, 0.17)" : "rgba(248, 113, 113, 0.10)",
        stroke: isFortress ? "rgba(239, 68, 68, 0.85)" : "rgba(248, 113, 113, 0.52)",
        strokeW: isFortress ? 1.5 : 1,
        label: `${t("sellZoneWord")} ${idx + 1} (${tierLabel(r.tier)} ${r.strength_score}%): ${fmtPrice(r.zone_low)}–${fmtPrice(r.zone_high, a.currency)} (${dSign}${r.distance_pct.toFixed(1)}%)`,
        badgeBg: "rgba(69, 10, 10, 0.86)",
        textCol: "#fca5a5",
        showOriginTick: true,
      });
    });

    // 2. BUY ZONE 1 & BUY ZONE 2 BOXES (Lower Demand Rectangles)
    const coveredPrices = [];
    (a.buy_zones || []).forEach((bz) => {
      coveredPrices.push({ low: bz.zone_low, high: bz.zone_high, center: bz.entry_price });
      const isSelected = bz.zone_id === state.selectedZoneId;
      pushZoneBox({
        originTime: bz.origin_time,
        zLow: bz.zone_low,
        zHigh: bz.zone_high,
        entryLine: bz.entry_price,
        fill: isSelected ? "rgba(16, 185, 129, 0.21)" : "rgba(20, 184, 166, 0.13)",
        stroke: isSelected ? "#10b981" : "rgba(20, 184, 166, 0.72)",
        strokeW: isSelected ? 1.8 : 1.15,
        label: `${isSelected ? "★ " : ""}${t("buyZoneWord")} ${bz.rank}: ${fmtPrice(bz.zone_low)}–${fmtPrice(bz.zone_high, a.currency)} · Limit ${fmtPrice(bz.entry_price)} · CRV ${bz.rr_ratio.toFixed(1)}:1`,
        badgeBg: isSelected ? "rgba(6, 78, 59, 0.92)" : "rgba(15, 46, 52, 0.86)",
        textCol: isSelected ? "#6ee7b7" : "#5eead4",
        showOriginTick: true,
      });
    });

    // 3. Extra strong structural supports not already covered by Buy Zone 1/2
    (a.supports || []).slice(0, 3).forEach((s) => {
      const overlaps = coveredPrices.some(
        (cp) => Math.abs(s.price - cp.center) <= Math.max(cp.high - cp.low, s.zone_high - s.zone_low) * 1.15
      );
      if (overlaps) return;
      pushZoneBox({
        originTime: s.origin_time,
        zLow: s.zone_low,
        zHigh: s.zone_high,
        entryLine: null,
        fill: "rgba(52, 211, 153, 0.08)",
        stroke: "rgba(52, 211, 153, 0.42)",
        strokeW: 1,
        label: `${t("supZoneWord")} (${tierLabel(s.tier)} ${s.strength_score}%): ${fmtPrice(s.zone_low)}–${fmtPrice(s.zone_high, a.currency)}`,
        badgeBg: "rgba(6, 55, 45, 0.82)",
        textCol: "#a7f3d0",
        showOriginTick: true,
      });
    });
  }

  // 4. TRADINGVIEW-STYLE CRV LONG-POSITION BOX IN RIGHT PROJECTION SPACE
  const plan = getSelectedZonePlan(a);
  if (showCrvBox && plan && plan.entry_price > 0 && plan.target_2 > plan.entry_price && plan.stop_loss < plan.entry_price) {
    const cx1 = Math.max(8, coordX(len - 0.25, plotW - 110));
    const cx2 = Math.min(plotW - 3, Math.max(cx1 + 36, coordX(len - 1 + 17, plotW - 4)));
    const cw = cx2 - cx1;

    const yT2 = candleSeries.priceToCoordinate(plan.target_2);
    const yT1 = candleSeries.priceToCoordinate(plan.target_1);
    const yEnt = candleSeries.priceToCoordinate(plan.entry_price);
    const yStp = candleSeries.priceToCoordinate(plan.stop_loss);

    if (cw >= 18 && yT2 !== null && yEnt !== null && yStp !== null) {
      const rewTop = Math.min(yT2, yEnt);
      const rewH = Math.max(2, Math.abs(yEnt - yT2));
      const rskTop = Math.min(yEnt, yStp);
      const rskH = Math.max(2, Math.abs(yStp - yEnt));

      const gainPct = ((plan.target_2 / plan.entry_price - 1) * 100).toFixed(1);
      const lossPct = ((plan.stop_loss / plan.entry_price - 1) * 100).toFixed(1);

      // Green Reward Box (Entry -> Target 2)
      shapes.push(
        `<rect x="${cx1.toFixed(1)}" y="${rewTop.toFixed(1)}" width="${cw.toFixed(1)}" height="${rewH.toFixed(1)}" rx="2" fill="rgba(16, 185, 129, 0.24)" stroke="#10b981" stroke-width="1.4" />`
      );
      // Target 1 intermediate dashed divider
      if (yT1 !== null && yT1 > rewTop + 4 && yT1 < yEnt - 4) {
        shapes.push(
          `<line x1="${cx1.toFixed(1)}" y1="${yT1.toFixed(1)}" x2="${cx2.toFixed(1)}" y2="${yT1.toFixed(1)}" stroke="#2dd4bf" stroke-width="1.1" stroke-dasharray="4 3" />`
        );
      }
      // Red Risk Box (Entry -> Stop-Loss)
      shapes.push(
        `<rect x="${cx1.toFixed(1)}" y="${rskTop.toFixed(1)}" width="${cw.toFixed(1)}" height="${rskH.toFixed(1)}" rx="2" fill="rgba(239, 68, 68, 0.26)" stroke="#ef4444" stroke-width="1.4" />`
      );
      // Solid Entry Center Line
      shapes.push(
        `<line x1="${cx1.toFixed(1)}" y1="${yEnt.toFixed(1)}" x2="${cx2.toFixed(1)}" y2="${yEnt.toFixed(1)}" stroke="#3b82f6" stroke-width="2.2" />`
      );

      if (cw > 52) {
        const lblT2 = escapeXml(`🎯 +${gainPct}% (${plan.rr_ratio.toFixed(1)}R)`);
        const lblStp = escapeXml(`🛑 ${lossPct}%`);
        shapes.push(
          `<text x="${(cx1 + 5).toFixed(1)}" y="${Math.max(12, rewTop + 13).toFixed(1)}" fill="#a7f3d0" font-size="10.5" font-weight="800">${lblT2}</text>`,
          `<text x="${(cx1 + 5).toFixed(1)}" y="${Math.min(plotH - 4, rskTop + rskH - 4).toFixed(1)}" fill="#fecaca" font-size="10.5" font-weight="800">${lblStp}</text>`
        );
      }
    }
  }

  svg.innerHTML = `
    <defs>
      <clipPath id="zonesPlotClip">
        <rect x="0" y="0" width="${plotW}" height="${plotH}" />
      </clipPath>
    </defs>
    <g clip-path="url(#zonesPlotClip)">
      ${shapes.join("")}
    </g>
  `;
}

function clearPriceLines() {
  priceLines.forEach((pl) => candleSeries.removePriceLine(pl));
  priceLines = [];
}

function drawChartOverlays(analysis) {
  clearPriceLines();
  if (!analysis) return;
  const showFib = document.getElementById("chkFib").checked;

  // 1. Personal FIFO Buy-In Line + Personal Planned Sell/Rebuy/Stop Step Lines!
  if (analysis.holding) {
    const h = analysis.holding;
    if (h.buy_in_eur > 0) {
      const pSign = h.pnl_pct >= 0 ? "+" : "";
      priceLines.push(
        candleSeries.createPriceLine({
          price: h.buy_in_eur,
          color: "#eab308",
          lineWidth: 2,
          lineStyle: LightweightCharts.LineStyle.Solid,
          axisLabelVisible: true,
          title: `${t("lineBuyIn")} (${pSign}${h.pnl_pct.toFixed(1)}%)`,
        })
      );
    }
    (h.plan_steps || []).forEach((st, idx) => {
      const pVal = st.display_target_price > 0 ? st.display_target_price : st.target_price_eur;
      if (pVal <= 0) return;
      const col = st.side === "SELL" ? "#f97316" : (st.side === "BUY" ? "#22d3ee" : "#ef4444");
      const tag = st.side === "SELL"
        ? `SELL #${idx + 1} (${st.shares}×)`
        : (st.side === "BUY" ? `REBUY #${idx + 1} (${st.shares}×)` : `STOP (${st.shares}×)`);
      priceLines.push(
        candleSeries.createPriceLine({
          price: pVal,
          color: col,
          lineWidth: 2,
          lineStyle: st.order_placed ? LightweightCharts.LineStyle.Solid : LightweightCharts.LineStyle.Dashed,
          axisLabelVisible: true,
          title: `${tag}${st.order_placed ? " ✓" : ""}`,
        })
      );
    });
  }

  // 1b. Personal Wishlist Entry / Stop Lines (when symbol is on Buy-Wishlist & EUR mode active)
  if (analysis.currency === "EUR" && state.portfolio && state.portfolio.wishlist) {
    const wlItem = state.portfolio.wishlist.find((w) => w.symbol.toUpperCase() === analysis.symbol.toUpperCase());
    const hasBuySteps = analysis.holding && (analysis.holding.plan_steps || []).some((s) => s.side === "BUY");
    if (wlItem && !hasBuySteps) {
      if (wlItem.limit1_eur > 0) {
        priceLines.push(
          candleSeries.createPriceLine({
            price: wlItem.limit1_eur,
            color: "#10b981",
            lineWidth: 2,
            lineStyle: LightweightCharts.LineStyle.Dashed,
            axisLabelVisible: true,
            title: `WISHLIST BUY #1`,
          })
        );
      }
      if (wlItem.limit2_eur > 0) {
        priceLines.push(
          candleSeries.createPriceLine({
            price: wlItem.limit2_eur,
            color: "#14b8a6",
            lineWidth: 1,
            lineStyle: LightweightCharts.LineStyle.Dotted,
            axisLabelVisible: true,
            title: `WISHLIST BUY #2`,
          })
        );
      }
      if (wlItem.stop_loss_eur > 0 && !analysis.holding) {
        priceLines.push(
          candleSeries.createPriceLine({
            price: wlItem.stop_loss_eur,
            color: "#ef4444",
            lineWidth: 1,
            lineStyle: LightweightCharts.LineStyle.Dotted,
            axisLabelVisible: true,
            title: `WISHLIST SL`,
          })
        );
      }
    }
  }

  // 2. Optional Auto-Fibonacci Retracement Levels
  if (showFib && analysis.fibonacci && analysis.fibonacci.levels) {
    analysis.fibonacci.levels.forEach((fl) => {
      if (fl.ratio === 0.0 || fl.ratio === 1.0) return;
      priceLines.push(
        candleSeries.createPriceLine({
          price: fl.price,
          color: fl.is_golden_pocket ? "#facc15" : "rgba(192, 132, 252, 0.65)",
          lineWidth: fl.is_golden_pocket ? 2 : 1,
          lineStyle: fl.is_golden_pocket ? LightweightCharts.LineStyle.Dashed : LightweightCharts.LineStyle.Dotted,
          axisLabelVisible: true,
          title: fl.label,
        })
      );
    });
  }

  // 3. Render 2D Time-Bounded Buy/Sell Zone Boxes & TradingView CRV Box
  scheduleZoneBoxesRedraw();
}

function renderBuyZoneCards(analysis) {
  const wrap = document.getElementById("buyZonesContainer");
  wrap.innerHTML = "";
  if (!analysis.buy_zones || !analysis.buy_zones.length) {
    wrap.innerHTML = `<div class="muted">No distinct support buy zones below current price.</div>`;
    return;
  }
  if (!analysis.buy_zones.some((z) => z.zone_id === state.selectedZoneId)) {
    state.selectedZoneId = analysis.buy_zones[0].zone_id;
  }
  analysis.buy_zones.forEach((z) => {
    const isSel = z.zone_id === state.selectedZoneId;
    const isAiRec = state.activeAiResult && state.activeAiResult.recommended_zone === z.zone_id;
    const card = document.createElement("div");
    card.className = `bz-card ${isSel ? "selected" : ""} ${isAiRec ? "ai-recommended" : ""}`;
    const tagsHtml = (z.confluence_tags || []).slice(0, 3).map((tg) => `<span class="sr-tag">${bi(tg)}</span>`).join("");
    card.innerHTML = `
      <div class="bz-top">
        <span class="bz-title">${bi(z.label)}</span>
        <span class="bz-status status-${z.status}">${statusBadgeText(z.status, z.distance_pct)}</span>
      </div>
      <div class="bz-mid">
        <span><strong>${fmtPrice(z.zone_low)} – ${fmtPrice(z.zone_high, analysis.currency)}</strong></span>
        <strong class="text-success">CRV ${z.rr_ratio.toFixed(2)}:1</strong>
      </div>
      <div class="sr-tags">
        <span class="sr-tag">${tierLabel(z.support_tier)} · ${z.quality_score}/100</span>
        ${tagsHtml}
      </div>
    `;
    card.addEventListener("click", () => {
      state.selectedZoneId = z.zone_id;
      renderBuyZoneCards(analysis);
      updateSelectedZoneNumbers(analysis);
      drawChartOverlays(analysis);
    });
    wrap.appendChild(card);
  });
}

function updateSelectedZoneNumbers(analysis) {
  const plan = getSelectedZonePlan(analysis);
  if (!plan) return;
  document.getElementById("scoreBadge").textContent = `${plan.quality_score || analysis.ticket.score}/100`;
  document.getElementById("valRR").textContent = `${plan.rr_ratio.toFixed(2)} : 1`;
  document.getElementById("valRR").style.color = plan.rr_ratio >= state.minRR ? "var(--green)" : "var(--amber)";
  document.getElementById("valBreakeven").textContent = `${plan.breakeven_winrate_pct.toFixed(1)}%`;
  document.getElementById("valTarget2").textContent = fmtPrice(plan.target_2, analysis.currency);
  document.getElementById("valTarget1").textContent = fmtPrice(plan.target_1, analysis.currency);
  document.getElementById("valEntry").textContent = fmtPrice(plan.entry_price, analysis.currency);
  document.getElementById("valZoneBand").textContent = `${fmtPrice(plan.zone_low)} – ${fmtPrice(plan.zone_high, analysis.currency)}`;
  document.getElementById("valStop").textContent = fmtPrice(plan.stop_loss, analysis.currency);
  recalculateClientPositionSize();
}

function recalculateClientPositionSize() {
  if (!state.activeAnalysis) return;
  const a = state.activeAnalysis;
  const plan = getSelectedZonePlan(a);
  if (!plan) return;
  const entry = plan.entry_price;
  const riskPerShare = Math.max(entry - plan.stop_loss, 0.001);
  const rewardPerShare = Math.max(plan.target_2 - entry, 0);
  const maxRiskCash = state.accountSize * (state.riskPct / 100.0);
  const maxPosCash = state.accountSize * (state.maxPosPct / 100.0);
  const shares = Math.max(0, Math.min(Math.floor(maxRiskCash / riskPerShare), entry > 0 ? Math.floor(maxPosCash / entry) : 0));
  const posVal = shares * entry;
  const posPct = state.accountSize > 0 ? (posVal / state.accountSize) * 100 : 0;
  const curSym = a.currency === "EUR" ? "€" : a.currency;
  document.getElementById("valShares").textContent = `${shares} Stk.`;
  document.getElementById("valPosValue").textContent = `${posVal.toFixed(2)} ${curSym} (${posPct.toFixed(1)}%)`;
  document.getElementById("valRiskAmt").textContent = `-${(shares * riskPerShare).toFixed(2)} ${curSym}`;
  document.getElementById("valRewardAmt").textContent = `+${(shares * rewardPerShare).toFixed(2)} ${curSym}`;
}

function renderSRMatrix(analysis) {
  const renderZoneCard = (z, kind) => {
    const tagsHtml = (z.tags || []).map((tg) => `<span class="sr-tag">${bi(tg)}</span>`).join("");
    const distSign = z.distance_pct >= 0 ? "+" : "";
    const tierCls = z.tier === "FORTRESS" && kind === "resistance" ? "tier-FORTRESS res" : `tier-${z.tier}`;
    return `
      <div class="sr-card">
        <div class="sr-card-top">
          <div>
            <span class="sr-price-band">${fmtPrice(z.price, analysis.currency)}</span>
            <span class="sr-dist">(${distSign}${z.distance_pct.toFixed(1)}% · ${t("zoneBand")}: ${fmtPrice(z.zone_low)}–${fmtPrice(z.zone_high)})</span>
          </div>
          <span class="tier-badge ${tierCls}">${tierLabel(z.tier)} · ${z.strength_score}/100</span>
        </div>
        <div class="sr-bar-track"><div class="sr-bar-fill ${kind}" style="width: ${z.strength_score}%;"></div></div>
        <div class="sr-tags">${tagsHtml}</div>
      </div>`;
  };
  document.getElementById("supportsMatrix").innerHTML = analysis.supports.length
    ? analysis.supports.slice(0, 4).map((s) => renderZoneCard(s, "support")).join("")
    : `<p class="muted">${t("noSupports")}</p>`;
  document.getElementById("resistancesMatrix").innerHTML = analysis.resistances.length
    ? analysis.resistances.slice(0, 4).map((r) => renderZoneCard(r, "resistance")).join("")
    : `<p class="muted">${t("noResistances")}</p>`;
}

function renderScanList() {
  const wrap = document.getElementById("scanList");
  if (!state.scanRows.length) {
    wrap.innerHTML = `<div class="empty-state">${t("loadingScan")}</div>`;
    return;
  }
  wrap.innerHTML = "";
  state.scanRows.forEach((row) => {
    const card = document.createElement("div");
    card.className = `scan-card ${row.symbol === state.selectedSymbol ? "active" : ""}`;
    const chgColor = row.change_pct >= 0 ? "text-success" : "text-danger";
    const chgSign = row.change_pct >= 0 ? "+" : "";
    const zStatus = row.best_zone_status;
    const badgeCls = zStatus === "IN_ZONE" ? "rr-inzone" : (zStatus === "APPROACHING" ? "rr-near" : "rr-wait");
    const zoneRr = row.best_zone_rr || row.rr_ratio;
    const zoneBandTxt =
      row.best_zone_low && row.best_zone_high
        ? `KZ 1: ${fmtPrice(row.best_zone_low)}–${fmtPrice(row.best_zone_high, row.currency)}`
        : `Entry: ${fmtPrice(row.entry, row.currency)}`;
    const dispSym = row.display_symbol || row.symbol;
    const subCode = dispSym !== row.symbol ? `<span class="muted" style="font-weight:500;font-size:11px;margin-left:4px;">${row.symbol}</span>` : "";
    card.innerHTML = `
      <div class="scan-top">
        <span class="scan-sym">${dispSym}${subCode}</span>
        <span class="scan-rr ${badgeCls}">CRV ${zoneRr.toFixed(2)}:1</span>
      </div>
      <div class="scan-mid">
        <span>${fmtPrice(row.last_price, row.currency)} <strong class="${chgColor}">(${chgSign}${row.change_pct.toFixed(2)}%)</strong></span>
        <span>52W: ${row.drawdown_52w_pct.toFixed(1)}%</span>
      </div>
      <div class="scan-sr-mini">
        <span class="text-success"><strong>${zoneBandTxt}</strong></span>
        <span>${statusBadgeText(zStatus, row.best_zone_distance_pct)}</span>
      </div>
      <div class="scan-bot">
        <span>Score ${row.best_zone_score || row.score}/100</span>
        <span>RSI ${row.rsi14.toFixed(0)}</span>
      </div>`;
    card.addEventListener("click", () => loadTicker(row.symbol));
    wrap.appendChild(card);
  });
}

function renderTickerDetails(a, updateChartData = true) {
  state.activeAnalysis = a;
  clearRuler();
  const tk = a.ticket;

  const dispMain = a.display_symbol || a.symbol;
  document.getElementById("activeSymbol").textContent = `${dispMain} · ${a.exchange}`;
  document.getElementById("activeName").textContent = dispMain !== a.symbol ? `${a.name} (${a.symbol})` : a.name;

  const regEl = document.getElementById("activeRegime");
  regEl.textContent = a.trend_regime;
  regEl.className = `badge badge-${a.trend_regime}`;

  const trendBadge = document.getElementById("activeTrendBadge");
  if (a.trend_channel) {
    trendBadge.classList.remove("hidden");
    trendBadge.textContent = bi(a.trend_channel.summary);
  } else {
    trendBadge.classList.add("hidden");
  }

  document.getElementById("activeHorizonBadge").textContent = bi(tk.holding_horizon);

  const fxBadge = document.getElementById("activeFxBadge");
  if (a.currency === "EUR" && a.native_currency !== "EUR" && a.fx_rate_applied !== 1.0) {
    fxBadge.classList.remove("hidden");
    const inv = a.fx_rate_applied > 0 ? (1.0 / a.fx_rate_applied).toFixed(3) : "--";
    fxBadge.textContent = `TR-EUR (1€ = ${inv} ${a.native_currency})`;
  } else {
    fxBadge.classList.add("hidden");
  }

  const holdChip = document.getElementById("activeHoldingChip");
  if (a.holding) {
    holdChip.classList.remove("hidden");
    const ps = a.holding.pnl_eur >= 0 ? "+" : "";
    holdChip.innerHTML = `Depot: <strong>${a.holding.shares} Stk. @ ${fmtPrice(a.holding.buy_in_eur, a.currency)} (${ps}${a.holding.pnl_eur.toFixed(0)} € / ${ps}${a.holding.pnl_pct.toFixed(1)}%)</strong>`;
  } else {
    holdChip.classList.add("hidden");
  }

  document.getElementById("activePrice").textContent = fmtPrice(a.last_price, a.currency);
  const chgEl = document.getElementById("activeChange");
  const sign = a.change_pct >= 0 ? "+" : "";
  chgEl.textContent = `${sign}${a.change_pct.toFixed(2)}%`;
  chgEl.className = `change-pill ${a.change_pct >= 0 ? "text-success" : "text-danger"}`;

  document.getElementById("active52w").textContent = `${a.drawdown_52w_pct.toFixed(1)}%`;
  document.getElementById("activeRsi").textContent = a.rsi14.toFixed(1);
  document.getElementById("activeRvol").textContent = `${a.rvol.toFixed(2)}x`;
  document.getElementById("activeAtr").textContent = `${fmtPrice(tk.atr, a.currency)} (${tk.atr_pct}%)`;

  renderBuyZoneCards(a);
  updateSelectedZoneNumbers(a);
  renderSRMatrix(a);
  updateMcpDefaultArgs();

  document.getElementById("reasonsList").innerHTML = tk.reasons.map((r) => `<li>${bi(r)}</li>`).join("");
  document.getElementById("guardrailsList").innerHTML = a.guardrails
    .map((g) => `<div class="guard-item ${g.level}"><div class="guard-title">${bi(g.title)}</div><div class="guard-detail">${bi(g.detail)}</div></div>`)
    .join("");

  const nList = document.getElementById("newsList");
  nList.innerHTML = !a.headlines.length
    ? `<p class="muted">${t("noNews")}</p>`
    : a.headlines.map((h) => `<div class="news-card"><a href="${h.link || "#"}" target="_blank" rel="noopener noreferrer">${h.title}</a><div class="news-meta">${h.publisher} · ${h.published_at}</div></div>`).join("");

  if (updateChartData && a.candles.length) {
    candleSeries.setData(a.candles.map((c) => ({ time: c.time, open: c.open, high: c.high, low: c.low, close: c.close })));
    volumeSeries.setData(
      a.candles.map((c) => ({
        time: c.time,
        value: c.volume,
        color: c.close >= c.open ? "rgba(16, 185, 129, 0.28)" : "rgba(239, 68, 68, 0.28)",
      }))
    );

    const showEma = document.getElementById("chkEma").checked;
    ema20Series.setData(showEma ? a.candles.filter((c) => c.ema20 !== null).map((c) => ({ time: c.time, value: c.ema20 })) : []);
    ema50Series.setData(showEma ? a.candles.filter((c) => c.ema50 !== null).map((c) => ({ time: c.time, value: c.ema50 })) : []);
    ema200Series.setData(showEma ? a.candles.filter((c) => c.ema200 !== null).map((c) => ({ time: c.time, value: c.ema200 })) : []);

    const showTrend = document.getElementById("chkTrend").checked;
    if (showTrend && a.trend_channel) {
      trendCenterSeries.setData(a.trend_channel.center_line);
      trendUpperSeries.setData(a.trend_channel.upper_line);
      trendLowerSeries.setData(a.trend_channel.lower_line);
    } else {
      trendCenterSeries.setData([]);
      trendUpperSeries.setData([]);
      trendLowerSeries.setData([]);
    }

    const visBars = state.strategy === "longterm" ? 230 : (state.strategy === "position" ? 175 : 130);
    mainChart.timeScale().setVisibleLogicalRange({
      from: Math.max(0, a.candles.length - visBars),
      to: a.candles.length - 1 + 18,
    });
  }

  drawChartOverlays(a);
}

function applyTranslations() {
  document.documentElement.lang = state.lang;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (key) el.textContent = t(key);
  });
  if (state.orEnvEnabled) document.getElementById("lblOrKey").textContent = t("lblOrKeyEnv");
  document.querySelectorAll(".lang-btn").forEach((b) => b.classList.toggle("active", b.dataset.lang === state.lang));
  document.querySelectorAll(".strat-btn").forEach((b) => b.classList.toggle("active", b.dataset.strat === state.strategy));
  document.querySelectorAll(".tf-btn").forEach((b) => b.classList.toggle("active", b.dataset.tf === state.timeframe));
  document.querySelectorAll(".ccy-btn").forEach((b) => b.classList.toggle("active", b.dataset.ccy === state.currencyMode));

  populatePresetDropdown();

  renderScanList();
  renderPortfolioQuickTable();
  if (state.view === "depot") renderDepotDashboard();
  if (state.view === "plan") renderScheduleWorkspace();
  if (state.view === "news" && state.depotNewsData) renderDepotNewsWorkspace();
  if (state.activeAnalysis) renderTickerDetails(state.activeAnalysis, false);
  if (state.activeAiResult) renderAiResult(state.activeAiResult);
  if (state.activeBacktest) renderBacktestStats(state.activeBacktest);
}

async function runWatchlistScan() {
  const symbols = document.getElementById("symbolsInput").value.trim();
  if (!symbols) return;
  localStorage.setItem("rradar_symbols", symbols);
  const btn = document.getElementById("btnRescan");
  btn.disabled = true;
  try {
    const params = new URLSearchParams({
      symbols,
      timeframe: state.timeframe,
      strategy: state.strategy,
      currency_mode: state.currencyMode,
      account_size: String(state.accountSize),
      risk_pct: String(state.riskPct),
      max_position_pct: String(state.maxPosPct),
      min_rr: String(state.minRR),
    });
    const res = await fetch(`/api/scan?${params}`);
    const rows = await res.json();
    state.scanRows = Array.isArray(rows) ? rows : [];
    renderScanList();
    if (state.scanRows.length) {
      const targetSym = state.scanRows.find((r) => r.symbol === state.selectedSymbol)?.symbol || state.scanRows[0].symbol;
      await loadTicker(targetSym);
    }
  } finally {
    btn.disabled = false;
  }
}

async function loadTicker(symbol) {
  state.selectedSymbol = symbol;
  state.selectedZoneId = "ZONE_1";
  state.activeAiResult = null;
  document.getElementById("aiOutput").innerHTML = `<p class="muted">${t("aiPlaceholder")}</p>`;
  renderScanList();
  const params = new URLSearchParams({
    timeframe: state.timeframe,
    strategy: state.strategy,
    currency_mode: state.currencyMode,
    account_size: String(state.accountSize),
    risk_pct: String(state.riskPct),
    max_position_pct: String(state.maxPosPct),
    min_rr: String(state.minRR),
  });
  const res = await fetch(`/api/ticker/${encodeURIComponent(symbol)}?${params}`);
  if (!res.ok) return;
  const a = await res.json();
  state.selectedSymbol = a.symbol;
  if (!state.scanRows.some((r) => r.symbol.toUpperCase() === a.symbol.toUpperCase())) {
    const bz1 = a.buy_zones && a.buy_zones[0];
    state.scanRows.unshift({
      symbol: a.symbol,
      display_symbol: a.display_symbol || a.symbol,
      name: a.name,
      currency: a.currency,
      last_price: a.last_price,
      change_pct: a.change_pct,
      drawdown_52w_pct: a.drawdown_52w_pct,
      rsi14: a.rsi14,
      score: a.ticket.score,
      entry: a.ticket.entry,
      rr_ratio: a.ticket.rr_ratio,
      best_zone_low: bz1 ? bz1.zone_low : null,
      best_zone_high: bz1 ? bz1.zone_high : null,
      best_zone_rr: bz1 ? bz1.rr_ratio : a.ticket.rr_ratio,
      best_zone_status: bz1 ? bz1.status : null,
      best_zone_distance_pct: bz1 ? bz1.distance_pct : null,
      best_zone_score: bz1 ? bz1.quality_score : a.ticket.score,
    });
  }
  renderScanList();
  renderTickerDetails(a, true);
}

function renderAiResult(ai) {
  state.activeAiResult = ai;
  const bulls = (ai.bull_points || []).map((b) => `<li>${bi(b)}</li>`).join("");
  const risks = (ai.risk_points || []).map((r) => `<li>${bi(r)}</li>`).join("");
  const zoneEvalHtml = ai.zone_evaluation
    ? `<div class="ai-zone-callout"><strong>${ai.recommended_zone}:</strong> ${bi(ai.zone_evaluation)}</div>`
    : "";
  document.getElementById("aiOutput").innerHTML = `
    <div style="margin-bottom:5px;">
      <span class="ai-verdict verdict-${ai.verdict}">${ai.verdict}</span>
      <strong>${bi(ai.headline)}</strong>
      <div class="muted" style="margin-top:2px;">Provider: ${ai.provider}</div>
    </div>
    ${zoneEvalHtml}
    <div class="muted" style="font-weight:700;margin-top:5px;">${t("bullPoints")}:</div>
    <ul class="reason-list">${bulls}</ul>
    <div class="muted" style="font-weight:700;margin-top:5px;">${t("riskPoints")}:</div>
    <ul class="reason-list">${risks}</ul>`;
  if (state.activeAnalysis && (ai.recommended_zone === "ZONE_1" || ai.recommended_zone === "ZONE_2")) {
    state.selectedZoneId = ai.recommended_zone;
    renderBuyZoneCards(state.activeAnalysis);
    updateSelectedZoneNumbers(state.activeAnalysis);
    drawChartOverlays(state.activeAnalysis);
  }
}

async function runAiCheck() {
  if (!state.selectedSymbol) return;
  const btn = document.getElementById("btnRunAi");
  btn.disabled = true;
  const out = document.getElementById("aiOutput");
  out.innerHTML = `<p class="muted">Running Buy-Zone evaluation (${state.orModel})...</p>`;
  try {
    const params = new URLSearchParams({
      timeframe: state.timeframe,
      strategy: state.strategy,
      currency_mode: state.currencyMode,
      min_rr: String(state.minRR),
      model: state.orModel,
    });
    const headers = state.orKey ? { "X-OpenRouter-Key": state.orKey } : {};
    const res = await fetch(`/api/ai/${encodeURIComponent(state.selectedSymbol)}?${params}`, { headers });
    const data = await res.json();
    if (!res.ok) {
      out.innerHTML = `<p class="text-danger">${data.detail || "AI request failed"}</p>`;
      return;
    }
    renderAiResult(data);
  } finally {
    btn.disabled = false;
  }
}

function renderBacktestStats(bt) {
  state.activeBacktest = bt;
  const stratCls = bt.strategy_return_pct >= 0 ? "text-success" : "text-danger";
  const bhCls = bt.buy_hold_return_pct >= 0 ? "text-success" : "text-danger";
  document.getElementById("btStatsRow").innerHTML = `
    <span class="metric-chip">${t("btTrades")}: <strong>${bt.total_trades}</strong></span>
    <span class="metric-chip">${t("btWinRate")}: <strong>${bt.win_rate_pct}%</strong></span>
    <span class="metric-chip">${t("btPF")}: <strong>${bt.profit_factor}</strong></span>
    <span class="metric-chip">Avg R: <strong>${bt.avg_r_multiple}R</strong></span>
    <span class="metric-chip">${t("btStrat")}: <strong class="${stratCls}">${bt.strategy_return_pct}%</strong></span>
    <span class="metric-chip">${t("btBH")}: <strong class="${bhCls}">${bt.buy_hold_return_pct}%</strong></span>
    <span class="metric-chip">${t("btDD")}: <strong class="text-danger">-${bt.max_drawdown_pct}%</strong></span>`;
  document.getElementById("btTradesBody").innerHTML = bt.trades
    .map((tr) => {
      const cls = tr.r_multiple > 0 ? "text-success" : "text-danger";
      return `<tr><td>${tr.entry_date} (${tr.entry_price})</td><td>${tr.exit_date} (${tr.exit_price})</td><td class="${cls}"><strong>${tr.outcome}</strong></td><td class="${cls}">${tr.r_multiple}R</td><td class="${cls}">${tr.return_pct}%</td></tr>`;
    })
    .join("");
}

async function runBacktest() {
  if (!state.selectedSymbol) return;
  const period = document.getElementById("btPeriod").value;
  const btn = document.getElementById("btnRunBacktest");
  btn.disabled = true;
  try {
    const res = await fetch(`/api/backtest/${encodeURIComponent(state.selectedSymbol)}?period=${period}&strategy=${state.strategy}&currency_mode=${state.currencyMode}&min_rr=${state.minRR}&risk_pct=${state.riskPct}`);
    if (!res.ok) return;
    const bt = await res.json();
    renderBacktestStats(bt);
    const container = document.getElementById("btChart");
    if (!btChart) {
      const isNight = state.theme === "night";
      btChart = LightweightCharts.createChart(container, {
        layout: {
          background: { type: "solid", color: isNight ? "#24211d" : "#ffffff" },
          textColor: isNight ? "#d6cfc2" : "#141414",
        },
        grid: {
          vertLines: { color: isNight ? "#332e28" : "#ece6d8" },
          horzLines: { color: isNight ? "#332e28" : "#ece6d8" },
        },
        rightPriceScale: { borderColor: isNight ? "#443e36" : "#141414" },
        timeScale: { borderColor: isNight ? "#443e36" : "#141414" },
      });
      btStratSeries = btChart.addLineSeries({ color: "#f47b34", lineWidth: 2, title: "Strategy" });
      btBhSeries = btChart.addLineSeries({ color: isNight ? "#ffd230" : "#141414", lineWidth: 1, title: "Buy & Hold" });
    }
    btChart.applyOptions({ width: container.clientWidth, height: container.clientHeight });
    btStratSeries.setData(bt.equity_curve.map((p) => ({ time: p.time, value: p.strategy })));
    btBhSeries.setData(bt.equity_curve.map((p) => ({ time: p.time, value: p.buy_hold })));
    btChart.timeScale().fitContent();
  } finally {
    btn.disabled = false;
  }
}

async function handleCsvUpload(file) {
  if (!file) return;
  const csvText = await file.text();
  const r = await fetch("/api/portfolio/import", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ csv_text: csvText }),
  });
  if (r.ok) {
    await loadPortfolio();
    await loadPortfolioHistory();
    if (state.selectedSymbol) await loadTicker(state.selectedSymbol);
  }
}

function sendTopHoldingsToRadar() {
  if (!state.portfolio || !state.portfolio.holdings?.length) return;
  const topSyms = state.portfolio.holdings
    .filter((h) => h.ticker && h.ticker !== "FTCHQ")
    .slice(0, 15)
    .map(toInputAlias)
    .join(", ");
  state.activePresetKey = "local_depot_top";
  localStorage.setItem("rradar_preset", "local_depot_top");
  populatePresetDropdown();
  document.getElementById("symbolsInput").value = topSyms;
  switchView("radar");
  runWatchlistScan();
}

function applyTheme(themeName) {
  state.theme = themeName === "night" ? "night" : "microduck";
  localStorage.setItem("rradar_theme", state.theme);
  document.body.setAttribute("data-theme", state.theme);
  const isNight = state.theme === "night";
  const lbl = document.getElementById("themeToggleLbl");
  if (lbl) lbl.textContent = isNight ? "Carbon" : "Stone";

  if (depotCurveChartObj) {
    depotCurveChartObj.applyOptions({
      layout: { background: { type: "solid", color: isNight ? "#1e1e22" : "#ffffff" }, textColor: isNight ? "#a1a1aa" : "#262522" },
      grid: { vertLines: { color: isNight ? "#27272c" : "#efece4" }, horzLines: { color: isNight ? "#27272c" : "#efece4" } },
      rightPriceScale: { borderColor: isNight ? "#2e2e34" : "#d5d0c5" },
      timeScale: { borderColor: isNight ? "#2e2e34" : "#d5d0c5" },
    });
    if (depotBenchLineSeries) depotBenchLineSeries.applyOptions({ color: isNight ? "#a1a1aa" : "#57534e" });
  }
  if (btChart) {
    btChart.applyOptions({
      layout: { background: { type: "solid", color: isNight ? "#1e1e22" : "#ffffff" }, textColor: isNight ? "#a1a1aa" : "#262522" },
      grid: { vertLines: { color: isNight ? "#27272c" : "#efece4" }, horzLines: { color: isNight ? "#27272c" : "#efece4" } },
      rightPriceScale: { borderColor: isNight ? "#2e2e34" : "#d5d0c5" },
      timeScale: { borderColor: isNight ? "#2e2e34" : "#d5d0c5" },
    });
    if (btBhSeries) btBhSeries.applyOptions({ color: isNight ? "#a1a1aa" : "#57534e" });
  }
}

async function bootstrap() {
  applyTheme(state.theme);
  document.getElementById("btnThemeToggle")?.addEventListener("click", () => {
    applyTheme(state.theme === "microduck" ? "night" : "microduck");
  });
  initCharts();
  document.getElementById("inpAccount").value = state.accountSize;
  document.getElementById("inpRiskPct").value = state.riskPct;
  document.getElementById("inpMaxPosPct").value = state.maxPosPct;
  document.getElementById("inpMinRR").value = state.minRR;
  document.getElementById("orKeyInput").value = state.orKey;

  const [statusRes, presetsRes, modelsRes, mcpRes] = await Promise.all([
    fetch("/api/status"),
    fetch("/api/presets"),
    fetch("/api/openrouter/models"),
    fetch("/api/mcp/info"),
  ]);
  const status = await statusRes.json();
  state.presets = await presetsRes.json();
  state.orEnvEnabled = Boolean(status.openrouter_env_enabled);
  populateModelDropdown(await modelsRes.json());
  state.mcpInfo = await mcpRes.json();

  if (state.mcpInfo) {
    document.getElementById("mcpConfigPre").textContent = JSON.stringify(
      { http_mcp: state.mcpInfo.config_http_example, stdio_mcp: state.mcpInfo.config_stdio_example },
      null,
      2
    );
    const tSel = document.getElementById("mcpToolSelect");
    tSel.innerHTML = "";
    state.mcpInfo.tools.forEach((tl) => {
      const opt = document.createElement("option");
      opt.value = tl.name;
      opt.textContent = tl.name;
      tSel.appendChild(opt);
    });
    tSel.addEventListener("change", updateMcpDefaultArgs);
    updateMcpDefaultArgs();
  }

  const hasOr = Boolean(state.orKey || state.orEnvEnabled || status.llm_enabled);
  document.getElementById("statusPills").innerHTML = `
    <span class="pill on">v${status.version} · MCP</span>
    <span class="pill ${hasOr ? "on" : ""}" id="orStatusPill">OpenRouter: ${hasOr ? "READY" : "Rule"}</span>`;
  if (status.alpaca_paper_enabled) document.getElementById("alpacaBox").classList.remove("hidden");

  const sel = document.getElementById("presetSelect");
  populatePresetDropdown();

  const savedSymbols = localStorage.getItem("rradar_symbols");
  if (savedSymbols) {
    document.getElementById("symbolsInput").value = savedSymbols.replace(/\b1211\.HK\b/gi, "BYD").replace(/\b9880\.HK\b/gi, "UBTECH");
  } else {
    state.activePresetKey = "robotics_ai";
    sel.value = "robotics_ai";
    document.getElementById("symbolsInput").value = state.presets.robotics_ai.symbols.join(", ");
  }

  sel.addEventListener("change", () => {
    const combined = getCombinedPresets();
    const p = combined[sel.value];
    if (p) {
      state.activePresetKey = sel.value;
      localStorage.setItem("rradar_preset", sel.value);
      const hint = document.getElementById("presetDescHint");
      if (hint && p.desc) hint.textContent = bi(p.desc);
      document.getElementById("symbolsInput").value = p.symbols.join(", ");
      runWatchlistScan();
    }
  });

  // View Switcher Events
  document.querySelectorAll(".view-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (btn.dataset.view === "radar") state.returnView = null;
      switchView(btn.dataset.view);
      updateBackButtonLabel();
    });
  });
  document.getElementById("btnBackFromChart")?.addEventListener("click", () => {
    const target = state.returnView || "depot";
    state.returnView = null;
    switchView(target);
    updateBackButtonLabel();
  });
  // Global delegated click handler: clicking any stock name or ticker in Depot, Wishlist, Order Plan, KPIs, or News opens Chart & CRV Radar
  document.addEventListener("click", (e) => {
    const linkEl = e.target.closest("[data-open-chart]");
    if (!linkEl) return;
    e.preventDefault();
    openSymbolInChartRadar(linkEl.getAttribute("data-open-chart"));
  });
  document.getElementById("btnOpenFullDepot").addEventListener("click", () => switchView("depot"));

  // Depot Dashboard Controls
  document.getElementById("csvFileInput").addEventListener("change", (e) => handleCsvUpload(e.target.files?.[0]));
  document.getElementById("csvFileInputDepot").addEventListener("change", (e) => handleCsvUpload(e.target.files?.[0]));
  document.getElementById("btnRefreshPf").addEventListener("click", loadPortfolio);
  document.getElementById("btnDepotRefresh").addEventListener("click", async () => {
    await loadPortfolio();
    await loadPortfolioHistory();
  });
  document.getElementById("btnScanPortfolio").addEventListener("click", sendTopHoldingsToRadar);
  document.getElementById("btnDepotToRadar").addEventListener("click", sendTopHoldingsToRadar);
  document.getElementById("btnScrollWishlist")?.addEventListener("click", () => {
    switchView("wishlist");
  });
  document.getElementById("btnWishlistToDepot")?.addEventListener("click", () => switchView("depot"));
  document.getElementById("btnWishlistRefresh")?.addEventListener("click", loadPortfolio);

  // Wishlist Controls
  document.querySelectorAll("#wishlistFilterPills .filter-pill").forEach((p) => {
    p.addEventListener("click", () => {
      state.wishlistFilter = p.dataset.wfilter;
      document.querySelectorAll("#wishlistFilterPills .filter-pill").forEach((x) => x.classList.toggle("active", x === p));
      renderWishlistTable();
    });
  });
  document.getElementById("btnWishlistToRadar")?.addEventListener("click", () => {
    const syms = (state.portfolio?.wishlist || []).slice(0, 20).map((w) => toInputAlias({ ticker: w.symbol }));
    if (!syms.length) return;
    document.getElementById("symbolsInput").value = syms.join(", ");
    switchView("radar");
    runWatchlistScan();
  });
  document.getElementById("btnAddWishlist")?.addEventListener("click", async (ev) => {
    const sym = document.getElementById("wlSymbol").value.trim();
    if (!sym) return;
    const btn = ev.currentTarget;
    btn.disabled = true;
    try {
      const lim1 = parseFloat(document.getElementById("wlLimit1").value || "0");
      const r = await fetch("/api/portfolio/wishlist", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          symbol: sym,
          intent: document.getElementById("wlIntent").value,
          theme: document.getElementById("wlTheme").value.trim(),
          target_budget_eur: parseFloat(document.getElementById("wlBudget").value || "0"),
          limit1_eur: lim1,
          notes: document.getElementById("wlNotes").value.trim(),
          auto_zones: lim1 <= 0,
        }),
      });
      if (r.ok) {
        ["wlSymbol", "wlTheme", "wlBudget", "wlLimit1", "wlNotes"].forEach((id) => {
          document.getElementById(id).value = "";
        });
        await loadPortfolio();
      }
    } finally {
      btn.disabled = false;
    }
  });

  // View 3: Chronological Order & Execution Schedule Controls
  const scDateInp = document.getElementById("scDate");
  if (scDateInp && !scDateInp.value) scDateInp.value = new Date().toISOString().slice(0, 10);
  document.getElementById("btnPlanToDepot")?.addEventListener("click", () => switchView("depot"));
  document.getElementById("btnPlanRefresh")?.addEventListener("click", loadPortfolio);
  document.querySelectorAll("#planFilterPills .filter-pill").forEach((p) => {
    p.addEventListener("click", () => {
      state.scheduleFilter = p.dataset.sfilter;
      document.querySelectorAll("#planFilterPills .filter-pill").forEach((x) => x.classList.toggle("active", x === p));
      renderScheduleWorkspace();
    });
  });
  document.getElementById("planSearchInput")?.addEventListener("input", (e) => {
    state.scheduleSearch = e.target.value;
    renderScheduleWorkspace();
  });
  document.getElementById("btnAddSchedule")?.addEventListener("click", async () => {
    const sym = document.getElementById("scSymbol").value.trim();
    if (!sym) return;
    const r = await fetch("/api/portfolio/schedule", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        exec_date: document.getElementById("scDate").value,
        time_window: document.getElementById("scWindow").value.trim(),
        wave: document.getElementById("scWave").value.trim(),
        order_type: document.getElementById("scType").value,
        symbol: sym,
        shares: parseFloat(document.getElementById("scShares").value || "0"),
        target_price_eur: parseFloat(document.getElementById("scPrice").value || "0"),
        stop_loss_eur: parseFloat(document.getElementById("scStop").value || "0"),
        notes: document.getElementById("scNotes").value.trim(),
      }),
    });
    if (r.ok) {
      ["scSymbol", "scShares", "scPrice", "scStop", "scNotes"].forEach((id) => {
        document.getElementById(id).value = "";
      });
      await loadPortfolio();
    }
  });

  // View 4: Multi-Source Depot News & MCP Briefing Controls
  document.querySelectorAll("#newsScopeGroup .mini-seg").forEach((b) => {
    b.addEventListener("click", () => {
      state.newsScope = b.dataset.nscope;
      state.newsSymbolFilter = "";
      document.querySelectorAll("#newsScopeGroup .mini-seg").forEach((x) => x.classList.toggle("active", x === b));
      loadDepotNews();
    });
  });
  document.querySelectorAll("#newsLangGroup .mini-seg").forEach((b) => {
    b.addEventListener("click", () => {
      state.newsLang = b.dataset.nlang;
      document.querySelectorAll("#newsLangGroup .mini-seg").forEach((x) => x.classList.toggle("active", x === b));
      loadDepotNews();
    });
  });
  document.querySelectorAll("#newsTagPills .filter-pill").forEach((p) => {
    p.addEventListener("click", () => {
      state.newsTag = p.dataset.ntag;
      document.querySelectorAll("#newsTagPills .filter-pill").forEach((x) => x.classList.toggle("active", x === p));
      renderDepotNewsWorkspace();
    });
  });
  document.getElementById("newsSymbolSelect")?.addEventListener("change", (e) => {
    state.newsSymbolFilter = e.target.value;
    renderDepotNewsWorkspace();
  });
  document.getElementById("newsSearchInput")?.addEventListener("input", (e) => {
    state.newsSearch = e.target.value;
    renderDepotNewsWorkspace();
  });
  document.getElementById("btnRefreshDepotNews")?.addEventListener("click", loadDepotNews);
  document.getElementById("btnToggleBriefingBox")?.addEventListener("click", () => {
    document.getElementById("newsBriefingCard")?.classList.toggle("hidden");
  });
  document.getElementById("btnCloseBriefingBox")?.addEventListener("click", () => {
    document.getElementById("newsBriefingCard")?.classList.add("hidden");
  });
  document.getElementById("btnCopyBriefingMd")?.addEventListener("click", () => {
    const txt = document.getElementById("newsBriefingPre")?.textContent || "";
    if (txt) navigator.clipboard.writeText(txt);
  });

  // View 5: Autonomous / On-Demand Radar-Agent Controls
  const agAutoSel = document.getElementById("agentAutoInterval");
  if (agAutoSel) {
    agAutoSel.value = String(state.agentAutoMinutes || 0);
    if (state.agentAutoMinutes > 0) setupAgentAutoTimer(state.agentAutoMinutes);
    agAutoSel.addEventListener("change", (e) => setupAgentAutoTimer(parseInt(e.target.value, 10)));
  }
  document.getElementById("agentUniverseSelect")?.addEventListener("change", (e) => {
    state.agentUniverse = e.target.value;
    runRadarAgent(false);
  });
  document.getElementById("agentThresholdSelect")?.addEventListener("change", (e) => {
    state.agentThresholdPct = parseFloat(e.target.value || "4.5");
    runRadarAgent(false);
  });
  document.getElementById("btnRunAgentNow")?.addEventListener("click", () => runRadarAgent(false));
  document.getElementById("btnRunAgentAi")?.addEventListener("click", runRadarAgentAi);
  document.getElementById("btnAgentEnableNotify")?.addEventListener("click", async () => {
    if (typeof Notification === "undefined") return;
    await Notification.requestPermission();
    updateNotifyButtonLabel();
  });
  updateNotifyButtonLabel();

  document.getElementById("btnToggleAddModal").addEventListener("click", () => {
    document.getElementById("depotEditDrawer").classList.toggle("hidden");
  });

  document.getElementById("btnSaveHolding").addEventListener("click", async () => {
    const body = {
      isin: document.getElementById("edIsin").value.trim(),
      ticker: document.getElementById("edTicker").value.trim(),
      name: document.getElementById("edName").value.trim(),
      shares: parseFloat(document.getElementById("edShares").value || "0"),
      buy_in_eur: parseFloat(document.getElementById("edBuyIn").value || "0"),
      asset_class: document.getElementById("edType").value,
    };
    const r = await fetch("/api/portfolio/holding", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    if (r.ok) {
      document.getElementById("depotEditDrawer").classList.add("hidden");
      await loadPortfolio();
      await loadPortfolioHistory();
    }
  });

  document.getElementById("btnSaveCash").addEventListener("click", async () => {
    const cashVal = parseFloat(document.getElementById("edCashEur").value || "0");
    const r = await fetch("/api/portfolio/cash", {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ cash_eur: cashVal }),
    });
    if (r.ok) await loadPortfolio();
  });

  // Pie Mode Switch
  document.querySelectorAll("#pieModeGroup .mini-seg").forEach((b) => {
    b.addEventListener("click", () => {
      state.pieMode = b.dataset.piemode;
      document.querySelectorAll("#pieModeGroup .mini-seg").forEach((x) => x.classList.toggle("active", x === b));
      renderDepotPieChart();
    });
  });

  // Historical Curve Controls
  document.querySelectorAll("#curvePeriodGroup .mini-seg").forEach((b) => {
    b.addEventListener("click", () => {
      state.curvePeriod = b.dataset.cperiod;
      document.querySelectorAll("#curvePeriodGroup .mini-seg").forEach((x) => x.classList.toggle("active", x === b));
      loadPortfolioHistory();
    });
  });
  document.getElementById("curveBenchSelect").addEventListener("change", (e) => {
    state.curveBenchmark = e.target.value;
    loadPortfolioHistory();
  });
  document.querySelectorAll("#curveUnitGroup .mini-seg").forEach((b) => {
    b.addEventListener("click", () => {
      state.curveUnit = b.dataset.cunit;
      document.querySelectorAll("#curveUnitGroup .mini-seg").forEach((x) => x.classList.toggle("active", x === b));
      renderDepotHistoryChart();
    });
  });

  // Treemap Mode Switch
  document.querySelectorAll("#heatmapModeGroup .mini-seg").forEach((b) => {
    b.addEventListener("click", () => {
      state.heatmapMode = b.dataset.hmode;
      document.querySelectorAll("#heatmapModeGroup .mini-seg").forEach((x) => x.classList.toggle("active", x === b));
      renderDepotTreemap();
    });
  });
  window.addEventListener("resize", () => {
    if (state.view === "depot") renderDepotTreemap();
  });

  // Simulator Presets
  document.getElementById("btnSimLosses").addEventListener("click", () => {
    (state.portfolio?.holdings || []).forEach((h) => {
      if (h.pnl_eur < 0 && h.asset_type === "STOCK" && h.current_price_eur > 0) state.simSelectedIsins.add(h.isin);
    });
    renderSimulatorBar();
    renderDepotFullTable();
  });
  document.getElementById("btnSimMinis").addEventListener("click", () => {
    (state.portfolio?.holdings || []).forEach((h) => {
      if (h.market_value_eur > 0 && h.market_value_eur < 1500) state.simSelectedIsins.add(h.isin);
    });
    renderSimulatorBar();
    renderDepotFullTable();
  });
  document.getElementById("btnSimClear").addEventListener("click", () => {
    state.simSelectedIsins.clear();
    document.getElementById("chkSimAll").checked = false;
    renderSimulatorBar();
    renderDepotFullTable();
  });
  document.getElementById("chkSimAll").addEventListener("change", (e) => {
    const visible = getFilteredSortedHoldings();
    visible.forEach((h) => {
      if (e.target.checked) state.simSelectedIsins.add(h.isin);
      else state.simSelectedIsins.delete(h.isin);
    });
    renderSimulatorBar();
    renderDepotFullTable();
  });

  // Table Filters, Search & Sort
  document.querySelectorAll("#depotFilterPills .filter-pill").forEach((p) => {
    p.addEventListener("click", () => {
      state.depotFilter = p.dataset.pfilter;
      document.querySelectorAll("#depotFilterPills .filter-pill").forEach((x) => x.classList.toggle("active", x === p));
      renderDepotFullTable();
    });
  });
  document.getElementById("depotSearchInput").addEventListener("input", (e) => {
    state.depotSearch = e.target.value;
    renderDepotFullTable();
  });
  document.querySelectorAll(".depot-table th.sortable").forEach((th) => {
    th.addEventListener("click", () => {
      const col = th.dataset.sort;
      if (state.depotSortCol === col) {
        state.depotSortAsc = !state.depotSortAsc;
      } else {
        state.depotSortCol = col;
        state.depotSortAsc = col === "name";
      }
      renderDepotFullTable();
    });
  });

  // Chart Radar Controls
  document.getElementById("btnMeasure").addEventListener("click", () => {
    state.measureMode = !state.measureMode;
    document.getElementById("btnMeasure").classList.toggle("active", state.measureMode);
    if (!state.measureMode) clearRuler();
  });

  document.getElementById("orModelSelect").addEventListener("change", (e) => {
    state.orModel = e.target.value;
    localStorage.setItem("rradar_or_model", state.orModel);
  });
  document.getElementById("orKeyInput").addEventListener("input", (e) => {
    state.orKey = e.target.value.trim();
    localStorage.setItem("rradar_or_key", state.orKey);
    const pill = document.getElementById("orStatusPill");
    const active = Boolean(state.orKey || state.orEnvEnabled);
    if (pill) {
      pill.className = `pill ${active ? "on" : ""}`;
      pill.textContent = `OpenRouter: ${active ? "READY" : "Rule"}`;
    }
  });
  document.getElementById("btnRefreshModels").addEventListener("click", async () => {
    const r = await fetch("/api/openrouter/models?refresh=true");
    if (r.ok) populateModelDropdown(await r.json());
  });
  document.getElementById("btnCopyMcp").addEventListener("click", () => {
    navigator.clipboard.writeText(document.getElementById("mcpConfigPre").textContent);
  });
  document.getElementById("btnRunMcpTool").addEventListener("click", async () => {
    const pre = document.getElementById("mcpResultPre");
    pre.textContent = "Calling MCP tool...";
    try {
      const toolName = document.getElementById("mcpToolSelect").value;
      const argsObj = JSON.parse(document.getElementById("mcpArgsInput").value || "{}");
      const r = await fetch("/api/mcp/call", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: toolName, arguments: argsObj }),
      });
      pre.textContent = JSON.stringify(await r.json(), null, 2);
    } catch (err) {
      pre.textContent = `Error: ${err}`;
    }
  });

  document.getElementById("btnRescan").addEventListener("click", runWatchlistScan);
  document.getElementById("symbolsInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter") runWatchlistScan();
  });
  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.lang = btn.dataset.lang;
      localStorage.setItem("rradar_lang", state.lang);
      applyTranslations();
    });
  });
  document.querySelectorAll(".ccy-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.currencyMode = btn.dataset.ccy;
      localStorage.setItem("rradar_ccy", state.currencyMode);
      applyTranslations();
      runWatchlistScan();
    });
  });
  document.querySelectorAll(".strat-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.strategy = btn.dataset.strat;
      localStorage.setItem("rradar_strategy", state.strategy);
      if (state.strategy === "longterm" && (state.timeframe === "1h" || state.timeframe === "4h")) {
        state.timeframe = "1d";
        localStorage.setItem("rradar_tf", "1d");
      }
      applyTranslations();
      runWatchlistScan();
    });
  });
  document.querySelectorAll(".tf-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.timeframe = btn.dataset.tf;
      localStorage.setItem("rradar_tf", state.timeframe);
      applyTranslations();
      runWatchlistScan();
    });
  });
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const drawer = document.getElementById("bottomDrawer");
      if (drawer.classList.contains("collapsed")) {
        drawer.classList.remove("collapsed");
        document.getElementById("btnToggleDrawer").textContent = "▾";
      }
      document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
      document.querySelectorAll(".tab-pane").forEach((p) => p.classList.remove("active"));
      btn.classList.add("active");
      document.getElementById(btn.dataset.tab).classList.add("active");
    });
  });

  document.getElementById("btnToggleDrawer").addEventListener("click", () => {
    const drawer = document.getElementById("bottomDrawer");
    const collapsed = drawer.classList.toggle("collapsed");
    document.getElementById("btnToggleDrawer").textContent = collapsed ? "▴" : "▾";
  });

  ["chkEma", "chkTrend"].forEach((id) => {
    document.getElementById(id).addEventListener("change", () => {
      if (state.activeAnalysis) renderTickerDetails(state.activeAnalysis, true);
    });
  });
  ["chkZones", "chkCrvBox", "chkFib"].forEach((id) => {
    document.getElementById(id).addEventListener("change", () => {
      if (state.activeAnalysis) drawChartOverlays(state.activeAnalysis);
    });
  });

  ["inpAccount", "inpRiskPct", "inpMaxPosPct", "inpMinRR"].forEach((id) => {
    document.getElementById(id).addEventListener("change", () => {
      state.accountSize = parseFloat(document.getElementById("inpAccount").value) || 10000;
      state.riskPct = parseFloat(document.getElementById("inpRiskPct").value) || 1.0;
      state.maxPosPct = parseFloat(document.getElementById("inpMaxPosPct").value) || 20.0;
      state.minRR = parseFloat(document.getElementById("inpMinRR").value) || 2.0;
      localStorage.setItem("rradar_account", String(state.accountSize));
      localStorage.setItem("rradar_risk_pct", String(state.riskPct));
      localStorage.setItem("rradar_max_pos_pct", String(state.maxPosPct));
      localStorage.setItem("rradar_min_rr", String(state.minRR));
      recalculateClientPositionSize();
    });
  });

  document.getElementById("btnRunAi").addEventListener("click", runAiCheck);
  document.getElementById("btnRunBacktest").addEventListener("click", runBacktest);

  applyTranslations();
  await loadPortfolio();
  switchView(state.view);
  await runWatchlistScan();
}

window.addEventListener("DOMContentLoaded", bootstrap);
