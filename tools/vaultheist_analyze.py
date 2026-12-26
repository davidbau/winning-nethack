#!/usr/bin/env python3
"""Tables for the first vault heist per game, from vaultheist_scan.py output (data/vaultheist-games.json.gz).
usage: vaultheist_analyze.py GAMES.json OUT.json OUT.md"""
import collections, gzip, json, random, statistics as st, sys
GF, OJ, OM = sys.argv[1:4]
G = json.load(gzip.open(GF) if GF.endswith('.gz') else open(GF))
random.seed(7)
GAP = 300; START = 300

def usable(g): return [p for p in g['pieces'] if p['layout'] in ('tty', 'curses') and p['status_ok'] and p['first_T'] is not None]

def runs(g):
    iv = sorted((p['first_T'], p['last_T']) for p in usable(g))
    out = []
    for a, b in iv:
        if out and a <= out[-1][1] + GAP: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out

def raw_heists(g):
    """pickups of 51+ gold, same level, gaps <= 15 turns, three or more distinct hero positions in one 2x2 block"""
    pk = sorted((tuple(x) if not isinstance(x, tuple) else x for p in usable(g) for x in p['pk']), key=lambda x: x[1])
    pk = [x for x in pk if x[4] >= 51]
    cls = []; cur = []
    for x in pk:
        if cur and (x[0] != cur[-1][0] or x[1] - cur[-1][1] > 15): cls.append(cur); cur = []
        cur.append(x)
    if cur: cls.append(cur)
    out = []
    for c in cls:
        pos = {tuple(x[5]) for x in c if x[5]}
        if len(pos) >= 3 and len(c) >= 3 and max(a for a, b in pos) - min(a for a, b in pos) <= 1 and max(b for a, b in pos) - min(b for a, b in pos) <= 1:
            out.append({'t0': c[0][1], 't1': c[-1][1], 'loc': c[0][0], 'd': c[0][2], 'xl': c[0][3], 'amt': sum(x[4] for x in c), 'n': len(c)})
    return out

def in_obs(g, t):
    return any(a <= t <= b for a, b in runs(g))

for g in G:
    g['runs'] = runs(g)
    g['raw_h'] = raw_heists(g)
    if g.get('has_ledger'): g['heists'] = [v for v in g['visits'] if in_obs(g, v['t0'])]; g['hsrc'] = 'ledger'
    else: g['heists'] = g['raw_h']; g['hsrc'] = 'raw'
    g['heists'].sort(key=lambda v: v['t0'])
    snd = {}
    for p in usable(g):
        for loc, t, nm, d, xl in p['snd']: snd[loc] = min(snd.get(loc, 10**9), t)
    g['first_snd'] = snd
    g['start_cov'] = bool(g['runs']) and g['runs'][0][0] <= START
    g['cens'] = g['runs'][0][1] if g['start_cov'] else None
    g['obs'] = sum(b - a for a, b in g['runs'])

def method(g, v):
    t0, loc = v['t0'], v['loc']
    ops = [t for p in usable(g) for l, t, x in p['open'] if l == loc and t0 - 1500 <= t <= t0 + 20]
    digs = [t for p in usable(g) for l, t, x in p['dig'] if l == loc and t0 - 300 <= t <= t0 + 20]
    gd = [t for p in usable(g) for l, t, x in p['guard'] if l == loc and t0 - 5 <= t <= t0 + 400]
    first_rec = min((p['first_T'] for p in usable(g)), default=None)
    if ops: return 'dug in (opening made in the wall)'
    if digs: return 'dug through the floor or wall'
    if any(a <= t0 <= a + 150 for a, b in g['runs']) and t0 - min(a for a, b in g['runs'] if a <= t0 <= b) < 150: return 'unknown (recording starts at the heist)'
    return 'no opening seen (teleported in, or opening made before this piece)'

def kept(g, v):
    gs = sorted((t, gg) for p in usable(g) for t, gg, loc in p['g'] if gg is not None)
    before = [gg for t, gg in gs if t < v['t0']]; after = [gg for t, gg in gs if v['t1'] + 400 <= t <= v['t1'] + 1500]
    if not before or not after: return None
    return (after[0] - before[-1]) >= 0.5 * v['amt']

