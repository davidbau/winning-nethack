#!/usr/bin/env python3
"""New-deepest arrivals by falling in a ybc h2h run, attributed to the last strategy line before them; over-XL digs
and what followed (teleport #3956). usage: h2h_fall_owner.py RUN_DIR (games.jsonl, traces/)"""
import json, re, bisect, collections, sys
d = sys.argv[1]
res = collections.Counter(); ex = collections.defaultdict(list); DIG = []
for l in open(d + '/games.jsonl'):
    g = json.loads(l); seed = g['seed']
    tr = g['heroTrajectory']['samples']; ts = [s[0] for s in tr]
    deepest = 1; falls = []
    for t, a, b, how in (g['analysis'].get('levels') or []):
        i = bisect.bisect_right(ts, t) - 1; s = tr[max(i, 0)]; j = min(i + 1, len(tr) - 1)
        dd = tr[j][4]
        if dd > deepest:
            deepest = dd
            if how == 'fall': falls.append((t, dd > s[8] and s[9] > -4, s[8], dd))
    if not falls: continue
    want = {t for t, *_ in falls}
    last = {}; turn = 0; strat = None; lines = []
    try:
        fh = open('%s/traces/%d.log' % (d, seed), errors='replace')
    except OSError:
        continue
    for line in fh:
        m = re.match(r'(?:n |fight-pos |wait-counter |kill-site |impaired )(\d+)', line)
        if m: turn = int(m.group(1))
        if line.startswith('strategy '): strat = line.split()[1]
        if line.startswith(('dig-down', 'dig-pit-through')): strat = (strat or '') + '+' + line.split()[0]
        for w in [w for w in want if turn >= w and w not in last]: last[w] = strat
    died_t = g['turns']; final_depth = tr[-1][4]
    for t, over, xl, dd in falls:
        if (last.get(t) or '').startswith('digDownWhenStuck') and over:
            DIG.append((seed, t, xl, dd, died_t - t, final_depth >= dd))
        k = (last.get(t) or 'unknown', 'over' if over else 'ok')
        res[k] += 1
        if len(ex[k]) < 3: ex[k].append((seed, t, xl, dd))
for k, v in res.most_common(): print(v, k, ex[k])


games = {x[0] for x in DIG}
print('over-XL dig arrivals', len(DIG), 'in games', len(games))
first = {}
for x in DIG: first.setdefault(x[0], x)
w = [x for x in first.values()]
print('games: died within 2000 turns of the first such dig', sum(1 for x in w if x[4] <= 2000), 'within 5000', sum(1 for x in w if x[4] <= 5000), 'died at or below that depth', sum(1 for x in w if x[5]), 'of', len(w))
import statistics
print('median XL at the dig', statistics.median(x[2] for x in DIG), 'median depth reached', statistics.median(x[3] for x in DIG), 'median turn', statistics.median(x[1] for x in DIG))
