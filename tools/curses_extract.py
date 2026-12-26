#!/usr/bin/env python3
"""Drop-in replacement for sizeaudit_extract.py for pieces recorded with the curses interface.

Same jsonl schema (header 'H', message 'm', level change 'L').  The replay is at the piece's
native size; the window rectangles come from tools/curses_layout.py (voted over sampled frames);
the message window is read as a list of lines and diffed, the status window is parsed with the
same field regexes as the tty extractor, and the map window is exposed to the tty helpers
(find_hero, near, win) as an 80-column map whose row index is the NetHack y and whose column
index is x-1, exactly as the tty port draws it.

usage: curses_extract.py OUTDIR file.ttyrec ...
"""
import difflib, json, os, re, sys
import pyte
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events_extract as ee
import sizeaudit_extract as se
import curses_layout as cl
import curses_replay as crp
from sizeaudit_size import infer_size, size_class

BLANK = pyte.screens.Char(' ')
BOXCH = '│┌┐└┘─├┤┬┴┼'


class _Row:
    def __init__(self, real_row, c0, n):
        self.r, self.c0, self.n = real_row, c0, n

    def __getitem__(self, x):
        if 0 <= x < self.n:
            return self.r[self.c0 + x]
        return BLANK


class _MapBuf:
    """buffer[y][x] of the tty map: y = NetHack y, x = NetHack x - 1."""
    def __init__(self, scr, lay):
        self.scr, self.lay = scr, lay

    def __getitem__(self, y):
        r0, r1, c0, c1 = self.lay['map']
        if 0 <= y <= r1 - r0:
            return _Row(self.scr.buffer[r0 + y], c0, c1 - c0 + 1)
        return _Row({}, 0, 0)


class _Cursor:
    def __init__(self, x, y):
        self.x, self.y = x, y


class VScreen:
    """What events_extract.Ctx.near/win/find_hero read: .buffer and .cursor, on the map window."""
    def __init__(self, real, lay):
        self.real, self.lay = real, lay
        self.buffer = _MapBuf(real, lay)

    @property
    def cursor(self):
        r0, r1, c0, c1 = self.lay['map']
        c = self.real.cursor
        return _Cursor(c.x - c0, c.y - r0)

    @property
    def dirty(self):
        return self.real.dirty


def row_text(scr, r, c0, c1):
    b = scr.buffer[r]
    return ''.join(b[c].data for c in range(c0, c1 + 1)).rstrip()


class CCtx(se.Ctx):
    def __init__(self, cols, rows):
        super().__init__(cols, rows)
        self.screen, self.stream = crp.make(cols, rows)
        self.real = self.screen
        self.lay = None
        self.msg_prev = []

    def line(self, r):
        return ''.join(self.real.buffer[r][c].data for c in range(self.cols))

    def set_layout(self, lay):
        self.lay = lay
        self.screen = VScreen(self.real, lay)

    def find_hero(self):
        cur = self.screen.cursor
        r0, r1, c0, c1 = self.lay['map']
        if 1 <= cur.y <= 21 and 0 <= cur.x < 80 and self.screen.buffer[cur.y][cur.x].data == '@':
            self.hero = (cur.x, cur.y); return
        cands = [(x, y) for y in range(1, min(22, r1 - r0 + 1)) for x in range(80) if self.screen.buffer[y][x].data == '@']
        if not cands: return
        if len(cands) == 1 or not self.hero:
            self.hero = cands[0]; return
        hx, hy = self.hero
        self.hero = min(cands, key=lambda p: abs(p[0] - hx) + abs(p[1] - hy))

    def status_text(self):
        r0, r1, c0, c1 = self.lay['status']
        return [row_text(self.real, r, c0, c1) for r in range(r0, r1 + 1)]

    def msg_lines(self):
        r0, r1, c0, c1 = self.lay['msg']
        ls = [row_text(self.real, r, c0, c1) for r in range(r0, r1 + 1)]
        while ls and not ls[-1]:
            ls.pop()
        return ls

    def msg_overlay(self, ls):
        """A menu or text window drawn over the message window leaves box-drawing characters inside it;
        a message never contains one."""
        return any(ch in ln for ln in ls for ch in BOXCH)


