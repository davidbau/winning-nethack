"""Chapter 8 figures: what you need before each gate, and which roles start with which resistances."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import flow, svg, text, title, INK, ACCENT, RULE, MUTED, PALE

GATES = [
    ('Medusa', 'Medusa'),
    ('Castle', 'The Castle'),
    ('Valley', 'The Valley'),
    ('Gehennom', 'Gehennom'),
    ('Invoc', 'The invocation'),
]
# per gate: (must, must, advised, advised, kills)
CELLS = {
    'Medusa': ('Reflection, or a\nblindfold with\ntelepathy', 'Water: levitation,\nwater walking, or\ndig down',
               'Magical breathing\n(eels drag you in)', 'Poison resistance,\nAC -10 or lower', 'Her gaze: instant\nstoning. Eels:\ndrowning'),
    'Castle': ('Open the bridge:\nopening, knock, or\nthe passtune', None,
               'Reflection\n(dragon breath)', 'Levitation or water\nwalking (the moat)', 'Soldiers, dragons,\nmoat eels, a\nfalling bridge'),
    'Valley': ('Magic resistance\n(liches, destroy\narmor spell)', None,
               'Sleep resistance\n(the gas trap)', 'Cold resistance\n(liches\' touch)', 'Level drain, liches,\nundead crowds'),
    'Gehennom': ('Fire resistance\n(lava, fire traps)', 'Reflection and\nmagic resistance',
                 'Poison, cold and\nsleep resistance', 'See invisible,\nfree action', 'Lava, demon lords,\nthe invisible\nWizard of Yendor'),
    'Invoc': ('Levitation or water\nwalking (the Wizard\'s\nTower moat)', 'Everything before,\nall at once',
              'Drain resistance\n(Vlad\'s Tower)', 'A helmet, life saving', 'Wizard of Yendor,\nVlad, mind flayers,\narch-liches'),
}
nodes, edges = {}, []
for c, (gid, label) in enumerate(GATES):
    nodes[gid] = (c, 0, label, 'goal')
    for r, (txt, kind) in enumerate(zip(CELLS[gid], ('gate', 'gate', 'item', 'item', 'kill'))):
        if txt: nodes[f'{gid}{r}'] = (c, r + 1, txt, kind)
    if c: edges.append((GATES[c - 1][0], gid))
W, ROWH, TOP = 990, 64, 62
s = flow(nodes, edges, 'What you need at each gate',
         'Each gate also needs everything from the gates before it', width=W, colw=162, rowh=ROWH, boxw=148, boxh=54,
         note='Dark outline: must have. White: strongly advised. Rose: what kills you without them.')
labels = [(1, 'Must have'), (2, ''), (3, 'Strongly'), (4, 'advised'), (5, 'Kills you')]
extra = ''.join(text(88, TOP + r * ROWH + 31, t, 13, ACCENT, 'end', 600) for r, t in labels if t)
open('figures/gate-needs.svg', 'w').write(s.replace('</svg>', extra + '</svg>'))

# which roles start with which defenses
ROLES = ['Archeologist', 'Barbarian', 'Caveman', 'Healer', 'Knight', 'Monk', 'Priest', 'Ranger', 'Rogue', 'Samurai', 'Tourist', 'Valkyrie', 'Wizard']
COLS = ['Poison', 'Cold', 'Sleep', 'Fire', 'Shock', 'Magic res.', 'See invis.', 'Fast']
G = {  # role: {column: when}
    'Archeologist': {'Fast': 'XL10'}, 'Barbarian': {'Poison': '1', 'Fast': 'XL7'}, 'Caveman': {'Fast': 'XL7'},
    'Healer': {'Poison': '1'}, 'Knight': {'Fast': 'XL7'},
    'Monk': {'Poison': 'XL3', 'Cold': 'XL13', 'Sleep': '1', 'Fire': 'XL11', 'Shock': 'XL15', 'See invis.': '1', 'Fast': '1'},
    'Priest': {'Fire': 'XL20'}, 'Ranger': {'See invis.': 'XL15'}, 'Rogue': {}, 'Samurai': {'Fast': '1'},
    'Tourist': {'Poison': 'XL20'}, 'Valkyrie': {'Cold': '1', 'Fast': 'XL7'}, 'Wizard': {'Magic res.': 'cloak'},
}
lw, cw, top, rh = 120, 74, 80, 24
w = lw + cw * len(COLS) + 20; h = top + rh * len(ROLES) + 34
b = title(w, 'What each role starts with', 'a column entry shows the experience level at which it arrives; 1 means from the start')
for j, c in enumerate(COLS):
    b += text(lw + cw * j + cw / 2, top - 8, c, 13, ACCENT, 'middle', 600)
for i, r in enumerate(ROLES):
    y = top + rh * i
    if i % 2 == 0: b += f'<rect x="8" y="{y}" width="{w - 16}" height="{rh}" fill="{PALE}"/>'
    b += text(lw - 8, y + 16, r, 14, INK, 'end')
    for j, c in enumerate(COLS):
        v = G[r].get(c)
        if v: b += text(lw + cw * j + cw / 2, y + 16, v, 13, INK, 'middle', 600 if v in ('1', 'cloak') else 400)
b += text(lw, h - 8, 'Elves get sleep resistance at XL4; orcs get poison resistance at XL1. The Wizard\'s is a worn cloak.', 12, MUTED, style='font-style="italic"')
open('figures/role-starts.svg', 'w').write(svg(w, h, b, 'What each role starts with'))
