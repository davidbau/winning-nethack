#!/usr/bin/env python3
"""Infer the getpos key sequence behind each farlook / travel cursor path (see farlook_keys_scan.py).

usage: farlook_keys_infer.py OUT.jsonl SCAN.jsonl [SCAN.jsonl ...]

For every episode (getpos prompt) the scan recorded the map at the prompt and the cursor cell after each ttyrec record
that moved it.  Here the gather lists of nethack-c/upstream/src/getpos.c are rebuilt from that map (m/M monsters, o/O
objects, d/D doors and doorways, x/X unexplored, a/A anything interesting, z/Z = a/A's list again) and sorted exactly
as gather_locs does (Chebyshev distance from the hero, then y, then x; index 0 is the hero's own square).  For each
cursor move the keys that could have produced it are the 8 plain moves (hjklyubn), the 8-cell moves (HJKLYUBN), '@',
the symbol searches (< > _ { ^ \\) and the list keys m M o O d D x X a A z Z, each list key advancing its own running
index whatever else happened in between.  A dynamic program over the whole path then picks the sequence with the
fewest key changes (mmmm beats kmlm), breaking ties toward plain hjkl moves.  A move that no single key explains
may be two keys in one ttyrec record: pairs are tried, and what is still unexplained is marked '?'.
"""
import base64, json, re, sys, zlib

# ---- cell classes -------------------------------------------------------------------------------------------------
WALLS = set('-|') | set(chr(c) for c in range(0x2500, 0x2580))
FLOOR = set('.·')
CORR = set('#░')
BROWN = set('4c')              # fg codes of brown / bright brown (doors)
OBJ = set(')[(%?/=!*"$+')
MON = set("@&';:") | set('abcdefghijklmnopqrstuvwxyzABCDEFGHJKLMNOPQRSTUVWXYZ')    # 'I' (remembered unseen) is not a monster glyph
SYMS = '<>_{^\\'               # symbol keys modelled: stairs, altar, fountain, trap, throne
COLNO, ROWNO = 80, 21


def decode(snap):
    chars, cols = json.loads(zlib.decompress(base64.b64decode(snap)))
    return chars, cols


def build_classes(chars, cols):
    """Return dict class -> set of (x, y); x = screen col + 1, y = screen row - 1 (map coordinates)."""
    mons = set(); objs = set(); doors = set(); inter = set(); unex = set()
    def ch(y, x):
        return chars[y][x] if 0 <= y < ROWNO and 0 <= x < 79 else ' '
    for y in range(ROWNO):
        for x in range(79):
            c = chars[y][x]
            if c == ' ':
                continue
            f = cols[y][x].lower()
            pos = (x + 1, y)
            brown = f in BROWN
            door = False
            if c == '+' and brown or c == '▒' or (c in WALLS and brown):
                door = True
            elif c in FLOOR:
                l, r, u, d = ch(y, x - 1), ch(y, x + 1), ch(y - 1, x), ch(y + 1, x)
                if (l in WALLS and r in WALLS) or (u in WALLS and d in WALLS):
                    door = True
            if door:
                doors.add(pos); inter.add(pos)
                continue
            if c in MON:
                mons.add(pos); inter.add(pos)
            elif c in OBJ and not (c == '+' and brown):
                objs.add(pos); inter.add(pos)
            elif c in WALLS or c in FLOOR or c in CORR:
                pass
            elif c in '}◆':                      # water, moat, lava
                pass
            elif c in 'I':
                inter.add(pos)                   # remembered unseen monster: not a monster glyph, but not terrain either
            else:
                inter.add(pos)                   # stairs, altars, fountains, traps, boulders, ...
    return {'m': mons, 'o': objs, 'd': doors, 'a': inter, 'z': inter, 'x': unex}


def sym_positions(chars):
    d = {s: [] for s in SYMS}
    for y in range(ROWNO):
        for x in range(79):
            c = chars[y][x]
            if c in d:
                d[c].append((y, x + 1))
    for s in d:
        d[s].sort()
    return d


