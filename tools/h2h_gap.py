#!/usr/bin/env python3
"""ybc against YBA on paired seeds (teleport #3956): where YBA outlived ybc, ybc's death (killer, depth, XL, AC,
max HP) against YBA's state at the same turn, the pace to each depth, and what each did before that turn
(engravings, prayers, kills by hero and pet, level changes, up-stairs escapes).
usage: h2h_gap.py YBC_GAMES YBA_GAMES OUT.json"""
import bisect, collections, json, sys

F = ['turn', 'step', 'hp', 'hpMax', 'depth', 'dnum', 'dlevel', 'gold', 'xpLevel', 'ac', 'hunger', 'food', 'status', 'encumbrance']


def load(path):
    out = {}
    for l in open(path):
        g = json.loads(l)
        an = g.get('analysis') or {}
        tr = (g.get('heroTrajectory') or {}).get('samples') or []
        out[g['seed']] = {'turns': g['turns'], 'killer': g.get('killer') or g.get('deathReason'), 'tr': tr,
                          'levels': an.get('levels') or [], 'prayers': an.get('prayers') or [],
                          'kills': an.get('deaths') or [], 'events': an.get('events') or [],
                          'dropped': an.get('eventsDropped')}
    return out


def at(tr, t):
    ts = [s[0] for s in tr]
    i = bisect.bisect_right(ts, t) - 1
    return dict(zip(F, tr[max(i, 0)])) if tr else {}


def first_depth(tr, d):
    return next((s[0] for s in tr if s[4] >= d), None)


def before(g, t):
    lv = [l for l in g['levels'] if l[0] <= t]
    return {'engravings': sum(1 for e in g['events'] if e[0] <= t and e[1].startswith('^engr')),
            'prayers': sum(1 for p in g['prayers'] if p[0] <= t),
            'hero_kills': sum(1 for k in g['kills'] if k[0] <= t and k[6] == 'hero'),
            'pet_kills': sum(1 for k in g['kills'] if k[0] <= t and k[6] == 'pet'),
            'level_changes': len(lv), 'up_moves': sum(1 for l in lv if l[2] < l[1] and l[2] < 100 and l[1] < 100)}


def main(ybc_p, yba_p, outp):
    C, A = load(ybc_p), load(yba_p)
    pairs = []
    for s in sorted(set(C) & set(A)):
        c, a = C[s], A[s]
        t = c['turns']
        cs, as_ = at(c['tr'], t), at(a['tr'], t)
        pairs.append({'seed': s, 'gap': a['turns'] - c['turns'], 'ybc_turns': t, 'yba_turns': a['turns'],
                      'ybc_killer': c['killer'], 'yba_killer': a['killer'],
                      'ybc': {k: cs.get(k) for k in ('depth', 'xpLevel', 'ac', 'hpMax')},
                      'yba_same_turn': {k: as_.get(k) for k in ('depth', 'xpLevel', 'ac', 'hpMax')} if a['turns'] >= t else None,
                      'pace_ybc': {d: first_depth(c['tr'], d) for d in (3, 4, 5, 6)},
                      'pace_yba': {d: first_depth(a['tr'], d) for d in (3, 4, 5, 6)},
                      'ybc_before': before(c, t), 'yba_before': before(a, t),
                      'events_dropped': [c['dropped'], a['dropped']]})
    json.dump(pairs, open(outp, 'w'), indent=1)


if __name__ == '__main__':
    main(*sys.argv[1:])
