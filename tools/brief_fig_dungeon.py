"""The dungeon chapter figures. Run from the briefing root.

dungeon-map.svg   : the Dungeons of Doom map (data/dungeon-map-base.svg, from the NetHack companion), with the
                    depth ranges of the 5.0 dungeon.lua added and sized for the 700 px book column.
dungeon-paths.svg : route patterns of the 383 ascenders (data/dungeon-paths.json, tools/dungeon_paths.py).
"""
import os, sys, json, re
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import svg, text, title, INK, ACCENT, RULE, MUTED, PALE, GOOD

# ---- map ----
m = open('data/dungeon-map-base.svg').read()
m = m.replace("Mine's End", "Mines' End")
m = re.sub(r'style="display:block;margin:0 auto;max-width:760px;width:100%;height:auto;', 'style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;', m)
m = m.replace('>down</text>', '>stairs, Dlvl 2-4</text>').replace('>up</text>', '>up stairs</text>')
m = m.replace('x="275" y="120"', 'x="310" y="120"').replace('x="500" y="206"', 'x="500" y="206"')
m = m.replace('x="275" y="436"', 'x="300" y="436"').replace('>portal</text><circle cx="380" cy="124"', '>portal</text><circle cx="380" cy="124"')
# the Ludios arrow label is the second "portal" at x=300 now: say where the vault is
m = m.replace('x="300" y="436" font-size="11" font-style="italic" fill="#5a5a5a" text-anchor="middle">portal<',
              'x="310" y="436" font-size="11" font-style="italic" fill="#5a5a5a" text-anchor="middle">portal<')
def tag(y, s, x=285, anchor='end'):
    return f'<text x="{x}" y="{y}" font-size="12" font-style="italic" fill="#7a5a2a" text-anchor="{anchor}">{s}</text>'
extra = (tag(183, 'Dlvl 5-9') + tag(289, 'Dlvl 11-16') + tag(350, 'Dlvl 10-12') + tag(410, 'Dlvl 15-18')
         + tag(500, 'above the Castle', 285) + tag(238, 'Dlvl 6-10, below the Oracle', 630, 'middle') + tag(478, 'portal in a vault, Dlvl 11 to Medusa', 150, 'middle') + tag(568, 'Dlvl 25-29', 224))
m = m.replace('</svg>', extra + '</svg>')
open('brief/figures/dungeon-map.svg', 'w').write(m)


# ---- Gehennom and the Elemental Planes: the companion's next two maps, drawn to continue the dungeon map ----
# Dlvl labels: Gehennom has 20 to 24 levels below the Castle (Dlvl 25 to 29), so Gehennom level k lies on Dlvl 25+k to 29+k
# (dungeon.lua: valley 1, asmodeus 2-7, juiblex 4-7, baalz 6-9, orcus 10-15, wizard1 11-16 with wizard2 and wizard3 below, Vlad's branch 9-13, sanctum last).
def _fit(name, src, rid, first, last):
    g = open(src).read()
    g = g.replace('id="arr"', f'id="{rid}"').replace('url(#arr)', f'url(#{rid})')
    mt = '1.2em' if first else '0'
    mb = '1.2em' if last else '0'
    g = re.sub(r'style="display:block;margin:0 auto;max-width:760px;width:100%;height:auto;',
               f'style="display:block;margin:{mt} auto {mb};max-width:700px;width:100%;height:auto;break-inside:avoid;page-break-inside:avoid;', g)
    return g
dm = open('brief/figures/dungeon-map.svg').read()
dm = dm.replace('margin:1.2em auto;', 'margin:1.2em auto 0;', 1).replace('height:auto;', 'height:auto;break-inside:avoid;page-break-inside:avoid;', 1)
open('brief/figures/dungeon-map.svg', 'w').write(dm)
g = _fit('gehennom', 'data/gehennom-map-base.svg', 'arrg', False, False)
g = g.replace('>Gehennom\'s entrance<', '>Dlvl 26-30, below the Castle<')
def gtag(y, s, x=285, anchor='end'):
    return f'<text x="{x}" y="{y}" font-size="12" font-style="italic" fill="#7a5a2a" text-anchor="{anchor}">{s}</text>'
g = g.replace('</svg>', gtag(162, 'Dlvl 27-36') + gtag(212, 'Dlvl 29-36') + gtag(272, 'Dlvl 31-38', 477, 'start') + gtag(375, 'Dlvl 35-44') + gtag(440, 'Dlvl 36-45')
              + gtag(266, 'branch on Dlvl 34-42, three levels up', 150, 'middle') .replace('y="266"', 'y="355"') + gtag(593, 'Dlvl 45-53', 224) + '</svg>')
