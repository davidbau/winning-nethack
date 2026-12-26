#!/usr/bin/env python3
"""Tables from shopbag baskets.json / plain.json (copied from quadro ~/nao/events/shopbag).
usage: shopbag_analyze.py DIR OUTBASE   -> OUTBASE.json and OUTBASE.md"""
import json, os, sys, random, re, collections, statistics as st
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopbag_ledger import cls

D, OUT = sys.argv[1], sys.argv[2]
B = json.load(open(D + '/baskets.json')); P = json.load(open(D + '/plain.json'))
B = [b for b in B if b['d'] is not None]; P = [p for p in P if p['d'] is not None]
ORDER = ['1-4', '5-9', '10-14', '15+']
def band(d): return '1-4' if d <= 4 else '5-9' if d <= 9 else '10-14' if d <= 14 else '15+'
CLS = ['tool', 'potion', 'scroll', 'food', 'armor', 'spellbook', 'wand', 'ring', 'amulet', 'weapon', 'gem', 'other']

def btype(b):
    if b['sold']: return 'A buy-back of own container after selling it'
    if b['puts'] and b['put_sum'] == b['amount']: return 'B basket identified (put-ins sum to price)'
    if b['puts']: return 'B2 basket partly identified'
    if 'and its contents' in b['item'] and b['boxprice'] == b['amount']: return 'C container only (price = container price)'
    return 'D contents unknown'
for b in B: b['type'] = btype(b)

for p in P: p['cls'] = cls(p['item']); p['band'] = band(p['d'])

def resample(rows, key_acct, stat, reps=1000, seed=5):
    random.seed(seed)
    by = collections.defaultdict(list)
    for r in rows: by[key_acct(r)].append(r)
    accts = list(by)
    vals = []
    for _ in range(reps):
        s = [r for a in random.choices(accts, k=len(accts)) for r in by[a]]
        v = stat(s)
        if v is not None: vals.append(v)
    vals.sort()
    return (vals[int(0.05 * len(vals))], vals[int(0.95 * len(vals))]) if vals else (None, None)

res = {}
for kind in ('ascended', 'near'):
    rows = [p for p in P if p['kind'] == kind]; bk = [b for b in B if b['kind'] == kind]
    games = {(p['game'], p['start']) for p in rows}
    r = dict(purchases=len(rows), games_with_purchase=len(games), accounts=len({p['game'] for p in rows}),
             median_price=st.median(p['amount'] for p in rows))
    r['by_band'] = {b: len([p for p in rows if p['band'] == b]) for b in ORDER}
    tot_g = sum(p['amount'] for p in rows)
    r['class_count'] = {}; r['class_gold'] = {}
    for c in CLS:
        n = [p for p in rows if p['cls'] == c]
        sh = lambda s, c=c: (len([p for p in s if p['cls'] == c]) / len(s)) if s else None
        gsh = lambda s, c=c: (sum(p['amount'] for p in s if p['cls'] == c) / max(1, sum(p['amount'] for p in s)))
        r['class_count'][c] = dict(n=len(n), share=len(n) / len(rows), ci=resample(rows, lambda p: p['game'], sh))
        r['class_gold'][c] = dict(gold=sum(p['amount'] for p in n), share=sum(p['amount'] for p in n) / tot_g,
                                  ci=resample(rows, lambda p: p['game'], gsh))
    r['class_by_band'] = {b: dict(collections.Counter(p['cls'] for p in rows if p['band'] == b)) for b in ORDER}
    r['bag_types'] = dict(collections.Counter(b['type'] for b in bk))
    r['bag_by_account'] = dict(collections.Counter(b['game'] for b in bk).most_common(6))
    r['bag_total'] = len(bk)
    # without the dominant account in the bag buy-back loop
    top = collections.Counter(b['game'] for b in bk).most_common(1)
    r['top_bag_account'] = top[0] if top else None
    r['shops'] = dict(collections.Counter((p['shop'] or 'unknown').split("'s ")[-1] for p in rows).most_common(10))
    r['izchak_lighting'] = len([p for p in rows if p['shop'] and 'lighting' in p['shop']])
    r['dlvl5_8'] = len([p for p in rows if 5 <= p['d'] <= 8])
    # per-visit totals: group by (game, shop turn window 60 turns, level)
    vis = collections.defaultdict(lambda: [0, 0])
    for p in rows:
        key = (p['game'], p['start'], p['d'], p['t'] // 120)
        vis[key][0] += 1; vis[key][1] += p['amount']
    r['visits'] = len(vis); r['median_items_per_visit'] = st.median(v[0] for v in vis.values())
    r['median_spend_per_visit'] = st.median(v[1] for v in vis.values())
    res[kind] = r

# same table without the single account that did the bag buy-back loop
nol = {}
for kind in ('ascended', 'near'):
    rows = [p for p in P if p['kind'] == kind and p['game'] != 'beginnerplayer']
    nol[kind] = dict(purchases=len(rows), class_share={c: round(len([p for p in rows if p['cls'] == c]) / len(rows), 3) for c in CLS},
                     gold_share={c: round(sum(p['amount'] for p in rows if p['cls'] == c) / sum(p['amount'] for p in rows), 3) for c in CLS})
res['without_beginnerplayer'] = nol
examples = [dict(game=b['game'], t=b['t'], d=b['d'], shop=b['shopname'], item=b['item'][:60], amount=b['amount'], type=b['type'],
                 puts=[(p['item'][:40], p['price']) for p in b['puts']][:6], sold=b['sold'][:3]) for b in B if b['game'] != 'beginnerplayer']
res['non_loop_bag_purchases'] = examples
json.dump(res, open(OUT + '.json', 'w'), indent=1, default=str)

L = []
for kind in ('ascended', 'near'):
    r = res[kind]
    L.append('## %s: %d ordinary purchases in %d games (%d accounts), median price %d' % (kind, r['purchases'], r['games_with_purchase'], r['accounts'], r['median_price']))
    L.append('by Dlvl band: ' + ', '.join('%s %d' % (b, n) for b, n in r['by_band'].items()))
    L.append('| class | purchases | share (90% CI, resampling accounts) | gold | gold share (90% CI) |\n|---|---:|---|---:|---|')
    for c in CLS:
        a, g = r['class_count'][c], r['class_gold'][c]
        L.append('| %s | %d | %.0f%% (%.0f-%.0f) | %d | %.0f%% (%.0f-%.0f) |' % (c, a['n'], 100 * a['share'], 100 * a['ci'][0], 100 * a['ci'][1], g['gold'], 100 * g['share'], 100 * g['ci'][0], 100 * g['ci'][1]))
    L.append('bag purchases: %d, types %s, top accounts %s' % (r['bag_total'], r['bag_types'], r['bag_by_account']))
    L.append('visits (120-turn groups) %d, median %s items and %s zm per visit; lighting-store purchases %d; Dlvl 5-8 purchases %d\n' % (r['visits'], r['median_items_per_visit'], r['median_spend_per_visit'], r['izchak_lighting'], r['dlvl5_8']))
open(OUT + '.md', 'w').write('\n'.join(L))
print('\n'.join(L))
