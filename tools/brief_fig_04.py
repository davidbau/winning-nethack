"""Lead figure for the fountains chapter. Data: data/v2/optional-summary.md (cell-use table, copied below with its
90% intervals) and data/v2/optional-fs-units.json (distinct dip prompts per fountain cell, classed by item)."""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit import dumbbell, stackbars, NEAR
from brief_pool import pool_pct
from svgkit import text, title, svg, ACCENT, INK, MUTED, RULE
ROOT = os.path.dirname(HERE)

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

units = json.load(open(os.path.join(ROOT, 'data/v2/optional-fs-units.json')))['units']
counts = {'ascended': collections.Counter(), 'near': collections.Counter()}
for u in units:
    if u['feat'] != 'fountain': continue
    seen = set()
    for t in u['texts']:
        m = re.match(r'Dip (.*) into the fountain\?', t)
        if m:
            key = re.sub(r'\d+', 'N', m.group(1))
            if key in seen: continue
            seen.add(key); counts[u['kind']][classify(m.group(1))] += 1
json.dump({k: dict(v) for k, v in counts.items()}, open(os.path.join(ROOT, 'brief/figures/fountain-dip-classes.json'), 'w'), indent=1)

# panel 1: share of fountain cells (90% intervals from optional-summary.md)
rows = [
 ('cell walked onto', (39.1, 32, 45, 2022), (41.1, 37, 45, 2336)),
 ('cell used at all', (14.2, 10, 19, 2022), (13.0, 9, 16, 2336)),
 ('dipped into', (13.7, 9, 18, 2022), (10.4, 7, 14, 2336)),
 ('quaffed from', (0.7, 0, 1, 2022), (2.4, 1, 4, 2336)),
 ('sink cell used', (4.7, 2, 8, 295), (7.5, 4, 11, 293)),
]
# ascenders and near-ascenders differ by 3.3 points or less on every row, so they are pooled (brief_pool.pool_pct: k/n share, intervals combined)
# ordinary players: data/ordinary-fountains.json (tools/ordinary_run.sh): the same cells, the same rules, the same resampling of players
ORD = json.load(open(os.path.join(ROOT, 'data/ordinary-fountains.json')))
ordrow = lambda key: (lambda r: (r['pct'], r['lo'], r['hi'], r['n']))(ORD['ordinary'][key])
prow = [(lab, pool_pct([a, n]), ordrow(key)) for (lab, a, n), key in zip(rows, ('walked', 'used', 'dipped', 'quaffed', 'sink_used'))]
base = dumbbell(prow, 'Fountain and sink cells: how much gets used', 'Share of cells seen at least 8 turns; 90% intervals from resampling players. n = cells.', hi=50,
                note='Strong players: ascenders and near-ascenders pooled. Partial recordings: lower bounds.', names=('strong players', 'ordinary players'))
open(os.path.join(ROOT, 'brief/figures/fountains-use.svg'), 'w').write(base)
print(counts)

def fold(c):
    o = collections.Counter()
    for k, v in c.items(): o[k if k in ('potion', 'long sword', 'scroll') else 'everything else'] += v
    return o
pooled = collections.Counter(counts['ascended']) + collections.Counter(counts['near'])
st = stackbars([('Strong players', fold(pooled)), ('Ordinary players', fold(ORD['ordinary']['dip_classes']))],
               ['potion', 'long sword', 'scroll', 'everything else'],
               {'potion': ACCENT, 'long sword': '#3b3b3b', 'scroll': NEAR, 'everything else': RULE},
               'What gets dipped', 'Distinct items offered at each fountain cell, from the dip prompt. Strong players: ascenders and near-ascenders pooled. n = prompts.',
               note='Lower bounds: only prompts that reached a recorded frame.')
open(os.path.join(ROOT, 'brief/figures/fountains-dipped.svg'), 'w').write(st)
