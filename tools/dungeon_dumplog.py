"""Branch route of every ascender from the dumplog 'Major events' and dungeon overview.

usage: dungeon_dumplog.py DUMPLOG_DIR XLOG OUT_JSON
Per game: first-entry turns for the Mines (M), Mine Town (T), Mines' End luckstone (E), Sokoban entry (S),
Sokoban last level done / prize (P), deepest Mines level reached (overview), Mines top level, branch level.
"""
import os, re, sys, json, glob

DL, XL, OUT = sys.argv[1:4]
x = {}
for line in open(XL, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: x[(r['name'], r['starttime'])] = r
games = []
for f in sorted(glob.glob(DL + '/*.txt')):
    m = re.match(r'(.+)\.(\d{9,10})\.txt$', os.path.basename(f))
    if not m: continue
    r = x.get((m.group(1), m.group(2)))
    if not r or r['death'] != 'ascended': continue
    t = open(f, errors='replace').read()
    ev = {}
    soko_done = []
    for ln in t.split('\n'):
        mm = re.match(r'\s*(\d+): (.*)$', ln)
        if not mm: continue
        tu, s = int(mm.group(1)), mm.group(2)
        def first(k):
            if k not in ev: ev[k] = tu
        if s == 'entered the Gnomish Mines': first('M')
        elif s == 'reached Mine Town': first('T')
        elif s == "acquired the Mines' End luckstone": first('E')
        elif s == 'entered Sokoban': first('S')
        elif re.match(r'completed \d+(st|nd|rd|th) Sokoban level', s): soko_done.append(tu)
        elif s.startswith('acquired the Sokoban'): first('P')
        elif s == 'entered the Bigroom': first('B')
        elif re.match(r'entered Home 1, the Quest', s): first('Q')
        elif s == 'killed Medusa': first('Med')
    d = dict(file=os.path.basename(f), name=m.group(1), start=m.group(2), role=r['role'], turns=int(r['turns']), ev=ev, soko_done=soko_done)
    mo = re.search(r'The Gnomish Mines: levels (\d+) to (\d+)', t)
    if mo: d['mines_top'], d['mines_max'] = int(mo.group(1)), int(mo.group(2))
    lvl = None
    for ln in t.split('\n'):
        mm = re.match(r'\s+Level (\d+):', ln)
        if mm: lvl = int(mm.group(1))
        if 'Stairs down to The Gnomish Mines' in ln: d['branch'] = lvl
        if 'Stairs up to Sokoban' in ln: d['soko_level'] = lvl
        if re.match(r'\s+Oracle of Delphi', ln): d['oracle'] = lvl
    games.append(d)
json.dump(games, open(OUT, 'w'))
print(len(games), 'ascender dumplogs')
