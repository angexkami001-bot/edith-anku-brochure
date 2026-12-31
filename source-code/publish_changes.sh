#!/usr/bin/env bash
# Publish a local index.html edit to the live GitHub Pages site.
#
# Usage:
#   ./publish_changes.sh "/path/to/the/index.html/you/edited"
#
# Example:
#   ./publish_changes.sh "/home/kami-mode/Desktop/edith-anku-brochure-site./index.html"

set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 \"/path/to/index.html\""
  exit 1
fi

SOURCE_HTML="$1"
REPO_URL="https://github.com/angexkami001-bot/edith-anku-brochure.git"
WORK_DIR="$(mktemp -d)"

cleanup() {
  rm -rf "$WORK_DIR"
}
trap cleanup EXIT

if [[ ! -f "$SOURCE_HTML" ]]; then
  echo "Error: file not found: $SOURCE_HTML"
  exit 1
fi

echo "Uploading $SOURCE_HTML to GitHub..."
git clone --quiet "$REPO_URL" "$WORK_DIR"
cp "$SOURCE_HTML" "$WORK_DIR/index.html"

cd "$WORK_DIR"
git config user.name "angexkami001-bot"
git config user.email "angexkami001-bot@users.noreply.github.com"
git add index.html

if git diff --cached --quiet; then
  echo "No changes to publish — the live site already matches this file."
  exit 0
fi

git commit --quiet -m "Update index.html"
git push --quiet origin HEAD:main

echo ""
echo "Published! GitHub Pages will update in about 1 minute."
echo "Refresh the page on your phone to see the changes:"
echo "  https://angexkami001-bot.github.io/edith-anku-brochure/"
