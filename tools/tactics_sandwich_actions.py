#!/usr/bin/env python3
"""What the player does on sandwich turns and surrounded-in-the-open turns (definitions in tactics_sandwich.py),
from combat_scan pieces.  One decision per screen sample in the state: its action is combat_lib's decision action
for that sample (melee, step_away, sidestep, stairs, fell, pray, elbereth, quaff, read, zap, cast, apply, ranged,
other).  A melee decision is split by its target: the hero's hit/miss/kill message in that turn or the next names
the species; it is "weaker side" when its difficulty (data/monster-difficulty.json) is below another adjacent
engaged species', "stronger side" when above, else "same or unknown".

usage: tactics_sandwich_actions.py --nao SCANDIR OUT.json
       tactics_sandwich_actions.py --dir SCANDIR GROUP OUT.json
SANDWICH_TCAP=N counts only samples before turn N.
"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl
import tactics_sandwich as ts

HERE = os.path.dirname(os.path.abspath(__file__))
DIFF = json.load(open(os.path.join(HERE, '..', 'data', 'monster-difficulty.json')))
CLASS = {'melee': 'melee', 'step_away': 'step', 'sidestep': 'step', 'stairs': 'stairs', 'fell': 'other',
         'pray': 'pray', 'elbereth': 'elbereth', 'quaff': 'quaff', 'read': 'read', 'zap': 'zap', 'cast': 'zap',
         'apply': 'apply', 'ranged': 'throw', 'other': 'wait/other'}
RANK = ['pray', 'elbereth', 'quaff', 'read', 'zap', 'apply', 'stairs', 'throw', 'melee', 'step', 'wait/other']


def piece(path, letters):
    recs = cl.load(path)
    eps, tot = cl.piece_episodes(recs, letters)
    lmap = {k.lower(): v for k, v in letters.items()}
    cap = int(os.environ.get('SANDWICH_TCAP', '0')) or None
    spans = [(e['start_t'] - 1, e['end_t'] + 1, lmap.get(e['sp']), e['sp']) for e in eps]
    acts = collections.defaultdict(set)
    for e in eps:
        for d in e['decisions']:
            acts[d[0]].add(CLASS.get(d[3], 'wait/other'))
    hits = collections.defaultdict(set)
    for m in recs:
        if m['k'] == 'm' and m.get('t') is not None:
            k, g = cl.classify(m['x'])
            if k in ('hero_hit', 'hero_miss', 'hero_kill') and g and g.get('m'):
                hits[m['t']].add(cl.norm(g['m']))
    out = collections.Counter()
    for s in (r for r in recs if r['k'] == 'P' and (cap is None or r['t'] < cap)):
        t = s['t']
        live = {}
        for a, b, l, sp in spans:
            if a <= t <= b and l: live.setdefault(l, set()).add(sp)
        adj = [m[0] for m in s['mon'] if max(abs(m[3]), abs(m[4])) == 1 and (m[0] in live or m[0] == 'I')
               and not ('u' in m[2] or 'r' in m[2])]
        n_open = sum(1 for ch, fg in s['nb'] if ts.is_open(ch, fg))
        st = ts.state(n_open, len(adj))
        if st not in ('sandwich', 'boxed_open'):
            continue
        a = acts.get(t)
        if not a:
            continue                      # no decision read for this sample (next screen too far or missing)
        act = min(a, key=RANK.index)
        if act == 'melee':
            tgt = next(iter(hits.get(t, set()) | hits.get(t + 1, set())), None)
            sps = {sp for l in adj for sp in live.get(l, ())}
            dt = DIFF.get(tgt, {}).get('difficulty') if tgt else None
            others = [DIFF[sp]['difficulty'] for sp in sps if sp != tgt and sp in DIFF]
            if dt is None or not others: act = 'melee, same or unknown'
            elif dt < max(others): act = 'melee, weaker side'
            elif dt > min(others): act = 'melee, stronger side'
            else: act = 'melee, same or unknown'
        out[(st, act)] += 1
    return out


def _one(arg):
    path, g, letters = arg
    try:
        return g, piece(path, letters)
    except Exception:
        return g, None


def main(args):
    letters = json.load(open(os.path.join(HERE, 'monster_letters.json')))
    if args[0] == '--nao':
        import combat_analyze as ca
        scandir, outp = args[1], args[2]
        todo = [(os.path.join(scandir, p['id'] + '.jsonl'), 'strong' if p['group'] in ('ascended', 'near') else p['group'], letters)
                for p in ca.cohort_pieces() if os.path.exists(os.path.join(scandir, p['id'] + '.jsonl'))]
    else:
        scandir, g, outp = args[1], args[2], args[3]
        todo = [(os.path.join(scandir, f), g, letters) for f in sorted(os.listdir(scandir)) if f.endswith('.jsonl')]
    import multiprocessing as mp
    with mp.Pool(int(os.environ.get('JOBS', '8'))) as pool:
        res = pool.map(_one, todo, chunksize=4)
    agg = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for g, c in res:
        if c is None: continue
        for (st, act), n in c.items(): agg[g][st][act] += n
    out = {g: {st: dict(c.most_common()) for st, c in v.items()} for g, v in agg.items()}
    json.dump(out, open(outp, 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main(sys.argv[1:])
