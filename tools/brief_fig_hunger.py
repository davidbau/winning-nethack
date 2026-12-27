"""Food chapter figure: share of Hungry spells that run on into Weak, by turn band.
Reads data/petsfood-analysis.json (hunger), writes data/hunger-weak.json and brief/figures/hunger-weak.svg."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import text, svg, INK, ACCENT, MUTED, RULE
H = json.load(open('data/petsfood-analysis.json'))['hunger']
BANDS = ['0-2k', '2-5k', '5-15k', '15-30k', '30k+']
LABEL = {'0-2k': 'to 2,000', '2-5k': '2,000 to 5,000', '5-15k': '5,000 to 15,000', '15-30k': '15,000 to 30,000', '30k+': 'after 30,000'}
OTH = '#8a8478'
rows = []
for b in BANDS:
    a = H['ascended'][b]
    h = H['near'][b]['hungry'] + H['other'][b]['hungry']
    w = H['near'][b]['weak'] + H['other'][b]['weak']
    rows.append({'band': b, 'asc_hungry': a['hungry'], 'asc_weak': a['weak'], 'asc_pct': round(100 * a['weak'] / a['hungry'], 1),
                 'oth_hungry': h, 'oth_weak': w, 'oth_pct': round(100 * w / h, 1)})
json.dump({'definition': 'Weak messages divided by Hungry messages, pooled over recorded pieces in the turn band; others = near-ascenders + ordinary', 'rows': rows},
          open('data/hunger-weak.json', 'w'), indent=1)
W = 700; x0 = 150; x1 = 660; top = 52; rh = 62; bh = 20
b = f'<rect x="{x0}" y="14" width="11" height="11" fill="{ACCENT}" rx="2"/>' + text(x0 + 16, 24, 'ascenders', 13.5)
b += f'<rect x="{x0 + 110}" y="14" width="11" height="11" fill="{OTH}" rx="2"/>' + text(x0 + 126, 24, 'other players', 13.5)
mx = 50
for v in (0, 10, 20, 30, 40, 50):
    x = x0 + (x1 - x0) * v / mx
    b += f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{top - 8}" y2="{top + rh * len(rows) - 8}" stroke="{RULE}" stroke-width="1"/>' + text(x, top + rh * len(rows) + 8, f'{v}%', 13, MUTED, 'middle')
for i, r in enumerate(rows):
    y = top + i * rh
    b += text(x0 - 10, y + bh + 4, LABEL[r['band']], 14, INK, 'end')
    for j, (k, col) in enumerate((('asc_pct', ACCENT), ('oth_pct', OTH))):
        w = (x1 - x0) * r[k] / mx
        b += f'<rect x="{x0}" y="{y + j * (bh + 3)}" width="{w:.1f}" height="{bh}" fill="{col}"/>' + text(x0 + w + 6, y + j * (bh + 3) + bh - 5, f'{r[k]:.0f}%', 13, INK)
H_ = top + rh * len(rows) + 22
open('brief/figures/hunger-weak.svg', 'w').write(svg(W, H_, b, 'Share of Hungry spells that run on into Weak, by turn band, ascenders and other players'))
for r in rows: print(r)
