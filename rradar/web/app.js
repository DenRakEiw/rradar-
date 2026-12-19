/* rradar v0.5 Frontend — Portfolio SQLite + Auto-Fibs + Regression Trend Channel + % Ruler + EUR + MCP */

const I18N = {
  en: {
    subtitle: "Buy-Zone, CRV & Chart Radar",
    stratSwing: "Swing (Short)",
    stratPosition: "Position (Medium)",
    stratLongterm: "Investor (Long-Term)",
    ccyNative: "Native",
    watchlistRadar: "Buy-Zone Radar",
    scanNow: "Scan",
    presetLabel: "Preset Universe",
    customTickersLabel: "Tickers (e.g. NVDA, SYM, 9880.HK, HOT.DE)",
    loadingScan: "Scanning potential buy zones...",
    srZones: "S/R",
    trendToggle: "Trend",
    measureBtn: "Measure %",
    tabPortfolio: "Portfolio & Buy-Ins (SQLite)",
    tabRiskAi: "AI Buy-Zone Check (OpenRouter)",
    tabSRMatrix: "Support & Resistance Matrix",
    tabBacktest: "Walk-Forward Backtest",
    tabMcp: "MCP Server",
    tabNews: "News",
    importCsvBtn: "Import TR / PP CSV",
    scanPfBtn: "Send Top Holdings to Radar",
    pfColAsset: "Asset",
    pfColShares: "Shares",
    pfColBuyIn: "FIFO Buy-In",
    pfColPrice: "Live (€)",
    pfColValue: "Value (€)",
    pfColPnl: "P&L (€ / %)",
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
    disclaimer: "Open-source quantitative research tool — not financial advice. Local SQLite portfolio is gitignored.",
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
  },
  de: {
    subtitle: "Kaufzonen-, CRV- & Chart-Radar",
    stratSwing: "Swing (Kurzfristig)",
    stratPosition: "Position (Mittelfristig)",
    stratLongterm: "Investor (Langfristig)",
    ccyNative: "Orig.",
    watchlistRadar: "Kaufzonen-Radar",
    scanNow: "Scannen",
    presetLabel: "Preset-Auswahl",
    customTickersLabel: "Ticker (z. B. NVDA, SYM, 9880.HK, HOT.DE)",
    loadingScan: "Scanne potentielle Kaufzonen...",
    srZones: "S/R",
    trendToggle: "Trendkanal",
    measureBtn: "Messen %",
    tabPortfolio: "Mein Depot & Buy-Ins (SQLite)",
    tabRiskAi: "AI-Kaufzonen-Check (OpenRouter)",
    tabSRMatrix: "Starke Unterstützungen & Widerstände",
    tabBacktest: "Walk-Forward-Backtest",
    tabMcp: "MCP-Server",
    tabNews: "News",
    importCsvBtn: "TR / PP CSV importieren",
    scanPfBtn: "Top-Depotwerte in Radar laden",
    pfColAsset: "Wertpapier",
    pfColShares: "Stück",
    pfColBuyIn: "FIFO Buy-In",
    pfColPrice: "Aktuell (€)",
    pfColValue: "Wert (€)",
    pfColPnl: "G/V (€ / %)",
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
    disclaimer: "Open-Source-Analysewerkzeug — keine Anlageberatung. Lokale SQLite-Datenbank ist per .gitignore geschützt.",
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
  },
};

const state = {
  lang: localStorage.getItem("rradar_lang") || "de",
  strategy: localStorage.getItem("rradar_strategy") || "swing",
  timeframe: localStorage.getItem("rradar_tf") || "1d",
  currencyMode: localStorage.getItem("rradar_ccy") || "EUR",
  presets: {},
  portfolio: null,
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

function t(key) {
  return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
}

function bi(obj) {
  if (!obj) return "";
  if (typeof obj === "string") return obj;
  return obj[state.lang] || obj.en || "";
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

function statusBadgeText(status, distPct) {
  const d = distPct !== null && distPct !== undefined ? ` (${distPct >= 0 ? "+" : ""}${distPct.toFixed(1)}%)` : "";
  if (status === "IN_ZONE") return t("inZoneBadge");
  if (status === "APPROACHING") return `${t("nearZoneBadge")}${d}`;
  return `${t("limitZoneBadge")}${d}`;
}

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
  }
  const inp = document.getElementById("mcpArgsInput");
  if (inp) inp.value = JSON.stringify(sample);
}

