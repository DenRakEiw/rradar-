from __future__ import annotations

import json
import re
from typing import Any
import httpx

from rradar.config import DEFAULT_OPENROUTER_MODELS, SETTINGS
from rradar.models import AICheckResult, BilingualText, TickerAnalysis


def _extract_json_dict(text: str) -> dict[str, Any]:
    """Robustly extract JSON object from raw LLM response (handles markdown fences across Claude/Gemini/GPT)."""
    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start != -1 and end != -1 and end > start:
        cleaned = cleaned[start : end + 1]
    return json.loads(cleaned)


def fetch_openrouter_models(live_refresh: bool = False) -> list[dict[str, str]]:
    """Return curated Gemini / Anthropic / OpenAI models, optionally enriched live from OpenRouter API."""
    models = list(DEFAULT_OPENROUTER_MODELS)
    if not live_refresh:
        return models

    seen = {m["id"] for m in models}
    try:
        resp = httpx.get("https://openrouter.ai/api/v1/models", timeout=6.0)
        if resp.status_code == 200:
            data = resp.json().get("data", [])
            provider_map = {
                "google/": "Google",
                "anthropic/": "Anthropic",
                "openai/": "OpenAI",
            }
            for item in data:
                mid = str(item.get("id", ""))
                if mid in seen or ":free" in mid:
                    continue
                for prefix, prov_label in provider_map.items():
                    if mid.startswith(prefix):
                        models.append(
                            {
                                "id": mid,
                                "provider": prov_label,
                                "label": str(item.get("name") or mid),
                            }
                        )
                        seen.add(mid)
                        break
    except Exception:
        pass
    return models


def _deterministic_buyzone_fallback(analysis: TickerAnalysis) -> AICheckResult:
    """Zero-key deterministic evaluation of Potential Buy Zones when no OpenRouter/LLM key is provided."""
    has_blocker = any(g.level == "block" for g in analysis.guardrails)
    z1 = analysis.buy_zones[0] if analysis.buy_zones else None
    z2 = analysis.buy_zones[1] if len(analysis.buy_zones) > 1 else None

    if has_blocker:
        verdict = "AVOID"
        rec_zone = "ZONE_2" if z2 else "WAIT"
        headline = BilingualText(
            en="Imminent Earnings Gap Risk — Do Not Place Blind Limit Orders Before Print",
            de="Akutes Quartalszahlen-Risiko — Keine blinden Limit-Orders direkt vor den Zahlen",
        )
    elif z1 and z1.status == "IN_ZONE" and z1.rr_ratio >= 2.0:
        verdict = "GO"
        rec_zone = "ZONE_1"
        headline = BilingualText(
            en=f"Price Is Inside Buy Zone 1 ({z1.zone_low:.2f}–{z1.zone_high:.2f}) · {z1.rr_ratio:.2f}:1 R:R",
            de=f"Kurs steht direkt in Kaufzone 1 ({z1.zone_low:.2f}–{z1.zone_high:.2f}) · CRV {z1.rr_ratio:.2f}:1",
        )
    elif z1:
        verdict = "LIMIT_ORDER"
        rec_zone = "ZONE_1"
        headline = BilingualText(
            en=f"Stage Limit Order in Buy Zone 1 ({z1.zone_low:.2f}–{z1.zone_high:.2f}, {z1.distance_pct:+.1f}%)",
            de=f"Limit-Order in Kaufzone 1 planen ({z1.zone_low:.2f}–{z1.zone_high:.2f}, {z1.distance_pct:+.1f} %)",
        )
    else:
        verdict = "CAUTION"
        rec_zone = "ZONE_1"
        headline = BilingualText(
            en=f"Wait for Pullback Toward {analysis.ticket.optimal_pullback_entry:.2f}",
            de=f"Auf Rücksetzer Richtung {analysis.ticket.optimal_pullback_entry:.2f} warten",
        )

    zone_eval = None
    if z1 and z2:
        zone_eval = BilingualText(
            en=f"Zone 1 ({z1.entry_price:.2f}, {z1.rr_ratio:.2f}R, Score {z1.quality_score}) is the primary entry; Zone 2 ({z2.entry_price:.2f}, {z2.rr_ratio:.2f}R, {z2.support_tier}) serves as deep fortress backup.",
            de=f"Kaufzone 1 ({z1.entry_price:.2f}, CRV {z1.rr_ratio:.2f}:1, Score {z1.quality_score}) ist der primäre Einstieg; Kaufzone 2 ({z2.entry_price:.2f}, CRV {z2.rr_ratio:.2f}:1, {z2.support_tier}) dient als tiefe Festungs-Reserve.",
        )
    elif z1:
        zone_eval = z1.rationale

    bulls = list(analysis.ticket.reasons[:2])
    if z1:
        bulls.insert(0, z1.rationale)

    risks = [
        BilingualText(
            en=f"{g.title.en}: {g.detail.en}",
            de=f"{g.title.de}: {g.detail.de}",
        )
        for g in analysis.guardrails
        if g.level in ("block", "warn")
    ]
    if not risks and z1:
        risks.append(
            BilingualText(
                en=f"Invalidate Zone 1 thesis strictly below Stop-Loss {z1.stop_loss:.2f}.",
                de=f"Kaufzone 1 ist unterhalb des Stop-Loss bei {z1.stop_loss:.2f} invalidiert.",
            )
        )

    return AICheckResult(
        provider="rradar-buyzone-engine (Zero-Key Mode — add OpenRouter key for LLM analysis)",
        verdict=verdict,
        recommended_zone=rec_zone,
        headline=headline,
        zone_evaluation=zone_eval,
        bull_points=bulls[:3],
        risk_points=risks[:3],
    )


