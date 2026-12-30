#!/usr/bin/env python3
"""Crowds rescan: tools/combat_scan.py with a longer neighbourhood on every sample.

Same replay, same records.  The 'nb' list of each P record keeps its first 8 entries (the squares around the hero, as combat_scan
writes them) and gains, in order:
  nb[8:24]   the 16 squares of the 5x5 ring around the hero (rows dy=-2..2, columns dx=-2..2, the inner 3x3 left out)
  nb[24]     [glyph, colour] of the square the hero stands on, from a map of what the screen showed on that square earlier on the
             same level (cells within 2 of the hero at every command wait, within 7 when a monster is in view; monsters and the hero's
             own '@' skipped); ['',''] if never seen
  mon[i][5:7]  the same map's glyph and colour for the square of each monster letter ('' if never seen), added to each 'mon' entry
  nb[25]     [status conditions joined by spaces, '']
  nb[26]     only on fight screens (2 or more monster letters within 2 squares): the 56 squares of the 9x9 ring beyond the 5x5, rows -4..4, columns -4..4 (Blind, Stun, Conf, Hallu, Lev, ...)
tools/combat_lib.py reads only nb[0:8], so the old analyses read these files unchanged.

usage: crowds_rescan.py LIST OUTDIR SHARD NSHARDS     (LIST: one ttyrec path per line)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_scan as cs

_orig = cs.neighbours
_orig_monsters = cs.monsters
_shadow = {}


def _update(ctx, rad):
    hx, hy = ctx.hero
    buf = ctx.screen.buffer
    sh = _shadow.setdefault((ctx.loc, ctx.dlvl), {})
    for dy in range(-rad, rad + 1):
        y = hy + dy
        if not 1 <= y <= 21: continue
        row = buf[y]
        for dx in range(-rad, rad + 1):
            x = hx + dx
            if (dx == 0 and dy == 0) or not 0 <= x < cs.MAPCOLS: continue
            ch = row[x]; c = ch.data
            if c.isalpha() or c in cs.MONCH: continue
            if c == ' ' and (x, y) in sh: continue
            sh[(x, y)] = (c, ch.fg)
    return sh


def monsters_x(ctx, rad=cs.RAD):
    """combat_scan.monsters, with the map memory updated at every command wait (2 squares around the hero, 7 when a monster is in view)
    and the remembered glyph and colour of each monster's square appended to its entry ('' when never seen)"""
    mon = _orig_monsters(ctx, rad)
    sh = _update(ctx, 7 if mon else 2)
    hx, hy = ctx.hero
    for m in mon:
        t = sh.get((hx + m[3], hy + m[4]))
        m.append(t[0] if t else ''); m.append(t[1] if t else '')
    return mon


def neighbours_x(ctx):
    base = _orig(ctx)
    hx, hy = ctx.hero
    buf = ctx.screen.buffer
    sh = _shadow.setdefault((ctx.loc, ctx.dlvl), {})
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
    out = base + ring + [under] + [[' '.join(ctx.conds), '']]
    # a fight screen (2 or more monster letters within 2 squares): the 56 squares of the 9x9 ring beyond the 5x5 (rows -4..4, columns -4..4)
    near = 0
    for dy in range(-2, 3):
        y = hy + dy
        if not 1 <= y <= 21: continue
        for dx in range(-2, 3):
            x = hx + dx
            if (dx or dy) and 0 <= x < cs.MAPCOLS:
                c = buf[y][x].data
                if c.isalpha() or c in cs.MONCH: near += 1
    if near >= 2:
        r4 = []
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                if abs(dx) <= 2 and abs(dy) <= 2: continue
                x, y = hx + dx, hy + dy
                if 1 <= y <= 21 and 0 <= x < cs.MAPCOLS:
                    ch = buf[y][x]; r4.append([ch.data, ch.fg])
                else:
                    r4.append([' ', 'default'])
        out.append(r4)
    return out


cs.monsters = monsters_x
cs.neighbours = neighbours_x

if __name__ == '__main__':
    lst, outdir, shard, nsh = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    cs.main(['--list', lst, outdir, shard, nsh])
