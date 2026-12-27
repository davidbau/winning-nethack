#!/usr/bin/env python3
"""Per-game facts from the NAO dumplogs that the field charts need and no other committed file holds.

usage: field_dump_facts.py DUMPLOG_DIR [OUT_JSON]      (default OUT data/field-dump-facts.json)

DUMPLOG_DIR holds one NAO dumplog per game, NAME.STARTTIME.txt, for the 383 ascended and 571
near-ascended games listed in data/kitskills-dump.json (tools/kitskills_dump.py makes that list from the
dumplog archive and the NAO xlogfile). The directory used for the committed numbers is the
(git-ignored) data/dumplogs-all-scan/.

One row per game, in kitskills-dump.json order:
  name, start, kind        as in kitskills-dump.json
  left_handed              "You were left-handed" in Final Attributes (dumplog attributes)
  potions                  sorted unique [kind, blessed, in_container]. kind is the identified type
                           ("healing", "holy water", ...) with any ' named ...' call removed.
                           blessed is 1 for a line that says "blessed". in_container is 1 for a line
                           under a "Contents of ..." heading, 0 for the Inventory list.
Reduced into chart rows by tools/field_reduce.py.
"""
import json
import os
import re
import sys

POTION = re.compile(r'^\s+(?:[A-Za-z] - )?(?:an? |\d+ |the )?(.*?)potions? of (.+?)(?: \(.*\))?$')


def sections(text):
    """Inventory lines and the lines under every 'Contents of' heading."""
    inv, cont, mode = [], [], None
    for line in text.split('\n'):
        if line.startswith('Inventory:'):
            mode = 'inv'
            continue
        if line.startswith('Contents of'):
            mode = 'cont'
            continue
        if line and not line.startswith(' '):
            mode = None
            continue
        if mode == 'inv':
            inv.append(line)
        elif mode == 'cont':
            cont.append(line)
    return inv, cont


def potions(lines, in_container):
    out = set()
    for line in lines:
        m = POTION.match(line)
        if m:
            kind = re.sub(r' named .*$', '', m.group(2))
            out.add((kind, int('blessed' in m.group(1).split()), in_container))
    return out


def main():
    dumps = sys.argv[1]
    outf = sys.argv[2] if len(sys.argv) > 2 else 'data/field-dump-facts.json'
    games = json.load(open('data/kitskills-dump.json'))
    rows = []
    for g in games:
        path = os.path.join(dumps, f"{g['name']}.{g['start']}.txt")
        text = open(path, errors='replace').read()
        inv, cont = sections(text)
        pots = sorted(potions(inv, 0) | potions(cont, 1))
        rows.append(dict(name=g['name'], start=g['start'], kind=g['kind'],
                         left_handed=int('You were left-handed' in text),
                         potions=[list(p) for p in pots]))
    json.dump(rows, open(outf, 'w'), separators=(',', ':'))
    print(len(rows), 'games ->', outf)


if __name__ == '__main__':
    main()
