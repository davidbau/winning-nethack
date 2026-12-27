"""Lead figure for the shops chapter: buy, sell and pet-theft rates per 1,000 observed turns by Dlvl.
Data: data/v2/shopgold2-tables.json (loop windows removed)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit import heatstrip
ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(ROOT, 'data/v2/shopgold2-tables.json')))
levels = list(range(2, 15)); panels = []; marks = set()
# ascenders and near-ascenders pooled: counts and observed turns are summed per level, then the rate is taken (not an average of the two rates).
# The groups differ by under 0.3 items per 1,000 turns in most cells and the cells swing both ways with no depth pattern.
KINDS = ('ascended', 'near')
dl = {}
for L in levels:
    rs = [d['dlvl'][k][str(L)] for k in KINDS if str(L) in d['dlvl'][k]]
    if rs: dl[str(L)] = {f: sum(r[f] for r in rs) for f in ('obs', 'buy_items', 'sell_items', 'buy_gold', 'sell_gold', 'pet_thefts')}
for key, f in (('buy_items_per1k', 'buy_items'), ('sell_items_per1k', 'sell_items'), ('buy_gold_per1k', 'buy_gold'), ('sell_gold_per1k', 'sell_gold')):
    for r in dl.values(): r[key] = 1000 * r[f] / r['obs']
rows = []
for key, lab, vmax, fmt in (('buy_items_per1k', 'items bought', 2.4, '{:.1f}'), ('sell_items_per1k', 'items sold', 2.4, '{:.1f}'), ('buy_gold_per1k', 'zorkmids spent', 200, '{:.0f}'), ('sell_gold_per1k', 'zorkmids earned', 200, '{:.0f}'), ('pet_thefts', 'pet thefts (count)', 44, '{:.0f}')):  # pet-theft scale doubled: the counts of two groups are summed
    vals = []
    for L in levels:
        r = dl.get(str(L))
        v = None if not r or r['obs'] < 5000 else r[key]
        vals.append(v)
    rows.append((lab, vals, vmax, fmt))
foot = [f"{dl[str(L)]['obs'] / 1000:.0f}" if str(L) in dl else '' for L in levels]
total_games = sum(d['bands'][k]['all']['games_observed'] for k in KINDS)
panels.append((f'Strong players: ascenders and near-ascenders pooled (n={total_games} games with observed shop levels)', rows, foot, 'turns observed (k)'))
# ordinary players: data/ordinary-shops.json (tools/ordinary_run.sh), the same extractor, windows and counting.  Pet thefts were not measured
# for them (that needs the pet-shop replay), so their panel has the four rate rows only; the scales are the strong panel's.
O = json.load(open(os.path.join(ROOT, 'data/ordinary-shops.json')))['ordinary']
orows = []
okeys = (('buy_items_per1k', 'items bought', 2.4, '{:.1f}'), ('sell_items_per1k', 'items sold', 2.4, '{:.1f}'), ('buy_gold_per1k', 'zorkmids spent', 200, '{:.0f}'), ('sell_gold_per1k', 'zorkmids earned', 200, '{:.0f}'))
for key, lab, vmax, fmt in okeys:
    vals = []
    for L in levels:
        r = O['dlvl'][str(L)]
        vals.append(None if r['obs'] < 5000 else r[key])
    orows.append((lab, vals, vmax, fmt))
ofoot = [f"{O['dlvl'][str(L)]['obs'] / 1000:.0f}" for L in levels]
panels.append((f"Ordinary players (n={O['bands']['all']['games_observed']} games with observed shop levels)", orows, ofoot, 'turns observed (k)'))
svg = heatstrip(panels, [str(L) for L in levels], 'Shopping by dungeon level, per 1,000 observed turns',
                'Loop windows removed. Buying and selling are rates, in items and in zorkmids; the theft row is the number of pet thefts of shop goods (not a rate).',
                marks=marks, note='Counts are lower bounds: only turns where the recording shows the purse are observed. Cells with under 5,000 turns observed are blank.')
open(os.path.join(ROOT, 'brief/figures/shops-by-dlvl.svg'), 'w').write(svg)
