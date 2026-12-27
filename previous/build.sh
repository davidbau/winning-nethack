#!/usr/bin/env bash
# Build script for "A Traveler's Companion to the Mazes of Menace"
# RETIRED. The earlier manuscript (briefing.md and chapters/). The book is built by ../build.sh.
# Converts briefing.md → previous/index.html → briefing.pdf
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"  # previous/
cd "$SCRIPT_DIR/.."


VENV_DIR="$SCRIPT_DIR/../.venv"
WEASYPRINT="$VENV_DIR/bin/weasyprint"

# Check dependencies
if ! command -v pandoc &>/dev/null; then
  echo "Error: pandoc not found. Install with: brew install pandoc" >&2
  exit 1
fi

echo "=== Assembling ==="
python3 -I tools/figures.py >/dev/null
python3 -I tools/assemble.py

echo "=== Building HTML ==="
pandoc briefing.md \
  --from=markdown \
  --to=html5 \
  --template=template.html \
  --section-divs \
  --syntax-highlighting=none \
  --output=previous/index.html

echo "    → previous/index.html"

if [ -x "$WEASYPRINT" ]; then
  echo "=== Building PDF ==="
  # Print version drops web-only asides ("or more likely scrolling
  # through" — true in a browser, false on paper). Anything that's
  # accurate-on-screen-only-and-wrong-in-print belongs in this sed.
  sed -e 's/ (or more likely scrolling through)//' briefing.md > .briefing-print.md
  pandoc .briefing-print.md \
    --from=markdown \
    --to=html5 \
    --template=template.html \
    --section-divs \
    --syntax-highlighting=none \
    --output=.briefing-print.html
  "$WEASYPRINT" .briefing-print.html briefing.pdf 2>&1 | grep -v "^$" || true
  rm -f .briefing-print.md .briefing-print.html
  echo "    → briefing.pdf"
else
  echo "(PDF skipped: weasyprint not found in .venv. To enable:"
  echo "   python3 -m venv .venv && .venv/bin/pip install weasyprint)"
fi

echo "=== Done ==="
