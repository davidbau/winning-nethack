"""brief/figures/rc-screen.svg (the nethackrc screen, same drawing as tools/fig_00.py) and
brief/figures/command-rates.svg (median per-account rates of commands, from data/cmds-rates-median.json)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
from brief_svgkit import rate_dots

src = open(os.path.join(HERE, 'fig_00.py')).read().replace("open('figures/rc-screen.svg', 'w')", f"open({os.path.join(ROOT, 'brief', 'figures', 'rc-screen.svg')!r}, 'w')")
exec(compile(src, 'fig_00.py', 'exec'), {'__file__': os.path.join(HERE, 'fig_00.py')})

d = json.load(open(os.path.join(ROOT, 'data', 'cmds-rates-median.json')))
def row(label, k):
    v = d[k]
    return (label, v['ascended'][0], v['near'][0], v['other'][0], v['ascended'][1], v['near'][1], v['other'][1])
rows = [row('travel (_)', 'travel'), row('farlook (;), any target', 'farlook'), row('farlook at an object on the floor', 'fl:floor_obj'),
        row('swap weapons (x)', 'swap'), row('begin two-weapon fighting', 'twoweap_on'), row('farlook at a priest', 'fl:priest'),
        row('name or call (#name)', 'callmon'), row('overview (#overview)', 'overview'), row('fire a volley', 'multishot')]
rows.sort(key=lambda r: -r[1])
open(os.path.join(ROOT, 'brief', 'figures', 'command-rates.svg'), 'w').write(
    rate_dots(rows, 'Commands ascenders use more', 'median of each account\'s rate; 45 ascender, 104 near-ascender and 170 ordinary-game accounts',
              note='Recordings are partial and ascender pieces come mostly from late game. No intervals: medians of per-account rates.'))
