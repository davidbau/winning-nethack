#!/usr/bin/env python3
"""credclone-games.json (the strict list that shopgold2_windows.py reads) from credclone-all-games.json.
A strict round is a CLONE / CLONE_INFERRED / CLONE_UNRESOLVED round whose credit came from gold in a dropped container or a put or drop of gold
(via != '?'; credit printed after a sale has no bag-gold source).  This rule reproduces the old list: the same 11 games with the same strict counts
(data/credclone-games.json, checked in the run notes of data/v2/credclone-summary.md).
usage: v2_credclone_strict.py ALL.json OUT.json"""
import json, sys
CL = ('CLONE', 'CLONE_INFERRED', 'CLONE_UNRESOLVED')
A = json.load(open(sys.argv[1])); out = []
for g in A:
    n = [r for r in g['round_list'] if r['outcome'] in CL and r['via'] != '?']
    if n:
        g = {k: v for k, v in g.items() if k not in ('round_list', 'bursts_detail')}
        g['strict'] = len(n); g['strict_minted'] = sum(r['A'] for r in n)
        out.append(g)
# keep bursts_detail and round_list out of the list file, as in the old credclone-games.json
json.dump(out, open(sys.argv[2], 'w'), indent=1, default=str)
print(len(out), 'strict games', [(g['game'], g['strict']) for g in out])
