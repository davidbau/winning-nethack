"""brief/figures/rc-screen.svg (the nethackrc screen, same drawing as tools/fig_00.py) and
brief/figures/command-rates.svg (median per-account rates of commands, from data/v2/cmds-rates-median.json)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
from brief_svgkit import rate_dots

src = open(os.path.join(HERE, 'fig_00.py')).read().replace("open('figures/rc-screen.svg', 'w')", f"open({os.path.join(ROOT, 'brief', 'figures', 'rc-screen.svg')!r}, 'w')")
exec(compile(src, 'fig_00.py', 'exec'), {'__file__': os.path.join(HERE, 'fig_00.py')})

dm = json.load(open(os.path.join(ROOT, 'data', 'v2', 'cmds-rates-median.json')))
dp = json.load(open(os.path.join(ROOT, 'data', 'v2', 'cmds-rates.json')))['rows']
# menu titles are read on tty pieces only: use the tty-only medians (analysis-compare.md); the all-piece medians are 0
dm['overview'] = {'ascended': [0.116, 0.62, 50], 'near': [0.0563, 0.519, 79], 'other': [0.0, 0.40, 135]}
def med(label, k):
    v = dm[k]; return (label, v['ascended'][0], v['ascended'][0], v['other'][0], 0, 0, 0)
def avg(label, k):
    v = dp[k]; return (label, v['ascended']['rate'], v['ascended']['rate'], v['other']['rate'], 0, 0, 0)
# median account for every command used by most accounts; two-weapon fighting is used by under half of accounts, so its median is 0
# and it shows the pooled average (all uses / all observed turns: 0.96 vs 0.01).
rows = [med('travel (_)', 'travel'), med('farlook (;)', 'farlook'), med('look at an object (;o)', 'fl:floor_obj'),
        med('swap weapons (x)', 'swap'), med('name or call (#name)', 'callmon'), med('overview (^O)', 'overview'),
        med('fire (f)', 'multishot'), avg('two-weapon fighting (X)*', 'cmd:twoweap_on')]
rows.sort(key=lambda r: -r[1])
open(os.path.join(ROOT, 'brief', 'figures', 'command-rates.svg'), 'w').write(
    rate_dots(rows, 'Commands ascenders use more', 'median account, 72 ascender and 169 ordinary-game accounts',
              near=False, vmax=14, axis='uses per 1,000 turns, median account (* average)'))
