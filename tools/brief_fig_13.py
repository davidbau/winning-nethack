"""Section 13 lead figure: camps (2,500+ turns on one level in one piece)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit import figure, wilson

def row(lab, ka, kn):
    a = wilson(ka, 81); n = wilson(kn, 59)
    return (lab, f'{ka} / {kn} camps', [('a', a[0], a[1], a[2]), ('n', n[0], n[1], n[2])])
A = [row('Sokoban puzzle work', 40, 14), row('Altar or temple work', 25, 30), row('Heavy fighting', 2, 5),
     row('Buying protection', 2, 2), row('Unexplained', 0, 1), row('Everything else', 12, 7)]
B = [row('Sokoban', 39, 14), row('Gnomish Mines', 30, 34), row('Main dungeon, Dlvl 1 to 9', 8, 6),
     row('Main dungeon, Dlvl 10 to 25', 2, 4), row('Castle and Valley', 1, 1), row('Gehennom', 1, 0)]
figure('camps', 'Camps: where the long stays are', '81 ascender camps (24 accounts), 59 near-ascender camps (27 accounts)',
       [('Main reason, share of camps (95% interval)', A, dict(lo=0, hi=70, ticks=[0, 10, 20, 30, 40, 50, 60, 70], tickfmt='{:g}%')),
        ('Where, share of camps', B, dict(lo=0, hi=70, ticks=[0, 10, 20, 30, 40, 50, 60, 70], tickfmt='{:g}%'))],
       [('a', 'ascenders'), ('n', 'near-ascenders')],
       note='A camp is 2,500 or more turns on one level in one recording piece. One ascender account supplies 29 of the 81 ascender camps, one near-ascender account 16 of the 59.')
