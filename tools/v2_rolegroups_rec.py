#!/usr/bin/env python3
"""Role-group contrasts from the ttyrec scans: whole-game command rates (cmds scan: asc / near / ordinary) and first-15,000-turn
rates and pace (early scan: asc / ordinary). usage: rolegroups_rec.py SCANDIR OUT.json   (SCANDIR holds cmds/ early/ altar2/)"""
import os, sys, json, collections, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rolegroups_lib import *
D, OUT = sys.argv[1], sys.argv[2]
lab = {os.path.basename(x[0]): x for x in json.load(open(os.path.join(D, 'cmds/labels.json')))}
KIND = {'ascended': 'asc', 'near': 'near', 'other': 'oth'}
res = {'variant': VARIANT, 'groups': {g: rs for g, rs in GROUPS.items()}}

def new(): return {'T': collections.Counter(), 'c': collections.defaultdict(collections.Counter), 'fl': collections.defaultdict(collections.Counter),
                   'role': None, 'first': {}, 'pieces': 0}
# ---- whole-game rates
acc = collections.defaultdict(new)
for i in range(3):
    for l in open(os.path.join(D, f'cmds/scan{i}.jsonl')):
        s = json.loads(l); L = lab.get(s['file'])
        if not L: continue
        a = acc[(KIND[L[1]], L[2])]; a['role'] = L[4]; a['pieces'] += 1
        for b, v in s['turns'].items(): a['T'][b] += v
        for k, d in s['cnt'].items():
            for b, v in d.items(): a['c'][k][b] += v
        for k, d in s['fl'].items():
            for b, v in d.items(): a['fl'][k][b] += v
def rate(A, k, fl=False):
    n = sum(sum(a['T'].values()) for a in A); c = sum(sum((a['fl'] if fl else a['c'])[k].values()) for a in A)
    return (1000 * c / n if n else None)
def per_acc_median(A, k, minT=2000):
    v = [1000 * sum(a['c'][k].values()) / sum(a['T'].values()) for a in A if sum(a['T'].values()) >= minT]
    return (statistics.median(v), len(v)) if v else (None, 0)
def accrates(A, k, minT=2000):
    return [1000 * sum(a['c'][k].values()) / sum(a['T'].values()) for a in A if sum(a['T'].values()) >= minT]
def share(A, k, minT=2000):
    E = [a for a in A if sum(a['T'].values()) >= minT]
    return sum(1 for a in E if sum(a['c'][k].values()) > 0) / len(E) if E else None
CMD = ['travel', 'farlook', 'swap', 'twoweap_on', 'pickup_menu', 'overview', 'callmon', 'count', 'pray', 'kick', 'apply_prompt']
whole = {}
for g in list(GROUPS):
    whole[g] = {}
    for k in ('asc', 'near', 'oth'):
        A = [a for (kk, nm), a in acc.items() if kk == k and ROLE2G.get(a['role']) == g]
        cell = {'accounts': len(A), 'turns': sum(sum(a['T'].values()) for a in A), 'rows': {}}
        for c in CMD:
            if c not in set(x for a in A for x in a['c']): continue
            def st(s, c=c):
                n = sum(sum(a['T'].values()) for a in s)
                return 1000 * sum(sum(a['c'][c].values()) for a in s) / n if n else None
            med, nm_ = per_acc_median(A, c)
            cell['rows'][c] = {'rate': rate(A, c), 'ci': boot(A, st), 'median_acc': med, 'n_med': nm_, 'share': share(A, c),
                               'median_ci': boot(accrates(A, c), lambda s2: statistics.median(s2)) if nm_ else None}
        # farlook targets
        cell['farlook'] = {t: {'rate': rate(A, t, True), 'ci': boot(A, lambda s, t=t: 1000 * sum(sum(a['fl'][t].values()) for a in s) / max(1, sum(sum(a['T'].values()) for a in s)))}
                           for t in ('floor_obj', 'priest', 'peaceful', 'altar', 'shk', 'trap') if any(a['fl'][t] for a in A)}
        whole[g][k] = cell
res['whole_game'] = whole
# ratios asc/oth with account-resampled interval (independent resample of both)
import random
def ratio_ci(A, B, c, reps=1000):
    if len(A) < MINACC or len(B) < MINACC: return None
    rnd = random.Random(3); out = []
    def r(s):
        n = sum(sum(a['T'].values()) for a in s)
        return sum(sum(a['c'][c].values()) for a in s) / n if n else None
    for _ in range(reps):
        x = r([A[rnd.randrange(len(A))] for _ in A]); y = r([B[rnd.randrange(len(B))] for _ in B])
        if x is not None and y: out.append(x / y)
    out.sort()
    return (out[int(.05 * len(out))], out[int(.95 * len(out)) - 1]) if len(out) > 50 else None
