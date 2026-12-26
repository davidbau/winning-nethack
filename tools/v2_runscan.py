#!/usr/bin/env python3
"""Run one of the v2_*_scan.py scanners over the pieces of a labels.json in N local processes.
usage: v2_runscan.py MODULE LABELS.json OUTDIR NPROC [--only=kind,kind]   -> OUTDIR/<MODULE>.s<i>.jsonl
MODULE is e.g. v2_cmds_scan (prayer scan takes labels and shard numbers, the others take file lists)."""
import json, os, subprocess, sys
mod, lab, out, n = sys.argv[1:5]
n = int(n)
only = [a.split('=')[1].split(',') for a in sys.argv[5:] if a.startswith('--only=')]
L = json.load(open(lab))
if only: L = [x for x in L if x[1] in only[0]]
os.makedirs(out, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
procs = []
for i in range(n):
    o = os.path.join(out, '%s.s%d.jsonl' % (mod, i))
    if os.path.exists(o): os.remove(o)
    if mod == 'v2_prayer_scan':
        lf = os.path.join(out, 'labels-%s.json' % mod)
        if i == 0:
            with open(lf, 'w') as fh: json.dump(L, fh)
        cmd = [sys.executable, os.path.join(here, mod + '.py'), o, lf, str(i), str(n)]
    else:
        cmd = [sys.executable, os.path.join(here, mod + '.py'), o] + [x[0] for j, x in enumerate(L) if j % n == i]
    procs.append(subprocess.Popen(cmd, stderr=open(o + '.err', 'w')))
rc = [p.wait() for p in procs]
print(mod, 'done', rc, sum(1 for i in range(n) for _ in open(os.path.join(out, '%s.s%d.jsonl' % (mod, i)))), 'records')