# ---- key model ---------------------------------------------------------------------------------------------------------
DIR = {'h': (-1, 0), 'j': (0, 1), 'k': (0, -1), 'l': (1, 0), 'y': (-1, -1), 'u': (1, -1), 'b': (-1, 1), 'n': (1, 1)}
PLAIN = 'hjklyubn'
BIG = 'HJKLYUBN'
CLASSKEYS = [('m', 'M', 0), ('o', 'O', 1), ('d', 'D', 2), ('x', 'X', 3), ('a', 'A', 4), ('z', 'Z', 5)]
CLASSNAMES = ['m', 'o', 'd', 'x', 'a', 'z']
ORDER = list(PLAIN) + list(BIG) + ['@'] + [k for t in CLASSKEYS for k in t[:2]] + list(SYMS)


def sgn(v):
    return (v > 0) - (v < 0)


def truncate(cx, cy, dx, dy):
    """truncate_to_map of getpos.c; x in 1..79, y in 0..20."""
    if cx + dx < 1:
        dy -= sgn(dy) * (1 - (cx + dx)); dx = 1 - cx
    elif cx + dx > COLNO - 1:
        dy += sgn(dy) * ((COLNO - 1) - (cx + dx)); dx = (COLNO - 1) - cx
    if cy + dy < 0:
        dx -= sgn(dx) * (0 - (cy + dy)); dy = 0 - cy
    elif cy + dy > ROWNO - 1:
        dx += sgn(dx) * ((ROWNO - 1) - (cy + dy)); dy = (ROWNO - 1) - cy
    return cx + dx, cy + dy


class Model:
    def __init__(self, snap, hero):
        chars, cols = decode(snap)
        self.chars = chars
        self.hx, self.hy = hero
        cls = build_classes(chars, cols)
        lists = []
        for name in CLASSNAMES:
            s = set(cls[name]); s.add((self.hx, self.hy))
            lists.append(sorted(s, key=lambda p: (max(abs(p[0] - self.hx), abs(p[1] - self.hy)), p[1], p[0])))
        self.lists = lists
        self.syms = sym_positions(chars)

    def apply(self, st, key):
        """st = (x, y, idx tuple); returns the new state."""
        x, y, idx = st
        if key in DIR:
            dx, dy = DIR[key]; nx, ny = truncate(x, y, dx, dy); return (nx, ny, idx)
        if key in BIG:
            dx, dy = DIR[key.lower()]; nx, ny = truncate(x, y, 8 * dx, 8 * dy); return (nx, ny, idx)
        if key == '@':
            return (self.hx, self.hy, (0,) * 6)
        if key in SYMS:
            pos = self.syms[key]
            nxt = None
            for (py, px) in pos:                       # pass 0: past the cursor to the lower right
                if (py, px) > (y, x):
                    nxt = (px, py); break
            if nxt is None:
                for (py, px) in pos:                   # pass 1: upper left up to the cursor
                    if (py, px) <= (y, x):
                        nxt = (px, py); break
            return (nxt[0], nxt[1], idx) if nxt else (x, y, idx)
        for k1, k2, ci in CLASSKEYS:
            if key == k1 or key == k2:
                lst = self.lists[ci]; n = len(lst)
                i = (idx[ci] + 1) % n if key == k1 else (idx[ci] - 1) % n
                ni = idx[:ci] + (i,) + idx[ci + 1:]
                return (lst[i][0], lst[i][1], ni)
        raise KeyError(key)


def cost_add(cost, key, prev, hot_pref):
    """cost = (unexplained, merged, changes, nonplain); key changes are counted against the previous key."""
    u, m, c, n = cost
    if prev is not None and key != prev:
        c += 1
    if key not in PLAIN:
        n += 1 if hot_pref == 'plain' else -1
    return (u, m, c, n)


