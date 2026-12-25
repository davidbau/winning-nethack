"""Write the data figures to figures/*.svg from data/analysis.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import hbars, dots, hist

D = json.load(open('data/analysis.json')); os.makedirs('figures', exist_ok=True)
def put(name, s): open(f'figures/{name}.svg', 'w').write(s)
n = D['committed']

# how far do games get
rows = [(f['label'], f['pct']) for f in D['funnel']]
put('funnel', hbars(rows, 'How far games get', f'share of {n:,} games that lasted 1,000+ turns', max_v=80, label_w=200,
    note='Achievements recorded by the game. Bigroom exists in only some dungeons.'))

# games played, by role
put('roles-games', hbars([(k, v['committed']) for k, v in sorted(D['roles'].items(), key=lambda x: -x[1]['committed'])],
    'Games played', f'by role; {n:,} games that lasted 1,000+ turns', max_v=5000, label_w=120, unit='', fmt='{:,.0f}', bar_h=16, gap=5))

# who reaches Medusa's death, by role
R = sorted(D['roles'].items(), key=lambda x: -x[1]['medusa_pct'])
put('roles-medusa', dots([(k, v['medusa_pct'], v['medusa_ci'][0], v['medusa_ci'][1], v['committed']) for k, v in R],
    'Share of games that kill Medusa', 'by role, with 95% intervals; games of 1,000+ turns', hi=10,
    note='Medusa is about halfway down: the first serious test of a character.'))
put('roles-ascend', dots([(k, v['ascended'] / v['committed'] * 100, v['ascend_ci'][0], v['ascend_ci'][1], v['committed'])
    for k, v in sorted(D['roles'].items(), key=lambda x: -x[1]['ascended'] / x[1]['committed'])],
    'Share of games that end in ascension', 'by role, with 95% intervals; games of 1,000+ turns', hi=9))

# where games end
ml = dict((int(a), b) for a, b in D['maxlvl_hist']); tot = sum(ml.values())
reach = lambda d: 100 * sum(v for k, v in ml.items() if k >= d) / tot
put('depth-reached', hbars([(f'Dlvl {d}+', reach(d)) for d in (2, 4, 6, 8, 10, 12, 15, 20, 25, 30, 40)],
    'How deep games go', 'share of games that reach at least this depth, counting any branch', max_v=100, label_w=100))

# what kills
for b_, v in D['killers'].items():
    pass
bands = ['D1-4', 'D5-8', 'D9-12', 'D13-24']
for b_ in bands:
    v = D['killers'][b_]; put(f'killers-{b_}', hbars([(k, 100 * c / v['deaths']) for k, c in v['top'][:8]],
        f'What kills you on {b_.replace("D", "Dlvl ")}', f'share of the {v["deaths"]:,} deaths on those levels', max_v=15, label_w=130, unit='%', bar_h=16, gap=5))

# ascensions
t = D['ascensions']['turns']
bins = [(f'{lo // 1000}k', sum(lo <= x < lo + 10000 for x in t)) for lo in range(10000, 160000, 10000)]
bins[-1] = (bins[-1][0], bins[-1][1] + sum(x >= 160000 for x in t))
put('ascension-turns', hist(bins, 'How long an ascension takes', f'game turns in {len(t)} ascensions', xlabel='turns (thousands)', ylabel='games',
    mark=[(int(sorted(t)[len(t) // 2] // 10000) - 1, f'median {sorted(t)[len(t) // 2]:,}')]))
w = D['ascensions']['wishes']; wb = [(str(i), w.get(str(i), 0)) for i in range(0, 14)]
put('ascension-wishes', hist(wb, 'Wishes made by ascenders', f'{len(t)} ascensions', xlabel='wishes in the game', ylabel='games',
    note=f'{D["ascensions"]["wishless"]} ascenders never made a wish.'))
print('ok')

# chapter-specific figures: tools/fig_*.py, each run as a script from the repo root
import glob, runpy
for p in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'fig_*.py'))):
    runpy.run_path(p)
