#!/usr/bin/env python3
"""Weapons, skills and spells from the dumplogs (ascenders vs near-ascenders).
usage: weapons_dump.py [DUMPLOG_DIR]  -> data/weapons-dump.json (default dir data/weapons-scan/dumplogs)
Kind/role/skills come from data/kitskills-dump.json (tools/kitskills_dump.py); spells and the wielded weapon are parsed here."""
import json, re, os
rows = json.load(open('data/kitskills-dump.json'))
import sys
D = sys.argv[1] if len(sys.argv) > 1 else 'data/weapons-scan/dumplogs'
out = []
for r in rows:
    f = f"{D}/{r['name']}.{r['start']}.txt"
    t = open(f, errors='replace').read()
    sp = []
    m = re.search(r'\nSpells:\n(.*?)\n\n', t, re.S)
    if m:
        for l in m.group(1).split('\n')[1:]:
            q = re.match(r'\s*(.+?)\s+(\d)\s+(\w[\w ]*?)\s+(\d+)%\s+(.*)$', l)
            if q: sp.append(dict(name=q.group(1), lvl=int(q.group(2)), cat=q.group(3).strip(), fail=int(q.group(4)), ret=q.group(5).strip()))
    wield = [i for i in r['inv'] if re.search(r'\((weapon in (right )?hand|weapon in hands|wielded|weapon in left hand)', i) or 'weapon in' in i]
    alt = [i for i in r['inv'] if 'alternate weapon' in i]
    quiv = [i for i in r['inv'] if 'at the ready' in i]
    out.append(dict(name=r['name'], start=r['start'], kind=r['kind'], role=r['role'], turns=r['turns'], skills=r['skills'], spells=sp,
                    wield=wield, alt=alt, quiver=quiv, attrs=r['attrs']))
json.dump(out, open('data/weapons-dump.json', 'w'))
print(len(out), sum(1 for o in out if o['spells']), sum(1 for o in out if o['wield']))
