"""brief/figures/rc-screen.svg (the nethackrc screen, same drawing as tools/fig_00.py) and
brief/figures/command-rates.svg (median per-account rates of commands, from data/v2/cmds-rates-median.json)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
from brief_svgkit import rate_dots

src = open(os.path.join(HERE, 'fig_00.py')).read().replace("open('figures/rc-screen.svg', 'w')", f"open({os.path.join(ROOT, 'brief', 'figures', 'rc-screen.svg')!r}, 'w')")
exec(compile(src, 'fig_00.py', 'exec'), {'__file__': os.path.join(HERE, 'fig_00.py')})

d = json.load(open(os.path.join(ROOT, 'data', 'v2', 'cmds-rates.json')))['rows']
def row(label, k):
    v = d[k]
    return (label, v['ascended']['rate'], v['ascended']['rate'], v['other']['rate'], 0, 0, 0)
# pooled rate: all uses divided by all observed turns. Swap, fire and overview are shown although ascenders are not clearly above ordinary games
# on them (swap 1.7 vs 1.9; ranges overlap; overview menus are unreadable in curses pieces, so its rates are low for everyone).
rows = [row('travel (_)', 'cmd:travel'), row('farlook (;)', 'cmd:farlook'), row('look at an object (;o)', 'farlook:floor_obj'),
        row('swap weapons (x)', 'cmd:swap'), row('name or call (#name)', 'cmd:callmon'), row('fire (f)', 'cmd:multishot'), row('overview (^O)', 'cmd:overview'), row('two-weapon fighting (X)', 'cmd:twoweap_on')]
rows.sort(key=lambda r: -r[1])
open(os.path.join(ROOT, 'brief', 'figures', 'command-rates.svg'), 'w').write(
    rate_dots(rows, 'Commands ascenders use more', 'uses per 1,000 turns, 72 ascender and 169 ordinary-game accounts',
              note='Pooled over all observed turns.', near=False, vmax=40, axis='uses per 1,000 turns (average)'))
