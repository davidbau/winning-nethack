"""Section 10 lead figure: the marker."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit import figure, wilson

def w(k, n): return wilson(k, n)
a1, a2, a3 = w(14, 32); n1, n2, n3 = w(16, 63)
A = [('Wrote a scroll with a marker', 'recorded games, n = 32 / 63', [('a', a1, a2, a3), ('n', n1, n2, n3)]),
     ('Marker in the pack at the end', 'dumplogs, n = 318 / 358 (account interval)', [('a', 82, 77, 87), ('n', 58, 53, 63)])]
B = [('First scroll written', 'ascender n=15, near n=20; bar is IQR', [('a', 9900, 5200, 15100), ('n', 8100, None, None)])]
R = [('Scrolls written, per turn', 'matched by depth; 95 / 58 games', [('a', 3.2, 1.6, 6.2)]),
     ('Marker run dry', 'matched by depth; 95 / 58 games', [('a', 3.8, 1.7, 9.3)]),
     ('Blank-scroll runs', 'games with a run: 17 / 6', [('a', 3.7, 1.1, 21.6)]),
     ('Marker-writing runs', 'games with a run: 32 / 8', [('a', 7.2, 2.9, 19.4)])]
figure('marker', 'The marker: ascenders write far more', 'ascenders (filled) against near-ascenders (ring)',
       [('Share of games', A, dict(lo=0, hi=100, ticks=[0, 25, 50, 75, 100], tickfmt='{:g}%')),
        ('First scroll written, median turn', B, dict(lo=0, hi=20000, ticks=[0, 5000, 10000, 15000, 20000], tickfmt='{:,}', valfmt='{:,.0f}')),
        ('Ascender rate over near-ascender rate (1 = equal, log scale)', R,
         dict(lo=0.5, hi=25, ticks=[1, 2, 5, 10, 20], log=True, ref=1, valfmt='{:.1f}x'))],
       [('a', 'ascenders'), ('n', 'near-ascenders')],
       note='Writing counts are what the recordings show: lower bounds. Rate ratios compare recorded games with matching depth.')
