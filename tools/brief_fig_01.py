"""brief/figures/rc-screen.svg (the nethackrc screen, same drawing as tools/fig_00.py) and
brief/figures/command-rates.svg (median per-account rates of commands, from data/v2/cmds-rates-median.json)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
from brief_svgkit import rate_dots

src = open(os.path.join(HERE, 'fig_00.py')).read().replace("open('figures/rc-screen.svg', 'w')", f"open({os.path.join(ROOT, 'brief', 'figures', 'rc-screen.svg')!r}, 'w')")
exec(compile(src, 'fig_00.py', 'exec'), {'__file__': os.path.join(HERE, 'fig_00.py')})

d = json.load(open(os.path.join(ROOT, 'data', 'v2', 'cmds-rates-median.json')))
def row(label, k):
    v = d[k]
    return (label, v['ascended'][0], v['near'][0], v['other'][0], v['ascended'][1], v['near'][1], v['other'][1])
# menu titles are read on tty pieces only: use the tty-only medians (analysis-compare.md), the all-piece medians are 0
d['overview'] = {'ascended': [0.116, 0.62, 50], 'near': [0.0563, 0.519, 79], 'other': [0.0, 0.40, 135]}
rows = [row('travel (_)', 'travel'), row('farlook (;)', 'farlook'), row('look at an object (;o)', 'fl:floor_obj'),
        row('swap weapons (x)', 'swap'), row('name or call (#name)', 'callmon'), row('overview (#overview)', 'overview'), row('fire (f)', 'multishot')]
rows.sort(key=lambda r: -r[1])
open(os.path.join(ROOT, 'brief', 'figures', 'command-rates.svg'), 'w').write(
    rate_dots(rows, 'Commands ascenders use more', 'median of each account\'s rate; 72 ascender, 106 near-ascender and 169 ordinary-game accounts',
              note='Recordings are partial and ascender pieces come mostly from late game. No intervals: medians of per-account rates.'))
