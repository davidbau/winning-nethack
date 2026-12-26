"""Section 9 lead figure: Sokoban. Run from the briefing root."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit import figure, wilson
from brief_xlog import load

asc, near = load()
def keep(g):
    ent = [r for r in g if 'entered_sokoban' in r['ach']]
    return len(ent), sum('sokoban' in r['con'] for r in ent)
def took(g, tok):
    return len(g), sum(tok in r['ach'] for r in g)
na, ka = keep(asc); nn, kn = keep(near)
pa, la, ha = wilson(ka, na); pn, ln, hn = wilson(kn, nn)
ta, tka = took(asc, 'obtained_the_sokoban_prize'); tn, tkn = took(near, 'obtained_the_sokoban_prize')
qa, qla, qha = wilson(tka, ta); qn, qln, qhn = wilson(tkn, tn)
# dumplog panels (data/events-progression.md): 383 ascender games, 571 deep non-ascenders
A = [('Took the Sokoban prize', 'dumplogs, n = 383 / 571', [('a', 88, None, None), ('n', 81, None, None)]),
     ("Took the Mines' End luckstone", '', [('a', 88, None, None), ('n', 79, None, None)]),
     ('Blessed luckstone at the end', '', [('a', 90, None, None), ('n', 67, None, None)])]
B = [('Entered Sokoban', 'dumplogs, n = 383 / 571', [('a', 9500, None, None), ('n', 7800, None, None)]),
     ("Luckstone from Mines' End", '', [('a', 13800, None, None), ('n', 12300, None, None)]),
     ('Sokoban prize', '', [('a', 14800, None, None), ('n', 13500, None, None)])]
C = [('Took the Sokoban prize', f'cohort log, n = {ta} / {tn}', [('a', qa, qla, qha), ('n', qn, qln, qhn)]),
     ('Kept every Sokoban rule', f'of entrants, n = {na} / {nn}', [('a', pa, la, ha), ('n', pn, ln, hn)])]
figure('sokoban', 'Sokoban: who finishes, and when', 'ascenders (filled) against the comparison group (ring)',
       [('Share of games that did it (ring: 571 deep games that did not ascend)', A, dict(lo=0, hi=100, ticks=[0, 25, 50, 75, 100], tickfmt='{:g}%')),
        ('Median turn (ring: the same deep non-ascenders)', B, dict(lo=0, hi=16000, ticks=[0, 4000, 8000, 12000, 16000], tickfmt='{:,}', valfmt='{:,.0f}')),
        ('Cohort log, 95% interval (ring: near-ascenders)', C, dict(lo=0, hi=100, ticks=[0, 25, 50, 75, 100], tickfmt='{:g}%'))],
       [('a', 'ascenders'), ('n', 'comparison group')],
       note='Panels 1 and 2: 954 dumplogs, no intervals. Panel 3: cohort log; near-ascenders there did not ascend and reached Gehennom or Dlvl 20.')
