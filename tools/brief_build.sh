#!/usr/bin/env bash
# Build the chronological brief into index.html (the old book build is kept as index-previous.html).
set -euo pipefail
cd "$(dirname "$0")/.."
# A release builds from the versioned figures. A data refresh needs the raw archive.
if [[ ${1:-} == --refresh ]]; then
  python3 -IB tools/brief_figs.py
else
  python3 -IB tools/brief_fig_08.py
fi
python3 -IB tools/brief_assemble.py
{ echo '<style>'; cat brief/scenes.css brief/field.css; echo '</style>'; } > .scenes-header.html
pandoc brief/brief.md --from=markdown --to=html5 --template=template.html --section-divs \
  --syntax-highlighting=none --include-in-header=.scenes-header.html --output=index.html
rm -f .scenes-header.html
echo "built index.html"
