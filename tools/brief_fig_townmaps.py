#!/usr/bin/env python3
"""Build brief/interactive/town-maps.html: tty-style views of the seven Minetown maps
and three Mines' End maps, one button per map.

Reads NetHack's own level files (dat/minetn-N.lua) through
tools/town_lua.lua (needs `lua`), draws walls with DEC line-drawing characters,
and adds the monsters you meet on arrival (priest, shopkeepers, watch, gnomes and so on) on
squares that are not altars, fountains, doors or stairs. Monster squares that the level
files leave random are chosen with a fixed seed.

usage: python3 tools/brief_fig_townmaps.py [path/to/nethack-c/upstream/dat]
"""
import json, os, random, subprocess, sys, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
nethack_root = os.environ.get('NETHACK_ROOT') or os.path.abspath(os.path.join(
    os.path.dirname(__file__), '../../teleport/maud/nethack-c/upstream'))
DAT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(nethack_root, 'dat')
OUT = os.path.join(ROOT, 'brief/interactive/town-maps.html')

GRAY, BROWN, WHITE, RED, CYAN, BLUE, GREEN, YELLOW, MAG, BBLUE = (
    '#9a9ab5', '#c89a4f', '#ffffff', '#e0554f', '#4fc0c0', '#86a6ff', '#4fb85a', '#f2e04a', '#c46fd8', '#5c5cff')

MON = {  # id: (glyph, color, bold)
    'watchman': ('@', GREEN, 0), 'watch captain': ('@', GREEN, 1), 'gnome': ('G', BROWN, 0),
    'gnome lord': ('G', BLUE, 0), 'gnomish wizard': ('G', BBLUE, 1), 'gnome king': ('G', MAG, 0),
    'dwarf': ('h', RED, 0), 'hobbit': ('h', GREEN, 0), 'goblin': ('o', GRAY, 0), 'kobold': ('k', RED, 0),
    'dog': ('d', WHITE, 0), 'monkey': ('Y', GRAY, 0), 'orc-captain': ('o', MAG, 0), 'Uruk-hai': ('o', BBLUE, 0),
    'Mordor orc': ('o', BLUE, 0), 'orc shaman': ('o', BBLUE, 1), 'hill orc': ('o', YELLOW, 0),
    'soldier': ('@', GRAY, 0), 'sergeant': ('@', RED, 0), 'lieutenant': ('@', GREEN, 0), 'stone giant': ('H', GRAY, 0),
    'giant eel': (';', CYAN, 0), 'Croesus': ('@', MAG, 1), 'D': ('D', RED, 1),
    'G': ('G', BROWN, 0), 'h': ('h', RED, 0), 'n': ('n', BLUE, 0), 'o': ('o', YELLOW, 0), 'k': ('k', RED, 0),
}
SHOP_ITEMS = {'general store': '[)(%?!=+/', 'tool shop': '(', 'candle shop': '(', 'food shop': '%',
              'book shop': '+', 'shop': '[)(%?!=+/', 'second-hand bookstore': '+?'}
ITEM_COLOR = {'[': CYAN, ')': CYAN, '(': BROWN, '%': BROWN, '?': WHITE, '!': MAG, '=': YELLOW, '+': MAG, '/': CYAN}

DEC = {  # (north, south, east, west) -> glyph
    (0, 0, 1, 1): '─', (1, 1, 0, 0): '│', (0, 1, 1, 0): '┌', (0, 1, 0, 1): '┐', (1, 0, 1, 0): '└',
    (1, 0, 0, 1): '┘', (1, 1, 1, 0): '├', (1, 1, 0, 1): '┤', (0, 1, 1, 1): '┬', (1, 0, 1, 1): '┴',
    (1, 1, 1, 1): '┼', (0, 0, 1, 0): '─', (0, 0, 0, 1): '─', (1, 0, 0, 0): '│', (0, 1, 0, 0): '│',
}

def lua(path):
    return json.loads(subprocess.check_output(['lua', os.path.join(ROOT, 'tools/town_lua.lua'), path]))