def infer_full(model, path, start, hot_pref='plain'):
    """path: list of (x, y) map cells after each move, starting from `start`.  Returns (keys, unexplained, merged,
    first_candidates); keys has one string per move (two letters for a merged pair, '?' for unexplained)."""
    init = (start[0], start[1], (0,) * 6)
    layers = []                      # layers[i] = {statekey: (cost, prevstatekey, keystr)}
    front = {((0,) * 6, None): ((0, 0, 0, 0), None, '', init)}
    first_cands = None
    for si, q in enumerate(path):
        new = {}
        for sk, (cost, _, _, st) in front.items():
            idx, last = sk
            for key in ORDER:
                ns = model.apply(st, key)
                if (ns[0], ns[1]) != q or (ns[0], ns[1]) == (st[0], st[1]):
                    continue
                nc = cost_add(cost, key, last, hot_pref)
                k = (ns[2], key)
                if k not in new or nc < new[k][0]:
                    new[k] = (nc, sk, key, ns)
        if si == 0:
            first_cands = sorted({v[2] for v in new.values()}, key=ORDER.index)
        if not new:
            for sk, (cost, _, _, st) in front.items():
                idx, last = sk
                for k1 in ORDER:
                    s1 = model.apply(st, k1)
                    for k2 in ORDER:
                        ns = model.apply(s1, k2)
                        if (ns[0], ns[1]) != q:
                            continue
                        nc = cost_add(cost_add(cost, k1, last, hot_pref), k2, k1, hot_pref)
                        nc = (nc[0], nc[1] + 1, nc[2], nc[3])
                        k = (ns[2], k2)
                        if k not in new or nc < new[k][0]:
                            new[k] = (nc, sk, k1 + k2, ns)
        if not new:
            for sk, (cost, _, _, st) in front.items():
                idx, last = sk
                nc = (cost[0] + 1, cost[1], cost[2] + 1, cost[3])
                k = (idx, '?')
                if k not in new or nc < new[k][0]:
                    new[k] = (nc, sk, '?', (q[0], q[1], idx))
        layers.append(new)
        front = new
    if not path:
        return [], 0, 0, first_cands
    cur = min(front, key=lambda k: front[k][0])
    cost = front[cur][0]
    keys = []
    for si in range(len(path) - 1, -1, -1):
        c, prev, ks, _ = layers[si][cur]
        keys.append(ks)
        cur = prev
    keys.reverse()
    return keys, cost[0], cost[1], first_cands


def trim_travel(path, start, hero):
    """A confirmed travel starts moving the hero before the status line (the 'tick' that ends the scan episode) is
    repainted, so the cursor follows the hero for one or more records.  Cut the tail that starts with a cursor cell
    next to the hero's start whose predecessor was not, and in which every later cell is one step from the one before."""
    def d(a, b):
        return max(abs(a[0] - b[0]), abs(a[1] - b[1]))
    pts = [start] + path
    for k in range(1, len(pts)):
        if 1 <= d(pts[k], hero) <= 1 and d(pts[k - 1], hero) >= 2:
            if all(d(pts[j], pts[j - 1]) <= 1 and d(pts[j], hero) <= j - k + 1 for j in range(k + 1, len(pts))):
                return path[:k - 1]
    return path


def episode_keys(ep, hot_pref='plain'):
    """Map-coordinate path of an episode and its inferred keys; None when the start cell is unknown."""
    hero = ep['hero']
    if hero is None:
        return None
    steps = ep['steps']
    st = steps[0]
    if st[0] < 0:                                                # travel with an unknown start (cursor was on the top line)
        return None
    start = (st[1] + 1, st[0] - 1)
    path = [(s[1] + 1, s[0] - 1) for s in steps[1:]]
    hx, hy = hero[1] + 1, hero[0] - 1
    if ep['kind'] == 'travel':
        path = trim_travel(path, start, (hx, hy))
    model = Model(ep['snap'], (hx, hy))
    keys, unexp, merged, first = infer_full(model, path, start, hot_pref)
    return {'keys': keys, 'unexplained': unexp, 'merged': merged, 'first_cands': first, 'start': start, 'hero': (hx, hy),
            'n': len(path)}


def main():
    out = sys.argv[1]
    lab = {}
    with open(out, 'w') as o:
        for f in sys.argv[2:]:
            for line in open(f):
                r = json.loads(line)
                for i, ep in enumerate(r['eps']):
                    if ep['kind'] not in ('farlook', 'travel') or ep['end'] not in ('select', 'esc', 'tick'):
                        continue
                    if 'Tip' in ep['top0'] or any('Tip:' in s[2] for s in ep['steps']):
                        continue                              # first-use tip popup: its text moves the cursor
                    a = episode_keys(ep, 'plain')
                    if a is None:
                        continue
                    b = episode_keys(ep, 'hot')
                    row = {'file': r['file'], 'i': i, 'kind': ep['kind'], 'end': ep['end'], 'T': ep['T'], 'D': ep.get('D'),
                           'a': a, 'b': {'keys': b['keys'], 'unexplained': b['unexplained'], 'merged': b['merged']}}
                    o.write(json.dumps(row, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    main()
