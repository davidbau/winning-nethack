#!/usr/bin/env python3
"""Draw room walls in a scene with line-drawing characters, as DECgraphics does.

Games recorded without DECgraphics show walls as '-' and '|'.  This rewrites each unstyled '-' or '|' that is part of a
wall into one of the box characters, choosing the glyph from the neighbours (corners, tees, crossings).  It leaves the
message line and the status lines alone, and anything next to a letter or digit ("--More--", "a - a dagger").  Doors,
items and other colored glyphs are styled spans, so they are never touched. Keep existing DEC/IBM walls exactly as
recorded. For ASCII rule changes, regenerate from the original frames, not a previous conversion.

    python3 tools/scene_dec.py brief/scenes/pet-buc.html ...      (rewrites in place)
    scene_build.py calls dec_walls(html) before it writes a scene.
"""
import re, sys

FRAME = re.compile(r'(<pre class="frame[^"]*">)(.*?)(</pre>)', re.S)
TOK = re.compile(r'(<span[^>]*>)|(</span>)|(&[a-z]+;|&#\d+;)|(.)', re.S)
GLYPH = {  # (north, south, east, west)
    (0, 0, 1, 1): '─', (0, 0, 1, 0): '─', (0, 0, 0, 1): '─', (1, 1, 0, 0): '│', (1, 0, 0, 0): '│', (0, 1, 0, 0): '│',
    (0, 1, 1, 0): '┌', (0, 1, 0, 1): '┐', (1, 0, 1, 0): '└', (1, 0, 0, 1): '┘',
    (1, 1, 1, 0): '├', (1, 1, 0, 1): '┤', (0, 1, 1, 1): '┬', (1, 0, 1, 1): '┴', (1, 1, 1, 1): '┼',
}


def parse_row(row):
    cells, depth = [], 0
    for m in TOK.finditer(row):
        if m[1]: depth += 1
        elif m[2]: depth -= 1
        else:
            ch = m[3] or m[4]
            cells.append([depth > 0, html_char(ch), ch])
    return cells


def html_char(s):
    return {'&gt;': '>', '&lt;': '<', '&amp;': '&'}.get(s, s)


def rebuild(row, cells):
    out, i, depth = [], 0, 0
    for m in TOK.finditer(row):
        if m[1] or m[2]:
            depth += 1 if m[1] else -1
            out.append(m[0])
        else:
            out.append(cells[i][2]); i += 1
    return ''.join(out)


BOX = frozenset(GLYPH.values())


def dec_frame(body):
    rows = body.split('\n')
    # A native corner can lead into unexplored space or behind an object.
    # Guessing from the visible neighbours would erase that information.
    if not BOX.isdisjoint(''.join(rows[1:-2])):
        return body
    grid = [parse_row(r) for r in rows]
    last = len(rows) - 1
    def at(y, x):
        return grid[y][x] if 0 <= y < len(grid) and 0 <= x < len(grid[y]) else None
    def plain(y, x, chars):
        c = at(y, x)
        return c is not None and not c[0] and c[1] in chars
    def door(y, x):
        c = at(y, x)
        return c is not None and c[0] and c[1] in '+|-'
    def doorway(y, x):
        """A gap in a wall run: floor, or whatever stands in it (the hero, a monster, an item)."""
        c = at(y, x)
        return c is not None and (c[1] == '.' or (c[1] != ' ' and c[1] not in '-|' and not c[1].isspace()))
    def word(y, x):
        c = at(y, x)
        return c is not None and not c[0] and (c[1].isalnum() or c[1] in ':,;\'"')
    wall = {}
    for y in range(1, max(1, last - 1)):
        for x, c in enumerate(grid[y]):
            if not c[0] and c[1] in '-|' and not word(y, x - 1) and not word(y, x + 1):
                wall[(y, x)] = c[1]
    def side(y, x, dx):
        """Is there a horizontal wall piece (or a door in one) next to (y,x) on that side?"""
        return wall.get((y, x + dx)) == '-' or door(y, x + dx)
    def step(y, x, ny, nx):
        return any(side(y, x, a) and not side(y, x, -a) and side(ny, nx, -a) and not side(ny, nx, a) for a in (1, -1))
    def joined(y, x, dy, dx, ch):
        """Does the cell at (y,x) join the wall piece at the neighbour (y+dy, x+dx)?"""
        ny, nx = y + dy, x + dx
        w = wall.get((ny, nx))
        if dx:      # to the side: a horizontal wall, or (for a dash) a door or doorway in one
            if w == '-': return True
            if ch == '|': return False
            if door(ny, nx): return True
            return doorway(ny, nx) and (wall.get((ny, nx + dx)) == '-' or door(ny, nx + dx))
        if w == '|': return True
        if ch == '-':
            # a dash joins vertically to another dash only at a diagonal step of the wall (an octagon's corner): it has a
            # horizontal neighbour on one side and the dash above or below has one on the other side only
            if w == '-' and step(y, x, ny, nx): return True
            return doorway(ny, nx) and (wall.get((ny + dy, nx)) == '|' or door(ny + dy, nx))
        if door(ny, nx): return True
        if w == '-' and (wall.get((ny, nx - 1)) == '-' or wall.get((ny, nx + 1)) == '-'): return True   # a bar under or over a wall run
        return doorway(ny, nx) and (wall.get((ny + dy, nx)) == '|' or door(ny + dy, nx))
    changed = False
    for (y, x), ch in wall.items():
        n, s, e, w = (joined(y, x, -1, 0, ch), joined(y, x, 1, 0, ch), joined(y, x, 0, 1, ch), joined(y, x, 0, -1, ch))
        if ch == '-':
            if (e or w) is False and not (n or s): continue
            if not (e or w): continue          # a lone dash is not a wall
        else:
            if not (n or s): continue
        # a dash joins sideways only to horizontal pieces and corners; a bar vertically only to vertical pieces
        g = GLYPH.get((int(n), int(s), int(e), int(w)))
        if g is None: continue
        if ch == '-' and not (e or w): continue
        grid[y][x][2] = g
        changed = True
    if not changed: return body
    return '\n'.join(rebuild(r, g) for r, g in zip(rows, grid))


def dec_walls(h):
    return FRAME.sub(lambda m: m[1] + dec_frame(m[2]) + m[3], h)


if __name__ == '__main__':
    for p in sys.argv[1:]:
        s = open(p).read()
        t = dec_walls(s)
        if t != s: open(p, 'w').write(t)
        print(p, 'rewritten' if t != s else 'unchanged')
