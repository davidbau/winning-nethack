#!/usr/bin/env python3
"""Prayer analysis by cohort.  usage: prayer_analyze.py 's0.jsonl,s1.jsonl,s2.jsonl' OUT.json
Cohorts: ascended, near, other (ordinary).  Resampling unit: the account.  Rates per 1,000 observed turns."""
import sys, json, collections, random, statistics

scans = [json.loads(l) for f in sys.argv[1].split(',') for l in open(f)]
DEDUPE = 40   # the begin message is re-drawn on later frames; prayers within 40 turns of each other count once
def merge(prs):
    out = []
    for p in sorted(prs, key=lambda p: p['T']):
        if out and p['T'] - out[-1]['T'] <= DEDUPE and p['god'] == out[-1]['god']:
            out[-1]['out'] = {**p['out'], **out[-1]['out']}
            for k in ('HPa', 'MHPa'):
                if k not in out[-1] and k in p: out[-1][k] = p[k]
            out[-1]['merged'] = out[-1].get('merged', 1) + 1
        else:
            out.append(dict(p))
    return out
for s in scans: s['prayers'] = merge(s['prayers'])
G = ['ascended', 'near', 'other']
WN = ['0-5k', '5-10k', '10-15k', '15-30k', '30k+']
BANDS = ['1-4', '5-9', '10-14', '15-19', '20-25', '26+']
BAD = ('displeased', 'relearn', 'angered', 'black_glow', 'minion', 'fry', 'gehennom')
GOODM = ('shimmer', 'well_pleased', 'pleased', 'satisfied')
FIXES = ('fix_hp', 'fix_hunger', 'fix_sick', 'fix_stone', 'fix_slime', 'fix_strangle', 'fix_str')

def divisor(xl):
    return 5 if xl <= 5 else 6 if xl <= 13 else 7 if xl <= 21 else 8 if xl <= 29 else 9

def critical(p):
    hp, mhp, xl = p['HP'], p['MHP'], p['XL']
    if hp is None or mhp is None or xl is None: return None
    mhp = min(mhp, 15 * xl)
    return hp <= 5 or hp * divisor(xl) <= mhp

def kind(p):
    """safe = the shimmering light (the god was able to be pleased: Luck, alignment, timeout all fine)."""
    o = p['out']
    if 'shimmer' in o: return 'safe'
    if any(k in o for k in BAD): return 'bad'
    if any(k in o for k in GOODM): return 'pleased_no_light'
    return 'unknown'

MAJOR_FIX = ('fix_sick', 'fix_stone', 'fix_slime', 'fix_strangle', 'fix_str')
MINOR_FIX = ('fix_poison', 'fix_blind', 'fix_minor', 'fix_cursed')
def reason(p):
    """Why the hero prayed, from the state before the prayer (messages are often hidden by MSGTYPE)."""
    c = critical(p); o = p['out']
    if c: return 'low_hp'
    if p['hs'] in ('W', 'F') or 'fix_hunger' in o: return 'weak_hunger'
    if any(k in o for k in MAJOR_FIX): return 'other_major'
    if p['hs'] == 'H' or any(k in o for k in MINOR_FIX): return 'minor_trouble'
    if c is None and p['HP'] is None: return 'unknown_state'
    return 'no_trouble_seen'
def trouble(p): return reason(p)

def stage(T):
    return next((i for i, (lo, hi) in enumerate([(0, 5000), (5000, 10000), (10000, 15000), (15000, 30000), (30000, 10 ** 9)]) if lo <= T < hi), 4)

