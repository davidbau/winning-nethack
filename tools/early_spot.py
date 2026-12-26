#!/usr/bin/env python3
"""Print 5 random contexts per new early-game detector (spot check). usage: early_spot.py labels.json OUT.txt"""
import sys, re, json, random
sys.path.insert(0, '/tmp')
from early_scan import EXTRA, read
random.seed(3)
lab = json.load(open(sys.argv[1]))
files = [x[0] for x in lab if x[1] in ('ascended', 'other')]
random.shuffle(files)
hits = {k: [] for k in EXTRA}
rx = {k: re.compile(v) for k, v in EXTRA.items()}
for f in files[:70]:
    try: t = read(f)
    except Exception: continue
    for k, r in rx.items():
        if len(hits[k]) >= 5: continue
        ms = list(r.finditer(t))[:400]
        if ms:
            m = random.choice(ms); hits[k].append((f.split('/')[-1], t[max(0, m.start() - 70):m.end() + 70].decode('latin1').replace('|', ' ')))
    if all(len(v) >= 5 for v in hits.values()): break
with open(sys.argv[2], 'w') as o:
    for k, v in hits.items():
        o.write('== %s (%d)\n' % (k, len(v)))
        for f, c in v: o.write('  %s: %s\n' % (f, ' '.join(c.split())))
