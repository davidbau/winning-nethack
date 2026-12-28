#!/usr/bin/env python3
"""Monster level, speed and difficulty from nethack-c upstream include/monsters.h (5.0).

usage: monster_stats.py MONSTERS_H OUT.json   -> {name: {"level", "speed", "difficulty", "sym"}}
Female and male name variants (NAMS) map to the same row.
"""
import json, re, sys

ENTRY = re.compile(r'MON\((NAMS?\([^)]*\)),\s*(S_\w+),\s*LVL\((-?\d+),\s*(\d+),.*?,\s*(\d+),\s*(?:HI_\w+|CLR_\w+|NO_COLOR),\s*\w+\)', re.S)


def main(src, out):
    text = open(src).read()
    res = {}
    for m in ENTRY.finditer(text):
        names = re.findall(r'"([^"]+)"', m.group(1))
        row = {'sym': m.group(2), 'level': int(m.group(3)), 'speed': int(m.group(4)), 'difficulty': int(m.group(5))}
        for n in names:
            res.setdefault(n, row)
    json.dump(res, open(out, 'w'), indent=0, sort_keys=True)
    print(len(res), 'names')


if __name__ == '__main__':
    main(*sys.argv[1:])
