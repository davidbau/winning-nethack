#!/usr/bin/env python3
"""Find the window rectangles of a curses-interface NetHack frame (NetHack 5.0 win/curses).

The curses port lays out its windows from the terminal size and a few options
(windowborders, align_message, align_status, statuslines, perm_invent): message
window on top, map in the middle (at most 80 columns by 21 rows), status at the bottom,
and with perm_invent an inventory panel to the right.  With borders every window is a box
drawn with ACS line characters, which pyte turns into the box-drawing characters used here.

detect(lines) takes the screen as a list of strings and returns a dict
  {'border': bool, 'msg': Rect, 'map': Rect, 'status': Rect, 'inv': Rect|None, 'status_vertical': bool}
where a Rect is (row0, row1, col0, col1) of the INTERIOR, ends inclusive.  None if not recognised.
consensus(frames) votes over many frames of one piece, because a frame caught mid-redraw has
broken borders.
"""
import collections, re

TL, TR, BL, BR, HZ, VT = '┌', '┐', '└', '┘', '─', '│'


def _left_windows(lines):
    """Windows stacked in column 0: [(top_row, bottom_row)], from corner characters in column 0."""
    out = []; top = None
    for r, ln in enumerate(lines):
        c = ln[0] if ln else ' '
        if c == TL:
            top = r
        elif c == BL and top is not None:
            out.append((top, r)); top = None
    return out


def _right_edge(lines, top):
    """Column of the '┐' that closes the window whose top-left corner is at (top, 0)."""
    ln = lines[top]
    c = 1
    while c < len(ln) and ln[c] != TR:
        c += 1
    return c if c < len(ln) else None


def _bottom_edge(lines, bottom):
    ln = lines[bottom]
    c = 1
    while c < len(ln) and ln[c] != BR:
        c += 1
    return c if c < len(ln) else None


def _common_right(lines, wins):
    """The left windows share one width; a frame caught mid-redraw breaks some borders, so vote."""
    cands = []
    for t, b in wins[:3]:
        for c in (_right_edge(lines, t), _bottom_edge(lines, b)):
            if c is not None and c >= 20:
                cands.append(c)
    if not cands:
        return None
    return collections.Counter(cands).most_common(1)[0][0]


def _boxes_on_row(lines, r, c_from):
    """[(left_col, right_col)] of the boxes whose top edge is on row r, from column c_from on."""
    ln = lines[r]; out = []; j = c_from
    while j < len(ln):
        if ln[j] == TL:
            k = j + 1
            while k < len(ln) and ln[k] not in (TR, TL):
                k += 1
            if k < len(ln) and ln[k] == TR:
                out.append((j, k)); j = k
        j += 1
    return out


def _bottom_of(lines, row, col):
    for r in range(row + 1, len(lines)):
        if len(lines[r]) > col and lines[r][col] == BL:
            return r
    return None


def detect_vertical(lines):
    """Status as a boxed column on the right (statuslines off, vertical 'Hitpoints : ...' list): message window
    and map stacked in column 0, then an optional inventory panel, then the status column, all starting on row 0."""
    lw = _left_windows(lines)
    if len(lw) != 2:
        return None
    (mt, mb), (pt, pb) = lw
    c1 = _common_right(lines, lw)
    if c1 is None:
        return None
    boxes = _boxes_on_row(lines, mt, c1 + 1)
    if not boxes:
        return None
    wins = []
    for j, k in boxes:
        b = _bottom_of(lines, mt, j)
        if b is None:
            return None
        wins.append((mt + 1, b - 1, j + 1, k - 1))
    stt = wins[-1]
    if not any('Hitpoints' in lines[r][stt[2]:stt[3] + 1] or 'Time' in lines[r][stt[2]:stt[3] + 1] for r in range(stt[0], stt[1] + 1)):
        return None
    inv = wins[0] if len(wins) > 1 else None
    return {'border': True, 'msg': (mt + 1, mb - 1, 1, c1 - 1), 'map': (pt + 1, pb - 1, 1, c1 - 1), 'status': stt, 'inv': inv,
            'status_vertical': True}


