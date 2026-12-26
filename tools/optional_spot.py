#!/usr/bin/env python3
"""Spot-check sampled fountain/sink detections: replay the piece to the turn of first sight and print the map window.
usage: optional_spot.py FEATDIR TTYDIR KIND N SEED"""
import json, os, random, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from events_extract import Ctx, records
FEAT, TTY, KIND, N, SEED = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
random.seed(SEED)
cand = []
for f in glob.glob(FEAT + '/*.json'):
    j = json.load(open(f))
    for ft in j['feats']:
        if ft[2] == KIND and ft[7] >= 3 and ft[5] is not None: cand.append((f, ft))
random.shuffle(cand)
for f, ft in cand[:N]:
    loc, dl, kind, x, y, T0, fg = ft[:7]
    path = os.path.join(TTY, os.path.basename(f)[:-5]); ctx = Ctx(); done = False
    for ts, ch in records(path):
        ctx.stream.feed(ch)
        if ctx.screen.dirty & {22, 23}: ctx.status()
        ctx.screen.dirty.clear()
        if ctx.T is not None and ctx.T >= T0 + 1 and ctx.loc == loc and ctx.screen.buffer[y][x].data == '{':
            print('---', os.path.basename(f)[:40], 'Dlvl', dl, kind, (x, y), 'T', ctx.T, 'fg', fg, 'seen turns', ft[7])
            for yy in range(max(1, y - 3), min(22, y + 4)):
                print('   ' + ''.join(ctx.screen.buffer[yy][xx].data for xx in range(max(0, x - 12), min(80, x + 13))))
            done = True; break
    if not done: print('--- not reproduced', os.path.basename(f)[:40], kind, (x, y), T0)
