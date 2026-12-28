#!/usr/bin/env python3
"""Reduce committed per-game data to the rows of the field charts.

usage: field_reduce.py            check: every reducible view equals what data/field/ holds
       field_reduce.py --print V  print the reduced rows of view V

Each reducer is a pure function of committed files, so the chart rows can be rebuilt with no corpus.
The inputs are:
  data/weapons-dump.json        per game: kind, role, spells, wielded weapons   (tools/weapons_dump.py)
  data/field-dump-facts.json    per game: potions held, left-handed             (tools/field_dump_facts.py)
Both cover the 383 ascended and 571 near-ascended NetHack 5.0.0 dumplogs. The charts use the 383 ascended.

Rows are [name, events, games, accounts, ...]. A game is one (account, start time). Events are 0 for
end-state views. Definitions follow data/field-notes.md. Row order is part of the result: it is the
order the page shows, and a tie is broken by first appearance with games taken in start-time order.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    return json.loads((ROOT / 'data' / name).read_text())


def ascended(rows):
    return sorted((r for r in rows if r['kind'] == 'ascended'), key=lambda r: int(r['start']))


def games_accounts(pairs):
    """pairs: (kind, game id, account) -> [name, 0, games, accounts] rows sorted by name."""
    g, a = defaultdict(set), defaultdict(set)
    for kind, game, account in pairs:
        g[kind].add(game)
        a[kind].add(account)
    return [[k, 0, len(g[k]), len(a[k])] for k in sorted(g)]


# ---- spells (end state: the Spells block of the dumplog) -------------------------------------------

def _spells(pred):
    return games_accounts(
        (s['name'], (r['name'], r['start']), r['name'])
        for r in ascended(load('weapons-dump.json')) for s in r['spells'] if pred(s))


def list_():
    """Spells on the final spell list, once per game. Includes forgotten ones and starting spells."""
    return _spells(lambda s: True)


def gone():
    """Spells whose retention reads '(gone)': known once, forgotten by the end."""
    return _spells(lambda s: s['ret'] == '(gone)')


def ready():
    """Spells still retained with a failure rate of at most 30%."""
    return _spells(lambda s: s['ret'] != '(gone)' and s['fail'] <= 30)


# ---- potions at the end (dumplog Inventory and Contents of ...) ------------------------------------

def _potions(pred):
    facts = ascended(load('field-dump-facts.json'))
    return games_accounts(
        (kind, (r['name'], r['start']), r['name'])
        for r in facts for kind, blessed, in_container in r['potions'] if pred(kind, blessed, in_container))


def pack():
    """Potion kinds held anywhere, containers included. One count per game."""
    return _potions(lambda kind, blessed, c: True)


def belt():
    """Potion kinds in the main inventory, containers excluded."""
    return _potions(lambda kind, blessed, c: not c)


def blessed():
    """Blessed potion kinds anywhere. Holy water counts as blessed."""
    return _potions(lambda kind, bl, c: bl or kind == 'holy water')


# ---- two weapons (dumplog: both hands wielded; the off hand follows handedness) ---------------------

def _dual():
    """Ascended two-weapon games as (main hand line, off hand line)."""
    facts = {(r['name'], r['start']): r for r in load('field-dump-facts.json')}
    out = []
    for r in ascended(load('weapons-dump.json')):
        if len(r['wield']) != 2:
            continue
        left = facts[(r['name'], r['start'])]['left_handed']
        main, off = ('left', 'right') if left else ('right', 'left')
        hand = {side: next(x for x in r['wield'] if f'wielded in {side} hand' in x) for side in (main, off)}
        out.append((hand[main], hand[off]))
    return out


def offhand():
    """Off hand weapon of the two-weapon ascenders: silver saber, or what else."""
    d = _dual()
    kinds = [('Silver saber', 'silver saber'), ('Katana', 'katana'), ('Long sword', 'long sword'), ('Silver spear', 'silver spear')]
    rows, left = [], list(d)
    for label, key in kinds:
        n = sum(key in off for _, off in left)
        rows.append([label, n, len(d)])
        left = [(m, off) for m, off in left if key not in off]
    rows.append(['Other (dagger, silver mace, crysknife, lance)', len(left), len(d)])
    return rows


def pair():
    """Main hand artifact among the games that carry a silver saber in the off hand."""
    c = Counter()
    for main, off in _dual():
        if 'silver saber' in off:
            c[re.search(r'([A-Z][A-Za-z]+(?: [A-Z][A-Za-z]+)?) \(wielded', main).group(1)] += 1
    total = sum(c.values())
    return [[k, v, total] for k, v in c.most_common()]


REDUCERS = {'list': list_, 'gone': gone, 'ready': ready, 'pack': pack, 'belt': belt, 'blessed': blessed,
            'offhand': offhand, 'pair': pair}


def stored():
    """The views as the committed per-chart files hold them."""
    out = {}
    for p in sorted((ROOT / 'data' / 'field').glob('*.json')):
        if p.name != 'manifest.json':
            out.update(json.loads(p.read_text()))
    return out


def main():
    if len(sys.argv) == 3 and sys.argv[1] == '--print':
        for row in REDUCERS[sys.argv[2]]():
            print(row)
        return 0
    held = stored()
    bad = 0
    for view, fn in REDUCERS.items():
        ok = fn() == held[view]
        bad += not ok
        print(('ok   ' if ok else 'DIFF ') + view)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
