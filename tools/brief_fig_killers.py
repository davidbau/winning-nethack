"""Chapter 18a figure: deaths by stage (brief/figures/killers-stage.svg). Run from the briefing root after tools/killers_stage.py."""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import text, svg, INK, ACCENT, MUTED, RULE
D = json.load(open('data/killers-stage.json'))
NGAMES = 17558
NAME = {'petrified (cockatrice)': 'cockatrice', 'drowned': 'eel', 'choked on food': 'choking', 'died of starvation': 'starvation',
        'lava': 'lava', 'crushed to death by a collapsing drawbridge': 'drawbridge', 'petrified by Medusa': 'Medusa'}
LABEL = [('Dlvl 1-4', 'Dlvl 1-4'), ('Mines', 'Mines'), ('Sokoban', 'Sokoban'), ('Dlvl 5-9', 'Dlvl 5-9'), ('Dlvl 10-14', 'Dlvl 10-14'),
         ('Dlvl 15-20', 'Dlvl 15-20'), ('Dlvl 21 and below', 'Medusa to Castle'), ('Quest and other', 'Quest, Ludios, Vlad'),
         ('Gehennom', 'Gehennom'), ('Planes', 'The planes')]
W = 720; x0 = 150; sc = 4.6; top = 70; rh = 34
b = text(x0, 24, 'deaths per 100 games', 13.5, MUTED) + text(345, 24, 'leading killers', 13.5, MUTED) + text(W - 6, 24, 'median turn', 13.5, MUTED, 'end')
b += f'<rect x="{x0}" y="36" width="12" height="12" fill="#8a8478" rx="2"/>' + text(x0 + 17, 47, 'ordinary games', 13)
b += f'<rect x="{x0 + 120}" y="36" width="12" height="12" fill="{ACCENT}" rx="2"/>' + text(x0 + 137, 47, 'near-ascenders', 13)
for g in (0, 10, 20, 30):
    b += f'<line x1="{x0 + g * sc:.1f}" y1="{top - 8}" x2="{x0 + g * sc:.1f}" y2="{top + rh * len(LABEL) - 8}" stroke="{RULE}" stroke-width=".6"/>'
for i, (k, lab) in enumerate(LABEL):
    o = D[k]; y = top + i * rh
    ordn = (o['n'] - o['n_near']) * 100 / NGAMES; nr = o['n_near'] * 100 / NGAMES
    b += text(x0 - 10, y + 13, lab, 15, anchor='end')
    b += f'<rect x="{x0}" y="{y}" width="{max(ordn * sc, .5):.1f}" height="19" fill="#8a8478"/>'
    b += f'<rect x="{x0 + ordn * sc:.1f}" y="{y}" width="{nr * sc:.1f}" height="19" fill="{ACCENT}"/>'
    tot = o['n'] * 100 / NGAMES
    b += text(x0 + tot * sc + 6, y + 14, f'{tot:.1f}' if tot < 10 else f'{tot:.0f}', 13.5, MUTED)
    names = []
    for kk, _ in o['top']:
        n = NAME.get(kk, kk)
        if n not in names: names.append(n)
        if len(names) == 3: break
    b += text(345, y + 14, ', '.join(names), 14)
    b += text(W - 6, y + 14, f"{o['median_turn']:,.0f}", 14, MUTED, 'end')
h = top + rh * len(LABEL)
open('brief/figures/killers-stage.svg', 'w').write(svg(W, h, b, 'Deaths per 100 games by stage, with the leading killers and the median turn of death'))
print('ok', h)
