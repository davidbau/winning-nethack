#!/usr/bin/env python3
"""Native-size replay for the screen-based detectors (pet shoplifting, credit cloning, fountains, armor screens).

The old detectors (petshop_replay, credclone_replay, optional_replay, armor_screens) replay each ttyrec on an 80x24
pyte screen and read row 0 as the message line.  This module runs the same two extractors that built rawN
(sizeaudit_extract.process for tty pieces, curses_extract.process for curses pieces: native size, curses window layout,
curses_replay.RScreen) and lets a detector look at the screen at two points:

  on_chunk(ctx)         after every ttyrec chunk has been fed (before the extractor reads and clears the dirty rows)
  on_msg(ctx, txt)      at the moment the extractor creates a new message record (after find_hero), once per record

ctx.map_row(y) is the map row y (1..21) as 80 characters, ctx.map_cell(x, y) the pyte Char, ctx.dirty_rows() the dirty
screen rows; both work for tty and curses pieces (the curses map window is exposed with tty coordinates).
The extractor output itself goes to a scratch directory and is returned (header, records) so that the snapshots taken in
on_msg can be matched one to one with the 'm' records (the extractor may extend a record's text later).
Pieces are chosen by layout_class from the rawN manifest ('tty' -> sizeaudit_extract, 'curses' -> curses_extract).
"""
import bz2, json, os, re, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events_extract as ee
import sizeaudit_extract as se
import curses_extract as cx

CACHE = os.path.expanduser('~/nao/ttyrec-cache')
MAPW = 80


class _Wrap:
    def __init__(self, inner, ctx, hooks):
        self.inner, self.ctx, self.hooks = inner, ctx, hooks

    def feed(self, chunk):
        self.inner.feed(chunk)
        d = self.ctx.dirty_rows()
        self.ctx._hd |= d
        lc = self.ctx._lc
        for r in d: lc.pop(r, None)
        self.hooks.chunk = chunk
        if self.hooks.on_chunk:
            self.hooks.on_chunk(self.ctx)

    def __getattr__(self, k):
        return getattr(self.inner, k)

    def __setattr__(self, k, v):
        if k in ('inner', 'ctx', 'hooks'):
            object.__setattr__(self, k, v)
        else:
            setattr(self.inner, k, v)


class _Tag:
    """replaces events_extract.MAPTAG: the extractors call MAPTAG.search(txt) once per new message record, after
    find_hero, and then ctx.win() when it matches; we use the call as the on_msg hook and answer False"""
    def __init__(self, hooks):
        self.hooks = hooks

    def search(self, txt):
        if self.hooks.on_msg and self.hooks.ctx is not None:
            self.hooks.on_msg(self.hooks.ctx, txt)
        return None


class Hooks:
    chunk = b''
    on_chunk = None
    on_msg = None
    ctx = None


