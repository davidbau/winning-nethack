#!/usr/bin/env python3
"""Pets and food: first times, rates by stage, ascenders vs near vs ordinary.
usage: petsfood_analyze.py labels.json OUT.json s0.jsonl s1.jsonl s2.jsonl"""
import sys, json, collections, random, statistics, re
labels = {x[0].split('/')[-1]: x for x in json.load(open(sys.argv[1]))}
OUT = sys.argv[2]
G = ['ascended', 'near', 'other']
STAGES = ['0-2k', '2-5k', '5-15k', '15-30k', '30k+']
games = {}
for fn in sys.argv[3:]:
    for l in open(fn):
        r = json.loads(l); L = labels.get(r['file'])
        if not L: continue
        g = games.setdefault(L[3], {'group': L[1], 'acct': L[2], 'role': L[4], 'pieces': []})
        g['pieces'].append(r)
FOOD = re.compile(r'tripe ration|food ration|cram ration|lembas|meatball|meat stick|chunk of meat|egg|apple|orange|banana|melon|carrot|pancake|candy bar|K-ration|C-ration|cookie|slime mold|pear|tin|jelly|cream pie|garlic|wolfsbane|kelp|leaf', re.I)
def first(g, key, pred=None):
    best = None
    for p in g['pieces']:
        for o in p['occ'].get(key, []):
            if pred and not pred(o): continue
            if best is None or o[0] < best[0]: best = o
            break
    return best
def events(g, key, pred=None):
    out = []
    for p in g['pieces']:
        for o in p['occ'].get(key, []):
            if not pred or pred(o): out.append(o)
    return out
def stage_of(T):
    for i, (lo, hi) in enumerate([(0, 2000), (2000, 5000), (5000, 15000), (15000, 30000), (30000, 10 ** 9)]):
        if lo <= T < hi: return i
def turns(g, stages=None, bands=None):
    n = 0
    for p in g['pieces']:
        for k, v in p['turns'].items():
            s, b = k.split('|')
            if (stages is None or int(s) in stages) and (bands is None or b in bands): n += v
    return n
def count(g, key, stages=None, pred=None):
    c = 0
    for o in events(g, key, pred):
        if stages is None or stage_of(o[0]) in stages: c += 1
    return c
def fromstart(g): return min(p['firstT'] for p in g['pieces'] if p['firstT'] is not None) <= 300 if any(p['firstT'] is not None for p in g['pieces']) else False
def acct_groups(gs):
    d = collections.defaultdict(list)
    for g in gs: d[g['acct']].append(g)
    return d
def q(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * (len(v) - 1) + .5))] if v else None
def boot_med(vals_by_acct, reps=400):
    """account-resampled interval of the median of per-game values"""
    accts = list(vals_by_acct)
    if len(accts) < 3: return None
    random.seed(5); out = []
    for _ in range(reps):
        v = []
        for a in [random.choice(accts) for _ in accts]: v += vals_by_acct[a]
        if v: out.append(statistics.median(v))
    out.sort(); return (out[int(.05 * len(out))], out[int(.95 * len(out)) - 1])
def rate_by_acct(gs, key, stages, pred=None):
    """per-account (events, turns); pooled rate and per-account median rate with resampled interval"""
    A = {}
    for a, lst in acct_groups(gs).items():
        c = sum(count(g, key, stages, pred) for g in lst); t = sum(turns(g, stages) for g in lst)
        A[a] = (c, t)
    return A
def summarize_rate(A, mint=1000):
    el = {a: v for a, v in A.items() if v[1] >= mint}
    if len(el) < 3: return {'n_acc': len(el)}
    pooled = 1000 * sum(v[0] for v in el.values()) / sum(v[1] for v in el.values())
    meds = [1000 * v[0] / v[1] for v in el.values()]
    random.seed(7); bs = []; ms = []
    ks = list(el)
    for _ in range(400):
        s = [el[random.choice(ks)] for _ in ks]; t = sum(x[1] for x in s)
        bs.append(1000 * sum(x[0] for x in s) / t)
        ms.append(statistics.median([1000 * x[0] / x[1] for x in s]))
    bs.sort(); ms.sort()
    top = max(el.values(), key=lambda x: x[0]); tot = sum(v[0] for v in el.values())
    return {'n_acc': len(el), 'pooled': round(pooled, 2), 'pooled_ci': [round(bs[20], 2), round(bs[379], 2)],
            'median': round(statistics.median(meds), 2), 'median_ci': [round(ms[20], 2), round(ms[379], 2)],
            'share_any': round(sum(1 for v in el.values() if v[0] > 0) / len(el), 3), 'top_share': round(top[0] / tot, 2) if tot else None}
