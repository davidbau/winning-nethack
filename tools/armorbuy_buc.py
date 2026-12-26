#!/usr/bin/env python3
"""Pet theft arrangement, repeated shop visits, and BUC outcomes of worn armor by how it was tested.
usage: armorbuy_buc.py EVDIR ANALYSIS.json SLOTS.json THEFTS.json OUT.json"""
import sys, os, json, glob, re, collections, random, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armorbuy_lib as L
EVDIR, ANALYSIS, SLOTS, THEFTS, OUT = sys.argv[1:6]
random.seed(4)
NOVERBOSE = {'Jamiro', 'rsa', 'recuerdo', 'Hamfist'}
ev = {}
for f in glob.glob(EVDIR + '/*.json'):
    d = json.load(open(f)); ev[(d['name'], d['start'])] = d
led = {}
for g in json.load(open(SLOTS)):
    if g.get('slots'): led[(g['name'], str(g['start']))] = g
AN = json.load(open(ANALYSIS)); TH = [t for t in json.load(open(THEFTS)) if t.get('theft')]
res = {}
# ---- thefts: arranged by the hero?
thg = collections.defaultdict(list)
for t in TH: thg[t['game']].append(t)
AR = {'ascended': collections.Counter(), 'near': collections.Counter()}; ARex = []
for g in AN:
    if g['game'] not in thg: continue
    evs = g['ev']; k = g['kind']
    drops = [e for e in evs if e['ev'] == 'hero_drop']; picks = [e for e in evs if e['ev'] == 'hero_pick']
    for t in thg[g['game']]:
        # the pet pick event for this theft: same item name, shortly before drop_t/retrieve_t
        pp = [e for e in evs if e['ev'] == 'pet_pick' and e.get('shop') and e['n'] == (t.get('n') or '') and e['t'] <= (t.get('drop_t') or t['t'] + 5) + 1 and e['t'] >= t['t'] - 5]
        if not pp: pp = [e for e in evs if e['ev'] == 'pet_pick' and e['t'] == t['t']]
        if not pp: AR[k]['no_pick_event'] += 1; continue
        pe = pp[-1]
        prior = [d for d in drops if d['n'] == pe['n'] and 0 <= pe['t'] - d['t'] <= 100 and d['d'] == pe['d']]
        if prior:
            d0 = prior[-1]; carried = [p for p in picks if p['n'] == pe['n'] and p.get('unpaid') and 0 <= d0['t'] - p['t'] <= 400 and p['d'] == pe['d']]
            how = 'hero_carried_shop_item_then_dropped' if carried else 'hero_dropped_own_item'
        else: how = 'pet_took_it_unprompted'
        AR[k][how] += 1; AR[k][how + (' / hero_out' if t.get('hero_outside_at_pick') else ' / hero_in')] += 1
        arm = L.is_armor(t['item']); AR[k]['armor_' + how if arm else 'other_' + how] += 1
        if len(ARex) < 20: ARex.append({'game': g['game'], 't': pe['t'], 'd': pe['d'], 'item': pe['item'], 'how': how, 'hero_shop': pe.get('hero_shop'), 'shop': pe['shop']})
res['theft_arrangement'] = {k: dict(v) for k, v in AR.items()}; res['theft_arrangement_examples'] = ARex
# ---- visits per shop level: theft games vs other games where the pet was seen in a shop
theft_games = set(thg)
V = {'theft': [], 'no_theft': []}
for g in AN:
    if g['name'] in NOVERBOSE: continue
    petin = {(v['d'], v['shop']) for v in g['visits'] if v.get('pet_seen_in')}
    if not petin: continue
    per = collections.Counter((v['d'], v['shop']) for v in g['visits'])
    for key in petin: V['theft' if g['game'] in theft_games else 'no_theft'].append((g['game'], per[key]))
res['visits_per_shop_level'] = {k: {'n': len(v), 'games': len({a for a, _ in v}), 'median': statistics.median(b for _, b in v) if v else None,
                                     'share_ge3': round(sum(1 for _, b in v if b >= 3) / len(v), 3) if v else None, 'share_ge5': round(sum(1 for _, b in v if b >= 5) / len(v), 3) if v else None} for k, v in V.items()}
# ---- BUC outcome of worn armor by how it was tested
def buc_of(raw):
    r = raw.lower()
    if re.search(r'\buncursed\b', r): return 'uncursed'
    if re.search(r'\bcursed\b', r): return 'cursed'
    if re.search(r'\bblessed\b', r): return 'blessed'
    return 'unknown'
T = collections.defaultdict(collections.Counter); Tex = collections.defaultdict(list)
stuck_games = collections.Counter(); wear_games = collections.Counter()
for g, G in led.items():
    if g not in ev or g[0] in NOVERBOSE: continue
    E = ev[g]['events']; k = ev[g]['kind']
    picks = [e for e in E if e['ev'] == 'pick' and not e.get('worn')]
    for slot, sts in G['slots'].items():
        for s in sts:
            if s['left_cens']: continue
            L0 = s['L']; tf = s['t_first']
            pk = [e for e in picks if e['letter'] == L0 and L.slot_of(e['item']) == slot and tf - 6000 <= e['t'] <= tf + 3]
            if not pk: T[(k, 'acquisition not recorded')]['n'] += 1; continue
            p = pk[-1]; st = L.stem(p['item']); tp = p['t']
            ev_ = []
            if any(e['ev'] in ('flash', 'altarok') and L.stem(e['item']) == st and tp - 800 <= e['t'] <= tf for e in E): ev_.append('altar')
            if any(e['ev'] == 'petpick' and L.stem(e['item']) == st and tp - 500 <= e['t'] <= tp + 3 for e in E): ev_.append('pet_picked')
            if any(e['ev'] == 'reluct' and tp - 100 <= e['t'] <= tp for e in E): ev_.append('pet_reluctant_near')
            if p.get('unpaid'): ev_.append('shop_try_on')
            label = '+'.join(ev_) if ev_ else 'no recorded test'
            b = buc_of(s['raw']); T[(k, label)][b] += 1; T[(k, label)]['n'] += 1
            T[(k, label)]['kept' if s['kept'] else 'tryon' if s['tryon'] else 'unclear'] += 1
            if b == 'cursed' and len(Tex[(k, label)]) < 4: Tex[(k, label)].append({'game': '|'.join(g), 'raw': s['raw'], 'tf': tf, 'pick': p['item'][:60]})
res['buc_by_test'] = {'%s | %s' % kk: dict(v) for kk, v in T.items()}
res['buc_cursed_examples'] = {'%s | %s' % kk: v for kk, v in Tex.items()}
for g, d in ev.items():
    if g[0] in NOVERBOSE: continue
    n_st = sum(1 for e in d['events'] if e['ev'] == 'stuck'); n_w = sum(1 for e in d['events'] if e['ev'] == 'wear')
    if n_st: stuck_games[d['kind']] += 1
    if n_w: wear_games[d['kind']] += 1
res['stuck'] = {k: {'games_with_cursed_stuck_message': stuck_games[k], 'games_with_wear_message': wear_games[k], 'stuck_events': sum(1 for g, d in ev.items() if d['kind'] == k for e in d['events'] if e['ev'] == 'stuck')} for k in ('ascended', 'near')}
json.dump(res, open(OUT, 'w'), indent=1)
print(json.dumps(res['theft_arrangement'], indent=0)); print(json.dumps(res['visits_per_shop_level'])); print(json.dumps(res['buc_by_test'], indent=0)); print(res['stuck'])
