#!/usr/bin/env python3
"""loopwatch_tape.py FILE OUT.jsonl LO HI : replay one ttyrec; for every record whose game turn is in [LO,HI]
write {ts, T, gold, dlvl, xl, hp, top (rows 0-2), cur, full (24 rows, only when message/menu text changed)}"""
import sys, os, json, re
sys.path.insert(0, os.path.expanduser('~/nao/tools'))
import events_extract as E
path, out, lo, hi = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
ctx = E.Ctx(); last = None; n = 0
with open(out, 'w') as fo:
    for ts, chunk in E.records(path):
        ctx.stream.feed(chunk)
        d = ctx.screen.dirty
        if 22 in d or 23 in d: ctx.status()
        ctx.screen.dirty.clear()
        if ctx.T is None or ctx.T < lo or ctx.T > hi: 
            if ctx.T is not None and ctx.T > hi + 5: break
            continue
        top = [ctx.line(r).rstrip() for r in range(0, 3)]
        full = [ctx.line(r).rstrip() for r in range(0, 24)]
        key = (tuple(top), ctx.gold, ctx.T, tuple(full[3:21]))
        if key == last: continue
        last = key
        fo.write(json.dumps(dict(ts=ts, T=ctx.T, gold=ctx.gold, dlvl=ctx.dlvl, xl=ctx.xl, hp=ctx.hp, cur=[ctx.screen.cursor.x, ctx.screen.cursor.y], full=full)) + '\n'); n += 1
print(out, n)