# ---- per piece -> per account
acc = {g: collections.defaultdict(lambda: {'turns': collections.Counter(), 'pr': [], 'luck': collections.Counter(), 'pieces': 0, 'games': set(), 'role': None}) for g in G}
games = collections.defaultdict(lambda: {'g': None, 'acct': None, 'first': [], 'pr': [], 'obs': 0, 'firstT': None})
for s in scans:
    g = s['group']
    if g not in G: continue
    a = acc[g][s['acct']]; a['pieces'] += 1; a['role'] = s['role']; a['games'].add(s['game'])
    for k, v in s['turns'].items(): a['turns'][k] += v
    for k, v in s['luck'].items(): a['luck'][k] += v
    for p in s['prayers']:
        p = dict(p); p['stage'] = stage(p['T']); p['acct'] = s['acct']; p['game'] = s['game']; p['group'] = g
        a['pr'].append(p)
    gm = games[(g, s['acct'], s['game'].rsplit('-', 1)[-1] if False else s['game'])]
    gm['g'] = g; gm['acct'] = s['acct']
    gm['pieces'] = gm.get('pieces', 0) + 1
    gm['obs'] += sum(s['turns'].values())
    ft = s['firstT']
    if ft is not None: gm['firstT'] = ft if gm['firstT'] is None else min(gm['firstT'], ft)
    gm['pr'] += [dict(p, piece_first=ft, game=s['game'], acct=s['acct']) for p in s['prayers']]

def tsum(a, keys=None):
    if keys is None: return sum(a['turns'].values())
    return sum(v for k, v in a['turns'].items() if k in keys)
def keyset(ws=None, bands=None):
    return {'%d|%s' % (w, b) for w in (ws if ws is not None else range(5)) for b in (bands or BANDS + ['x'])}

def rate(A, ws=None, bands=None, pred=None):
    ks = keyset(ws, bands); n = 0; c = 0
    for a in A:
        n += tsum(a, ks)
        for p in a['pr']:
            if (ws is None or p['stage'] in ws) and (bands is None or band_of(p['D']) in bands) and (pred is None or pred(p)):
                c += 1
    return (1000 * c / n if n else None), c, n
def band_of(d):
    if d is None: return 'x'
    return '1-4' if d < 5 else '5-9' if d < 10 else '10-14' if d < 15 else '15-19' if d < 20 else '20-25' if d < 26 else '26+'

def boot(A, fn, reps=400, seed=3):
    random.seed(seed); out = []
    for _ in range(reps):
        v = fn([random.choice(A) for _ in A])
        if v is not None: out.append(v)
    out.sort()
    return (round(out[int(.05 * len(out))], 3), round(out[int(.95 * len(out)) - 1], 3)) if len(out) > 20 else None

def elig(g, mn=1000, ws=None, bands=None):
    ks = keyset(ws, bands)
    return [a for a in acc[g].values() if tsum(a, ks) >= mn]

