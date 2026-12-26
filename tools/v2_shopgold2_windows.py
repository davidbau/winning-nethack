#!/usr/bin/env python3
# v2 copy of shopgold2_windows.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Trick windows per game for the loop-free shop and gold tables.
usage: shopgold2_windows.py EVENTS.json   (writes data/shopgold2-windows.json {game: {kind, strong, windows: [[d, t0, t1, loc, mech], ...]}})

mech 'clone': pet credit cloning (data/credclone-games.json lists the 11 strict games).  In the five strong games (>= 8 strict
  clone rounds) every burst of 2+ rounds is a window; in the weaker games only bursts that contain a clone round.
  Window = [t0-3, t1+40] at that Dlvl (the +40 covers the sale and pay-back after the last drop).
mech 'resale': the same sale repeated: identical (Dlvl, shop, item text, price) sold 4+ times, each within 60 turns of the
  previous, over 3+ distinct turns (a stack sold once shows up as repeats on one turn, so same-turn repeats do not count).
  Same window rule.  Found by looking at the data after the clone windows were in: it adds efot (a sack of candles sold
  again and again at the same lighting store), SlipperyJim, Sathar and a few others."""
import json, os, sys, collections
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'v2')
A = json.load(open(D + '/credclone-all-games.json'))
S = {g['game']: g['strict'] for g in json.load(open(D + '/credclone-games.json'))}
CL = ('CLONE', 'CLONE_INFERRED', 'CLONE_UNRESOLVED')
W = {}
meta = {}
for g in A:
    meta[g['game']] = g['kind']
    if g['game'] not in S: continue
    strong = S[g['game']] >= 8
    rl = g['round_list']; wins = []
    for b in g['bursts_detail']:
        inb = [r for r in rl if r['d'] == b['d'] and b['t0'] <= r['t'] <= b['t1']]
        if (strong and b['n'] >= 2) or any(r['outcome'] in CL for r in inb):
            wins.append([b['d'], b['t0'] - 3, b['t1'] + 40, b['loc'], 'clone'])
    W[g['game']] = {'kind': g['kind'], 'strong': strong, 'windows': wins}
E = json.load(open(sys.argv[1]))
for g, v in E.items():
    by = collections.defaultdict(list)
    for e in v['ev']:
        if e['ty'] in ('sell', 'sellbag') and e['d']: by[(e['d'], e['shop'], e['text'][:40], e['amt'])].append(e)
    wins = []
    for k, l in by.items():
        l.sort(key=lambda e: e['t']); chains = [[l[0]]]
        for e in l[1:]:
            if e['t'] - chains[-1][-1]['t'] <= 60: chains[-1].append(e)
            else: chains.append([e])
        for c in chains:
            if len(c) >= 4 and len({e['t'] for e in c}) >= 3: wins.append([k[0], c[0]['t'] - 3, c[-1]['t'] + 40, str(k[0]), 'resale'])
    if wins:
        W.setdefault(g, {'kind': v['kind'], 'strong': False, 'windows': []})['windows'] += wins
json.dump(W, open(D + '/shopgold2-windows.json', 'w'), indent=1)
c = collections.Counter()
for g, w in W.items():
    for x in w['windows']: c[(w['kind'], x[4])] += 1
print(dict(c)); print(len(W), 'games with windows')
for g, w in sorted(W.items()): print(g, collections.Counter(x[4] for x in w['windows']))
