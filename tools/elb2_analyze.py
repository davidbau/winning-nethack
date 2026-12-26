#!/usr/bin/env python3
"""Elbereth by cohort from elb2_scan output.  usage: elb2_analyze.py 's0.jsonl,s1.jsonl,s2.jsonl' labels.json OUT.json [old 'e0.jsonl,e1.jsonl,e2.jsonl']
Cohorts from labels.json: ascended, near, other (ordinary).  Rates per 1,000 observed turns, accounts as the resampling unit."""
import sys, json, collections, random, statistics
scans = [json.loads(l) for f in sys.argv[1].split(',') for l in open(f)]
lab = {x[0].split('/')[-1]: x for x in json.load(open(sys.argv[2]))}
old = [json.loads(l) for f in sys.argv[4].split(',') for l in open(f)] if len(sys.argv) > 4 else []
G = ['ascended', 'near', 'other']
WN = ['0-5k', '5-10k', '10-15k', '15-30k', '30k+']
BANDS = ['1-4', '5-9', '10-14', '15-19', '20-25', '26+']
acc = {g: collections.defaultdict(lambda: {'turns': collections.Counter(), 'ev': collections.Counter(), 'pieces': 0, 'role': None}) for g in G}
EVS = []   # engraving events with piece context
for s in scans:
    L = lab.get(s['file'])
    if not L or L[1] not in G: continue
    a = acc[L[1]][L[2]]; a['role'] = L[4]; a['pieces'] += 1
    for k, v in s['turns'].items(): a['turns'][k] += v
    fl = s['flee']; rd = s['read']; pr = s['pray']
    firstpray = pr[0][0] if pr else None
    for e in s['ev']:
        T, D, XL, HP, MHP, AC, med, tool, full, canc, typed = e
        if canc: continue
        w = next((i for i, (lo, hi) in enumerate([(0, 5000), (5000, 10000), (10000, 15000), (15000, 30000), (30000, 10 ** 9)]) if lo <= T < hi), 4)
        b = '1-4' if D is None or D < 5 else '5-9' if D < 10 else '10-14' if D < 15 else '15-19' if D < 20 else '20-25' if D < 26 else '26+'
        a['ev']['%d|%s' % (w, b)] += 1
        frac = HP / MHP if HP is not None and MHP else None
        nxt = [t for t in fl if T <= t <= T + 10]; rdn = [t for t in rd if T <= t <= T + 5]
        pray_after = any(0 <= p[0] - T <= 40 for p in pr)
        EVS.append({'g': L[1], 'acct': L[2], 'file': s['file'], 'T': T, 'D': D, 'XL': XL, 'frac': frac, 'med': med, 'tool': tool, 'full': full,
                    'flee10': len(nxt), 'read5': len(rdn), 'pray40': pray_after, 'fromstart': (s['firstT'] or 9999) < 300, 'w': w, 'b': b,
                    'before_first_pray': (firstpray is None or T < firstpray), 'haspray': bool(pr)})
    a.setdefault('first', []).append((s['firstT'], min([e[0] for e in s['ev'] if not e[9]], default=None))) if s['ev'] else None

def keys(ws=None, bands=None):
    return ['%d|%s' % (w, b) for w in (ws if ws is not None else range(5)) for b in (bands or BANDS + ['x'])]
def tt(a, ks): return sum(a['turns'][k] for k in ks)
def cc(a, ks): return sum(a['ev'][k] for k in ks)
def elig(g, ks, mn=1000): return [a for a in acc[g].values() if tt(a, ks) >= mn]
def rate(A, ks):
    n = sum(tt(a, ks) for a in A); c = sum(cc(a, ks) for a in A)
    return (1000 * c / n if n else None), c, n
def boot(A, ks, reps=400, seed=5):
    random.seed(seed); out = []
    for _ in range(reps):
        r = rate([random.choice(A) for _ in A], ks)[0]
        if r is not None: out.append(r)
    out.sort(); return (round(out[int(.05 * len(out))], 3), round(out[int(.95 * len(out)) - 1], 3)) if len(out) > 20 else None
def bratio(A, B, ks, reps=400):
    random.seed(7); out = []
    for _ in range(reps):
        ra = rate([random.choice(A) for _ in A], ks)[0]; rb = rate([random.choice(B) for _ in B], ks)[0]
        if ra is not None and rb: out.append(ra / rb)
    out.sort(); return (round(out[int(.05 * len(out))], 2), round(out[int(.95 * len(out)) - 1], 2)) if len(out) > 20 else None
def med_rate(A, ks):
    r = [1000 * cc(a, ks) / tt(a, ks) for a in A if tt(a, ks) > 0]
    return round(statistics.median(r), 3) if r else None
res = {'n_pieces': len(scans), 'strata': {}, 'context': {}, 'old': {}}
STR = collections.OrderedDict([('all', keys())] + [(WN[i], keys([i])) for i in range(5)] + [('Dlvl ' + b, keys(None, [b])) for b in BANDS] +
                              [('0-15k', keys([0, 1, 2]))])
