#!/usr/bin/env python3
"""Replay one NAO ttyrec piece with pyte and write a message-by-message context log.

usage: events_extract.py OUTDIR file.ttyrec[.bz2] ...
Each input produces OUTDIR/<basename>.jsonl with a header line, then one record per
message ("m"), per level change ("L"), per periodic status sample ("s").
"""
import bz2, gzip, json, os, re, struct, sys
import pyte

ROWS, COLS = 24, 80
MAPTAG = re.compile(r'gold piece|opening in the wall|Welcome to|Vault|temple|altar|dig|shop|Closed for|vault|guard')
ST2 = re.compile(r'Dlvl:(\d+)|End Game|Home (\d+)|Fort Ludios|Astral Plane|Plane of')
ST_DLVL = re.compile(r'(?:Dlvl:(\d+)|(Home \d+)|(Fort Ludios)|(End Game)|(Astral Plane)|(Plane of \w+))')
ST_HP = re.compile(r'HP:(\d+)\((\d+)\)')
ST_AC = re.compile(r'AC:(-?\d+)')
ST_XL = re.compile(r'Xp:(\d+)(?:/(\d+))?')
ST_HD = re.compile(r'HD:(\d+)')
ST_T = re.compile(r'T:(\d+)')
ST_PW = re.compile(r'Pw:(\d+)\((\d+)\)')
ST_GOLD = re.compile(r'\$:(\d+)')
HUNGER = ('Satiated', 'Hungry', 'Weak', 'Fainting', 'Fainted', 'Starved')
CONDS = ('Stone', 'Slime', 'Strngl', 'FoodPois', 'TermIll', 'Blind', 'Deaf', 'Stun', 'Conf', 'Hallu', 'Lev', 'Fly', 'Ride')
PET_LETTERS = 'dfu'
HOSTILE_SKIP = ' .#-|+{}_<>^\\"`'


def records(path):
    op = bz2.open if path.endswith('.bz2') else open
    with op(path, 'rb') as fh:
        data = fh.read()
    i, n = 0, len(data)
    while i + 12 <= n:
        s, u, l = struct.unpack_from('<III', data, i)
        i += 12
        if i + l > n:
            break
        yield s + u / 1e6, data[i:i + l]
        i += l


class Ctx:
    def __init__(self):
        self.screen = pyte.Screen(COLS, ROWS)
        self.stream = pyte.ByteStream(self.screen)
        self.stream.use_utf8 = False
        self.T = None; self.dlvl = None; self.loc = None
        self.hp = self.mhp = self.ac = self.xl = self.pw = self.gold = None
        self.hunger = ''; self.conds = []
        self.hero = None

    def line(self, r):
        return ''.join(self.screen.buffer[r][c].data for c in range(COLS))

    def status(self):
        a, b = self.line(22), self.line(23)
        s = a + ' ' + b
        m = ST_T.search(b) or ST_T.search(s)
        if m:
            t = int(m.group(1))
            if self.T is None or self.T <= t <= self.T + 4000:
                self.T = t; self.badT = 0
            else:
                self.badT = getattr(self, 'badT', 0) + 1
                if self.badT >= 3 and abs(t - self.T) > 4000 and not (t < self.T):
                    self.T = t; self.badT = 0
        m = ST_DLVL.search(b) or ST_DLVL.search(a)
        if m:
            self.loc = next(g for g in m.groups() if g)
            self.dlvl = int(m.group(1)) if m.group(1) else None
        m = ST_HP.search(s)
        if m: self.hp, self.mhp = int(m.group(1)), int(m.group(2))
        m = ST_AC.search(s)
        if m: self.ac = int(m.group(1))
        m = ST_XL.search(s) or ST_HD.search(s)
        if m: self.xl = int(m.group(1))
        m = ST_PW.search(s)
        if m: self.pw = int(m.group(1))
        m = ST_GOLD.search(s)
        if m: self.gold = int(m.group(1))
        self.hunger = next((h for h in HUNGER if h in s), '')
        self.conds = [c for c in CONDS if c in s]

    def find_hero(self):
        cur = self.screen.cursor
        if 2 <= cur.y <= 21 and self.screen.buffer[cur.y][cur.x].data == '@':
            self.hero = (cur.x, cur.y); return
        cands = [(x, y) for y in range(1, 22) for x in range(COLS) if self.screen.buffer[y][x].data == '@']
        if not cands: return
        if len(cands) == 1 or not self.hero:
            self.hero = cands[0]; return
        hx, hy = self.hero
        self.hero = min(cands, key=lambda p: abs(p[0] - hx) + abs(p[1] - hy))

    def near(self, rad):
        """letters (char, fg, flags) within rad of the hero, with offsets."""
        if not self.hero: return []
        hx, hy = self.hero; out = []
        for y in range(max(1, hy - rad), min(22, hy + rad + 1)):
            for x in range(max(0, hx - rad), min(COLS, hx + rad + 1)):
                if (x, y) == (hx, hy): continue
                ch = self.screen.buffer[y][x]
                c = ch.data
                if c.isalpha() or c in '&;\':@':
                    out.append([c, ch.fg, ('u' if ch.underscore else '') + ('r' if ch.reverse else '') + ('b' if ch.bold else ''), x - hx, y - hy])
        return out

    def win(self, rx=10, ry=5):
        if not self.hero: return None
        hx, hy = self.hero
        return [''.join(self.screen.buffer[y][x].data for x in range(max(0, hx - rx), min(COLS, hx + rx + 1)))
                for y in range(max(1, hy - ry), min(22, hy + ry + 1))]

    def map_rows(self):
        return [self.line(y) for y in range(1, 22)]


