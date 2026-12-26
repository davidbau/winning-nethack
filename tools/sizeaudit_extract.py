#!/usr/bin/env python3
"""events_extract.py at the piece's own terminal size.

Drop-in replacement for tools/events_extract.py: the same jsonl schema, but the replay
screen is as big as the terminal the piece needs (tools/sizeaudit_size.py), the top-line
message is read across the whole row, and map scans stay inside the 80 map columns.
The header record gains: cols, rows, size (class) and pat (counts of prompt and menu
titles seen on screen, a cross-check that does not depend on the message logic).

usage: sizeaudit_extract.py OUTDIR file.ttyrec ...           native size
       sizeaudit_extract.py --std OUTDIR file.ttyrec ...     80x24, as events_extract does
"""
import json, os, re, struct, sys
import pyte
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events_extract as ee
from sizeaudit_size import infer_size, size_class

MAPCOLS = 80
PATTERNS = {
    'pickup': 'Pick up what?',
    'drop_menu': 'Drop what type of items?',
    'drop_what': 'What do you want to drop?',
    'overview': 'Dungeon overview',
    'travel': 'Where do you want to travel to?',
    'farlook': 'Pick an object',
    'farlook2': 'Pick a monster, object or location',
    'engrave': 'What do you want to write in the',
    'elb': 'Elb',
    'menu_end': '(end)',
    'menu_page': '(1 of',
}


def ee_status(ctx, a, b):
    """events_extract.Ctx.status, given the text of the stat line(s) a and the Dlvl line b."""
    s = a + ' ' + b
    m = ee.ST_T.search(b) or ee.ST_T.search(s)
    if m:
        t = int(m.group(1))
        if ctx.T is None or ctx.T <= t <= ctx.T + 4000:
            ctx.T = t; ctx.badT = 0
        else:
            ctx.badT += 1
            if ctx.badT >= 3 and abs(t - ctx.T) > 4000 and not (t < ctx.T):
                ctx.T = t; ctx.badT = 0
    m = ee.ST_DLVL.search(b) or ee.ST_DLVL.search(a)
    if m:
        ctx.loc = next(g for g in m.groups() if g)
        ctx.dlvl = int(m.group(1)) if m.group(1) else None
    m = ee.ST_HP.search(s)
    if m: ctx.hp, ctx.mhp = int(m.group(1)), int(m.group(2))
    m = ee.ST_AC.search(s)
    if m: ctx.ac = int(m.group(1))
    m = ee.ST_XL.search(s) or ee.ST_HD.search(s)
    if m: ctx.xl = int(m.group(1))
    m = ee.ST_PW.search(s)
    if m: ctx.pw = int(m.group(1))
    m = ee.ST_GOLD.search(s)
    if m: ctx.gold = int(m.group(1))
    ctx.hunger = next((h for h in ee.HUNGER if h in s), '')
    ctx.conds = [c for c in ee.CONDS if c in s]


class Ctx(ee.Ctx):
    def __init__(self, cols, rows):
        self.cols, self.rows = cols, rows
        self.screen = pyte.Screen(cols, rows)
        self.stream = pyte.ByteStream(self.screen)
        self.stream.use_utf8 = False
        self.T = None; self.dlvl = None; self.loc = None
        self.hp = self.mhp = self.ac = self.xl = self.pw = self.gold = None
        self.hunger = ''; self.conds = []
        self.hero = None
        self.srow = None      # screen row of the 'Dlvl:' status line, once seen (None until then)
        self.badT = 0

    def line(self, r):
        return ''.join(self.screen.buffer[r][c].data for c in range(self.cols))

    def find_status(self, dirty):
        for r in sorted(dirty):
            if r < self.rows and ee.ST_DLVL.search(self.line(r)):
                self.srow = r; return True
        return False

    def status(self):
        # same field parsing as events_extract.Ctx.status, but on the rows the status really occupies:
        # the Dlvl line and the one or two lines above it that carry the name and the stats
        r = self.srow
        lines = [self.line(r)]
        # the stat lines sit directly above the Dlvl line: two lines on a three-line status, one on a two-line one
        if r >= 2 and 'St:' in self.line(r - 2):
            lines = [self.line(r - 2), self.line(r - 1), lines[0]]
        elif r >= 1 and 'St:' in self.line(r - 1):
            lines = [self.line(r - 1), lines[0]]
        self._parse(' '.join(lines[:-1]) if len(lines) > 1 else lines[0], lines[-1])

    def _parse(self, a, b):
        ee_status(self, a, b)

    def find_hero(self):
        cur = self.screen.cursor
        if 2 <= cur.y <= 21 and cur.x < MAPCOLS and self.screen.buffer[cur.y][cur.x].data == '@':
            self.hero = (cur.x, cur.y); return
        cands = [(x, y) for y in range(1, 22) for x in range(MAPCOLS) if self.screen.buffer[y][x].data == '@']
        if not cands: return
        if len(cands) == 1 or not self.hero:
            self.hero = cands[0]; return
        hx, hy = self.hero
        self.hero = min(cands, key=lambda p: abs(p[0] - hx) + abs(p[1] - hy))

    def near(self, rad):
        if not self.hero: return []
        hx, hy = self.hero; out = []
        for y in range(max(1, hy - rad), min(22, hy + rad + 1)):
            for x in range(max(0, hx - rad), min(MAPCOLS, hx + rad + 1)):
                if (x, y) == (hx, hy): continue
                ch = self.screen.buffer[y][x]
                c = ch.data
                if c.isalpha() or c in '&;\':@':
                    out.append([c, ch.fg, ('u' if ch.underscore else '') + ('r' if ch.reverse else '') + ('b' if ch.bold else ''), x - hx, y - hy])
        return out

    def win(self, rx=10, ry=5):
        if not self.hero: return None
        hx, hy = self.hero
        return [''.join(self.screen.buffer[y][x].data for x in range(max(0, hx - rx), min(MAPCOLS, hx + rx + 1)))
                for y in range(max(1, hy - ry), min(22, hy + ry + 1))]

    def map_rows(self):
        return [self.line(y)[:MAPCOLS] for y in range(1, 22)]


