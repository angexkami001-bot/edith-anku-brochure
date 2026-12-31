#!/usr/bin/env python3
"""
Serve the brochure landing page + PDF locally.

Flow:
  Scan QR -> opens the site (index.html) -> tap Download -> PDF saves as:
  "CELEBRATION OF LIFE BROCHURE FOR EDITH ANKU.pdf"

Usage:
  python3 server.py --host 0.0.0.0 --port 8000

Then open: http://<your-lan-ip>:8000/
"""

from __future__ import annotations

import argparse
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SITE_DIR = BASE_DIR / "site"


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve the Edith Anku brochure site locally.")
    parser.add_argument("--host", default="0.0.0.0", help="Host/interface to bind (default: 0.0.0.0)")
    parser.add_argument("--port", type=int, default=8000, help="Port to listen on (default: 8000)")
    args = parser.parse_args()

    if not SITE_DIR.exists():
        raise SystemExit(f"ERROR: site directory not found: {SITE_DIR}")

    handler = functools.partial(SimpleHTTPRequestHandler, directory=str(SITE_DIR))
    server = ThreadingHTTPServer((args.host, args.port), handler)

    print("Serving Edith Anku brochure site")
    print(f"  Site folder : {SITE_DIR}")
    print(f"  Local URL   : http://localhost:{args.port}/")
    print(f"  Network URL : http://<your-lan-ip>:{args.port}/")
    print()
    print("Scan the QR, open the site, then tap Download.")
    print("The downloaded file will be named:")
    print('  "CELEBRATION OF LIFE BROCHURE FOR EDITH ANKU.pdf"')
    print()
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
