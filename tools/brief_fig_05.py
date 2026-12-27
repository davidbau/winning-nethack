"""Lead figure for the vaults chapter. Data: data/v2/optional-summary.md Part A (vault levels where a vault sound was heard,
'pursued' = heist or an opening made in the wall; n = decidable levels)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit import dumbbell
from brief_pool import pool_pct, POOLED
ROOT = os.path.dirname(HERE)
rows = [
 ('Dlvl 1-4',   (22.4, 15, 33, 134),  (23.1, 16, 31, 173)),
 ('Dlvl 5-9',   (32.5, 18, 41, 80),   (39.8, 30, 49, 98)),
 ('Dlvl 10-14', (29.4, 18, 45, 34),  (46.3, 29, 62, 41)),
 ('Dlvl 15-19', (26.3, 0, 59, 19),   (32.6, 22, 46, 46)),
 ('Dlvl 20+',   (23.5, 8, 50, 17),   (47.4, 33, 61, 38)),
 ('all levels', (26.4, 21, 34, 284), (33.1, 27, 39, 396)),
]
# ascenders and near-ascenders pooled: the intervals overlap on every depth band (all levels 26.4 against 33.1, 7 points)
prow = [(lab, pool_pct([a, n]), None) for lab, a, n in rows]
s = dumbbell(prow, 'What happened after a vault sound?', 'Share with gold taken or a wall opened after the sound. Bars show 90% intervals. n counts levels.',
             hi=75, note='Levels with too little observation after the first sound are left out. Partial recordings: lower bounds.', single=POOLED)
open(os.path.join(ROOT, 'brief/figures/vaults-robbed.svg'), 'w').write(s)
