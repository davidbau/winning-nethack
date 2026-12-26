"""Section 13 lead figure: camps (2,500+ turns on one level in one piece)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit import figure, wilson

def row(lab, ka, kn):
    a = wilson(ka, 62); n = wilson(kn, 55)
    return (lab, f'{ka} / {kn} camps', [('a', a[0], a[1], a[2]), ('n', n[0], n[1], n[2])])
A = [row('Sokoban puzzle work', 21, 14), row('Altar or temple work', 18, 28), row('Heavy fighting', 7, 6),
     row('Buying protection', 4, 1), row('Unexplained', 5, 1), row('Everything else', 7, 5)]
B = [row('Sokoban', 20, 14), row('Gnomish Mines', 20, 28), row('Main dungeon, Dlvl 1 to 9', 8, 7),
     row('Main dungeon, Dlvl 10 to 25', 5, 4), row('Castle and Valley', 5, 1), row('Gehennom', 3, 0)]
figure('camps', 'Camps: where the long stays are', '62 ascender camps (21 accounts), 55 near-ascender camps (26 accounts)',
       [('Main reason, share of camps (95% interval)', A, dict(lo=0, hi=70, ticks=[0, 10, 20, 30, 40, 50, 60, 70], tickfmt='{:g}%')),
        ('Where, share of camps', B, dict(lo=0, hi=70, ticks=[0, 10, 20, 30, 40, 50, 60, 70], tickfmt='{:g}%'))],
       [('a', 'ascenders'), ('n', 'near-ascenders')],
       note='A camp is 2,500 or more turns on one level in one recording piece. One near-ascender account supplies 16 of the 117 camps, one ascender account about 12 of the 62.')
