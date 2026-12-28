#!/usr/bin/env python3
"""Compare curses extractions of the same pieces: old file, and any number of new directories.
usage: curses_reextract_compare.py PIECES.json OLD_RESOLVER NEWDIR [NEWDIR...]
OLD_RESOLVER is a directory searched (symlinks followed) for <piece>.jsonl, or several joined with ':'.
Prints per piece first_T, last_T, n messages and the number of message texts lost / gained against the old file."""
import json, os, sys

def rd(p):
    L = [json.loads(l) for l in open(p)]
    return L[0], [x['x'] for x in L[1:] if x['k'] == 'm']

pj, olds = sys.argv[1], sys.argv[2].split(':')
news = sys.argv[3:]
for pid in json.load(open(pj)):
    op = next((os.path.join(d, pid + '.jsonl') for d in olds if os.path.exists(os.path.join(d, pid + '.jsonl'))), None)
    if op is None:
        print(pid[:44], 'no old'); continue
    oh, ox = rd(op); so = set(ox)
    row = [pid[:44].ljust(44), 'old %s-%s n%d %sx%s' % (oh['first_T'], oh['last_T'], len(ox), oh['cols'], oh['rows'])]
    for nd in news:
        p = os.path.join(nd, pid + '.jsonl')
        if not os.path.exists(p):
            row.append('-'); continue
        nh, nx = rd(p); sn = set(nx)
        row.append('| %s-%s n%d %sx%s -%d +%d' % (nh['first_T'], nh['last_T'], len(nx), nh['cols'], nh['rows'], len(so - sn), len(sn - so)))
    print(' '.join(row))
