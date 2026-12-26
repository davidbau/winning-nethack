#!/usr/bin/env python3
"""For every piece: how reliable is a byte-stream regex for the turn counter ('T:(\\d+)')?

usage: sizeaudit_tscan.py OUT.jsonl SHARD NSHARDS
Per piece: bytes, number of T: matches, matches per MB, backwards steps, jumps over 500.
A curses redraw that rewrites only the changed digits leaves few full 'T:' matches and wrong ones.
"""
import glob, json, os, re, sys, bz2
T = re.compile(rb'T:(\d+)')
out, shard, nsh = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
root = os.path.expanduser('~/nao/ttyrec-cache')
files = sorted(glob.glob(root + '/*.ttyrec'))[shard::nsh]
with open(out, 'w') as fh:
    for f in files:
        d = open(f, 'rb').read()
        v = [int(m.group(1)) for m in T.finditer(d)]
        fh.write(json.dumps({'file': os.path.basename(f), 'bytes': len(d), 'n': len(v),
                             'backwards': sum(1 for a, b in zip(v, v[1:]) if b < a),
                             'jumps': sum(1 for a, b in zip(v, v[1:]) if b > a + 500)}) + '\n')