class Grid:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.c = [[None] * w for _ in range(h)]       # (glyph, color, bold, kind)
    def put(self, x, y, g, col=GRAY, bold=0, kind='x'):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.c[y][x] = (g, col, bold, kind)
    def kind(self, x, y):
        return self.c[y][x][3] if 0 <= x < self.w and 0 <= y < self.h and self.c[y][x] else None
    def free(self, x, y):
        return self.kind(x, y) == 'floor'

def build_map(L, w, h, ox=0, oy=0):
    """Place a des.map block into a grid; returns Grid."""
    rows = L['map'].split('\n')
    rows = [r for r in rows if r != ''] if rows and rows[-1] == '' else rows
    g = Grid(max(len(r) for r in rows) + ox, len(rows) + oy)
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            X, Y = x + ox, y + oy
            if ch in '-|S':
                g.put(X, Y, '#', GRAY, 0, 'wall')
            elif ch == '.':
                g.put(X, Y, '·', GRAY, 0, 'floor')
            elif ch == '+':
                g.put(X, Y, '+', BROWN, 0, 'door')
            elif ch == 'F':
                g.put(X, Y, '#', CYAN, 0, 'bars')
            elif ch == 'T':
                g.put(X, Y, '#', GREEN, 0, 'tree')
            elif ch == '#':
                g.put(X, Y, '#', GRAY, 0, 'corr')
            elif ch == '\\':
                g.put(X, Y, '\\', YELLOW, 1, 'throne')
            elif ch == '{':
                g.put(X, Y, '{', BLUE, 1, 'fountain')
            elif ch == '}':
                g.put(X, Y, '}', BLUE, 0, 'water')
    return g

def wallify(g):
    for y in range(g.h):
        for x in range(g.w):
            if g.kind(x, y) != 'wall':
                continue
            def w(a, b):
                return 1 if g.kind(a, b) in ('wall', 'door', 'bars') else 0
            n, s, e, wst = w(x, y - 1), w(x, y + 1), w(x + 1, y), w(x - 1, y)
            # a door joins the wall run it sits in: treat doors as wall only along their own line
            glyph = DEC.get((n, s, e, wst), '─')
            g.c[y][x] = (glyph, GRAY, 0, 'wall')

def render(g, pad_w, pad_h):
    lines = []
    for y in range(pad_h):
        out = []
        for x in range(pad_w):
            cell = g.c[y][x] if y < g.h and x < g.w else None
            if not cell:
                out.append(' ')
                continue
            glyph, col, bold, _ = cell
            t = html.escape(glyph)
            style = 'color:%s%s' % (col, ';font-weight:700' if bold else '')
            out.append('<span style="%s">%s</span>' % (style, t) if col != GRAY or bold else t)
        lines.append(''.join(out))
    return '\n'.join(lines)

def add_monster(g, name, x, y):
    glyph, col, bold = MON.get(name, ('?', GRAY, 0))
    g.put(x, y, glyph, col, bold, 'mon')

def drop_far_walls(g):
    """Cave edge: keep only wall cells that touch floor, doors or fountains."""
    near = ('floor', 'door', 'fountain', 'altar')
    gone = [(x, y) for y in range(g.h) for x in range(g.w) if g.kind(x, y) == 'wall' and not any(
        g.kind(x + dx, y + dy) in near for dx in (-1, 0, 1) for dy in (-1, 0, 1))]
    for x, y in gone:
        g.c[y][x] = None