def process(path, outdir):
    ctx = Ctx()
    base = os.path.basename(path)
    out = []
    pend = None  # (text, record)
    lastrow0 = ''
    first_T = last_T = None
    lvl_pending = None
    prev_near = []; prev_loc = None; prev_dlvl = None; prev_T = None
    nrec = 0; t0 = None
    since_status = 0
    lastrow0_raw = ''
    for ts, chunk in records(path):
        if t0 is None: t0 = ts
        nrec += 1
        ctx.stream.feed(chunk)
        dirty = ctx.screen.dirty
        if 22 in dirty or 23 in dirty:
            ctx.status()
        if ctx.T is not None:
            if first_T is None: first_T = ctx.T
            last_T = ctx.T
        if 0 in dirty:
            row0 = ctx.line(0).rstrip(); row0_new = True
        else:
            row0 = lastrow0_raw; row0_new = False
        lastrow0_raw = row0
        ctx.screen.dirty.clear()
        # level change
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
        # messages
        txt = re.sub(r'\s*--More--\s*$', '', row0).strip()
        if not row0_new:
            continue
        if txt and txt != lastrow0:
            more = '--More--' in row0
            if pend and txt.startswith(pend[0]) and len(txt) > len(pend[0]):
                pend[1]['x'] = txt
            else:
                ctx.find_hero()
                rec = {'k': 'm', 't': ctx.T, 'x': txt, 'd': ctx.dlvl, 'loc': ctx.loc, 'xl': ctx.xl, 'hp': ctx.hp, 'mhp': ctx.mhp,
                       'ac': ctx.ac, 'hg': ctx.hunger, 'cd': ctx.conds, 'pw': ctx.pw, 'g': ctx.gold, 'hero': ctx.hero,
                       'nb': ctx.near(1)}
                if MAPTAG.search(txt):
                    rec['win'] = ctx.win(); rec['hx'] = ctx.hero
                out.append(rec); pend = (txt, rec)
                rec['x'] = txt
            lastrow0 = txt
            if pend: pend = (pend[1]['x'], pend[1])
        elif not txt:
            lastrow0 = ''
    hdr = {'k': 'H', 'file': base, 'first_T': first_T, 'last_T': last_T, 'records': nrec, 'bytes': os.path.getsize(path)}
    with open(os.path.join(outdir, base + '.jsonl'), 'w') as fh:
        fh.write(json.dumps(hdr) + '\n')
        for r in out: fh.write(json.dumps(r, separators=(',', ':')) + '\n')
    return hdr


if __name__ == '__main__':
    outdir = sys.argv[1]; os.makedirs(outdir, exist_ok=True)
    for p in sys.argv[2:]:
        try:
            print(json.dumps(process(p, outdir)), flush=True)
        except Exception as e:
            print(json.dumps({'k': 'E', 'file': p, 'err': repr(e)}), flush=True)
