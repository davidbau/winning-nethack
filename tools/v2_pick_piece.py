#!/usr/bin/env python3
"""piece id (and layout class) that holds turn T of game NAME|START.  usage: v2_pick_piece.py 'Name|start' T"""
import json, sys
game, T = sys.argv[1], int(sys.argv[2])
best = None
for m in json.load(open('data/v2/rawn-MANIFEST.json')):
    if '|'.join(m['game']) != game or m['layout_class'] == 'legacy-80x24': continue
    if m['first_T'] is not None and m['first_T'] - 5 <= T <= m['last_T'] + 5:
        best = m
print(best['id'], best['layout_class'], best['first_T'], best['last_T']) if best else print('none')
