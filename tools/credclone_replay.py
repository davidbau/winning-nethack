#!/usr/bin/env python3
"""credclone_replay.py: petshop_replay.py with message rows 0 AND 1 joined when the top line wraps
(long shop messages such as "You drop a bag containing 28 items.  You have established 4241 zorkmids credit." wrap
onto screen row 1; row 0 alone loses the credit amount).

Replay NAO ttyrec pieces with pyte and log shop-relevant messages with full map snapshots.

usage: credclone_replay.py OUTDIR file.ttyrec[.bz2] ...
Uses Ctx and records() from events_extract.py (same directory).  Each piece writes
OUTDIR/<basename>.jsonl; each record has t, d, x (message), hero (x,y), pets (d/f/u glyph cells with
reverse flag), and for shop events a full map snapshot 'map' (21 rows).  Menu screens that mention
containers are stored whole as 'k':'S'.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from events_extract import Ctx, records, COLS

SHOP = re.compile(r'establish|Welcome( again)? to |You enter .*!|picks up |drops |^You drop |^You put |^You take |You bought |credit|You stole|You owe|Thank you for shopping|'
                  r'^[a-zA-Z$] - |You see here|contents of|You sold|offers? |gives you|robbed|angry|Be careful|Please pay|is no longer|dropped|leaves|You remove|You (?:carefully )?open|Hello, stranger')
MENU = re.compile(r'Take out what|Put in what|Do what with|Contents of|is empty|You carefully open|Looting|loot|Stash')


def pets(ctx):
    out = []
    for y in range(1, 22):
        row = ctx.screen.buffer[y]
        for x in range(COLS):
            c = row[x]
            if c.data in 'dfu' and (c.fg != 'default' or c.reverse):
                out.append([c.data, x, y, 'r' if c.reverse else ''])
    return out


def process(path, outdir):
    ctx = Ctx(); base = os.path.basename(path); out = []
    last_txt = ''; last_menu = ''
    for ts, chunk in records(path):
        ctx.stream.feed(chunk)
        dirty = set(ctx.screen.dirty)
        if 22 in dirty or 23 in dirty: ctx.status()
        # a long message wraps onto screen row 1 in a later chunk; row 0 is not dirty then, so also fire on row 1
        # when row 0 is full and row 1 starts at column 0 (the continuation)
        newrow = (0 in dirty) or (1 in dirty and len(ctx.line(0).rstrip()) >= 74 and ctx.line(1)[:1] not in ('', ' '))
        if len(dirty) >= 4 and ctx.T is not None:
            txtm = ' '.join(ctx.line(y)[30:] for y in sorted(dirty) if 0 <= y < 23)
            if MENU.search(txtm):
                scr = [ctx.line(y) for y in range(24)]
                key = '\n'.join(scr)
                if key != last_menu:
                    last_menu = key
                    ctx.find_hero()
                    out.append({'k': 'S', 't': ctx.T, 'd': ctx.dlvl, 'scr': scr, 'hero': ctx.hero})
        ctx.screen.dirty.clear()
        if not newrow: continue
        row0 = ctx.line(0).rstrip()
        if len(row0) >= 74:
            r1 = ctx.line(1)
            if r1[:1] not in ('', ' '):
                cont = re.split(r'\s{3,}', r1.rstrip())[0]
                row0 = row0 + ('' if row0.endswith('-') else ' ') + cont
        txt = re.sub(r'\s*--More--\s*$', '', row0).strip()
        if not txt or txt == last_txt:
            if not txt: last_txt = ''
            continue
        last_txt = txt
        if ctx.T is None or not SHOP.search(txt): continue
        ctx.find_hero()
        rec = {'k': 'm', 't': ctx.T, 'd': ctx.dlvl, 'loc': ctx.loc, 'x': txt, 'hero': ctx.hero, 'xl': ctx.xl, 'g': ctx.gold, 'pets': pets(ctx)}
        rec['map'] = [ctx.line(y) for y in range(1, 22)]
        out.append(rec)
    with open(os.path.join(outdir, base + '.jsonl'), 'w') as fh:
        for r in out: fh.write(json.dumps(r, separators=(',', ':')) + '\n')
    return {'file': base, 'records': len(out)}


if __name__ == '__main__':
    outdir = sys.argv[1]; os.makedirs(outdir, exist_ok=True)
    for p in sys.argv[2:]:
        try: print(json.dumps(process(p, outdir)), flush=True)
        except Exception as e: print(json.dumps({'file': p, 'err': repr(e)}), flush=True)
