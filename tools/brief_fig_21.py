"""Prayer chapter figure: the prayer timeout as a sawtooth over game turns.
The timeout starts at 300 and falls one a turn (u_init.c, allmain.c); a prayer that works resets it to
rnz(350) (pray.c pleased); can_pray allows a prayer at 200 or less in major trouble, 100 or less in minor
trouble, 0 with nothing wrong.  The spread of rnz(350) below XL 15 is computed exactly from rnd.c, not
sampled: rne(4) is 1 with 3/4, 2 with 3/16, 3 with 3/64, 4 with 3/256, 5 with 1/256; the multiplier is
(1000 + rn2(1000)) * rne; then 350 * m / 1000 or 350 * 1000 / m, each half the time.
Writes brief/figures/prayer-timeout.svg."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import text, svg, title, INK, ACCENT, MUTED, RULE, GOOD

PR = {1: 3 / 4, 2: 3 / 16, 3: 3 / 64, 4: 3 / 256, 5: 1 / 256}
vals = []
for r, p in PR.items():
    for k in range(1000):
        m = (1000 + k) * r
        vals.append((350 * m // 1000, p / 2000))
        vals.append((350 * 1000 // m, p / 2000))
vals.sort()
def pct(q):
    c = 0
    for v, p in vals:
        c += p
        if c >= q: return v
P10, P25, P50, P75, P90 = (pct(q) for q in (.10, .25, .50, .75, .90))
print('rnz(350) percentiles', P10, P25, P50, P75, P90)

W, H = 1000, 580
X0, X1, Y0, Y1 = 78, 770, 100, 470         # plot box; Y1 is timeout 0
TMAX, VMAX = 1700, 900
sx = lambda t: X0 + (X1 - X0) * t / TMAX
sy = lambda v: Y1 - (Y1 - Y0) * v / VMAX
HALO = 'stroke="#fff" stroke-width="3" paint-order="stroke"'
RED = '#8b3a2f'

b = title(W, 'The prayer timeout, turn by turn',
          'it starts at 300, falls by one every turn, and jumps to a new random value when a prayer works')
b += f'<defs><clipPath id="pt-clip"><rect x="{X0}" y="{Y0 - 6}" width="{X1 - X0}" height="{Y1 - Y0 + 12}"/></clipPath></defs>'

# allowed bands
b += f'<rect x="{X0}" y="{sy(200):.1f}" width="{X1 - X0}" height="{sy(100) - sy(200):.1f}" fill="{GOOD}" fill-opacity=".10"/>'
b += f'<rect x="{X0}" y="{sy(100):.1f}" width="{X1 - X0}" height="{sy(0) - sy(100):.1f}" fill="{GOOD}" fill-opacity=".22"/>'
for v in (200, 100):
    b += f'<line x1="{X0}" x2="{X1}" y1="{sy(v):.1f}" y2="{sy(v):.1f}" stroke="{GOOD}" stroke-width="1" stroke-dasharray="4 3"/>'
b += f'<line x1="{X0}" x2="{X1}" y1="{sy(0):.1f}" y2="{sy(0):.1f}" stroke="{INK}" stroke-width="1.2"/>'
for v in (0, 200, 400, 600, 800):
    b += f'<line x1="{X0 - 4}" x2="{X0}" y1="{sy(v):.1f}" y2="{sy(v):.1f}" stroke="{MUTED}"/>' + text(X0 - 8, sy(v) + 4, v, 12.5, MUTED, 'end')
for t in range(0, TMAX + 1, 200):
    b += f'<line x1="{sx(t):.1f}" x2="{sx(t):.1f}" y1="{Y1}" y2="{Y1 + 5}" stroke="{MUTED}"/>' + text(sx(t), Y1 + 19, f'{t:,}', 12.5, MUTED, 'middle')
b += text((X0 + X1) / 2, Y1 + 40, 'game turn', 13, MUTED, 'middle', style='font-style="italic"')
b += f'<text transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)" font-size="13" fill="{MUTED}" text-anchor="middle" font-style="italic">prayer timeout</text>'
b += text(X1 + 10, sy(200) + 4, '200: major trouble', 13.5, GOOD, weight=600)
b += text(X1 + 10, sy(100) + 4, '100: minor trouble', 13.5, GOOD, weight=600)
b += text(X1 + 10, sy(0) + 4, '0: nothing wrong', 13.5, INK, weight=600)
b += text(X1 + 10, sy(470), 'Above the line for your', 12.5, RED)
b += text(X1 + 10, sy(470) + 15, 'trouble the prayer is too', 12.5, RED)
b += text(X1 + 10, sy(470) + 30, 'soon: Luck -3, an angry god', 12.5, RED)

def tooth(t, level, solid=True):
    """One prayer at turn t: wedge for the 10th-90th percentile, darker for 25th-75th, median line."""
    f = 1 if solid else .55
    out = '<g clip-path="url(#pt-clip)">'
    for lo, hi, op in ((P10, P90, .09), (P25, P75, .16)):
        pts = [(t, lo), (t, hi), (t + hi, 0), (t + lo, 0)]
        out += f'<polygon points="{" ".join(f"{sx(x):.1f},{sy(y):.1f}" for x, y in pts)}" fill="{ACCENT}" fill-opacity="{op * f:.3f}"/>'
    out += f'<line x1="{sx(t):.1f}" y1="{sy(level):.1f}" x2="{sx(t):.1f}" y2="{sy(P90):.1f}" stroke="{ACCENT}" stroke-width="1.3" opacity="{f}"/>'
    out += f'<line x1="{sx(t):.1f}" y1="{sy(P50):.1f}" x2="{sx(t + P50):.1f}" y2="{sy(0):.1f}" stroke="{ACCENT}" stroke-width="2.4" opacity="{f}"/>'
    for q in (P10, P90):
        out += f'<line x1="{sx(t):.1f}" y1="{sy(q):.1f}" x2="{sx(t + q):.1f}" y2="{sy(0):.1f}" stroke="{ACCENT}" stroke-width="1" stroke-dasharray="3 3" opacity="{f}"/>'
    return out + '</g>'

# the starting slope and the first prayer
T1 = 150
b += f'<line x1="{sx(0):.1f}" y1="{sy(300):.1f}" x2="{sx(300):.1f}" y2="{sy(0):.1f}" stroke="{INK}" stroke-width="2.4"/>'
b += tooth(T1, 300 - T1)
for t, v, lab in ((100, 200, 'turn 100'), (200, 100, '200'), (300, 0, '300')):
    b += f'<circle cx="{sx(t):.1f}" cy="{sy(v):.1f}" r="4.2" fill="{GOOD}" stroke="#fff" stroke-width="1"/>'
    b += text(sx(t) - 9, sy(v) + (-6 if v == 0 else -8 if t == 100 else 4), lab, 12.5, GOOD, 'end', 600, HALO)
b += f'<circle cx="{sx(0):.1f}" cy="{sy(300):.1f}" r="4" fill="{INK}"/>' + text(sx(0) + 8, sy(300) - 6, 'start: 300', 13, INK)
# prayer 1
b += f'<circle cx="{sx(T1):.1f}" cy="{sy(300 - T1):.1f}" r="4.8" fill="{ACCENT}" stroke="#fff" stroke-width="1"/>'
b += f'<line x1="{sx(T1) - 38:.1f}" y1="{sy(560):.1f}" x2="{sx(T1) - 2:.1f}" y2="{sy(300 - T1) - 6:.1f}" stroke="{ACCENT}" stroke-width=".8"/>'
b += text(X0 + 6, sy(640), 'Turn 150, 4 HP left: pray.', 13, ACCENT, 'start', 600)
b += text(X0 + 6, sy(640) + 15, 'Timeout 150 is under 200,', 13, ACCENT)
b += text(X0 + 6, sy(640) + 30, 'so this prayer works.', 13, ACCENT)
# the reset and its spread
b += text(sx(T1) + 8, sy(P90) + 4, f'1 time in 10 the reset is over {P90}', 13, ACCENT, 'start', 400, HALO)
b += text(sx(T1) + 8, sy(P50) - 6, f'half the time it is under {P50}', 13, ACCENT, 'start', 600, HALO)
b += text(sx(T1) + 8, sy(P10) - 6, f'1 in 10 under {P10}', 12.5, ACCENT, 'start', 400, HALO)
for lvl in (200, 100, 0):
    t = T1 + P50 - lvl
    b += f'<circle cx="{sx(t):.1f}" cy="{sy(lvl):.1f}" r="3.8" fill="{ACCENT}" stroke="#fff" stroke-width="1"/>'
    b += text(sx(t) + 7, sy(lvl) - (7 if lvl else 8), f'+{P50 - lvl}', 12.5, ACCENT, 'start', 600, HALO)
# second prayer a thousand turns later
T2 = T1 + 1000
b += tooth(T2, 0, solid=False)
b += f'<circle cx="{sx(T2):.1f}" cy="{sy(0):.1f}" r="4.8" fill="{ACCENT}" stroke="#fff" stroke-width="1"/>'
b += text(sx(T2) - 9, sy(520), 'Pray again 1,000 turns', 13, ACCENT, 'end', 600)
b += text(sx(T2) - 9, sy(520) + 15, 'later: a new tooth.', 13, ACCENT, 'end', 600)

b += text(X0, H - 38, 'Shaded: the middle 80% of resets (dashed lines are the 10th and 90th percentiles); darker, the middle half. Experience level below 15; above it the tail is longer.', 12, MUTED, style='font-style="italic"')
b += text(X0, H - 21, 'A wish adds 50 to 149. An artifact gift, a too-soon prayer, being crowned or becoming a demigod all push the line up again.', 12, MUTED, style='font-style="italic"')
open('brief/figures/prayer-timeout.svg', 'w').write(svg(W, H, b, 'Prayer timeout over game turns: start at 300, falling by one a turn, reset by a successful prayer, with the thresholds for major trouble, minor trouble and no trouble'))
