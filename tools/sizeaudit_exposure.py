#!/usr/bin/env python3
"""How much of each group's data sits in the layouts the 80x24 extractor misreads.

Weights: observed turns per piece from the cmds scan (tools/cmds_scan.py), for the same 1,892 pieces in all three groups. Layout and width from tools/sizeaudit_size.py.
usage: sizeaudit_exposure.py SIZES_DIR EVENTS_PIECES.json LABELS.json OUT.json
"""
import collections, glob, json, os, sys
sizes = {}
for f in glob.glob(os.path.join(sys.argv[1], 'v2_sizes*.jsonl')):
    for l in open(f):
        d = json.loads(l)
        if 'err' in d: continue
        dl = d['dlvl_row']
        d['layout'] = ('none' if dl is None else 'tty' if dl == 24 else 'tty3' if dl == 25 else
                       'curses' if (dl > 25 or (dl < 24 and d['rows'] - dl > 4)) else 'small')
        c = d['cols']; d['wb'] = '<=80' if c <= 80 else '81-120' if c <= 120 else '121-160' if c <= 160 else '161+'
        sizes[d['file']] = d
# fraction of native top-line messages longer than 80 columns, by width bucket (tty layouts, from sizeaudit_xtab.py)
LONG = {'<=80': 0.0, '81-120': 0.019, '121-160': 0.093, '161+': 0.127}
w = collections.defaultdict(lambda: collections.defaultdict(float))
labels = {os.path.basename(p): kind for p, kind, name, game, role in json.load(open(sys.argv[3]))}
scan_dir = os.path.expanduser('~/nao/events/cmds')
for sf in glob.glob(os.path.join(scan_dir, 'scan*.jsonl')):
    for l in open(sf):
        r = json.loads(l); f = r['file']; d = sizes.get(f)
        if not d or f not in labels: continue
        kind = {'other': 'ordinary'}.get(labels[f], labels[f])
        w[kind][(d['layout'], d['wb'])] += sum(r.get('turns', {}).values())
out = {}
for k, cells in w.items():
    tot = sum(cells.values())
    lay = collections.defaultdict(float)
    for (l, b), v in cells.items(): lay[l] += v
    tty = sum(v for (l, b), v in cells.items() if l in ('tty', 'tty3', 'small'))
    lost = sum(v * LONG[b] for (l, b), v in cells.items() if l in ('tty', 'tty3', 'small'))
    out[k] = {'weight': 'observed turns (cmds scan)', 'layout_share': {l: round(v / tot, 3) for l, v in lay.items()},
              'curses_share': round(lay['curses'] / tot, 3), 'unknown_share': round(lay['none'] / tot, 3),
              'tty_messages_with_tail_beyond_col80': round(lost / tty, 3) if tty else None,
              'width_share': {b: round(sum(v for (l, bb), v in cells.items() if bb == b) / tot, 3) for b in LONG}}
json.dump(out, open(sys.argv[4], 'w'), indent=1)
for k, v in out.items(): print(k, v)
