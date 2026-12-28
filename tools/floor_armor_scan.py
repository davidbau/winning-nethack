#!/usr/bin/env python3
"""Floor armor scan: replay a ttyrec piece at its native size and record every `[` (armor) drawn on the map,
where the hero stood, and the messages, so an analysis can ask which armor the player met, walked onto, looked
at, picked up or passed by (teleport #4179).

Replay, status and message capture are combat_scan's (sizeaudit_extract's reader).  Output, one JSON per line:

  {"k":"H", ...}                    header (file, first_T, last_T, cols, rows, iface, n_samples)
  {"k":"S","t","d","h":[x,y]}        the hero's square at each command wait where it changed
  {"k":"A","t","d","add":[[x,y],..],"del":[[x,y],..]}
                                    `[` cells that appeared on, or left, the map since the last command wait on
                                    this level.  A `[` under a monster or the hero is hidden, not removed, so a
                                    cell is dropped only when another non-monster glyph replaces it.
  {"k":"m","t","x","d","h"}          a top-line message (joined messages split as in combat_scan)
  {"k":"W","t","w"}                  a window title: farlook ("Pick an object"), a pick-up menu, a look-here list
  {"k":"L","t","from","to"}          a change of Dlvl

Map rows 1-21, columns below sizeaudit_extract's MAPCOLS.  A `[` is any cell whose character is '['; a mimic
drawn as `[` counts too (rare).  Curses pieces have a different map origin; analyses use tty pieces only.

usage: floor_armor_scan.py OUTDIR file.ttyrec[.bz2] ...
       floor_armor_scan.py --list LIST OUTDIR SHARD NSHARDS
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events_extract as ee
import sizeaudit_extract as se
from sizeaudit_size import infer_size, size_class

MAPCOLS = se.MAPCOLS
SPLIT = re.compile(r'\s{2,}')
MORE = re.compile(r'\s*--More--\s*')
WINDOWS = {'farlook': 'Pick an object', 'pickup': 'Pick up what?', 'lookhere': 'Things that are here:'}
MONCH = set('&;\':@I')


def armor_cells(ctx):
    buf = ctx.screen.buffer
    seen, other = set(), set()
    for y in range(1, 22):
        row = buf[y]
        for x in range(0, MAPCOLS):
            c = row[x].data
            if c == '[':
                seen.add((x, y))
            elif not (c.isalpha() or c in MONCH):
                other.add((x, y))
    return seen, other


def process(path, outdir):
    info = infer_size(path)
    cols = max(80, info['cols'] + 8); rows = max(24, info['rows'] + 2)
    ctx = se.Ctx(cols, rows)
    base = os.path.basename(path)
    if base.endswith('.bz2'): base = base[:-4]
    out = []
    pend = None
    lastrow0 = lastrow0_raw = ''
    first_T = last_T = None
    prev_key = None
    last_sample = None
    n_samples = 0
    present = {k: False for k in WINDOWS}
    shown = {}                      # level key -> set of `[` cells currently remembered
    for ts, chunk in ee.records(path):
        ctx.stream.feed(chunk)
        dirty = ctx.screen.dirty
        if ctx.srow is None:
            if ctx.find_status(dirty): ctx.status()
        elif any(ctx.srow - 2 <= r_ <= ctx.srow for r_ in dirty):
            ctx.status()
        if dirty:
            text = '\n'.join(ctx.line(r) for r in dirty if r < rows)
            for k, s_ in WINDOWS.items():
                here = s_ in text
                if here and not present[k]:
                    present[k] = True
                    out.append({'k': 'W', 't': ctx.T, 'w': k})
                elif not here and (0 in dirty or len(dirty) >= 8):
                    present[k] = False
        if ctx.T is not None:
            if first_T is None: first_T = ctx.T
            last_T = ctx.T
        if 0 in dirty:
            row0 = ctx.line(0).rstrip(); row0_new = True
        else:
            row0 = lastrow0_raw; row0_new = False
        lastrow0_raw = row0
        ctx.screen.dirty.clear()
        key = (ctx.loc, ctx.dlvl)
        if prev_key is not None and key != prev_key and ctx.T is not None:
            out.append({'k': 'L', 't': ctx.T, 'from': list(prev_key), 'to': list(key)})
            last_sample = None
        prev_key = key
        if row0_new:
            txt = MORE.sub('', row0).strip()
            if txt and txt != lastrow0:
                if pend and txt.startswith(pend[0]) and len(txt) > len(pend[0]):
                    pend[1]['x'] = txt
                else:
                    rec = {'k': 'm', 't': ctx.T, 'x': txt, 'd': ctx.dlvl, 'h': list(ctx.hero) if ctx.hero else None}
                    out.append(rec); pend = (txt, rec)
                lastrow0 = txt
                if pend: pend = (pend[1]['x'], pend[1])
            elif not txt:
                lastrow0 = ''
        cur = ctx.screen.cursor
        if 1 <= cur.y <= 21 and cur.x < MAPCOLS and ctx.screen.buffer[cur.y][cur.x].data == '@' and ctx.T is not None:
            hero = (cur.x, cur.y)
            if last_sample is None or last_sample != (ctx.T, hero):
                lastrow0 = ''; pend = None
                ctx.hero = hero
                if last_sample is None or last_sample[1] != hero:
                    out.append({'k': 'S', 't': ctx.T, 'd': ctx.dlvl, 'h': [hero[0], hero[1]]})
                last_sample = (ctx.T, hero)
                n_samples += 1
                seen, other = armor_cells(ctx)
                lv = shown.setdefault(key, set())
                add = sorted(seen - lv)
                gone = sorted(c for c in lv - seen if c in other and c != hero)
                if add or gone:
                    out.append({'k': 'A', 't': ctx.T, 'd': ctx.dlvl, 'add': [list(c) for c in add],
                                'del': [list(c) for c in gone]})
                lv |= set(add); lv -= set(gone)
    final = []
    for r in out:
        if r['k'] != 'm':
            final.append(r); continue
        parts = [p for p in SPLIT.split(MORE.sub('  ', r['x'])) if p.strip()]
        for p in parts or [r['x']]:
            q = dict(r); q['x'] = p; final.append(q)
    hdr = {'k': 'H', 'file': base, 'first_T': first_T, 'last_T': last_T, 'bytes': os.path.getsize(path),
           'cols': cols, 'rows': rows, 'size': size_class(info), 'iface': info['iface'], 'n_samples': n_samples}
    os.makedirs(outdir, exist_ok=True)
    tmp = os.path.join(outdir, base + '.jsonl.tmp')
    with open(tmp, 'w') as fh:
        fh.write(json.dumps(hdr) + '\n')
        for r in final: fh.write(json.dumps(r, separators=(',', ':')) + '\n')
    os.replace(tmp, os.path.join(outdir, base + '.jsonl'))
    return hdr


def main(args):
    if args and args[0] == '--list':
        lst, outdir, shard, nsh = args[1], args[2], int(args[3]), int(args[4])
        paths = [l.strip() for l in open(lst) if l.strip()]
        paths = [p for i, p in enumerate(paths) if i % nsh == shard]
    else:
        outdir, paths = args[0], args[1:]
    for p in paths:
        b = os.path.basename(p)
        if b.endswith('.bz2'): b = b[:-4]
        if os.path.exists(os.path.join(outdir, b + '.jsonl')):
            continue
        try:
            print(json.dumps(process(p, outdir)), flush=True)
        except Exception as e:
            print(json.dumps({'k': 'E', 'file': p, 'err': repr(e)}), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
