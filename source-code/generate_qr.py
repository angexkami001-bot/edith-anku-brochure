#!/usr/bin/env python3
"""
Generate a QR code that links to the brochure download URL.

The download server (server.py) sets Content-Disposition so the downloaded file
is named:
  CELEBRATION OF LIFE BROCHURE FOR EDITH ANKU.pdf

Usage:
  python3 generate_qr.py --url "http://192.168.1.10:8000/download"

If --url is omitted, the script tries to detect your local LAN IP and uses:
  http://<lan-ip>:8000/download
"""

from __future__ import annotations

import argparse
import socket
from pathlib import Path

import qrcode
from qrcode.constants import ERROR_CORRECT_M

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_PORT = 8000
DEFAULT_OUTPUT = BASE_DIR / "edith-anku-brochure-qr.png"


def detect_lan_ip() -> str:
    """Best-effort LAN IP detection (no external traffic required)."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Doesn't actually send packets; used to pick the outbound interface.
        sock.connect(("8.8.8.8", 80))
        return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        sock.close()


def build_qr(url: str, output: Path) -> None:
    qr = qrcode.QRCode(
        version=None,  # auto-fit
        error_correction=ERROR_CORRECT_M,
        box_size=12,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    output.parent.mkdir(parents=True, exist_ok=True)
    img.save(output)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a QR code for the Edith Anku brochure download link.")
    parser.add_argument(
        "--url",
        help="Full URL the QR code should open (e.g. http://192.168.1.10:8000/download or a public https URL).",
    )
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help=f"Port used when auto-building a LAN URL (default: {DEFAULT_PORT})")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help=f"Output PNG path (default: {DEFAULT_OUTPUT.name})")
    args = parser.parse_args()

    url = args.url or f"http://{detect_lan_ip()}:{args.port}/download"

    build_qr(url, args.output)

    print("QR code created successfully.")
    print(f"  URL encoded : {url}")
    print(f"  QR image    : {args.output}")
    print()
    print("Next steps:")
    print("  1. Start the server:  python3 server.py --host 0.0.0.0 --port 8000")
    print("  2. Make sure the phone scanning the QR is on the same network (for LAN URLs).")
    print("  3. Scan the QR code -> the PDF downloads as:")
    print('     "CELEBRATION OF LIFE BROCHURE FOR EDITH ANKU.pdf"')
    print()
    print("For access from anywhere (not just your Wi-Fi), host server.py on a public")
    print("server/VPS and regenerate the QR with --url https://your-domain/download")


if __name__ == "__main__":
    main()
