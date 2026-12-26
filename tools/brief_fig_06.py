"""Lead figure for the altars chapter. Data: data/v2/group1/altar2-analysis.json (altars list, attempts, C_denominators).
Panel A: one dot per altar with 4 or more offerings, by Dlvl; dot area grows with the number of offerings (labelled when 50 or more);
Minetown temple altars in green, main-dungeon temples as diamonds, plain altars as dots.
(Revised 2026-12-26: dot size by offerings, temples marked, expected try rate and 90% interval wording in the footnote.)
Panel B: of games that met a cross-aligned altar, the share that tried to convert it and that converted one."""
import os, sys, json, collections, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit_altars import *
ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(ROOT, 'data/v2/group1/altar2-analysis.json')))
W = 760; b = title(W, 'Altars: where the heavy offering happens, and who converts one',
                   'Ascenders filled, near-ascenders hollow. Recordings are partial: every count is a floor.')
# ---- panel A
b += panel_label(24, 70, 'A. Altars with 4 or more offerings, one dot each')
x0, x1 = 120, 730; ymax_dlvl = 25
ax, sx = axis(b, x0, x1, 410, 0, 25, [1, 5, 10, 15, 20, 25], fmt=lambda v: f'{v}', grid_to=96)
b += ax
b += text((x0 + x1) / 2, 444, 'Dungeon level of the altar', 12.5, INK, 'middle')
rows = {'ascended': 138, 'near': 214}
ybase = {'ascended': 206, 'near': 398}
cnt = {}
quest = {'ascended': 0, 'near': 0}
for k in ('ascended', 'near'):
    alt = [a for a in d['altars'] if a['kind'] == k and a['n'] >= 4]
    stack = collections.Counter()
    for a in sorted(alt, key=lambda a: (a['d'] or 0, a['cls'] != 'Minetown temple')):
        if a['d'] is None:
            quest[k] += 1; continue
        i = stack[a['d']]; stack[a['d']] += 1
        r = min(8.5, 2.4 + 0.6 * math.sqrt(a['n']))
        y = ybase[k] - i * 13 - 9
        kind = 'good' if a['cls'] == 'Minetown temple' else ('asc' if k == 'ascended' else 'near')
        tip = f"Dlvl {a['d']}, {a['n']} offerings, {a['cls']}"
        if a['cls'] == 'Main temple':
            xx = sx(a['d'])
            col = ACCENT if k == 'ascended' else MUTED
            fill = col if k == 'ascended' else 'none'
            b += f'<polygon points="{xx:.1f},{y-r-1:.1f} {xx+r+1:.1f},{y:.1f} {xx:.1f},{y+r+1:.1f} {xx-r-1:.1f},{y:.1f}" fill="{fill}" stroke="{col}" stroke-width="1.6"><title>{tip}</title></polygon>'
        else:
            b += dot(sx(a['d']), y, kind, r, tip)
        if a['n'] >= 50:
            b += text(sx(a['d']) + r + 3, y + 4, str(a['n']), 11, MUTED)
    cnt[k] = len(alt)
    b += text(14, ybase[k] - 28, 'Ascenders' if k == 'ascended' else 'Near-ascenders', 13, INK, 'start', 600)
    b += text(14, ybase[k] - 8, f'n={len(alt)} altars', 11.5, MUTED)
b += f'<line x1="{x0}" y1="218" x2="{x1}" y2="218" stroke="{RULE}" stroke-width=".6" stroke-dasharray="3 3"/>'
b += dot(430, 70, 'good', 5) + text(439, 74, 'Minetown temple', 12.5, INK) + dot(560, 70, 'asc', 5) + text(569, 74, 'plain altar', 12.5, INK)
b += f'<polygon points="656,64 662,70 656,76 650,70" fill="none" stroke="{MUTED}" stroke-width="1.6"/>' + text(666, 74, 'temple', 12.5, INK)
b += text(x1, 86, 'Dot area grows with the number of offerings.', 11, MUTED, 'end', style='font-style="italic"')
b += text(x1, 464, f'Quest altars with 4+ offerings (no Dlvl) not shown: near {quest["near"]}, ascenders {quest["ascended"]}.', 11, MUTED, 'end', style='font-style="italic"')
# ---- panel B
b += panel_label(24, 496, 'B. Of games that met a cross-aligned altar, the share that ...')
C = d['summary']['C_denominators']
x0b, x1b = 190, 640
ax, sxb = axis(b, x0b, x1b, 640, 0, 40, [0, 10, 20, 30, 40], fmt=lambda v: f'{v}%', grid_to=510)
b += ax
yy = 520
for lab, key, lo_hi in (('tried to convert it', 'share_attempt', 'share_attempt_90'), ('converted it', 'share_success', 'share_success_90')):
    b += text(180, yy + 34, lab, 13.5, INK, 'end')
    for j, k in enumerate(('ascended', 'near')):
        c = C[k]; y = yy + 18 + j * 24
        b += interval_row(sxb, y, 100 * c[key], 100 * c[lo_hi][0], 100 * c[lo_hi][1], 'asc' if k == 'ascended' else 'near')
        b += text(x1b + 12, y + 4, f"{100*c[key]:.0f}%  ({c['games_attempt'] if key=='share_attempt' else c['games_success']} of {c['games_cross_aligned_altar_seen']} games)", 12, MUTED)
    yy += 56
cs = C['ascended']; cn = C['near']
b += text(24, 678, f"Tries that worked, against what the formula expects at their levels: ascenders {100*cs['attempt_success_rate']:.0f}% ({cs['attempt_success_n']} tries; expected {100*d['summary']['C_success_vs_expected_ascended']['expected_by_xl']:.0f}%), near-ascenders {100*cn['attempt_success_rate']:.0f}% ({cn['attempt_success_n']} tries; expected {100*d['summary']['C_success_vs_expected_near']['expected_by_xl']:.0f}%).", 12.5, INK)
b += text(24, 696, 'Bars show 90% intervals, resampled by account. Games counted: all recorded games that show a cross-aligned altar.', 11, MUTED, style='font-style="italic"')
H = 708
open(os.path.join(ROOT, 'brief/figures/altars-heavy.svg'), 'w').write(svg(W, H, b, 'Altars with four or more offerings by dungeon level, and the share of games that convert a cross-aligned altar'))
print('ok', cnt, quest)
