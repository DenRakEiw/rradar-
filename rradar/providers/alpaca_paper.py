from __future__ import annotations

from typing import Any
import httpx

from rradar.config import SETTINGS
from rradar.models import PaperOrderRequest


def is_alpaca_configured() -> bool:
    return bool(SETTINGS.alpaca_api_key and SETTINGS.alpaca_secret_key)


def submit_alpaca_bracket_order(req: PaperOrderRequest) -> dict[str, Any]:
    """Submit a bracket limit order (Entry + Stop-Loss + Take-Profit) to Alpaca Paper Trading."""
    if not is_alpaca_configured():
        raise RuntimeError(
            "Alpaca Paper API keys are not configured in local .env file."
        )

    # Guardrail: only allow paper endpoint by default unless user explicitly configured otherwise
    base_url = SETTINGS.alpaca_base_url.rstrip("/")
    payload = {
        "symbol": req.symbol.strip().upper(),
        "qty": str(req.qty),
        "side": "buy",
        "type": "limit",
        "time_in_force": "gtc",
        "limit_price": f"{req.limit_price:.2f}",
        "order_class": "bracket",
        "take_profit": {"limit_price": f"{req.take_profit:.2f}"},
        "stop_loss": {"stop_price": f"{req.stop_loss:.2f}"},
    }
    headers = {
        "APCA-API-KEY-ID": SETTINGS.alpaca_api_key,
        "APCA-API-SECRET-KEY": SETTINGS.alpaca_secret_key,
    }

    resp = httpx.post(
        f"{base_url}/v2/orders",
        json=payload,
        headers=headers,
        timeout=8.0,
    )
    if resp.status_code >= 400:
        raise RuntimeError(f"Alpaca API error ({resp.status_code}): {resp.text}")
    return resp.json()
