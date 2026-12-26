#!/usr/bin/env python3
"""Second-pass summaries for the story: vault visits, Elbereth and prayer situations, writes, names, wishes, genocides, intrinsics.

usage: events_story_data.py EVENTDIR OUT.json
"""
import collections, json, os, re, sys

def q(v, p):
    v = sorted(v); return v[min(len(v) - 1, int(len(v) * p))] if v else None

def main():
    d, outp = sys.argv[1:3]
    G = json.load(open(os.path.join(d, 'pieces.json')))
    out = {k: collections.defaultdict(list) for k in ('vault', 'elbereth', 'prayer', 'write', 'name', 'wish', 'genocide', 'intrinsic', 'drops', 'shop')}
    res = {}
    for g in G:
        ev = [json.loads(l) for l in open(os.path.join(d, g['game'] + '.jsonl'))]
        kind = g['kind']
        # vault visits: cluster vault-flagged gold pickups
        vp = [e for e in ev if e['trick'] == 'gold_pickup' and e.get('vault') and e['t'] is not None]
        visits = []
        for e in sorted(vp, key=lambda e: e['t']):
            if visits and e['t'] - visits[-1]['end'] <= 150 and e['d'] == visits[-1]['d']:
                visits[-1]['end'] = e['t']; visits[-1]['gold'] += e['amount']
            else:
                visits.append({'start': e['t'], 'end': e['t'], 'd': e['d'], 'gold': e['amount'], 'xl': e.get('xl')})
        for v in visits:
            opens = [e for e in ev if e['trick'] == 'vault_opening' and e['t'] is not None and 0 <= v['start'] - e['t'] <= 400 and e['d'] == v['d']]
            guard = [e for e in ev if e['trick'] == 'vault_guard' and e['t'] is not None and 0 <= e['t'] - v['start'] <= 200]
            v['entry'] = 'dug' if opens else 'other'; v['outcome'] = 'caught' if guard else 'heist'; v['game'] = g['game']; v['kind'] = kind
            out['vault'][kind].append(v)
        for e in ev:
            t = e['trick']
            if t == 'elbereth': out['elbereth'][kind].append(e)
            elif t == 'prayer': out['prayer'][kind].append(e)
            elif t == 'write_prompt' and len(e.get('text', '')) >= 4: out['write'][kind].append(e)
            elif t == 'name_prompt': out['name'][kind].append(e)
            elif t == 'wish_prompt' and len(e.get('text', '')) >= 5: out['wish'][kind].append(e)
            elif t == 'genocide_prompt' and e.get('text'): out['genocide'][kind].append(e)
            elif t.startswith('intrinsic_'): out['intrinsic'][kind].append(e)
            elif t == 'drop_item': out['drops'][kind].append(e)
            elif t in ('shop_sold', 'shop_bought'): out['shop'][kind].append(e)
    S = {}
    for kind in ('ascended', 'near'):
        V = out['vault'][kind]
        S.setdefault('vault', {})[kind] = {'visits': len(V), 'games': len({v['game'] for v in V}), 'dug': sum(v['entry'] == 'dug' for v in V),
            'heist': sum(v['outcome'] == 'heist' for v in V), 'caught': sum(v['outcome'] == 'caught' for v in V),
            'gold_median': q([v['gold'] for v in V], .5), 'start_median': q([v['start'] for v in V], .5), 'dlvl_median': q([v['d'] for v in V if v['d']], .5)}
        E = out['elbereth'][kind]
        hp = [e['hp'] / e['mhp'] for e in E if e.get('hp') and e.get('mhp')]
        S.setdefault('elbereth', {})[kind] = {'n': len(E), 'games': len({e['x'] and 1 for e in E}), 'hp_lt_half': sum(h < .5 for h in hp), 'hp_n': len(hp),
            'hostile_adjacent_gt0': sum(e.get('hostile_adjacent', 0) > 0 for e in E), 'by_dlvl_band': {b: sum(1 for e in E if e.get('d') and lo <= e['d'] <= hi) for b, (lo, hi) in {'1-4': (1, 4), '5-10': (5, 10), '11-20': (11, 20), '21-30': (21, 30), '31+': (31, 99)}.items()}}
        P = out['prayer'][kind]
        hp = [e['hp'] / e['mhp'] for e in P if e.get('hp') and e.get('mhp')]
        S.setdefault('prayer', {})[kind] = {'n': len(P), 'outcomes': dict(collections.Counter(e['outcome'] for e in P)), 'hp_lt_third': sum(h < 1 / 3 for h in hp), 'hp_lt_seventh': sum(h < 1 / 7 for h in hp), 'hp_n': len(hp),
            'hunger': dict(collections.Counter(e.get('hg') or 'not hungry' for e in P)), 'hostile_adjacent_gt0': sum(e.get('nb', 0) > 0 for e in P)}
        W = out['write'][kind]
        c = collections.Counter()
        for e in W:
            t = e['text'].lower()
            for key in ('enchant armor', 'enchant weapon', 'identify', 'charging', 'genocide', 'remove curse', 'magic mapping', 'gold detection', 'taming', 'create monster', 'teleport', 'fire', 'scare'):
                if t.startswith(key[:8]): c[key] += 1; break
            else: c['other'] += 1
        S.setdefault('write', {})[kind] = {'n': len(W), 'by_type': dict(c.most_common())}
        N = out['name'][kind]
        c = collections.Counter()
        for e in N:
            w = e.get('what', '')
            c['dungeon level (annotation)' if 'dungeon level' in w else 'monster/pet' if re.search(r'little dog|kitten|pony|dog|cat|horse', w) else 'object' if w else 'other'] += 1
        S.setdefault('name', {})[kind] = {'n': len(N), 'by_target': dict(c), 'objects_gray_or_flint': sum(1 for e in N if re.search(r'gray stone|flint|stone', e.get('what', ''))),
            'object_examples': [e.get('what', '')[:40] + ' => ' + e.get('text', '')[:20] for e in N if 'dungeon level' not in e.get('what', '') and e.get('what')][:25]}
        Wi = out['wish'][kind]
        S.setdefault('wish', {})[kind] = {'n': len(Wi), 'top': collections.Counter(re.sub(r'^(?:blessed|uncursed|cursed|\+\d|greased|fixed|\s)+', '', e['text'].lower())[:14] for e in Wi).most_common(10)}
        Ge = out['genocide'][kind]
        S.setdefault('genocide', {})[kind] = {'n': len(Ge), 'top': collections.Counter(e['text'].lower()[:14] for e in Ge).most_common(10)}
        I = out['intrinsic'][kind]
        c = collections.defaultdict(collections.Counter)
        for e in I: c[e['trick']][e.get('corpse') or '(unknown source)'] += 1
        S.setdefault('intrinsic', {})[kind] = {k: v.most_common(5) for k, v in c.items()}
        D = out['drops'][kind]
        c = collections.Counter()
        for e in D:
            it = re.sub(r'^(?:an?|\d+|the)\s+', '', e['item'].lower())
            it = re.sub(r'\b(?:uncursed|blessed|cursed|rustproof|fireproof|greased|fixed|[+-]\d+|called \S+.*|named .*)\b', '', it).strip()[:34]
            c[it] += 1
        S.setdefault('drops', {})[kind] = {'n': len(D), 'top': c.most_common(25)}
        Sh = out['shop'][kind]
        S.setdefault('shop', {})[kind] = {'sold_over_1000': sum(1 for e in Sh if e['trick'] == 'shop_sold' and e['amount'] >= 1000), 'bought_over_1000': sum(1 for e in Sh if e['trick'] == 'shop_bought' and e['amount'] >= 1000),
            'sold_n': sum(1 for e in Sh if e['trick'] == 'shop_sold'), 'bought_n': sum(1 for e in Sh if e['trick'] == 'shop_bought')}
    json.dump(S, open(outp, 'w'), indent=1, default=list)
    print('ok')

if __name__ == '__main__':
    main()
