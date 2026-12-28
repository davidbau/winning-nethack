#!/usr/bin/env python3
"""Back-and-forth runs (6+ steps, each back onto the square before, counted in steps) per arm, from combat scans, with deaths by cause.
usage: oscillation_count.py ARM_DIR [ARM_DIR...]   (ARM_DIR holds games.jsonl and scan/)"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import level_time as lt


def back_runs(ss):
    """Runs of 6+ moving steps, each onto the square before the last (A, B, A, B); steps counted
    at command waits, so a fast hero's two moves in one turn count as two."""
    runs = []; prev = None; n = 0; t0 = None
    for a, b in zip(ss, ss[1:]):
        if b['d'] != a['d'] or b['t'] - a['t'] > lt.GAP:
            prev = None; n = 0; continue
        if a['h'] == b['h']: continue
        if prev is not None and tuple(b['h']) == prev:
            if n == 0: t0 = a['t']
            n += 1
        else:
            if n >= 6: runs.append((t0, a['t'], n))
            n = 0
        prev = tuple(a['h'])
    if n >= 6: runs.append((t0, ss[-1]['t'], n))
    return runs


def arm(d):
    games = [json.loads(l) for l in open(os.path.join(d, 'games.jsonl'))]
    runs = []; per = {}
    for g in games:
        f = os.path.join(d, 'scan', '%s.ttyrec.jsonl' % g['seed'])
        if not os.path.exists(f): continue
        ss = [s for s in lt.samples([f]) if s['d'] <= 12]
        pp = back_runs(ss)
        per[g['seed']] = sum(x[2] for x in pp)
        runs += pp
    deaths = collections.Counter((g.get('deathReason') or g['stopReason']) for g in games)
    eye = sum(n for k, n in deaths.items() if 'floating eye' in k)
    turns = sorted(g['turns'] for g in games)
    return {'games': len(games), 'runs': len(runs), 'run_steps': sum(x[2] for x in runs),
            'games_with_runs': sum(1 for v in per.values() if v), 'max_game_run_steps': max(per.values() or [0]),
            'floating_eye_deaths': eye, 'median_turns': turns[len(turns) // 2],
            'mean_max_depth': round(sum(g['maxDepth'] for g in games) / len(games), 2), 'per_game': per}


if __name__ == '__main__':
    for d in sys.argv[1:]:
        r = arm(d); r.pop('per_game')
        print(d, json.dumps(r))
