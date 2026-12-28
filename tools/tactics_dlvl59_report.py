#!/usr/bin/env python3
"""Tables for tactics_dlvl59.py output: per role, ybc against people (all cohort groups, and near+ordinary).
usage: tactics_dlvl59_report.py IN.json OUT.json"""
import collections, json, sys

ITEMS = {'zap': 'wand', 'read': 'scroll/book', 'quaff': 'potion', 'apply': 'tool', 'cast': 'spell', 'pray': 'prayer',
         'elbereth': 'Elbereth'}
ESC = ('zap', 'read', 'quaff', 'apply', 'cast', 'pray', 'elbereth')


def side(g):
    return 'ybc' if g == 'ybc' else 'people'


def died_in(ep, piece):
    return ep['end'] == 'hero_died'


def summarize(rows):
    turns = sum(r['turns'] for r in rows)
    eps = [(e, r) for r in rows for e in r['eps']]
    n = len(eps)
    deaths = [r for r in rows if r['died'] is not None and r['death_d'] is not None and 5 <= r['death_d'] <= 9]
    k = lambda x: round(1000 * x / turns, 2) if turns else None
    f = lambda x, m=None: round(x / (m if m is not None else n), 3) if (m if m is not None else n) else None
    o = {'pieces': len(rows), 'turns': turns, 'fights': n, 'deaths': len(deaths), 'deaths_per_1k_turns': k(len(deaths)),
         'fights_per_1k_turns': k(n)}
    # 1 stairs
    st = [(e, r) for e, r in eps if e['stairs']]
    after = collections.Counter()
    for e, r in st:
        if r['died'] is not None and 0 <= r['died'] - e['end_t'] <= 100: after['died within 100 turns'] += 1
        elif e.get('stairs_back') is not None: after['came back within 100'] += 1
        else: after['stayed away or no return seen'] += 1
    low = [(e, r) for e, r in eps if e['low']]
    o['1_stairs'] = {'fights_by_stairs': len(st), 'per_fight': f(len(st)), 'per_1k_turns': k(len(st)),
                     'up': sum(1 for e, _ in st if e['stairs'] == 'up'), 'down': sum(1 for e, _ in st if e['stairs'] == 'down'),
                     'outcome': dict(after), 'low_hp_fights': len(low),
                     'low_hp_fights_by_stairs': sum(1 for e, _ in low if e['stairs'])}
    # 2 ranged
    rng = sum(1 for e, _ in eps if e['rng_first'])
    rany = sum(1 for e, _ in eps if any(e['acts'].get(a) for a in ('throw', 'fire', 'zap', 'cast')))
    melee = sum(1 for e, _ in eps if e['hits'] + e['misses'] > 0)
    o['2_ranged'] = {'ranged_before_contact': rng, 'per_fight': f(rng), 'any_ranged': rany, 'any_ranged_per_fight': f(rany),
                     'any_melee_per_fight': f(melee),
                     'ranged_actions_per_1k_turns': k(sum(e['acts'].get(a, 0) for e, _ in eps for a in ('throw', 'fire', 'zap', 'cast')))}
    # 3 weapons
    wd = collections.Counter()
    for r in deaths:
        w = r['ybc_weapon'] if r['group'] == 'ybc' else (r['wield_msg'] or '(starting weapon, never re-wielded on screen)')
        wd[(w or 'none').split(' (')[0][:40]] += 1
    o['3_weapons'] = {'w_and_x_per_1k_turns': k(sum(r['wchanges'] for r in rows)), 'wielded_at_death': dict(wd.most_common(8))}
    # 4 pet vs hero strikes by class
    cls = collections.defaultdict(lambda: [0, 0, 0])
    for e, _ in eps:
        c = cls[e['cls'] or '?']; c[0] += e['pet']; c[1] += e['hits'] + e['rhits']; c[2] += 1
    tp = sum(v[0] for v in cls.values()); th = sum(v[1] for v in cls.values())
    o['4_pet'] = {'pet_strikes': tp, 'hero_strikes': th, 'pet_share': round(tp / (tp + th), 3) if tp + th else None,
                  'fights_with_pet_strikes': f(sum(1 for e, _ in eps if e['pet'])),
                  'by_class': {c: {'pet': v[0], 'hero': v[1], 'fights': v[2], 'pet_share': round(v[0] / (v[0] + v[1]), 3) if v[0] + v[1] else None}
                               for c, v in sorted(cls.items(), key=lambda kv: -kv[1][2])[:12]}}
    # 5 items
    o['5_items'] = {ITEMS[a]: {'fights': sum(1 for e, _ in eps if e['acts'].get(a)), 'per_fight': f(sum(1 for e, _ in eps if e['acts'].get(a))),
                               'per_1k_turns': k(sum(e['acts'].get(a, 0) for e, _ in eps))} for a in ESC}
    # low-HP fights: death rate by response
    resp = collections.defaultdict(lambda: [0, 0])
    for e, r in low:
        rs = ('stairs' if e['stairs'] else 'escape item, prayer or Elbereth' if any(e['acts'].get(a) for a in ESC)
              else 'stepped away' if e['step_away'] else 'ranged' if any(e['acts'].get(a) for a in ('throw', 'fire')) else 'melee only or nothing seen')
        resp[rs][0] += 1; resp[rs][1] += died_in(e, r)
    o['low_hp_fights'] = {k2: {'fights': v[0], 'died': v[1], 'death_rate': round(v[1] / v[0], 3) if v[0] else None} for k2, v in resp.items()}
    # death classes
    dc = collections.Counter()
    for r in deaths:
        fatal = [e for e in r['eps'] if e['end'] == 'hero_died']
        if not fatal: dc['no fight open (starved, trap, ray from out of sight...)'] += 1; continue
        multi = len(fatal) >= 2 or any(e['overlap'] for e in fatal)
        esc = any(e['acts'].get(a) for e in fatal for a in ESC)
        pet = any(e['pet'] for e in fatal)
        dc['%s, %s, %s' % ('several monsters' if multi else 'one monster', 'escape tried' if esc else 'no escape tried',
                           'pet fighting' if pet else 'no pet strikes')] += 1
    o['death_classes'] = dict(dc.most_common())
    return o


def main(inp, outp):
    rows = json.load(open(inp))
    res = {}
    for role in ('Val', 'Wiz', 'Arc', 'Mon', 'all'):
        rr = [r for r in rows if role == 'all' or r['role'] == role]
        res[role] = {'ybc': summarize([r for r in rr if r['group'] == 'ybc']),
                     'people': summarize([r for r in rr if r['group'] != 'ybc']),
                     'people near+ordinary': summarize([r for r in rr if r['group'] in ('people near', 'people ordinary')])}
    json.dump(res, open(outp, 'w'), indent=1)
    print(json.dumps(res['all'], indent=1)[:6000])


if __name__ == '__main__':
    main(*sys.argv[1:])
