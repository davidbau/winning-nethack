#!/usr/bin/env python3
"""First holy water (made by prayer on an altar or by dipping into holy water) as a share of games by turn X, for any firsts.json (firsts_scan.py).
usage: ordinary_firsts_km.py OUT.json GROUP=KIND[,KIND] FIRSTS.json ...    e.g. strong=ascended,near ordinary=ordinary
Medians of the turn of the first holy water exist only for games that made some, and a game that ends early cannot make it late, so a median compares
badly when games differ in length.  This is the Kaplan-Meier share instead: games recorded from the start (first piece starts by turn 300),
each followed to the end of its continuous recording (pieces less than 300 turns apart count as continuous); a game with holy water is an event at its
first one, any other game leaves at the end of its recording.  The share made by turn X is read from the curve.  Intervals: 5th to 95th percentile of
1,500 resamples of accounts (seed 7).  Also the plain medians of the first-holy-water turn among start-covered games that made some."""
import collections, json, random, statistics, sys
OUT = sys.argv[1]; random.seed(7)
spec = {}; files = []
for a in sys.argv[2:]:
    if '=' in a and not a.endswith('.json'): g, ks = a.split('='); spec[g] = set(ks.split(','))
    else: files.append(a)
G = [g for f in files for g in json.load(open(f))]
def runs(g, gap=300):
    out = []
    for a, b in sorted((a, b) for a, b in g['pieces'] if a is not None and b is not None):
        if out and a <= out[-1][1] + gap: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
def first_hw(g):
    L = g['ev'].get('hw_altar', []) + g['ev'].get('hw_dipwater', [])
    return min(e['t'] for e in L) if L else None
def prep(gs):
    out = []
    for g in gs:
        r = runs(g)
        if not r or r[0][0] > 300: continue
        out.append(dict(acc=g['account'], t=first_hw(g), cens=r[0][1], role=g['role'], turns=g['turns']))
    return out
def km(S, X):
    ev = sorted(((s['t'], 1) if s['t'] is not None and s['t'] <= s['cens'] else (s['cens'], 0) for s in S), key=lambda e: (e[0], -e[1]))
    atrisk = len(ev); Sv = 1.0
    for t, e in ev:
        if t > X: break
        if e: Sv *= 1 - 1 / atrisk
        atrisk -= 1
    return 1 - Sv, sum(1 for t, e in ev if t > X)
def boot(S, X):
    by = collections.defaultdict(list)
    for s in S: by[s['acc']].append(s)
    accs = list(by); v = []
    for _ in range(1500):
        pick = [s for a in random.choices(accs, k=len(accs)) for s in by[a]]
        if pick: v.append(km(pick, X)[0])
    v.sort(); return round(100 * v[int(.05 * len(v))], 1), round(100 * v[int(.95 * len(v))], 1)
R = {}
for name, kinds in spec.items():
    S = prep([g for g in G if g['kind'] in kinds])
    made = [s['t'] for s in S if s['t'] is not None]
    q = lambda xs: (sorted(xs)[int(len(xs) * .25)], sorted(xs)[len(xs) // 2], sorted(xs)[int(len(xs) * .75)])
    R[name] = {'start_covered_games': len(S), 'accounts': len({s['acc'] for s in S}), 'with_holy_water_seen_in_recording': len(made),
               'accounts_with': len({s['acc'] for s in S if s['t'] is not None}), 'median_turn_among_makers': q(made) if made else None,
               'median_dlvl_note': 'see firsts summary', 'by_turn': {}}
    for X in (2000, 3000, 5000, 7500, 10000):
        sh, at = km(S, X); lo, hi = boot(S, X)
        R[name]['by_turn'][X] = {'share': round(100 * sh, 1), 'lo': lo, 'hi': hi, 'still_followed_past_X': at}
json.dump(R, open(OUT, 'w'), indent=1)
for n, v in R.items(): print(n, json.dumps(v))
