#!/usr/bin/env python3
"""Armor vocabulary from objects.h: name, appearance, slot, base cost.  usage: armorbuy_vocab.py OUT.json"""
import os
import re, json, sys
nethack_root = os.environ.get('NETHACK_ROOT') or os.path.abspath(os.path.join(
    os.path.dirname(__file__), '../../teleport/maud/nethack-c/upstream'))
SRC = os.path.join(nethack_root, 'include/objects.h')
txt = open(SRC).read()
# join each macro call (up to the closing sn) into one string
calls = re.findall(r'^(HELM|CLOAK|SHIELD|GLOVES|BOOTS|ARMOR|DRGN_ARMR)\(((?:[^;]|\n)*?)\),\n', txt, re.M)
IDX = {'HELM': 6, 'CLOAK': 6, 'GLOVES': 6, 'BOOTS': 6, 'SHIELD': 7, 'ARMOR': 7}
SLOT = {'HELM': 'helm', 'CLOAK': 'cloak', 'GLOVES': 'gloves', 'BOOTS': 'boots', 'SHIELD': 'shield'}
out = []
for kind, body in calls:
    body = re.sub(r'/\*.*?\*/', '', body, flags=re.S)
    m = re.match(r'\s*"([^"]+)"\s*,\s*("([^"]*)"|NoDes)\s*,(.*)', body, re.S)
    if not m: continue
    name, desc, rest = m.group(1), m.group(3), m.group(4)
    f = [x.strip() for x in rest.replace('\n', ' ').split(',')]
    if kind == 'DRGN_ARMR':
        # DRGN_ARMR(name,mgc,power,cost,ac,color,snam)
        cost = int(f[2]) if f[2].isdigit() else 0
        slot = 'body'
    else:
        try: cost = int(f[IDX[kind]])
        except Exception: cost = 0
        if kind == 'ARMOR':
            slot = 'shirt' if 'ARM_SHIRT' in rest else 'body'
        else: slot = SLOT[kind]
    out.append({'name': name, 'desc': desc, 'slot': slot, 'cost': cost})
json.dump(out, open(sys.argv[1], 'w'), indent=0)
print(len(out), 'armor kinds')
for o in out[:60]: print(o)
