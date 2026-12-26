"""Lead figure for the vaults chapter. Data: data/optional-summary.md Part A (vault levels where a vault sound was heard,
'pursued' = heist or an opening made in the wall; n = decidable levels)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit import dumbbell
ROOT = os.path.dirname(HERE)
rows = [
 ('Dlvl 1-4',   (22.4, 11, 34, 85),  (17.7, 10, 26, 141)),
 ('Dlvl 5-9',   (12.7, 3, 19, 55),   (32.5, 23, 42, 77)),
 ('Dlvl 10-14', (21.2, 10, 37, 33),  (44.4, 25, 62, 36)),
 ('Dlvl 15-19', (41.7, 0, 69, 12),   (28.9, 16, 46, 38)),
 ('Dlvl 20+',   (22.2, 8, 43, 18),   (42.3, 24, 60, 26)),
 ('all levels', (20.6, 14, 29, 204), (27.6, 21, 35, 319)),
]
s = dumbbell(rows, 'Vault levels where the hero got in', 'Share of levels with a heard vault that were robbed or broken into; 90% intervals. n = levels with enough observation.',
             hi=75, note='Levels with too little observation after the first sound are left out. Partial recordings: lower bounds.')
open(os.path.join(ROOT, 'brief/figures/vaults-robbed.svg'), 'w').write(s)
