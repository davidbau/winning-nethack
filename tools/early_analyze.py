#!/usr/bin/env python3
"""Early-game contrast, ascenders vs ordinary, first 15,000 turns.
usage: early_analyze.py 'e0.jsonl,e1.jsonl,e2.jsonl' labels.json xlog500.txt OUT.json   (runs on quadro)"""
import sys, json, collections, random, os, statistics
scans = [json.loads(l) for f in sys.argv[1].split(',') for l in open(f)]
lab = {x[0].split('/')[-1]: x for x in json.load(open(sys.argv[2]))}
xl = {}
for line in open(sys.argv[3], errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: xl[r['name'] + '-' + r['starttime']] = r
W = [(0, 2000), (2000, 5000), (5000, 10000), (10000, 15000)]
CK = ['2000', '5000', '10000', '15000']
BANDS = ['1-4', '5-9', '10-14']
G = ['ascended', 'other']
acc = {g: collections.defaultdict(lambda: {'turns': collections.Counter(), 'c': collections.defaultdict(collections.Counter), 'role': None, 'games': []}) for g in G}
for s in scans:
    L = lab.get(s['file'])
    if not L or L[1] not in G: continue
    a = acc[L[1]][L[2]]; a['role'] = L[4]
    for k, v in s['turns'].items(): a['turns'][k] += v
    for k, d in s['cnt'].items():
        for kb, v in d.items(): a['c'][k][kb] += v
    a['games'].append(s)
def wkeys(ws, bands=None):
    return ['%d|%s' % (w, b) for w in ws for b in (bands or BANDS + ['15+', 'x'])]
def T(a, ks): return sum(a['turns'][k] for k in ks)
def C(a, key, ks): return sum(a['c'][key][k] for k in ks)
def elig(g, ws, bands=None, mn=1000):
    ks = wkeys(ws, bands); return [a for a in acc[g].values() if T(a, ks) >= mn]
def rate(A, key, ks):
    n = sum(T(a, ks) for a in A); c = sum(C(a, key, ks) for a in A)
    return (1000 * c / n if n else None), c, n
def boot_ratio(A, B, key, ks, reps=300):
    random.seed(11); out = []
    for _ in range(reps):
        sa = [random.choice(A) for _ in A]; sb = [random.choice(B) for _ in B]
        ra = rate(sa, key, ks)[0]; rb = rate(sb, key, ks)[0]
        if ra is not None and rb: out.append(ra / rb)
    out.sort()
    return (out[int(.05 * len(out))], out[int(.95 * len(out)) - 1]) if len(out) > 20 else None
def boot_rate(A, key, ks, reps=300):
    random.seed(12); out = []
    for _ in range(reps):
        r = rate([random.choice(A) for _ in A], key, ks)[0]
        if r is not None: out.append(r)
    out.sort(); return (out[int(.05 * len(out))], out[int(.95 * len(out)) - 1]) if len(out) > 20 else None
keys = sorted({k for g in G for a in acc[g].values() for k in a['c']})
res = {'n_pieces': len(scans), 'rates': {}, 'pace': {}, 'surv': {}, 'miles': {}, 'roles': {}, 'prayer': {}, 'corpses': {}, 'deaths': {}}
WIN = {'0-2k': [0], '0-5k': [0, 1], '5-10k': [2], '10-15k': [3], '0-15k': [0, 1, 2, 3]}
MINT = int(os.environ.get('MINT', '1000'))
res['MINT'] = MINT
for wn, ws in WIN.items():
    ks = wkeys(ws)
    A = elig('ascended', ws, None, MINT); B = elig('other', ws, None, MINT)
    res['rates'][wn] = {'n_acc': [len(A), len(B)], 'ok': len(A) >= 30 and len(B) >= 30, 'rows': {}}
    if len(A) < 8 or len(B) < 8: continue
    for k in keys:
        ra, ca, na = rate(A, k, ks); rb, cb, nb = rate(B, k, ks)
        if ca + cb < 10: continue
        sh = lambda X: sum(1 for a in X if C(a, k, ks) > 0) / len(X)
        res['rates'][wn]['rows'][k] = {'asc': [ra, ca, boot_rate(A, k, ks)], 'ord': [rb, cb, boot_rate(B, k, ks)],
            'ratio': (ra / rb if rb else None), 'ci': boot_ratio(A, B, k, ks), 'share': [sh(A), sh(B)]}
# by Dlvl band over 0-15k
res['band'] = {}
for b in BANDS:
    ks = wkeys([0, 1, 2, 3], [b]); A = elig('ascended', [0, 1, 2, 3], [b], MINT); B = elig('other', [0, 1, 2, 3], [b], MINT)
    res['band'][b] = {'n_acc': [len(A), len(B)], 'rows': {}}
    if len(A) < 8 or len(B) < 8: continue
    for k in keys:
        ra, ca, _ = rate(A, k, ks); rb, cb, _ = rate(B, k, ks)
        if ca + cb < 10: continue
        res['band'][b]['rows'][k] = {'asc': ra, 'ord': rb, 'ratio': ra / rb if rb else None, 'ci': boot_ratio(A, B, k, ks)}
# pace: checkpoints from pieces observed there; maxD only for from-start pieces
def med(x):
    x = sorted(v for v in x if v is not None)
    return (statistics.median(x), x[len(x) // 4], x[3 * len(x) // 4], len(x)) if x else None
for g in G:
    res['pace'][g] = {}
    for c in CK:
        rows = []
        for a in acc[g].values():
            for s in a['games']:
                if c in s['ck']: rows.append((a, s))
        xp = [s['ck'][c][0] for a, s in rows]; hp = [s['ck'][c][2] for a, s in rows]; mh = [s['ck'][c][3] for a, s in rows]; ac = [s['ck'][c][4] for a, s in rows]
        md = [s['ckd'][c] for a, s in rows if s['firstT'] is not None and s['firstT'] <= 300 and c in s['ckd']]
        res['pace'][g][c] = {'XL': med(xp), 'maxHP': med(mh), 'AC': med(ac), 'maxDlvl_fromstart': med(md), 'accounts': len({id(a) for a, s in rows})}
# survivorship from xlog
cut = [2000, 5000, 10000, 15000]
for g in G:
    keysg = [s['file'][:-7] for a in acc[g].values() for s in a['games']]
    tr = [int(xl[k]['turns']) for k in keysg if k in xl]
    # one game may have several pieces: unique games
    uniq = {}
    for k in keysg:
        if k in xl: uniq[k] = int(xl[k]['turns'])
    tu = list(uniq.values())
    obs = {c: sum(1 for a in acc[g].values() for s in a['games'] if s['firstT'] is not None and s['firstT'] <= 300 and s['lastT'] is not None and s['lastT'] >= c) for c in cut}
    res['surv'][g] = {'games_with_xlog': len(tu), 'alive': {c: sum(1 for t in tu if t >= c) / len(tu) for c in cut} if tu else None,
                      'median_turns': statistics.median(tu) if tu else None,
                      'from_start_pieces_covering': obs, 'pieces': sum(len(a['games']) for a in acc[g].values())}
# milestones by cutoff: games from start (firstT<=300) covering cutoff
MS = {'minetown_izchak': ['izchak'], 'temple_entered': ['temple'], 'altar_use': ['altar_look', 'offer'], 'holy_water': ['holy_altar', 'hw_dip'],
      'marker_write': ['marker_write'], 'gift': ['gift'], 'shop_entered': ['shop_enter'], 'first_pray': ['pray_begin'],
      'gray_stone_picked': ['gray_pick'], 'fountain_quaffed': ['fountain_quaff'], 'elbereth': ['engrave_elb', 'elb_read']}
for c in (5000, 10000, 15000):
    res['miles'][c] = {}
    for m, ks in MS.items():
        row = {}
        for g in G:
            gm = [s for a in acc[g].values() for s in a['games'] if s['firstT'] is not None and s['firstT'] <= 300 and s['lastT'] >= c]
            acs = {a2 for a2 in acc[g] for s in acc[g][a2]['games'] if s in gm}
            ok = sum(1 for s in gm if any(k in s['first'] and s['first'][k][0] <= c for k in ks))
            row[g] = [ok, len(gm), len(acs)]
        res['miles'][c][m] = row
# xlog end-state achievements conditional on turns >= cutoff (end-state, not by-cutoff)
ACH = ['entered_the_gnomish_mines', 'entered_mine_town', 'entered_sokoban', 'obtained_the_sokoban_prize', 'obtained_the_luckstone_from_the_mines', 'entered_a_temple']
res['ach_end'] = {}
for g in G:
    uniq = {s['file'][:-7] for a in acc[g].values() for s in a['games'] if s['file'][:-7] in xl}
    res['ach_end'][g] = {}
    for c in (5000, 10000, 15000):
        U = [xl[k] for k in uniq if int(xl[k]['turns']) >= c]
        res['ach_end'][g][c] = {'n': len(U), **{a: sum(1 for r in U if a in r.get('achieveX', '')) / len(U) if U else None for a in ACH}}
# prayer
for g in G:
    P = []
    for a in acc[g].values():
        for s in a['games']:
            if s['firstT'] is not None and s['firstT'] <= 300 and s['pray']:
                P.append(s['pray'][0])
    allp = [p for a in acc[g].values() for s in a['games'] for p in s['pray'] if p[0] < 15000]
    low = [p for p in allp if p[2] is not None and p[3] and (p[2] < 6 or p[2] * 7 < p[3])]
    res['prayer'][g] = {'first_turn': med([p[0] for p in P]), 'first_Dlvl': med([p[1] for p in P]), 'first_hp_frac': med([p[2] / p[3] for p in P if p[2] is not None and p[3]]),
                        'prayers_in_15k': len(allp), 'low_hp_share': len(low) / len(allp) if allp else None, 'weak_share': sum(p[4] for p in allp) / len(allp) if allp else None,
                        'games_praying_from_start': len(P)}
    cc = collections.Counter()
    for a in acc[g].values():
        for s in a['games']: cc.update(s['corp'])
    res['corpses'][g] = cc.most_common(14)
# role/race mix
res['roles'] = {}
for g in G:
    rc = collections.Counter(a['role'] for a in acc[g].values())
    keysg = {s['file'][:-7] for a in acc[g].values() for s in a['games']}
    race = collections.Counter(xl[k]['race'] for k in keysg if k in xl)
    al = collections.Counter(xl[k]['align0'] for k in keysg if k in xl)
    res['roles'][g] = {'role_accounts': rc.most_common(), 'race_games': race.most_common(), 'align_games': al.most_common()}
# per-role contrast on key commands, 0-5k and 0-15k
KEY = ['travel', 'farlook', 'overview', 'callmon', 'swap', 'count', 'pray_begin', 'engrave_dust', 'kill']
res['byrole'] = {}
big = [r for r, n in collections.Counter(a['role'] for a in acc['ascended'].values()).items() if n >= 8]
for role in big:
    for wn in ('0-5k', '0-15k'):
        ks = wkeys(WIN[wn])
        A = [a for a in acc['ascended'].values() if a['role'] == role and T(a, ks) >= MINT]
        B = [a for a in acc['other'].values() if a['role'] == role and T(a, ks) >= MINT]
        if len(A) < 8 or len(B) < 8: continue
        res['byrole'].setdefault(role, {})[wn] = {'n_acc': [len(A), len(B)], **{k: [rate(A, k, ks)[0], rate(B, k, ks)[0]] for k in KEY}}
# early deaths from xlog (survivorship-biased): games <5000 turns by accounts in each group
names = {g: set(acc[g]) for g in G}
asc_all = names['ascended']
oth_only = names['other'] - asc_all
for gname, nm in (('ascender accounts', asc_all), ('ordinary accounts', oth_only)):
    d5 = collections.Counter(); n5 = 0; n = 0
    for k, r in xl.items():
        if r['name'] in nm:
            n += 1
            if int(r['turns']) < 5000:
                n5 += 1; dd = r['death']
                for pat in ('killed by', 'starved', 'choked', 'drowned', 'quit', 'escaped'):
                    pass
                d5[dd.split(',')[0][:40]] += 1
    res['deaths'][gname] = {'games_total': n, 'games_lt5000': n5, 'top': d5.most_common(14)}
res['acc_by_threshold'] = {str(m): {wn: [len(elig('ascended', ws, None, m)), len(elig('other', ws, None, m))] for wn, ws in WIN.items()} for m in (1000, 500, 200)}
json.dump(res, open(sys.argv[4], 'w'), indent=1, default=str)
print('ok', {g: len(acc[g]) for g in G})
