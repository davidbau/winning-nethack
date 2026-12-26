#!/usr/bin/env python3
"""Aggregate petshop_analyze.py output.  usage: petshop_report.py ANALYSIS.json GAMES_DIR OUT.json"""
import json, sys, re, glob, collections, random, statistics as st
A = json.load(open(sys.argv[1])); gdir = sys.argv[2]
meta = {}
for f in glob.glob(gdir + '/*.json'):
    d = json.load(open(f)); meta[d['name'] + '|' + str(d['start'])] = d
def K(d): return 'ascended' if d['kind'] in ('asc', 'ascended') else 'near'
def band(d): return 'unk' if d is None else '1-4' if d <= 4 else '5-9' if d <= 9 else '10-14' if d <= 14 else '15-19' if d <= 19 else '20+'
ORDER = ['1-4', '5-9', '10-14', '15-19', '20+']
CL = [('scroll', r'scrolls?\b'), ('potion', r'potions?\b'), ('spellbook', r'spellbooks?\b'), ('wand', r'wands?\b'), ('ring', r'rings?\b'), ('amulet', r'amulets?\b'),
      ('container', r'\b(?:bag|sack|chest|box|case)\b'),
      ('armor', r'armor|mail|helm|helmet|boots|gloves|gauntlets|cloak|cope|shield|shirt|robe|cap\b|hat\b|jacket|shoes|bracers|mithril|plate|coat|cuirass|apron'),
      ('weapon', r'sword|dagger|axe|mace|spear|bow\b|arrows?|crossbow|bolts?|pick-axe|whip|club|hammer|flail|knife|lance|dart|sling|scimitar|katana|saber|trident|halberd|pike|polearm|glaive|bardiche|voulge|scalpel|mattock'),
      ('tool', r'lamp|lantern|candle|horn|whistle|key\b|lock pick|towel|blindfold|mirror|stethoscope|kit|marker|camera|drum|flute|harp|bell|opener|saddle|leash|crystal ball|figurine|beartrap|land mine|tinning|unicorn|pick'),
      ('food', r'ration|cram|lembas|\btins?\b|egg|corpse|apple|orange|banana|melon|carrot|pancake|candy|cookie|pear|slime mold|tripe|food'),
      ('gem', r'gems?\b|ruby|diamond|emerald|sapphire|opal|garnet|amethyst|jade|topaz|agate|jet\b|turquoise|zircon|citrine|aquamarine|stone|glass|rock')]
def cls(n):
    for c, p in CL:
        if re.search(p, n, re.I): return c
    return 'other'
def stype(shop):
    m = re.search(r"(?:'s|s') (.*)$", shop)
    return m.group(1) if m else shop
games = {k: {'all': set(), 'shop': set(), 'pet_in_shop': set(), 'theft': set(), 'theft_shop_goods': set(), 'theft_intent': set(), 'own': set(), 'cont_theft': set(), 'acct': {}} for k in ('ascended', 'near')}
for g, d in meta.items(): games[K(d)]['all'].add(g); games[K(d)]['acct'][g] = d['name']
visits = {k: collections.Counter() for k in games}; vis_pet = {k: collections.Counter() for k in games}
eps = []; shopvis = {k: collections.Counter() for k in games}
for p in A:
    k = p['kind']; g = p['game']
    if p['visits']: games[k]['shop'].add(g)
    for v in p['visits']:
        visits[k][band(v['d'])] += 1
        if v['pet_seen_in']: vis_pet[k][band(v['d'])] += 1; games[k]['pet_in_shop'].add(g)
        shopvis[k][stype(v['shop'])] += 1
    for e in p['episodes']:
        e = dict(e); e['kind'] = k; e['game'] = g; e['name'] = p['name']
        e['theft'] = e['outcome'].startswith('THEFT'); eps.append(e)
def goods(e):
    return e['theft'] and not e['hero_item'] and not e['buc_known']
R = {'counts': {}}
for e in eps:
    k = e['kind']
    if e['theft']:
        games[k]['theft'].add(e['game'])
        if goods(e): games[k]['theft_shop_goods'].add(e['game'])
        else: games[k]['own'].add(e['game'])
        if goods(e) and e['hero_outside_at_pick']: games[k]['theft_intent'].add(e['game'])
