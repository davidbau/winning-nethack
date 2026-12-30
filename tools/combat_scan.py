#!/usr/bin/env python3
"""Combat scan: replay a ttyrec piece at its native size and write what a tactics analysis needs.

The replay, status reading and top-line message capture are sizeaudit_extract's (native size, status on the
rows it really occupies, the top line read across the whole row, messages split on runs of two or more spaces
as rx2_messages does).  On top of them this records where the hero and the monsters are each time the game
waits for a key:

  {"k":"H", ...}                header (sizeaudit_extract fields plus n_samples)
  {"k":"m","t","x","hp","mhp","xl","d","h"}      one per message; h = hero [x,y] at the message
  {"k":"P","t","hp","mhp","xl","d","h","mon","nb"}  a sample: the screen as the player saw it before a key,
                                when any monster letter is within RAD of the hero or was in the previous sample.
                                mon = [[char, fg, attr, dx, dy], ...] for letters (and & ; ' : @ I) within RAD;
                                attr: 'u' underline, 'r' reverse, 'b' bold (pets are often highlighted);
                                nb = the 8 squares around the hero, rows dy=-1,0,1 and dx=-1,0,1 without the hero:
                                [[char, fg], ...] (terrain where the hero might step: '#' corridor, brown '|' '-' door)
  {"k":"L","t","from","to","h"}  a change of Dlvl (or other location label)
  {"k":"W","t","w"}             a window title seen (spell menu, farlook, travel)
  {"k":"I","t","title","pr","items"}  a menu or list drawn on the right of the screen with "x - name" lines
                                (inventory, the "?" list at an item prompt, spell menu, pickup menus): title = its
                                first line, pr = the prompt on the top line when it was drawn, items = [[letter, text]].
                                Added for tools/combat_actions_scan.py; older readers ignore it.
  m records also carry "pw" (the Pw on the status line).

A sample is taken when a ttyrec record ends with the cursor on an '@' in the map area and the turn counter or
the hero's square changed since the last sample.  In tty the cursor rests on the hero while the game waits for a
command, so this is one sample per command that moved the hero or used time (a fast hero's second move in a turn
is its own sample).  Curses pieces have a different map origin; analyses use tty pieces only.

usage: combat_scan.py OUTDIR file.ttyrec[.bz2] ...
       combat_scan.py --list LIST OUTDIR SHARD NSHARDS     (LIST: one ttyrec path per line)
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events_extract as ee
import sizeaudit_extract as se
from sizeaudit_size import infer_size, size_class

RAD = 7
MAPCOLS = se.MAPCOLS
SPLIT = re.compile(r'\s{2,}')
MORE = re.compile(r'\s*--More--\s*')
WINDOWS = {'cast': 'Choose which spell to cast', 'farlook': 'Pick an object', 'travel': 'Where do you want to travel to?',
           'enhance': 'Pick a skill to advance', 'pray_conf': 'Are you sure you want to pray?'}
MONCH = set('&;\':@I')
MENU_ITEM = re.compile(r'(?:^|\s)([a-zA-Z$#]) - (\S.*?)\s*$')


def monsters(ctx, rad=RAD):
    hx, hy = ctx.hero
    out = []
    buf = ctx.screen.buffer
    for y in range(max(1, hy - rad), min(22, hy + rad + 1)):
        row = buf[y]
        for x in range(max(0, hx - rad), min(MAPCOLS, hx + rad + 1)):
            if x == hx and y == hy:
                continue
            ch = row[x]
            c = ch.data
            if c.isalpha() or c in MONCH:
                out.append([c, ch.fg, ('u' if ch.underscore else '') + ('r' if ch.reverse else '') + ('b' if ch.bold else ''),
                            x - hx, y - hy])
    return out


def neighbours(ctx):
    hx, hy = ctx.hero
    out = []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dx == 0 and dy == 0: continue
            x, y = hx + dx, hy + dy
            if 1 <= y <= 21 and 0 <= x < MAPCOLS:
                ch = ctx.screen.buffer[y][x]; out.append([ch.data, ch.fg])
            else:
                out.append([' ', 'default'])
    return out


def process(path, outdir):
    info = infer_size(path)
    cols = max(80, info['cols'] + 8); rows = max(24, info['rows'] + 2)
    ctx = se.Ctx(cols, rows)
    base = os.path.basename(path)
    for suf in ('.bz2',):
        if base.endswith(suf): base = base[:-len(suf)]
    out = []
    pend = None
    lastrow0 = ''
    lastrow0_raw = ''
    first_T = last_T = None
    prev_loc = prev_dlvl = None
    last_sample = None          # (T, hero)
    last_had_mon = False
    n_samples = 0
    present = {k: False for k in WINDOWS}
    last_menu = None
    for ts, chunk in ee.records(path):
        ctx.stream.feed(chunk)
        dirty = ctx.screen.dirty
        if ctx.srow is None:
            if ctx.find_status(dirty): ctx.status()
        elif any(ctx.srow - 2 <= r_ <= ctx.srow for r_ in dirty):
            ctx.status()
        if len(dirty) >= 3:
            ml = [ctx.line(r) for r in sorted(dirty) if r < rows]
            items = []
            for ln in ml:
                mi = MENU_ITEM.search(ln)
                if mi: items.append([mi.group(1), mi.group(2)])
            if len(items) >= 2 and items != last_menu and ctx.T is not None:
                last_menu = items
                first = ml[0]
                col = min(MENU_ITEM.search(l).start() for l in ml if MENU_ITEM.search(l))
                title = '' if MENU_ITEM.search(first) else first[col:].strip()
                out.append({'k': 'I', 't': ctx.T, 'title': title, 'pr': lastrow0_raw if 'What do you want' in lastrow0_raw else '',
                            'items': items})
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
        if prev_loc is not None and key != (prev_loc, prev_dlvl) and ctx.T is not None:
            out.append({'k': 'L', 't': ctx.T, 'from': [prev_loc, prev_dlvl], 'to': [ctx.loc, ctx.dlvl],
                        'h': list(ctx.hero) if ctx.hero else None})
            last_sample = None
        prev_loc, prev_dlvl = ctx.loc, ctx.dlvl
        # messages (sizeaudit_extract's rule; a growing top line extends the pending record)
        if row0_new:
            txt = MORE.sub('', row0).strip()
            if txt and txt != lastrow0:
                if pend and txt.startswith(pend[0]) and len(txt) > len(pend[0]):
                    pend[1]['x'] = txt
                else:
                    ctx.find_hero()
                    rec = {'k': 'm', 't': ctx.T, 'x': txt, 'hp': ctx.hp, 'mhp': ctx.mhp, 'xl': ctx.xl, 'd': ctx.dlvl,
                           'pw': ctx.pw, 'h': list(ctx.hero) if ctx.hero else None}
                    out.append(rec); pend = (txt, rec)
                lastrow0 = txt
                if pend: pend = (pend[1]['x'], pend[1])
            elif not txt:
                lastrow0 = ''
        # sample at a command wait: cursor on an '@' in the map area
        cur = ctx.screen.cursor
        if 1 <= cur.y <= 21 and cur.x < MAPCOLS and ctx.screen.buffer[cur.y][cur.x].data == '@' and ctx.T is not None:
            hero = (cur.x, cur.y)
            if last_sample is None or last_sample != (ctx.T, hero):
                # the game is waiting for a key: the next top-line text is a new message even if it repeats
                # the last one ("You miss the jackal." two turns running)
                lastrow0 = ''; pend = None
                ctx.hero = hero
                last_sample = (ctx.T, hero)
                n_samples += 1
                mon = monsters(ctx)
                if mon or last_had_mon:
                    out.append({'k': 'P', 't': ctx.T, 'hp': ctx.hp, 'mhp': ctx.mhp, 'xl': ctx.xl, 'd': ctx.dlvl,
                                'h': [cur.x, cur.y], 'mon': mon, 'nb': neighbours(ctx)})
                last_had_mon = bool(mon)
    # split joined top-line messages (rx2_messages rule)
    final = []
    for r in out:
        if r['k'] != 'm':
            final.append(r); continue
        parts = [p for p in SPLIT.split(MORE.sub('  ', r['x'])) if p.strip()]
        for p in parts or [r['x']]:
            q = dict(r); q['x'] = p; final.append(q)
    hdr = {'k': 'H', 'file': base, 'first_T': first_T, 'last_T': last_T, 'bytes': os.path.getsize(path),
           'cols': cols, 'rows': rows, 'size': size_class(info), 'iface': info['iface'], 'n_samples': n_samples,
           'rad': RAD}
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
