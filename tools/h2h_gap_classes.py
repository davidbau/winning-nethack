#!/usr/bin/env python3
"""Classes over all h2h pairs (teleport #3956), from h2h_gap.py output plus the raw games: ybc's depth at death
against the depth YBA holds at the same XL (YBA's 75th and 90th percentile depth over all its trajectory samples at
that XL), killer kinds, and the turn gap each class carries.
usage: h2h_gap_classes.py GAP.json YBA_GAMES YBC_GAMES"""
import collections, json, statistics, sys

gap = json.load(open(sys.argv[1]))
def depth_by_xl(path):
    by = collections.defaultdict(list)
    for l in open(path):
        g = json.loads(l)
        for s in g['heroTrajectory']['samples']:
            by[s[8]].append(s[4])
    return by
A = depth_by_xl(sys.argv[2])
q = lambda xs, p: sorted(xs)[min(len(xs) - 1, int(p * len(xs)))] if xs else None
p75 = {x: q(v, .75) for x, v in A.items()}; p90 = {x: q(v, .90) for x, v in A.items()}
ybc_names = {}
for l in open(sys.argv[3]):
    g = json.loads(l)
    ybc_names[g['seed']] = g.get('deathReason') or ''

def cls(p):
    k = (p['ybc_killer'] or '').lower()
    d, x = p['ybc']['depth'], p['ybc']['xpLevel']
    if p['ybc_turns'] < 1500: return 'died before turn 1500'
    if ' called ' in k: return 'killed by its own (former) pet'
    if d is not None and x is not None and p90.get(x) is not None and d > p90[x]: return 'deeper than YBA goes at that XL (above its 90th percentile)'
    if d is not None and x is not None and p75.get(x) is not None and d > p75[x]: return 'deeper than YBA usually goes at that XL (75th-90th percentile)'
    return 'at a depth YBA also holds at that XL'

out = collections.defaultdict(lambda: {'pairs': 0, 'yba_longer': 0, 'gap_sum': 0, 'killers': collections.Counter()})
for p in gap:
    c = cls(p); o = out[c]
    o['pairs'] += 1; o['gap_sum'] += p['gap']; o['yba_longer'] += p['gap'] > 0
    o['killers'][p['ybc_killer']] += 1
tot = sum(p['gap'] for p in gap)
print('pairs', len(gap), 'mean gap', round(tot / len(gap)), 'YBA depth p75/p90 by XL', {x: (p75[x], p90[x]) for x in sorted(p75) if x <= 10})
for c, o in sorted(out.items(), key=lambda kv: -kv[1]['gap_sum']):
    print('%-70s pairs %2d  YBA longer %2d  gap sum %7d (%.0f%% of total; mean %+d)  top killers %s' % (
        c, o['pairs'], o['yba_longer'], o['gap_sum'], 100 * o['gap_sum'] / tot, o['gap_sum'] / o['pairs'], o['killers'].most_common(4)))
dd = [p['ybc']['depth'] - p['yba_same_turn']['depth'] for p in gap if p['yba_same_turn'] and p['ybc']['depth'] is not None]
dx = [p['ybc']['xpLevel'] - p['yba_same_turn']['xpLevel'] for p in gap if p['yba_same_turn'] and p['ybc']['xpLevel'] is not None]
print('ybc minus YBA at ybc death turn (pairs where YBA still alive): depth mean %+.2f median %+d (n=%d), deeper in %d, shallower in %d; XL mean %+.2f' % (
    statistics.mean(dd), statistics.median(dd), len(dd), sum(x > 0 for x in dd), sum(x < 0 for x in dd), statistics.mean(dx)))
for d in (3, 4, 5):
    c = [p['pace_ybc'][str(d)] for p in gap if p['pace_ybc'][str(d)]]; a = [p['pace_yba'][str(d)] for p in gap if p['pace_yba'][str(d)]]
    print('first reach depth %d: ybc median T%d (n=%d), YBA median T%d (n=%d)' % (d, statistics.median(c), len(c), statistics.median(a), len(a)))
for k in ('engravings', 'prayers', 'hero_kills', 'pet_kills', 'up_moves'):
    c = [p['ybc_before'][k] for p in gap if p['yba_same_turn']]; a = [p['yba_before'][k] for p in gap if p['yba_same_turn']]
    print('%s up to ybc death turn: ybc mean %.1f, YBA mean %.1f (same turns, n=%d)' % (k, statistics.mean(c), statistics.mean(a), len(c)))
