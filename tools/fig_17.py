"""Chapter 17: the route of the plan."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import flow

nodes = {
    'a': (0, 0, 'Dlvl 1-4\nXL 6, AC 4', 'item'),
    'b': (1, 1, 'Sokoban\nprize', 'gate'),
    'c': (2, 0, 'Minetown\nprotection', 'gate'),
    'd': (3, 1, "Mines' End\nluckstone", 'gate'),
    'e': (4, 0, 'Dlvl 5-20\nresistances', 'item'),
    'f': (5, 1, 'Medusa\nreflection', 'gate'),
    'g': (6, 0, 'Castle\nwand', 'gate'),
    'h': (7, 1, 'Gehennom\nthe Book', 'item'),
    'i': (7, 2, 'Invocation\nand Planes', 'goal'),
}
edges = [('a', 'b'), ('b', 'c'), ('c', 'd'), ('d', 'e'), ('e', 'f'), ('f', 'g'), ('g', 'h'), ('h', 'i')]
open('figures/plan-route.svg', 'w').write(flow(nodes, edges, 'The route', 'in order; human ascenders spend the first 20,000 to 25,000 turns on Dlvl 1-8',
    width=900, colw=108, rowh=62, boxw=98, boxh=38))
