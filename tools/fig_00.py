"""figures/rc-screen.svg: an annotated game screen showing what the nethackrc turns on.
Notes to the left (map: pet, pile, DECgraphics) and right (inventory and status) of the terminal."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import INK, esc, FONT
ACCENT = '#f07818'

FS, CW, LH = 15, 9.03, 19          # terminal font size, character width, line height
COLS = 70
TX, TY = 225, 100                    # origin of column 0 / baseline of row 0
W, H = 1082, 508
NOTE = 14.5
C = dict(gray='#c8c8c8', cyan='#4fd6d6', red='#ff5555', green='#4fd65f', yellow='#f2e04a', orange='#f29a3c',
         brown='#c89a4f', white='#ffffff')
MONO = "font-family=\"'DejaVu Sans Mono',Menlo,Consolas,monospace\""

def row(r, segs):
    """segs: (col, string, color, style); style letters: b bold, u underline, i inverse"""
    out = ''
    for col, s, color, st in segs:
        x = TX + col * CW; y = TY + r * LH
        fill = C[color]; extra = ''
        if 'b' in st: extra += ' font-weight="700"'
        if 'u' in st: extra += ' text-decoration="underline"'
        if 'i' in st:
            out += f'<rect x="{x:.1f}" y="{y - FS + 0.5:.1f}" width="{len(s) * CW:.1f}" height="{LH}" fill="{fill}"/>'; fill = '#000'
        out += f'<text x="{x:.1f}" y="{y:.1f}" font-size="{FS}" fill="{fill}"{extra} xml:space="preserve" {MONO}>{esc(s)}</text>'
    return out

def seq(r, parts):
    """parts: (string, color, style) laid end to end"""
    col, segs = 0, []
    for s, color, st in parts:
        segs.append((col, s, color, st)); col += len(s)
    return row(r, segs)

b = ''
b += f'<defs><marker id="ra" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{ACCENT}"/></marker></defs>'
b += f'<rect x="{TX - 10}" y="{TY - 22}" width="{COLS * CW + 20:.0f}" height="{19 * LH + 10}" rx="6" fill="#000"/>'

# map: DECgraphics walls, a pet, a pile, gold, a door
walls = ['┌' + '─' * 18 + '┐', '│' + '.' * 18 + '│', '│' + '.' * 18 + '│', '│' + '.' * 18 + '│', '│' + '.' * 18 + '│', '└' + '─' * 18 + '┘']
walls[3] = walls[3][:-1]                                # the door takes the place of the wall glyph
for i, l in enumerate(walls):
    b += row(2 + i, [(2, l, 'gray', '')])
b += row(0, [(0, '$ - 41 gold pieces.  h - a scroll labeled FOOBIE.', 'gray', '')])
b += row(3, [(2 + 1 + 15, '$', 'yellow', '')])
b += row(4, [(2 + 1 + 5, 'd', 'white', 'u')])          # pet, underlined
b += row(5, [(2 + 1 + 10, '@', 'white', 'b')])          # hero
b += row(6, [(2 + 1 + 13, '[', 'cyan', 'i')])           # pile: inverse video
b += row(5, [(2 + 19, '+', 'brown', '')])               # door on the right wall

# inventory
X = 25
inv = [('Weapons', 'gray', 'b'), ('a - a blessed +1 katana (weapon in hand)', 'green', ''),
       ('Armor', 'gray', 'b'), ('b - an uncursed +0 small shield (being worn)', 'green', ''),
       ('c - a cursed -1 dented pot (being worn)', 'red', 'u'),
       ('Potions', 'gray', 'b'), ('d - a blessed potion of holy water', 'cyan', 'b'),
       ('e - 2 uncursed potions of healing', 'gray', ''), ('f - a cursed potion of sleeping', 'red', ''),
       ('Scrolls', 'gray', 'b'), ('h - a scroll labeled FOOBIE', 'gray', ''),
       ('Tools', 'gray', 'b'), ('g - an elven dagger named Sting', 'yellow', 'b')]
for i, (s, col, st) in enumerate(inv):
    b += row(1 + i, [(X, s, col, st)])

# status
b += row(16, [(0, 'Hero the Hatamoto', 'gray', ''), (22, 'St:18/32 Dx:14 Co:18 In:8 Wi:9 Ch:7 Neutral', 'gray', '')])
b += seq(17, [('Dlvl:5 $:132 ', 'gray', ''), ('HP:11(28)', 'orange', ''), (' Pw:2(2) AC:4 Xp:5/84 T:2310 ', 'gray', ''),
              ('Hungry', 'orange', ''), (' ', 'gray', ''), ('Burdened', 'yellow', 'b')])

def px(col): return TX + col * CW
def py(r): return TY + r * LH - 5

def note(side, cy, lines, tx, ty):
    """a note to the left or right of the terminal, centered on y=cy, arrow to (tx, ty)"""
    h = 19 * len(lines)
    y0 = cy - h / 2
    if side == 'R':
        x = TX + COLS * CW + 18; anchor = 'start'; ax = x - 4
    else:
        x = TX - 26; anchor = 'end'; ax = x + 4
    out = f'<line x1="{ax:.0f}" y1="{cy:.0f}" x2="{tx:.0f}" y2="{ty:.0f}" stroke="{ACCENT}" stroke-width="1.5" marker-end="url(#ra)"/>'
    for i, l in enumerate(lines):
        out += (f'<text x="{x + (6 if side == "R" else 0):.1f}" y="{y0 + 14 + i * 19:.1f}" font-size="{NOTE}" fill="{INK}" '
                f'text-anchor="{anchor}" font-weight="{700 if i == 0 else 400}">{esc(l)}</text>')
    return out

# right: the pickup message, inventory and status
top = TY - 22 - 32
b += f'<text x="{TX - 10}" y="{top - 38}" font-size="{NOTE}" fill="{INK}" font-weight="700">Autopickup took the gold and the scroll, and left the known armor</text>'
b += f'<text x="{TX - 10}" y="{top - 19}" font-size="{NOTE}" fill="{INK}">pickup_types takes $ " = / ? ! ( %</text>'
b += f'<text x="{TX - 10}" y="{top}" font-size="{NOTE}" fill="{INK}">autopickup_exception adds helmets, cloaks, gloves and boots with unidentified looks (nearly all magic) and skips chests and rocks</text>'
b += f'<line x1="{px(24):.0f}" y1="{top + 7}" x2="{px(24):.0f}" y2="{py(0) - 6:.0f}" stroke="{ACCENT}" stroke-width="1.5" marker-end="url(#ra)"/>'
b += note('R', py(5), ['Cursed worn armor:', 'red and underlined'], px(X + 40) + 4, py(5))
b += note('R', py(9.5), ['menucolors', 'blessed cyan, cursed red,', 'worn and wielded green,', 'artifacts yellow'], px(X + 34) + 4, py(7.2))
b += note('R', py(15.3), ['statushilites', 'HP, hunger and load', 'change color as they', 'get worse'], px(66) + 4, py(17))
# left: the map
b += note('L', py(1.6), ['DECgraphics', 'walls drawn as', 'connected lines'], px(2) - 3, py(3.2))
b += note('L', py(5.2), ['hilite_pet', 'your pet is underlined'], px(2 + 1 + 5) - 4, py(4))
b += note('L', py(8.6), ['hilite_pile', 'inverse video shows', 'object piles'], px(2 + 1 + 13) - 3, py(6.2))

# below: experience points and the turn counter
cx = px(43.5); ry = TY - 22 + 19 * LH + 10
for col in (39.5, 47.0):
    b += f'<line x1="{cx:.0f}" y1="{ry + 12:.0f}" x2="{px(col):.0f}" y2="{py(17) + 9:.0f}" stroke="{ACCENT}" stroke-width="1.5" marker-end="url(#ra)"/>'
b += f'<text x="{cx:.0f}" y="{ry + 30:.0f}" font-size="{NOTE}" fill="{INK}" text-anchor="middle" font-weight="700">showexp and time</text>'
b += f'<text x="{cx:.0f}" y="{ry + 49:.0f}" font-size="{NOTE}" fill="{INK}" text-anchor="middle">Xp is experience level and points; T is the turn count</text>'

body = b
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="A game screen with the nethackrc applied" '
       f'style="display:block;position:relative;left:50%;transform:translateX(-50%);margin:1.2em 0;width:min(56em,94vw);max-width:none;height:auto;font-family:{FONT};">{body}</svg>')
open('figures/rc-screen.svg', 'w').write(svg)
