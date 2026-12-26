"""Route patterns of the 383 ascenders between the Mines and Sokoban, from tools/dungeon_dumplog.py output.

usage: dungeon_paths.py DD_JSON data/dungeon-paths.json data/dungeon-paths.md
"""
import sys, json, statistics as st, collections

G = json.load(open(sys.argv[1]))
N = len(G)
med = lambda v: int(round(st.median(v), -1)) if v else None
q = lambda v: [int(round(x, -1)) for x in st.quantiles(v, n=4)] if len(v) > 3 else None

CATS = [
    ('bottom_first', "Mines to the bottom, then Sokoban"),
    ('soko_prize_first', "Minetown, Sokoban to the prize, then the Mines' bottom"),
    ('interleave', "Minetown, part of Sokoban, the Mines' bottom, back to finish Sokoban"),
    ('soko_before_town', "Sokoban before Minetown"),
    ('no_stone', "No luckstone taken at the bottom"),
    ('other', "Other"),
]
def cat(e):
    if 'S' not in e or 'T' not in e: return 'other'
    if 'E' not in e: return 'no_stone'
    if e['S'] < e['T']: return 'soko_before_town'
    if e['E'] < e['S']: return 'bottom_first'
    if 'P' in e and e['P'] < e['E']: return 'soko_prize_first'
    return 'interleave'

by = collections.defaultdict(list)
for g in G: by[cat(g['ev'])].append(g)
out = dict(n=N, categories={})
for k, lab in CATS:
    gs = by[k]
    if not gs: continue
    ent = dict(label=lab, n=len(gs), share=round(100 * len(gs) / N, 1))
    for ev in 'MTSEP':
        v = [g['ev'][ev] for g in gs if ev in g['ev']]
        ent['med_' + ev] = med(v); ent['n_' + ev] = len(v)
    out['categories'][k] = ent

ev = lambda g: g['ev']
def cnt(f): return sum(1 for g in G if f(ev(g)))
allm = {}
for k in 'MTSEPQ':
    v = [g['ev'][k] for g in G if k in g['ev']]
    allm[k] = dict(n=len(v), median=med(v), quartiles=q(v))
out['overall'] = allm
out['facts'] = dict(
    mines_entered=cnt(lambda e: 'M' in e),
    sokoban_before_mines=cnt(lambda e: 'S' in e and 'M' in e and e['S'] < e['M']) + cnt(lambda e: 'S' in e and 'M' not in e),
    sokoban_before_minetown=cnt(lambda e: 'S' in e and 'T' in e and e['S'] < e['T']),
    sokoban_before_luckstone=cnt(lambda e: 'S' in e and 'E' in e and e['S'] < e['E']),
    luckstone_before_sokoban=cnt(lambda e: 'S' in e and 'E' in e and e['E'] < e['S']),
    luckstone_taken=cnt(lambda e: 'E' in e),
    returned_to_mines_after_sokoban=cnt(lambda e: 'S' in e and (('E' in e and e['E'] > e['S']) or ('T' in e and e['T'] > e['S']))),
    prize_before_luckstone=cnt(lambda e: 'P' in e and 'E' in e and e['P'] < e['E']),
    luckstone_before_prize=cnt(lambda e: 'P' in e and 'E' in e and e['E'] < e['P']),
)
dep = collections.Counter()
for g in G:
    if 'mines_top' in g: dep[g['mines_max'] - g['mines_top'] + 1] += 1
out['facts']['mines_levels_reached'] = {str(k): v for k, v in sorted(dep.items())}
out['facts']['mines_bottom_depth_reached'] = sum(v for k, v in dep.items() if k >= 8)
out['facts']['mines_with_overview'] = sum(dep.values())
out['facts']['branch_level'] = {str(k): v for k, v in sorted(collections.Counter(g['branch'] for g in G if 'branch' in g).items())}
out['facts']['sokoban_level_minus_oracle'] = dict(collections.Counter(g['soko_level'] - g['oracle'] for g in G if 'soko_level' in g and 'oracle' in g))
out['facts']['median_turns_mines_entry_to_minetown'] = med([g['ev']['T'] - g['ev']['M'] for g in G if 'T' in g['ev'] and 'M' in g['ev']])
out['facts']['median_turns_minetown_to_sokoban'] = med([g['ev']['S'] - g['ev']['T'] for g in G if 'S' in g['ev'] and 'T' in g['ev'] and g['ev']['S'] > g['ev']['T']])
json.dump(out, open(sys.argv[2], 'w'), indent=1)

L = ['# Dungeon routes of the ascenders', '',
     f'{N} ascender dumplogs (first-entry turns from the Major events list; Mines depth from the dungeon overview). '
     "Sokoban's entrance is the level just below the Oracle in all %d games where both are listed." % sum(out['facts']['sokoban_level_minus_oracle'].values()), '',
     '## Route patterns', '', '| pattern | games | share | Mines | Minetown | Sokoban | luckstone | prize |', '|---|---|---|---|---|---|---|---|']
for k, c in out['categories'].items():
    L.append(f"| {c['label']} | {c['n']} | {c['share']}% | {c['med_M']} | {c['med_T']} | {c['med_S']} | {c['med_E']} | {c['med_P']} |")
L += ['', 'Medians are first-entry turns in that pattern.', '', '## All ascenders', '']
for k, nm in dict(M='entered the Mines', T='reached Minetown', S='entered Sokoban', E="Mines' End luckstone", P='Sokoban prize', Q='entered the Quest').items():
    a = allm[k]; L.append(f"- {nm}: {a['n']} games, median turn {a['median']}, quartiles {a['quartiles']}")
L += ['', '## Facts', ''] + [f'- {k}: {v}' for k, v in out['facts'].items()]
open(sys.argv[3], 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