rat = {}
for g in list(GROUPS) + ['All']:
    rat[g] = {}
    for c in CMD:
        A = [a for (k, nm), a in acc.items() if k == 'asc' and (g == 'All' or ROLE2G.get(a['role']) == g)]
        B = [a for (k, nm), a in acc.items() if k == 'oth' and (g == 'All' or ROLE2G.get(a['role']) == g)]
        ra, rb = rate(A, c), rate(B, c)
        xa, xb = accrates(A, c), accrates(B, c)
        ma = statistics.median(xa) if xa else None; mb = statistics.median(xb) if xb else None
        mci = None
        if len(xa) >= MINACC and len(xb) >= MINACC:
            rnd = random.Random(9); o = []
            for _ in range(400):
                u = statistics.median([xa[rnd.randrange(len(xa))] for _ in xa]); w = statistics.median([xb[rnd.randrange(len(xb))] for _ in xb])
                if w > 0: o.append(u / w)
            o.sort(); mci = (o[int(.05 * len(o))], o[int(.95 * len(o)) - 1]) if len(o) > 50 else None
        rat[g][c] = {'asc': ra, 'oth': rb, 'ratio': (ra / rb) if ra is not None and rb else None, 'ci': ratio_ci(A, B, c), 'n_acc': [len(A), len(B)],
                     'med_asc': ma, 'med_oth': mb, 'med_ratio': (ma / mb) if ma is not None and mb else None, 'med_ratio_ci': mci,
                     'n_med': [len(xa), len(xb)], 'share_asc': share(A, c), 'share_oth': share(B, c)}
res['ratio_asc_vs_ordinary'] = rat

# ---- early windows
ea = collections.defaultdict(lambda: {'T': collections.Counter(), 'c': collections.defaultdict(collections.Counter), 'role': None, 'ck': collections.defaultdict(list), 'pray': [], 'first': []})
for i in range(3):
    for l in open(os.path.join(D, f'early/e{i}.jsonl')):
        s = json.loads(l); L = lab.get(s['file'])
        if not L or L[1] == 'near': continue
        a = ea[(KIND[L[1]], L[2])]; a['role'] = L[4]
        for k, v in s['turns'].items(): a['T'][k] += v
        for k, d in s['cnt'].items():
            for kb, v in d.items(): a['c'][k][kb] += v
        for c, v in s['ck'].items(): a['ck'][c].append(v)
        a['pray'] += [p for p in s['pray'] if p[0] < 15000]
        for k, v in s['first'].items(): pass
WIN = {'0-5k': [0, 1], '5-15k': [2, 3], '0-15k': [0, 1, 2, 3]}
BANDS = ['1-4', '5-9', '10-14', '15+', 'x']
def ks_(ws): return ['%d|%s' % (w, b) for w in ws for b in BANDS]
def Tt(a, ks): return sum(a['T'][k] for k in ks)
def Cc(a, c, ks): return sum(a['c'][c][k] for k in ks)
ECMD = ['travel', 'farlook', 'swap', 'pickup_menu', 'bought', 'sold', 'engrave_dust', 'hungry_msg', 'weak_msg', 'faint_msg', 'marker_write', 'hw_dip', 'holy_altar', 'offer', 'altar_look', 'fountain_dip', 'pray_begin', 'kill', 'count']
early = {}
for g in list(GROUPS) + ['All']:
    early[g] = {}
    for wn, ws in WIN.items():
        ks = ks_(ws); early[g][wn] = {}
        for k in ('asc', 'oth'):
            A = [a for (kk, nm), a in ea.items() if kk == k and (g == 'All' or ROLE2G.get(a['role']) == g) and Tt(a, ks) >= 1000]
            cell = {'accounts': len(A), 'turns': sum(Tt(a, ks) for a in A), 'rows': {}}
            for c in ECMD:
                def st(s, c=c):
                    n = sum(Tt(a, ks) for a in s)
                    return 1000 * sum(Cc(a, c, ks) for a in s) / n if n else None
                v = st(A) if A else None
                cell['rows'][c] = {'rate': v, 'ci': boot(A, st), 'share': (sum(1 for a in A if Cc(a, c, ks) > 0) / len(A)) if A else None}
            early[g][wn][k] = cell
