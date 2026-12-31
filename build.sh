#!/usr/bin/env bash
# Build the book, "Winning NetHack", into index.html. This is the only build.
# The earlier manuscript is retired under previous/.
# Usage: bash build.sh [--refresh]   (--refresh also reruns the figure generators; needs the raw archive)
set -euo pipefail
cd "$(dirname "$0")"
# A release builds from the versioned figures. A data refresh needs the raw archive.
if [[ ${1:-} == --refresh ]]; then
  python3 -IB tools/brief_figs.py
else
  python3 -IB tools/brief_fig_08.py
fi
python3 -IB tools/brief_assemble.py
trap 'rm -f .scenes-header.html' EXIT
{ echo '<style>'; cat brief/scenes.css brief/field.css; echo '</style>'; } > .scenes-header.html
pandoc brief/brief.md --from=markdown --to=html5 --template=template.html --section-divs \
  --syntax-highlighting=none --include-in-header=.scenes-header.html --output=index.html
echo "built index.html"
