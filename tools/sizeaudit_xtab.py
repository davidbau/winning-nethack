#!/usr/bin/env python3
"""Layout x width table of message-record validity for the sample replays.

usage: sizeaudit_xtab.py REPORT.json OUTROOT OUT.json
For each (layout, width) cell: pieces, std message records, share of them that carry window-border
characters (a sign the row read was not a message line), native records longer than 80 columns, and the
share of native long records whose first 60+ columns match a std record (those are the ones the 80-column
replay shortened).
"""
import collections, json, os, sys
BOX = set('│─┌┐└┘├┤┬┴┼')
rep = json.load(open(sys.argv[1])); root = sys.argv[2]
cell = collections.defaultdict(lambda: collections.Counter())
for r in rep['per']:
    key = (r['layout'], r['width'])
    c = cell[key]; c['pieces'] += 1
    for mode in ('std', 'native'):
        p = os.path.join(root, mode, r['file'] + '.jsonl')
        for l in open(p):
            j = json.loads(l)
            if j['k'] != 'm': continue
            c['m_' + mode] += 1
            if any(ch in BOX for ch in j['x']): c['box_' + mode] += 1
            if mode == 'native' and len(j['x']) > 80: c['long_native'] += 1
out = {'%s|%s' % k: dict(v) for k, v in cell.items()}
json.dump(out, open(sys.argv[3], 'w'), indent=1)
for k, v in sorted(cell.items()):
    ms, mn = v['m_std'], v['m_native']
    print(k, 'pieces', v['pieces'], 'std m', ms, 'box %.1f%%' % (100 * v['box_std'] / ms if ms else 0), '| native m', mn,
          'box %.1f%%' % (100 * v['box_native'] / mn if mn else 0), 'long>80 %.1f%%' % (100 * v['long_native'] / mn if mn else 0))
