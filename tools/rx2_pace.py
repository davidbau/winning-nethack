#!/usr/bin/env python3
"""XL, max HP, AC and Dlvl at turn 2k/5k/10k/15k for games recorded from the start, from a raw table dir.
usage: rx2_pace.py RAWDIR EVENTS_PIECES.json OUT.json [--tty-list LIST.txt]
Pieces with first_T <= 300 count as from-start; the value is the last 'm' record at or before the cutoff,
accepted only if its turn is within 300 turns of the cutoff (the piece must cover it)."""
import json, os, statistics, sys, collections
raw, ep, out = sys.argv[1:4]
G = json.load(open(ep)); kind = {}; first = {}
for g in G:
    for p in g['pieces']:
        kind[p['file']] = g['kind']; first[p['file']] = p['first_T']
CUT = (2000, 5000, 10000, 15000)
res = {k: {c: collections.defaultdict(list) for c in CUT} for k in ('ascended', 'near')}
n = 0
for f in sorted(os.listdir(raw)):
    if f not in kind or first.get(f) is None or first[f] > 300: continue
    k = kind[f]; best = {}
    for line in open(os.path.join(raw, f)):
        r = json.loads(line)
        if r.get('k') != 'm' or r.get('t') is None or r.get('xl') is None: continue
        for c in CUT:
            if r['t'] <= c and c - r['t'] <= 300: best[c] = r
    n += 1
    for c, r in best.items():
        res[k][c]['xl'].append(r['xl']); res[k][c]['mhp'].append(r['mhp']); res[k][c]['ac'].append(r['ac']); res[k][c]['dlvl'].append(r['d'])
summ = {}
for k in res:
    summ[k] = {}
    for c in CUT:
        d = res[k][c]
        if not d['xl']: continue
        summ[k][c] = {'n': len(d['xl'])} | {m: statistics.median([x for x in d[m] if x is not None]) for m in ('xl', 'mhp', 'ac', 'dlvl') if any(x is not None for x in d[m])}
json.dump(summ, open(out, 'w'), indent=1)
print(raw, n, 'from-start pieces')
for k in summ:
    for c, v in summ[k].items(): print(k, c, v)
