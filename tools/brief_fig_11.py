"""Section 11 lead figure: armor and enchantment, slot by slot."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit import figure

# data/armor-summary.md, end of game: worn %, and pieces at +4 or more (4 and >=5 columns)
slots = [('body', 96, 82, 88 + 1, 39 + 2), ('cloak', 99, 88, 78 + 2, 34 + 1), ('shirt', 90, 43, 57 + 37, 52 + 25),
         ('helm', 90, 85, 50 + 33, 27 + 14), ('gloves', 98, 87, 80 + 5, 34 + 2), ('boots', 99, 85, 81 + 1, 31 + 1),
         ('shield', 32, 38, 69 + 7, 20 + 3)]
A = [(s.capitalize(), '', [('a', a, None, None), ('n', b, None, None)]) for s, a, b, _, _ in slots]
B = [(s.capitalize(), '', [('a', c, None, None), ('n', d, None, None)]) for s, _, _, c, d in slots]
C = [('Wielded weapon at +5 or more', 'asc n=337', [('a', 95, None, None), ('n', 59, None, None)])]
figure('armor-ladder', 'Armor at the end: slot by slot', 'ascenders (filled) against near-ascenders (ring)',
       [('Slot filled at the end, share of games', A, dict(lo=0, hi=100, ticks=[0, 25, 50, 75, 100], tickfmt='{:g}%')),
        ('Of the pieces worn, share at +4 or more', B, dict(lo=0, hi=100, ticks=[0, 25, 50, 75, 100], tickfmt='{:g}%')),
        ('Weapon', C, dict(lo=0, hi=100, ticks=[0, 25, 50, 75, 100], tickfmt='{:g}%'))],
       [('a', 'ascenders'), ('n', 'near-ascenders')],
       note='End-of-game inventories from the dumplogs (about 380 ascender and 570 near-ascender games); no intervals. Pieces counted per slot are worn pieces only.')
