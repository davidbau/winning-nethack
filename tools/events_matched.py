#!/usr/bin/env python3
"""Depth-matched comparison of ascenders and near-ascenders.

usage (on the machine that has the event tables):
    events_matched.py EVENTS_DIR PIECES_JSON OUT_JSON [--reps N]

Observed time per Dlvl band comes from the Dlvl stamp on each message of each recording piece.
Rate ratio is a Mantel-Haenszel pooled ratio over Dlvl bands; intervals resample accounts.
"""
import collections, glob, json, os, random, re, sys

BANDS = [(1, 4), (5, 9), (10, 14), (15, 19), (20, 24), (25, 29), (30, 99)]
NAMES = ['1-4', '5-9', '10-14', '15-19', '20-24', '25-29', '30+']
MINT = 300
# first-pass tricks replaced by the second pass (events_fix.py)
REPLACED = {'troll_tin', 'pet_trip', 'pet_picks_up', 'food_misses_pet', 'pet_catches', 'gray_stone_kick_thump', 'vault_opening', 'vault_guard'}
# prompt and inventory style tricks where every row is a real action
KEEP_ALL = {'write_prompt', 'genocide_prompt', 'wish_prompt', 'name_prompt', 'drop_item', 'gold_pickup', 'drop_norm', 'gray_stone_pickup'}  # observed turns in a band for a game to count as supported in it


def band(d):
    for i, (lo, hi) in enumerate(BANDS):
        if lo <= d <= hi: return i
    return len(BANDS) - 1


def piece_time(path):
    """observed turns per band from the (turn, Dlvl) points of one piece"""
    pts = []
    for l in open(path):
        try: e = json.loads(l)
        except ValueError: continue
        if e.get('k') == 'm' and e.get('t') is not None and e.get('d') is not None:
            if not pts or pts[-1] != (e['t'], e['d']): pts.append((e['t'], e['d']))
    T = [0.0] * len(BANDS)
    for (t0, d0), (t1, d1) in zip(pts, pts[1:]):
        if t1 < t0 or t1 - t0 > 5000: continue
        if band(d0) == band(d1): T[band(d0)] += t1 - t0
        else:
            T[band(d0)] += (t1 - t0) / 2; T[band(d1)] += (t1 - t0) / 2
    return T


