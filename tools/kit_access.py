"""Count games by where the hero carried an item in the final inventory.

Run with python3 tools/kit_access.py after populating data/dumplogs-all-scan/
as described in field_dump_facts.py. Each column counts games, never stacks.
"""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from field_dump_facts import sections

DATA = Path(__file__).resolve().parents[1] / 'data'
ITEMS = ('lizard corpse', 'unicorn horn', 'bag of holding', 'lembas wafer',
         'K-ration', 'potions? of full healing', 'wand of death',
         'wand of teleportation', 'ring of conflict')
COLUMNS = ('any', 'loose', 'packed_only', 'both', 'blessed')


def count_games():
    counts = defaultdict(Counter)
    for game in json.loads((DATA / 'kitskills-dump.json').read_text()):
        path = DATA / 'dumplogs-all-scan' / '{name}.{start}.txt'.format(**game)
        inventory = sections(path.read_text(errors='replace'))
        loose, packed = [[re.split(' named | called ', line)[0] for line in lines]
                         for lines in inventory]
        for item in ITEMS:
            pattern = re.compile(r'\b' + item + r's?\b')
            a = list(filter(pattern.search, loose))
            b = list(filter(pattern.search, packed))
            counts[item, game['kind']].update(
                any=bool(a or b), loose=bool(a), packed_only=bool(b and not a),
                both=bool(a and b), blessed=any('blessed ' in line for line in a + b))
    return counts


if __name__ == '__main__':
    print('item', 'group', *COLUMNS, sep='\t')
    for (item, group), counts in sorted(count_games().items()):
        print(item, group, *(counts[c] for c in COLUMNS), sep='\t')
