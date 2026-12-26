#!/usr/bin/env python3
"""Elbereth engraving rate by role group (provisional: uses the elb2 event list as it stood). usage: rolegroups_elb.py SCANDIR OUT.json"""
import os, sys, json, collections, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rolegroups_lib import *
D, OUT = sys.argv[1], sys.argv[2]
lab = {os.path.basename(x[0]): x for x in json.load(open(os.path.join(D, 'cmds/labels.json')))}
KIND = {'ascended': 'asc', 'near': 'near', 'other': 'oth'}
T = collections.Counter(); role = {}; kind = {}
for i in range(3):
    for l in open(os.path.join(D, f'cmds/scan{i}.jsonl')):
        s = json.loads(l); L = lab.get(s['file'])
        if L: T[(KIND[L[1]], L[2])] += sum(s['turns'].values()); role[(KIND[L[1]], L[2])] = L[4]
E = collections.Counter(); Edust = collections.Counter(); Elow = collections.Counter()
for e in json.load(open(os.path.join(D, 'elb2-events.json'))):
    f = e['file'].replace('.ttyrec.jsonl', '.ttyrec')
    L = lab.get(f)
    if not L: continue
    k = (KIND[L[1]], L[2]); E[k] += 1
    if e.get('frac') is not None and e['frac'] < .5: Elow[k] += 1
res = {}
for g in list(GROUPS) + ['All']:
    res[g] = {}
    for k in ('asc', 'near', 'oth'):
        units = [(E[a], T[a]) for a in T if a[0] == k and T[a] >= 2000 and (g == 'All' or ROLE2G.get(role[a]) == g)]
        low = [(Elow[a], E[a]) for a in T if a[0] == k and T[a] >= 2000 and (g == 'All' or ROLE2G.get(role[a]) == g)]
        pooled = lambda s: 1000 * sum(c for c, t in s) / max(1, sum(t for c, t in s))
        med = lambda s: statistics.median([1000 * c / t for c, t in s]) if s else None
        res[g][k] = {'accounts': len(units), 'pooled': pooled(units) if units else None, 'pooled_ci': boot(units, pooled),
                     'median': med(units), 'median_ci': boot(units, med), 'share_using': sum(1 for c, t in units if c) / len(units) if units else None,
                     'low_hp_share': sum(a for a, b in low) / max(1, sum(b for a, b in low)) if low else None}
json.dump(res, open(OUT, 'w'), indent=1, default=str)
for g in res: print(g, {k: (v['accounts'], round(v['median'] or 0, 2), round(v['pooled'] or 0, 2)) for k, v in res[g].items()})
