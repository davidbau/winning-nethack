#!/usr/bin/env python3
"""Plan for the all-pieces scan: every readable (reader 'tty') ttyrec piece of every ascended or ordinary game whose account
is under the cohort caps, whether or not the piece was recorded from the start of its game.  Composition at a matched point
only needs a screen with the armor and the status line, not the history; the action counts use the start pieces only.
Pieces whose layout is not tty (curses and odd sizes) are read from the rawN message tables the pace scan used (reader
'jsonl': messages with the status AC and XL shown with each, no inventory screens); they go to a second plan, so the scan of
the tty pieces is not repeated:  OUT_PLAN.json (tty) and OUT_PLAN.jsonl.json (rawN).
usage: ac_gainers_plan2.py XLOG V3PLAN.json OUT_PLAN.json
"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn

xlog, v3, out = sys.argv[1:4]
xl = rawn.load_xlog(xlog)
n1000 = collections.Counter(r['name'] for r in xl if int(r['turns']) >= 1000)
n100 = collections.Counter(r['name'] for r in xl if int(r['turns']) >= 100)
skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
P = json.load(open(os.path.expanduser(v3)))['pieces']
keep = [p for p in P if p['reader'] == 'tty' and p['name'] not in skip]
nonrdr = collections.Counter(p['group'] for p in P if p['reader'] == 'jsonl' and p['name'] not in skip)
jl = [p for p in P if p['reader'] == 'jsonl' and p['name'] not in skip]
json.dump({'pieces': keep, 'capped_accounts': len(skip)}, open(out, 'w'))
json.dump({'pieces': jl, 'capped_accounts': len(skip)}, open(out.replace('.json', '.jsonl.json'), 'w'))
print(len(keep), collections.Counter(p['group'] for p in keep), 'games', len({p['key'] for p in keep}),
      collections.Counter(g for g in {(p['key'], p['group']) for p in keep} for g in [g[1]]), 'rawN pieces in the second plan', dict(nonrdr))
