#!/usr/bin/env python3
"""End-of-game worn armor from dumplogs: erodeproofing, grease, blessing and enchantment by slot (questions 3 and 4).

usage: enchant_armor_end.py DUMPLOG_DIR XLOG OUT.json
Games are the book cohort's (1,000+ turns, account caps as in enchant_armor_plan.py).  Class: 'asc' ascended; 'near' not
ascended and (Medusa defeated, Gehennom entered or deepest level 20+); 'other' the rest (ordinary games that have a
dumplog).  A piece is proofed when the item text has rustproof / fireproof / corrodeproof / rotproof / tempered / fixed
(objnam.c: the word shows when the erodeproof flag is known, which the final disclosure makes true).  Only pieces
that erosion can touch (erosion_matters / is_damageable: iron, copper, cloth, leather, wood, glass) count in the
'damageable' tables: a dragon scale mail, mithril coat or shield of reflection can carry the flag (the confused scroll sets
it on any armor) but gains nothing from it.  Oilskin cloaks are left out of the damageable tables as well."""
import collections, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import enchant_armor_lib as E

SLOTS = E.SLOTS


def classes(xlog):
    rows = []
    for line in open(xlog, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'name' in r and 'starttime' in r and 'turns' in r:
            rows.append(r)
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    cls = {}
    for r in rows:
        if r['name'] in skip or int(r['turns']) < 1000:
            continue
        ach = set(a for a in r.get('achieveX', '').split(',') if a)
        asc = r.get('death') == 'ascended'
        near = (not asc) and ('defeated_medusa' in ach or 'entered_gehennom' in ach or int(r.get('maxlvl', 0)) >= 20)
        cls[(r['name'], r['starttime'])] = ('asc' if asc else 'near' if near else 'other', r)
    return cls


def parse(txt):
    inv = txt.split('Inventory:')[1].split('\n\n')[0] if 'Inventory:' in txt else ''
    worn = []
    for l in inv.split('\n'):
        mm = re.match(r'^\s+([A-Za-z]) - (.*)$', l)
        if not mm or '(being worn)' not in mm.group(2):
            continue
        it = mm.group(2)
        sl, row = E.armor_info(it)
        if sl is None:
            continue
        low = it.lower()
        worn.append({'slot': sl, 'raw': it[:90], 'name': row['name'] if row else None,
                     'damageable': bool(row and row['damageable'] and row['name'] != 'oilskin cloak'),
                     'magic': row['magic'] if row else None, 'elven': bool(row and row['elven']),
                     'proof': bool(E.PROOF_RE.search(low)), 'greased': 'greased' in low,
                     'blessed': bool(re.match(r'^(?:an?|the)\s+blessed', low)), 'cursed': bool(re.match(r'^(?:an?|the)\s+cursed', low)),
                     'ench': E.enchant_of(it), 'eroded': bool(re.search(r'\b(?:rusty|corroded|burnt|rotted)\b', low))})
    return worn


def main(dl, xlog, out):
    cls = classes(xlog)
    games = []
    for fn in sorted(os.listdir(dl)):
        m = re.match(r'^(.*)\.(\d{9,10})\.txt$', fn)
        if not m or (m.group(1), m.group(2)) not in cls:
            continue
        c, r = cls[(m.group(1), m.group(2))]
        worn = parse(open(os.path.join(dl, fn), errors='replace').read())
        games.append({'name': m.group(1), 'start': m.group(2), 'cls': c, 'role': r['role'], 'turns': int(r['turns']),
                      'maxlvl': int(r.get('maxlvl', 0)), 'worn': worn})
    json.dump(games, open(out, 'w'), separators=(',', ':'))
    print(len(games), collections.Counter(g['cls'] for g in games))


if __name__ == '__main__':
    main(*sys.argv[1:4])
