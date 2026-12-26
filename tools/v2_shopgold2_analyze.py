#!/usr/bin/env python3
# v2 copy of shopgold2_analyze.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Shop tables without the credit-cloning loop (shopgold2).
usage: shopgold2_analyze.py EVENTS.json BASKETS.json OUTBASE
EVENTS.json  from shopgold2_extract.py (quadro ~/nao/events/shopgold2/events.json)
BASKETS.json from shopbag_ledger.py (quadro ~/nao/events/shopbag/baskets.json)
Reads data/shopgold2-windows.json and data/petshop-thefts.json.  Writes OUTBASE.json and OUTBASE.md."""
import json, os, sys, re, random, collections, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data', 'v2')
sys.path.insert(0, HERE)
from v2_shopbag_ledger import cls
random.seed(7)
E = json.load(open(sys.argv[1])); B = json.load(open(sys.argv[2])); OUT = sys.argv[3]
W = json.load(open(os.path.join(DATA, 'shopgold2-windows.json')))
TH = [t for t in json.load(open(os.path.join(DATA, 'petshop-thefts.json'))) if t.get('theft')]
KINDS = ('ascended', 'near'); BANDS = ['1-4', '5-9', '10-14', '15+']
def band(d): return '1-4' if d <= 4 else '5-9' if d <= 9 else '10-14' if d <= 14 else '15+'
def norm(it):
    it = re.sub(r'^(?:the |an? |\d+ )', '', it.strip()); it = re.sub(r'^(?:uncursed |cursed |blessed )', '', it)
    it = re.sub(r'^[+-]\d+ ', '', it); it = re.sub(r' \(.*?\)', '', it); it = re.sub(r'\{.*?\}', '', it)
    it = re.sub(r'\s+called .*', '', it)
    it = re.sub(r'(potions|scrolls|rings|wands|spellbooks|rations|tins|candles|arrows|daggers|darts)\b', lambda m: m.group(1)[:-1], it)
    return it.strip()
def btype(b):
    if b['sold']: return 'A'
    if b['puts'] and b['put_sum'] == b['amount']: return 'B'
    if b['puts']: return 'B2'
    if 'and its contents' in b['item'] and b['boxprice'] == b['amount']: return 'C'
    return 'D'
BT = {(b['game'], b['start'], b['t'], b['amount']): b for b in B}
def inwin(g, d, t):
    """None, 'clone' or 'resale' (clone wins when both match)"""
    w = W.get(g)
    if not w: return None
    m = {w2[4] for w2 in w['windows'] if w2[0] == d and w2[1] <= t <= w2[2]}
    return 'clone' if 'clone' in m else 'resale' if m else None

games = {}
for g, v in E.items():
    obs = {int(d): n for d, n in v['obs_by_d'].items()}
    wt = collections.Counter()
    for w in (W.get(g) or {'windows': []})['windows']: wt[w[0]] += w[2] - w[1]
    for d, n in wt.items():
        if d in obs: obs[d] = max(0, obs[d] - n)
    seen = set(); ev = []
    for e in v['ev']:
        if e['d'] is None: continue
        k = (e['ty'], e['t'], e['text'], e['amt'])
        if k in seen: continue
        seen.add(k); e = dict(e); e['mech'] = inwin(g, e['d'], e['t']); e['trick'] = bool(e['mech']); ev.append(e)
    games[g] = dict(kind=v['kind'], name=v['name'], start=v['start'], obs=obs, ev=ev)
# pet thefts
for t in TH:
    if t['d'] is None: continue
    g = t['game']
    if g in games: games[g].setdefault('thefts', []).append(t)

def resample(units, stat, reps=1000):
    """units: dict account -> list of per-game tuples; stat(list of tuples) -> value"""
    accts = list(units); out = []
    for _ in range(reps):
        s = [x for a in random.choices(accts, k=len(accts)) for x in units[a]]
        r = stat(s)
        if r is not None: out.append(r)
    out.sort()
    return (out[int(0.05 * len(out))], out[int(0.95 * len(out))]) if out else (None, None)

def rate_row(kind, sel):
    """sel(d) -> bool for the Dlvl set.  returns a dict with counts and per-1000-turn rates"""
    units = collections.defaultdict(list)
    for g, v in games.items():
        if v['kind'] != kind: continue
        obs = sum(n for d, n in v['obs'].items() if sel(d))
        ev = [e for e in v['ev'] if sel(e['d']) and not e['trick']]
        bi = [e for e in ev if e['ty'] == 'buy']
        # basket purchases with identified contents are shop goods; buy-backs (type A) are not
        bb = [e for e in ev if e['ty'] == 'buybag' and btype(BT.get((v['name'], v['start'], e['t'], e['amt']), dict(sold=None, puts=None, item=e['text'], boxprice=None, put_sum=0, amount=e['amt']))) != 'A']
        si = [e for e in ev if e['ty'] == 'sell']; sb = [e for e in ev if e['ty'] == 'sellbag']
        th = [t for t in v.get('thefts', []) if sel(t['d'])]
        hs = [e for e in ev if e['ty'] == 'stole']
        units[v['name']].append((obs, len(bi), sum(e['amt'] for e in bi), len(bb), sum(e['amt'] for e in bb), len(si), sum(e['amt'] for e in si),
                                 len(sb), sum(e['amt'] for e in sb), len(th), len(hs), 1 if obs > 0 else 0,
                                 1 if (bi or bb) else 0, 1 if (si or sb) else 0, 1 if (th or hs) else 0, v['start'] and 1))
    def tot(s, i): return sum(x[i] for x in s)
    def rt(i): return lambda s: (1000.0 * tot(s, i) / tot(s, 0)) if tot(s, 0) else None
    allg = [x for a in units for x in units[a]]
    names = ['obs', 'buy_items', 'buy_gold', 'basket_items', 'basket_gold', 'sell_items', 'sell_gold', 'sellbag_n', 'sellbag_gold',
             'pet_thefts', 'hero_stole', 'games_observed', 'games_buy', 'games_sell', 'games_steal']
    r = {n: tot(allg, i) for i, n in enumerate(names)}
    for n, i in (('buy_items', 1), ('buy_gold', 2), ('sell_items', 5), ('sell_gold', 6), ('pet_thefts', 9)):
        r[n + '_per1k'] = round(rt(i)(allg), 3) if tot(allg, 0) else None
        r[n + '_ci'] = [round(x, 3) if x is not None else None for x in resample(units, rt(i))] if tot(allg, 0) else None
    r['accounts'] = len(units)
    return r

R = {'bands': {}, 'dlvl': {}}
for kind in KINDS:
    R['bands'][kind] = {b: rate_row(kind, lambda d, b=b: band(d) == b) for b in BANDS}
    R['dlvl'][kind] = {d: rate_row(kind, lambda x, d=d: x == d) for d in range(1, 16)}
    R['bands'][kind]['all'] = rate_row(kind, lambda d: True)

# trick flows (credit numbers for clone windows come from the credclone detector: minted and drained)
CC = {g['game']: g for g in json.load(open(os.path.join(DATA, 'credclone-all-games.json')))}
TF = {}
for g, w in W.items():
    v = games[g]
    for mech in ('clone', 'resale'):
        ev = [e for e in v['ev'] if e['mech'] == mech]
        ws = [x for x in w['windows'] if x[4] == mech]
        if not ws: continue
        TF[g + '|' + mech] = dict(game=g, mech=mech, kind=v['kind'], windows=len(ws), turns=sum(x[2] - x[1] for x in ws),
                 credit_minted=(CC[g]['minted'] if mech == 'clone' and g in CC else None), cash_drained=(CC[g]['drained'] if mech == 'clone' and g in CC else None),
                 sale_gold_in_windows=sum(e['amt'] for e in ev if e['ty'] in ('sell', 'sellbag')), sells=len([e for e in ev if e['ty'] in ('sell', 'sellbag')]),
                 bought_n=len([e for e in ev if e['ty'] in ('buy', 'buybag')]), bought_gold=sum(e['amt'] for e in ev if e['ty'] in ('buy', 'buybag')),
                 bagbuy_n=len([e for e in ev if e['ty'] == 'buybag']), levels=sorted({e['d'] for e in ev}))
R['trick'] = TF
R['trick_totals'] = {k: {mech: {f: sum(x[f] or 0 for x in TF.values() if x['kind'] == k and x['mech'] == mech) for f in ('credit_minted', 'cash_drained', 'sale_gold_in_windows', 'sells', 'bought_n', 'bought_gold', 'bagbuy_n')} | {'games': len([x for x in TF.values() if x['kind'] == k and x['mech'] == mech]), 'accounts': len({x['game'].split('|')[0] for x in TF.values() if x['kind'] == k and x['mech'] == mech})} for mech in ('clone', 'resale')} for k in KINDS}
sh = {}
for kind in KINDS:
    allv = [e for g, v in games.items() if v['kind'] == kind for e in v['ev']]
    sh[kind] = {}
    for mech in (None, 'clone', 'resale'):
        sub = [e for e in allv if e['mech'] == mech]
        sh[kind][str(mech)] = dict(buys=len([e for e in sub if e['ty'] in ('buy', 'buybag')]), buy_gold=sum(e['amt'] for e in sub if e['ty'] in ('buy', 'buybag')),
                                   sell_items=len([e for e in sub if e['ty'] in ('sell', 'sellbag')]), sell_gold=sum(e['amt'] for e in sub if e['ty'] in ('sell', 'sellbag')),
                                   buybag=len([e for e in sub if e['ty'] == 'buybag']))
R['trick_share'] = sh

# item tables
def items_for(kind):
    buys = []; sells = []; basket_unknown = 0; buybacks = 0; basket_expanded = 0
    for g, v in games.items():
        if v['kind'] != kind: continue
        for e in v['ev']:
            if e['trick']: continue
            if e['ty'] == 'buy': buys.append((v['name'], v['start'], e['d'], e['amt'], norm(e['text']), e['shop'], e['t'], e['text']))
            elif e['ty'] == 'sell': sells.append((v['name'], v['start'], e['d'], e['amt'], norm(e['text']), e['shop'], e['t'], e['text']))
            elif e['ty'] == 'buybag':
                b = BT.get((v['name'], v['start'], e['t'], e['amt']))
                ty = btype(b) if b else 'D'
                if ty == 'A': buybacks += 1
                elif ty == 'B':
                    basket_expanded += 1
                    for p in b['puts']: buys.append((v['name'], v['start'], e['d'], p['price'], norm(p['item']), e['shop'], e['t'], p['item']))
                else: basket_unknown += 1
    return buys, sells, dict(buybacks_removed=buybacks, baskets_expanded=basket_expanded, baskets_not_expanded=basket_unknown)
CLS = ['tool', 'potion', 'scroll', 'food', 'armor', 'spellbook', 'wand', 'ring', 'amulet', 'weapon', 'gem', 'other']
def class_table(rows):
    out = {}; N = len(rows); G = sum(r[3] for r in rows) or 1
    for c in CLS:
        sub = [r for r in rows if cls(r[7]) == c]
        units = collections.defaultdict(list)
        for r in rows: units[r[0]].append((1, r[3], 1 if cls(r[7]) == c else 0, r[3] if cls(r[7]) == c else 0))
        shr = lambda s: (sum(x[2] for x in s) / sum(x[0] for x in s)) if s else None
        gsh = lambda s: (sum(x[3] for x in s) / max(1, sum(x[1] for x in s))) if s else None
        out[c] = dict(n=len(sub), share=len(sub) / N, share_ci=resample(units, shr, 500), gold=sum(r[3] for r in sub), gold_share=sum(r[3] for r in sub) / G, gold_ci=resample(units, gsh, 500))
    return out
IT = {}
for kind in KINDS:
    buys, sells, info = items_for(kind)
    top = lambda rows, key: collections.Counter(r[4] for r in rows).most_common(15) if key == 'n' else None
    gb = collections.Counter(); gs = collections.Counter()
    for r in buys: gb[r[4]] += r[3]
    for r in sells: gs[r[4]] += r[3]
    IT[kind] = dict(info=info, buys=len(buys), sells=len(sells), buy_gold=sum(r[3] for r in buys), sell_gold=sum(r[3] for r in sells),
                    buy_accounts=len({r[0] for r in buys}), sell_accounts=len({r[0] for r in sells}),
                    top_bought_n=collections.Counter(r[4] for r in buys).most_common(20), top_sold_n=collections.Counter(r[4] for r in sells).most_common(20),
                    top_bought_gold=gb.most_common(15), top_sold_gold=gs.most_common(15),
                    buy_classes=class_table(buys), sell_classes=class_table(sells),
                    buy_median=st.median(r[3] for r in buys), sell_median=st.median(r[3] for r in sells))
    # per-visit
    vis = collections.defaultdict(lambda: [0, 0, 0, 0])
    for r in buys: k = (r[0], r[1], r[2], r[5], r[6] // 120); vis[k][0] += 1; vis[k][1] += r[3]
    for r in sells: k = (r[0], r[1], r[2], r[5], r[6] // 120); vis[k][2] += 1; vis[k][3] += r[3]
    IT[kind]['visits'] = len(vis)
    IT[kind]['visit_median_buy_items'] = st.median(v[0] for v in vis.values() if v[0]) if any(v[0] for v in vis.values()) else None
    IT[kind]['visit_median_sell_items'] = st.median(v[2] for v in vis.values() if v[2]) if any(v[2] for v in vis.values()) else None
    sty = collections.Counter(); styg = collections.Counter(); sts = collections.Counter(); stsg = collections.Counter()
    for r in buys:
        t = (r[5] or 'unknown').split("'s ")[-1]; sty[t] += 1; styg[t] += r[3]
    for r in sells:
        t = (r[5] or 'unknown').split("'s ")[-1]; sts[t] += 1; stsg[t] += r[3]
    IT[kind]['shop_types_buy'] = [(t, n, styg[t]) for t, n in sty.most_common(8)]
    IT[kind]['shop_types_sell'] = [(t, n, stsg[t]) for t, n in sts.most_common(8)]
    # per-band class mix for buys
    IT[kind]['buy_class_by_band'] = {b: dict(collections.Counter(cls(r[7]) for r in buys if band(r[2]) == b)) for b in BANDS}
R['items'] = IT

# contamination check: accounts with repeated bag/credit patterns left after windows
chk = collections.defaultdict(lambda: dict(games=set(), sellbag=0, buybag=0, cradd=0, crred=0, sellbag_gold=0, cradd_gold=0))
vis = collections.defaultdict(collections.Counter)
for g, v in games.items():
    for e in v['ev']:
        if e['trick']: continue
        vis[(g, e['d'], e['shop'], e['t'] // 120)][e['ty']] += 1
        c = chk[v['name']]
        if e['ty'] == 'sellbag': c['sellbag'] += 1; c['sellbag_gold'] += e['amt']; c['games'].add(g)
        if e['ty'] == 'buybag': c['buybag'] += 1; c['games'].add(g)
        if e['ty'] == 'cradd': c['cradd'] += 1; c['cradd_gold'] += e['amt']; c['games'].add(g)
        if e['ty'] == 'crred': c['crred'] += 1
rep = []
for a, c in chk.items():
    if c['sellbag'] >= 5 or c['buybag'] >= 3 or c['cradd'] >= 5:
        rep.append(dict(account=a, games=len(c['games']), **{k: v for k, v in c.items() if k != 'games'}))
rep.sort(key=lambda r: -(r['sellbag'] + r['buybag'] + r['cradd']))
R['remaining_bag_credit_accounts'] = rep
R['remaining_visits'] = sorted([[k[0], k[1], k[2], k[3] * 120, dict(c)] for k, c in vis.items() if c['sellbag'] + c['buybag'] >= 3 or c['cradd'] >= 3], key=lambda r: -sum(r[4].values()))[:25]
json.dump(R, open(OUT + '.json', 'w'), indent=1, default=str)
print('ok')
