"""Lead figure for the fountains chapter. Data: data/optional-summary.md (cell-use table, copied below with its
90% intervals) and data/optional-fs-units.json (distinct dip prompts per fountain cell, classed by item)."""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit import dumbbell, stackbars, NEAR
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

units = json.load(open(os.path.join(ROOT, 'data/optional-fs-units.json')))['units']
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
 ('cell walked onto', (33.5, 26, 39, 1524), (37.8, 33, 42, 2165)),
 ('cell used at all', (12.1, 7, 17, 1524), (12.3, 8, 16, 2165)),
 ('dipped into', (11.5, 6, 16, 1524), (10.1, 7, 14, 2165)),
 ('quaffed from', (0.6, 0, 1, 1524), (2.5, 1, 4, 2165)),
 ('sink cell used', (3.4, 1, 7, 233), (6.3, 3, 11, 302)),
]
base = dumbbell(rows, 'Fountain and sink cells: how much gets used', 'Share of cells seen at least 8 turns; 90% intervals from resampling players. n = cells.', hi=45,
                note='Fountains and sinks share one map symbol; colour tells them apart. Partial recordings: lower bounds.')
open(os.path.join(ROOT, 'brief/figures/fountains-use.svg'), 'w').write(base)
print(counts)

def fold(c):
    o = collections.Counter()
    for k, v in c.items(): o[k if k in ('potion', 'long sword', 'scroll') else 'everything else'] += v
    return o
st = stackbars([('Ascenders', fold(counts['ascended'])), ('Near-ascenders', fold(counts['near']))],
               ['potion', 'long sword', 'scroll', 'everything else'],
               {'potion': ACCENT, 'long sword': '#3b3b3b', 'scroll': NEAR, 'everything else': RULE},
               'What gets dipped', 'Distinct items offered at each fountain cell, from the dip prompt. n = prompts.',
               note='Lower bounds: only prompts that reached a recorded frame.')
open(os.path.join(ROOT, 'brief/figures/fountains-dipped.svg'), 'w').write(st)
