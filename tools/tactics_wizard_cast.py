#!/usr/bin/env python3
"""Wizard casting at Dlvl 5-9, ybc against people, by fight phase, with Pw from pw_scan.py (teleport #4179).
Phases: opening (a cast in the 3 turns up to the fight's first event), then the hero's choice at each command wait
with the monster adjacent (combat_lib decisions), by HP band.  Pw at each moment from the status line.
usage: tactics_wizard_cast.py NAO_SCANDIR PW_PEOPLE YBC_PANEL PW_YBC OUT.json"""
import bisect, collections, json, multiprocessing as mp, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl
import combat_analyze as ca

LETTERS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monster_letters.json')))
BANDS = ((2 / 3, 'HP above 2/3'), (1 / 3, 'HP 1/3 to 2/3'), (0, 'HP below 1/3'))


def pw_at(pw, t):
    i = bisect.bisect_right([p[0] for p in pw], t) - 1
    return (pw[i][1], pw[i][2]) if i >= 0 else (None, None)


def piece(a):
    scan, pwf = a
    if not os.path.exists(pwf): return None
    pw = json.load(open(pwf))
    eps, tot = cl.piece_episodes(cl.load(scan), LETTERS)
    casts = [t for t, k, *_ in tot['actions'] if k == 'cast']
    out = []
    for e in eps:
        if e['d'] is None or not 5 <= e['d'] <= 9: continue
        p0 = pw_at(pw, e['start_t'])
        opening = any(e['start_t'] - 3 <= t <= e['start_t'] for t in casts)
        dec = []
        for t, hp, mhp, act in e['decisions']:
            if hp is None or not mhp: continue
            band = next(n for lo, n in BANDS if hp / mhp > lo or lo == 0)
            dec.append([band, act, pw_at(pw, t)[0]])
        out.append({'pw0': p0, 'opening': opening, 'dec': dec, 'died': e['end'] == 'hero_died'})
    return out


def main(nao, pwp, panel, pwy, outp):
    todo = []
    for p in ca.cohort_pieces():
        if (p['role'] or '')[:3] != 'Wiz' or p['group'] == 'ascended': continue
        todo.append(('people', (os.path.join(nao, p['id'] + '.jsonl'), os.path.join(pwp, p['id'] + '.pw.json'))))
    for g in map(json.loads, open(os.path.join(panel, 'games.jsonl'))):
        s = g['seed']
        todo.append(('ybc', (os.path.join(panel, 'scan', '%s.ttyrec.jsonl' % s), os.path.join(pwy, '%s.ttyrec.pw.json' % s))))
    todo = [t for t in todo if os.path.exists(t[1][0])]
    with mp.Pool(8) as pool:
        res = pool.map(piece, [t[1] for t in todo], chunksize=2)
    out = {}
    for side in ('ybc', 'people'):
        eps = [e for (s, _), r in zip(todo, res) if s == side and r for e in r]
        n = len(eps)
        o = {'pieces': sum(1 for (s, _), r in zip(todo, res) if s == side and r is not None), 'fights': n}
        op = [e for e in eps if e['pw0'][0] is not None]
        o['opening'] = {'cast_before_contact': sum(e['opening'] for e in op), 'per_fight': round(sum(e['opening'] for e in op) / len(op), 3),
                        'pw_at_start_ge5': round(sum(e['pw0'][0] >= 5 for e in op) / len(op), 3),
                        'cast_before_contact_when_pw_ge5': round(sum(e['opening'] for e in op if e['pw0'][0] >= 5) / max(1, sum(e['pw0'][0] >= 5 for e in op)), 3),
                        'median_pw_at_start': sorted(e['pw0'][0] for e in op)[len(op) // 2] if op else None}
        for _, band in BANDS:
            d = [x for e in eps for x in e['dec'] if x[0] == band and x[2] is not None]
            acts = collections.Counter(x[1] for x in d)
            pw5 = [x for x in d if x[2] >= 5]
            o[band] = {'adjacent_choices': len(d), 'cast_share': round(acts['cast'] / len(d), 3) if d else None,
                       'pw_ge5_share': round(len(pw5) / len(d), 3) if d else None,
                       'cast_share_when_pw_ge5': round(sum(x[1] == 'cast' for x in pw5) / len(pw5), 3) if pw5 else None,
                       'melee_share_when_pw_ge5': round(sum(x[1] == 'melee' for x in pw5) / len(pw5), 3) if pw5 else None,
                       'top_choices': dict(acts.most_common(6))}
        out[side] = o
    json.dump(out, open(outp, 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main(*sys.argv[1:])