/* ============================================================================
   INTERACTIVE % & BARS MEASUREMENT RULER
   ============================================================================ */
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
    layout: { background: { type: "solid", color: "#0b0f17" }, textColor: "#94a3b8" },
    grid: { vertLines: { color: "#172033" }, horzLines: { color: "#172033" } },
    crosshair: { mode: LightweightCharts.CrosshairMode.Normal },
    rightPriceScale: { borderColor: "#243147" },
    timeScale: { borderColor: "#243147", timeVisible: true },
  });

  candleSeries = mainChart.addCandlestickSeries({
    upColor: "#10b981",
    downColor: "#ef4444",
    borderVisible: false,
    wickUpColor: "#10b981",
    wickDownColor: "#ef4444",
  });

  volumeSeries = mainChart.addHistogramSeries({ priceFormat: { type: "volume" }, priceScaleId: "" });
  volumeSeries.priceScale().applyOptions({ scaleMargins: { top: 0.82, bottom: 0 } });

  ema20Series = mainChart.addLineSeries({ color: "#38bdf8", lineWidth: 1, priceLineVisible: false, crosshairMarkerVisible: false });
  ema50Series = mainChart.addLineSeries({ color: "#f59e0b", lineWidth: 1, priceLineVisible: false, crosshairMarkerVisible: false });
  ema200Series = mainChart.addLineSeries({ color: "#a855f7", lineWidth: 2, priceLineVisible: false, crosshairMarkerVisible: false });

  // Regression Trend Channel Series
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

  // Interactive % Ruler events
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
    mainChart.applyOptions({ width: container.clientWidth, height: container.clientHeight });
    clearRuler();
  }).observe(container);
}

function clearPriceLines() {
  priceLines.forEach((pl) => candleSeries.removePriceLine(pl));
  priceLines = [];
}

