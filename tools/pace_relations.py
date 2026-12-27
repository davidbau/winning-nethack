#!/usr/bin/env python3
"""Pace relations for the interactive chart: any of turn, XL, deepest Dlvl against any other, by group.
usage: pace_relations.py 'SCAN_GLOB' XLOG OUT.json   (scan from tools/v3_pace_scan.py; games from pace_curves.build_games)
Observation = one game at one 500-turn checkpoint: (turn, XL, maxHP, AC, deepest Dlvl so far).
For the x value k, an account's value is the median of its games' observations with x == k; the point is the median across
accounts (with the quartiles across accounts), kept where MIN_ACC accounts have one.  Turn is x directly (checkpoints).
Groups: ascended (chained pieces, reaches turn 30,000), average (ordinary games from the start), long (ordinary games of 5,000+ turns)."""
import collections, json, statistics, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pace_curves as pc
MIN_ACC = 5      # the chart draws points with 5 to 9 accounts dashed, 10 or more solid
VARS = collections.OrderedDict([('turn', None), ('xl', 0), ('hp', 3), ('ac', 4), ('dlvl', 5)])
def main(scan_glob, xlogf, out):
    G, *_ = pc.build_games(scan_glob, xlogf)
    groups = {'ascended': ('chain', lambda g, t: g == 'ascended'), 'average': ('start', lambda g, t: g != 'ascended'),
              'long': ('start', lambda g, t: g != 'ascended' and t >= 5000)}
    res = {'min_accounts': MIN_ACC, 'groups': {}}
    for gname, (mode, keep) in groups.items():
        obs = []   # (account, [turn, xl, hp, ac, dlvl])
        for name, grp, turns, cks in G[mode]:
            if not keep(grp, turns): continue
            for c, v in cks.items():
                if None in (v[0], v[3], v[4], v[5]): continue
                obs.append((name, [c, v[0], v[3], v[4], v[5]]))
        res['groups'][gname] = {'games': len({1 for _ in ()}) }
        out_g = {}
        keys = list(VARS)
        for xi, xv in enumerate(keys):
            for yi, yv in enumerate(keys):
                if xi == yi: continue
                if xv == 'hp' or xv == 'ac': continue      # x is turn, XL or deepest level only
                by = collections.defaultdict(lambda: collections.defaultdict(list))
                for name, vals in obs:
                    by[vals[xi]][name].append(vals[yi])
                pts = []
                for k in sorted(by):
                    ms = [statistics.median(v) for v in by[k].values()]
                    if len(ms) < MIN_ACC: continue
                    q = statistics.quantiles(ms, n=4, method='inclusive')
                    pts.append([k, statistics.median(ms), q[0], q[2], len(ms)])
                out_g[xv + '>' + yv] = pts
        res['groups'][gname] = out_g
    json.dump(res, open(out, 'w'), separators=(',', ':'))
    for g, d in res['groups'].items():
        print(g, {k: len(v) for k, v in d.items()})
if __name__ == '__main__': main(*sys.argv[1:4])