def town_from_map(n, L, rnd):
    g = build_map(L, 0, 0)
    for f in L['features']:
        g.put(f['x'], f['y'], '{', BLUE, 1, 'fountain')
    for a in L['altars']:
        g.put(a['x'], a['y'], '_', GRAY, 1, 'altar')
    drop_far_walls(g)
    wallify(g)
    shops, temple = [], None
    for r in L['regions']:
        if r['type'] == 'temple':
            temple = r
        elif 'shop' in r['type']:
            shops.append(r)
    inside = set()
    for r in shops + ([temple] if temple else []):
        for yy in range(r['y1'], r['y2'] + 1):
            for xx in range(r['x1'], r['x2'] + 1):
                inside.add((xx, yy))
    # shop stock, and the shopkeeper just inside the door
    doors = {(d['x'], d['y']) for d in L['doors']}
    for r in shops:
        items = SHOP_ITEMS.get(r['type'], '[)(%?!')
        keeper = None
        for yy in range(r['y1'], r['y2'] + 1):
            for xx in range(r['x1'], r['x2'] + 1):
                if keeper is None:
                    for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                        if (xx + dx, yy + dy) in doors:
                            keeper = (xx, yy)
        if keeper:
            add_monster(g, 'priest', 0, 0) if False else g.put(keeper[0], keeper[1], '@', WHITE, 1, 'mon')
        for yy in range(r['y1'], r['y2'] + 1):
            for xx in range(r['x1'], r['x2'] + 1):
                if (xx, yy) != keeper and g.kind(xx, yy) == 'floor':
                    it = items[(xx * 7 + yy * 3) % len(items)]
                    g.put(xx, yy, it, ITEM_COLOR.get(it, GRAY), 0, 'item')
    if temple and L['altars']:
        a = L['altars'][0]
        for dx, dy in ((0, 1), (0, -1), (-1, 0), (1, 0)):
            if g.free(a['x'] + dx, a['y'] + dy):
                g.put(a['x'] + dx, a['y'] + dy, '@', WHITE, 1, 'mon')
                break
    return g, inside

def town_from_rooms(n, L, rnd):
    top = L['rooms'][0]
    W, H = top['w'] + 2, top['h'] + 2
    g = Grid(W, H)
    for y in range(H):
        for x in range(W):
            edge = x in (0, W - 1) or y in (0, H - 1)
            g.put(x, y, '#' if edge else '·', GRAY, 0, 'wall' if edge else 'floor')
    def inner(room, ox, oy):  # interior origin of room in grid
        return ox, oy
    inside = set()
    def place(room, ox, oy, depth):
        # ox, oy: interior origin of this room
        for f in room['features']:
            g.put(ox + f['x'], oy + f['y'], '{', BLUE, 1, 'fountain')
        for a in room['altars']:
            g.put(ox + a['x'], oy + a['y'], '_', GRAY, 1, 'altar')
        for sub in room['rooms']:
            sx, sy = ox + sub['x'], oy + sub['y']
            for yy in range(sy - 1, sy + sub['h'] + 1):
                for xx in range(sx - 1, sx + sub['w'] + 1):
                    edge = xx in (sx - 1, sx + sub['w']) or yy in (sy - 1, sy + sub['h'])
                    g.put(xx, yy, '#' if edge else '·', GRAY, 0, 'wall' if edge else 'floor')
                    if not edge:
                        inside.add((xx, yy))
            place(sub, sx, sy, depth + 1)
            for d in sub['doors']:
                wall = d.get('wall'); pos = d.get('pos')
                span = sub['w'] if wall in ('north', 'south') else sub['h']
                k = pos if pos is not None else span // 2
                if wall == 'south':   dx, dy, ix, iy = sx + k, sy + sub['h'], sx + k, sy + sub['h'] - 1
                elif wall == 'north': dx, dy, ix, iy = sx + k, sy - 1, sx + k, sy
                elif wall == 'west':  dx, dy, ix, iy = sx - 1, sy + k, sx, sy + k
                else:                 dx, dy, ix, iy = sx + sub['w'], sy + k, sx + sub['w'] - 1, sy + k
                g.put(dx, dy, '+', BROWN, 0, 'door')
                sub.setdefault('_door_in', (ix, iy))
    place(top, 1, 1, 0)
    wallify(g)
    def walk(room, ox, oy):
        for sub in room['rooms']:
            sx, sy = ox + sub['x'], oy + sub['y']
            t = sub['type']
            if 'shop' in t or t == 'shop':
                items = SHOP_ITEMS.get(t, '[)(%?!')
                keep = sub.get('_door_in')
                if keep:
                    g.put(keep[0], keep[1], '@', WHITE, 1, 'mon')
                for yy in range(sy, sy + sub['h']):
                    for xx in range(sx, sx + sub['w']):
                        if (xx, yy) != keep:
                            it = items[(xx * 7 + yy * 3) % len(items)]
                            g.put(xx, yy, it, ITEM_COLOR.get(it, GRAY), 0, 'item')
            if t == 'temple' and sub['altars']:
                a = sub['altars'][0]
                ax, ay = sx + a['x'], sy + a['y']
                for dx, dy in ((0, 1), (0, -1), (-1, 0), (1, 0)):
                    if g.free(ax + dx, ay + dy):
                        g.put(ax + dx, ay + dy, '@', WHITE, 1, 'mon')
                        break
            walk(sub, sx, sy)
    walk(top, 1, 1)
    return g, inside

