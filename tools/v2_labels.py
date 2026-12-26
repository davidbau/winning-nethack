#!/usr/bin/env python3
"""Build labels.json for the rerun: [jsonl path, kind, account, 'name-start', role] in the old cmds/labels.json layout
(kind 'ascended' | 'near' | 'other'; 'other' = ordinary).  Cohort test comes from rawn.group_of (defeated_medusa,
entered_gehennom or maxlvl >= 20; the old brief_xlog test looked for 'killed_medusa', which never occurs).
usage: v2_labels.py RAWN_DIR ORD_DIRS(comma) OLD_LABELS.json OUT.json LINKDIR
The label path is a symlink LINKDIR/<piece id> (no .jsonl) to the piece file, so basenames match the old labels.
Pieces: every tty or curses piece of rawN, plus the ordinary pieces of the old labels found in the ordinary dirs."""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn
rawN, ords, oldf, out, linkdir = sys.argv[1:6]
os.makedirs(linkdir, exist_ok=True)
def link(fp):
    l = os.path.join(linkdir, os.path.basename(fp)[:-6])
    if os.path.lexists(l): os.remove(l)
    os.symlink(os.path.abspath(fp), l); return l
rawn.RAWN = rawN
KIND = {'ascended': 'ascended', 'near': 'near', 'ordinary': 'other'}
L = []
for e in rawn.iter_pieces(layouts=('tty', 'curses')):
    L.append([link(e['full_path']), KIND[e['group']], e['game'][0], '%s-%s' % tuple(e['game']), e['role']])
xl = {rawn.game_key(r): r for r in rawn.load_xlog()}
miss = collections.Counter(); moved = []
for p, k, a, g, role in json.load(open(oldf)):
    if k != 'other': continue
    b = os.path.basename(p) + '.jsonl'
    for d in ords.split(','):
        fp = os.path.join(d, b)
        if os.path.exists(fp):
            name, start = g.rsplit('-', 1)
            r = xl.get((name, start))
            grp = rawn.group_of(r) if r else None
            if grp != 'ordinary': moved.append((g, grp))
            L.append([link(fp), 'other', a, g, role]); break
    else:
        miss['no piece'] += 1
json.dump(L, open(out, 'w'))
print(len(L), collections.Counter(x[1] for x in L), 'ordinary missing:', dict(miss), 'ordinary pieces whose game is no longer ordinary:', moved[:10], len(moved))
