#!/usr/bin/env python3
"""Low-HP tactics with account-resampled intervals: what players do with a hostile adjacent at 1/3 HP or below,
the HP fraction at which they disengage, and how those episodes end.  Ascenders, near-ascenders, ordinary
players, and optionally a ybc panel scanned by scripts/ybc-tactics-benchmark.py (teleport).

usage: combat_lowhp.py SCANDIR OUT.json [YBC_SCANDIR ...]
For ybc each game is its own "account".  Intervals: rawn.account_bootstrap, 1,000 resamples, fixed seed.
"""
import collections, json, multiprocessing as mp, os, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl, combat_analyze as ca, rawn

STAGES = ('Dlvl 1-4', 'Dlvl 5-9', 'Dlvl 10-14', 'Dlvl 5-14')
DISENGAGE = set(cl.DISENGAGE)


def stage_of(d):
    b = ca.band(d, ca.STAGES)
    return [b] + (['Dlvl 5-14'] if d is not None and 5 <= d <= 14 else [])


def rows_for(args):
    path, letters = args
    eps, _ = cl.piece_episodes(cl.load(path), letters)
    dec, low, dis = [], [], []
    for e in eps:
        st = stage_of(e['d'])
        first_low = None
        for t, hp, mhp, act in e['decisions']:
            if hp is None or not mhp: continue
            if hp * 3 <= mhp:
                a = ca.ACTGROUP.get(act, act)
                dec.append((st, a))
                if first_low is None: first_low = a
        if first_low is not None:
            out = 'died' if e['end'] == 'hero_died' else 'killed' if e['kill'] else 'separated'
            low.append((st, first_low, out))
        if e['disengage_hp'] is not None:
            dis.append((st, e['disengage_hp']))
    return dec, low, dis


def share(pred):
    def f(ps):
        n = sum(len(p) for p in ps)
        return sum(1 for p in ps for x in p if pred(x)) / n
    return f


def run(pieces, letters, jobs=20):
    with mp.Pool(jobs) as pool:
        got = pool.map(rows_for, [(p['path'], letters) for p in pieces], chunksize=4)
    out = {}
    groups = sorted({p['group'] for p in pieces})
    roles = sorted({p['role'] for p in pieces if p.get('role')})
    for g, role in [(g, None) for g in groups] + [(g, r) for g in groups for r in roles]:
        for st in STAGES:
            dec_rows, low_rows, dis_rows = [], [], []
            for p, (dec, low, dis) in zip(pieces, got):
                if p['group'] != g or (role and p.get('role') != role): continue
                dec_rows.append((p['account'], [a for s, a in dec if st in s]))
                low_rows.append((p['account'], [(a, o) for s, a, o in low if st in s]))
                dis_rows.append((p['account'], [h for s, h in dis if st in s]))
            nd = sum(len(x) for _, x in dec_rows); nl = sum(len(x) for _, x in low_rows)
            nh = sum(len(x) for _, x in dis_rows)
            cell = {'low_decisions': nd, 'low_episodes': nl, 'disengages': nh,
                    'accounts_with_low': sum(1 for _, x in dec_rows if x)}
            B = dict(B=1000)
            if nd >= 10:
                for a in ('melee', 'step_away', 'elbereth', 'item', 'pray', 'stairs', 'other', 'sidestep'):
                    cell['dec_' + a] = [round(v, 3) for v in rawn.account_bootstrap(dec_rows, share(lambda x, a=a: x == a), **B)]
            if nl >= 10:
                cell['first_melee'] = [round(v, 3) for v in rawn.account_bootstrap(low_rows, share(lambda x: x[0] == 'melee'), **B)]
                cell['first_disengage'] = [round(v, 3) for v in rawn.account_bootstrap(
                    low_rows, share(lambda x: x[0] in ('step_away', 'stairs', 'elbereth', 'pray', 'item')), **B)]
                for o in ('killed', 'separated', 'died'):
                    cell['out_' + o] = [round(v, 3) for v in rawn.account_bootstrap(low_rows, share(lambda x, o=o: x[1] == o), **B)]
            if nh >= 10:
                cell['disengage_hp_median'] = [round(v, 3) for v in rawn.account_bootstrap(
                    dis_rows, lambda ps: statistics.median([h for p in ps for h in p]), **B)]
                cell['disengage_at_or_below_third'] = [round(v, 3) for v in rawn.account_bootstrap(dis_rows, share(lambda h: h <= 1 / 3), **B)]
            if role and not (nd or nl or nh): continue
            out[g + (' | ' + role if role else '') + ' | ' + st] = cell
    return out


def ybc_pieces(yd):
    gj = os.path.join(os.path.dirname(os.path.abspath(yd)), 'games.jsonl')
    role_of = {str(g['seed']): g['role'][:3].capitalize() for g in map(json.loads, open(gj))} if os.path.exists(gj) else {}
    out = []
    for f in sorted(os.listdir(yd)):
        if f.endswith('.jsonl'):
            out.append({'id': f, 'group': 'ybc', 'role': role_of.get(f.split('.')[0], 'Val'),
                        'account': os.path.abspath(yd) + '/' + f, 'path': os.path.join(yd, f)})
    return out


def main():
    scandir, outp = sys.argv[1], sys.argv[2]
    letters = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monster_letters.json')))
    pieces = []
    for p in ca.cohort_pieces():
        f = os.path.join(scandir, p['id'] + '.jsonl')
        if os.path.exists(f): pieces.append(dict(p, path=f))
    if len(sys.argv) > 3:
        # ybc panels' scan dirs; roles from each panel's games.jsonl beside it (each game its own account)
        for yd in sys.argv[3:]:
            pieces.extend(ybc_pieces(yd))
    res = run(pieces, letters)
    json.dump(res, open(outp, 'w'), indent=1)
    for k, v in res.items():
        print(k, json.dumps(v))


if __name__ == '__main__':
    main()
