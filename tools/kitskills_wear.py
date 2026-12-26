#!/usr/bin/env python3
"""From armor_screens snapshots, list which property-giving items are worn/wielded at each snapshot.

usage: kitskills_wear.py LEDGER_JSONL SNAPDIR OUT_JSON
Output: {game: {cls, role, turns, snaps: [[T, dlvl, xl, ac, [tags]]]}}.
A snapshot is an inventory screen, so tags are lower bounds (items that were not shown are missed).
"""
import json, os, re, sys
ledger, snapdir, outf = sys.argv[1:4]
TAGS = [  # (tag, regex on item text, required flags)
 ('MR cloak', r'cloak of magic resistance', 'w'), ('gray DSM', r'gray dragon scale', 'w'), ('Magicbane', r'Magicbane', 'h'),
 ('silver DSM', r'silver dragon scale', 'w'), ('shield of reflection', r'shield of reflection', 'w'),
 ('amulet of reflection', r'amulet of reflection', 'w'),
 ('speed boots', r'speed boots', 'w'), ('blue DSM', r'blue dragon scale', 'w'),
 ('ring of free action', r'ring of free action', 'r'), ('ring of see invisible', r'ring of see invisible', 'r'),
 ('green DSM', r'green dragon scale', 'w'), ('red DSM', r'red dragon scale', 'w'), ('white DSM', r'white dragon scale', 'w'),
 ('orange DSM', r'orange dragon scale', 'w'), ('black DSM', r'black dragon scale', 'w'), ('yellow DSM', r'yellow dragon scale', 'w'),
 ('helm of telepathy', r'helm of telepathy', 'w'), ('amulet of ESP', r'amulet of ESP', 'w'),
 ('amulet of life saving', r'amulet of life saving', 'w'), ('amulet of unchanging', r'amulet of unchanging', 'w'),
 ('ring of levitation', r'ring of levitation', 'r'), ('levitation boots', r'levitation boots', 'w'),
 ('ring of teleport control', r'ring of teleport control', 'r'), ('ring of polymorph control', r'ring of polymorph control', 'r'),
 ('ring of regeneration', r'ring of regeneration', 'r'), ('ring of searching', r'ring of searching', 'r'),
 ('ring of warning', r'ring of warning', 'r'), ('ring of protection', r'ring of protection', 'r'),
 ('ring of conflict', r'ring of conflict', 'r'), ('ring of slow digestion', r'ring of slow digestion', 'r'),
 ('ring of fire resistance', r'ring of fire resistance', 'r'), ('ring of cold resistance', r'ring of cold resistance', 'r'),
 ('ring of shock resistance', r'ring of shock resistance', 'r'), ('ring of poison resistance', r'ring of poison resistance', 'r'),
 ('ring of increase damage', r'ring of increase damage', 'r'), ('ring of invisibility', r'ring of invisibility', 'r'),
 ('cloak of protection', r'cloak of protection', 'w'), ('cloak of displacement', r'cloak of displacement', 'w'),
 ('cloak of invisibility', r'cloak of invisibility', 'w'), ('elven boots', r'elven boots', 'w'),
 ('water walking boots', r'water walking boots', 'w'), ('jumping boots', r'jumping boots', 'w'),
 ('gauntlets of power', r'gauntlets of power', 'w'), ('helm of brilliance', r'helm of brilliance', 'w'),
 ('blindfold/towel', r'blindfold|towel', 'w'), ('oilskin cloak', r'oilskin cloak', 'w'), ('robe', r'\brobe\b', 'w'),
 ('crystal plate mail', r'crystal plate mail', 'w'), ('mithril', r'mithril', 'w'),
]
CT = [(t, re.compile(p, re.I), f) for t, p, f in TAGS]
def tags(items):
    s = set()
    for letter, text, flag in items:
        if not flag: continue
        for t, c, f in CT:
            if f == flag and c.search(text): s.add(t)
            elif f == 'w' and flag == 'w' and False: pass
        # wielded flag is 'h'; worn amulets are flag 'w'
    return sorted(s)
out = {}
for line in open(ledger):
    g = json.loads(line); snaps = []
    for pc in g['pieces']:
        p = os.path.join(snapdir, pc['f'].replace('.jsonl', '.snap.json'))
        if not os.path.exists(p): continue
        try: d = json.load(open(p))
        except Exception: continue
        for s in d:
            if s and s[0] != 'm' and len(s) == 5 and isinstance(s[4], list):
                snaps.append([s[0], s[1], s[2], s[3], tags(s[4])])
    snaps.sort(key=lambda r: r[0])
    out[g['name'] + '|' + g['start']] = dict(cls=g['cls'], role=g.get('role'), turns=g['turns'], snaps=snaps)
json.dump(out, open(outf, 'w'))
print(len(out), sum(len(v['snaps']) for v in out.values()))