R = {'n_games': {}, 'n_acct': {}, 'first': {}, 'rates': {}, 'misc': {}}
by = {k: [g for g in games.values() if g['group'] == k] for k in G}
for k in G:
    R['n_games'][k] = len(by[k]); R['n_acct'][k] = len({g['acct'] for g in by[k]})
    R['misc'][k + '_fromstart'] = sum(1 for g in by[k] if fromstart(g))
# derived events
def is_feed(o): return len(o) > 3 and not o[3].endswith('corpse') and bool(FOOD.search(o[3]))
def is_pcorpse(o): return len(o) > 3 and o[3].endswith('corpse')
# 1. first times, from-start games
FIRSTS = [('pet kills a monster in view', 'mon_kill', None), ('pet eats a corpse', 'pet_eat', is_pcorpse),
          ('pet eats non-corpse food (fed)', 'pet_eat', is_feed), ('first swap places with pet', 'swap', None),
          ('pet grows up', 'pet_grow', None), ('sad feeling (pet died out of sight)', 'sad', None),
          ('hero eats a corpse', 'corpse', None), ('hero finishes a meal', 'eat_finish', None),
          ('eat prompt (inventory)', 'eat_prompt', None), ('first Hungry', 'hungry', None), ('first Weak', 'weak', None),
          ('Fainting', 'faint', None), ('hero kills a monster', 'hero_kill', None), ('mount a steed', 'mount', None)]
for name, key, pred in FIRSTS:
    R['first'][name] = {}
    for k in G:
        gs = [g for g in by[k] if fromstart(g)]
        ts = []; ds = []; xs = []
        for g in gs:
            f = first(g, key, pred)
            if f: ts.append(f[0]); ds.append(f[1]); xs.append(f[2])
        va = {}
        for g in gs:
            f = first(g, key, pred)
            if f: va.setdefault(g['acct'], []).append(f[0])
        R['first'][name][k] = {'n_fromstart': len(gs), 'n_event': len(ts),
            'median': q(ts, .5), 'q1': q(ts, .25), 'q3': q(ts, .75), 'median_ci': boot_med(va),
            'dlvl_med': q([d for d in ds if d], .5), 'xl_med': q([x for x in xs if x], .5)}
        allg = by[k]
        R['first'][name][k]['share_any_all'] = round(sum(1 for g in allg if first(g, key, pred)) / len(allg), 3)
# 2. rates by stage
KEYS = [('pet kills (monster-killed lines)', 'mon_kill', None), ('hero kills', 'hero_kill', None), ('pet fed (non-corpse eaten)', 'pet_eat', is_feed),
        ('pet eats corpse', 'pet_eat', is_pcorpse), ('swap places', 'swap', None), ('pet grows up', 'pet_grow', None), ('sad feeling', 'sad', None),
        ('hungry', 'hungry', None), ('weak', 'weak', None), ('faint', 'faint', None), ('hero corpse meals', 'corpse', None),
        ('eat prompts', 'eat_prompt', None), ('eat from floor prompts', 'eat_floor', None), ('meals finished', 'eat_finish', None), ('tin opened', 'tin_open', None),
        ('tainted corpse', 'tainted', None), ('rotten food', 'rotten', None), ('cannibal', 'cannibal', None), ('dog food (hero ate)', 'dogfood', None), ('deathly sick', 'sick', None)]
for name, key, pred in KEYS:
    R['rates'][name] = {}
    for k in G:
        R['rates'][name][k] = {}
        for st in range(5):
            A = rate_by_acct(by[k], key, [st], pred)
            R['rates'][name][k][STAGES[st]] = summarize_rate(A)