for k in games:
    G = games[k]
    R['counts'][k] = {'games_total': len(G['all']), 'games_with_shop_visit_seen': len(G['shop']), 'games_pet_seen_in_shop': len(G['pet_in_shop']),
                      'games_with_pet_theft_of_shop_goods': len(G['theft_shop_goods']), 'games_with_theft_incl_own_items': len(G['theft']),
                      'games_with_door_standing_theft': len(G['theft_intent']),
                      'visits_by_band': dict(visits[k]), 'visits_pet_seen_by_band': dict(vis_pet[k])}
# episodes of shop goods thefts: dedupe (game, t, n)
T = {}
for e in eps:
    if goods(e): T[(e['game'], e['n'], e.get('retrieve_t', e['t']))] = e
T = list(T.values())
R['thefts'] = {}
for k in games:
    S = [e for e in T if e['kind'] == k]
    R['thefts'][k] = {'n': len(S), 'by_band': dict(collections.Counter(band(e['d']) for e in S)),
                      'by_class': dict(collections.Counter(cls(e['n']) for e in S).most_common()),
                      'by_shop_type': dict(collections.Counter(stype(e['shop']) for e in S).most_common()),
                      'with_price': sum(1 for e in S if e['price']), 'price_sum_known': sum(e['price'] for e in S if e['price']),
                      'door_standing': sum(1 for e in S if e['hero_outside_at_pick']),
                      'items': collections.Counter(e['n'] for e in S).most_common(40),
                      'median_xl': st.median([e['xl'] for e in S if e['xl']] or [0])}
# per-game stats and account bootstrap of "theft games among pet-in-shop games"
random.seed(3)
def boot(k, num, den):
    accts = collections.defaultdict(lambda: [0, 0])
    for g in games[k][den]:
        accts[games[k]['acct'][g]][1] += 1
        if g in games[k][num]: accts[games[k]['acct'][g]][0] += 1
    L = list(accts.values()); vals = []
    for _ in range(2000):
        s = random.choices(L, k=len(L)); a = sum(x[0] for x in s); b = sum(x[1] for x in s); vals.append(a / b if b else 0)
    vals.sort(); return vals[100], vals[1900]
for k in games:
    c = R['counts'][k]
    c['theft_share_of_pet_in_shop_games'] = round(c['games_with_pet_theft_of_shop_goods'] / max(c['games_pet_seen_in_shop'], 1), 3)
    c['theft_share_ci'] = [round(x, 3) for x in boot(k, 'theft_shop_goods', 'pet_in_shop')]
    c['theft_share_of_all_games'] = round(c['games_with_pet_theft_of_shop_goods'] / max(c['games_total'], 1), 3)
# container thefts
cont = [e for e in eps if e['theft'] and e['container']]
R['containers'] = {'n': len(cont), 'own_or_known': sum(1 for e in cont if e['hero_item'] or e['buc_known'] or re.search(r'containing \d+ item', e['item'])),
                   'shop_floor_candidates': [(e['game'], e['d'], e['shop'], e['item'], e['hero_item'], e['buc_known']) for e in cont if not (e['hero_item'] or e['buc_known'] or re.search(r'containing \d+ item', e['item']))][:40],
                   'known_content_count_names': collections.Counter(re.search(r'containing (\d+) item', e['item']).group(1) for e in cont if re.search(r'containing \d+ item', e['item'])).most_common(),
                   'by_kind': dict(collections.Counter(e['kind'] for e in cont))}
out = collections.Counter(e['outcome'] for e in eps); R['outcomes'] = dict(out)
json.dump(R, open(sys.argv[3], 'w'), indent=1)
json.dump(T, open(sys.argv[3].replace('.json', '-thefts.json'), 'w'))
print(json.dumps({k: v for k, v in R.items() if k != 'thefts'}, indent=1)[:3500])
for k in R['thefts']:
    t = R['thefts'][k]; print(k, {a: b for a, b in t.items() if a != 'items'}); print('  items', t['items'][:25])
