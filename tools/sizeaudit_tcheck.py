#!/usr/bin/env python3
"""Does a byte-stream regex for 'T:(\\d+)' track the turn counter as well as a replayed screen does?

For each sample piece: the T values the regex sees, how many go backwards or jump (a partial redraw such as a
changed last digit written alone reads as a wrong number), against the replayed last_T.
usage: sizeaudit_tcheck.py SAMPLE.json OUTROOT OUT.json
"""
import collections, json, os, re, sys
T = re.compile(rb'T:(\d+)')
sample = json.load(open(sys.argv[1]))['sample']
root = sys.argv[2]
rows = []
for it in sample:
    f = os.path.expanduser('~/nao/ttyrec-cache/' + it['file'])
    d = open(f, 'rb').read()
    vals = [int(m.group(1)) for m in T.finditer(d)]
    if not vals: rows.append({'file': it['file'], 'stratum': it['stratum'], 'n': 0}); continue
    back = sum(1 for a, b in zip(vals, vals[1:]) if b < a)
    jump = sum(1 for a, b in zip(vals, vals[1:]) if b > a + 500)
    nat = os.path.join(root, 'native', it['file'] + '.jsonl')
    last_native = None
    if os.path.exists(nat):
        last_native = json.loads(open(nat).readline()).get('last_T')
    rows.append({'file': it['file'], 'stratum': it['stratum'], 'n': len(vals), 'backwards': back, 'jumps': jump,
                 'max_bytes': max(vals), 'last_bytes': vals[-1], 'last_native': last_native})
json.dump(rows, open(sys.argv[3], 'w'), indent=1)
agg = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
for r in rows:
    a = agg[r['stratum']]; a[0] += 1
    if r['n']:
        a[1] += r['n']; a[2] += r['backwards']; a[3] += r['jumps']
        if r.get('last_native') and abs(r['max_bytes'] - r['last_native']) > 50: a[4] += 1
for s, a in agg.items(): print(s, 'pieces', a[0], 'T matches', a[1], 'backwards', a[2], 'jumps>500', a[3], 'max_bytes != last_native', a[4])
