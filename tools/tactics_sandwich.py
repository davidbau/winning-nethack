#!/usr/bin/env python3
"""Corridor sandwiches from combat_scan pieces (tools/combat_scan.py): how often the hero waits for a key on a
narrow square with an engaged hostile on every open side, against fights with a side open.  Pure standard library
plus combat_lib.

For each screen sample (the game waiting for a key):
  open squares   the 8 neighbours that are not blank, a wall (default-coloured | - or a box-drawing character) or
                 a closed door (brown +).  Floor, corridor, open doors, objects and monster letters count as open;
                 this matches ybc's fight-pos count of remembered walkable neighbours (diagonal door rules ignored).
  hostiles       adjacent letters of a species engaged in a combat_lib episode at that turn (or I), not drawn
                 underlined or reversed (hilite_pet).
  states         sandwich   open <= 2, hostiles >= 2, hostiles >= open
                 narrow1    open == 2, hostiles == 1
                 boxed_open open >= 3, hostiles >= open
                 open2      open >= 3, 2 <= hostiles < open
                 open1      open >= 3, hostiles == 1
An episode of a state is a run of samples in it with gaps of at most 2 turns.  Died: the piece shows "You die"
within [start, end + 30].  Turns observed: last_T - first_T per piece.

SANDWICH_TCAP=N counts only the turns before turn N (an early-game comparison).

usage: tactics_sandwich.py --nao SCANDIR OUT.json          (quadro: the rawN and ordinary tty cohorts)
       tactics_sandwich.py --dir SCANDIR GROUP OUT.json    (every *.jsonl in SCANDIR, one group, e.g. a ybc panel)
"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl

STATES = ('sandwich', 'narrow1', 'boxed_open', 'open2', 'open1')
BANDS = ((1, 4, 'Dlvl 1-4'), (5, 10, 'Dlvl 5-10'), (11, 99, 'Dlvl 11+'))


def band(d):
    for a, b, name in BANDS:
        if d is not None and a <= d <= b: return name
    return None


def is_open(ch, fg):
    if ch == ' ':
        return False
    if ch == '+' and fg == 'brown':
        return False
    if cl.is_door(ch, fg):
        return True
    if ch in '|-' or '\u2500' <= ch <= '\u257f':
        return False
    return True


def state(n_open, n_host):
    if n_host <= 0: return None
    if n_open <= 2 and n_host >= 2 and n_host >= n_open: return 'sandwich'
    if n_open == 2 and n_host == 1: return 'narrow1'
    if n_open >= 3 and n_host >= n_open: return 'boxed_open'
    if n_open >= 3 and n_host >= 2: return 'open2'
    if n_open >= 3 and n_host == 1: return 'open1'
    return None


def piece(path, letters):
    recs = cl.load(path)
    hdr = recs[0]
    eps, tot = cl.piece_episodes(recs, letters)
    lmap = {k.lower(): v for k, v in letters.items()}
    spans = [(e['start_t'] - 1, e['end_t'] + 1, lmap.get(e['sp'])) for e in eps]
    died = tot['hero_died']
    out = {s: [0, 0] for s in STATES}
    by_band = collections.defaultdict(lambda: {s: [0, 0] for s in STATES})
    cur = None

    def close(c):
        st, a, b, d = c
        k = int(died is not None and a <= died <= b + 30)
        out[st][0] += 1; out[st][1] += k
        bd = band(d)
        if bd: by_band[bd][st][0] += 1; by_band[bd][st][1] += k
    cap = int(os.environ.get('SANDWICH_TCAP', '0')) or None   # count only turns before this one
    if cap is not None:
        hdr = dict(hdr)
        if hdr.get('first_T') is not None and hdr['first_T'] >= cap: hdr['last_T'] = hdr['first_T']
        elif hdr.get('last_T') is not None: hdr['last_T'] = min(hdr['last_T'], cap)
        if died is not None and died > cap + 30: died = None
    for s in (r for r in recs if r['k'] == 'P' and (cap is None or r['t'] < cap)):
        t = s['t']
        live = {l for a, b, l in spans if a <= t <= b and l}
        host = sum(1 for m in s['mon'] if max(abs(m[3]), abs(m[4])) == 1 and (m[0] in live or m[0] == 'I')
                   and not ('u' in m[2] or 'r' in m[2]))
        n_open = sum(1 for ch, fg in s['nb'] if is_open(ch, fg))
        st = state(n_open, host)
        if cur and (st != cur[0] or t - cur[2] > 2):
            close(cur); cur = None
        if st:
            cur = (st, cur[1], t, cur[3]) if cur else (st, t, t, s.get('d'))
    if cur: close(cur)
    turns = (hdr.get('last_T') or 0) - (hdr.get('first_T') or 0)
    # turns per depth band: the Dlvl of the first sample or message, then each change of Dlvl
    band_turns = collections.Counter()
    first = next((r.get('d') for r in recs[1:] if r['k'] in ('P', 'm') and r.get('d') is not None), None)
    t0, d0 = hdr.get('first_T'), first
    for r in recs:
        if r['k'] == 'L' and r.get('t') is not None and t0 is not None and (cap is None or r['t'] < cap):
            if band(d0): band_turns[band(d0)] += max(r['t'] - t0, 0)
            t0, d0 = r['t'], r['to'][1] if isinstance(r['to'], list) else None
    if t0 is not None and hdr.get('last_T') is not None and band(d0):
        band_turns[band(d0)] += max(hdr['last_T'] - t0, 0)
    return {'turns': max(turns, 0), 'died': died is not None, 'states': out, 'band_turns': dict(band_turns),
            'by_band': {k: dict(v) for k, v in by_band.items()}}


def summarize(results):
    agg = collections.defaultdict(lambda: {'pieces': 0, 'turns': 0, 'deaths': 0, **{s: [0, 0] for s in STATES}})
    for g, r in results:
        a = agg[g]
        a['pieces'] += 1; a['turns'] += r['turns']; a['deaths'] += r['died']
        for s in STATES:
            a[s][0] += r['states'][s][0]; a[s][1] += r['states'][s][1]
    bagg = collections.defaultdict(lambda: {'turns': 0, **{s: [0, 0] for s in STATES}})
    for g, r in results:
        for bd, t in r['band_turns'].items(): bagg[(g, bd)]['turns'] += t
        for bd, v in r['by_band'].items():
            for s in STATES:
                bagg[(g, bd)][s][0] += v[s][0]; bagg[(g, bd)][s][1] += v[s][1]
    for (g, bd), a in bagg.items():
        agg[g].setdefault('bands', {})[bd] = a
    for g, a in list(agg.items()) + [(k, v) for g in list(agg) for k, v in agg[g].get('bands', {}).items()]:
        a['per_1000_turns'] = {s: round(1000 * a[s][0] / a['turns'], 3) if a['turns'] else None for s in STATES}
        a['died_within_30_pct'] = {s: round(100 * a[s][1] / a[s][0], 2) if a[s][0] else None for s in STATES}
    return dict(agg)


def _one(arg):
    path, g, letters = arg
    try:
        return g, piece(path, letters)
    except Exception as e:  # a damaged piece is skipped, not fatal
        return g, None


def main(args):
    letters = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monster_letters.json')))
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
        res = [r for r in pool.map(_one, todo, chunksize=4) if r[1] is not None]
    out = summarize(res)
    json.dump(out, open(outp, 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main(sys.argv[1:])
