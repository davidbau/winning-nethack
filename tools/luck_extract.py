#!/usr/bin/env python3
"""Luck data per NAO dumplog: luck items carried (main pack and in containers), Luck attributes,
Sokoban rule record, gray-stone kinds.  usage: luck_extract.py DUMPLOG_DIR XLOG OUT_JSON"""
import glob, json, os, re, sys
dd, xlog, outf = sys.argv[1:4]
X = {}
for line in open(xlog, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: X[(r['name'], r['starttime'])] = r
def kind_of(r):
    a = r.get('achieveX', '')
    if r['death'] == 'ascended': return 'ascended'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20: return 'near'
    return None
LUCK = re.compile(r'luckstone|Heart of Ahriman|Orb of Fate|Tsurugi of Muramasa')
rows = []
for f in sorted(glob.glob(os.path.join(dd, '*.txt'))):
    b = os.path.basename(f)[:-4]; name, st = b.rsplit('.', 1)
    r = X.get((name, st))
    if not r: continue
    k = kind_of(r)
    if not k: continue
    t = open(f, errors='replace').read()
    inv = re.search(r'\nInventory:\n(.*?)(?:\n\n|\nContents of)', t, re.S)
    inv = [l.strip() for l in inv.group(1).split('\n')] if inv else []
    inv = [re.sub(r'^\S+ - ', '', l) for l in inv if ' - ' in l]
    cont = []
    for m in re.finditer(r'Contents of [^\n]*:\n(.*?)(?:\n\n|\Z)', t, re.S):
        cont += [l.strip() for l in m.group(1).split('\n')]
    att = re.search(r'Final Attributes:\n(.*?)\n\n', t, re.S)
    att = [l.strip() for l in att.group(1).split('\n')] if att else []
    soko = None
    m = re.search(r'You violated the special Sokoban rules ([^.]*)\.', t)
    if m: soko = {'once': 1, 'twice': 2, 'thrice': 3}.get(m.group(1), None) or int(re.match(r'(\d+)', m.group(1)).group(1))
    elif 'You did not violate any of the special Sokoban rules' in t: soko = 0
    rows.append(dict(name=name, start=st, kind=k, role=r.get('role'), turns=int(r['turns']),
        luck_inv=[l for l in inv if LUCK.search(l)], luck_cont=[l for l in cont if LUCK.search(l)],
        stones_other=[l for l in inv if re.search(r'touchstone|flint stone|loadstone|gray stone', l)],
        luck_att=[l for l in att if 'luck' in l.lower()], soko=soko,
        soko_entered='You entered Sokoban.' in t, soko_done='You completed Sokoban.' in t))
json.dump(rows, open(outf, 'w'))
print(len(rows))
