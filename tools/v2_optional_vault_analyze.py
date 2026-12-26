#!/usr/bin/env python3
# v2 copy of optional_vault_analyze.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Tables for Part A from data/optional-vault-rows.json (made by optional_vault.py)."""
import collections, json, random, statistics as st, sys
random.seed(3)
D = json.load(open('data/v2/optional-vault-rows.json')); WIN = 6000   # an attempt counts only if it is within WIN turns of the first sound: the level key (Dlvl) can repeat in another branch
def fix(r):
    r = dict(r)
    if r['outcome'] == 'heist' and abs(r['heist_dt']) > WIN: r['outcome'] = 'ignored' if r['obs_after'] >= 300 else 'short'
    if r['outcome'] == 'opening' and abs(r['open_dt']) > WIN: r['outcome'] = 'ignored' if r['obs_after'] >= 300 else 'short'
    return r
R = [fix(r) for r in D['rows'] if r['outcome'] != 'heist_first']
NFIRST = sum(1 for r in D['rows'] if r['outcome'] == 'heist_first')
def dband(d): return None if d is None else '1-4' if d <= 4 else '5-9' if d <= 9 else '10-14' if d <= 14 else '15-19' if d <= 19 else '20+'
def xband(x): return None if x is None else '1-7' if x <= 7 else '8-12' if x <= 12 else '13-17' if x <= 17 else '18+'
def obsband(o): return '300-999' if o < 1000 else '1000-2999' if o < 3000 else '3000+'
def rate(S, num=('heist', 'opening')):
    dec = [r for r in S if r['outcome'] != 'short']
    return (sum(r['outcome'] in num for r in dec), len(dec))
def ci(S, num=('heist', 'opening')):
    by = collections.defaultdict(list)
    for r in S: by[r['game']].append(r)
    accs = list(by); out = []
    for _ in range(1500):
        pick = [r for a in random.choices(accs, k=len(accs)) for r in by[a]]
        n, d = rate(pick, num)
        if d: out.append(n / d)
    out.sort()
    return (out[int(.05 * len(out))], out[int(.95 * len(out))]) if out else (None, None)
def line(lbl, S, num=('heist', 'opening')):
    n, d = rate(S, num)
    if not d: return f'{lbl:22} known {len(S):4} decidable 0'
    lo, hi = ci(S, num)
    return f'{lbl:22} known {len(S):4} decidable {d:4}  pursued {n:3} = {100*n/d:4.1f}% (90% {100*lo:.0f} to {100*hi:.0f}), games {len({r["game"] for r in S})}'
out = []
out.append('levels dropped because the vault was robbed before the first sound: %d' % NFIRST)
out.append('heist levels in the game data: %d, of which a vault sound was heard on %d (%.0f%%)' % (D['heist_levels'], D['heist_with_sound'], 100 * D['heist_with_sound'] / D['heist_levels']))
for k in ('ascended', 'near'):
    S = [r for r in R if r['kind'] == k]
    c = collections.Counter(r['outcome'] for r in S)
    out.append(f'\n== {k}: known vault levels {len(S)} in {len({r["game"] for r in S})} games; outcomes {dict(c)}')
    out.append(line('all (heist+opening)', S))
    out.append(line('heist only', S, ('heist',)))
    out.append(line('heist+opening+dig msgs', S, ('heist', 'opening', 'digging')))
    out.append('  evidence kinds: ' + str(collections.Counter('count' if 'count' in r['kinds'] else 'foot' if 'foot' in r['kinds'] else 'search' for r in S)))
    for lbl, fn, vals in (('Dlvl', lambda r: dband(r['d']), ('1-4', '5-9', '10-14', '15-19', '20+')),
                          ('XL', lambda r: xband(r['xl']), ('1-7', '8-12', '13-17', '18+')),
                          ('time observed after', lambda r: obsband(r['obs_after']), ('300-999', '1000-2999', '3000+')),
                          ('digging tool in final inventory', lambda r: 'tool' if r['tool_dump'] else 'none' if r['tool_dump'] is not None else 'no dumplog', ('tool', 'none', 'no dumplog')),
                          ('heard', lambda r: 'counting' if 'count' in r['kinds'] else 'footsteps/search', ('counting', 'footsteps/search'))):
        out.append(f'  by {lbl}')
        for v in vals: out.append('    ' + line(v, [r for r in S if fn(r) == v]))
    roles = collections.Counter(r['role'] for r in S)
    out.append('  by role (>=15 known levels)')
    for ro, n in roles.most_common():
        if n >= 15: out.append('    ' + line(ro, [r for r in S if r['role'] == ro]))
open(sys.argv[1] if len(sys.argv) > 1 else '/dev/stdout', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