rows = []
for g in G:
    if not g['heists'] or g['group'] == 'ordinary': continue
    v = g['heists'][0]
    fs = g['first_snd'].get(v['loc'])
    rows.append(dict(game=g['name'], start=g['start'], group=g['group'], role=g['role'], t0=v['t0'], d=v['d'], xl=v['xl'], amt=v['amt'], src=g['hsrc'],
                     method=method(g, v), kept=kept(g, v), before_sound=(fs is None or v['t0'] < fs), sound_known=fs is not None,
                     start_cov=g['start_cov'], n_heists=len(g['heists'])))

def quant(xs):
    xs = sorted(xs); n = len(xs)
    if not n: return None
    f = lambda p: xs[min(n - 1, int(round(p * (n - 1))))]
    return {'n': n, 'q1': f(.25), 'median': f(.5), 'q3': f(.75)}

def km_share(games, X):
    """Kaplan-Meier share with a first heist by turn X among start-covered games.  A game contributes an event at its
    first heist, or is censored at the end of its recording run from the start (the whole game when fully covered).
    Returns (events up to X, games at risk at turn 1, share)."""
    ev = []
    for g in games:
        h = g['heists'][0]['t0'] if g['heists'] else None
        if h is not None: ev.append((h, 1))
        else: ev.append((g['cens'], 0))
    ev.sort(key=lambda e: (e[0], -e[1]))
    S = 1.0; atrisk = len(ev); nev = 0
    for t, e in ev:
        if t > X: break
        if e: S *= 1 - 1 / atrisk; nev += 1
        atrisk -= 1
    return nev, len(ev), 1 - S, atrisk
def boot(fn, games, n=1500):
    by = collections.defaultdict(list)
    for g in games: by[g['name']].append(g)
    accs = list(by); v = []
    for _ in range(n):
        s = [g for a in random.choices(accs, k=len(accs)) for g in by[a]]
        r = fn(s)
        if r is not None: v.append(r)
    v.sort()
    return (v[int(.05 * len(v))], v[int(.95 * len(v))]) if v else (None, None)

out = {'cohort': {}, 'timing': {}, 'ever': {}, 'method': {}, 'depth': {}, 'ordinary': {}, 'validation': {}}
md = []
for grp in ('ascended', 'near'):
    GS = [g for g in G if g['group'] == grp]
    SC = [g for g in GS if g['start_cov']]
    out['cohort'][grp] = {'games': len(GS), 'start_covered': len(SC), 'with_heist_all': sum(1 for g in GS if g['heists']), 'with_heist_start_covered': sum(1 for g in SC if g['heists'])}
    # (1) timing in start-covered games
    ft = [g['heists'][0]['t0'] for g in SC if g['heists']]
    out['timing'][grp] = {'first_heist_turn_start_covered': quant(ft), 'first_heist_turn_all_recorded': quant([g['heists'][0]['t0'] for g in GS if g['heists']])}
    by = {}
    for X in (5000, 10000, 20000, 40000):
        n, d, sh, risk = km_share(SC, X)
        lo, hi = boot(lambda s: km_share(s, X)[2] if s else None, SC)
        by[X] = {'heists_by_X': n, 'games': d, 'still_at_risk_after_X': risk, 'share': sh, 'lo': lo, 'hi': hi}
    out['timing'][grp]['by_turn_start_covered'] = by
    # (2) all games with a heist, with time observed
    out['timing'][grp]['all_with_heist'] = [{'game': g['name'], 'start': g['start'], 't0': g['heists'][0]['t0'], 'observed_share': round(g['obs'] / g['game_turns'], 2) if g['game_turns'] else None} for g in GS if g['heists']]
    # (3) ever
    cov = [g for g in GS if g['game_turns'] and g['obs'] / g['game_turns'] >= .8]
    lb = sum(1 for g in GS if g['heists']) / len(GS)
    adj = (lambda s: (lambda a: sum(1 for g in a if g['heists']) / len(a) if a else None)([g for g in s if g['game_turns'] and g['obs'] / g['game_turns'] >= .8]))
    lo, hi = boot(adj, GS)
    # complete-start estimate: KM at the last turn most games reach
    out['ever'][grp] = {'games': len(GS), 'lower_bound': lb, 'covered80_games': len(cov), 'covered80_share': adj(GS), 'covered80_lo': lo, 'covered80_hi': hi,
                        'start_covered_by_40000': by[40000]['share'], 'start_covered_by_40000_n': by[40000]['still_at_risk_after_X']}
    R = [r for r in rows if r['group'] == grp]
    out['method'][grp] = dict(collections.Counter(r['method'] for r in R))
    out['depth'][grp] = {'dlvl1_4': sum(1 for r in R if r['d'] and r['d'] <= 4), 'dlvl5_9': sum(1 for r in R if r['d'] and 5 <= r['d'] <= 9), 'dlvl10_plus': sum(1 for r in R if r['d'] and r['d'] >= 10), 'median_dlvl': st.median([r['d'] for r in R if r['d']]), 'median_xl': st.median([r['xl'] for r in R if r['xl']]),
                        'gold_median': st.median([r['amt'] for r in R]), 'gold_q1_q3': [quant([r['amt'] for r in R])['q1'], quant([r['amt'] for r in R])['q3']],
                        'kept_share': (lambda k: sum(k) / len(k) if k else None)([r['kept'] for r in R if r['kept'] is not None]),
                        'before_sound': sum(1 for r in R if r['before_sound'] and r['sound_known'] is False), 'sound_known': sum(1 for r in R if r['sound_known'])}
