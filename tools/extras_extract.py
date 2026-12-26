#!/usr/bin/env python3
"""Replay ttyrec pieces and write a compact per-turn series plus all messages.

usage: extras_extract.py OUTDIR file.ttyrec[.bz2] ...
Per input: OUTDIR/<basename>.json with
  msgs:   [[T, text], ...]                      one per distinct top-line message
  series: [[T, dlvl, hp, mhp, xl, hx, hy, n1, n3, letters3], ...]  one row per change of T
          n1 / n3 = letters on the map within 1 / 3 squares of the hero, letters3 = those letters
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from events_extract import Ctx, records

def process(path, outdir):
    ctx = Ctx(); msgs = []; series = []
    lastrow0 = ''; prevT = None; raw0 = ''
    for ts, chunk in records(path):
        ctx.stream.feed(chunk)
        dirty = ctx.screen.dirty
        if 22 in dirty or 23 in dirty: ctx.status()
        row0_new = 0 in dirty
        if row0_new: raw0 = ctx.line(0).rstrip()
        ctx.screen.dirty.clear()
        if ctx.T is not None and ctx.T != prevT:
            ctx.find_hero(); near3 = ctx.near(3) if ctx.hero else []
            n1 = sum(1 for c in near3 if abs(c[3]) <= 1 and abs(c[4]) <= 1)
            hx, hy = ctx.hero if ctx.hero else (None, None)
            series.append([ctx.T, ctx.dlvl, ctx.hp, ctx.mhp, ctx.xl, hx, hy, n1, len(near3), ''.join(c[0] for c in near3)])
            prevT = ctx.T
        if row0_new:
            txt = re.sub(r'\s*--More--\s*$', '', raw0).strip()
            if txt and txt != lastrow0 and ctx.T is not None:
                msgs.append([ctx.T, txt[:200]])
            lastrow0 = txt if txt else ''
    base = os.path.basename(path)
    with open(os.path.join(outdir, base + '.json'), 'w') as fh:
        json.dump({'file': base, 'msgs': msgs, 'series': series}, fh, separators=(',', ':'))

if __name__ == '__main__':
    outdir = sys.argv[1]; os.makedirs(outdir, exist_ok=True)
    for p in sys.argv[2:]:
        try: process(p, outdir); print('ok', p, flush=True)
        except Exception as e: print('ERR', p, repr(e), flush=True)