def scatter(g, names, rnd, inside, avoid=()):
    cells = [(x, y) for y in range(g.h) for x in range(g.w)
             if g.free(x, y) and (x, y) not in inside and (x, y) not in avoid]
    rnd.shuffle(cells)
    # keep clear of fountains and altars
    fixed = {(x, y) for y in range(g.h) for x in range(g.w) if g.kind(x, y) in ('fountain', 'altar')}
    def near(c):
        return any(abs(c[0] - f[0]) <= 0 and abs(c[1] - f[1]) <= 0 for f in fixed)
    for nm in names:
        for c in cells:
            if not near(c) and g.free(*c):
                add_monster(g, nm, *c)
                break

def arrival_mix(L):
    names = []
    for m in L['monsters']:
        if m.get('id'):
            names.append(m['id'])
    return names

TOWNS = [('Orcish Town', 1), ('Town Square', 2), ('Alley Town', 3), ('College Town', 4),
         ('Grotto Town', 5), ('Bustling Town', 6), ('Bazaar Town', 7)]
ENDS = [('Mimic of the Mines', 1), ('Gnome King’s wine cellar', 2), ('Catacombs', 3)]

def collect_names(L):
    names = list(arrival_mix(L))
    def rec(r):
        for m in r.get('monsters', []):
            if m.get('id'):
                names.append(m['id'])
        for s in r.get('rooms', []):
            rec(s)
    for r in L.get('rooms', []):
        rec(r)
    return names

def make_towns():
    out = []
    for title, n in TOWNS:
        L = lua(f'{DAT}/minetn-{n}.lua')
        rnd = random.Random(1000 + n)
        g, inside = (town_from_map if 'map' in L else town_from_rooms)(n, L, rnd)
        names = collect_names(L)
        if n == 1:
            names = ['orc-captain'] * 3 + ['Uruk-hai'] * 5 + ['Mordor orc'] * 3 + ['orc shaman'] * 3 + ['goblin'] * 2 + ['hill orc'] * 3
        names = [m for m in names if m in MON]
        scatter(g, names, rnd, inside)
        out.append((title, g))
    return out

def make_ends():
    """Finished Mines' End levels, including terrain carved after des.map.

    data/mines-end.txt: NetHack 5.0 C harness, NETHACK_SEED 24, 31, 32
    respectively. Human lawful Valkyrie, #wizlevelport to minend via the
    menu, mapdump phase mklev. Terrain from levl.typ, floor objects,
    traps and monsters in display order. Seed 24 reflected vertically
    to match minend-1.lua. All three trimmed to the nonempty rows, x>=2.
    S reveals secret doors. Shade solid rock in the diggable eastern
    part of the wine cellar. Mark every candidate, even under a mimic.
    """
    with open(os.path.join(ROOT, 'data/mines-end.txt'), encoding='utf-8') as f:
        maps = f.read().rstrip().split('\n\n')
    assert len(maps) == len(ENDS)
    colors = {**ITEM_COLOR, '=': CYAN, 'G': BROWN, 'h': RED, 'Z': BROWN, 'M': RED,
              'e': BLUE, 'B': BROWN, 's': MAG, 'S': BROWN, '^': MAG,
              '{': BLUE, '<': WHITE, '*': CYAN, '░': '#67677a'}
    out = []
    for (title, n), level in zip(ENDS, maps):
        rows = level.splitlines()
        g = Grid(max(map(len, rows)), len(rows))
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch != ' ':
                    g.put(x, y, ch, colors.get(ch, GRAY), ch in '{<S')
        # Candidate coordinates in the Lua maps, relative to their up stairs.
        spots = {1: [(8, 16), (13, 7), (21, 8), (41, 14), (50, 4), (50, 16), (66, 1)],
                 2: [(70, 5)], 3: [(1, 15), (68, 6), (1, 13)]}[n]
        (sx, sy), = [(row.index('<'), y) for y, row in enumerate(rows) if '<' in row]
        ax, ay = (42, 8) if n == 3 else (36, 4)
        for dx, dy in spots:
            x, y = sx + dx - ax, sy + dy - ay
            assert rows[y][x] in '·*m^?', (title, x, y, rows[y][x])
            g.put(x, y, '*', YELLOW, 1, 'niche')
        out.append((title, g))
    return out

