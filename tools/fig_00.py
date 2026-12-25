"""figures/rc-screen.svg: an annotated game screen showing what the nethackrc turns on."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import svg, text, ACCENT, INK, MUTED

CW, LH, FS = 7.83, 17, 13           # character width, line height, font size
TX, TY, COLS = 18, 18, 80           # terminal origin and width in columns
W, H = 880, 330

C = dict(gray='#c8c8c8', cyan='#4fd6d6', red='#ff5555', green='#4fd65f', yellow='#f2e04a', orange='#f29a3c',
         brown='#c89a4f', white='#ffffff', blue='#6f8cff', dim='#808080')

def row(y, segs, mono=True):
    """segs: [(col, string, color, style)] where style may include 'b' bold, 'u' underline, 'i' inverse"""
    out = ''
    for col, s, color, st in segs:
        x = TX + col * CW; yy = TY + y * LH
        fill = C[color]; extra = ''
        if 'b' in st: extra += ' font-weight="700"'
        if 'u' in st: extra += ' text-decoration="underline"'
        if 'i' in st:
            out += f'<rect x="{x:.1f}" y="{yy - FS + 2:.1f}" width="{len(s) * CW:.1f}" height="{LH - 2}" fill="{fill}"/>'; fill = '#000'
        out += f'<text x="{x:.1f}" y="{yy:.1f}" font-size="{FS}" fill="{fill}"{extra} xml:space="preserve" ' \
               f'font-family="\'DejaVu Sans Mono\',Menlo,Consolas,monospace">{s.replace("&", "&amp;").replace("<", "&lt;")}</text>'
    return out

def build():
    body = f'<rect x="8" y="6" width="{COLS * CW + 20:.0f}" height="{TY + 19 * LH - 6 + 6:.0f}" rx="6" fill="#000"/>'
    body += row(0, [(0, 'There is a doorway here.', 'gray', '')])
    # map, left 36 columns
    m = ['  --------------------',
         '  |..................|',
         '  |....d.......[..$..|',
         '  |.........@........+',
         '  |..................|',
         '  --------------------']
    for i, l in enumerate(m):
        body += row(2 + i, [(0, l, 'brown' if i in (0, 5) else 'gray', '')])
    # re-draw the pet underlined, hero bold white, items
    body += row(4, [(7, 'd', 'white', 'u')])
    body += row(5, [(12, '@', 'white', 'b')])
    # perm inventory, right
    X = 33
    inv = [
        ('Weapons', 'gray', 'b'),
        ('a - a blessed +1 katana (weapon in hand)', 'green', ''),
        ('Armor', 'gray', 'b'),
        ('b - an uncursed +0 small shield (being worn)', 'green', ''),
        ('c - a cursed -1 dented pot (being worn)', 'red', 'u'),
        ('Potions', 'gray', 'b'),
        ('d - a blessed potion of holy water', 'cyan', 'b'),
        ('e - 2 uncursed potions of healing', 'gray', ''),
        ('f - a cursed potion of sleeping', 'red', ''),
        ('Tools', 'gray', 'b'),
        ('g - an elven dagger named Sting', 'yellow', 'b'),
    ]
    for i, (s, col, st) in enumerate(inv):
        body += row(1 + i, [(X, s, col, st)])
    # status lines
    body += row(16, [(0, 'Hero the Hatamoto', 'gray', ''), (30, 'St:18/32 Dx:14 Co:18 In:8 Wi:9 Ch:7 Neutral', 'gray', '')])
    body += row(17, [(0, 'Dlvl:5 $:132 ', 'gray', ''), (13, 'HP:11(28)', 'orange', ''), (22, ' Pw:2(2) AC:4 Xp:5/84 T:2310 ', 'gray', ''),
                     (52, 'Hungry', 'orange', ''), (59, ' ', 'gray', ''), (60, 'Burdened', 'yellow', '')])
    return body

def callout(x, y, w, lines, tx, ty):
    """note box at (x, y) with a leader line to (tx, ty)"""
    h = 18 * len(lines) + 8
    b = f'<line x1="{x}" y1="{y + h / 2:.0f}" x2="{tx}" y2="{ty}" stroke="{ACCENT}" stroke-width="1.4" marker-end="url(#ra)"/>'
    for i, l in enumerate(lines):
        b += text(x + 8, y + 17 + i * 18, l, 13.5, INK, weight=600 if i == 0 else 400)
    return b

X = 33
term_w = COLS * CW + 20
nx = term_w + 26
def yrow(r): return TY + r * LH - 5
def xend(col): return TX + col * CW + 6
b = f'<defs><marker id="ra" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{ACCENT}"/></marker><marker id="rd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#e8c9a0"/></marker></defs>'
b += build()
def note(cy, lines, tx, ty):
    h = 18 * len(lines); y0 = cy - h / 2
    out = f'<line x1="{nx}" y1="{cy:.0f}" x2="{tx:.0f}" y2="{ty:.0f}" stroke="{ACCENT}" stroke-width="1.4" marker-end="url(#ra)"/>'
    for i, l in enumerate(lines):
        out += text(nx + 8, y0 + 14 + i * 18, l, 13.5, INK, weight=700 if i == 0 else 400)
    return out
b += note(yrow(4.2), ['A cursed item you wear:', 'red and underlined'], xend(X + 40), yrow(5))
b += note(yrow(9.2), ['menucolors', 'blessed cyan, cursed red,', 'worn and wielded green,', 'artifacts yellow'], xend(X + 36), yrow(8))
b += note(yrow(15.3), ['statushilites', 'HP, hunger and load change', 'color as they worsen'], xend(66), yrow(17))
# pet note inside the terminal, below the map
b += f'<text x="{TX + 2 * CW:.0f}" y="{yrow(10):.0f}" font-size="13" fill="{C["gray"]}" font-family="\'DejaVu Sans Mono\',Menlo,monospace">your pet, underlined</text>'
b += f'<line x1="{TX + 7.5 * CW:.0f}" y1="{yrow(9.6):.0f}" x2="{TX + 7.5 * CW:.0f}" y2="{yrow(4) + 8:.0f}" stroke="#e8c9a0" stroke-width="1.2" marker-end="url(#rd)"/>'
open('figures/rc-screen.svg', 'w').write(svg(W, H, b, 'A game screen with the nethackrc applied'))
