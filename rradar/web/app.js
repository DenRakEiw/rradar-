/* rradar v0.2 Frontend — Multi-Strategy Selector + Institutional S/R Strength Matrix + EN/DE Switcher */

const I18N = {
  en: {
    subtitle: "Multi-Strategy CRV & S/R Radar",
    stratSwing: "Swing (Short)",
    stratPosition: "Position (Medium)",
    stratLongterm: "Investor (Long-Term)",
    watchlistRadar: "Watchlist Radar",
    scanNow: "Scan",
    presetLabel: "Preset Universe",
    customTickersLabel: "Tickers (e.g. NVDA, SYM, 9880.HK, HOT.DE)",
    loadingScan: "Scanning watchlist...",
    srZones: "Strong S/R Lines",
    tabSRMatrix: "Strong Support & Resistance Matrix",
    tabRiskAi: "Setup Rationale, Guardrails & AI Co-Pilot",
    tabBacktest: "Walk-Forward Backtest",
    tabNews: "News & Catalysts",
    srSupportsTitle: "Key Support Zones (Institutional Demand)",
    srResistancesTitle: "Key Resistance Zones (Overhead Supply)",
    noSupports: "Price at multi-year lows — no historical support below.",
    noResistances: "Blue-sky breakout (All-Time / 52W High) — no overhead resistance.",
    zoneBand: "Zone",
    strengthLbl: "Strength",
    setupReasonsTitle: "Quantitative Setup Rationale",
    guardrailsTitle: "Execution & Event Guardrails",
    aiCopilotTitle: "AI Risk & Catalyst Co-Pilot",
    runAiBtn: "Run AI Check",
    aiPlaceholder: "Click \"Run AI Check\" to evaluate technical asymmetry against earnings proximity & recent headlines.",
    btHorizon: "Horizon:",
    runBacktestBtn: "Run Strategy Backtest",
    thEntry: "Entry",
    thExit: "Exit",
    thResult: "Result",
    ticketTitle: "CRV & Position Sizer",
    rrRatioLabel: "CRV / R:R Ratio",
    winrateNeeded: "Breakeven Win-Rate",
    lblTarget2: "Target 2 (Main)",
    lblTarget1: "Target 1 (Partial)",
    lblEntry: "Entry (Tranche 1)",
    lblTranche2: "Tranche 2 Add-Zone",
    lblWatch: "2.5R Pullback Limit",
    lblStop: "Invalidation / Stop",
    riskParamsTitle: "Local Risk Parameters (Browser Only)",
    lblAccount: "Account Size",
    lblRiskPct: "Max Risk / Trade (%)",
    lblMaxPosPct: "Max Position Cap (%)",
    lblMinRR: "Min CRV (R:R) Filter",
    lblShares: "Suggested Shares",
    lblCapital: "Position Value",
    lblMaxLoss: "Max Loss at Stop",
    lblTargetGain: "Reward at Target 2",
    btnPaperOrder: "Send Bracket Order to Alpaca Paper",
    disclaimer: "Open-source quantitative research tool — not financial advice. Always verify spreads & earnings dates.",
    lineTarget2: "TARGET 2",
    lineTarget1: "TARGET 1",
    lineEntry: "ENTRY",
    lineTranche2: "TRANCHE 2 DIP",
    lineWatch: "2.5R LIMIT WATCH",
    lineStop: "STOP-LOSS",
    btTrades: "Trades",
    btWinRate: "Win Rate",
    btPF: "Profit Factor",
    btStrat: "Strategy",
    btBH: "Buy & Hold",
    btDD: "Max DD",
    noNews: "No recent headlines found for this symbol.",
    bullPoints: "Tailwinds & Edge",
    riskPoints: "Key Risks & Guardrails",
    supShort: "Sup",
    resShort: "Res",
  },
  de: {
    subtitle: "Multi-Strategie CRV & S/R-Radar",
    stratSwing: "Swing (Kurzfristig)",
    stratPosition: "Position (Mittelfristig)",
    stratLongterm: "Investor (Langfristig)",
    watchlistRadar: "Watchlist-Radar",
    scanNow: "Scannen",
    presetLabel: "Preset-Auswahl",
    customTickersLabel: "Ticker (z. B. NVDA, SYM, 9880.HK, HOT.DE)",
    loadingScan: "Scanne Watchlist...",
    srZones: "Starke S/R-Linien",
    tabSRMatrix: "Starke Unterstützungen & Widerstände",
    tabRiskAi: "Setup-Logik, Risiko-Guardrails & AI-Co-Pilot",
    tabBacktest: "Walk-Forward-Backtest",
    tabNews: "News & Katalysatoren",
    srSupportsTitle: "Starke Unterstützungen (Kaufzonen)",
    srResistancesTitle: "Starke Widerstände (Verkaufszonen)",
    noSupports: "Mehrjahrestief — keine historische Unterstützung darunter.",
    noResistances: "Freier Ausbruch (52W-/Allzeithoch) — kein Widerstand darüber.",
    zoneBand: "Zone",
    strengthLbl: "Stärke",
    setupReasonsTitle: "Quantitative Setup-Begründung",
    guardrailsTitle: "Ausführungs- & Event-Guardrails",
    aiCopilotTitle: "AI Risiko- & Katalysator-Check",
    runAiBtn: "AI-Check starten",
    aiPlaceholder: "Klicke auf \"AI-Check starten\", um CRV-Setup, Quartalszahlen-Abstand & aktuelle News gemeinsam zu prüfen.",
    btHorizon: "Zeitraum:",
    runBacktestBtn: "Strategie-Backtest starten",
    thEntry: "Einstieg",
    thExit: "Ausstieg",
    thResult: "Ergebnis",
    ticketTitle: "CRV & Positionsgröße",
    rrRatioLabel: "CRV (Chance / Risiko)",
    winrateNeeded: "Nötige Trefferquote",
    lblTarget2: "Kursziel 2 (Hauptziel)",
    lblTarget1: "Kursziel 1 (Teilgewinn)",
    lblEntry: "Einstieg (Tranche 1)",
    lblTranche2: "Tranche 2 Nachkauf-Zone",
    lblWatch: "2,5R Pullback-Limit",
    lblStop: "Invalidierung / Stop",
    riskParamsTitle: "Lokale Risiko-Parameter (nur im Browser)",
    lblAccount: "Kontogröße",
    lblRiskPct: "Max. Risiko / Trade (%)",
    lblMaxPosPct: "Max. Positionsgröße (%)",
    lblMinRR: "Mindest-CRV-Filter",
    lblShares: "Empfohlene Stückzahl",
    lblCapital: "Positionswert",
    lblMaxLoss: "Max. Verlust am Stop",
    lblTargetGain: "Gewinn bei Ziel 2",
    btnPaperOrder: "Bracket-Order an Alpaca Paper senden",
    disclaimer: "Open-Source-Analysewerkzeug — keine Anlageberatung. Spreads, Handelszeiten & Quartalszahlen stets prüfen.",
    lineTarget2: "ZIEL 2",
    lineTarget1: "ZIEL 1",
    lineEntry: "EINSTIEG",
    lineTranche2: "TRANCHE 2 NACHKAUF",
    lineWatch: "2,5R LIMIT-ZONE",
    lineStop: "STOP-LOSS",
    btTrades: "Trades",
    btWinRate: "Trefferquote",
    btPF: "Profit-Faktor",
    btStrat: "Strategie",
    btBH: "Buy & Hold",
    btDD: "Max. Drawdown",
    noNews: "Keine aktuellen Schlagzeilen für dieses Symbol gefunden.",
    bullPoints: "Rückenwind & Setup-Vorteil",
    riskPoints: "Risiken & Guardrails",
    supShort: "Unt.",
    resShort: "Wid.",
  },
};