for name, ks in STR.items():
    row = {}
    for g in G:
        A = elig(g, ks)
        r, c, n = rate(A, ks) if A else (None, 0, 0)
        row[g] = {'accts': len(A), 'events': c, 'turns': n, 'pooled': None if r is None else round(r, 3), 'ci': boot(A, ks) if len(A) >= 8 else None,
                  'median_acct': med_rate(A, ks), 'share_any': round(sum(1 for a in A if cc(a, ks) > 0) / len(A), 3) if A else None}
    A, O, N = elig('ascended', ks), elig('other', ks), elig('near', ks)
    row['ratio_vs_other'] = bratio(A, O, ks) if len(A) >= 8 and len(O) >= 8 else None
    row['ratio_vs_near'] = bratio(A, N, ks) if len(A) >= 8 and len(N) >= 8 else None
    res['strata'][name] = row
# engraving context per cohort
def q(x, p):
    x = sorted(x); return x[int(p * (len(x) - 1))] if x else None
for g in G:
    E = [e for e in EVS if e['g'] == g]
    if not E: continue
    fr = [e['frac'] for e in E if e['frac'] is not None]
    c = {'n': len(E), 'accounts': len({e['acct'] for e in E}),
         'hp_le_third': round(sum(1 for f in fr if f <= 1 / 3) / len(fr), 3) if fr else None,
         'hp_le_half': round(sum(1 for f in fr if f <= .5) / len(fr), 3) if fr else None,
         'hp_median': round(statistics.median(fr), 2) if fr else None, 'n_hp': len(fr),
         'medium': dict(collections.Counter(e['med'] for e in E)),
         'full_text_share': round(sum(e['full'] for e in E) / len(E), 3),
         'flee10_share': round(sum(1 for e in E if e['flee10']) / len(E), 3),
         'read5_share': round(sum(1 for e in E if e['read5']) / len(E), 3),
         'pray_within_40_turns_share': round(sum(1 for e in E if e['pray40']) / len(E), 3),
         'XL_median': statistics.median([e['XL'] for e in E if e['XL']]) if any(e['XL'] for e in E) else None,
         'Dlvl_median': statistics.median([e['D'] for e in E if e['D']]),
         'tools': dict(collections.Counter((e['tool'] or '?').split(' (')[0][:34] for e in E if e['med'] != 'dust').most_common(8))}
    # emergency vs routine
    low = [e for e in E if e['frac'] is not None and e['frac'] <= 1 / 3]
    c['low_hp_n'] = len(low); c['low_hp_pray40'] = round(sum(1 for e in low if e['pray40']) / len(low), 3) if low else None
    # first engraving per piece (pieces starting from the start only)
    fs = collections.defaultdict(list)
    for e in E:
        if e['fromstart']: fs[e['file']].append(e['T'])
    f1 = [min(v) for v in fs.values()]
    c['first_turn_fromstart'] = {'n': len(f1), 'median': q(f1, .5), 'q1': q(f1, .25), 'q3': q(f1, .75)}
    # per piece with any engraving: count
    perp = collections.Counter(e['file'] for e in E)
    c['per_piece_with_any'] = {'n': len(perp), 'median': q(list(perp.values()), .5), 'q3': q(list(perp.values()), .75), 'max': max(perp.values())}
    # first engrave before first prayer, among pieces with both from start
    bp = collections.defaultdict(lambda: [None, None])
    for e in E:
        if e['haspray']:
            fl = bp[e['file']]; fl[0] = e['before_first_pray'] if fl[0] is None else (fl[0] or e['before_first_pray'])
    c['pieces_with_engrave_and_prayer'] = len(bp)
    c['pieces_first_engrave_before_first_prayer'] = sum(1 for v in bp.values() if v[0])
    res['context'][g] = c
# baseline flee rate: flee messages per 1,000 observed turns
fl = collections.defaultdict(lambda: [0, 0])
for s in scans:
    L = lab.get(s['file'])
    if not L or L[1] not in G: continue
    fl[L[1]][0] += len(s['flee']); fl[L[1]][1] += sum(s['turns'].values())
res['flee_baseline_per_1000'] = {g: round(1000 * v[0] / v[1], 2) if v[1] else None for g, v in fl.items()}
# old detectors on the first 15,000 turns
for g in G:
    pieces = [s for s in old if lab.get(s['file']) and lab[s['file']][1] == g]
    ct = collections.Counter(); T = 0; accs = collections.defaultdict(int); acct_all = set()
    for s in old:
        L = lab.get(s['file'])
        if not L or L[1] != g: continue
        T += sum(s['turns'].values()); acct_all.add(L[2])
        for k in ('engrave_elb', 'engrave_dust', 'elb_read'):
            n = sum(s['cnt'].get(k, {}).values()); ct[k] += n
            if n: accs[k + '_accts'] += 1; accs[k + '|' + L[2]] += 1
    res['old'][g] = {'pieces': len(pieces), 'observed_turns': T, 'engrave_elb': ct['engrave_elb'], 'engrave_dust': ct['engrave_dust'], 'elb_read': ct['elb_read'],
                     'accounts_with_old_elb': len({k.split('|')[1] for k in accs if k.startswith('engrave_elb|')}),
                     'old_elb_per_1000': round(1000 * ct['engrave_elb'] / T, 3) if T else None, 'dust_per_1000': round(1000 * ct['engrave_dust'] / T, 3) if T else None}
json.dump(res, open(sys.argv[3], 'w'), indent=1)
json.dump(EVS, open(sys.argv[3].replace('.json', '-events.json'), 'w'))
print('done', len(EVS), 'events')
