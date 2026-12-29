#!/usr/bin/env python3
# Copy of the counter run on uno over the h2h3 ybc traces (teleport #3956); output in data/tactics-sandwich.json.
"""Corridor sandwiches in ybc traces (fight-pos lines).
fight-pos T x y n adj near hp hpmax name : n = remembered walkable neighbours of the hero's square,
adj = displayed hostiles adjacent (pets and peacefuls left out), near = within 7.
States per turn (first fight-pos of the turn):
  sandwich   n<=2, adj>=2, adj>=n          (narrow square, every open side has a hostile)
  narrow1    n==2, adj==1                  (narrow square, one side open)
  boxed_open n>=3, adj>=n                  (wider square, every neighbour a hostile)
  open2      n>=3, 2<=adj<n                (two or more adjacent, room to step)
  open1      n>=3, adj==1
Episode: run of turns in one state with gaps <=2 turns. Died: game death in [start, end+30].
Lead-in for sandwiches: walk back through fight-pos turns (chain broken by a gap >5 turns or a level change)
to the last turn the hero stood on a square with n>=3; record turns back, Chebyshev distance from the
sandwich square, whether 2+ hostiles were in view then (entered with them in view), and the strategy line
in force then."""
import json, re, sys, glob, collections, os
trdir, games = sys.argv[1], sys.argv[2]
G = {}
for l in open(games):
    g = json.loads(l); G[g['seed']] = g
def state(n, a):
    if a <= 0: return None
    if n <= 2 and a >= 2 and a >= n: return 'sandwich'
    if n == 2 and a == 1: return 'narrow1'
    if n >= 3 and a >= n: return 'boxed_open'
    if n >= 3 and a >= 2: return 'open2'
    if n >= 3 and a == 1: return 'open1'
    return 'other'
eps = collections.Counter(); died = collections.Counter(); died_pre = collections.Counter(); eps_pre = collections.Counter()
deaths_any = collections.Counter()
lead = []; names = collections.Counter(); death_names = collections.Counter()
turns_total = 0
for f in sorted(glob.glob(trdir + '/*.log')):
    s = int(os.path.basename(f)[:-4]); g = G.get(s)
    if not g: continue
    turns_total += g['turns']
    dturn = g['turns'] if g.get('stopReason') == 'death' else None
    rows = []; strat = '-'; seen = set(); depth = None
    for line in open(f, errors='replace'):
        if line.startswith('strategy '): strat = line.split()[1]; continue
        if not line.startswith('fight-pos '): continue
        p = line.split()
        t = int(p[1])
        if t in seen: continue
        seen.add(t)
        rows.append((t, int(p[2]), int(p[3]), int(p[4]), int(p[5]), int(p[6]), int(p[7]), int(p[8]), ' '.join(p[9:]), strat))
    # episodes
    cur = None
    def close(c):
        st, a, b, idx = c
        eps[st] += 1
        pre = a < 5000
        if pre: eps_pre[st] += 1
        d = dturn is not None and a <= dturn <= b + 30
        if d:
            died[st] += 1
            if pre: died_pre[st] += 1
        if st == 'sandwich':
            r = rows[idx]; names[r[8]] += 1
            if d: death_names[r[8]] += 1
            # lead-in
            j = idx; back = None; room_back = None
            while j > 0:
                prev, here = rows[j-1], rows[j]
                if here[0] - prev[0] > 5 or abs(here[1]-prev[1]) > 3 or abs(here[2]-prev[2]) > 3: break
                j -= 1
                if prev[3] >= 3 and back is None:
                    back = prev
                if prev[3] >= 5:
                    room_back = a - prev[0]; break
            if back is None:
                lead.append(dict(seed=s, t=a, died=d, open=None, chain=r[0]-rows[j][0], first_view_near=rows[j][5]+rows[j][4], name=r[8]))
            else:
                lead.append(dict(seed=s, t=a, died=d, open=True, back=a-back[0], dist=max(abs(back[1]-r[1]), abs(back[2]-r[2])),
                                 inview=back[4]+back[5], adj_then=back[4], n_then=back[3], room_back=room_back, strat=back[9], hp=r[6], hpmax=r[7], name=r[8]))
    for i, r in enumerate(rows):
        st = state(r[3], r[4])
        if cur and (st != cur[0] or r[0] - cur[2] > 2):
            close(cur); cur = None
        if st and st != 'other':
            if cur: cur = (cur[0], cur[1], r[0], cur[3])
            else: cur = (st, r[0], r[0], i)
    if cur: close(cur)
ndeaths = sum(1 for f in glob.glob(trdir+'/*.log') if G.get(int(os.path.basename(f)[:-4]),{}).get('stopReason')=='death')
out = dict(deaths=ndeaths, games=len([1 for f in glob.glob(trdir+'/*.log')]), turns=turns_total,
           episodes=dict(eps), died30=dict(died), episodes_pre5k=dict(eps_pre), died30_pre5k=dict(died_pre),
           sandwich_names=names.most_common(15), sandwich_death_names=death_names.most_common(10), lead=lead)
json.dump(out, sys.stdout)