res = {'groups': {}, 'first': {}, 'notes': []}
for g in G:
    A = list(acc[g].values()); E = elig(g, 1000)
    allp = [p for a in A for p in a['pr']]
    top = collections.Counter(p['acct'] for p in allp).most_common(3)
    r = {'accounts': len(A), 'accounts_1k': len(E), 'pieces': sum(a['pieces'] for a in A), 'prayers': len(allp),
         'top_acct_share': round(top[0][1] / len(allp), 3) if allp else None, 'top3_share': round(sum(c for _, c in top) / len(allp), 3) if allp else None,
         'obs_turns': sum(tsum(a) for a in A)}
    pooled = rate(E)
    r['rate_pooled'] = [round(pooled[0], 3) if pooled[0] is not None else None, pooled[1], pooled[2]]
    r['rate_pooled_ci'] = boot(E, lambda S: rate(S)[0]) if E else None
    per = [1000 * len(a['pr']) / tsum(a) for a in E]
    r['rate_median_acct'] = round(statistics.median(per), 3) if per else None
    r['share_accounts_any'] = round(sum(1 for a in E if a['pr']) / len(E), 3) if E else None
    # stage
    r['stage'] = {}
    for w in range(5):
        Ew = elig(g, 1000, ws=[w])
        if not Ew: continue
        pr = rate(Ew, ws=[w])
        r['stage'][WN[w]] = {'accounts': len(Ew), 'rate': round(pr[0], 3), 'prayers': pr[1], 'obs': pr[2],
                             'ci': boot(Ew, lambda S: rate(S, ws=[w])[0]),
                             'share_any': round(sum(1 for a in Ew if any(p['stage'] == w for p in a['pr'])) / len(Ew), 3)}
    r['band'] = {}
    for b in BANDS:
        Eb = elig(g, 1000, bands=[b])
        if not Eb: continue
        pr = rate(Eb, bands=[b])
        r['band'][b] = {'accounts': len(Eb), 'rate': round(pr[0], 3), 'prayers': pr[1], 'obs': pr[2], 'ci': boot(Eb, lambda S: rate(S, bands=[b])[0])}
    # outcomes
    kc = collections.Counter(kind(p) for p in allp)
    r['kind'] = dict(kc)
    r['kind_share_accounts'] = {}
    tc = collections.Counter(trouble(p) for p in allp if kind(p) in ('safe', 'pleased_no_light'))
    r['trouble_fixed_good'] = dict(tc)
    r['out_counts'] = dict(collections.Counter(k for p in allp for k in p['out']))
    # HP and hunger at prayer
    crit = [critical(p) for p in allp if critical(p) is not None]
    r['hp_known'] = len(crit); r['critical_share'] = round(sum(crit) / len(crit), 3) if crit else None
    fr = [p['HP'] / p['MHP'] for p in allp if p['HP'] is not None and p['MHP']]
    r['hp_frac_quartiles'] = [round(x, 3) for x in statistics.quantiles(fr, n=4)] if len(fr) > 8 else None
    r['hunger_at_prayer'] = dict(collections.Counter(p['hs'] or 'none' for p in allp))
    # per-account shares (one account cannot dominate)
    byacct = collections.defaultdict(list)
    for p in allp: byacct[p['acct']].append(p)
    def acct_share(pred):
        v = [sum(1 for p in ps if pred(p)) / len(ps) for ps in byacct.values()]
        return round(statistics.median(v), 3) if v else None
    r['per_account_median_share'] = {'critical_hp': acct_share(lambda p: critical(p) is True),
                                     'hunger_weak_or_faint': acct_share(lambda p: reason(p) == 'weak_hunger'),
                                     'safe': acct_share(lambda p: kind(p) == 'safe'), 'bad': acct_share(lambda p: kind(p) == 'bad')}
    r['reason'] = dict(collections.Counter(reason(p) for p in allp))
    r['reason_share_accounts'] = {k: round(sum(1 for ps in byacct.values() if any(reason(p) == k for p in ps)) / len(byacct), 3) for k in ('low_hp', 'weak_hunger', 'minor_trouble', 'other_major', 'no_trouble_seen')} if byacct else {}
    r['reason_mean_acct_frac'] = {k: round(statistics.mean(sum(1 for p in ps if reason(p) == k) / len(ps) for ps in byacct.values()), 3) for k in ('low_hp', 'weak_hunger', 'minor_trouble', 'other_major', 'no_trouble_seen')} if byacct else {}
    r['accounts_with_prayers'] = len(byacct)
    # gaps between consecutive prayers inside one game
    gaps = []
    for (gg, ac, gm), gv in games.items():
        if gg != g: continue
        ts = sorted(set(p['T'] for p in gv['pr']))
        gaps += [b - a for a, b in zip(ts, ts[1:]) if b - a > 5]
    gaps.sort()
    r['gaps'] = {'n': len(gaps), 'median': gaps[len(gaps) // 2] if gaps else None,
                 'lt300': sum(1 for x in gaps if x < 300), 'b300_700': sum(1 for x in gaps if 300 <= x < 700),
                 'b700_1100': sum(1 for x in gaps if 700 <= x < 1100), 'gt1100': sum(1 for x in gaps if x >= 1100)}
    # gehennom
    r['gehennom_msgs'] = sum(1 for p in allp if 'gehennom' in p['out'])
    r['prayers_dlvl26plus'] = sum(1 for p in allp if p['D'] is not None and p['D'] >= 26)
    r['crown'] = len({(p['game']) for p in allp if 'crown' in p['out']}); r['tune_hint'] = len({p['game'] for p in allp if 'tune_hint' in p['out']})
    r['altar_water_prayers'] = sum(1 for p in allp if 'altar_pot' in p['out'])
    r['healed_after'] = [sum(1 for p in allp if p.get('HPa') is not None and p['HP'] is not None and p.get('MHPa') and p['HPa'] >= p['MHPa'] and critical(p)), sum(1 for p in allp if critical(p))]
    r['gifts'] = dict(collections.Counter(p['out']['gift'] for p in allp if 'gift' in p['out']))
    lk = collections.Counter()
    for a in E:
        for k, v in a['luck'].items(): lk[k] += v
    r['luck_msgs'] = dict(lk)
    r['luck_accounts'] = {k: sum(1 for a in E if a['luck'].get(k)) for k in lk}
    res['groups'][g] = r

# ---- first prayer
for g in G:
    exact = []; upper = []
    ex_rows = []
    for (gg, ac, gm), gv in games.items():
        if gg != g or not gv['pr']: continue
        fs = gv['firstT'] is not None and gv['firstT'] < 300
        # earliest prayer over the game's pieces
        first = min(gv['pr'], key=lambda p: p['T'])
        (exact if fs else upper).append(first['T'])
        if fs: ex_rows.append(first)
    nfs_games = sum(1 for (gg, ac, gm), gv in games.items() if gg == g and gv['firstT'] is not None and gv['firstT'] < 300)
    # share of from-start games with a prayer by turn X (requires piece covering the window: use games with observed >= X)
    def stats(v):
        if not v: return None
        v = sorted(v)
        return {'n': len(v), 'median': v[len(v) // 2], 'q1': v[len(v) // 4], 'q3': v[(3 * len(v)) // 4]}
    rr = {'from_start_games': nfs_games, 'from_start_with_prayer': len(exact), 'first_exact': stats(exact), 'first_all_upper_bound': stats(exact + upper)}
    # reasons of the first prayer (from start)
    rr['first_reason'] = dict(collections.Counter(reason(p) for p in ex_rows))
    rr['first_kind'] = dict(collections.Counter(kind(p) for p in ex_rows))
    rr['first_altar_water'] = sum(1 for p in ex_rows if 'altar_pot' in p['out'])
    rr['first_trouble_fixed'] = dict(collections.Counter(trouble(p) for p in ex_rows))
    rr['first_hp_frac'] = [round(p['HP'] / p['MHP'], 2) for p in ex_rows if p['HP'] is not None and p['MHP']]
    rr['first_dlvl_xl_median'] = [statistics.median([p['D'] for p in ex_rows if p['D']]) if ex_rows else None,
                                 statistics.median([p['XL'] for p in ex_rows if p['XL']]) if ex_rows else None]
    rr['first_rows'] = [{k: p[k] for k in ('T', 'D', 'XL', 'HP', 'MHP', 'hs')} | {'out': sorted(p['out']), 'game': p['game']} for p in ex_rows]
    # share of from-start games that prayed by 2k, 5k (needs observed coverage)
    cov = {}
    for X in (1000, 2000, 5000, 10000):
        den = [gv for (gg, ac, gm), gv in games.items() if gg == g and gv['firstT'] is not None and gv['firstT'] < 300 and gv['obs'] >= X]
        num = [gv for gv in den if gv['pr'] and min(p['T'] for p in gv['pr']) <= X]
        rr['by_%d' % X] = [len(num), len(den), round(len(num) / len(den), 3) if den else None]
    res['first'][g] = rr

json.dump(res, open(sys.argv[2], 'w'), indent=1, default=list)
print('ok', {g: (res['groups'][g]['prayers'], res['groups'][g]['accounts']) for g in G})