# 3. early kill split by XL
def xl_le(n): return lambda o: o[2] is not None and o[2] <= n
R['early_kills'] = {}
for k in G:
    for nm, pk in (('XL1-5', 5), ('XL6-10', 10), ('XL11+', 99)):
        lo = {'XL1-5': 0, 'XL6-10': 5, 'XL11+': 10}[nm]
        pred = lambda o, lo=lo, pk=pk: o[2] is not None and lo < o[2] <= pk
        pc = [count(g, 'mon_kill', None, pred) for g in by[k]]; hc = [count(g, 'hero_kill', None, pred) for g in by[k]]
        # per-account shares of kills by pet
        d = collections.defaultdict(lambda: [0, 0])
        for g, a, b in zip(by[k], pc, hc): d[g['acct']][0] += a; d[g['acct']][1] += b
        el = [v for v in d.values() if v[0] + v[1] >= 20]
        sh = [v[0] / (v[0] + v[1]) for v in el]
        R['early_kills'].setdefault(nm, {})[k] = {'pet': sum(pc), 'hero': sum(hc), 'pooled_pet_share': round(sum(pc) / max(1, sum(pc) + sum(hc)), 3),
            'median_acct_share': round(statistics.median(sh), 3) if sh else None, 'n_acc': len(el)}
# 4. text counters
def counters(key, k, cap=18, filt=None):
    c = collections.Counter()
    for g in by[k]:
        for p in g['pieces']:
            for t, v in p['txt'].get(key, {}).items():
                if not filt or filt(t): c[t] += v
    return c.most_common(cap)
R['text'] = {}
for k in G:
    R['text'][k] = {'pet_ate_noncorpse': counters('pet_eat', k, 14, lambda t: not t.endswith('corpse')),
                    'pet_grow': counters('pet_grow', k, 8), 'swap_noun': counters('swap', k, 8),
                    'hero_corpse': counters('corpse', k, 20), 'meal_finished': counters('eat_finish', k, 16),
                    'mon_killed_by_pet': counters('mon_kill', k, 12)}
# first corpse species, from-start
R['first_corpse'] = {}
for k in G:
    c = collections.Counter()
    for g in by[k]:
        if not fromstart(g): continue
        f = first(g, 'corpse')
        if f and len(f) > 3: c[f[3]] += 1
    R['first_corpse'][k] = c.most_common(10)
# 5. hunger progression: weak per hungry, share of accounts with any weak, by stage
R['hunger'] = {}
for k in G:
    R['hunger'][k] = {}
    for st in range(5):
        h = sum(count(g, 'hungry', [st]) for g in by[k]); w = sum(count(g, 'weak', [st]) for g in by[k]); f = sum(count(g, 'faint', [st]) for g in by[k])
        accs = acct_groups([g for g in by[k] if turns(g, [st]) >= 500])
        anyweak = sum(1 for a, lst in accs.items() if sum(count(g, 'weak', [st]) for g in lst) > 0)
        R['hunger'][k][STAGES[st]] = {'hungry': h, 'weak': w, 'faint': f, 'weak_per_hungry': round(w / h, 3) if h else None,
                                      'accounts_obs': len(accs), 'accounts_with_weak': anyweak}
# 6. pet alive late: share of pieces/games with swaps at 30k+
R['pet_late'] = {}
for k in G:
    R['pet_late'][k] = {}
    for st in (2, 3, 4):
        gs = [g for g in by[k] if turns(g, [st]) >= 500]
        R['pet_late'][k][STAGES[st]] = {'games_obs': len(gs), 'with_swap': sum(1 for g in gs if count(g, 'swap', [st]) > 0),
                                         'with_pet_eat': sum(1 for g in gs if count(g, 'pet_eat', [st]) > 0)}
# 7. mount by role
R['mount'] = {}
for k in G:
    d = collections.Counter(); n = collections.Counter()
    for g in by[k]:
        n[g['role']] += 1
        if count(g, 'mount'): d[g['role']] += 1
    R['mount'][k] = {r: [d[r], n[r]] for r in n if d[r]}
json.dump(R, open(OUT, 'w'), indent=1)
print('games', R['n_games'], 'accounts', R['n_acct'], 'fromstart', {k: R['misc'][k + '_fromstart'] for k in G})
