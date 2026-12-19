from __future__ import annotations

import json
import httpx

from rradar.config import SETTINGS
from rradar.models import AICheckResult, BilingualText, TickerAnalysis


def _deterministic_fallback(analysis: TickerAnalysis) -> AICheckResult:
    """Zero-key deterministic risk & catalyst synthesis when no external LLM key is configured."""
    has_blocker = any(g.level == "block" for g in analysis.guardrails)
    has_warn = any(g.level == "warn" for g in analysis.guardrails)

    if has_blocker:
        verdict = "AVOID"
        headline = BilingualText(
            en="High Event Risk Detected — Defer Entry",
            de="Akutes Event-Risiko erkannt — Einstieg zurückstellen",
        )
    elif analysis.ticket.actionable and not has_warn:
        verdict = "GO"
        headline = BilingualText(
            en=f"Clean Technical Asymmetry ({analysis.ticket.rr_ratio:.2f}:1 R:R)",
            de=f"Sauberes asymmetrisches Setup (CRV {analysis.ticket.rr_ratio:.2f}:1)",
        )
    elif analysis.ticket.actionable and has_warn:
        verdict = "CAUTION"
        headline = BilingualText(
            en="Actionable Setup with Execution / Volatility Guardrails",
            de="Handelbares Setup mit Volatilitäts- / Ausführungs-Hinweisen",
        )
    else:
        verdict = "CAUTION"
        headline = BilingualText(
            en=f"Patience: Set Limit Alert Near {analysis.ticket.optimal_pullback_entry:.2f}",
            de=f"Geduld: Limit-Alarm nahe {analysis.ticket.optimal_pullback_entry:.2f} setzen",
        )

    bulls = list(analysis.ticket.reasons[:3])
    if analysis.trend_regime == "BULLISH":
        bulls.append(
            BilingualText(
                en="Long-term trend filter (EMA 200) acts as structural tailwind.",
                de="Langfristiger Trendfilter (EMA 200) liefert strukturellen Rückenwind.",
            )
        )

    risks = [
        BilingualText(
            en=f"{g.title.en}: {g.detail.en}",
            de=f"{g.title.de}: {g.detail.de}",
        )
        for g in analysis.guardrails
        if g.level in ("block", "warn")
    ]
    if not risks:
        risks.append(
            BilingualText(
                en=f"Respect hard invalidation Stop-Loss at {analysis.ticket.stop_loss:.2f} (max risk {analysis.ticket.risk_amount:.2f}).",
                de=f"Harten Stop-Loss bei {analysis.ticket.stop_loss:.2f} strikt einhalten (Maximalrisiko {analysis.ticket.risk_amount:.2f}).",
            )
        )

    return AICheckResult(
        provider="rradar-quant-co-pilot (Zero-Key Mode)",
        verdict=verdict,
        headline=headline,
        bull_points=bulls[:3],
        risk_points=risks[:3],
    )


def run_ai_catalyst_check(analysis: TickerAnalysis) -> AICheckResult:
    """Run LLM catalyst & headline synthesis if GEMINI_API_KEY or OPENAI_API_KEY is present; otherwise clean deterministic fallback."""
    headlines_txt = "\n".join(
        f"- {h.title} ({h.publisher}, {h.published_at})" for h in analysis.headlines[:5]
    ) or "No recent headlines."

    prompt = (
        "You are an institutional swing-trading risk analyst. Do NOT predict prices. "
        "Evaluate the quantitative setup combined with recent news and event risks, and return STRICT JSON matching:\n"
        '{"verdict":"GO|CAUTION|AVOID","headline":{"en":"...","de":"..."},'
        '"bull_points":[{"en":"...","de":"..."}],"risk_points":[{"en":"...","de":"..."}]}\n\n'
        f"Symbol: {analysis.symbol} ({analysis.name})\n"
        f"Price: {analysis.last_price} {analysis.currency} | Regime: {analysis.trend_regime} | RSI14: {analysis.rsi14:.1f}\n"
        f"Setup: {analysis.ticket.setup_type} | Score: {analysis.ticket.score}/100 | R:R: {analysis.ticket.rr_ratio}:1\n"
        f"Entry: {analysis.ticket.entry} | Stop: {analysis.ticket.stop_loss} | Target2: {analysis.ticket.target_2}\n"
        f"Days to Earnings: {analysis.days_to_earnings}\n"
        f"Recent Headlines:\n{headlines_txt}"
    )

    # 1. Google Gemini REST API
    if SETTINGS.gemini_api_key:
        try:
            url = (
                f"https://generativelanguage.googleapis.com/v1beta/models/"
                f"{SETTINGS.gemini_model}:generateContent"
            )
            resp = httpx.post(
                url,
                params={"key": SETTINGS.gemini_api_key},
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"responseMimeType": "application/json"},
                },
                timeout=12.0,
            )
            if resp.status_code == 200:
                text = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
                parsed = json.loads(text)
                return AICheckResult(
                    provider=f"Google Gemini ({SETTINGS.gemini_model})",
                    **parsed,
                )
        except Exception:
            pass

    # 2. OpenAI / Ollama compatible REST API
    if SETTINGS.openai_api_key:
        try:
            url = f"{SETTINGS.openai_base_url.rstrip('/')}/chat/completions"
            resp = httpx.post(
                url,
                headers={"Authorization": f"Bearer {SETTINGS.openai_api_key}"},
                json={
                    "model": SETTINGS.openai_model,
                    "response_format": {"type": "json_object"},
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.2,
                },
                timeout=12.0,
            )
            if resp.status_code == 200:
                text = resp.json()["choices"][0]["message"]["content"]
                parsed = json.loads(text)
                return AICheckResult(
                    provider=f"OpenAI ({SETTINGS.openai_model})",
                    **parsed,
                )
        except Exception:
            pass

    return _deterministic_fallback(analysis)
