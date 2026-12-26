#!/usr/bin/env python3
# v2 copy of optional_fs_analyze.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Tables for Part B from data/optional-fs-units.json (made by optional_fs.py)."""
import collections, json, random, re, sys
random.seed(4)
MIN_NT = int(sys.argv[2]) if len(sys.argv) > 2 else 8
D = json.load(open('data/v2/optional-fs-units.json')); U = [u for u in D['units'] if u['nT'] >= MIN_NT and u['d'] is not None]; GM = D['games']
def dband(d): return None if d is None else '1-4' if d <= 4 else '5-9' if d <= 9 else '10-14' if d <= 14 else '15-19' if d <= 19 else '20+'
def xband(x): return None if x is None else '1-7' if x <= 7 else '8-12' if x <= 12 else '13-17' if x <= 17 else '18+'
def tband(t): return '<5k' if t < 5000 else '5k-20k' if t < 20000 else '20k+'
def share(S, pred):
    return sum(1 for u in S if pred(u)), len(S)
def ci(S, pred, per='game'):
    by = collections.defaultdict(list)
    for u in S: by[u['game']].append(u)
    accs = list(by); out = []
    for _ in range(1200):
        pick = [u for a in random.choices(accs, k=len(accs)) for u in by[a]]
        if pick: out.append(sum(1 for u in pick if pred(u)) / len(pick))
    out.sort()
    return (out[int(.05 * len(out))], out[int(.95 * len(out))]) if out else (0, 0)
def line(lbl, S, pred):
    n, d = share(S, pred)
    if not d: return f'    {lbl:22} none'
    lo, hi = ci(S, pred)
    return f'    {lbl:22} n={d:4} games={len({u["game"] for u in S}):3}  {100*n/d:4.1f}% (90% {100*lo:.0f} to {100*hi:.0f})'
def levels(S):
    L = collections.defaultdict(list)
    for u in S: L[(u['game'], u['loc'], u['feat'])].append(u)
    return L
out = ['cells counted only if the glyph was seen on at least %d distinct game turns' % MIN_NT]
for feat in ('fountain', 'sink'):
    out.append(f'\n######## {feat.upper()}S')
    for k in ('ascended', 'near'):
        S = [u for u in U if u['kind'] == k and u['feat'] == feat]
        gs = {u['game'] for u in S}; allg = {g for g, v in GM.items() if v['kind'] == k}
        out.append(f'\n== {k}: {len(S)} {feat} cells seen on {len(levels(S))} (game,level) in {len(gs)} games of {len(allg)} with replays')
        out.append(line('cell walked onto', S, lambda u: u['walked']))
        out.append(line('cell interacted', S, lambda u: bool(u['inter'])))
        out.append(line('interacted: quaff', S, lambda u: 'quaff' in u['inter']))
        out.append(line('interacted: dip', S, lambda u: 'dip' in u['inter']))
        out.append(line('interacted: other result', S, lambda u: bool(set(u['inter']) & {'result', 'kick'})))
        # per level: any interaction among the cells of that level
        L = levels(S)
        lv = [any(u['inter'] for u in v) for v in L.values()]
        out.append(f'  per level: {sum(lv)} of {len(lv)} levels with a seen {feat} had an interaction ({100*sum(lv)/len(lv):.1f}%)')
        # per game: share of games that saw one and interacted with any
        gi = collections.defaultdict(bool)
        for u in S: gi[u['game']] |= bool(u['inter'])
        out.append(f'  per game: {sum(gi.values())} of {len(gi)} games that saw a {feat} interacted at least once ({100*sum(gi.values())/len(gi):.1f}%)')
        for lbl, fn, vals in (('Dlvl', lambda u: dband(u['d']), ('1-4', '5-9', '10-14', '15-19', '20+')),
                              ('XL when first seen', lambda u: xband(u['xl']), ('1-7', '8-12', '13-17', '18+')),
                              ('game turn when first seen', lambda u: tband(u['first_T']), ('<5k', '5k-20k', '20k+'))):
            out.append(f'  by {lbl}: share of levels (game,loc) with an interaction')
            for v in vals:
                Sv = [u for u in S if fn(u) == v]
                Lv = levels(Sv)
                a = sum(any(u['inter'] for u in vv) for vv in Lv.values())
                out.append(f'    {v:10} levels {len(Lv):4} interacted {a:4} = {100*a/max(len(Lv),1):4.1f}%')
# Excalibur
out.append('\n######## EXCALIBUR attempts (dip prompt naming a long sword, or the Lady messages)')
for k in ('ascended', 'near'):
    gl = {g: v for g, v in GM.items() if v['kind'] == k}
    withx = {g: v['exc'] for g, v in gl.items() if v['exc']}
    ok = [g for g, e in withx.items() if any('bless the sword' in z[2] for z in e)]
    deny = [g for g, e in withx.items() if any('freezing mist' in z[2] for z in e)]
    first = [min(z[0] for z in e) for e in withx.values()]
    xls = [z[1] for e in withx.values() for z in e if z[1] is not None]
    out.append(f'  {k}: {len(withx)} of {len(gl)} games with a long-sword dip or Lady message; blessed {len(ok)}, denied {len(deny)}; median XL {sorted(xls)[len(xls)//2] if xls else None}')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
