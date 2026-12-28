#!/usr/bin/env python3
"""Re-walking by owner, for ybc (teleport #4179).

From the combat scan's command-wait samples (turn, Dlvl, hero square) and the trace's strategy timeline
(level_time.py's STRAT_JSON), for each moving step (the square changed between two command waits on one Dlvl):
- the owner: the strategy line that owned the decision (fight-pos or strike lines: "moving with hostiles in view");
- new or old square: whether the hero had already stood on the square it moved to during this visit to the level
  (a visit ends on a change of Dlvl);
- walks: maximal runs of moving steps under one strategy line, with their length in turns, origin and target;
- returns: walks by the same owner to a target square it had already walked to this visit;
- repeated patterns: the same origin -> target walked 3 or more times in one visit;
- back-and-forth: runs of 6 or more steps that each return to the square before the last one (A, B, A, B).
Squares between two command waits (travel or a run) are not seen, so a multi-square step counts only its end.
The screen split (people and ybc alike): moving turns with a hostile letter in view on the map or not, onto old or new squares,
and back-and-forth steps; for people the games are level_time.py's (cohort tty games recorded from turn 1).
usage: rewalk.py NAO_SCANDIR OUT.json YBC_PANEL=STRAT_JSON [...]   (YBC_PANEL holds games.jsonl and scan/)
"""
import bisect, collections, json, os, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import level_time as lt

GROUP = {'explore': 'explore', 'items': 'item errands', 'search': 'search walks', 'fight': 'moving with hostiles in view'}


def game_walks(ss, strat):
    named = [(t, n) for t, n in strat if n != 'FIGHT']
    st_t = [t for t, _ in named]
    fight_t = {t for t, n in strat if n == 'FIGHT'}
    steps = collections.Counter()   # (owner, 'new'|'old') -> turns
    walks = []                      # dicts
    seen = set(); visit = 0; cur = None
    prev = None      # the square before a, for back-and-forth steps
    pp = None        # the current back-and-forth run
    pingpong = []
    for a, b in zip(ss, ss[1:]):
        if b['d'] != a['d'] or b['t'] - a['t'] > lt.GAP:
            visit += 1; seen = set(); cur = None; prev = None; pp = None
            continue
        seen.add(tuple(a['h']))
        dt = b['t'] - a['t']
        if dt <= 0 or a['h'] == b['h']:
            cur = None
            continue
        back = prev is not None and tuple(b['h']) == prev
        i = bisect.bisect_right(st_t, a['t']) - 1
        if a['t'] in fight_t: owner, name, inst = 'fight', 'fight-pos', ('F', a['t'])
        else:
            name = named[i][1] if i >= 0 else 'none'
            owner, inst = lt.cat_of(name), ('S', i)
        hb = tuple(b['h'])
        steps[(owner, 'old' if hb in seen else 'new')] += dt
        if cur is None or cur['inst'] != inst:
            cur = {'inst': inst, 'owner': owner, 'name': name, 'd': a['d'], 't': a['t'], 'origin': tuple(a['h']),
                   'turns': 0, 'old': 0}
            walks.append(cur)
        cur['turns'] += dt; cur['old'] += dt if hb in seen else 0; cur['target'] = hb; cur['visit'] = visit
        # back-and-forth: each step returns to the square before the last one (A, B, A, B, ...)
        if back:
            if pp is None:
                pp = {'d': a['d'], 't0': a['t'], 'steps': 0, 'turns': 0, 'owners': collections.Counter(), 'squares': (prev, tuple(a['h']))}
                pingpong.append(pp)
            pp['steps'] += 1; pp['turns'] += dt; pp['owners'][name] += 1; pp['t1'] = b['t']
        else:
            pp = None
        prev = tuple(a['h'])
    # returns and repeated pairs, per visit
    tgt = collections.Counter(); pr = collections.Counter(); out_w = []
    for w in walks:
        if 'target' not in w: continue
        k = (w['visit'], w['owner'], w['target'])
        w['return'] = tgt[k] > 0; tgt[k] += 1
        pr[(w['visit'], w['d'], w['origin'], w['target'])] += 1
        out_w.append(w)
    rep = []
    for (v, d, o, t), n in pr.items():
        if n >= 3:
            ws = [w for w in out_w if (w['visit'], w['d'], w['origin'], w['target']) == (v, d, o, t)]
            rep.append({'d': d, 'origin': o, 'target': t, 'times': n, 'turns': sum(w['turns'] for w in ws),
                        'owners': collections.Counter(w['name'] for w in ws).most_common(3),
                        'first_t': ws[0]['t']})
    return steps, out_w, rep, [x for x in pingpong if x['steps'] >= 6]


