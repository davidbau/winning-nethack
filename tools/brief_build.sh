#!/usr/bin/env bash
# Build the chronological brief into index.html (the old book build is kept as index-previous.html).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -I tools/brief_figs.py >/dev/null || echo "(some figures failed to rebuild; using existing svg)"
python3 -I tools/brief_assemble.py
{ echo '<style>'; cat brief/scenes.css; echo '</style>'; } > .scenes-header.html
pandoc brief/brief.md --from=markdown --to=html5 --template=template.html --section-divs \
  --syntax-highlighting=none --include-in-header=.scenes-header.html --output=index.html
rm -f .scenes-header.html
echo "built index.html"