def _mixin(base, is_tty):
    class C(base):
        hooks = None

        def __init__(self, *a):
            super().__init__(*a)
            self._hd = set(); self._at = {}; self._at_valid = False; self._lc = {}
            self.stream = _Wrap(self.stream, self, C.hooks)
            C.hooks.ctx = self

        def line(self, r):
            """row r as text; the extractors rebuild it from the cells on every call, so cache it until the row is next dirty"""
            s = self._lc.get(r)
            if s is None:
                s = self._lc[r] = super().line(r)
            return s

        def dirty_rows(self):
            return set(self.screen.dirty if is_tty else self.real.dirty)

        def set_layout(self, lay):
            super().set_layout(lay)
            self._at_valid = False

        def find_hero(self):
            """The extractors' find_hero (scan the 80x21 map for '@', prefer the cursor cell, else the candidate nearest the
            last hero position), with the scan done only on map rows that changed since the last call.  Same result, about
            ten times faster on curses pieces, where the cursor is rarely on the hero."""
            cur = self.screen.cursor
            if is_tty:
                ymax = 22
                on_cursor = 2 <= cur.y <= 21 and cur.x < MAPW and self.screen.buffer[cur.y][cur.x].data == '@'
            else:
                r0, r1 = self.lay['map'][0], self.lay['map'][1]
                ymax = min(22, r1 - r0 + 1)
                on_cursor = 1 <= cur.y <= 21 and 0 <= cur.x < MAPW and self.screen.buffer[cur.y][cur.x].data == '@'
            if on_cursor:
                self.hero = (cur.x, cur.y); return
            if not self._at_valid:
                rows = range(1, ymax); self._at_valid = True
            else:
                rows = [y for y in self._hd if 1 <= y < ymax] if is_tty else [r - r0 for r in self._hd if 1 <= r - r0 < ymax]
            for y in rows:
                buf = self.screen.buffer[y]
                self._at[y] = [x for x in range(MAPW) if buf[x].data == '@']
            self._hd = set()
            cands = [(x, y) for y in range(1, ymax) for x in self._at.get(y, ())]
            if not cands: return
            if len(cands) == 1 or not self.hero:
                self.hero = cands[0]; return
            hx, hy = self.hero
            self.hero = min(cands, key=lambda p: abs(p[0] - hx) + abs(p[1] - hy))

        def refresh_status(self):
            """the status update the extractor does right after the feed, done early so an on_chunk hook sees this chunk's T, Dlvl, XL"""
            dirty = self.dirty_rows()
            if is_tty:
                if self.srow is None:
                    if self.find_status(dirty): self.status()
                elif any(self.srow - 2 <= r_ <= self.srow for r_ in dirty):
                    self.status()
            elif self.lay is not None:
                s0, s1 = self.lay['status'][0], self.lay['status'][1]
                if any(s0 <= r_ <= s1 for r_ in dirty):
                    lines = self.status_text()
                    if self.lay.get('status_vertical'):
                        a_, b_ = cx.vertical_status(lines); se.ee_status(self, a_, b_)
                    else:
                        se.ee_status(self, ' '.join(lines), lines[-1] if lines else '')

        def map_dirty_rows(self):
            """dirty rows in map coordinates (tty row = map row; curses: real row minus the map window's top row)"""
            d = self.dirty_rows()
            if is_tty:
                return {y for y in d if 1 <= y <= 21}
            if self.lay is None:   # curses layout not voted yet: no map window to read
                return set()
            r0 = self.lay['map'][0]
            return {r - r0 for r in d if 1 <= r - r0 <= 21}

        def map_cell(self, x, y):
            return self.screen.buffer[y][x]

        def map_row(self, y):
            return ''.join(self.screen.buffer[y][x].data for x in range(MAPW))
    return C


def open_piece(piece_id):
    for suffix in ('', '.bz2'):
        p = os.path.join(CACHE, piece_id + suffix)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(piece_id)


def run(piece_id, layout_class, hooks):
    """Replay one piece.  Returns (header, records) of the extractor output (records as in rawN before message splitting)."""
    path = open_piece(piece_id)
    tmp = tempfile.mkdtemp(prefix='v2rep')
    saved = (ee.MAPTAG, se.Ctx, cx.CCtx)
    try:
        ee.MAPTAG = _Tag(hooks)
        if layout_class == 'curses':
            C = _mixin(saved[2], False); C.hooks = hooks; cx.CCtx = C
            cx.process(path, tmp)
        else:
            C = _mixin(saved[1], True); C.hooks = hooks; se.Ctx = C
            se.process(path, tmp)
    finally:
        ee.MAPTAG, se.Ctx, cx.CCtx = saved
    base = os.path.basename(path)
    out = os.path.join(tmp, base + '.jsonl')
    recs = [json.loads(l) for l in open(out)]
    os.remove(out); os.rmdir(tmp)
    return recs[0], recs[1:]


SPLIT = re.compile(r'\s{2,}')
MORE = re.compile(r'\s*--More--\s*')


def split_messages(x):
    """the rx2_messages rule: split on runs of two or more spaces"""
    parts = [p for p in SPLIT.split(MORE.sub('  ', x)) if p.strip()]
    return parts or [x]


def expected_records(piece_id):
    """number of 'm' records of the rawN file for this piece (a replay that reproduces rawN gives the same count)"""
    d = os.path.expanduser(os.environ.get('RAWN', '~/nao/events/rawN'))
    return sum(1 for l in open(os.path.join(d, piece_id + '.jsonl')) if l[:12] in ('{"k":"m","t"', '{"k": "m", "t'))