const state = {
  lang: localStorage.getItem("rradar_lang") || "de",
  strategy: localStorage.getItem("rradar_strategy") || "swing",
  timeframe: localStorage.getItem("rradar_tf") || "1d",
  presets: {},
  selectedSymbol: null,
  scanRows: [],
  activeAnalysis: null,
  activeAiResult: null,
  activeBacktest: null,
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
  return `${Number(v).toFixed(decimals)}${cur ? " " + cur : ""}`;
}

function tierLabel(tier) {
  if (state.lang === "de") {
    return { FORTRESS: "FESTUNG", STRONG: "STARK", MODERATE: "MODERAT" }[tier] || tier;
  }
  return tier;
}

function applyTranslations() {
  document.documentElement.lang = state.lang;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (key) el.textContent = t(key);
  });
  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.lang === state.lang);
  });
  document.querySelectorAll(".strat-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.strat === state.strategy);
  });
  document.querySelectorAll(".tf-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.tf === state.timeframe);
  });

  const sel = document.getElementById("presetSelect");
  Array.from(sel.options).forEach((opt) => {
    const p = state.presets[opt.value];
    if (p) opt.textContent = bi(p.label);
  });

  renderScanList();
  if (state.activeAnalysis) {
    renderTickerDetails(state.activeAnalysis, false);
  }
  if (state.activeAiResult) {
    renderAiResult(state.activeAiResult);
  }
  if (state.activeBacktest) {
    renderBacktestStats(state.activeBacktest);
  }
}

