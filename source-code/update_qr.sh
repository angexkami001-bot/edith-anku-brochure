#!/usr/bin/env bash
# Regenerate the QR for any public site URL and update Desktop copy.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON="$SCRIPT_DIR/.venv/bin/python"
DESKTOP_QR="$HOME/Desktop/CELEBRATION OF LIFE BROCHURE FOR EDITH ANKU - QR.png"

if [[ $# -lt 1 ]]; then
  echo "Usage: ./update_qr.sh \"https://your-site-url\""
  exit 1
fi

URL="$1"

"$PYTHON" "$SCRIPT_DIR/generate_qr.py" --url "$URL" --output "$SCRIPT_DIR/edith-anku-brochure-qr.png"
cp "$SCRIPT_DIR/edith-anku-brochure-qr.png" "$DESKTOP_QR"
echo "Desktop QR updated to: $URL"