def main():
    ev_dir, pieces_json, out = sys.argv[1:4]
    reps = int(sys.argv[sys.argv.index('--reps') + 1]) if '--reps' in sys.argv else 300
    G = json.load(open(pieces_json))
    games = []
    for g in G:
        raws = [os.path.join(ev_dir, 'raw', p['file'] + ('' if p['file'].endswith('.jsonl') else '.jsonl')) for p in g['pieces']]
        T = [0.0] * len(BANDS)
        for r in raws:
            if os.path.exists(r):
                for i, v in enumerate(piece_time(r)): T[i] += v
        E = collections.defaultdict(lambda: [0] * len(BANDS))
        first = {}
        lastt = {}
        evs = []
        for sub in ('tab', 'fix', 'more'):
            fp = os.path.join(ev_dir, sub, g['game'] + '.jsonl')
            if os.path.exists(fp):
                for l in open(fp):
                    e = json.loads(l)
                    if sub == 'tab' and e['trick'] in REPLACED: continue
                    evs.append(e)
        evs.sort(key=lambda e: (e['trick'], e['t'] if e.get('t') is not None else -1))
        for e in evs:
            if e.get('t') is None or e.get('d') is None: continue
            k = e['trick']
            if k not in KEEP_ALL and k in lastt and 0 <= e['t'] - lastt[k] <= 3: continue
            lastt[k] = e['t']
            E[k][band(e['d'])] += 1
            if k not in first or e['t'] < first[k][0]: first[k] = (e['t'], e['d'])
        start = min((p['first_T'] for p in g['pieces'] if p['first_T'] is not None), default=None)
        games.append(dict(game=g['game'], acct=g['name'], kind=g['kind'], T=T, E=E, first=first,
                          from_start=start is not None and start <= 100))
    tricks = sorted({t for g in games for t in g['E']})
    json.dump({'tricks': tricks}, open(out + '.tricks', 'w'))

    def pooled(sel_a, sel_n, trick):
        num = den = 0.0
        for b in range(len(BANDS)):
            a = sum(g['E'][trick][b] for g in sel_a if trick in g['E'])
            c = sum(g['E'][trick][b] for g in sel_n if trick in g['E'])
            t1 = sum(g['T'][b] for g in sel_a); t0 = sum(g['T'][b] for g in sel_n)
            if t1 + t0 == 0: continue
            num += a * t0 / (t1 + t0); den += c * t1 / (t1 + t0)
        return num / den if den > 0 else None

    A = [g for g in games if g['kind'] == 'ascended']; N = [g for g in games if g['kind'] == 'near']
    accA = collections.defaultdict(list); accN = collections.defaultdict(list)
    for g in A: accA[g['acct']].append(g)
    for g in N: accN[g['acct']].append(g)
    ka, kn = list(accA), list(accN)
    rng = random.Random(7)
    boot = []
    for _ in range(reps):
        sa = [g for a in rng.choices(ka, k=len(ka)) for g in accA[a]]
        sn = [g for a in rng.choices(kn, k=len(kn)) for g in accN[a]]
        boot.append((sa, sn))
    res = {'games': {'ascended': len(A), 'near': len(N)},
           'observed_turns_by_band': {k: {NAMES[i]: round(sum(g['T'][i] for g in S)) for i in range(len(BANDS))} for k, S in (('ascended', A), ('near', N))},
           'games_supported_by_band': {k: {NAMES[i]: sum(1 for g in S if g['T'][i] >= MINT) for i in range(len(BANDS))} for k, S in (('ascended', A), ('near', N))},
           'tricks': {}}
    for tr in tricks:
        tot = {k: sum(sum(g['E'][tr]) for g in S if tr in g['E']) for k, S in (('ascended', A), ('near', N))}
        if tot['ascended'] + tot['near'] < 30: continue
        row = {'events': tot}
        pt = pooled(A, N, tr)
        row['mh_ratio'] = round(pt, 3) if pt else None
        bs = sorted(v for v in (pooled(sa, sn, tr) for sa, sn in boot) if v)
        row['ci95'] = [round(bs[int(len(bs) * .025)], 3), round(bs[int(len(bs) * .975) - 1], 3)] if len(bs) > 20 else None
        row['bands'] = {}
        for i, nm in enumerate(NAMES):
            ea = sum(g['E'][tr][i] for g in A if tr in g['E']); en = sum(g['E'][tr][i] for g in N if tr in g['E'])
            ta = sum(g['T'][i] for g in A); tn = sum(g['T'][i] for g in N)
            ga = sum(1 for g in A if g['T'][i] >= MINT); gn = sum(1 for g in N if g['T'][i] >= MINT)
            sa_ = sum(1 for g in A if g['T'][i] >= MINT and tr in g['E'] and g['E'][tr][i] > 0)
            sn_ = sum(1 for g in N if g['T'][i] >= MINT and tr in g['E'] and g['E'][tr][i] > 0)
            row['bands'][nm] = dict(ev=[ea, en], rate=[round(1000 * ea / ta, 3) if ta else None, round(1000 * en / tn, 3) if tn else None],
                                    games=[ga, gn], share=[round(sa_ / ga, 3) if ga else None, round(sn_ / gn, 3) if gn else None],
                                    thin=bool(ga < 5 or gn < 5))
        # first use by depth, among games whose recording starts at the beginning
        fa = [g['first'][tr] for g in A if g['from_start'] and tr in g['first']]
        fn = [g['first'][tr] for g in N if g['from_start'] and tr in g['first']]
        med = lambda v: sorted(v)[len(v) // 2] if v else None
        row['first_from_start'] = {'ascended': {'n': len(fa), 'turn': med([x[0] for x in fa]), 'dlvl': med([x[1] for x in fa])},
                                   'near': {'n': len(fn), 'turn': med([x[0] for x in fn]), 'dlvl': med([x[1] for x in fn])}}
        res['tricks'][tr] = row
    json.dump(res, open(out, 'w'), indent=1)
    print(len(res['tricks']), 'tricks; games', res['games'])


main()
