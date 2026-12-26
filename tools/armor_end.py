#!/usr/bin/env python3
"""End-of-game worn armor and wielded weapon, with enchantment, from dumplogs (ascenders vs deep non-ascenders)."""
import os, re, sys, json, collections, statistics, random
sys.path.insert(0, os.path.dirname(__file__))
from armor_lib import *
DL = sys.argv[1]; XLOG = sys.argv[2]
cls = {}
for line in open(XLOG, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' not in r: continue
    ach = set(a for a in r.get('achieveX', '').split(',') if a)
    asc = r.get('death') == 'ascended'
    near = (not asc) and ('defeated_medusa' in ach or 'entered_gehennom' in ach or int(r.get('maxlvl', 0)) >= 20)
    cls[(r['name'], r['starttime'])] = ('asc' if asc else 'near' if near else 'other', r)
G = []
for fn in os.listdir(DL):
    m = re.match(r'^(.*)\.(\d{9,10})\.txt$', fn)
    if not m or (m.group(1), m.group(2)) not in cls: continue
    c, r = cls[(m.group(1), m.group(2))]
    if c == 'other': continue
    txt = open(os.path.join(DL, fn), errors='replace').read()
    inv = txt.split('Inventory:')[1].split('\n\n')[0] if 'Inventory:' in txt else ''
    worn = {}; wep = None; alt = None
    for l in inv.split('\n'):
        mm = re.match(r'^\s+([A-Za-z]) - (.*)$', l)
        if not mm: continue
        it = mm.group(2)
        if '(being worn)' in it:
            s = slot_of(it)
            if s and s not in ('amulet', 'ring', 'eyes'):
                worn.setdefault(s, []).append({'n': base(it), 'e': enchant(it), 'b': buc(it), 'p': proofed(it), 'g': greased(it), 'raw': it})
        elif re.search(r'\((?:weapon in|wielded in|wielded)[^)]*\)', it) and 'alternate' not in it:
            wep = {'n': base(it), 'e': enchant(it), 'b': buc(it), 'raw': it}
        elif 'alternate weapon' in it:
            alt = {'n': base(it), 'e': enchant(it), 'raw': it}
    G.append({'name': m.group(1), 'start': m.group(2), 'cls': c, 'role': r['role'], 'maxlvl': int(r['maxlvl']), 'turns': int(r['turns']),
              'worn': worn, 'wep': wep, 'alt': alt})
json.dump(G, open(sys.argv[3], 'w'))
print(len(G), collections.Counter(g['cls'] for g in G))
