"""Chapter 4: how many games that last 1,000 turns end in death before turn 2,000, by role."""
import os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import hbars
from cohort_util import load

NAMES = dict(Arc='Archeologist', Bar='Barbarian', Cav='Caveman', Hea='Healer', Kni='Knight', Mon='Monk',
             Pri='Priest', Rog='Rogue', Ran='Ranger', Sam='Samurai', Tou='Tourist', Val='Valkyrie', Wiz='Wizard')
C = load()
tot = collections.Counter(r['role'] for r in C)
early = collections.Counter(r['role'] for r in C if r['dead'] and int(r['turns']) < 2000)
rows = sorted(((NAMES[k], 100 * early[k] / tot[k]) for k in tot), key=lambda x: -x[1])
allp = 100 * sum(early.values()) / len(C)
rows.append(('All roles', allp))
open('figures/opening-deaths.svg', 'w').write(hbars(rows, 'Dead before turn 2,000', f'share of {len(C):,} games that reached turn 1,000, by role',
    max_v=50, label_w=130, note='Games that die before turn 1,000 are not in the data, so the true early death rate is higher.', bar_h=17, gap=5))
