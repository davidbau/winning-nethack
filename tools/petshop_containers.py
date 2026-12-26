#!/usr/bin/env python3
"""Container and credit families from petshop_analyze.py output.  usage: petshop_containers.py ANALYSIS.json OUT.json"""
import json, sys, re, collections
A = json.load(open(sys.argv[1])); out = collections.defaultdict(list)
SHOPT = r"(?:general store|used armor dealership|second-hand bookstore|liquor emporium|antique weapons outlet|delicatessen|jewelers|quality apparel and accessories|hardware store|rare books|health food store|lighting store)"
for p in A:
    ev = p['ev']; k = p['kind']
    # (b) hero puts unpaid shop goods into own container: episodes = runs of 'You put ... (unpaid' within 30 turns
    last = None
    for i, e in enumerate(ev):
        if e['ev'] == 'shk' and re.search(r'You put .*unpaid.* into (?:the|your) ', e['x']):
            if last is not None and e['t'] - last['t'] <= 30: last['n'] += 1; last['t'] = e['t']; continue
            last = {'kind': k, 'game': p['game'], 'd': e['d'], 't0': e['t'], 't': e['t'], 'n': 1, 'into': re.search(r'into (?:the|your) ([\w ]+)', e['x']).group(1)}
            out['unpaid_put'].append(last)
    for ep in out['unpaid_put']:
        if ep['game'] != p['game'] or 'outcome' in ep: continue
        ep['outcome'] = 'no payment or theft message seen'
        for e in ev:
            if e['ev'] == 'shk' and ep['t0'] <= e['t'] <= ep['t'] + 600:
                if re.search(r'You bought .*(?:contents|unpaid)', e['x']) or re.search(r'You bought', e['x']): ep['outcome'] = 'paid'; break
                if re.search(r'You stole|escaped the shop', e['x']): ep['outcome'] = 'left without paying'; break
    # (a)/(c) containers carried out by the pet
    for e in p['episodes']:
        if e['container'] and e['outcome'].startswith('THEFT'):
            e2 = dict(e); e2['kind'] = k; e2['game'] = p['game']
            m = re.search(r'containing (\d+) item', e['item']); e2['contents_count_known'] = int(m.group(1)) if m else None
            # contents seen: a menu screen mentioning the container within 400 turns after retrieval
            seen = None
            for f in p['ev']:
                if f['ev'] == 'menu' and e.get('retrieve_t') is not None and e['retrieve_t'] <= f['t'] <= e['retrieve_t'] + 400:
                    txt = '\n'.join(f['scr'])
                    if re.search(r'Take out what|Put in what|Contents of|Do what with', txt):
                        seen = [l.strip()[:60] for l in f['scr'] if re.match(r'\s*[a-zA-Z] - ', l.split('|')[-1] if False else l.strip()[:4] and l) ][:12]; break
            e2['contents_menu'] = seen
            out['pet_carried_container'].append(e2)
    # credit
    for e in ev:
        if e['ev'] == 'hero_drop' and e['shop'] and re.search(r'^\d* ?gold piece', e['item']): out['gold_dropped_in_shop'].append({'kind': k, 'game': p['game'], 'd': e['d'], 't': e['t'], 'x': e['x']})
    for i, e in enumerate(ev):
        if e['ev'] == 'pet_pick' and re.search(r'gold piece', e['item']) and e['shop']: out['pet_picks_gold_in_shop'].append({'kind': k, 'game': p['game'], 't': e['t'], 'x': e['x']})
    # selling and buying contents of own bag
    for e in ev:
        if e['ev'] == 'shk' and re.search(r'You (?:sold|bought) the contents of your', e['x']):
            out['own_bag_contents_trade'].append({'kind': k, 'game': p['game'], 'd': e['d'], 't': e['t'], 'x': e['x'][:110]})
summ = {}
for key, v in out.items():
    summ[key] = {'n': len(v), 'by_kind': dict(collections.Counter(x['kind'] for x in v)), 'games': len({x['game'] for x in v})}
summ['unpaid_put_outcomes'] = {a + ' / ' + str(b): n for (a, b), n in collections.Counter((x['kind'], x.get('outcome')) for x in out['unpaid_put']).most_common()}
json.dump({'summary': summ, 'rows': out}, open(sys.argv[2], 'w'), indent=1, default=str)
print(json.dumps(summ, indent=1, default=str))
for x in out['pet_carried_container'][:30]: print(x['kind'], x['game'], 'Dlvl', x['d'], x['shop'], '|', x['item'], '| contents known:', x['contents_count_known'], '| menu seen:', bool(x['contents_menu']))
for x in out['own_bag_contents_trade'][:8]: print(x)
