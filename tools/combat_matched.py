#!/usr/bin/env python3
"""Low-HP actions compared at matched fight odds (teleport #4179).

Humans who reach 1/3 HP are partly selected: a strong player lets HP fall that far mostly in fights they expect
to win.  This compares the actions at or below 1/3 HP with the monster adjacent within strata of the fight's
starting odds, and standardizes each human group to ybc's mix of strata.

Strata (the episode's monster species and the hero's XL when the episode began):
- speed class: slower than the hero's 12, equal (12), faster (over 12) (monsters.h speed);
- relative difficulty: monster difficulty minus hero XL, in bands <= -3 ("easy"), -2..+1 ("even"), >= +2 ("hard")
  (monsters.h difficulty; see tools/monster_stats.json).
Intrinsic and item speed are not seen on the screen, so "equal" means equal to an unhasted hero.

Measures: shares of low-HP decisions (melee, step away, Elbereth, item, pray, other), and per episode the first
action and the outcome.  "Standardized" = sum over strata of (the group's share in the stratum) times (ybc's
share of decisions or episodes in that stratum); strata where the group has no data are dropped and the weights
renormalized (the coverage is reported).  95% intervals resample accounts (rawn.account_bootstrap).

usage: combat_matched.py SCANDIR OUT.json YBC_SCANDIR [ROLE]
  ROLE (e.g. Val) restricts both sides to that role.
"""
import collections, json, multiprocessing as mp, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl, combat_analyze as ca, combat_lowhp as lh, rawn

HERE = os.path.dirname(os.path.abspath(__file__))
STATS = json.load(open(os.path.join(HERE, 'monster_stats.json')))
ACTS = ('melee', 'step_away', 'elbereth', 'item', 'pray', 'other')
OUTS = ('killed', 'separated', 'died')


def speed_class(sp):
    s = STATS.get(sp)
    if s is None: return None
    return 'slower' if s['speed'] < 12 else 'equal' if s['speed'] == 12 else 'faster'


def odds_class(sp, xl):
    s = STATS.get(sp)
    if s is None or xl is None: return None
    r = s['difficulty'] - xl
    return 'easy' if r <= -3 else 'even' if r <= 1 else 'hard'


def rows_for(args):
    path, letters = args
    eps, _ = cl.piece_episodes(cl.load(path), letters)
    dec, low = [], []
    for e in eps:
        sc, oc = speed_class(e['sp']), odds_class(e['sp'], e['xl'])
        if sc is None or oc is None: continue
        stratum = sc + '/' + oc
        first = None
        for t, hp, mhp, act in e['decisions']:
            if hp is None or not mhp or hp * 3 > mhp: continue
            a = ca.ACTGROUP.get(act, act)
            a = a if a in ACTS else 'other'
            dec.append((stratum, a))
            if first is None: first = a
        if first is not None:
            out = 'died' if e['end'] == 'hero_died' else 'killed' if e['kill'] else 'separated'
            low.append((stratum, first, out))
    return dec, low


def strat_share(weights, pred):
    """Standardized share: per-stratum share in the sample, weighted by the fixed target weights."""
    def f(ps):
        n = collections.Counter(); k = collections.Counter()
        for p in ps:
            for x in p:
                n[x[0]] += 1; k[x[0]] += 1 if pred(x) else 0
        cov = {s: w for s, w in weights.items() if n[s]}
        tot = sum(cov.values())
        return sum(w / tot * k[s] / n[s] for s, w in cov.items())
    return f


def coverage(weights, rows):
    have = {x[0] for _, p in rows for x in p}
    return sum(w for s, w in weights.items() if s in have) / sum(weights.values())


def main(scandir, outp, ydir, role=None):
    letters = json.load(open(os.path.join(HERE, 'monster_letters.json')))
    pieces = [dict(p, path=os.path.join(scandir, p['id'] + '.jsonl')) for p in ca.cohort_pieces()
              if os.path.exists(os.path.join(scandir, p['id'] + '.jsonl'))]
    gj = os.path.join(os.path.dirname(os.path.abspath(ydir)), 'games.jsonl')
    role_of = {str(g['seed']): g['role'][:3].capitalize() for g in map(json.loads, open(gj))} if os.path.exists(gj) else {}
    for f in sorted(os.listdir(ydir)):
        if f.endswith('.jsonl'):
            pieces.append({'id': f, 'group': 'ybc', 'role': role_of.get(f.split('.')[0], 'Val'), 'account': f,
                           'path': os.path.join(ydir, f)})
    if role:
        pieces = [p for p in pieces if p.get('role') == role]
    with mp.Pool(int(os.environ.get('JOBS', 20))) as pool:
        got = pool.map(rows_for, [(p['path'], letters) for p in pieces], chunksize=4)
    by = collections.defaultdict(lambda: ([], []))
    for p, (dec, low) in zip(pieces, got):
        by[p['group']][0].append((p['account'], dec)); by[p['group']][1].append((p['account'], low))
    ydec, ylow = by['ybc']
    wd = collections.Counter(x[0] for _, d in ydec for x in d)
    wl = collections.Counter(x[0] for _, l in ylow for x in l)
    res = {'role': role, 'ybc_strata_decisions': dict(wd), 'ybc_strata_episodes': dict(wl), 'groups': {}}
    B = dict(B=1000)
    for g, (drows, lrows) in sorted(by.items()):
        o = {'decisions': sum(len(d) for _, d in drows), 'episodes': sum(len(l) for _, l in lrows),
             'accounts_with_low': sum(1 for _, d in drows if d),
             'coverage_decisions': round(coverage(wd, drows), 3), 'coverage_episodes': round(coverage(wl, lrows), 3),
             'strata_decisions': dict(collections.Counter(x[0] for _, d in drows for x in d))}
        for a in ACTS:
            o['raw_dec_' + a] = [round(v, 3) for v in rawn.account_bootstrap(drows, lh.share(lambda x, a=a: x[1] == a), **B)] if o['decisions'] else None
            o['std_dec_' + a] = [round(v, 3) for v in rawn.account_bootstrap(drows, strat_share(wd, lambda x, a=a: x[1] == a), **B)] if o['decisions'] else None
        o['std_first_melee'] = [round(v, 3) for v in rawn.account_bootstrap(lrows, strat_share(wl, lambda x: x[1] == 'melee'), **B)] if o['episodes'] else None
        for oc in OUTS:
            o['std_out_' + oc] = [round(v, 3) for v in rawn.account_bootstrap(lrows, strat_share(wl, lambda x, oc=oc: x[2] == oc), **B)] if o['episodes'] else None
        # within-stratum melee share for the strata ybc fights in most
        o['melee_by_stratum'] = {}
        for s, _ in wd.most_common(6):
            sub = [(a, [x for x in d if x[0] == s]) for a, d in drows]
            n = sum(len(d) for _, d in sub)
            o['melee_by_stratum'][s] = {'n': n, 'melee': [round(v, 3) for v in rawn.account_bootstrap(sub, lh.share(lambda x: x[1] == 'melee'), **B)] if n >= 10 else None}
        res['groups'][g] = o
    json.dump(res, open(outp, 'w'), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    main(*sys.argv[1:])
