#!/usr/bin/env python3
"""Win rate of the strongest players: share of games that ascend, by how many times the player has already won.
Cohort: tools/cohort_util.py (games of 1,000+ turns, accounts with at most 100 such games). Writes data/winrate-by-player.json."""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import cohort_util as C
co = C.load()
by = collections.defaultdict(list)
for r in co: by[r['name']].append(r)
out = {'games': len(co), 'ascensions': sum(r['death'] == 'ascended' for r in co), 'accounts': len(by)}
out['overall_pct'] = round(100 * out['ascensions'] / out['games'], 2)
out['never_won_accounts'] = sum(1 for gs in by.values() if not any(g['death'] == 'ascended' for g in gs))
out['after_kth_ascension'] = {}
for k in (1, 2, 3):
    num = den = n = 0
    for gs in by.values():
        gs = sorted(gs, key=lambda r: int(r['endtime']))
        idx = [i for i, g in enumerate(gs) if g['death'] == 'ascended']
        if len(idx) >= k:
            after = gs[idx[k - 1] + 1:]; n += 1
            num += sum(g['death'] == 'ascended' for g in after); den += len(after)
    out['after_kth_ascension'][k] = {'accounts': n, 'later_games': den, 'ascended': num, 'pct': round(100 * num / den, 1)}
asc = {n: sum(g['death'] == 'ascended' for g in gs) for n, gs in by.items()}
out['by_total_ascensions'] = {}
for k in (1, 3, 5, 10):
    ns = [n for n, v in asc.items() if v >= k]
    g = sum(len(by[n]) for n in ns); a = sum(asc[n] for n in ns)
    out['by_total_ascensions'][k] = {'accounts': len(ns), 'games': g, 'ascended': a, 'pct': round(100 * a / g, 1),
                                     'note': 'selected on their own wins, so biased upward'}
json.dump(out, open('data/winrate-by-player.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
