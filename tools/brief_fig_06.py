"""Lead figure for the altars chapter. Data: data/v2/group1/altar2-analysis.json (altars list, attempts, C_denominators).
Panel A: one dot per altar with 4 or more offerings, by Dlvl; dot area grows with the number of offerings (labelled when 50 or more);
Minetown temple altars in green, main-dungeon temples as diamonds, plain altars as dots.
(Revised 2026-12-26: dot size by offerings, temples marked, expected try rate and 90% interval wording in the footnote.)
Panel B: of games that met a cross-aligned altar, the share that tried to convert it and that converted one."""
import os, sys, json, collections, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit_altars import *
from brief_pool import pool_kn, pool_pct, POOLED
ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(ROOT, 'data/v2/group1/altar2-analysis.json')))
W = 760; b = title(W, 'Altars: where the heavy offering happens, and who converts one',
                   'Strong players are ascenders and near-ascenders pooled. Recordings are partial: every count is a floor.')
# ---- panel A
b += panel_label(24, 70, 'A. Altars with 4 or more offerings, one dot each')
x0, x1 = 120, 730; ymax_dlvl = 25
ax, sx = axis(b, x0, x1, 410, 0, 25, [1, 5, 10, 15, 20, 25], fmt=lambda v: f'{v}', grid_to=96)
b += ax
b += text((x0 + x1) / 2, 444, 'Dungeon level of the altar', 12.5, INK, 'middle')
ybase = 398
cnt = 0
quest = 0
# the two groups camp at altars alike (median Dlvl 7 for both, 76 and 112 altars), so every altar is drawn in one strip
alt = [a for k in ('ascended', 'near') for a in d['altars'] if a['kind'] == k and a['n'] >= 4]
stack = collections.Counter()
for a in sorted(alt, key=lambda a: (a['d'] or 0, a['cls'] != 'Minetown temple')):
    if a['d'] is None:
        quest += 1; continue
    i = stack[a['d']]; stack[a['d']] += 1
    r = min(8.5, 2.4 + 0.6 * math.sqrt(a['n']))
    y = ybase - i * 13 - 9
    kind = 'good' if a['cls'] == 'Minetown temple' else 'asc'
    tip = f"Dlvl {a['d']}, {a['n']} offerings, {a['cls']}"
    if a['cls'] == 'Main temple':
        xx = sx(a['d'])
        b += f'<polygon points="{xx:.1f},{y-r-1:.1f} {xx+r+1:.1f},{y:.1f} {xx:.1f},{y+r+1:.1f} {xx-r-1:.1f},{y:.1f}" fill="{ACCENT}" stroke="{ACCENT}" stroke-width="1.6"><title>{tip}</title></polygon>'
    else:
        b += dot(sx(a['d']), y, kind, r, tip)
    if a['n'] >= 50:
        b += text(sx(a['d']) + r + 3, y + 4, str(a['n']), 11, MUTED)
