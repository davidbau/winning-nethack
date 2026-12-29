#!/usr/bin/env python3
"""Strong human heroes at Mines entry (teleport #3956): XL, HP max and AC on the status line at the turn the
dumplog says the game entered the Mines.  Needs both a dumplog (the turn) and a rawN piece covering that turn.

usage: mines_entry_human.py BRIEFING_DIR
"""
import collections, glob, os, re, sys
BR = sys.argv[1]
sys.path.insert(0, os.path.join(BR, 'tools'))
import rawn
def q(v):
    v = sorted(v)
    return [v[int((len(v) - 1) * p)] for p in (0.25, 0.5, 0.75)] if v else None
xl = {}
for r in rawn.load_xlog(): xl[tuple(str(x) for x in rawn.game_key(r))] = r
entry = {}; nd = 0
for f in glob.glob(os.path.expanduser('~/nao/dumplogs/*.txt')):
    k = tuple(os.path.basename(f)[:-4].rsplit('.', 1)); r = xl.get(k)
    if r is None or rawn.group_of(r) == 'ordinary': continue
    nd += 1
    m = re.search(r'^\s*(\d+): entered the Gnomish Mines', open(f, errors='replace').read(), re.M)
    if m: entry[k] = int(m.group(1))
pieces = collections.defaultdict(list)
for e in rawn.iter_pieces(group=('ascended', 'near'), status_ok=True): pieces[tuple(str(x) for x in e['game'])].append(e)
print('strong games with a dumplog', nd, '; with a Mines entry line', len(entry), '; strong games with rawN pieces', len(pieces), '; both', len(set(entry) & set(pieces)))
rows = []
for k in set(entry) & set(pieces):
    T = entry[k]; best = None
    for e in pieces[k]:
        if not (e['first_T'] <= T + 100 and e['last_T'] >= T - 100): continue
        for r in rawn.iter_messages(e['id']):
            t = r.get('t')
            if t is None or r.get('ac') is None or r.get('xl') is None: continue
            if abs(t - T) <= 100 and (best is None or abs(t - T) < abs(best['t'] - T)): best = r
    if best: rows.append((xl[k]['role'], xl[k].get('race'), T, best['xl'], best.get('mhp'), best['ac']))
print('with a status line within 100 turns of the entry:', len(rows))
for role in ('Val', 'Arc', 'Mon', 'Wiz', 'Sam', 'all'):
    v = [r for r in rows if role == 'all' or r[0] == role]
    if not v: continue
    print('  %-4s n=%3d entry turn %s  XL %s  HPmax %s  AC %s  races %s' % (role, len(v), q([r[2] for r in v]), q([r[3] for r in v]), q([r[4] for r in v if r[4] is not None]), q([r[5] for r in v]), dict(collections.Counter(r[1] for r in v))))
    print('        XL at entry: 1-3 %d, 4-5 %d, 6-7 %d, 8+ %d;  HP max under 32: %d;  AC 6+: %d' % (sum(r[3] <= 3 for r in v), sum(4 <= r[3] <= 5 for r in v), sum(6 <= r[3] <= 7 for r in v), sum(r[3] >= 8 for r in v), sum(1 for r in v if r[4] is not None and r[4] < 32), sum(r[5] >= 6 for r in v)))
for race in sorted(set(r[1] for r in rows)):
    v = [r for r in rows if r[1] == race]
    print('  race %-4s n=%3d entry turn %s  XL %s  HPmax %s  AC %s' % (race, len(v), q([r[2] for r in v]), q([r[3] for r in v]), q([r[4] for r in v if r[4] is not None]), q([r[5] for r in v])))
# all dumplog entries by race (no status line needed)
print('entry turn from dumplogs alone, by race:')
for race in sorted(set(xl[k].get('race') for k in entry)):
    v = [entry[k] for k in entry if xl[k].get('race') == race]
    print('  %-4s n=%3d q %s by 2,000: %d' % (race, len(v), q(v), sum(x <= 2000 for x in v)))
