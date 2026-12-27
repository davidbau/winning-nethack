"""Lead figure for the shops chapter: buy, sell and pet-theft rates per 1,000 observed turns by Dlvl.
Data: data/v2/shopgold2-tables.json (loop windows removed)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit import heatstrip
ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(ROOT, 'data/v2/shopgold2-tables.json')))
levels = list(range(2, 15)); panels = []; marks = set()
for pi, (kind, name) in enumerate((('ascended', 'Ascenders'), ('near', 'Near-ascenders'))):
    dl = d['dlvl'][kind]; rows = []
    for key, lab, vmax, fmt in (('buy_items_per1k', 'items bought', 2.4, '{:.1f}'), ('sell_items_per1k', 'items sold', 2.4, '{:.1f}'), ('buy_gold_per1k', 'zorkmids spent', 200, '{:.0f}'), ('sell_gold_per1k', 'zorkmids earned', 200, '{:.0f}'), ('pet_thefts', 'pet thefts (count)', 22, '{:.0f}')):
        vals = []
        for L in levels:
            r = dl.get(str(L))
            v = None if not r or r['obs'] < 5000 else r[key]
            vals.append(v)
        rows.append((lab, vals, vmax, fmt))
    foot = [f"{dl[str(L)]['obs'] / 1000:.0f}" if str(L) in dl else '' for L in levels]
    total_games = d['bands'][kind]['all']['games_observed']
    panels.append((f'{name} (n={total_games} games with observed shop levels)', rows, foot, 'turns observed (k)'))
svg = heatstrip(panels, [str(L) for L in levels], 'Shopping by dungeon level, per 1,000 observed turns',
                'Loop windows removed. Buying and selling are rates, in items and in zorkmids; the theft row is the number of pet thefts of shop goods (not a rate).',
                marks=marks, note='Counts are lower bounds: only turns where the recording shows the purse are observed.')
open(os.path.join(ROOT, 'brief/figures/shops-by-dlvl.svg'), 'w').write(svg)
