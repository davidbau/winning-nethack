#!/usr/bin/env python3
"""Rates per 1,000 observed turns by group, account-resampled intervals. usage: cmds_analyze.py scan.jsonl labels.json OUT.json"""
import sys, json, collections, random, os
scan = [json.loads(l) for f in sys.argv[1].split(',') for l in open(f)]
lab = {os.path.basename(x[0]): x for x in json.load(open(sys.argv[2]))}
BANDS = ['1-4', '5-9', '10-14', '15-19', '20+']
acc = collections.defaultdict(lambda: {'T': collections.Counter(), 'c': collections.defaultdict(collections.Counter), 'fl': collections.defaultdict(collections.Counter), 'role': None, 'grp': None, 'first': {}})
for s in scan:
    L = lab.get(s['file'])
    if not L: continue
    a = acc[(L[1], L[2])]; a['role'] = L[4]; a['grp'] = L[1]
    for b, v in s['turns'].items(): a['T'][b] += v
    for k, d in s['cnt'].items():
        for b, v in d.items(): a['c'][k][b] += v
    for k, d in s['fl'].items():
        for b, v in d.items(): a['fl'][k][b] += v
    if s['firstT'] is not None and s['firstT'] <= 300:
        for k, (t, d) in s['first'].items():
            a['first'].setdefault(k, []).append(t)
G = ['ascended', 'near', 'other']
def rate(accs, key, bands=None, fl=False):
    bs = bands or BANDS
    n = sum(a['T'][b] for a in accs for b in bs)
    c = sum((a['fl'] if fl else a['c'])[key][b] for a in accs for b in bs)
    return 1000 * c / n if n else None, c, n
def boot(accs, key, bands=None, fl=False, reps=400):
    if not accs: return None
    random.seed(5); out = []
    for _ in range(reps):
        s = [random.choice(accs) for _ in accs]
        r = rate(s, key, bands, fl)[0]
        if r is not None: out.append(r)
    out.sort(); return (out[int(.05 * len(out))], out[int(.95 * len(out))]) if out else None
def share(accs, key):  # share of accounts with any use
    return sum(1 for a in accs if sum(a['c'][key].values()) > 0) / len(accs) if accs else None
res = {'accounts': {g: sum(1 for a in acc.values() if a['grp'] == g) for g in G},
       'turns': {g: sum(sum(a['T'].values()) for a in acc.values() if a['grp'] == g) for g in G}, 'rows': {}}
keys = sorted({k for a in acc.values() for k in a['c']})
fkeys = sorted({k for a in acc.values() for k in a['fl']})
for kind, ks, isfl in (('cmd', keys, False), ('farlook', fkeys, True)):
    for k in ks:
        row = {}
        for g in G:
            A = [a for a in acc.values() if a['grp'] == g]
            r, c, n = rate(A, k, fl=isfl)
            row[g] = {'rate': r, 'n': c, 'ci': boot(A, k, fl=isfl), 'acct_share': None if isfl else share(A, k),
                      'by_band': {b: (rate(A, k, [b], isfl)[0]) for b in BANDS}}
            fs = sorted(t for a in A for t in a['first'].get(k, []))
            row[g]['first_turn_median'] = fs[len(fs) // 2] if fs else None; row[g]['first_n'] = len(fs)
        res['rows'][(kind + ':' + k)] = row
# role-specific for the weapon items
roles = {}
for k in ('swap', 'swap_none', 'twoweap_on', 'twoweap_off', 'multishot', 'twohand_wield', 'no_ammo', 'shield_twohand_block'):
    for g in G:
        for role in sorted({a['role'] for a in acc.values()}):
            A = [a for a in acc.values() if a['grp'] == g and a['role'] == role]
            if len(A) < 4: continue
            r, c, n = rate(A, k)
            roles.setdefault(k, {}).setdefault(role, {})[g] = [round(r, 3) if r is not None else None, c, len(A)]
res['roles'] = roles
json.dump(res, open(sys.argv[3], 'w'), indent=1, default=str)
def f(x): return '  - ' if x is None else '%5.2f' % x
print(res['accounts'], {g: round(v / 1e6, 2) for g, v in res['turns'].items()})
print('%-26s %-22s %-22s %-22s' % ('signal (per 1k turns)', 'ascended', 'near', 'other'))
for k, row in sorted(res['rows'].items(), key=lambda kv: -((kv[1]['ascended']['rate'] or 0) / ((kv[1]['other']['rate'] or 1e-9) + 1e-9))):
    cells = []
    for g in G:
        r = row[g]; ci = r['ci']
        cells.append('%s [%s-%s] n=%d' % (f(r['rate']), f(ci[0]) if ci else '-', f(ci[1]) if ci else '-', r['n']))
    print('%-26s %s | %s | %s' % (k, *cells))

# per-account medians (robust to a few heavy accounts), min 3,000 observed turns
print('\nPer-account median rate per 1k turns (accounts with >=3000 observed turns) and share of accounts with any use')
out = {}
for k in keys + ['fl:' + x for x in fkeys]:
    cells = []; o = {}
    for g in G:
        A = [a for a in acc.values() if a['grp'] == g and sum(a['T'].values()) >= 3000]
        fl = k.startswith('fl:'); kk = k[3:] if fl else k
        rs = sorted(1000 * sum((a['fl'] if fl else a['c'])[kk].values()) / sum(a['T'].values()) for a in A)
        med = rs[len(rs) // 2] if rs else None
        used = sum(1 for r in rs if r > 0) / len(rs) if rs else None
        cells.append('%s used %3d%% (n=%d)' % (f(med), 100 * used, len(rs))); o[g] = [med, used, len(rs)]
    out[k] = o
    print('%-24s' % k, ' | '.join(cells))
json.dump(out, open(sys.argv[3].replace('.json', '-median.json'), 'w'), indent=1)