def run_ai_catalyst_check(
    analysis: TickerAnalysis,
    openrouter_key_override: str | None = None,
    model_override: str | None = None,
) -> AICheckResult:
    """
    Evaluate Potential Buy Zones + Catalysts via OpenRouter (Gemini / Anthropic Claude / OpenAI),
    or direct Gemini/OpenAI keys, with deterministic fallback.
    """
    headlines_txt = "\n".join(
        f"- {h.title} ({h.publisher}, {h.published_at})" for h in analysis.headlines[:5]
    ) or "No recent headlines."

    zones_txt = "\n".join(
        f"- {z.zone_id} ({z.label.en}): band {z.zone_low}..{z.zone_high}, entry {z.entry_price} "
        f"({z.distance_pct:+.1f}% from current price), Stop {z.stop_loss}, Target2 {z.target_2}, "
        f"R:R {z.rr_ratio}:1, Status={z.status}, Tier={z.support_tier}, Quality={z.quality_score}/100, "
        f"Confluence={[t.en for t in z.confluence_tags]}"
        for z in analysis.buy_zones
    ) or "No distinct support buy zones detected."

    prompt = (
        "You are an institutional technical & fundamental risk co-pilot. "
        "Your main task is to evaluate the stock's POTENTIAL BUY ZONES (Kaufzonen) for the selected strategy horizon "
        f"('{analysis.strategy}' - {analysis.ticket.holding_horizon.en}). Do NOT chase overextended prices; judge whether "
        "Buy Zone 1 is strong enough to enter now / place a limit order, or if news/earnings/momentum risks suggest waiting for Buy Zone 2.\n"
        "Return ONLY valid JSON matching this schema:\n"
        '{"verdict":"GO|LIMIT_ORDER|CAUTION|AVOID","recommended_zone":"ZONE_1|ZONE_2|WAIT",'
        '"headline":{"en":"...","de":"..."},"zone_evaluation":{"en":"...","de":"..."},'
        '"bull_points":[{"en":"...","de":"..."}],"risk_points":[{"en":"...","de":"..."}]}\n\n'
        f"Symbol: {analysis.symbol} ({analysis.name}) | Current Price: {analysis.last_price} {analysis.currency}\n"
        f"52W High Drawdown: {analysis.drawdown_52w_pct:.1f}% | Trend Regime: {analysis.trend_regime} | RSI14: {analysis.rsi14:.1f}\n"
        f"Days to Earnings: {analysis.days_to_earnings} (Date: {analysis.earnings_date})\n"
        f"Detected Potential Buy Zones:\n{zones_txt}\n"
        f"Recent Headlines:\n{headlines_txt}"
    )

    # 1. OpenRouter (UI key override OR .env OPENROUTER_API_KEY)
    or_key = (openrouter_key_override or SETTINGS.openrouter_api_key).strip()
    chosen_model = (model_override or SETTINGS.openrouter_model).strip()

    if or_key:
        resp = httpx.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {or_key}",
                "HTTP-Referer": "https://github.com/DenRakEiw/rradar-",
                "X-Title": "rradar",
                "Content-Type": "application/json",
            },
            json={
                "model": chosen_model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.2,
            },
            timeout=25.0,
        )
        if resp.status_code >= 400:
            raise ValueError(f"OpenRouter API Error ({resp.status_code}): {resp.text[:240]}")
        raw_content = resp.json()["choices"][0]["message"]["content"]
        parsed = _extract_json_dict(raw_content)
        return AICheckResult(
            provider=f"OpenRouter · {chosen_model}",
            verdict=parsed.get("verdict", "LIMIT_ORDER"),
            recommended_zone=parsed.get("recommended_zone", "ZONE_1"),
            headline=parsed["headline"],
            zone_evaluation=parsed.get("zone_evaluation"),
            bull_points=parsed.get("bull_points", [])[:3],
            risk_points=parsed.get("risk_points", [])[:3],
        )

    # 2. Direct Google Gemini REST API (if configured in .env)
    if SETTINGS.gemini_api_key:
        try:
            g_model = chosen_model.replace("google/", "") if chosen_model.startswith("google/") else SETTINGS.gemini_model
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{g_model}:generateContent"
            resp = httpx.post(
                url,
                params={"key": SETTINGS.gemini_api_key},
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"responseMimeType": "application/json"},
                },
                timeout=18.0,
            )
            if resp.status_code == 200:
                text = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
                parsed = _extract_json_dict(text)
                return AICheckResult(
                    provider=f"Google Gemini ({g_model})",
                    verdict=parsed.get("verdict", "LIMIT_ORDER"),
                    recommended_zone=parsed.get("recommended_zone", "ZONE_1"),
                    headline=parsed["headline"],
                    zone_evaluation=parsed.get("zone_evaluation"),
                    bull_points=parsed.get("bull_points", [])[:3],
                    risk_points=parsed.get("risk_points", [])[:3],
                )
        except Exception:
            pass

    # 3. Direct OpenAI / Ollama compatible REST API (if configured in .env)
    if SETTINGS.openai_api_key:
        try:
            o_model = chosen_model.replace("openai/", "") if chosen_model.startswith("openai/") else SETTINGS.openai_model
            url = f"{SETTINGS.openai_base_url.rstrip('/')}/chat/completions"
            resp = httpx.post(
                url,
                headers={"Authorization": f"Bearer {SETTINGS.openai_api_key}"},
                json={
                    "model": o_model,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.2,
                },
                timeout=18.0,
            )
            if resp.status_code == 200:
                text = resp.json()["choices"][0]["message"]["content"]
                parsed = _extract_json_dict(text)
                return AICheckResult(
                    provider=f"OpenAI ({o_model})",
                    verdict=parsed.get("verdict", "LIMIT_ORDER"),
                    recommended_zone=parsed.get("recommended_zone", "ZONE_1"),
                    headline=parsed["headline"],
                    zone_evaluation=parsed.get("zone_evaluation"),
                    bull_points=parsed.get("bull_points", [])[:3],
                    risk_points=parsed.get("risk_points", [])[:3],
                )
        except Exception:
            pass

    return _deterministic_buyzone_fallback(analysis)
