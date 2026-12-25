"""Figure for chapter 9: can I pray now?"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import flow

nodes = {
    'g1': (0, 0, 'In Gehennom,\nor undead form?', 'gate'),
    'g2': (1, 0, 'Luck below 0?\n(luckstone counts)', 'gate'),
    'g3': (2, 0, 'God angry, or\nalignment below 0?', 'gate'),
    'g4': (3, 0, 'On another\nalignment\'s altar?', 'gate'),
    'g5': (4, 0, 'Timeout low\nenough for\nyour trouble?', 'gate'),
    'ok': (5, 0, 'Pray', 'goal'),
    'x1': (0, 1, 'Do not pray.\nFind another way.'),
    'x2': (1, 1, 'Do not pray.\nBlessed luckstone,\nwait for Luck.'),
    'x3': (2, 1, 'Do not pray.\nSacrifice at your\nown altar.'),
    'x4': (3, 1, 'Do not pray.\nStep off the altar.'),
    'x5': (4, 1, 'Wait, or fix it\nanother way.'),
}
edges = [('g1', 'g2', 'no'), ('g2', 'g3', 'no'), ('g3', 'g4', 'no'), ('g4', 'g5', 'no'), ('g5', 'ok', 'yes'),
         ('g1', 'x1', 'yes'), ('g2', 'x2', 'yes'), ('g3', 'x3', 'yes'), ('g4', 'x4', 'yes'), ('g5', 'x5', 'no')]
s = flow(nodes, edges, 'Can you pray now?', 'timeout limits: 200 for major trouble, 100 for minor trouble, 0 for none',
         width=960, colw=156, rowh=78, boxw=118, boxh=52,
         note='A stethoscope shows alignment; enlightenment shows Luck and anger; a co-aligned altar shows the timeout.')
open('figures/prayer-safe.svg', 'w').write(s)
