#!/usr/bin/env python3
"""Join tscan results to layouts and groups: where does a byte regex for T:(\\d+) mislead?
usage: sizeaudit_tscan_report.py SIZES_DIR LABELS.json OUT.json"""
import collections, glob, json, os, sys
sizes = {}
for f in glob.glob(os.path.join(sys.argv[1], 'v2_sizes*.jsonl')):
    for l in open(f):
        d = json.loads(l)
        if 'err' in d: continue
        dl = d['dlvl_row']
        d['layout'] = ('none' if dl is None else 'tty' if dl == 24 else 'tty3' if dl == 25 else
                       'curses' if (dl > 25 or (dl < 24 and d['rows'] - dl > 4)) else 'small')
        sizes[d['file']] = d
lab = {os.path.basename(p): ('ordinary' if k == 'other' else k) for p, k, n, g, r in json.load(open(sys.argv[2]))}
cell = collections.defaultdict(lambda: collections.Counter())
for f in glob.glob(os.path.join(sys.argv[1], 'tscan*.jsonl')):
    for l in open(f):
        t = json.loads(l); d = sizes.get(t['file'])
        if not d: continue
        mb = max(t['bytes'] / 1e6, 0.01)
        bad = (t['n'] / mb < 20) or t['jumps'] > 0 or t['backwards'] > 2
        for key in (d['layout'], 'ALL'):
            c = cell[key]; c['pieces'] += 1; c['bad'] += bad
            g = lab.get(t['file'])
            if g: c['pieces_' + g] += 1; c['bad_' + g] += bad
json.dump({k: dict(v) for k, v in cell.items()}, open(sys.argv[3], 'w'), indent=1)
for k, v in cell.items(): print(k, dict(v))
