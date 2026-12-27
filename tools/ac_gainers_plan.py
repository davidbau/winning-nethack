#!/usr/bin/env python3
"""Choose the pieces for ac_gainers_scan.py: the pace scan's game selection (the piece recorded from the start of each
game, account caps applied), restricted to pieces a byte reader can scan (reader 'tty'; the curses pieces that the pace
scan read from rawN message tables carry no inventory screens and are left out).
usage: ac_gainers_plan.py XLOG 'PACE_SCAN_GLOB' V3PLAN.json OUT_PLAN.json
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ac_gainers_lib as L

xlog, glob_, v3plan, out = sys.argv[1:5]
games, skipped, skip = L.build_games(xlog, glob_)
path = {p['id']: p['path'] for p in json.load(open(os.path.expanduser(v3plan)))['pieces']}
pieces = []; left = {}
for g in games:
    if g['reader'] != 'tty':
        left[g['group']] = left.get(g['group'], 0) + 1; continue
    g['path'] = path[g['id']]; pieces.append(g)
pieces.sort(key=lambda g: g['id'])
json.dump({'pieces': pieces, 'skipped': dict(skipped), 'non_tty_left_out': left, 'capped_accounts': len(skip)}, open(out, 'w'))
import collections
print(len(pieces), collections.Counter(p['group'] for p in pieces), 'non-tty left out', left, dict(skipped))
