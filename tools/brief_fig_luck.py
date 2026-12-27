"""Luck chapter figure: share of ascenders and near-ascenders with a blessed luck item, Luck 10+ at the end,
and Sokoban's rules kept.  Reads data/luck-summary.json (tools/luck_extract.py + luck_analyze.py); writes brief/figures/luck.svg."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import text, svg, INK, ACCENT, MUTED, RULE
S = json.load(open('data/luck-summary.json'))
GREY = '#8a8478'
def pct(k, key, den='n'):
    return 100 * S[k][key] / S[k][den]
rows = [('Blessed luckstone carried', 'pack_blessed', 'n'),
        ('Luck 10 or more at the end', 'L_extremely lucky', 'n'),
        ("Sokoban's rules kept", 'soko_clean', 'soko_known')]
W = 700; lx = 250; pw = 360; bh = 22; gap = 4; rh = 2 * bh + gap + 22; top = 44
b = f'<rect x="{lx}" y="14" width="11" height="11" fill="{ACCENT}" rx="2"/>' + text(lx + 17, 24, 'ascenders', 13.5)
b += f'<rect x="{lx + 120}" y="14" width="11" height="11" fill="{GREY}" rx="2"/>' + text(lx + 137, 24, 'near-ascenders', 13.5)
for v in (0, 25, 50, 75, 100):
    x = lx + pw * v / 100
    b += f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{top - 6}" y2="{top + len(rows) * rh - 12}" stroke="{RULE}" stroke-width="1"/>'
    b += text(x, top + len(rows) * rh + 4, f'{v}%', 12.5, MUTED, 'middle')
for i, (lab, key, den) in enumerate(rows):
    y = top + i * rh
    b += text(lx - 12, y + bh + 4, lab, 14.5, anchor='end')
    for j, (k, col) in enumerate((('ascended', ACCENT), ('near', GREY))):
        v = pct(k, key, den); yy = y + j * (bh + gap)
        b += f'<rect x="{lx}" y="{yy}" width="{pw * v / 100:.1f}" height="{bh}" fill="{col}" rx="2"/>'
        b += text(lx + pw * v / 100 + 6, yy + bh * .72, f'{v:.0f}%', 13.5, INK if j == 0 else MUTED)
        print(lab, k, round(v, 1))
H = top + len(rows) * rh + 14
open('brief/figures/luck.svg', 'w').write(svg(W, H, b, 'Share of ascenders and near-ascenders with a blessed luckstone, Luck 10 or more at the end, and Sokoban rules kept'))
