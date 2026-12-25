"""Chapter 15: where the 72 Amulet carriers who did not ascend ended (counted from data/xlogfile.nh500)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import hbars

rows = [('Riders on Astral', 33), ('Priests and Angels, Astral', 11), ('Other monsters, Astral', 6),
        ('Wrong altar, Astral', 3), ('Quit on Astral', 1),
        ('Air, Fire or Water', 10), ('Climbing out of the dungeon', 8)]
open('figures/amulet-failures.svg', 'w').write(hbars(rows, 'Where Amulet carriers fell short', '72 of 407 games that held the Amulet did not ascend',
    unit='', fmt='{:.0f}', max_v=40, width=700, label_w=230,
    note='Earth: no deaths. "Climbing out" counts two exits without the real Amulet.'))
