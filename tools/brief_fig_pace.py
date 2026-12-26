"""Pace figure: level, max HP, AC and deepest Dlvl against turn, ascenders vs average play.
Reads data/pace-curves.json (tools/v3_pace_scan.py + tools/pace_curves.py), writes brief/figures/pace-curves.svg.
Medians across accounts (each account's median over its games); a point is drawn only where at least MIN_ACC accounts
contribute.  Ascenders use the chained sample (later pieces of a game appended) so the curve reaches turn 30,000."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import text, svg, INK, ACCENT, MUTED, RULE
MIN_ACC = 10
d = json.load(open('data/pace-curves.json'))
ASC = d['modes']['chain']['groups']['ascended']; ORD = d['modes']['start']['groups']['ordinary_all']
GREY = '#8a8478'
def series(g, m):
    out = []
    for c, v in g[m].items():
        a = v and v['accounts']
        if a and a['n'] >= MIN_ACC and int(c) <= 30000: out.append((int(c), a['median'], a['q1'], a['q3']))
    return sorted(out)
PANELS = [('XL', 'Experience level', 0, 16, 4, False), ('maxHP', 'Maximum hit points', 0, 160, 40, False),
          ('AC', 'Armor class (lower is better)', -20, 8, 4, True), ('maxDlvl', 'Deepest level reached', 0, 30, 10, False)]
W = 760; PW = 300; PH = 150; LX = 52; GX = 40; TOP = 70; GY = 62
b = ''
b += f'<line x1="{LX}" x2="{LX+26}" y1="22" y2="22" stroke="{ACCENT}" stroke-width="3"/>' + text(LX + 32, 26, 'ascenders', 13)
b += f'<line x1="{LX+130}" x2="{LX+156}" y1="22" y2="22" stroke="{GREY}" stroke-width="3"/>' + text(LX + 162, 26, 'average play', 13)
b += text(LX + 270, 26, 'median across accounts; band is the middle half', 12, MUTED, style='font-style="italic"')
for i, (m, name, lo, hi, step, inv) in enumerate(PANELS):
    x0 = LX + (i % 2) * (PW + 60); y0 = TOP + (i // 2) * (PH + GY)
    sx = lambda t: x0 + PW * t / 30000
    sy = (lambda v: y0 + PH * (v - lo) / (hi - lo)) if inv else (lambda v: y0 + PH - PH * (v - lo) / (hi - lo))
    b += text(x0, y0 - 14, name, 15, INK, weight=600)
    v = lo
    while v <= hi:
        b += f'<line x1="{x0}" x2="{x0+PW}" y1="{sy(v):.1f}" y2="{sy(v):.1f}" stroke="{RULE}" stroke-width=".8"/>' + text(x0 - 6, sy(v) + 4, v, 12, MUTED, 'end')
        v += step
    for t in (0, 10000, 20000, 30000):
        b += text(sx(t), y0 + PH + 16, f'{t:,}', 12, MUTED, 'middle')
    for g, col in ((ORD, GREY), (ASC, ACCENT)):
        s = series(g, m)
        if not s: continue
        top = [(sx(t), sy(q3 if not inv else q1)) for t, _, q1, q3 in s]; bot = [(sx(t), sy(q1 if not inv else q3)) for t, _, q1, q3 in s]
        poly = top + bot[::-1]
        b += f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in poly)}" fill="{col}" opacity=".16"/>'
        b += f'<polyline points="{" ".join(f"{sx(t):.1f},{sy(v):.1f}" for t, v, _, _ in s)}" fill="none" stroke="{col}" stroke-width="2.6" stroke-linejoin="round"/>'
b += text(LX, TOP + 2 * PH + GY + 38, 'Games recorded from the start. A point is drawn only where at least 10 accounts reach that turn, so average play stops near 15,000.', 11.5, MUTED, style='font-style="italic"')
open('brief/figures/pace-curves.svg', 'w').write(svg(W, TOP + 2 * PH + GY + 48, b, 'Level, hit points, armor class and depth against turn, ascenders compared with average play'))
for m in ('XL', 'maxHP', 'AC', 'maxDlvl'):
    print(m, [(t, v) for t, v, _, _ in series(ASC, m) if t in (2000, 5000, 10000, 15000, 20000, 30000)], [(t, v) for t, v, _, _ in series(ORD, m) if t in (2000, 5000, 10000, 15000)])
