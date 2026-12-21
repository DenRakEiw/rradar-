from __future__ import annotations

import argparse
import os
import threading
import webbrowser
from pathlib import Path
import uvicorn

from rradar.config import SETTINGS


def main() -> None:
    parser = argparse.ArgumentParser(description="Start rradar Risk/Reward & Portfolio Terminal")
    parser.add_argument("--host", default=SETTINGS.host)
    parser.add_argument("--port", type=int, default=SETTINGS.port)
    parser.add_argument("--open", action="store_true", help="Open browser automatically")
    parser.add_argument("--reload", action="store_true", help="Enable hot reload")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Launch with an isolated fictional ~50k EUR showcase portfolio (data/demo.local.db) without touching your personal DB",
    )
    parser.add_argument(
        "--db",
        default="",
        help="Optional custom SQLite portfolio database path (overrides default data/portfolio.local.db)",
    )
    args = parser.parse_args()

    if args.db:
        os.environ["RRADAR_DB_PATH"] = str(Path(args.db).resolve())
    elif args.demo:
        demo_db = Path(__file__).resolve().parent / "data" / "demo.local.db"
        os.environ["RRADAR_DB_PATH"] = str(demo_db)
        os.environ["RRADAR_DEMO_MODE"] = "1"
        from rradar.demo_seed import seed_demo_portfolio

        seed_demo_portfolio(db_path=demo_db, force=True)

    url = f"http://{args.host}:{args.port}"
    mode_tag = " [DEMO SHOWCASE MODE — fictional sample DB]" if args.demo else ""
    print(f"\n  rradar{mode_tag} running at {url}\n")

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