def widget(wid, label, items, note):
    W = max(80, max(g.w for _, g in items))
    H = max(g.h for _, g in items)
    btns = ''.join('<button type="button" data-i="%d"%s>%s</button>' % (i, ' class="on"' if i == 0 else '', html.escape(t))
                   for i, (t, _) in enumerate(items))
    frames = ''.join('<pre class="frame tm-frame"%s data-i="%d">%s</pre>' % ('' if i == 0 else ' hidden', i, render(g, W, H))
                     for i, (_, g) in enumerate(items))
    return ('<div class="tmaps" id="%s" aria-label="%s">\n<div class="tm-bar">%s</div>\n<div class="scene tm-view">%s</div>\n<p class="tm-note">%s</p>\n</div>'
            % (wid, html.escape(label), btns, frames, note))

CSS = """<style>
.tmaps{margin:1.2em 0}
.tm-bar{display:flex;flex-wrap:wrap;gap:.3em;margin:0 0 .5em}
.tm-bar button{font:inherit;font-size:14px;line-height:1.3;padding:.2em .65em;border:1px solid var(--color-rule,#d9ccb4);background:var(--color-bg,#fffff8);color:var(--color-text,#1a1a1a);border-radius:3px;cursor:pointer}
.tm-bar button:hover{border-color:var(--color-accent,#6b2c2c);color:var(--color-accent,#6b2c2c)}
.tm-bar button.on{background:var(--color-accent,#6b2c2c);color:var(--color-bg,#fffff8);border-color:var(--color-accent,#6b2c2c)}
.tm-bar button:focus-visible{outline:2px solid #3a6ea5;outline-offset:1px}
.tm-view{overflow-x:auto}
.tm-frame[hidden]{display:none}
.tm-note{font-size:.85em;color:#6b6358;margin:.4em 0 0}
@media print{.tmaps{display:none}}
</style>
"""
JS = """<script>
document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('.tmaps').forEach(function(w){
 var b=w.querySelectorAll('.tm-bar button'),f=w.querySelectorAll('.tm-frame');
 b.forEach(function(x){x.addEventListener('click',function(){var i=+x.dataset.i;
  b.forEach(function(y){y.classList.toggle('on',y===x);});
  f.forEach(function(p){p.hidden=(+p.dataset.i!==i);});});});});});
</script>
"""

