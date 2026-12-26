#!/usr/bin/env python3
"""Chance a prayer is safe g turns after the last successful prayer (timeout reset rnz(350), decrement 1 per turn).
Major trouble needs timeout <= 200, minor <= 100, no trouble 0.  Luck must be >= 0 and alignment >= 0.  usage: prayer_timeout.py"""
import random, json
random.seed(1)
def rne(x, xl):
    u = 5 if xl < 15 else xl // 3; t = 1
    while t < u and random.randrange(x) == 0: t += 1
    return t
def rnz(i, xl):
    x = i; t = 1000 + random.randrange(1000); t *= rne(4, xl)
    return x * t // 1000 if random.randrange(2) else x * 1000 // t
N = 200000; out = {}
for xl in (8, 14, 24):
    R = [rnz(350, xl) for _ in range(N)]
    row = {}
    for g in (100, 200, 300, 500, 700, 1000, 1500, 2000):
        row[g] = {'major': round(sum(1 for r in R if r - g <= 200) / N, 3), 'minor': round(sum(1 for r in R if r - g <= 100) / N, 3), 'none': round(sum(1 for r in R if r - g <= 0) / N, 3)}
    R.sort(); out[xl] = {'rnz350_quantiles': {q: R[int(q * N)] for q in (.1, .25, .5, .75, .9, .95, .99)}, 'safe_after_gap': row}
# initial: ublesscnt starts 300 -> safe for major trouble from turn 100, minor 200, none 300
json.dump(out, open('data/prayer-timeout.json', 'w'), indent=1)
for xl, v in out.items(): print(xl, v['rnz350_quantiles']); [print('  gap', g, d) for g, d in v['safe_after_gap'].items()]