cnt = len(alt)
b += text(14, ybase - 28, 'Strong players', 13, INK, 'start', 600)
b += text(14, ybase - 8, f'n={cnt} altars', 11.5, MUTED)
b += dot(430, 70, 'good', 5) + text(439, 74, 'Minetown temple', 12.5, INK) + dot(560, 70, 'asc', 5) + text(569, 74, 'plain altar', 12.5, INK)
b += f'<polygon points="656,64 662,70 656,76 650,70" fill="{ACCENT}" stroke="{ACCENT}" stroke-width="1.6"/>' + text(666, 74, 'temple', 12.5, INK)
b += text(x1, 86, 'Dot area grows with the number of offerings.', 11, MUTED, 'end', style='font-style="italic"')
b += text(x1, 464, f'Quest altars with 4+ offerings (no Dlvl) not shown: {quest}.', 11, MUTED, 'end', style='font-style="italic"')
# ---- panel B
# ordinary players (data/ordinary-altars.json, tools/ordinary_run.sh): same extractor and analysis, no dumplogs, so their altars are not classed.  Drawn only in panel B:
# in panel A their 121 heavy altars (36 on Dlvl 1) would need a second strip of the same height.
OA = json.load(open(os.path.join(ROOT, 'data/ordinary-altars.json')))
oh, sh_ = OA['ordinary'], OA['strong']
b += text(24, 482, f"Ordinary players, not drawn: {oh['altars']} altars with 4 or more offerings in {oh['games']} games ({oh['altars_on_dlvl_1']} of them on Dlvl 1), median {oh['median_offerings']:.0f} offerings, median Dlvl {oh['median_dlvl']:.0f}.", 12, MUTED)
b += text(24, 497, f"Strong players, drawn: {sh_['altars']} altars in {sh_['games']} games, median {sh_['median_offerings']:.0f} offerings, median Dlvl {sh_['median_dlvl']:.0f}.", 12, MUTED)
oy = 40
b += panel_label(24, 496 + oy, 'B. Of games that met a cross-aligned altar, the share that ...')
b += dot(430, 490 + oy, 'asc', 5) + text(439, 494 + oy, 'strong players', 12.5, INK) + dot(560, 490 + oy, 'other', 5) + text(569, 494 + oy, 'ordinary players', 12.5, INK)
C = d['summary']['C_denominators']
x0b, x1b = 190, 640
ax, sxb = axis(b, x0b, x1b, 676 + oy, 0, 50, [0, 10, 20, 30, 40, 50], fmt=lambda v: f'{v}%', grid_to=548 + oy)
b += ax
yy = 520 + oy
Ck = [C['ascended'], C['near']]
nseen = sum(c['games_cross_aligned_altar_seen'] for c in Ck)
oc = OA['conversion_ordinary']
for lab, key, lo_hi, gk, okey in (('tried to convert it', 'share_attempt', 'share_attempt_90', 'games_attempt', 'share_attempt'), ('converted it', 'share_success', 'share_success_90', 'games_success', 'share_success')):
    b += text(180, yy + 44, lab, 13.5, INK, 'end')
    # panel B pooled: tried 25% against 33% and converted 20% against 28%, with overlapping 90% intervals
    pc, plo, phi, _ = pool_pct([(100 * c[key], 100 * c[lo_hi][0], 100 * c[lo_hi][1], c['games_cross_aligned_altar_seen']) for c in Ck])
    y = yy + 34
    b += interval_row(sxb, y, pc, plo, phi, 'asc')
    b += text(x1b + 12, y + 4, f"{pc:.0f}%  ({sum(c[gk] for c in Ck)} of {nseen} games)", 12, MUTED)
    ov = oc[okey]; y2 = yy + 54
    b += interval_row(sxb, y2, ov[0], ov[1], ov[2], 'other')
    b += text(x1b + 12, y2 + 4, f"{ov[0]:.0f}%  ({oc['games_attempt' if gk == 'games_attempt' else 'games_success']} of {oc['games_cross_aligned_altar_seen']} games)", 12, MUTED)
    yy += 70
ks = sum(c['attempt_success_n'] for c in Ck); kw = sum(round(c['attempt_success_rate'] * c['attempt_success_n']) for c in Ck)
ex = (d['summary']['C_success_vs_expected_ascended']['expected_by_xl'] * Ck[0]['attempt_success_n'] + d['summary']['C_success_vs_expected_near']['expected_by_xl'] * Ck[1]['attempt_success_n']) / ks
b += text(24, 712 + oy, f"Tries that worked, against what the formula expects at their levels: strong players {int(100*kw/ks + .5)}% ({ks} tries; expected {100*ex:.0f}%), ordinary players {oc['tries_that_worked_share']:.0f}% ({oc['tries']} tries; expected {100*oc['expected_by_xl']:.0f}%).", 12.5, INK)
b += text(24, 730 + oy, 'Bars show 90% intervals, resampled by account; the strong players\' bars combine the two groups. Games counted: all recorded games that show a cross-aligned altar.', 11, MUTED, style='font-style="italic"')
H = 744 + oy
open(os.path.join(ROOT, 'brief/figures/altars-heavy.svg'), 'w').write(svg(W, H, b, 'Altars with four or more offerings by dungeon level, and the share of strong and ordinary players\' games that convert a cross-aligned altar'))
print('ok', cnt, quest)