open('brief/figures/dungeon-map-gehennom.svg', 'w').write(g)
p = _fit('planes', 'data/planes-map-base.svg', 'arrp', False, True)
open('brief/figures/dungeon-map-planes.svg', 'w').write(p)

# ---- route patterns ----
D = json.load(open('data/dungeon-paths.json'))
W = 720
ov = D['overall']
rows = []
for k in ('bottom_first', 'soko_prize_first', 'interleave', 'soko_before_town', 'no_stone'):
    c = D['categories'][k]
    rows.append((c['label'], c['n'], c['share'], {e: c['med_' + e] for e in 'MTSEP'}))
x0, x1, hi = 20, W - 20, 22000
sx = lambda t: x0 + (x1 - x0) * t / hi
MINES, SOKO = '#8a5a2b', '#3a6ea5'
KIND = dict(M=('M', MINES), T=('T', MINES), E=('E', MINES), S=('S', SOKO), P=('P', SOKO))
b = title(W, 'Between the Mines and Sokoban')
y = 54
for k, (nm, c) in zip('MTSEP', [('entered the Mines', GOOD), ('reached Minetown', GOOD), ('entered Sokoban', ACCENT),
                                 ("Mines' End luckstone", GOOD), ('Sokoban prize', ACCENT)]):
    pass
lx = 20
for k, nm in [('M', 'Mines'), ('T', 'Minetown'), ('E', "Mines' End luckstone"), ('S', 'Sokoban'), ('P', 'Sokoban prize')]:
    ch, col = KIND[k]
    b += f'<circle cx="{lx + 9}" cy="{y}" r="9" fill="{col}"/>' + text(lx + 9, y + 5, ch, 12.5, '#fffff8', 'middle', 700)
    b += text(lx + 22, y + 5, nm, 14.5)
    lx += 22 + 6.9 * len(nm) + 11
b += f'<line x1="{lx + 2}" y1="{y}" x2="{lx + 30}" y2="{y}" stroke="{INK}" stroke-width="1.4" opacity=".6" stroke-dasharray="5 4"/>' + text(lx + 36, y + 5, 'Between branches', 14.5)
y += 28
top = y
rh = 70
n = len(rows)
for t in range(0, hi + 1, 5000):
    b += f'<line x1="{sx(t):.1f}" y1="{top + 12}" x2="{sx(t):.1f}" y2="{top + n * rh + 6}" stroke="{RULE}" stroke-width=".6"/>'
    b += text(sx(t), top + 6, f'{t:,}', 14, MUTED, 'middle')
y = top + 14
for i, (lab, cnt, share, med) in enumerate(rows):
    ry = y + i * rh
    head = False
    b += text(x0, ry + 16, lab, 16.5, INK, weight=700 if head else 400)
    b += text(x1, ry + 16, f'{cnt} games' + ('' if head else f', {share:.0f}%'), 15, MUTED, 'end')
    pts = sorted(((t, k) for k, t in med.items() if t is not None))
    cy = ry + 44
    for (t0, k0), (t1, k1) in zip(pts, pts[1:]):
        cross = (k0 in 'MTE') != (k1 in 'MTE')   # Mines event next to a Sokoban event: the hero is back in the main dungeon between them
        b += f'<line x1="{sx(t0):.1f}" y1="{cy}" x2="{sx(t1):.1f}" y2="{cy}" stroke="{INK}" stroke-width="{1.4 if cross else 2.2}" opacity="{.45 if cross else .7}"' + (' stroke-dasharray="5 4"' if cross else '') + '/>'
    for t, k in pts:
        ch, col = KIND[k]
        b += f'<circle cx="{sx(t):.1f}" cy="{cy}" r="11" fill="{col}" stroke="#fffff8" stroke-width="1.5"/>' + text(sx(t), cy + 5, ch, 14, '#fffff8', 'middle', 700)
    if not head:
        b += f'<line x1="{x0}" y1="{ry - 5}" x2="{x1}" y2="{ry - 5}" stroke="{RULE}" stroke-width=".5"/>'
h = y + n * rh + 8
open('brief/figures/dungeon-paths.svg', 'w').write(svg(W, h - 4, b, 'Route patterns between the Mines and Sokoban'))
print('ok')
