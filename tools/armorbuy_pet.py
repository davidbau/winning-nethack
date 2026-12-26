#!/usr/bin/env python3
"""Do heroes arrange items for pets, and is pet theft combined with BUC testing?
usage: armorbuy_pet.py EVDIR ANALYSIS.json SLOTS.json OUT.json"""
import sys, os, json, glob, re, collections, random, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armorbuy_lib as L
EVDIR, ANALYSIS, SLOTS, OUT = sys.argv[1:5]
random.seed(3)
NOVERBOSE = {'Jamiro', 'rsa', 'recuerdo', 'Hamfist'}
ev = {}
for f in glob.glob(EVDIR + '/*.json'):
    d = json.load(open(f)); ev[(d['name'], d['start'])] = d
led = {}
for g in json.load(open(SLOTS)):
    if g.get('slots'): led[(g['name'], str(g['start']))] = g
AN = json.load(open(ANALYSIS))
def petlike(s):
    s = s.strip()
    return not re.match(r'^(?:The|A|An|It|You|Invisible|This|That)\b', s)
def cls_of(kind): return kind
res = {}
# ---------------- A. in-shop pet pick events and who set them up
A = {'ascended': collections.Counter(), 'near': collections.Counter()}
Aex = collections.defaultdict(list)
shopt = {}   # game -> list of (t, d) of shop events (for 'near a shop' tests)
for g in AN:
    k = g['kind']; name = g['name']
    if name in NOVERBOSE: continue
    evs = g['ev']
    shopt[g['game']] = [(e['t'], e['d']) for e in evs if e.get('shop') and e['ev'] in ('pet_pick', 'pet_drop', 'hero_drop', 'hero_pick', 'shk')]
    drops = [e for e in evs if e['ev'] == 'hero_drop']
    unpaid_picks = [e for e in evs if e['ev'] == 'hero_pick' and e.get('unpaid')]
    own_picks = [e for e in evs if e['ev'] == 'hero_pick' and not e.get('unpaid')]
    for e in evs:
        if e['ev'] != 'pet_pick' or not e.get('shop'): continue
        arm = L.is_armor(e['item'])
        n = e['n']
        prior = [d for d in drops if d['n'] == n and 0 <= e['t'] - d['t'] <= 100 and d['d'] == e['d']]
        if prior:
            d0 = prior[-1]
            carried = [p for p in unpaid_picks if p['n'] == n and 0 <= d0['t'] - p['t'] <= 400 and p['d'] == e['d']]
            how = 'hero_dropped_shop_item' if carried else 'hero_dropped_own_item'
        else:
            how = 'no_hero_drop'
        inside = e.get('hero_shop')
        for key in ('all', 'armor' if arm else 'nonarmor'):
            A[k][(key, how)] += 1
            A[k][(key, 'hero_in' if inside else 'hero_out')] += 1
            A[k][(key, how, 'hero_in' if inside else 'hero_out')] += 1
        if len(Aex[(k, how, arm)]) < 4: Aex[(k, how, arm)].append({'game': g['game'], 't': e['t'], 'd': e['d'], 'item': e['item'], 'shop': e['shop'], 'hero_shop': inside})
res['A'] = {k: {'/'.join(map(str, kk)): v for kk, v in c.items()} for k, c in A.items()}
res['A_examples'] = {'|'.join(map(str, kk)): v for kk, v in Aex.items()}
# games with in-shop armor pet picks
# ---------------- B. visits per shop level, theft games vs others
vis = {'theft': [], 'nothing': []}
theft_games = {g['game'] for g in AN if g['episodes']}
for g in AN:
    if g['name'] in NOVERBOSE: continue
    petin = [v for v in g['visits'] if v.get('pet_seen_in')]
    if not petin: continue
    per = collections.Counter((v['d'], v['shop']) for g2 in [g] for v in g['visits'])
    for key in {(v['d'], v['shop']) for v in petin}:
        vis['theft' if g['game'] in theft_games else 'nothing'].append(per[key])
res['B'] = {k: {'n': len(v), 'median_visits_per_shop': statistics.median(v) if v else None, 'share_ge3': sum(1 for x in v if x >= 3) / len(v) if v else None, 'share_ge5': sum(1 for x in v if x >= 5) / len(v) if v else None} for k, v in vis.items()}
# ---------------- E. non-shop armor events
def near_shop(g, t, d):
    return any(abs(t - a) <= 40 and d == b for a, b in shopt.get(g, []))
