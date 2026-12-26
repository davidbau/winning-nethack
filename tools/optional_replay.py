#!/usr/bin/env python3
"""Replay a NAO ttyrec piece with pyte and record fountain and sink glyph sightings.

usage: optional_replay.py OUTDIR file.ttyrec[.bz2] ...
Output OUTDIR/<basename>.json: {file, first_T, last_T, feats:[[loc,dlvl,kind,x,y,first_T,color,n_turns_seen,last_T_seen]], stood:[[loc,kind,x,y,T]]}
In this NetHack both the fountain (bright blue) and the sink (white) are drawn as '{' (include/defsym.h), so the
glyph is classified by foreground colour; screen rows 1 to 21 only.
Frames with Hallucination or Blind are skipped for sightings.  'stood' lists turns where the hero's cell was a known
feature cell.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from events_extract import Ctx, records, COLS

def classify(fg):
    """'{' is both the fountain (bright blue) and the sink (white) in this NetHack: tell them apart by colour."""
    if fg in ('blue', 'brightblue', 'cyan', 'brightcyan'): return 'fountain'
    if fg in ('default', 'white', 'brightwhite'): return 'sink'
    if len(fg) == 6:
        try: r, g, b = int(fg[0:2], 16), int(fg[2:4], 16), int(fg[4:6], 16)
        except ValueError: return None
        if b > r + 40 and b > 120: return 'fountain'
        if min(r, g, b) > 150 and max(r, g, b) - min(r, g, b) < 40: return 'sink'
    return None

def plain(row, x):
    """menu and shop-price text such as '{buy 75}' puts letters or digits next to the brace; a map feature does not"""
    l = row[x - 1].data if x > 0 else ' '
    r = row[x + 1].data if x < COLS - 1 else ' '
    return not (l.isalnum() or r.isalnum())

def scan_row(screen, y, found):
    row = screen.buffer[y]
    for x in range(COLS):
        c = row[x]
        if c.data == '{' and plain(row, x):
            k = classify(c.fg)
            if k: found.append((k, x, y, c.fg))

def process(path, outdir):
    ctx = Ctx()
    feats = {}; stood = []; first_T = last_T = None; laststand = None; lastcheck = None
    for ts, chunk in records(path):
        ctx.stream.feed(chunk)
        dirty = ctx.screen.dirty
        if 22 in dirty or 23 in dirty:
            ctx.status()
        if ctx.T is not None:
            if first_T is None: first_T = ctx.T
            last_T = ctx.T
        bad = ('Hallu' in ctx.conds) or ('Blind' in ctx.conds)
        if ctx.loc is not None and not bad:
            found = []
            for y in dirty:
                if 1 <= y <= 21: scan_row(ctx.screen, y, found)
            for kind, x, y, fg in found:
                k = (ctx.loc, kind, x, y)
                if k not in feats: feats[k] = [ctx.loc, ctx.dlvl, kind, x, y, ctx.T, fg, 1, ctx.T]
        ctx.screen.dirty.clear()
        if ctx.loc is not None and ctx.T is not None and feats and ctx.T != lastcheck:
            # persistence: count the distinct game turns at which each feature cell still shows its glyph
            lastcheck = ctx.T
            for kk, f in feats.items():
                if kk[0] == ctx.loc and ctx.T != f[8]:
                    c = ctx.screen.buffer[kk[3]][kk[2]]
                    if c.data == '{' and classify(c.fg) == kk[1] and plain(ctx.screen.buffer[kk[3]], kk[2]):
                        f[7] += 1; f[8] = ctx.T
        if ctx.loc is not None and ctx.T is not None and feats and ctx.T != laststand:
            cur = ctx.screen.cursor
            if 1 <= cur.y <= 21:
                for kind in ('fountain', 'sink'):
                    if (ctx.loc, kind, cur.x, cur.y) in feats:
                        stood.append([ctx.loc, kind, cur.x, cur.y, ctx.T]); laststand = ctx.T
    base = os.path.basename(path)
    with open(os.path.join(outdir, base + '.json'), 'w') as fh:
        json.dump({'file': base, 'first_T': first_T, 'last_T': last_T, 'feats': list(feats.values()), 'stood': stood}, fh)
    return {'file': base, 'feats': len(feats), 'stood': len(stood), 'first_T': first_T, 'last_T': last_T}

if __name__ == '__main__':
    outdir = sys.argv[1]; os.makedirs(outdir, exist_ok=True)
    for p in sys.argv[2:]:
        try: print(json.dumps(process(p, outdir)), flush=True)
        except Exception as e: print(json.dumps({'file': p, 'err': repr(e)}), flush=True)