def make_ludios():
    L = lua(f'{DAT}/knox.lua')
    rows = L['map'].split('\n')
    rows = [r for r in rows if r != '']
    g = build_map(L, 0, 0)
    # secret doors are drawn as doors on this map, and open doors as the open-door glyph
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch == 'S':
                g.c[y][x] = ('+', YELLOW, 1, 'door')
    for d in L['doors']:
        if d['state'] == 'open':
            x, y = d['x'], d['y']
            horiz = g.kind(x - 1, y) == 'wall' and g.kind(x + 1, y) == 'wall'
            g.put(x, y, '|' if horiz else '-', BROWN, 0, 'door')
    wallify(g)
    # doors that were drawn with + keep their colour; walls got their line glyphs
    rnd = random.Random(7)
    for yy in range(8, 12):                       # the treasury: gold on every square, a third trapped
        for xx in range(21, 36):
            r = rnd.random()
            if r < 1 / 3:
                if rnd.random() < 1 / 3:
                    g.put(xx, yy, '^', BBLUE, 1, 'trap')      # spiked pit
                else:
                    g.put(xx, yy, '^', RED, 1, 'trap')        # land mine
            else:
                g.put(xx, yy, '$', YELLOW, 1, 'gold')
    for o in L['objects']:
        if o.get('x') is not None:
            col = {'diamond': WHITE, 'emerald': GREEN, 'ruby': RED, 'amethyst': MAG}.get(o['id'], GRAY)
            g.put(o['x'], o['y'], '*', col, 1, 'gem')
    g.put(8, 16, '^', MAG, 1, 'portal')
    for yy in range(10, 14):                      # the treasure zoo: sleeping monsters on gold
        for xx in range(3, 8):
            if g.kind(xx, yy) == 'floor':
                g.put(xx, yy, '$', YELLOW, 1, 'gold')
    for (xx, yy), nm in zip([(4, 10), (6, 11), (3, 12), (5, 12), (7, 13), (4, 13), (6, 10)],
                            ['o', 'h', 'd', 'k', 'Z', 'G', 'o']):
        g.put(xx, yy, nm, {'o': YELLOW, 'h': RED, 'd': BROWN, 'k': RED, 'Z': GRAY, 'G': BROWN}[nm], 0, 'mon')
    rb = random.Random(11)                        # the barracks: soldiers, some sergeants
    for yy in range(3, 5):
        for xx in range(62, 72):
            if g.kind(xx, yy) == 'floor' and rb.random() < 0.7:
                add_monster(g, 'sergeant' if rb.random() < 0.15 else 'soldier', xx, yy)
    for m in L['monsters']:
        if m.get('x') is None:
            continue
        nm = m['id']
        if nm == 'D':
            col = [RED, GREEN, WHITE, BBLUE][len([1 for q in g.c for c in q if c and c[0] == 'D']) % 4]
            g.put(m['x'], m['y'], 'D', col, 1, 'mon')
        else:
            add_monster(g, nm, m['x'], m['y'])
    return g

def main():
    towns = make_towns()
    ends = make_ends()
    here = os.path.dirname(OUT)
    town_note = ('<span style="color:#86a6ff">{</span> fountain, _ altar, @ priest, shopkeepers and the watch, + door, and the stock inside the shops. '
                 'Which town you get is random, and cave surrounds it.')
    end_note = ('Each highlighted <span style="color:#f2e04a">*</span> marks a possible luckstone. '
                'S marks a secret door, ^ a trap. The shaded rock around the wine cellar’s gems can be dug out. '
                'NetHack can flip these maps and carves a fresh maze in the Catacombs each game.')
    open(os.path.join(here, 'town-maps.html'), 'w').write(CSS + widget('tmaps-town', 'Minetown maps', towns, town_note) + JS)
    open(os.path.join(here, 'end-maps.html'), 'w').write(widget('tmaps-end', 'Mines’ End maps', ends, end_note))
    lg = make_ludios()
    note = ('<span style="color:#e0554f">^</span> land mine, <span style="color:#5c5cff">^</span> spiked pit (gold lies under every treasury square), '
            '<span style="color:#c46fd8">^</span> magic portal, <span style="color:#f2e04a">+</span> secret door, <span style="color:#f2e04a">\\</span> throne, '
            '<span style="color:#4fc0c0">;</span> giant eels in the moat, D dragons, @ soldiers. The sleeping zoo at left and the barracks at upper right are typical, not exact.')
    open(os.path.join(here, 'ludios-map.html'), 'w').write(
        '<div class="scene ludios-map" role="img" aria-label="Map of Fort Ludios with its moat, treasury, throne room, barracks, dragons and treasury traps"><pre class="frame">%s</pre></div>\n<p class="tm-note">%s</p>' % (render(lg, max(80, lg.w), lg.h), note))
    print('wrote town-maps.html, end-maps.html and ludios-map.html')

main()
