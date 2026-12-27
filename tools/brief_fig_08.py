"""First holy water by turn. The expandable chart covers individual dips."""
import os, sys, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit_altars import *
ROOT = os.path.dirname(HERE)
f = json.load(open(os.path.join(ROOT, 'data/v2/group1/firsts-summary.json')))
ev = json.load(open(os.path.join(ROOT, 'data/events-progression.json')))
st = {s['key']: s for s in ev['stages']}
W = 760
b = title(W, 'When holy water first appears',
          'Games recorded from the start only. Ascenders filled, near-ascenders hollow; a lower bound on how many make any.')
b += panel_label(24, 70, 'Turn of the first holy water seen, one dot per game')
x0, x1 = 120, 720; XMAX = 30000
ax, sx = axis(b, x0, x1, 270, 0, XMAX, [0, 5000, 10000, 15000, 20000, 25000, 30000], grid_to=118)
b += ax + text((x0 + x1) / 2, 304, 'Turn', 12.5, INK, 'middle')
# milestone ticks: ascender median turns (dashed), labelled as such below the axis note
for key, lab, dy in (('minetown', 'Minetown', 0), ('soko', 'Sokoban entry', 0), ('quest', 'Quest', 0)):
    v = st[key]['ascender_turn_median']
    b += f'<line x1="{sx(v):.1f}" y1="112" x2="{sx(v):.1f}" y2="270" stroke="{INK}" stroke-dasharray="4 3" stroke-width="1" opacity=".7"/>'
    b += text(sx(v) + 4, 108, lab, 11.5, INK)
random.seed(7)
clip = {}
for k, y, kind in (('ascended|hw_made', 170, 'asc'), ('near|hw_made', 232, 'near')):
    rows = [r['t'] for r in f[k]['rows'] if r['fromstart']]
    fs = f[k]['fromstart']; q1, med, q3 = fs['t'][1], fs['t'][2], fs['t'][3]
    clip[k] = sum(t > XMAX for t in rows)
    for t in rows:
        if t > XMAX: continue
        b += dot(sx(t), y - 22 + random.uniform(-9, 9), kind, 3.6)
    b += interval_row(sx, y + 14, med, q1, q3, kind)
    b += text(14, y - 8, 'Ascenders' if kind == 'asc' else 'Near-ascenders', 13, INK, 'start', 600)
    b += text(14, y + 7, f"n={len(rows)} games", 11.5, MUTED)
    b += text(14, y + 22, f"median {med:,.0f}", 11.5, MUTED)
b += text(x1, 322, f"Dashed lines: ascender median turn of Minetown, Sokoban entry and the Quest. Bar: interquartile range around the median.", 11, MUTED, 'end', style='font-style="italic"')
b += text(x1, 337, f"Off the right edge: {clip['ascended|hw_made']} ascender and {clip['near|hw_made']} near-ascender games (first water after turn {XMAX:,}). Sightings, not proof of making: some may be unholy water.", 11, MUTED, 'end', style='font-style="italic"')
open(os.path.join(ROOT, 'brief/figures/holy-water-firsts.svg'), 'w').write(svg(W, 350, b, 'First holy water by turn for ascenders and near-ascenders'))
