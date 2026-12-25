"""Chapter 14: what must be obtained from where before the Amulet."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import flow

nodes = {
    'nem':  (0, 0, 'Quest\nnemesis'),
    'vlad': (0, 1, "Vlad the Impaler\n(his tower)"),
    'can':  (0, 2, 'Seven candles\n(chests in tower)'),
    'wiz':  (0, 3, "Wizard of Yendor\n(his tower)"),
    'bell': (1, 0, 'Bell of\nOpening'),
    'cdl':  (1, 1, 'Candelabrum\nof Invocation'),
    'book': (1, 3, 'Book of\nthe Dead'),
    'inv':  (2, 2, 'Invocation\non the\nvibrating square', 'gate'),
    'sanc': (3, 2, "Moloch's\nSanctum", 'gate'),
    'amu':  (4, 2, 'Amulet of\nYendor'),
    'ast':  (5, 2, 'Astral Plane\naltar', 'goal'),
}
edges = [('nem', 'bell'), ('vlad', 'cdl'), ('can', 'cdl'), ('wiz', 'book'),
         ('bell', 'inv'), ('cdl', 'inv'), ('book', 'inv'),
         ('inv', 'sanc'), ('sanc', 'amu'), ('amu', 'ast')]
open('figures/flow-invocation.svg', 'w').write(flow(nodes, edges, 'What the invocation needs, and where it comes from',
    'the Bell, Candelabrum and Book can be fetched in any order',
    width=900, colw=150, rowh=70, boxw=116, boxh=46,
    note='The Bell is the only item that must be fetched before Gehennom (from the Quest).'))