def vertical_status(lines):
    """The right-hand status column ('Hitpoints    : 410 (486)', 'Time : 66554', ...) rewritten as the tty status
    text that sizeaudit_extract.ee_status reads.  Returns (stat_text, location_text)."""
    f = {}; rest = []
    for ln in lines:
        m = re.match(r'^\s*([A-Za-z][A-Za-z-]*)\s*:\s*(.*?)\s*$', ln)
        if m: f[m.group(1)] = m.group(2)
        elif ln.strip(): rest.append(ln.strip())
    out = []
    m = re.match(r'(\d+)\s*\((\d+)\)', f.get('Hitpoints', ''))
    if m: out.append('HP:%s(%s)' % m.groups())
    m = re.match(r'(\d+)\s*\((\d+)\)', f.get('Power', ''))
    if m: out.append('Pw:%s(%s)' % m.groups())
    if re.match(r'-?\d+', f.get('Armor-class', '')): out.append('AC:' + f['Armor-class'])
    if re.match(r'\d', f.get('Experience', '')): out.append('Xp:' + f['Experience'])
    if re.match(r'\d', f.get('Gold', '')): out.append('$:' + f['Gold'])
    if re.match(r'\d', f.get('Time', '')): out.append('T:' + f['Time'])
    return ' '.join(out + rest), f.get('Location', '')


def frame_lines(real, rows, cols):
    return [''.join(real.buffer[r][c].data for c in range(cols)) for r in range(rows)]


