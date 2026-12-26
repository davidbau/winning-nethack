"""brief/figures/your-character-roles.svg: by role, three dot panels: share of games, dead before turn 2,000 (of games
that reached turn 1,000), and ascended (of the same games), with 95% Wilson intervals (data/xlogfile.nh500, the book's
cohort: games of 1,000+ turns by accounts with at most 100 such games). Sorted by popularity."""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
from svgkit import svg, text, title, INK, ACCENT, RULE, MUTED, PALE
from brief_svgkit import wilson
from cohort_util import load
os.chdir(ROOT)

W = 720; LW = 120
C = load(min_turns=100)
NAMES = dict(Arc='Archeologist', Bar='Barbarian', Cav='Caveman', Hea='Healer', Kni='Knight', Mon='Monk', Pri='Priest',
             Rog='Rogue', Ran='Ranger', Sam='Samurai', Tou='Tourist', Val='Valkyrie', Wiz='Wizard')
tot = collections.Counter(r['role'] for r in C)
early = collections.Counter(r['role'] for r in C if r['dead'] and int(r['turns']) < 2000)
asc = collections.Counter(r['role'] for r in C if r['death'] == 'ascended')
roles = sorted(tot, key=lambda k: -tot[k])
N = len(C); E = sum(early.values()); A = sum(asc.values())

panels = [  # head, (value, lo, hi) per role, axis max, tick step, all-roles value
    ('Share of games', {k: (100 * tot[k] / N, None, None) for k in roles}, 30, 10, None),
    ('Dead before turn 2,000', {k: wilson(early[k], tot[k]) for k in roles}, 50, 10, 100 * E / N),
    ('Ascended', {k: wilson(asc[k], tot[k]) for k in roles}, 8, 2, 100 * A / N),
]
pw = 140; gap = 50; x0 = LW + 14
top = 100; rh = 25
b = title(W, 'Roles: how many play them, how many die early, how many ascend',
          'games that reached turn 1,000, by role; bars show 95% intervals')
for j, (head, vals, mx, step, ref) in enumerate(panels):
    px = x0 + j * (pw + gap)
    sx = lambda v: px + pw * v / mx
    b += text(px, top - 34, head, 13.5, ACCENT, weight=700)
    ybot = top + len(roles) * rh - 8
    for g in range(0, mx + 1, step):
        b += f'<line x1="{sx(g):.1f}" y1="{top - 12}" x2="{sx(g):.1f}" y2="{ybot}" stroke="{RULE}" stroke-width=".6"/>'
        b += text(sx(g), top - 16, f'{g}%', 11, MUTED, 'middle')
    if ref is not None:
        b += f'<line x1="{sx(ref):.1f}" y1="{top - 12}" x2="{sx(ref):.1f}" y2="{ybot}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 3"/>'
        b += text(sx(ref), ybot + 16, f'all {ref:.1f}%' if mx < 10 else f'all {ref:.0f}%', 11.5, INK, 'middle')
    for i, k in enumerate(roles):
        y = top + i * rh
        v, lo, hi = vals[k]
        if j == 0:
            b += text(LW, y + 4, NAMES[k], 14, anchor='end')
        if lo is not None:
            b += f'<line x1="{sx(lo):.1f}" y1="{y}" x2="{sx(hi):.1f}" y2="{y}" stroke="{ACCENT}" stroke-width="2" opacity=".5"/>'
        b += f'<circle cx="{sx(v):.1f}" cy="{y}" r="4.6" fill="{ACCENT}"/>'
        b += text(px + pw + 8, y + 4, f'{v:.0f}%' if j < 2 else f'{v:.1f}%', 11.5, MUTED)
H = top + len(roles) * rh + 28
open('brief/figures/your-character-roles.svg', 'w').write(svg(W, H, b, 'Role popularity, early deaths and ascensions by role'))
print(N, E, A, {NAMES[k]: (tot[k], round(100 * tot[k] / N, 1), round(100 * early[k] / tot[k], 1), asc[k], round(100 * asc[k] / tot[k], 2)) for k in roles})


# ---- interactive version: brief/interactive/role-stats.html (sortable columns, milestone dropdown) ----
import json
MILES = [2000, 5000, 10000, 30000]
DLVLS = [5, 10, 20]
RACES = dict(Hum='Human', Dwa='Dwarf', Elf='Elf', Gno='Gnome', Orc='Orc')
def stat(sel):
    return dict(n=len(sel), asc=sum(1 for r in sel if r['death'] == 'ascended'),
                dead={str(m): sum(1 for r in sel if r['dead'] and int(r['turns']) < m) for m in MILES},
                deep={str(d): sum(1 for r in sel if int(r['maxlvl']) >= d) for d in DLVLS})
rr = []
for k in roles:
    sel = [r for r in C if r['role'] == k]
    e = dict(name=NAMES[k], **stat(sel))
    e['races'] = [dict(name=RACES[x], **stat([r for r in sel if r['race'] == x])) for x in sorted({r['race'] for r in sel}, key=lambda x: -sum(1 for r in sel if r['race'] == x))]
    rr.append(e)
data = dict(N=N, roles=rr, miles=MILES, dlvls=DLVLS)
tpl = open(os.path.join(HERE, 'role_stats_template.html')).read()
os.makedirs('brief/interactive', exist_ok=True)
open('brief/interactive/role-stats.html', 'w').write(tpl.replace('/*DATA*/null', json.dumps(data)))
