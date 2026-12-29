"""Section 10 lead figure: the marker."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit import figure, wilson

def w(k, n): return wilson(k, n)
# v2 (2026-12-26): well-covered games with a marker write, data/v2/group1/firsts-summary.json _cover50
a1, a2, a3 = w(18, 20); n1, n2, n3 = w(16, 45)
A = [('Wrote a scroll with a marker', 'watched closely, n = 20 / 45', [('a', a1, a2, a3), ('n', n1, n2, n3)]),
     ('Marker in the pack at the end', 'dumplogs, n = 318 / 358 (account interval)', [('a', 82, 77, 87), ('n', 58, 53, 63)])]
B = [('First scroll written', 'ascender n=23, near n=22; bar is IQR', [('a', 12233, 6116, 18729), ('n', 7138, None, None)])]
figure('marker', 'The marker: ascenders write far more', 'ascenders (filled) against near-ascenders (ring)',
       [('Share of games', A, dict(lo=0, hi=100, ticks=[0, 25, 50, 75, 100], tickfmt='{:g}%')),
        ('First scroll written, median turn', B, dict(lo=0, hi=20000, ticks=[0, 5000, 10000, 15000, 20000], tickfmt='{:,}', valfmt='{:,.0f}'))],
       [('a', 'ascenders'), ('n', 'near-ascenders')],
       note='Shares are for games watched closely.')
