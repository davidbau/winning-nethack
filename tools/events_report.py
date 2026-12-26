#!/usr/bin/env python3
"""Numbers for the progression story from the event tables.

usage: events_report.py EVENTS_DIR PIECES_JSON OUT_JSON
"""
import collections, glob, json, os, statistics, sys

BANDS = [(1, 4), (5, 9), (10, 14), (15, 19), (20, 24), (25, 29), (30, 99)]
NAMES = ['1-4', '5-9', '10-14', '15-19', '20-24', '25-29', '30+']
band = lambda d: next((i for i, (lo, hi) in enumerate(BANDS) if lo <= d <= hi), len(BANDS) - 1)
med = lambda v: statistics.median(v) if v else None


def main():
    ev_dir, pieces, outp = sys.argv[1:4]
    G = json.load(open(pieces)); kind = {g['game']: g['kind'] for g in G}
    E = collections.defaultdict(lambda: collections.defaultdict(list))  # trick -> game -> events
    for sub in ('tab', 'fix', 'more'):
        for f in glob.glob(os.path.join(ev_dir, sub, '*.jsonl')):
            g = os.path.basename(f)[:-6]
            if g not in kind: continue
            for l in open(f):
                e = json.loads(l); E[e['trick']][g].append(e)
    res = {}
    # pets by depth, highlighted games (pet identified by its highlight) and plain games
    for tid in ('pet_trip_h', 'pet_trip_u'):
        r = {}
        for k in ('ascended', 'near'):
            by = collections.defaultdict(lambda: [0, 0, set()])
            for g, L in E[tid].items():
                if kind[g] != k: continue
                for e in L:
                    if e['d'] is None: continue
                    b = band(e['d']); by[b][0] += 1; by[b][1] += e['with_pet']; by[b][2].add(g)
            r[k] = {NAMES[b]: {'trips': v[0], 'with_pet_share': round(v[1] / v[0], 3), 'games': len(v[2])} for b, v in sorted(by.items())}
        res[tid] = r
    # last level change with the pet (highlighted games with at least 3 trips): Dlvl and turn
    last = {'ascended': [], 'near': []}
    for g, L in E['pet_trip_h'].items():
        L = sorted([e for e in L if e['t'] is not None and e['d']], key=lambda e: e['t'])
        w = [e for e in L if e['with_pet']]
        later_without = [e for e in L if w and e['t'] > w[-1]['t'] and not e['with_pet']]
        if len(L) >= 3 and w and len(later_without) >= 2:
            last[kind[g]].append((w[-1]['d'], w[-1]['t']))
    res['pet_last_with_h'] = {k: {'n': len(v), 'median_dlvl': med([a for a, b in v]), 'median_turn': med([b for a, b in v]),
                                  'dlvl_quartiles': [sorted(a for a, b in v)[len(v) // 4], sorted(a for a, b in v)[3 * len(v) // 4]] if v else None} for k, v in last.items()}
    pd = collections.Counter(kind[g] for g in E['pet_death'])
    res['pet_death_games'] = dict(pd)
    # vault visits
    vv = {}
    for k in ('ascended', 'near'):
        vis = [e for g, L in E['vault_visit'].items() if kind[g] == k for e in L]
        gm = {g for g, L in E['vault_visit'].items() if kind[g] == k}
        vv[k] = {'games': len(gm), 'visits': len(vis), 'caught': sum(e['caught'] for e in vis), 'dug_in': sum(e['dug_in'] for e in vis),
                 'median_gold': med([e['gold'] for e in vis]), 'median_dlvl': med([e['d'] for e in vis if e['d']]),
                 'heist_clean': sum(1 for e in vis if not e['caught'] and e['gold'] > 0)}
    res['vault'] = vv
    # medusa crossing
    mm = {}
    for k in ('ascended', 'near'):
        c = collections.Counter(); n = 0
        for g, L in E['medusa_level'].items():
            if kind[g] != k: continue
            e = max(L, key=lambda e: e['msgs'])
            if e['msgs'] < 15: continue
            n += 1
            if e['lev'] or e['fly']: c['levitating or flying'] += 1
            elif e['dig']: c['dug down'] += 1
            elif e['froze']: c['ice'] += 1
            else: c['no sign (water walking, other)'] += 1
        mm[k] = {'games': n, **c}
    res['medusa_crossing'] = mm
    # altar conversion
    al = {}
    for k in ('ascended', 'near'):
        conf = [e for g, L in E['altar_converted'].items() if kind[g] == k for e in L]
        fail = [e for g, L in E['altar_conv_failed'].items() if kind[g] == k for e in L]
        al[k] = {'converted': len(conf), 'failed': len(fail), 'games': len({g for g, L in E['altar_converted'].items() if kind[g] == k}),
                 'median_xl': med([e['xl'] for e in conf if e['xl']]), 'median_turn': med([e['t'] for e in conf if e['t']]),
                 'median_dlvl': med([e['d'] for e in conf if e['d']])}
    res['altar_conversion'] = al
    # discards: normalised dropped item names, games per kind
    drops = {k: collections.Counter() for k in ('ascended', 'near')}; ng = collections.Counter(kind.values())
    for g, L in E['drop_norm'].items():
        for it in {e['item'] for e in L}: drops[kind[g]][it] += 1
    top = {}
    for k in drops:
        top[k] = drops[k].most_common(40)
    res['drops_top'] = top; res['games_by_kind'] = dict(ng)
    # troll corpse fates
    tf = {}
    for k in ('ascended', 'near'):
        tf[k] = {'revived_events': sum(len(L) for g, L in E['troll_revive'].items() if kind[g] == k),
                 'eaten_events': sum(len(L) for g, L in E['troll_eat'].items() if kind[g] == k),
                 'games_revive': len({g for g in E['troll_revive'] if kind[g] == k}), 'games_eat': len({g for g in E['troll_eat'] if kind[g] == k})}
    res['troll'] = tf
    # horn cures (apply prompt within 3 turns before)
    hc = {}
    for k in ('ascended', 'near'):
        hc[k] = {}
        for c in ('confusion', 'stun', 'blind'):
            L = [e for g, ls in E['cure_' + c].items() if kind[g] == k for e in ls]
            hc[k][c] = {'cures': len(L), 'after_apply': sum(e['after_apply'] for e in L), 'games': len({g for g, ls in E['cure_' + c].items() if kind[g] == k and any(e['after_apply'] for e in ls)})}
    res['unicorn_horn_like_cures'] = hc
    json.dump(res, open(outp, 'w'), indent=1)
    print('ok')


main()