def screen_split(ss):
    """moving turns by (hostile in view, old or new square); back-and-forth turns (each step returns to the square before)."""
    c = collections.Counter(); seen = set(); prev = None
    for a, b in zip(ss, ss[1:]):
        if b['d'] != a['d'] or b['t'] - a['t'] > lt.GAP:
            seen = set(); prev = None; continue
        seen.add(tuple(a['h'])); dt = b['t'] - a['t']
        if dt <= 0 or a['h'] == b['h']: continue
        hv = 'hostile in view' if any(not ({'u', 'r'} & set(m[2])) for m in a.get('mon') or []) else 'no hostile in view'
        hb = tuple(b['h'])
        c[(hv, 'old' if hb in seen else 'new')] += dt; c[(hv, 'all')] += dt
        if prev is not None and hb == prev: c[(hv, 'back')] += dt
        prev = tuple(a['h'])
    return c


def split_rows(cs):
    o = {}
    for hv in ('no hostile in view', 'hostile in view'):
        tot = sum(c[(hv, 'all')] for c in cs)
        o[hv] = {'games': len(cs), 'moving_turns_per_game': round(tot / len(cs)) if cs else None,
                 'old_share': round(sum(c[(hv, 'old')] for c in cs) / tot, 3) if tot else None,
                 'back_and_forth_share': round(sum(c[(hv, 'back')] for c in cs) / tot, 3) if tot else None}
    return o