res['early'] = early
# pace and prayer
pace = {}
for g in list(GROUPS) + ['All']:
    pace[g] = {}
    for k in ('asc', 'oth'):
        pace[g][k] = {}
        for c in ('2000', '5000', '10000', '15000'):
            rows = [(nm, v) for (kk, nm), a in ea.items() if kk == k and (g == 'All' or ROLE2G.get(a['role']) == g) for v in a['ck'].get(c, [])]
            accs = {nm for nm, _ in rows}
            if not rows: pace[g][k][c] = None; continue
            col = lambda j: sorted(v[j] for _, v in rows if v[j] is not None)
            md = lambda x: x[len(x) // 2] if x else None
            pace[g][k][c] = {'n': len(rows), 'acc': len(accs), 'XL': md(col(0)), 'maxHP': md(col(3)), 'AC': md(col(4)), 'thin': len(accs) < MINACC}
res['pace'] = pace
pr = {}
for g in list(GROUPS) + ['All']:
    pr[g] = {}
    for k in ('asc', 'oth'):
        P = [(nm, p) for (kk, nm), a in ea.items() if kk == k and (g == 'All' or ROLE2G.get(a['role']) == g) for p in a['pray']]
        low = [1 for _, p in P if p[2] is not None and p[3] and (p[2] < 6 or p[2] * 7 < p[3])]
        weak = [1 for _, p in P if p[4]]
        pr[g][k] = {'prayers': len(P), 'acc': len({nm for nm, _ in P}), 'low_hp_share': len(low) / len(P) if P else None, 'weak_share': len(weak) / len(P) if P else None,
                    'thin': len({nm for nm, _ in P}) < MINACC}
res['prayer'] = pr

# ---- per-game coverage (firsts), altar offers
raw = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'firsts-raw.json')))
KC = {'ascended': 'asc', 'near': 'near'}
def span(r): return sum(b - a for a, b in r['pieces'] if a is not None and b is not None)
fg = {}
for g in list(GROUPS) + ['All']:
    fg[g] = {}
    for k in ('asc', 'near'):
        rows = [r for r in raw if KC[r['kind']] == k and (g == 'All' or ROLE2G.get(r['role']) == g)]
        cov = [r for r in rows if r['turns'] and span(r) >= .5 * r['turns']]
        out = {'games': len(rows), 'well_covered': len(cov), 'acc': len({r['account'] for r in cov})}
        for nm, evs in (('holy_water', ('hw_altar', 'hw_dipwater')), ('marker_scroll', ('write_scroll',)), ('polypile_hard', ('shudder',)),
                        ('polypile_union', ('shudder', 'zap_after_drops'))):
            def st(s, evs=evs):
                return sum(1 for r in s if any(e in r['ev'] for e in evs)) / len(s) if s else None
            U = collections.defaultdict(list)
            for r in cov: U[r['account']].append(r)
            Ul = list(U.values())
            def stu(s, evs=evs):
                allr = [r for u in s for r in u]
                return sum(1 for r in allr if any(e in r['ev'] for e in evs)) / len(allr) if allr else None
            out[nm] = {'share': st(cov), 'ci': boot(Ul, stu), 'n': sum(1 for r in cov if any(e in r['ev'] for e in evs))}
        fg[g][k] = out
res['firsts'] = fg
off = collections.defaultdict(lambda: collections.Counter()); firstoff = collections.defaultdict(list)
games = collections.defaultdict(lambda: {'n': 0, 'first': None, 'role': None, 'kind': None, 'name': None})
for l in open(os.path.join(D, 'altar2/offers.jsonl')):
    o = json.loads(l); k = (o['game'], o['start']); g_ = games[k]; g_['n'] += 1; g_['role'] = o['role']; g_['kind'] = KC.get(o['kind'], o['kind']); g_['name'] = o['game']
    g_['first'] = o['t'] if g_['first'] is None else min(g_['first'], o['t'])
al = {}
for g in list(GROUPS) + ['All']:
    al[g] = {}
    for k in ('asc', 'near'):
        rows = [r for r in games.values() if r['kind'] == k and (g == 'All' or ROLE2G.get(r['role']) == g)]
        cov = [r for r in raw if KC[r['kind']] == k and (g == 'All' or ROLE2G.get(r['role']) == g) and r['turns'] and span(r) >= .5 * r['turns']]
        covk = {(r['account'], r['start']) for r in cov}
        U = collections.defaultdict(list)
        for r in cov: U[r['account']].append(1 if (r['account'], r['start']) in games else 0)
        Ul = list(U.values())
        stp = lambda s: sum(sum(u) for u in s) / sum(len(u) for u in s)
        fo = sorted(r['first'] for r in rows if r['first'] is not None)
        ns = sorted(r['n'] for r in rows)
        al[g][k] = {'games_with_offering': len(rows), 'well_covered': len(cov), 'share_cov_with_offering': stp(Ul) if Ul else None, 'ci': boot(Ul, stp),
                    'first_offer_turn_med': fo[len(fo) // 2] if fo else None, 'offers_median_per_game': ns[len(ns) // 2] if ns else None,
                    'acc_with_offering': len({r['name'] for r in rows})}
res['altar'] = al

# ---- pet thefts
thefts = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'petshop-thefts.json')))
role_of = {(r['name'], r['starttime']): r['role'] for r in cohort()}
pt = {}
for g in list(GROUPS) + ['All']:
    pt[g] = {}
    for k in ('asc', 'near'):
        T_ = [t for t in thefts if KC[t['kind']] == k and t.get('theft')]
        T_ = [t for t in T_ if (g == 'All' or ROLE2G.get(role_of.get(tuple(t['game'].split('|')), ''), None) == g)]
        recgames = [r for r in raw if KC[r['kind']] == k and (g == 'All' or ROLE2G.get(r['role']) == g)]
        pt[g][k] = {'thefts': len(T_), 'games_with_theft': len({t['game'] for t in T_}), 'recorded_games': len(recgames),
                    'med_xl': statistics.median([t['xl'] for t in T_ if t.get('xl') is not None]) if T_ else None}
res['pet_thefts'] = pt
json.dump(res, open(OUT, 'w'), indent=1, default=str)
print('ok', {g: {k: v['accounts'] for k, v in whole[g].items()} for g in whole})
