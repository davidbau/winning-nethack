#!/usr/bin/env python3
"""Fountain and sink use rows (the five rows of the fountains figure) for one group of the units file made by optional_fs.py.
usage: ordinary_fs_tables.py UNITS.json OUT.json KIND [KIND ...]      KIND = ascended, near or ordinary (several kinds are pooled as units)
Same rules as v2_optional_fs_analyze.py: cells counted only if the glyph was seen on at least 8 distinct game turns and the Dlvl is known;
share = cells with the property / cells; 90% interval = 5th to 95th percentile of 1,200 resamples of games (random.seed(4)).
Rows: fountain cell walked onto, cell used at all (quaff, dip or a result message), dipped into, quaffed from; sink cell used.
Also per game: share of games that saw a fountain and used one, and the dip-prompt item classes (as tools/brief_fig_04.py)."""
import collections, json, random, re, sys
random.seed(4)
UNITS, OUT = sys.argv[1:3]; KINDS = sys.argv[3:]
D = json.load(open(UNITS)); U = [u for u in D['units'] if u['nT'] >= 8 and u['d'] is not None and u['kind'] in KINDS]
def ci(S, pred):
    by = collections.defaultdict(list)
    for u in S: by[u['game']].append(u)
    accs = list(by); out = []
    for _ in range(1200):
        pick = [u for a in random.choices(accs, k=len(accs)) for u in by[a]]
        if pick: out.append(sum(1 for u in pick if pred(u)) / len(pick))
    out.sort()
    return (out[int(.05 * len(out))], out[int(.95 * len(out))]) if out else (0, 0)
def row(S, pred):
    k = sum(1 for u in S if pred(u)); n = len(S); lo, hi = ci(S, pred)
    return dict(k=k, n=n, pct=round(100 * k / n, 1), lo=round(100 * lo, 1), hi=round(100 * hi, 1), games=len({u['game'] for u in S}))
F = [u for u in U if u['feat'] == 'fountain']; S = [u for u in U if u['feat'] == 'sink']
R = {'kinds': KINDS,
     'walked': row(F, lambda u: u['walked']), 'used': row(F, lambda u: bool(u['inter'])), 'dipped': row(F, lambda u: 'dip' in u['inter']),
     'quaffed': row(F, lambda u: 'quaff' in u['inter']), 'sink_used': row(S, lambda u: bool(u['inter']))}
# by depth: the same rows in the Dlvl bands the figure's other panels use (strong players meet more of their fountains deep)
R['by_dlvl'] = {}
for lab, lo, hi in (('1-4', 1, 4), ('5-9', 5, 9), ('10+', 10, 99)):
    Fb = [u for u in F if lo <= u['d'] <= hi]
    R['by_dlvl'][lab] = {r: row(Fb, p) for r, p in (('walked', lambda u: u['walked']), ('used', lambda u: bool(u['inter'])), ('dipped', lambda u: 'dip' in u['inter'])) } if Fb else None
# accounts and per game
R['fountain_cells_accounts'] = len({u['game'] for u in F})   # 'game' is the account name in optional_fs.py units
gi = collections.defaultdict(bool)
for u in F: gi[(u['game'], u['start'])] |= bool(u['inter'])
R['per_game_used'] = dict(k=sum(gi.values()), n=len(gi))
per_game_walk = collections.defaultdict(bool)
for u in F: per_game_walk[(u['game'], u['start'])] |= u['walked']
R['per_game_walked'] = dict(k=sum(per_game_walk.values()), n=len(per_game_walk))
# what gets dipped: distinct dip prompts per cell, classed as brief_fig_04.classify
def classify(p):
    s = p.lower()
    if 'long sword' in s: return 'long sword'
    if 'potion' in s: return 'potion'
    if 'scroll' in s: return 'scroll'
    if 'spellbook' in s: return 'spellbook'
    if '(being worn)' in s or 'cloak' in s or 'boots' in s or 'helm' in s or 'gloves' in s or 'shield' in s: return 'armor'
    if 'ring' in s or 'amulet' in s: return 'ring or amulet'
    if 'weapon in' in s or 'katana' in s or 'dagger' in s or 'sword' in s or 'axe' in s: return 'other weapon'
    return 'other'
cnt = collections.Counter()
for u in D['units']:
    if u['feat'] != 'fountain' or u['kind'] not in KINDS: continue
    seen = set()
    for t in u['texts']:
        m = re.match(r'Dip (.*) into the fountain\?', t)
        if m:
            key = re.sub(r'\d+', 'N', m.group(1))
            if key in seen: continue
            seen.add(key); cnt[classify(m.group(1))] += 1
R['dip_classes'] = dict(cnt)
json.dump(R, open(OUT, 'w'), indent=1)
print(json.dumps(R))
