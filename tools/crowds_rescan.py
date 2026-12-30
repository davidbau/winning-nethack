#!/usr/bin/env python3
"""Crowds rescan: tools/combat_scan.py with a longer neighbourhood on every sample.

Same replay, same records.  The 'nb' list of each P record keeps its first 8 entries (the squares around the hero, as combat_scan
writes them) and gains, in order:
  nb[8:24]   the 16 squares of the 5x5 ring around the hero (rows dy=-2..2, columns dx=-2..2, the inner 3x3 left out)
  nb[24]     [glyph, colour] of the square the hero stands on, from a map of what the screen showed on that square earlier on the
             same level (cells within 3 of the hero at every sample, monsters and the hero's own '@' skipped); ['',''] if never seen
  nb[25]     [status conditions joined by spaces, ''] (Blind, Stun, Conf, Hallu, Lev, ...)
tools/combat_lib.py reads only nb[0:8], so the old analyses read these files unchanged.

usage: crowds_rescan.py LIST OUTDIR SHARD NSHARDS     (LIST: one ttyrec path per line)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_scan as cs

_orig = cs.neighbours
_shadow = {}


def neighbours_x(ctx):
    base = _orig(ctx)
    hx, hy = ctx.hero
    buf = ctx.screen.buffer
    sh = _shadow.setdefault((ctx.loc, ctx.dlvl), {})
    for dy in range(-3, 4):
        y = hy + dy
        if not 1 <= y <= 21: continue
        row = buf[y]
        for dx in range(-3, 4):
            x = hx + dx
            if (dx == 0 and dy == 0) or not 0 <= x < cs.MAPCOLS: continue
            ch = row[x]; c = ch.data
            if c.isalpha() or c in cs.MONCH or c == ' ' and (x, y) not in sh: 
                if c == ' ': sh[(x, y)] = (c, ch.fg)
                continue
            sh[(x, y)] = (c, ch.fg)
    ring = []
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            if abs(dx) <= 1 and abs(dy) <= 1: continue
            x, y = hx + dx, hy + dy
            if 1 <= y <= 21 and 0 <= x < cs.MAPCOLS:
                ch = buf[y][x]; ring.append([ch.data, ch.fg])
            else:
                ring.append([' ', 'default'])
    under = list(sh.get((hx, hy), ('', '')))
    return base + ring + [under] + [[' '.join(ctx.conds), '']]


cs.neighbours = neighbours_x

if __name__ == '__main__':
    lst, outdir, shard, nsh = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    cs.main(['--list', lst, outdir, shard, nsh])