# (4) per vault level heard, same raw-only definition in all three groups
def levels_heard(g):
    out_ = []
    for loc, te in g['first_snd'].items():
        obs = 0
        for p in usable(g):
            pass
        out_.append((loc, te))
    return out_
def level_rate(grp, which):
    n = h = 0; per = collections.defaultdict(lambda: [0, 0])
    for g in G:
        if g['group'] != grp: continue
        hs = g['raw_h'] if which == 'raw' else g['heists']
        for loc, te in g['first_snd'].items():
            obs = sum(max(0, min(b, te + 6000) - max(a, te)) for a, b in g['runs'])
            hit = any(v['loc'] == loc and v['t0'] >= te - 6000 and v['t0'] <= te + 6000 for v in hs)
            if hit or obs >= 300:
                n += 1; h += hit; per[g['name']][0] += hit; per[g['name']][1] += 1
    return h, n, per
for grp in ('ascended', 'near', 'ordinary'):
    h, n, per = level_rate(grp, 'raw')
    accs = list(per)
    bs = []
    for _ in range(1500):
        pick = random.choices(accs, k=len(accs)); a = sum(per[x][0] for x in pick); b = sum(per[x][1] for x in pick)
        if b: bs.append(a / b)
    bs.sort()
    out['ordinary'][grp] = {'vault_levels_heard_decidable': n, 'raw_detector_heists': h, 'rate': h / n if n else None, 'lo': bs[int(.05 * len(bs))] if bs else None, 'hi': bs[int(.95 * len(bs))] if bs else None, 'accounts': len(accs)}
# validation of the raw detector against the ledger on ascender and near games
tp = fp = fn = 0
for g in G:
    if not g.get('has_ledger'): continue
    L = {(v['loc']) for v in g['heists']}; Rr = {(v['loc']) for v in g['raw_h']}
    tp += len(L & Rr); fp += len(Rr - L); fn += len(L - Rr)
out['validation']['raw_vs_ledger'] = {'both': tp, 'raw_only': fp, 'ledger_only': fn}
# figure input
SCa = [g for g in G if g['group'] == 'ascended' and g['start_cov']]
fa = quant([g['heists'][0]['t0'] for g in SCa if g['heists']])
GSa = [g for g in G if g['group'] == 'ascended']; GSn = [g for g in G if g['group'] == 'near']
both_start = [g for g in G if g['group'] in ('ascended', 'near') and g['start_cov']]
fb = quant([g['heists'][0]['t0'] for g in both_start if g['heists']])
out['figure_input'] = {'ascenders_start_covered': fa, 'ascenders_and_near_start_covered': fb,
                       'share_estimate_ascenders': out['ever']['ascended']['covered80_share'], 'share_lower_bound_ascenders': out['ever']['ascended']['lower_bound']}