function initCharts() {
  const container = document.getElementById("tvChart");
  mainChart = LightweightCharts.createChart(container, {
    layout: {
      background: { type: "solid", color: "#0b0f17" },
      textColor: "#94a3b8",
    },
    grid: {
      vertLines: { color: "#172033" },
      horzLines: { color: "#172033" },
    },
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

  volumeSeries = mainChart.addHistogramSeries({
    priceFormat: { type: "volume" },
    priceScaleId: "",
  });
  volumeSeries.priceScale().applyOptions({
    scaleMargins: { top: 0.82, bottom: 0 },
  });

  ema20Series = mainChart.addLineSeries({ color: "#38bdf8", lineWidth: 1, priceLineVisible: false });
  ema50Series = mainChart.addLineSeries({ color: "#f59e0b", lineWidth: 1, priceLineVisible: false });
  ema200Series = mainChart.addLineSeries({ color: "#a855f7", lineWidth: 2, priceLineVisible: false });

  new ResizeObserver(() => {
    mainChart.applyOptions({
      width: container.clientWidth,
      height: container.clientHeight,
    });
  }).observe(container);
}

function clearPriceLines() {
  priceLines.forEach((pl) => candleSeries.removePriceLine(pl));
  priceLines = [];
}

function drawChartOverlays(analysis) {
  clearPriceLines();
  const tk = analysis.ticket;
  const showZones = document.getElementById("chkZones").checked;

  // Target 2
  priceLines.push(
    candleSeries.createPriceLine({
      price: tk.target_2,
      color: "#10b981",
      lineWidth: 2,
      lineStyle: LightweightCharts.LineStyle.Dashed,
      axisLabelVisible: true,
      title: `${t("lineTarget2")} (${tk.rr_ratio}R)`,
    })
  );

  // Target 1
  priceLines.push(
    candleSeries.createPriceLine({
      price: tk.target_1,
      color: "#14b8a6",
      lineWidth: 1,
      lineStyle: LightweightCharts.LineStyle.Dotted,
      axisLabelVisible: true,
      title: t("lineTarget1"),
    })
  );

  // Entry or Pullback Watch
  if (tk.actionable) {
    priceLines.push(
      candleSeries.createPriceLine({
        price: tk.entry,
        color: "#3b82f6",
        lineWidth: 2,
        lineStyle: LightweightCharts.LineStyle.Solid,
        axisLabelVisible: true,
        title: t("lineEntry"),
      })
    );
    if (tk.tranche_2_entry && state.strategy !== "swing") {
      priceLines.push(
        candleSeries.createPriceLine({
          price: tk.tranche_2_entry,
          color: "#38bdf8",
          lineWidth: 1,
          lineStyle: LightweightCharts.LineStyle.Dashed,
          axisLabelVisible: true,
          title: t("lineTranche2"),
        })
      );
    }
  } else {
    priceLines.push(
      candleSeries.createPriceLine({
        price: tk.optimal_pullback_entry,
        color: "#f59e0b",
        lineWidth: 2,
        lineStyle: LightweightCharts.LineStyle.Dashed,
        axisLabelVisible: true,
        title: t("lineWatch"),
      })
    );
  }

  // Stop-Loss
  priceLines.push(
    candleSeries.createPriceLine({
      price: tk.stop_loss,
      color: "#ef4444",
      lineWidth: 2,
      lineStyle: LightweightCharts.LineStyle.Solid,
      axisLabelVisible: true,
      title: t("lineStop"),
    })
  );

  // Institutional S/R Zones on Chart (FORTRESS & STRONG highlighted clearly)
  if (showZones) {
    analysis.supports.slice(0, 3).forEach((s) => {
      const isFortress = s.tier === "FORTRESS";
      const isStrong = s.tier === "STRONG" || isFortress;
      priceLines.push(
        candleSeries.createPriceLine({
          price: s.price,
          color: isFortress ? "rgba(16, 185, 129, 0.85)" : (isStrong ? "rgba(20, 184, 166, 0.55)" : "rgba(148, 163, 184, 0.3)"),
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
          color: isFortress ? "rgba(239, 68, 68, 0.85)" : (isStrong ? "rgba(248, 113, 113, 0.55)" : "rgba(148, 163, 184, 0.3)"),
          lineWidth: isFortress ? 2 : 1,
          lineStyle: isFortress ? LightweightCharts.LineStyle.Solid : LightweightCharts.LineStyle.Dotted,
          axisLabelVisible: isStrong,
          title: `${tierLabel(r.tier)} ${t("resShort")} (${r.strength_score}%)`,
        })
      );
    });
  }
}

function renderSRMatrix(analysis) {
  const supWrap = document.getElementById("supportsMatrix");
  const resWrap = document.getElementById("resistancesMatrix");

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
        <div class="sr-bar-track">
          <div class="sr-bar-fill ${kind}" style="width: ${z.strength_score}%;"></div>
        </div>
        <div class="sr-tags">${tagsHtml}</div>
      </div>
    `;
  };

  supWrap.innerHTML = analysis.supports.length
    ? analysis.supports.slice(0, 4).map((s) => renderZoneCard(s, "support")).join("")
    : `<p class="muted">${t("noSupports")}</p>`;

  resWrap.innerHTML = analysis.resistances.length
    ? analysis.resistances.slice(0, 4).map((r) => renderZoneCard(r, "resistance")).join("")
    : `<p class="muted">${t("noResistances")}</p>`;
}

function recalculateClientPositionSize() {
  if (!state.activeAnalysis) return;
  const a = state.activeAnalysis;
  const tk = a.ticket;
  const entry = tk.entry;
  const riskPerShare = Math.max(entry - tk.stop_loss, 0.001);
  const rewardPerShare = Math.max(tk.target_2 - entry, 0);

  const maxRiskCash = state.accountSize * (state.riskPct / 100.0);
  const maxPosCash = state.accountSize * (state.maxPosPct / 100.0);

  const sharesByRisk = Math.floor(maxRiskCash / riskPerShare);
  const sharesByCap = entry > 0 ? Math.floor(maxPosCash / entry) : 0;
  const shares = Math.max(0, Math.min(sharesByRisk, sharesByCap));

  const posVal = shares * entry;
  const posPct = state.accountSize > 0 ? (posVal / state.accountSize) * 100 : 0;
  const riskAmt = shares * riskPerShare;
  const rewardAmt = shares * rewardPerShare;

  document.getElementById("valShares").textContent = `${shares} pcs`;
  document.getElementById("valPosValue").textContent = `${posVal.toFixed(2)} ${a.currency} (${posPct.toFixed(1)}%)`;
  document.getElementById("valRiskAmt").textContent = `-${riskAmt.toFixed(2)} ${a.currency}`;
  document.getElementById("valRewardAmt").textContent = `+${rewardAmt.toFixed(2)} ${a.currency}`;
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
    const rrClass = row.actionable ? "rr-good" : "rr-wait";
    const supTxt = row.nearest_support
      ? `${t("supShort")}: ${fmtPrice(row.nearest_support)} (${row.nearest_support_score}%)`
      : `${t("supShort")}: --`;
    const resTxt = row.nearest_resistance
      ? `${t("resShort")}: ${fmtPrice(row.nearest_resistance)} (${row.nearest_resistance_score}%)`
      : `${t("resShort")}: --`;

    card.innerHTML = `
      <div class="scan-top">
        <span class="scan-sym">${row.symbol}</span>
        <span class="scan-rr ${rrClass}">CRV ${row.rr_ratio.toFixed(2)}:1</span>
      </div>
      <div class="scan-mid">
        <span>${fmtPrice(row.last_price, row.currency)} <strong class="${chgColor}">(${chgSign}${row.change_pct.toFixed(2)}%)</strong></span>
        <span>52W: ${row.drawdown_52w_pct.toFixed(1)}% · S:${row.score}</span>
      </div>
      <div class="scan-sr-mini">
        <span class="text-success">${supTxt}</span>
        <span class="text-danger">${resTxt}</span>
      </div>
      <div class="scan-bot">
        <span>${bi(row.summary)}</span>
      </div>
    `;
    card.addEventListener("click", () => loadTicker(row.symbol));
    wrap.appendChild(card);
  });
}

function renderTickerDetails(a, updateChartData = true) {
  state.activeAnalysis = a;
  const tk = a.ticket;

  document.getElementById("activeSymbol").textContent = `${a.symbol} · ${a.exchange}`;
  document.getElementById("activeName").textContent = a.name;

  const regEl = document.getElementById("activeRegime");
  regEl.textContent = a.trend_regime;
  regEl.className = `badge badge-${a.trend_regime}`;

  document.getElementById("activeHorizonBadge").textContent = bi(tk.holding_horizon);

  document.getElementById("activePrice").textContent = fmtPrice(a.last_price, a.currency);
  const chgEl = document.getElementById("activeChange");
  const sign = a.change_pct >= 0 ? "+" : "";
  chgEl.textContent = `${sign}${a.change_pct.toFixed(2)}%`;
  chgEl.className = `change-pill ${a.change_pct >= 0 ? "text-success" : "text-danger"}`;

  document.getElementById("active52w").textContent = `${a.drawdown_52w_pct.toFixed(1)}%`;
  document.getElementById("activeRsi").textContent = a.rsi14.toFixed(1);
  document.getElementById("activeRvol").textContent = `${a.rvol.toFixed(2)}x`;
  document.getElementById("activeAtr").textContent = `${tk.atr} (${tk.atr_pct}%)`;

  document.getElementById("scoreBadge").textContent = `${tk.score}/100`;
  const banner = document.getElementById("setupBanner");
  banner.textContent = bi(tk.summary);
  banner.className = `setup-banner ${tk.actionable ? "actionable" : "wait"}`;

  document.getElementById("valRR").textContent = `${tk.rr_ratio.toFixed(2)} : 1`;
  document.getElementById("valRR").style.color = tk.rr_ratio >= state.minRR ? "var(--green)" : "var(--amber)";
  document.getElementById("valBreakeven").textContent = `${tk.breakeven_winrate_pct.toFixed(1)}%`;

  document.getElementById("valTarget2").textContent = fmtPrice(tk.target_2, a.currency);
  document.getElementById("valTarget1").textContent = fmtPrice(tk.target_1, a.currency);
  document.getElementById("valEntry").textContent = fmtPrice(tk.entry, a.currency);

  const rowT2 = document.getElementById("rowTranche2");
  if (tk.tranche_2_entry && state.strategy !== "swing") {
    rowT2.classList.remove("hidden");
    document.getElementById("valTranche2").textContent = fmtPrice(tk.tranche_2_entry, a.currency);
  } else {
    rowT2.classList.add("hidden");
  }

  document.getElementById("valWatch").textContent = fmtPrice(tk.optimal_pullback_entry, a.currency);
  document.getElementById("valStop").textContent = fmtPrice(tk.stop_loss, a.currency);

  recalculateClientPositionSize();
  renderSRMatrix(a);

  // Reasons
  document.getElementById("reasonsList").innerHTML = tk.reasons.map((r) => `<li>${bi(r)}</li>`).join("");

  // Guardrails
  document.getElementById("guardrailsList").innerHTML = a.guardrails
    .map(
      (g) => `
      <div class="guard-item ${g.level}">
        <div class="guard-title">${bi(g.title)}</div>
        <div class="guard-detail">${bi(g.detail)}</div>
      </div>`
    )
    .join("");

  // News
  const nList = document.getElementById("newsList");
  if (!a.headlines.length) {
    nList.innerHTML = `<p class="muted">${t("noNews")}</p>`;
  } else {
    nList.innerHTML = a.headlines
      .map(
        (h) => `
        <div class="news-card">
          <a href="${h.link || "#"}" target="_blank" rel="noopener noreferrer">${h.title}</a>
          <div class="news-meta">${h.publisher} · ${h.published_at}</div>
        </div>`
      )
      .join("");
  }

  if (updateChartData && a.candles.length) {
    candleSeries.setData(
      a.candles.map((c) => ({
        time: c.time,
        open: c.open,
        high: c.high,
        low: c.low,
        close: c.close,
      }))
    );
    volumeSeries.setData(
      a.candles.map((c) => ({
        time: c.time,
        value: c.volume,
        color: c.close >= c.open ? "rgba(16, 185, 129, 0.28)" : "rgba(239, 68, 68, 0.28)",
      }))
    );

    const showEma = document.getElementById("chkEma").checked;
    ema20Series.setData(
      showEma ? a.candles.filter((c) => c.ema20 !== null).map((c) => ({ time: c.time, value: c.ema20 })) : []
    );
    ema50Series.setData(
      showEma ? a.candles.filter((c) => c.ema50 !== null).map((c) => ({ time: c.time, value: c.ema50 })) : []
    );
    ema200Series.setData(
      showEma ? a.candles.filter((c) => c.ema200 !== null).map((c) => ({ time: c.time, value: c.ema200 })) : []
    );
    mainChart.timeScale().fitContent();
  }

  drawChartOverlays(a);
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
      const targetSym =
        state.scanRows.find((r) => r.symbol === state.selectedSymbol)?.symbol ||
        state.scanRows[0].symbol;
      await loadTicker(targetSym);
    }
  } finally {
    btn.disabled = false;
  }
}

async function loadTicker(symbol) {
  state.selectedSymbol = symbol;
  state.activeAiResult = null;
  document.getElementById("aiOutput").innerHTML = `<p class="muted">${t("aiPlaceholder")}</p>`;
  renderScanList();

  const params = new URLSearchParams({
    timeframe: state.timeframe,
    strategy: state.strategy,
    account_size: String(state.accountSize),
    risk_pct: String(state.riskPct),
    max_position_pct: String(state.maxPosPct),
    min_rr: String(state.minRR),
  });
  const res = await fetch(`/api/ticker/${encodeURIComponent(symbol)}?${params}`);
  if (!res.ok) return;
  const data = await res.json();
  renderTickerDetails(data, true);
}

function renderAiResult(ai) {
  state.activeAiResult = ai;
  const bulls = ai.bull_points.map((b) => `<li>${bi(b)}</li>`).join("");
  const risks = ai.risk_points.map((r) => `<li>${bi(r)}</li>`).join("");
  document.getElementById("aiOutput").innerHTML = `
    <div style="margin-bottom:6px;">
      <span class="ai-verdict verdict-${ai.verdict}">${ai.verdict}</span>
      <strong>${bi(ai.headline)}</strong>
      <div class="muted" style="margin-top:2px;">Engine: ${ai.provider}</div>
    </div>
    <div class="muted" style="font-weight:700;margin-top:6px;">${t("bullPoints")}:</div>
    <ul class="reason-list">${bulls}</ul>
    <div class="muted" style="font-weight:700;margin-top:6px;">${t("riskPoints")}:</div>
    <ul class="reason-list">${risks}</ul>
  `;
}

async function runAiCheck() {
  if (!state.selectedSymbol) return;
  const btn = document.getElementById("btnRunAi");
  btn.disabled = true;
  try {
    const res = await fetch(
      `/api/ai/${encodeURIComponent(state.selectedSymbol)}?timeframe=${state.timeframe}&strategy=${state.strategy}&min_rr=${state.minRR}`
    );
    if (res.ok) {
      const data = await res.json();
      renderAiResult(data);
    }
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
    <span class="metric-chip">${t("btDD")}: <strong class="text-danger">-${bt.max_drawdown_pct}%</strong></span>
  `;

  const tbody = document.getElementById("btTradesBody");
  tbody.innerHTML = bt.trades
    .map((tr) => {
      const cls = tr.r_multiple > 0 ? "text-success" : "text-danger";
      return `
        <tr>
          <td>${tr.entry_date} (${tr.entry_price})</td>
          <td>${tr.exit_date} (${tr.exit_price})</td>
          <td class="${cls}"><strong>${tr.outcome}</strong></td>
          <td class="${cls}">${tr.r_multiple}R</td>
          <td class="${cls}">${tr.return_pct}%</td>
        </tr>`;
    })
    .join("");
}

async function runBacktest() {
  if (!state.selectedSymbol) return;
  const period = document.getElementById("btPeriod").value;
  const btn = document.getElementById("btnRunBacktest");
  btn.disabled = true;
  try {
    const res = await fetch(
      `/api/backtest/${encodeURIComponent(state.selectedSymbol)}?period=${period}&strategy=${state.strategy}&min_rr=${state.minRR}&risk_pct=${state.riskPct}`
    );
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

  const [statusRes, presetsRes] = await Promise.all([
    fetch("/api/status"),
    fetch("/api/presets"),
  ]);
  const status = await statusRes.json();
  state.presets = await presetsRes.json();

  document.getElementById("statusPills").innerHTML = `
    <span class="pill on">Quant v${status.version}</span>
    <span class="pill ${status.llm_enabled ? "on" : ""}">LLM: ${status.llm_enabled ? "ON" : "Rule"}</span>
  `;
  if (status.alpaca_paper_enabled) {
    document.getElementById("alpacaBox").classList.remove("hidden");
  }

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

  document.querySelectorAll(".strat-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.strategy = btn.dataset.strat;
      localStorage.setItem("rradar_strategy", state.strategy);
      // For long-term investor mode, switch away from intraday 1h/4h automatically if selected
      if (state.strategy === "longterm" && (state.timeframe === "1h" || state.timeframe === "4h")) {
        state.timeframe = "1d";
        localStorage.setItem("rradar_tf", "1d");
      }
      if (state.strategy === "longterm") {
        document.getElementById("btPeriod").value = "5y";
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

  document.getElementById("chkEma").addEventListener("change", () => {
    if (state.activeAnalysis) renderTickerDetails(state.activeAnalysis, true);
  });
  document.getElementById("chkZones").addEventListener("change", () => {
    if (state.activeAnalysis) drawChartOverlays(state.activeAnalysis);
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

  document.getElementById("btnAlpacaOrder").addEventListener("click", async () => {
    if (!state.activeAnalysis) return;
    const tk = state.activeAnalysis.ticket;
    const msg = document.getElementById("alpacaMsg");
    msg.textContent = "Submitting paper bracket order...";
    const res = await fetch("/api/paper-order", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        symbol: state.activeAnalysis.symbol,
        qty: Math.max(1, tk.shares),
        limit_price: tk.actionable ? tk.entry : tk.optimal_pullback_entry,
        stop_loss: tk.stop_loss,
        take_profit: tk.target_2,
      }),
    });
    const out = await res.json();
    msg.textContent = res.ok
      ? `Paper Order Submitted (ID: ${out.order?.id || "OK"})`
      : `Error: ${out.detail || "Failed"}`;
  });

  applyTranslations();
  await runWatchlistScan();
}

window.addEventListener("DOMContentLoaded", bootstrap);
