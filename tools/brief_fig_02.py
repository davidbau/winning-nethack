"""brief/figures/opening-lead.svg: (top) share of staircase trips taken with the pet beside the hero, Dlvl bands,
ascenders against near-ascenders (data/v2/group1/events-report.json, pet_trip_h); (bottom) games that reached turn 1,000
and were dead before turn 2,000, by role, with 95% Wilson intervals (data/xlogfile.nh500, the book's cohort)."""
import os, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
from svgkit import svg, text, title, INK, ACCENT, RULE, MUTED, PALE
from brief_svgkit_timeline import wilson
from cohort_util import load
os.chdir(ROOT)

W = 960; LW = 150
ep = json.load(open('data/v2/group1/events-report.json'))['pet_trip_h']
C = load()
NAMES = dict(Arc='Archeologist', Bar='Barbarian', Cav='Caveman', Hea='Healer', Kni='Knight', Mon='Monk', Pri='Priest',
             Rog='Rogue', Ran='Ranger', Sam='Samurai', Tou='Tourist', Val='Valkyrie', Wiz='Wizard')
tot = collections.Counter(r['role'] for r in C)
early = collections.Counter(r['role'] for r in C if r['dead'] and int(r['turns']) < 2000)
asc = collections.Counter(r['death'] == 'ascended' and r['role'] for r in C); asc.pop(False, None)
roles = sorted(tot, key=lambda k: early[k] / tot[k])

b = title(W, 'The first two thousand turns', 'the pet on the stairs, and who dies early')
# panel A: pet
y0 = 76
b += text(8, y0 - 14, 'Pet in view when you leave a level: share of those trips where it arrived with you (axis starts at 80%)', 14, INK, weight=700)
px0, pw = LW + 20, 420
sx = lambda p: px0 + pw * (p - 80) / 20
for g in (80, 85, 90, 95, 100):
    b += f'<line x1="{sx(g):.1f}" y1="{y0 - 4}" x2="{sx(g):.1f}" y2="{y0 + 3 * 26 - 8}" stroke="{RULE}" stroke-width=".6"/>' + text(sx(g), y0 + 3 * 26 + 6, f'{g}%', 11.5, MUTED, 'middle')
for i, band in enumerate(('1-4', '5-9', '10-14')):
    y = y0 + i * 26 + 8
    a, n = ep['ascended'][band], ep['near'][band]
    b += text(LW, y + 4, f'Dlvl {band}', 14, anchor='end')
    b += f'<line x1="{sx(n["with_pet_share"] * 100):.1f}" y1="{y}" x2="{sx(a["with_pet_share"] * 100):.1f}" y2="{y}" stroke="{RULE}" stroke-width="2"/>'
    b += f'<circle cx="{sx(n["with_pet_share"] * 100):.1f}" cy="{y}" r="5" fill="#fffff8" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<circle cx="{sx(a["with_pet_share"] * 100):.1f}" cy="{y}" r="5.4" fill="{ACCENT}" stroke="#fffff8" stroke-width="1.2"/>'
    b += text(px0 + pw + 18, y + 4, f'{100 * a["with_pet_share"]:.0f}% of {a["trips"]} trips ({a["games"]} games)', 12.5, ACCENT)
    b += text(px0 + pw + 18 + 205, y + 4, f'{100 * n["with_pet_share"]:.0f}% of {n["trips"]} ({n["games"]})', 12.5, MUTED)
b += text(px0 + pw + 18, y0 - 14, 'ascenders', 12, ACCENT) + text(px0 + pw + 223, y0 - 14, 'near-ascenders', 12, MUTED)

# panel B: early deaths by role
y1 = y0 + 3 * 26 + 62
b += text(8, y1 - 16, 'Dead before turn 2,000 of games that reached 1,000, by role (95% interval; quits not deaths)', 14, INK, weight=700)
rh = 22; pw2 = 420; maxp = 50
sx2 = lambda p: px0 + pw2 * p / maxp
for g in range(0, maxp + 1, 10):
    b += f'<line x1="{sx2(g):.1f}" y1="{y1 - 6}" x2="{sx2(g):.1f}" y2="{y1 + (len(roles) + 1) * rh - 6}" stroke="{RULE}" stroke-width=".6"/>' + text(sx2(g), y1 + (len(roles) + 1) * rh + 8, f'{g}%', 11.5, MUTED, 'middle')
allk = sum(early.values()); allt = len(C)
lo, hi = wilson(allk, allt)
b += f'<rect x="{sx2(100 * lo):.1f}" y="{y1 - 6}" width="{sx2(100 * hi) - sx2(100 * lo):.1f}" height="{(len(roles) + 1) * rh}" fill="{PALE}"/>'
b += f'<line x1="{sx2(100 * allk / allt):.1f}" y1="{y1 - 6}" x2="{sx2(100 * allk / allt):.1f}" y2="{y1 + (len(roles) + 1) * rh - 6}" stroke="{INK}" stroke-dasharray="4 3" stroke-width="1"/>'
b += text(sx2(100 * allk / allt) + 4, y1 + (len(roles) + 1) * rh + 24, f'all roles {100 * allk / allt:.0f}%', 12, INK)
b += text(px0 + pw2 + 18, y1 - 10, 'games', 12, MUTED, 'start') + text(px0 + pw2 + 90, y1 - 10, 'ascended', 12, MUTED, 'start')
for i, k in enumerate(roles):
    y = y1 + i * rh + 6
    lo, hi = wilson(early[k], tot[k]); p = 100 * early[k] / tot[k]
    b += text(LW, y + 4, NAMES[k], 14, anchor='end')
    b += f'<line x1="{sx2(100 * lo):.1f}" y1="{y}" x2="{sx2(100 * hi):.1f}" y2="{y}" stroke="{ACCENT}" stroke-width="2" opacity=".5"/>'
    b += f'<circle cx="{sx2(p):.1f}" cy="{y}" r="4.6" fill="{ACCENT}"/>'
    b += text(px0 + pw2 + 18, y + 4, f'{tot[k]:,}', 12.5, MUTED) + text(px0 + pw2 + 90, y + 4, f'{asc[k]}  ({100 * asc[k] / tot[k]:.1f}%)', 12.5, MUTED)
H = y1 + (len(roles) + 1) * rh + 50
b += text(8, H - 6, 'Pet panel: games where the pet is drawn highlighted; trips within a game are not independent. Games dead before turn 1,000 are not in the data, so true early-death rates are higher.', 11, MUTED, style='font-style="italic"')
open('brief/figures/opening-lead.svg', 'w').write(svg(W, H, b, 'Pet kept on the stairs and early deaths by role'))
print(allk, allt, {NAMES[k]: (tot[k], round(100 * early[k] / tot[k], 1), asc[k]) for k in roles})
