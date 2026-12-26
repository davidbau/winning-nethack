"""Section 12 lead figure: identification habits (commands per 1,000 turns, median per account)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit import figure, wilson

R = [('#name or #call', 'median per account', [('a', 0.19, None, None), ('n', 0.15, None, None), ('o', 0.02, None, None)]),
     ('Farlook at a floor object', '', [('a', 1.48, None, None), ('n', 0.72, None, None), ('o', 0.47, None, None)]),
     ('Farlook, any', '', [('a', 2.2, None, None), ('n', 1.2, None, None), ('o', 0.6, None, None)]),
     ('Travel command', '', [('a', 9.4, None, None), ('n', 3.2, None, None), ('o', 1.5, None, None)])]
S = [('Accounts that use #name', '72 / 106 / 169 accounts', [('a', 72, None, None), ('n', 56, None, None), ('o', 52, None, None)])]
a = wilson(28, 28 + 200); o = wilson(40, 40 + 185)  # v2 events-matched gray_stone_kick2 / gray_stone_pickup
G = [('Kicked the gray stone first', 'of kicks + pickups, 228 / 225', [('a', a[0], a[1], a[2]), ('o', o[0], o[1], o[2])])]
figure('identify-habits', 'Looking and naming: ascenders do more of it', 'ascenders (filled), near-ascenders (ring), ordinary games (square)',
       [('Uses per 1,000 turns, median per account (log scale)', R, dict(lo=0.03, hi=30, ticks=[0.1, 1, 10], log=True, valfmt='{:g}', tickfmt='{:g}')),
        ('Share of accounts using the command', S, dict(lo=0, hi=100, ticks=[0, 25, 50, 75, 100], tickfmt='{:g}%')),
        ('Kicked first (ascenders against all others, 95% interval)', G, dict(lo=0, hi=50, ticks=[0, 10, 20, 30, 40, 50], tickfmt='{:g}%'))],
       [('a', 'ascenders'), ('n', 'near-ascenders'), ('o', 'ordinary')],
       note='Prompts counted in recording pieces. Price quotes cannot be told from reading.')
