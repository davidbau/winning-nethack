"""Chapter 6: how fast the common early killers move, against the hero's 12."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import hbars

rows = [('giant bat', 22), ('giant ant, soldier ant, fire ant', 18), ('pony', 16), ('homunculus', 12), ('rothe, hill orc', 9),
        ('gnome lord', 8), ('dwarf, gnome', 6), ('small mimic', 3), ('floating eye', 1)]
open('figures/killer-speeds.svg', 'w').write(hbars(rows, 'How fast the early killers move', 'squares per 12 game ticks; you move at 12 unless Fast',
    unit='', fmt='{:.0f}', max_v=24, label_w=230, color='#6b2c2c', note='A speed-18 monster gets three moves for every two of yours. Speed 6 gets one.', bar_h=17, gap=5))