def process(path, outdir, native=True):
    info = infer_size(path)
    if native:
        cols = max(80, info['cols'] + 8); rows = max(24, info['rows'] + 2)
    else:
        cols, rows = 80, 24
    ctx = Ctx(cols, rows)
    base = os.path.basename(path)
    out = []
    pend = None
    lastrow0 = ''
    first_T = last_T = None
    lvl_pending = None
    prev_near = []; prev_loc = None; prev_dlvl = None; prev_T = None
    nrec = 0
    since_status = 0
    lastrow0_raw = ''
    pat = {k: 0 for k in PATTERNS}
    present = {k: False for k in PATTERNS}
    long_msgs = 0
    dlvl_rows = {}
    for ts, chunk in ee.records(path):
        nrec += 1
        ctx.stream.feed(chunk)
        if nrec % 150 == 0:
            for r_ in range(rows):
                if ee.ST_DLVL.search(ctx.line(r_)):
                    dlvl_rows[r_] = dlvl_rows.get(r_, 0) + 1
        dirty = ctx.screen.dirty
        if not native:
            if 22 in dirty or 23 in dirty:
                ee.Ctx.status(ctx)          # the fixed rows events_extract reads
        elif ctx.srow is None:
            if ctx.find_status(dirty): ctx.status()
        elif any(ctx.srow - 2 <= r_ <= ctx.srow for r_ in dirty):
            ctx.status()
        # prompt and menu titles on any dirty row
        if dirty:
            text = '\n'.join(ctx.line(r) for r in dirty if r < rows)
            for k, s_ in PATTERNS.items():
                here = s_ in text
                if here and not present[k]:
                    pat[k] += 1; present[k] = True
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
            rec = {'k': 'L', 't': ctx.T, 'from': [prev_loc, prev_dlvl], 'to': [ctx.loc, ctx.dlvl],
                   'before': prev_near, 'after': [], 'hallu': 'Hallu' in ctx.conds}
            out.append(rec); lvl_pending = rec
        if ctx.T is not None:
            if lvl_pending is not None and ctx.T != lvl_pending['t'] or (lvl_pending is not None and not lvl_pending['after']):
                if ctx.T - lvl_pending['t'] <= 4:
                    ctx.find_hero()
                    lvl_pending['after'].append([ctx.T] + [ctx.near(4)])
                if ctx.T - lvl_pending['t'] > 4 or len(lvl_pending['after']) >= 6:
                    lvl_pending = None
            if ctx.T != prev_T or since_status > 40:
                ctx.find_hero(); prev_near = ctx.near(1); prev_T = ctx.T
        prev_loc, prev_dlvl = ctx.loc, ctx.dlvl
        since_status += 1
        txt = re.sub(r'\s*--More--\s*$', '', row0).strip()
        if not row0_new:
            continue
        if txt and txt != lastrow0:
            if len(txt) > 80: long_msgs += 1
            if pend and txt.startswith(pend[0]) and len(txt) > len(pend[0]):
                pend[1]['x'] = txt
            else:
                ctx.find_hero()
                rec = {'k': 'm', 't': ctx.T, 'x': txt, 'd': ctx.dlvl, 'loc': ctx.loc, 'xl': ctx.xl, 'hp': ctx.hp, 'mhp': ctx.mhp,
                       'ac': ctx.ac, 'hg': ctx.hunger, 'cd': ctx.conds, 'pw': ctx.pw, 'g': ctx.gold, 'hero': ctx.hero,
                       'nb': ctx.near(1)}
                if ee.MAPTAG.search(txt):
                    rec['win'] = ctx.win(); rec['hx'] = ctx.hero
                out.append(rec); pend = (txt, rec)
                rec['x'] = txt
            lastrow0 = txt
            if pend: pend = (pend[1]['x'], pend[1])
        elif not txt:
            lastrow0 = ''
    hdr = {'k': 'H', 'file': base, 'first_T': first_T, 'last_T': last_T, 'records': nrec, 'bytes': os.path.getsize(path),
           'cols': cols, 'rows': rows, 'size': size_class(info), 'iface': info['iface'], 'pat': pat, 'long_msgs': long_msgs, 'dlvl_rows': dlvl_rows}
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, base + '.jsonl'), 'w') as fh:
        fh.write(json.dumps(hdr) + '\n')
        for r in out: fh.write(json.dumps(r, separators=(',', ':')) + '\n')
    return hdr


if __name__ == '__main__':
    args = sys.argv[1:]
    native = True
    if args and args[0] == '--std':
        native = False; args = args[1:]
    outdir = args[0]
    for p in args[1:]:
        try:
            print(json.dumps(process(p, outdir, native)), flush=True)
        except Exception as e:
            print(json.dumps({'k': 'E', 'file': p, 'err': repr(e)}), flush=True)
