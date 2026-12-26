#!/usr/bin/env python3
"""Spot-check the curses reader: for a piece, snapshot the message window at chosen record numbers and print it
beside the messages the extractor had emitted by then (read by eye).
usage: curses_spot.py PIECE.ttyrec N_SAMPLES [seed]
"""
import json, os, random, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import curses_extract as cx
import events_extract as ee

path = os.path.expanduser(sys.argv[1]); n = int(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
nrec = sum(1 for _ in ee.records(path))
random.seed(seed)
cx.SPOT.update(random.sample(range(int(nrec * 0.2), nrec), n))
h = cx.process(path, tempfile.mkdtemp())
print('PIECE', os.path.basename(path), 'layout', h['layout'])
for s in sorted(cx.SPOT_OUT, key=lambda s: s['rec']):
    print('--- record', s['rec'], 'T', s['T'])
    print('window:')
    for l in s['win'][-8:]: print('   |' + l)
    print('extracted (last 6):')
    for t, x in s['recent']: print('   T%s %s' % (t, x))
