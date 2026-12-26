#!/usr/bin/env python3
"""Which cached piece of a game covers turn T?  usage: scene_resolve.py NAME START T [T ...]"""
import glob, json, os, sys
RAW = os.path.expanduser('~/nao/events/raw')
name, start = sys.argv[1], sys.argv[2]
pieces = []
for f in glob.glob(f'{RAW}/{name}-{start}*.jsonl'):
    with open(f) as fh:
        h = json.loads(fh.readline())
    pieces.append((h['first_T'] or 0, h['last_T'] or 0, h['file']))
for t in sys.argv[3:]:
    t = int(t)
    for a, b, fn in sorted(pieces):
        if a <= t <= b:
            print(t, fn, a, b)
if not pieces:
    print('no pieces for', name, start)
