"""Lead figure for the vaults chapter. Data: data/ordinary-vaults.json (tools/ordinary_vault.py: vault levels where a vault sound was
heard, 'pursued' = gold taken or an opening made in the wall within 6,000 turns of the first sound; n = decidable levels).
Strong players (ascenders and near-ascenders pooled) and ordinary players are read with the same detector.  The earlier version of this
figure used the gold ledger for the strong players' heists (data/v2/optional-summary.md Part A); the raw detector agrees on 1,211 of 1,225
levels (tools/ordinary_vault.py, data/ordinary-summary.md) and gives 30.2% against 30.3% for all levels."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brief_svgkit import dumbbell
ROOT = os.path.dirname(HERE)
V = json.load(open(os.path.join(ROOT, 'data/ordinary-vaults.json')))
cell = lambda g, k: (lambda c: (c['pct'], c['lo'], c['hi'], c['n']))(V[g][k])
rows = [(lab, cell('strong', k), cell('ordinary', k)) for lab, k in (('Dlvl 1-4', '1-4'), ('Dlvl 5-9', '5-9'), ('Dlvl 10 and deeper', '10+'), ('all levels', 'all levels'))]
s = dumbbell(rows, 'What happened after a vault sound?', 'Share with gold taken or a wall opened after the sound. Bars show 90% intervals. n counts levels.',
             hi=60, note='Strong players: ascenders and near-ascenders pooled. Partial recordings: lower bounds.',
             names=('strong players', 'ordinary players'))
open(os.path.join(ROOT, 'brief/figures/vaults-robbed.svg'), 'w').write(s)
