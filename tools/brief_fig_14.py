"""Section 14 lead figure: polypiling and the other pipelines."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit import figure, wilson
from brief_xlog import load

asc, near = load()
def poly(g): return sum('polyless' not in r['con'] for r in g)
a = wilson(poly(asc), len(asc)); n = wilson(poly(near), len(near))
A = [('Polymorphed at least one object', f'{len(asc)} / {len(near)} games', [('a', a[0], a[1], a[2]), ('n', n[0], n[1], n[2])])]
pipes = [('Marker-writing runs', 32, 8), ('Blank-scroll runs', 17, 6), ('Diluting potions', 57, 60), ('Holy-water batches', 15, 11),
         ('Altar sacrifice runs', 42, 55), ('Troll-revival farm', 14, 11), ('Wraith experience', 13, 8), ('Protection purchases', 7, 12),
         ('Elbereth clusters', 32, 62)]
B = []
for lab, ka, kn in pipes:
    x = wilson(ka, 214); y = wilson(kn, 308)
    B.append((lab, f'{ka} of 214 / {kn} of 308', [('a', x[0], x[1], x[2]), ('n', y[0], y[1], y[2])]))
C = [('Holy water', 'n = 27 / 48', [('a', 6800, 3900, 11800), ('n', 4600, None, None)]),
     ('Marker scroll', 'n = 15 / 20', [('a', 9900, 5200, 15100), ('n', 8100, None, None)]),
     ('Polypile (shudder message)', 'ascenders n = 9, no near-ascender bar', [('a', 22400, None, None)])]
figure('pipelines', 'Polypiling and the other pipelines', 'ascenders (filled) against near-ascenders (ring)',
       [('Cohort log: share of games that polymorphed an object (95% interval)', A, dict(lo=0, hi=100, ticks=[0, 25, 50, 75, 100], tickfmt='{:g}%')),
        ('Recordings: share of games with a run, 1,000+ observed turns (95% interval)', B, dict(lo=0, hi=70, ticks=[0, 10, 20, 30, 40, 50, 60, 70], tickfmt='{:g}%')),
        ('Recordings from turn 300: first time, median turn (bar: interquartile range)', C, dict(lo=0, hi=25000, ticks=[0, 5000, 10000, 15000, 20000, 25000], tickfmt='{:,}', valfmt='{:,.0f}'))],
       [('a', 'ascenders'), ('n', 'near-ascenders')],
       note='Run and first-time panels count what the recordings show: lower bounds. The Elbereth gap rests on few ascender players.')
