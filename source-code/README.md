# Source Code — QR Code + Brochure Download Site

## Files
- `generate_qr.py` — Python script that generates a QR code for any URL (uses the `qrcode` package).
- `update_qr.sh` — Convenience shell script: regenerates the QR for a given URL and saves a copy on your Desktop.
- `server.py` — Local test server for previewing the site (`site/index.html` + PDF).
- `../index.html` — The live landing page source (with the Download button).
- `../CELEBRATION OF LIFE BROCHURE FOR EDITH ANKU.pdf` — The PDF served for download.

## How the filename + offline flow works
1. The QR encodes the URL: `https://angexkami001-bot.github.io/edith-anku-brochure/`
2. Scanning opens `index.html`.
3. Clicking **Download Brochure (PDF)** downloads the file with `download="CELEBRATION OF LIFE BROCHURE FOR EDITH ANKU.pdf"` (the PDF file on disk is also named that).
4. Once saved on the phone/computer, the PDF can be opened offline.

## Regenerating the QR yourself

```bash
python3 -m venv .venv
.venv/bin/pip install "qrcode[pil]"
.venv/bin/python generate_qr.py --url "https://angexkami001-bot.github.io/edith-anku-brochure/"
```

## Hosting
Hosted for free on GitHub Pages from this repository (`main` branch, root folder).
