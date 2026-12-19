from __future__ import annotations

import argparse
import threading
import webbrowser
import uvicorn

from rradar.config import SETTINGS


def main() -> None:
    parser = argparse.ArgumentParser(description="Start rradar Risk/Reward Scanner")
    parser.add_argument("--host", default=SETTINGS.host)
    parser.add_argument("--port", type=int, default=SETTINGS.port)
    parser.add_argument("--open", action="store_true", help="Open browser automatically")
    parser.add_argument("--reload", action="store_true", help="Enable hot reload")
    args = parser.parse_args()

    url = f"http://{args.host}:{args.port}"
    print(f"\n  rradar running at {url}\n")

    if args.open:
        threading.Timer(1.2, lambda: webbrowser.open(url)).start()

    uvicorn.run(
        "rradar.api.routes:app",
        host=args.host,
        port=args.port,
        reload=args.reload,
    )


if __name__ == "__main__":
    main()
