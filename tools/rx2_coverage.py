#!/usr/bin/env python3
"""Observed turns per group by layout (what a tty-only analysis keeps). usage: rx2_coverage.py -> data/rx2-coverage.json"""
import collections, json
G = json.load(open('data/events-pieces.json')); L = json.load(open('data/sizeaudit-layouts.json'))
kept = {'tty', 'tty3', 'small'}
out = {}
for kind in ('ascended', 'near'):
    tot = collections.Counter(); n = collections.Counter(); games = set(); gk = set()
    for g in G:
        if g['kind'] != kind: continue
        for p in g['pieces']:
            if p['first_T'] is None or p['last_T'] is None: continue
            lay = L.get(p['file'].replace('.jsonl', ''), ['unknown'])[0]
            lay = 'tty' if lay in kept else lay
            d = max(0, p['last_T'] - p['first_T']); tot[lay] += d; n[lay] += 1
            games.add(g['game'])
            if lay == 'tty': gk.add(g['game'])
    T = sum(tot.values())
    out[kind] = {'games': len(games), 'games_with_tty': len(gk), 'pieces': dict(n), 'turns': dict(tot), 'turns_total': T,
                 'share': {k: round(v / T, 3) for k, v in tot.items()}}
json.dump(out, open('data/rx2-coverage.json', 'w'), indent=1)
for k, v in out.items(): print(k, v['games'], v['games_with_tty'], v['pieces'], v['share'], v['turns_total'])
