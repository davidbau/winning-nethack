#!/usr/bin/env python3
"""Build data/ac-gainers-armor.json: every armor object of NetHack 5.0 with slot, base AC and appearance,
parsed from nethack-c/upstream/include/objects.h (the ARMOR/HELM/CLOAK/SHIELD/GLOVES/BOOTS/DRGN_ARMR
macros; the 'ac' argument there is 10 minus the real AC value, a_ac = 10 - arg).
usage: ac_gainers_table.py OBJECTS_H OUT.json
"""
import json, re, sys

SLOT = {'HELM': 'helm', 'CLOAK': 'cloak', 'SHIELD': 'shield', 'GLOVES': 'gloves', 'BOOTS': 'boots'}
AC_IDX = {'ARMOR': 10, 'HELM': 9, 'CLOAK': 9, 'GLOVES': 9, 'BOOTS': 9, 'SHIELD': 10, 'DRGN_ARMR': 4}


def split_args(s):
    out, depth, cur, q = [], 0, '', False
    for ch in s:
        if ch == '"':
            q = not q
        if not q and ch in '([':
            depth += 1
        if not q and ch in ')]':
            depth -= 1
        if ch == ',' and depth == 0 and not q:
            out.append(cur.strip()); cur = ''
        else:
            cur += ch
    out.append(cur.strip())
    return out


def main(src, out):
    t = open(src).read()
    t = re.sub(r'/\*.*?\*/', '', t, flags=re.S)
    res = []
    for m in re.finditer(r'^(ARMOR|HELM|CLOAK|SHIELD|GLOVES|BOOTS|DRGN_ARMR)\(((?:[^()]|\([^()]*\))*)\)\s*,', t, flags=re.M):
        kind = m.group(1); a = split_args(m.group(2))
        name = a[0].strip('"'); desc = a[1].strip('"') if kind != 'DRGN_ARMR' else None
        if desc == 'NoDes':
            desc = None
        arg = int(a[AC_IDX[kind]])
        if kind == 'ARMOR':
            slot = 'body'
            if name in ('Hawaiian shirt', 'T-shirt'):
                slot = 'shirt'
            if m.group(2).find('ARM_SUIT') < 0 and m.group(2).find('ARM_SHIRT') >= 0:
                slot = 'shirt'
        elif kind == 'DRGN_ARMR':
            slot = 'body'
        else:
            slot = SLOT[kind]
        res.append({'name': name, 'desc': desc, 'slot': slot, 'ac': 10 - arg})
    json.dump(res, open(out, 'w'), indent=0)
    print(len(res), 'armor objects')
    for r in res:
        print(r)


if __name__ == '__main__':
    main(*sys.argv[1:3])
