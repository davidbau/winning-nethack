"""Lead figure for the Mines and Minetown chapter.
Data: data/events-progression.json (stages: Mines, Minetown, luckstone; matched.priest_protection.first_from_start)
and data/v2/gold-audit-protection-rows.json (repeat rows removed); first protection from data/v2/group1/events-matched.json (every protection purchase: offer, XL, Dlvl).
Panel A: median turn of milestones, ascenders with interquartile bar, others as a hollow dot.
Panel B: what each purchase cost against experience level, with the 300 to 500 gold per level band (log scale)."""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit_altars import *
ROOT = os.path.dirname(HERE)
ev = json.load(open(os.path.join(ROOT, 'data/events-progression.json')))
rows = json.load(open(os.path.join(ROOT, 'data/v2/gold-audit-protection-rows.json')))
# curses pieces repeat a purchase when the message window repaints: drop a row that repeats game, offer, level and Dlvl within 300 turns
for k in rows:
    keep, last = [], {}
    for r in sorted(rows[k], key=lambda r: (r['game'], r['t'])):
        key = (r['game'], r['offer'], r['xl'], r['d'])
        if key in last and r['t'] - last[key] < 300: continue
        last[key] = r['t']; keep.append(r)
    rows[k] = keep
evm = json.load(open(os.path.join(ROOT, 'data/v2/group1/events-matched.json')))
st = {s['key']: s for s in ev['stages']}
W = 760
b = title(W, 'The Mines and Minetown: when ascenders arrive, and what the priest costs',
          'Ascenders filled, other deep games hollow. Dumplog stages and partial recordings.')
b += panel_label(24, 70, 'A. Median turn of each milestone')
x0, x1 = 230, 690
ax, sx = axis(b, x0, x1, 262, 0, 20000, [0, 5000, 10000, 15000, 20000], grid_to=86)
b += ax + text((x0 + x1) / 2, 296, 'Turn', 12.5, INK, 'middle')
y = 114
for key, lab in (('mines', 'Enter the Mines'), ('minetown', 'Reach Minetown'), ('luckstone', "Mines' End luckstone")):
    s = st[key]
    b += text(x0 - 14, y + 4, lab, 13.5, INK, 'end')
    lo, hi = s['ascender_turn_iqr']
    b += interval_row(sx, y - 9, s['ascender_turn_median'], lo, hi, 'asc', s['ascenders_n'], W - 20)
    b += dot(sx(s['others_turn_median']), y + 9, 'near', 5.4)
    b += text(W - 20, y + 13, f"n={s['others_n']:,}", 11.5, MUTED, 'end')
    y += 38
pp = evm['tricks']['priest_protection']['first_from_start']  # rerun on rawN; stage medians above are dumplog based
b += text(x0 - 14, y + 4, 'First priest protection*', 13.5, INK, 'end')
b += dot(sx(pp['ascended']['turn']), y - 9, 'asc', 5.4) + text(W - 20, y - 5, f"n={pp['ascended']['n']}", 11.5, MUTED, 'end')
b += dot(sx(pp['near']['turn']), y + 9, 'near', 5.4) + text(W - 20, y + 13, f"n={pp['near']['n']}", 11.5, MUTED, 'end')
b += text(24, 322, '* games recorded from the start. Intervals are interquartile ranges; no interval is drawn where the data gave only a median.', 11, MUTED, style='font-style="italic"')
b += legend(470, 70, [('asc', 'Ascenders'), ('near', 'Others')])
# ---- panel B
b += panel_label(24, 356, 'B. Every recorded protection purchase: gold offered against experience level')
bx0, bx1, by0, by1 = 90, 720, 380, 610
XL, YMIN, YMAX = 30, 300, 60000
sxb = lambda v: bx0 + (bx1 - bx0) * v / XL
syb = lambda v: by1 - (by1 - by0) * math.log(v / YMIN) / math.log(YMAX / YMIN)
# log axis (2026-12-26): every purchase is on the chart, the band curves
pts = [(sxb(x / 2), syb(max(YMIN, 500 * x / 2))) for x in range(2, 61)] + [(sxb(x / 2), syb(max(YMIN, 300 * x / 2))) for x in range(60, 1, -1)]
b += '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="{RULE}" opacity=".35"/>'
for g in (300, 1000, 3000, 10000, 30000):
    b += f'<line x1="{bx0}" y1="{syb(g):.1f}" x2="{bx1}" y2="{syb(g):.1f}" stroke="{RULE}" stroke-width=".5"/>'
    b += text(bx0 - 8, syb(g) + 4, f'{g:,}', 11.5, MUTED, 'end')
b += f'<line x1="{bx0}" y1="{by1}" x2="{bx1}" y2="{by1}" stroke="{MUTED}"/>'
for t in (1, 5, 10, 15, 20, 25, 30):
    b += text(sxb(t), by1 + 16, str(t), 11.5, MUTED, 'middle')
b += text((bx0 + bx1) / 2, by1 + 34, 'Experience level at the purchase', 12.5, INK, 'middle')
clip = 0
for k in ('near', 'ascended'):
    for r in rows[k]:
        if r['offer'] > YMAX or r['offer'] < YMIN: clip += 1; continue
        b += dot(sxb(r['xl']), syb(r['offer']), 'asc' if k == 'ascended' else 'near', 3.6, f"XL {r['xl']}, {r['offer']} gold")
b += text(sxb(20), syb(500 * 20) - 8, '500 per level', 11.5, MUTED, 'end', style='font-style="italic"')
b += text(sxb(26), syb(300 * 26) + 16, '300 per level', 11.5, MUTED, 'end', style='font-style="italic"')
inb = {k: sum(300 <= r['offer'] / r['xl'] <= 500 for r in rows[k]) for k in rows}
b += text(bx1 - 8, by1 - 90, f"Inside the band: ascenders {inb['ascended']} of {len(rows['ascended'])}, others {inb['near']} of {len(rows['near'])}.", 12.5, INK, 'end')
b += text(bx1 - 8, by1 - 72, 'Vertical axis is logarithmic.', 11, MUTED, 'end', style='font-style="italic"')
H = 690
b += text(24, 664, 'Shaded band: the price of one unit of protection, 300 to 500 gold per level reached. Level is the level at the purchase; the price follows the highest level ever reached.', 11, MUTED, style='font-style="italic"')
b += text(24, 680, 'Purchases come from about 23 ascender and 37 other players.', 11, MUTED, style='font-style="italic"')
open(os.path.join(ROOT, 'brief/figures/mines-minetown.svg'), 'w').write(svg(W, H, b, 'Median arrival turns in the Mines and Minetown, and protection purchases by experience level'))
print('ok', clip, inb)
