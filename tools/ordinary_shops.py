#!/usr/bin/env python3
"""Shop purchases and sales per 1,000 observed turns by Dlvl, for any events.json made by shopgold2_extract (strong or ordinary).
usage: ordinary_shops.py EVENTS.json OUT.json [--windows=data/v2/shopgold2-windows.json] [--kinds=ascended,near] [--pool=NAME] [--no-resale]

Same counting as v2_shopgold2_analyze.rate_row: observed turns per Dlvl come from the extractor ('g' gold records at most
300 turns apart), the turns inside trick windows are taken out, events inside windows are dropped, purchases are the
'buy' events (basket purchases and sales of a whole bag's contents are counted apart and not here), sales are the
'sell' events.  Windows: those in the windows file (the credit-cloning and resale windows found for the strong players),
plus (unless --no-resale, which is right when the windows file already holds them) the resale rule of shopgold2_windows.py applied to the events given (same Dlvl, shop, item and price sold 4+ times,
each within 60 turns of the last, over 3+ turns; window = first - 3 to last + 40).  Units for intervals are accounts
(5-95% of 1,000 account resamples, seed 7).
Output: per Dlvl 1..15 and per band (2-4, 5-9, 10-14, 2-14, all): obs, buy_items, sell_items, buy_gold, sell_gold, games_observed,
accounts, per-1,000-turn rates and intervals; plus counts of credit events (cradd) as a check for credit cloning."""
import collections, json, random, sys
args = sys.argv[1:]
EV, OUT = args[0], args[1]
opt = {a.split('=')[0]: a.split('=')[1] for a in args[2:] if a.startswith('--') and '=' in a}
W = json.load(open(opt['--windows'])) if '--windows' in opt else {}
KINDS = set(opt.get('--kinds', 'ascended,near').split(','))
POOL = opt.get('--pool')
random.seed(7)
E = json.load(open(EV))
if POOL: E = {g: dict(v, kind=POOL) for g, v in E.items()}; KINDS = {POOL}

def resale_windows(v):
    by = collections.defaultdict(list); wins = []
    for e in v['ev']:
        if e['ty'] in ('sell', 'sellbag') and e['d']: by[(e['d'], e['shop'], e['text'][:40], e['amt'])].append(e)
    for k, l in by.items():
        l.sort(key=lambda e: e['t']); chains = [[l[0]]]
        for e in l[1:]:
            if e['t'] - chains[-1][-1]['t'] <= 60: chains[-1].append(e)
            else: chains.append([e])
        for c in chains:
            if len(c) >= 4 and len({e['t'] for e in c}) >= 3: wins.append([k[0], c[0]['t'] - 3, c[-1]['t'] + 40, str(k[0]), 'resale'])
    return wins

games = {}
for g, v in E.items():
    if v['kind'] not in KINDS: continue
    wins = [w for w in (W.get(g) or {'windows': []})['windows']] + ([] if '--no-resale' in args else resale_windows(v))
    obs = {int(d): n for d, n in v['obs_by_d'].items()}
    wt = collections.Counter()
    for w in wins: wt[w[0]] += w[2] - w[1]
    for d, n in wt.items():
        if d in obs: obs[d] = max(0, obs[d] - n)
    seen = set(); ev = []
    for e in v['ev']:
        if e['d'] is None: continue
        k = (e['ty'], e['t'], e['text'], e['amt'])
        if k in seen: continue
        seen.add(k)
        if not any(w[0] == e['d'] and w[1] <= e['t'] <= w[2] for w in wins): ev.append(e)
    games[g] = dict(name=v['name'], obs=obs, ev=ev, nwin=len(wins))

def resample(units, stat, reps=1000):
    accts = list(units); out = []
    for _ in range(reps):
        s = [x for a in random.choices(accts, k=len(accts)) for x in units[a]]
        r = stat(s)
        if r is not None: out.append(r)
    out.sort()
    return (round(out[int(.05 * len(out))], 3), round(out[int(.95 * len(out))], 3)) if out else (None, None)

def row(sel):
    units = collections.defaultdict(list)
    for g, v in games.items():
        obs = sum(n for d, n in v['obs'].items() if sel(d))
        ev = [e for e in v['ev'] if sel(e['d'])]
        bi = [e for e in ev if e['ty'] == 'buy']; si = [e for e in ev if e['ty'] == 'sell']
        units[v['name']].append((obs, len(bi), sum(e['amt'] for e in bi), len(si), sum(e['amt'] for e in si), 1 if obs > 0 else 0,
                                 1 if bi else 0, 1 if si else 0))
    tot = lambda s, i: sum(x[i] for x in s)
    allg = [x for a in units for x in units[a]]
    r = dict(obs=tot(allg, 0), buy_items=tot(allg, 1), buy_gold=tot(allg, 2), sell_items=tot(allg, 3), sell_gold=tot(allg, 4),
             games_observed=tot(allg, 5), games_buy=tot(allg, 6), games_sell=tot(allg, 7), accounts=len([a for a in units if any(x[5] for x in units[a])]))
    for n, i in (('buy_items', 1), ('buy_gold', 2), ('sell_items', 3), ('sell_gold', 4)):
        rt = lambda s, i=i: (1000.0 * tot(s, i) / tot(s, 0)) if tot(s, 0) else None
        r[n + '_per1k'] = round(rt(allg), 3) if tot(allg, 0) else None
        r[n + '_ci'] = resample(units, rt) if tot(allg, 0) else None
    return r

R = {'dlvl': {d: row(lambda x, d=d: x == d) for d in range(1, 16)},
     'bands': {'2-4': row(lambda d: 2 <= d <= 4), '5-9': row(lambda d: 5 <= d <= 9), '10-14': row(lambda d: 10 <= d <= 14), '2-14': row(lambda d: 2 <= d <= 14), 'all': row(lambda d: True)}}
R['checks'] = {'games': len(games), 'accounts': len({v['name'] for v in games.values()}), 'games_with_windows': sum(1 for v in games.values() if v['nwin']),
               'credit_add_events': sum(1 for g, v in E.items() if v['kind'] in KINDS for e in v['ev'] if e['ty'] == 'cradd'),
               'games_with_credit_add': sum(1 for g, v in E.items() if v['kind'] in KINDS and any(e['ty'] == 'cradd' for e in v['ev']))}
json.dump(R, open(OUT, 'w'), indent=1)
print(json.dumps(R['checks']), json.dumps(R['bands']['2-14']))