_TITLE = re.compile(r'^\[.+\]\s+St:\d')
_STATROW = re.compile(r'(Dlvl:|HP:|T:\d|\$:|Xp:|AC:)')


def detect_borderless(lines):
    """windowborders off: no boxes at all.  The status is two or three text lines that start with the
    '[Name the Title   St:..' row; the map is the 21 rows (ROWNO) next to it, the message window the rest,
    on the far side of the map; a perm_invent panel, if any, starts at column 80 or later.
    Handles message-top/status-bottom and status-top/message-bottom."""
    s = next((r for r, ln in enumerate(lines) if _TITLE.match(ln)), None)
    if s is None:
        return None
    e = s
    while e + 1 < len(lines) and e - s < 2 and _STATROW.search(lines[e + 1][:80]):
        e += 1
    if e == s:
        return None
    n = len(lines)
    if s > n // 3:
        mp = (s - 21, s - 1); msg = (0, s - 22)
        if s - 21 < 1:
            return None
    else:
        mp = (e + 1, e + 21); msg = (e + 22, n - 1)
    inv = None
    if any(len(ln) > 81 and ln[80:].strip() for ln in lines[:n]):
        inv = (0, n - 1, 80, len(lines[0]) - 1)
    return {'border': False, 'msg': (msg[0], msg[1], 0, 79), 'map': (mp[0], mp[1], 0, 79), 'status': (s, e, 0, 79), 'inv': inv,
            'status_vertical': False}


def detect(lines):
    lw = _left_windows(lines)
    if len(lw) == 2:
        return detect_vertical(lines)
    if len(lw) == 0:
        return detect_borderless(lines)
    if len(lw) < 3:
        return None
    # the three windows stacked in column 0: message, map, status (by the first three)
    c1 = _common_right(lines, lw)
    if c1 is None:
        return None
    # roles by content: the status window is the one holding 'HP:' or 'Dlvl:' (it can be first or last);
    # of the other two the taller is the map.  Default order when no window shows a status.
    w3 = lw[:3]

    def has_status(w):
        return any(('HP:' in lines[r] or 'Dlvl:' in lines[r]) for r in range(w[0] + 1, w[1]))
    sidx = [i for i, w in enumerate(w3) if has_status(w)]
    si = sidx[0] if len(sidx) == 1 else 2
    rest = [w for i, w in enumerate(w3) if i != si]
    if si == 2:
        (mt, mb), (pt, pb) = rest
    else:
        (a, b) = rest
        (mt, mb), (pt, pb) = (a, b) if (b[1] - b[0]) >= (a[1] - a[0]) else (b, a)
    st, sb = w3[si]
    msg = (mt + 1, mb - 1, 1, c1 - 1)
    mp = (pt + 1, pb - 1, 1, c1 - 1)
    stt = (st + 1, sb - 1, 1, c1 - 1)
    inv = None
    row0 = lines[min(w[0] for w in w3)]
    mt = min(w[0] for w in w3)
    j = c1 + 1
    while j < len(row0) and row0[j] != TL:
        j += 1
    if j < len(row0):
        k = j + 1
        while k < len(row0) and row0[k] != TR:
            k += 1
        if k < len(row0):
            # bottom of the panel: first '└' in column j below the top
            b = None
            for r in range(mt + 1, len(lines)):
                if len(lines[r]) > j and lines[r][j] == BL:
                    b = r; break
            if b is not None:
                inv = (mt + 1, b - 1, j + 1, k - 1)
    return {'border': True, 'msg': msg, 'map': mp, 'status': stt, 'inv': inv, 'status_vertical': False}


def consensus(frames):
    """Majority geometry over a list of detect() results (None entries ignored)."""
    keys = []
    for f in frames:
        if f:
            keys.append((f['msg'], f['map'], f['status'], f['inv']))
    if not keys:
        return None
    best, n = collections.Counter(keys).most_common(1)[0]
    d = {'border': True, 'msg': best[0], 'map': best[1], 'status': best[2], 'inv': best[3], 'status_vertical': any(f and f.get('status_vertical') for f in frames),
         'votes': n, 'frames': len(frames)}
    return d
