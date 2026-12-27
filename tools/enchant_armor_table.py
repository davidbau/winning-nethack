#!/usr/bin/env python3
"""Armor table for the enchant-armor study: every armor object of NetHack 5.0 with slot, base AC, appearance, whether
it is magic (oc_magic, which matters for the enchant-armor formula) and whether erosion matters for it (material).
Parsed from nethack-c/upstream/include/objects.h.  The slot and AC logic is ac_gainers_table.py; this adds mgc and metal.
usage: enchant_armor_table.py OBJECTS_H OUT.json
Damageable materials (objclass.h is_damageable): iron, copper (rust/corrode), flesh..wood i.e. veggy, flesh, paper, cloth,
leather, wood (burn/rot), glass armor (crack).  Others (mithril, dragon hide, silver, bone, mineral, plastic) cannot be
erodeproofed: erosion_matters() / is_damageable() exclude them, so a wish for "fixed" has no effect on them."""
import json, re, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ac_gainers_table import split_args, AC_IDX, SLOT

DAMAGEABLE = {'IRON', 'COPPER', 'LEATHER', 'CLOTH', 'WOOD', 'VEGGY', 'FLESH', 'PAPER', 'GLASS'}


def main(src, out):
    t = re.sub(r'/\*.*?\*/', '', open(src).read(), flags=re.S)
    res = []
    for m in re.finditer(r'^(ARMOR|HELM|CLOAK|SHIELD|GLOVES|BOOTS|DRGN_ARMR)\(((?:[^()]|\([^()]*\))*)\)\s*,', t, flags=re.M):
        kind = m.group(1); a = split_args(m.group(2))
        name = a[0].strip('"'); desc = a[1].strip('"') if kind != 'DRGN_ARMR' else None
        if desc == 'NoDes':
            desc = None
        arg = int(a[AC_IDX[kind]])
        mgc = int(a[1] if kind == 'DRGN_ARMR' else a[3])
        metal = 'DRAGON_HIDE' if kind == 'DRGN_ARMR' else a[-3]
        if kind == 'ARMOR':
            slot = 'shirt' if name in ('Hawaiian shirt', 'T-shirt') or (m.group(2).find('ARM_SUIT') < 0 and m.group(2).find('ARM_SHIRT') >= 0) else 'body'
        elif kind == 'DRGN_ARMR':
            slot = 'body'
        else:
            slot = SLOT[kind]
        res.append({'name': name, 'desc': desc, 'slot': slot, 'ac': 10 - arg, 'magic': mgc, 'metal': metal,
                    'damageable': metal in DAMAGEABLE,
                    'elven': name.startswith('elven') or name == 'cornuthaum'})
    json.dump(res, open(out, 'w'), indent=0)
    print(len(res), 'armor objects; magic:', sum(r['magic'] for r in res), 'damageable:', sum(r['damageable'] for r in res))
    for r in res:
        if r['metal'] in ('MITHRIL', 'SILVER', 'BONE', 'MINERAL', 'PLASTIC', 'METAL', 'GEMSTONE') or r['slot'] == 'shirt':
            print(r['name'], r['metal'], r['damageable'])


if __name__ == '__main__':
    main(*sys.argv[1:3])