def main(nao_dir, outp, *panels):
    split = collections.defaultdict(list)
    man = json.load(open(os.path.expanduser('~/nao/events/rawN/MANIFEST.json'))) + \
        json.load(open(os.path.expanduser('~/scratch-ordinary/ord/MANIFEST.json')))
    by_game = collections.defaultdict(list)
    for e in man:
        if e['layout_class'] != 'tty': continue
        p = os.path.join(nao_dir, e['id'].removesuffix('.bz2') + '.jsonl')
        if os.path.exists(p): by_game[(e['group'], e.get('role'), tuple(e['game']))].append((e.get('first_T') or 99, p))
    for (g, role, _), ps in by_game.items():
        ps.sort()
        if ps[0][0] > 10 or not role: continue
        ss = [s for s in lt.samples([p for _, p in ps]) if s['d'] <= 12]
        split['people %s | %s' % (g, role[:3])].append(screen_split(ss))
    steps = collections.defaultdict(collections.Counter)
    walks = collections.defaultdict(list)
    reps = []; pps = []
    for spec in panels:
        pdir, sj = spec.split('=')
        strat = json.load(open(sj))
        for g in map(json.loads, open(os.path.join(pdir, 'games.jsonl'))):
            seed = str(g['seed']); f = os.path.join(pdir, 'scan', seed + '.ttyrec.jsonl')
            if not os.path.exists(f): continue
            role = g['role'][:3]
            ss = [s for s in lt.samples([f]) if s['d'] <= 12]
            split['ybc | ' + role].append(screen_split(ss))
            st, ws, rp, pg = game_walks(ss, [tuple(x) for x in strat.get(seed, [])])
            for x in pg: x.update(seed=seed, role=role); pps.append(x)
            for k in (role, 'all'): steps[k].update(st); walks[k].extend(ws)
            for r in rp: r.update(seed=seed, role=role); reps.append(r)
    res = {'screen_split': {k: split_rows(v) for k, v in sorted(split.items()) if len(v) >= 10}}
    for k in steps:
        o = {}
        for owner in sorted({ow for ow, _ in steps[k]}):
            new, old = steps[k][(owner, 'new')], steps[k][(owner, 'old')]
            ws = [w for w in walks[k] if w['owner'] == owner]
            lens = sorted(w['turns'] for w in ws)
            o[GROUP.get(owner, owner)] = {
                'moving_turns': new + old, 'onto_old_squares': old, 'onto_new_squares': new,
                'old_share': round(old / (new + old), 3) if new + old else None,
                'walks': len(ws), 'walk_turns_p50': lens[len(lens) // 2] if lens else None,
                'walk_turns_p90': lens[int(0.9 * len(lens))] if lens else None,
                'walks_over_20_turns': sum(1 for x in lens if x > 20),
                'return_walks': sum(1 for w in ws if w['return']),
                'return_walk_turns': sum(w['turns'] for w in ws if w['return'])}
        res[k] = o
    reps.sort(key=lambda r: -r['turns'])
    res['repeated_patterns_top'] = [dict(r, origin=list(r['origin']), target=list(r['target'])) for r in reps[:30]]
    # the same, for walks of 5 or more turns on average (errands, not single back-and-forth steps)
    long_ = [r for r in reps if r['turns'] >= 5 * r['times']]
    res['repeated_long_n'] = len(long_); res['repeated_long_turns'] = sum(r['turns'] for r in long_)
    res['repeated_long_by_owner'] = dict(collections.Counter(r['owners'][0][0] for r in long_).most_common())
    res['repeated_long_turns_by_owner'] = dict(sum((collections.Counter({r['owners'][0][0]: r['turns']}) for r in long_), collections.Counter()).most_common())
    res['repeated_long_top'] = [dict(r, origin=list(r['origin']), target=list(r['target'])) for r in long_[:40]]
    res['repeated_patterns_by_owner'] = dict(collections.Counter(r['owners'][0][0] for r in reps).most_common())
    res['repeated_patterns_n'] = len(reps)
    res['repeated_pattern_turns'] = sum(r['turns'] for r in reps)
    # back-and-forth runs of 6+ steps: turns, games, owners, longest
    pr = collections.defaultdict(collections.Counter)
    for x in pps:
        for k in (x['role'], 'all'):
            pr[k]['runs'] += 1; pr[k]['turns'] += x['turns']
            pr[k]['owner ' + x['owners'].most_common(1)[0][0]] += x['turns']
    for k in pr: pr[k]['games'] = len({x['seed'] for x in pps if k == 'all' or x['role'] == k})
    res['back_and_forth'] = {k: dict(v.most_common()) for k, v in pr.items()}
    pps.sort(key=lambda x: -x['turns'])
    res['back_and_forth_longest'] = [{'seed': x['seed'], 'role': x['role'], 'd': x['d'], 't0': x['t0'], 't1': x['t1'],
                                      'steps': x['steps'], 'turns': x['turns'], 'squares': x['squares'],
                                      'owners': x['owners'].most_common(3)} for x in pps[:40]]
    with open(outp.removesuffix('.json') + '-runs.jsonl', 'w') as f:   # every back-and-forth run, for the trace reason census
        for x in pps: f.write(json.dumps([x['role'], x['seed'], x['d'], x['t0'], x['t1'], x['steps'], x['turns'], x['owners'].most_common(1)[0][0]]) + '\n')
    json.dump(res, open(outp, 'w'), indent=1, default=list)
    for k, v in res['screen_split'].items(): print(k, json.dumps(v))
    for k in [x for x in res if x in ('all', 'Val', 'Wiz', 'Arc', 'Mon')]:
        print('==', k)
        for ow, v in sorted(res[k].items(), key=lambda kv: -kv[1]['moving_turns']): print('  %-30s %s' % (ow, json.dumps(v)))
    print('repeated', res['repeated_patterns_n'], res['repeated_pattern_turns'], res['repeated_patterns_by_owner'])
    print('long', res['repeated_long_n'], res['repeated_long_turns'], res['repeated_long_turns_by_owner'])
    for r in long_[:15]: print('  ', r['seed'], r['role'], 'Dlvl', r['d'], r['origin'], '->', r['target'], 'x%d' % r['times'], r['turns'], 'turns', r['owners'], 'T', r['first_t'])
    for r in reps[:10]: print('  ', r['seed'], r['role'], 'Dlvl', r['d'], r['origin'], '->', r['target'], 'x%d' % r['times'], r['turns'], 'turns', r['owners'], 'T', r['first_t'])


if __name__ == '__main__':
    main(*sys.argv[1:])