E = {'ascended': collections.Counter(), 'near': collections.Counter()}
Eg = {'ascended': collections.defaultdict(collections.Counter), 'near': collections.defaultdict(collections.Counter)}
Eex = collections.defaultdict(list)
base = {'ascended': [0, 0, 0, 0, 0, 0], 'near': [0, 0, 0, 0, 0, 0]}
bg = {'ascended': set(), 'near': set()}
for g, d in ev.items():
    k = d['kind']; name = g[0]
    gk = '%s|%s' % g
    if name in NOVERBOSE or not d['hl']: continue
    for i in range(6): base[k][i] += d['base'][i]
    bg[k].add(name)
    E_ = d['events']
    drops = [e for e in E_ if e['ev'] == 'drop' and L.is_armor(e['item'])]
    for e in E_:
        ns = near_shop(gk, e['t'], e['d']) if e['ev'] in ('drop', 'petpick', 'reluct', 'petdrop', 'flash', 'altarok') else False
        tag = 'shop' if ns else 'dungeon'
        if e['ev'] == 'reluct' and petlike(e['subj']):
            arm = L.is_armor(e['item']); E[k][(tag, 'reluct_any')] += 1; Eg[k][name]['reluct'] += 1
            if arm: E[k][(tag, 'reluct_armor')] += 1
            # did hero then pick up this item and wear it?
            st = L.stem(e['item']); later_pick = any(x['ev'] == 'pick' and L.stem(x['item']) == st and 0 <= x['t'] - e['t'] <= 80 for x in E_)
            later_wear = any(x['ev'] == 'wear' and L.stem(x['item']) == st and 0 <= x['t'] - e['t'] <= 800 for x in E_)
            if arm:
                E[k][(tag, 'reluct_armor_then_picked')] += int(later_pick); E[k][(tag, 'reluct_armor_then_worn')] += int(later_wear)
            if len(Eex[(k, 'reluct')]) < 6: Eex[(k, 'reluct')].append({'game': gk, 't': e['t'], 'd': e['d'], 'subj': e['subj'], 'item': e['item'], 'picked_after': later_pick})
        elif e['ev'] == 'drop' and L.is_armor(e['item']):
            adj = any(abs(a) <= 1 and abs(b) <= 1 for a, b in e['pets']); near3 = any(abs(a) <= 3 and abs(b) <= 3 for a, b in e['pets'])
            E[k][(tag, 'armor_drop')] += 1; E[k][(tag, 'armor_drop_adj')] += int(adj); E[k][(tag, 'armor_drop_near3')] += int(near3)
            st = L.stem(e['item'])
            follow = [x for x in E_ if x['ev'] in ('petpick', 'reluct') and 0 <= x['t'] - e['t'] <= 60 and (x['ev'] == 'petpick' and L.stem(x['item']) == st or x['ev'] == 'reluct' and petlike(x['subj']))]
            if near3 and follow:
                E[k][(tag, 'armor_drop_near3_then_pet_interacts')] += 1
                if len(Eex[(k, 'drop_then_pet')]) < 6: Eex[(k, 'drop_then_pet')].append({'game': gk, 't': e['t'], 'd': e['d'], 'item': e['item'], 'then': [(x['ev'], x['t'], x.get('item')) for x in follow][:3]})
            Eg[k][name]['armor_drop'] += 1; Eg[k][name]['armor_drop_near3'] += int(near3)
        elif e['ev'] == 'petpick' and petlike(e['subj']):
            st = L.stem(e['item']); pre = [x for x in drops if L.stem(x['item']) == st and 0 <= e['t'] - x['t'] <= 100]
            E[k][(tag, 'petpick_armor')] += 1; E[k][(tag, 'petpick_armor_after_hero_drop')] += int(bool(pre))
            later = any(x['ev'] == 'pick' and L.stem(x['item']) == st and 0 <= x['t'] - e['t'] <= 400 for x in E_)
            E[k][(tag, 'petpick_armor_then_hero_picked')] += int(later)
            Eg[k][name]['petpick_armor'] += 1
            if len(Eex[(k, 'petpick')]) < 8: Eex[(k, 'petpick')].append({'game': gk, 't': e['t'], 'd': e['d'], 'item': e['item'], 'shop': ns, 'after_hero_drop': bool(pre), 'hero_picked_after': later})
        elif e['ev'] in ('flash', 'altarok'):
            arm = e.get('arm', True) and L.is_armor(e['item'])
            if arm:
                key = 'altar_black' if e.get('color') == 'black' else 'altar_amber' if e.get('color') == 'amber' else 'altar_uncursed'
                E[k][(tag, key)] += 1; Eg[k][name]['altar_test'] += 1
res['E'] = {k: {'/'.join(kk): v for kk, v in c.items()} for k, c in E.items()}
res['E_base'] = {k: {'messages': v[0], 'pet_adj': v[1], 'pet_near3': v[2], 'drops_any': v[3], 'drops_adj': v[4], 'drops_near3': v[5], 'games': len(bg[k])} for k, v in base.items()}
res['E_examples'] = {'|'.join(kk): v for kk, v in Eex.items()}
res['E_games'] = {k: {'games_with_reluct': sum(1 for n, c in Eg[k].items() if c['reluct']), 'games_with_armor_drop': sum(1 for n, c in Eg[k].items() if c['armor_drop']),
                      'games_with_armor_petpick': sum(1 for n, c in Eg[k].items() if c['petpick_armor']), 'games_with_altar_test': sum(1 for n, c in Eg[k].items() if c['altar_test'])} for k in Eg}
json.dump(res, open(OUT, 'w'), indent=1)
print(json.dumps(res['A'], indent=0)[:3000]); print(res['B']); print(json.dumps(res['E'], indent=0)); print(res['E_base']); print(res['E_games'])
