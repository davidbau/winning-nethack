#!/usr/bin/env python3
"""Dumplog-derived topics (ascender share vs near-ascender share, from data/coverage-dumplog.json) and whether the brief's visible prose mentions them."""
import re, glob, json, os
d = json.load(open('data/coverage-dumplog.json')); N = d['n']
def share(sec, key, who):
    return 100 * dict(d[who][sec]).get(key, 0) / N[who]
chap = {}
for p in sorted(glob.glob('brief/chapters/*.md')):
    t = open(p).read(); t = re.sub(r'<!--.*?-->', '', t, flags=re.S); t = re.sub(r'\{\{figure:[\w-]+\}\}', '', t); chap[os.path.basename(p)[:2]] = t
TOP = [  # (label, section, dumplog key or None, brief regex)
 ('Kill Famine, Death or Pestilence (the Riders, on Astral)', 'events', 'killed Famine', r'Famine|Pestilence|Riders'),
 ('Kill the Wizard of Yendor (several times)', 'events', 'killed Wizard of Yendor (Nth time)', r'Wizard of Yendor'),
 ('Kill Orcus', 'events', 'killed Orcus', r'Orcus'), ('Kill Juiblex', 'events', 'killed Juiblex', r'Juiblex'),
 ('Kill Baalzebub', 'events', 'killed Baalzebub', r'Baalzebub'), ('Kill Asmodeus', 'events', 'killed Asmodeus', r'Asmodeus'), ('Kill Yeenoghu', 'events', 'killed Yeenoghu', r'Yeenoghu'),
 ('Kill the high priest of Moloch', 'events', 'killed high priest of Moloch', r'Moloch'), ('Kill Croesus (Fort Ludios)', 'events', 'killed Croesus', r'Croesus'),
 ('Bribe Asmodeus for passage', 'events', 'bribed Asmodeus with N zorkmids for safe passage', r'bribe'),
 ('Read a Discworld novel', 'events', 'read a Discworld novel', r'Discworld'),
 ('Genocide at least once (voluntary list)', 'vol', 'You genocided N types of monsters.', r'genocid'),
 ('Polymorphed an object (not "never polymorphed an object")', 'vol', None, r'polypil'),
 ('Carry a unicorn horn at the end', 'inv', 'unicorn horn', r'unicorn horn'),
 ('Carry a wand of death', 'inv', 'wand of death', r'wand of death'), ('Carry a wand of teleportation', 'inv', 'wand of teleportation', r'wand of teleportation'),
 ('Ring of conflict', 'inv', 'ring of conflict', r'conflict'), ('Magic lamp', 'inv', 'magic lamp', r'magic lamp|djinni'),
 ('Stethoscope', 'inv', 'stethoscope', r'stethoscope'), ('Magic whistle', 'inv', 'magic whistle', r'whistle'), ('Expensive camera', 'inv', 'expensive camera', r'camera'),
 ('Lizard corpse', 'inv', 'lizard corpse', r'lizard'), ('K-rations, lembas wafers (food kept for late)', 'inv', 'K-rations', r'K-ration|lembas|food ration'),
 ('Wand of wishing in the bag', 'bag', 'a wand of wishing', r'wand of wishing'), ('Scroll of scare monster in the bag', 'bag', 'an uncursed scroll of scare monster', r'scare monster'),
 ('Can of grease', 'bag', 'a can of grease', r'grease'), ('Sprig of wolfsbane', 'bag', 'an uncursed sprig of wolfsbane', r'wolfsbane'), ('Touchstone', 'bag', 'a blessed touchstone', r'touchstone'),
 ('Amulet of life saving at the end', 'inv', 'amulet of life saving', r'life saving'), ('Two weapons wielded at the end', 'status', 'You were wielding two weapons at once.', r'two-weapon|two weapons'),
 ('Ring of polymorph control in the bag', 'bag', 'an uncursed ring of polymorph control', r'polymorph control'), ('Ring of levitation', 'inv', 'ring of levitation', r'ring of levitation|levitation'),
 ('Lock pick or skeleton key', 'inv', 'skeleton key', r'skeleton key|lock pick|unlock'), ('Wand of digging', 'inv', 'wand of digging', r'wand of digging|dig down'),
 ('Gauntlets of power', 'inv', 'pair of gauntlets of power', r'gauntlets of power'), ('Helm of brilliance (tempered +4)', 'inv', 'tempered +4 helm of brilliance', r'helm of brilliance'),
 ('Silver saber', 'inv', 'silver saber', r'silver saber'), ('Orb of Fate', 'inv', 'Orb of Fate', r'Orb of Fate'),
]
rows = []
for lab, sec, key, rx in TOP:
    if key is None:  # object polymorphed = 100 - never
        a = 100 - share('vol', 'You never polymorphed an object.', 'ascender'); n = 100 - share('vol', 'You never polymorphed an object.', 'near')
    else: a, n = share(sec, key, 'ascender'), share(sec, key, 'near')
    hits = {c: len(re.findall(rx, t, re.I)) for c, t in chap.items()}; hits = {c: k for c, k in hits.items() if k}
    rows.append((lab, round(a, 1), round(n, 1), sum(hits.values()), hits))
rows.sort(key=lambda r: (r[3] > 0, -(r[1] - r[2])))
print('| topic | ascenders % | near % | brief mentions |'); print('|---|---|---|---|')
for r in rows: print(f'| {r[0]} | {r[1]} | {r[2]} | {r[3]} {r[4] if r[3] else ""} |')
json.dump(rows, open('data/coverage-topics.json', 'w'))