function drawChartOverlays(analysis) {
  clearPriceLines();
  const plan = getSelectedZonePlan(analysis);
  if (!plan) return;
  const showZones = document.getElementById("chkZones").checked;
  const showFib = document.getElementById("chkFib").checked;

  // 1. Personal FIFO Buy-In Line (if in local SQLite portfolio!)
  if (analysis.holding && analysis.holding.buy_in_eur > 0) {
    const h = analysis.holding;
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

  // 2. Target 2, Target 1, Buy Zone Entry/Low, Stop-Loss
  priceLines.push(
    candleSeries.createPriceLine({
      price: plan.target_2,
      color: "#10b981",
      lineWidth: 2,
      lineStyle: LightweightCharts.LineStyle.Dashed,
      axisLabelVisible: true,
      title: `${t("lineTarget2")} (${plan.rr_ratio}R)`,
    })
  );
  priceLines.push(
    candleSeries.createPriceLine({
      price: plan.target_1,
      color: "#14b8a6",
      lineWidth: 1,
      lineStyle: LightweightCharts.LineStyle.Dotted,
      axisLabelVisible: true,
      title: t("lineTarget1"),
    })
  );
  priceLines.push(
    candleSeries.createPriceLine({
      price: plan.entry_price,
      color: "#3b82f6",
      lineWidth: 2,
      lineStyle: LightweightCharts.LineStyle.Solid,
      axisLabelVisible: true,
      title: `${t("lineZoneEntry")} (${plan.zone_id})`,
    })
  );
  if (plan.zone_low && Math.abs(plan.entry_price - plan.zone_low) > 0.001) {
    priceLines.push(
      candleSeries.createPriceLine({
        price: plan.zone_low,
        color: "#38bdf8",
        lineWidth: 1,
        lineStyle: LightweightCharts.LineStyle.Dashed,
        axisLabelVisible: false,
        title: t("lineZoneLow"),
      })
    );
  }
  priceLines.push(
    candleSeries.createPriceLine({
      price: plan.stop_loss,
      color: "#ef4444",
      lineWidth: 2,
      lineStyle: LightweightCharts.LineStyle.Solid,
      axisLabelVisible: true,
      title: t("lineStop"),
    })
  );

  // 3. Strong S/R Lines
  if (showZones) {
    analysis.supports.slice(0, 3).forEach((s) => {
      const isFortress = s.tier === "FORTRESS";
      const isStrong = s.tier === "STRONG" || isFortress;
      priceLines.push(
        candleSeries.createPriceLine({
          price: s.price,
          color: isFortress ? "rgba(16, 185, 129, 0.8)" : (isStrong ? "rgba(20, 184, 166, 0.5)" : "rgba(148, 163, 184, 0.25)"),
          lineWidth: isFortress ? 2 : 1,
          lineStyle: isFortress ? LightweightCharts.LineStyle.Solid : LightweightCharts.LineStyle.Dotted,
          axisLabelVisible: isStrong,
          title: `${tierLabel(s.tier)} ${t("supShort")} (${s.strength_score}%)`,
        })
      );
    });
    analysis.resistances.slice(0, 3).forEach((r) => {
      const isFortress = r.tier === "FORTRESS";
      const isStrong = r.tier === "STRONG" || isFortress;
      priceLines.push(
        candleSeries.createPriceLine({
          price: r.price,
          color: isFortress ? "rgba(239, 68, 68, 0.8)" : (isStrong ? "rgba(248, 113, 113, 0.5)" : "rgba(148, 163, 184, 0.25)"),
          lineWidth: isFortress ? 2 : 1,
          lineStyle: isFortress ? LightweightCharts.LineStyle.Solid : LightweightCharts.LineStyle.Dotted,
          axisLabelVisible: isStrong,
          title: `${tierLabel(r.tier)} ${t("resShort")} (${r.strength_score}%)`,
        })
      );
    });
  }

  // 4. Auto-Fibonacci Retracement Levels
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
}

/* ============================================================================
   PORTFOLIO (LOCAL SQLITE) FUNCTIONS
   ============================================================================ */
async function loadPortfolio() {
  const res = await fetch("/api/portfolio");
  if (!res.ok) return;
  const pf = await res.json();
  state.portfolio = pf;
  renderPortfolioTable();
}

function renderPortfolioTable() {
  const pf = state.portfolio;
  const tbody = document.getElementById("pfTableBody");
  const chips = document.getElementById("pfSummaryChips");
  if (!pf || !pf.count) {
    chips.innerHTML = `<span class="muted">0 positions in local SQLite — upload your TR Transaktionsexport.csv or PP CSV.</span>`;
    tbody.innerHTML = `<tr><td colspan="8" class="muted">No local portfolio imported yet.</td></tr>`;
    return;
  }

  const pnlCls = pf.total_pnl_eur >= 0 ? "text-success" : "text-danger";
  const sign = pf.total_pnl_eur >= 0 ? "+" : "";
  chips.innerHTML = `
    <span class="metric-chip">Pos: <strong>${pf.count}</strong></span>
    <span class="metric-chip">Wert: <strong>${pf.total_market_value_eur.toFixed(2)} €</strong></span>
    <span class="metric-chip">Invest: <strong>${pf.total_invested_eur.toFixed(2)} €</strong></span>
    <span class="metric-chip">G/V: <strong class="${pnlCls}">${sign}${pf.total_pnl_eur.toFixed(2)} € (${sign}${pf.total_pnl_pct.toFixed(1)}%)</strong></span>
    <span class="metric-chip" title="Unrealized losses available for German stock loss pot">Verlust-Ernte (Rot): <strong class="text-danger">${pf.loss_harvest_pot_eur.toFixed(2)} €</strong></span>
    <span class="metric-chip">Dividenden: <strong class="text-success">+${pf.total_dividends_eur.toFixed(2)} €</strong></span>
  `;

  tbody.innerHTML = pf.holdings
    .map((h) => {
      const cls = h.pnl_eur >= 0 ? "text-success" : "text-danger";
      const s = h.pnl_eur >= 0 ? "+" : "";
      return `
        <tr class="pf-row-click" data-sym="${h.ticker}">
          <td><strong>${h.name}</strong> <span class="muted">(${h.ticker})</span></td>
          <td>${h.shares}</td>
          <td>${h.buy_in_eur.toFixed(2)} €</td>
          <td>${h.current_price_eur > 0 ? h.current_price_eur.toFixed(2) + " €" : "--"}</td>
          <td><strong>${h.market_value_eur.toFixed(2)} €</strong></td>
          <td class="${cls}"><strong>${s}${h.pnl_eur.toFixed(2)} €</strong> (${s}${h.pnl_pct.toFixed(1)}%)</td>
          <td>${h.weight_pct.toFixed(1)}%</td>
          <td><span class="pf-tag tag-${h.signal_badge}">${h.signal_badge}</span></td>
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

/* ============================================================================
   MAIN RENDERING & EVENTS
   ============================================================================ */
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
    card.innerHTML = `
      <div class="scan-top">
        <span class="scan-sym">${row.symbol}</span>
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

  document.getElementById("activeSymbol").textContent = `${a.symbol} · ${a.exchange}`;
  document.getElementById("activeName").textContent = a.name;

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

    mainChart.timeScale().fitContent();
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

  const sel = document.getElementById("presetSelect");
  Array.from(sel.options).forEach((opt) => {
    const p = state.presets[opt.value];
    if (p) opt.textContent = bi(p.label);
  });

  renderScanList();
  renderPortfolioTable();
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
  renderTickerDetails(await res.json(), true);
}

function renderAiResult(ai) {
  state.activeAiResult = ai;
  const bulls = (ai.bull_points || []).map((b) => `<li>${bi(b)}</li>`).join("");
  const risks = (ai.risk_points || []).map((r) => `<li>${bi(r)}</li>`).join("");
  const zoneEvalHtml = ai.zone_evaluation
    ? `<div style="margin:6px 0;padding:6px 8px;background:#0f172a;border-radius:5px;font-size:12px;"><strong>${ai.recommended_zone}:</strong> ${bi(ai.zone_evaluation)}</div>`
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
      btChart = LightweightCharts.createChart(container, {
        layout: { background: { type: "solid", color: "#182132" }, textColor: "#94a3b8" },
        grid: { vertLines: { color: "#243147" }, horzLines: { color: "#243147" } },
        rightPriceScale: { borderColor: "#243147" },
        timeScale: { borderColor: "#243147" },
      });
      btStratSeries = btChart.addLineSeries({ color: "#10b981", lineWidth: 2, title: "Strategy" });
      btBhSeries = btChart.addLineSeries({ color: "#64748b", lineWidth: 1, title: "Buy & Hold" });
    }
    btChart.applyOptions({ width: container.clientWidth, height: container.clientHeight });
    btStratSeries.setData(bt.equity_curve.map((p) => ({ time: p.time, value: p.strategy })));
    btBhSeries.setData(bt.equity_curve.map((p) => ({ time: p.time, value: p.buy_hold })));
    btChart.timeScale().fitContent();
  } finally {
    btn.disabled = false;
  }
}

async function bootstrap() {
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
  Object.entries(state.presets).forEach(([key, val]) => {
    const opt = document.createElement("option");
    opt.value = key;
    opt.textContent = bi(val.label);
    sel.appendChild(opt);
  });

  const savedSymbols = localStorage.getItem("rradar_symbols");
  if (savedSymbols) {
    document.getElementById("symbolsInput").value = savedSymbols;
  } else {
    sel.value = "robotics_ai";
    document.getElementById("symbolsInput").value = state.presets.robotics_ai.symbols.join(", ");
  }

  sel.addEventListener("change", () => {
    const p = state.presets[sel.value];
    if (p) {
      document.getElementById("symbolsInput").value = p.symbols.join(", ");
      runWatchlistScan();
    }
  });

  document.getElementById("btnMeasure").addEventListener("click", () => {
    state.measureMode = !state.measureMode;
    document.getElementById("btnMeasure").classList.toggle("active", state.measureMode);
    if (!state.measureMode) clearRuler();
  });

  document.getElementById("csvFileInput").addEventListener("change", async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const csvText = await file.text();
    const r = await fetch("/api/portfolio/import", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ csv_text: csvText }),
    });
    if (r.ok) {
      await loadPortfolio();
      if (state.selectedSymbol) await loadTicker(state.selectedSymbol);
    }
  });

  document.getElementById("btnRefreshPf").addEventListener("click", loadPortfolio);
  document.getElementById("btnScanPortfolio").addEventListener("click", () => {
    if (!state.portfolio || !state.portfolio.holdings?.length) return;
    const topSyms = state.portfolio.holdings
      .filter((h) => h.ticker && h.ticker !== "FTCHQ")
      .slice(0, 15)
      .map((h) => h.ticker)
      .join(", ");
    document.getElementById("symbolsInput").value = topSyms;
    runWatchlistScan();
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
      document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
      document.querySelectorAll(".tab-pane").forEach((p) => p.classList.remove("active"));
      btn.classList.add("active");
      document.getElementById(btn.dataset.tab).classList.add("active");
    });
  });

  ["chkEma", "chkTrend"].forEach((id) => {
    document.getElementById(id).addEventListener("change", () => {
      if (state.activeAnalysis) renderTickerDetails(state.activeAnalysis, true);
    });
  });
  ["chkZones", "chkFib"].forEach((id) => {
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
  loadPortfolio();
  await runWatchlistScan();
}

window.addEventListener("DOMContentLoaded", bootstrap);
