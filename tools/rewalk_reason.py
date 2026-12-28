#!/usr/bin/env python3
"""For each back-and-forth run in rewalk-runs.jsonl, the monsters named by fight-pos and race trace lines during it (run on uno, beside the TB traces)."""
import sys, json, collections
runs = [json.loads(l) for l in open(sys.argv[1])]
by = collections.defaultdict(list)
for r in runs: by[(r[0], r[1])].append(r)
D = {'Val': 'val', 'Wiz': 'wiz', 'Arc': 'arc', 'Mon': 'mon'}
out = []
for (role, seed), rs in by.items():
    f = '/var/tmp/davidbau-ybc/run/ybc-unicorn-tb-%s-7908e77dc9/tr/%s.log' % (D[role], seed)
    lo = min(r[3] for r in rs); hi = max(r[4] for r in rs)
    fp = collections.defaultdict(collections.Counter)   # turn -> names
    for line in open(f, errors='replace'):
        w = line.split()
        if len(w) < 3 or w[0] not in ('fight-pos', 'race'): continue
        try: t = int(w[1])
        except ValueError: continue
        if t < lo or t > hi: continue
        name = ' '.join(w[9:]) if w[0] == 'fight-pos' else ' '.join(w[5:])
        if name and name != '-': fp[t][w[0] + ':' + name] += 1
    for r in rs:
        c = collections.Counter()
        for t in range(r[3], r[4] + 1):
            for k in fp.get(t, ()): c[k] += 1
        out.append(r + [c.most_common(3)])
for o in out: print(json.dumps(o))