json.dump(out, open(OJ, 'w'), indent=1, default=str)
json.dump(rows, open(OJ.replace('summary', 'rows'), 'w'))
print(json.dumps({k: out[k] for k in ('cohort', 'figure_input', 'validation', 'ordinary')}, indent=1, default=str))
print(json.dumps(out['timing'], indent=0, default=str)[:3000].replace('"all_with_heist"', 'AWH'))
print(out['ever']); print(out['method']); print(out['depth'])

# Kaplan-Meier quantiles (turn at which the share first reaches 25, 50, 75%) and the spot checks
def km_curve(games):
    ev = sorted(((g['heists'][0]['t0'], 1) if g['heists'] else (g['cens'], 0) for g in games), key=lambda e: (e[0], -e[1]))
    S = 1.0; atrisk = len(ev); curve = []
    for t, e in ev:
        if e: S *= 1 - 1 / atrisk; curve.append((t, 1 - S))
        atrisk -= 1
    return curve
def km_q(games, p):
    for t, c in km_curve(games):
        if c >= p: return t
    return None
def km_q_boot(games, p):
    by = collections.defaultdict(list)
    for g in games: by[g['name']].append(g)
    accs = list(by); v = []
    for _ in range(800):
        s = [g for a in random.choices(accs, k=len(accs)) for g in by[a]]
        q = km_q(s, p)
        v.append(q if q is not None else 10**6)
    v.sort(); return v[int(.05 * len(v))], v[int(.95 * len(v))]
kmq = {}
for lbl, grp in (('ascended', ('ascended',)), ('near', ('near',)), ('both', ('ascended', 'near'))):
    SC = [g for g in G if g['group'] in grp and g['start_cov']]
    kmq[lbl] = {'n_games': len(SC), 'q25': km_q(SC, .25), 'median': km_q(SC, .5), 'q75': km_q(SC, .75), 'median_90ci': km_q_boot(SC, .5),
                'curve_5k_10k_20k_40k': [round(km_share(SC, X)[2], 3) for X in (5000, 10000, 20000, 40000)]}
out['km_quantiles'] = kmq
out['figure_input']['km'] = kmq['ascended']
json.dump(out, open(OJ, 'w'), indent=1, default=str)
print('KM', json.dumps(kmq))
rnd = random.Random(3)
hs = [(g, g['heists'][0]) for g in G if g['group'] != 'ordinary' and g['heists']]
print('SPOT heists')
for g, v in rnd.sample(hs, 15):
    pk = [x for p in usable(g) for x in p['pk'] if x[0] == v['loc'] and v['t0'] - 2 <= x[1] <= v['t0'] + 20]
    op = [(t, x) for p in usable(g) for l, t, x in p['open'] if l == v['loc'] and v['t0'] - 1500 <= t <= v['t0'] + 20]
    print(g['name'], g['group'], 'T', v['t0'], 'dlvl', v['d'], 'amt', v['amt'], g['hsrc'], '|', [(x[1], x[7]) for x in pk[:3]], '| open', op[:1])
print('SPOT sounds, no heist, observed >= 1500 turns after the sound')
cand = []
for g in G:
    if g['group'] == 'ordinary': continue
    for loc, te in g['first_snd'].items():
        obs = sum(max(0, min(b, te + 6000) - max(a, te)) for a, b in g['runs'])
        if obs >= 1500 and not any(v['loc'] == loc for v in g['heists']) and not any(l == loc for p in usable(g) for l, t, x in p['open']):
            cand.append((g, loc, te, obs))
print(len(cand), 'candidate levels')
for g, loc, te, obs in rnd.sample(cand, 10):
    pk = [(x[1], x[4], x[5]) for p in usable(g) for x in p['pk'] if x[0] == loc and te <= x[1] <= te + 6000]
    print(g['name'], g['group'], 'loc', loc, 'sound T', te, 'observed', obs, 'pickups on level after sound', pk[:6])