def new_messages(prev, cur):
    """Lines of cur that are new relative to prev (the message window scrolls and appends).
    Returns [(text, extends_last)], extends_last True if the line only grew the previous last line."""
    if prev == cur:
        return []
    out = []
    sm = difflib.SequenceMatcher(None, prev, cur, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ('insert', 'replace'):
            for k, j in enumerate(range(j1, j2)):
                ext = False
                if tag == 'replace' and (i2 - i1) == (j2 - j1):
                    old = prev[i1 + k]
                    ext = bool(old) and cur[j].startswith(old) and len(cur[j]) > len(old)
                out.append((cur[j], ext))
    return out


SPOT = set()      # record numbers at which to snapshot the message window (curses_spot.py)
SPOT_OUT = []


def process(path, outdir):
    info = infer_size(path)
    # size inference is a lower bound; CX_MARGIN=cols,rows widens the canvas (the retry for pieces whose layout was not found)
    mc, mr = (int(v) for v in os.environ.get('CX_MARGIN', '8,2').split(','))
    cols = max(80, info['cols'] + mc); rows = max(24, info['rows'] + mr)
    ctx = CCtx(cols, rows)
    base = os.path.basename(path)
    out = []
    pend = None
    first_T = last_T = None
    lvl_pending = None
    prev_near = []; prev_loc = None; prev_dlvl = None; prev_T = None
    nrec = 0
    since_status = 0
    pat = {k: 0 for k in se.PATTERNS}
    present = {k: False for k in se.PATTERNS}
    long_msgs = 0
    votes = []
    cur_lay = None
    lay_changes = 0
    nmsg = 0
    overlays = 0
    for ts, chunk in ee.records(path):
        nrec += 1
        ctx.stream.feed(chunk)
        dirty = ctx.real.dirty
        # layout: sample frames online and keep the majority geometry
        step = 20 if nrec <= 3000 else 120      # short pieces: sample often, and accept two agreeing frames
        if nrec % step == 0 and (cur_lay is None or nrec % 6000 == 0):
            d = cl.detect(frame_lines(ctx.real, rows, cols))
            if d:
                votes.append(d)
                votes = votes[-9:]
                need = 4 if nrec > 3000 else 2
                if len(votes) >= need:
                    c = cl.consensus(votes)
                    if c['votes'] >= need and (cur_lay is None or (c['msg'], c['map'], c['status'], c['inv']) != (cur_lay['msg'], cur_lay['map'], cur_lay['status'], cur_lay['inv'])):
                        if cur_lay is not None: lay_changes += 1
                        cur_lay = c; ctx.set_layout(c)
                        ctx.msg_prev = ctx.msg_lines()
        if dirty:
            text = '\n'.join(ctx.line(r) for r in dirty if r < rows)
            for k, s_ in se.PATTERNS.items():
                here = s_ in text
                if here and not present[k]:
                    pat[k] += 1; present[k] = True
                elif not here and (len(dirty) >= 8):
                    present[k] = False
        newmsgs = []
        if cur_lay is not None:
            s0, s1 = cur_lay['status'][0], cur_lay['status'][1]
            m0, m1 = cur_lay['msg'][0], cur_lay['msg'][1]
            if any(s0 <= r_ <= s1 for r_ in dirty):
                lines = ctx.status_text()
                if cur_lay.get('status_vertical'):
                    a_, b_ = vertical_status(lines)
                    se.ee_status(ctx, a_, b_)
                else:
                    s = ' '.join(lines)
                    se.ee_status(ctx, s, lines[-1] if lines else '')
            if any(m0 <= r_ <= m1 for r_ in dirty):
                cur = ctx.msg_lines()
                if ctx.msg_overlay(cur):
                    overlays += 1          # leave msg_prev alone: the window repaints when the overlay goes
                else:
                    newmsgs = new_messages(ctx.msg_prev, cur)
                    ctx.msg_prev = cur
        ctx.real.dirty.clear()
        if ctx.T is not None:
            if first_T is None: first_T = ctx.T
            last_T = ctx.T
        if cur_lay is None:
            continue
        key = (ctx.loc, ctx.dlvl)
        if prev_loc is not None and key != (prev_loc, prev_dlvl) and ctx.T is not None:
            rec = {'k': 'L', 't': ctx.T, 'from': [prev_loc, prev_dlvl], 'to': [ctx.loc, ctx.dlvl],
                   'before': prev_near, 'after': [], 'hallu': 'Hallu' in ctx.conds}
            out.append(rec); lvl_pending = rec
        if ctx.T is not None:
            if lvl_pending is not None and (ctx.T != lvl_pending['t'] or not lvl_pending['after']):
                if ctx.T - lvl_pending['t'] <= 4:
                    ctx.find_hero()
                    lvl_pending['after'].append([ctx.T] + [ctx.near(4)])
                if ctx.T - lvl_pending['t'] > 4 or len(lvl_pending['after']) >= 6:
                    lvl_pending = None
            if ctx.T != prev_T or since_status > 40:
                ctx.find_hero(); prev_near = ctx.near(1); prev_T = ctx.T
        prev_loc, prev_dlvl = ctx.loc, ctx.dlvl
        since_status += 1
        for txt, ext in newmsgs:
            txt = re.sub(r'\s*--More--\s*$', '', txt).strip()
            if not txt:
                continue
            if len(txt) > 80: long_msgs += 1
            if ext and pend is not None and txt.startswith(pend[0]):
                pend[1]['x'] = txt
                pend = (txt, pend[1])
                continue
            ctx.find_hero()
            rec = {'k': 'm', 't': ctx.T, 'x': txt, 'd': ctx.dlvl, 'loc': ctx.loc, 'xl': ctx.xl, 'hp': ctx.hp, 'mhp': ctx.mhp,
                   'ac': ctx.ac, 'hg': ctx.hunger, 'cd': ctx.conds, 'pw': ctx.pw, 'g': ctx.gold, 'hero': ctx.hero,
                   'nb': ctx.near(1)}
            if ee.MAPTAG.search(txt):
                rec['win'] = ctx.win(); rec['hx'] = ctx.hero
            out.append(rec); pend = (txt, rec); nmsg += 1
        if nrec in SPOT and cur_lay is not None:
            SPOT_OUT.append({'rec': nrec, 'T': ctx.T, 'win': ctx.msg_lines(), 'recent': [(r['t'], r['x']) for r in out if r.get('k') == 'm'][-8:]})
    hdr = {'k': 'H', 'file': base, 'first_T': first_T, 'last_T': last_T, 'records': nrec, 'bytes': os.path.getsize(path),
           'cols': cols, 'rows': rows, 'size': size_class(info), 'iface': 'curses', 'pat': pat, 'long_msgs': long_msgs,
           'layout': {k: cur_lay[k] for k in ('msg', 'map', 'status', 'inv', 'status_vertical')} if cur_lay else None,
           'layout_changes': lay_changes, 'n_msgs': nmsg, 'overlay_frames': overlays}
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, base + '.jsonl'), 'w') as fh:
        fh.write(json.dumps(hdr) + '\n')
        for r in out: fh.write(json.dumps(r, separators=(',', ':')) + '\n')
    return hdr


if __name__ == '__main__':
    outdir = sys.argv[1]
    for p in sys.argv[2:]:
        try:
            print(json.dumps(process(p, outdir)), flush=True)
        except Exception as e:
            import traceback
            print(json.dumps({'k': 'E', 'file': p, 'err': repr(e), 'tb': traceback.format_exc()[-400:]}), flush=True)
