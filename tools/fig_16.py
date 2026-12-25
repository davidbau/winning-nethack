"""Chapter 16: deaths whose killer text names a hazard rather than a monster."""
import os, re, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import hbars

rows = []
for l in open('data/xlogfile.nh500'):
    rows.append(dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv))
c = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
co = [r for r in rows if int(r['turns']) >= 1000 and c[r['name']] <= 100]
dead = [r for r in co if r['death'] not in ('quit', 'escaped', 'ascended')]
cats = [
    ('Shopkeeper or Watch', r'the shopkeeper|watch captain|watchman'),
    ('Cockatrice (touch, eat, hiss)', r'^petrified by (a |touching |tasting |losing)?(cock|chick)|petrified by (touching|tasting|losing)|petrified by a (cockatrice|chickatrice)'),
    ('Rotted corpse', r'poisoned by a rotted'),
    ('Gas spore explosion', r"gas spore's explosion"),
    ('Own ray bounced back', r'zapped by (him|her)self|played by (him|her)self|own fireball|zapped (him|her)self'),
    ('Choked while eating', r'^choked on'),
    ('Starvation', r'starvation'),
    ('Fell down a mine shaft', r'mine shaft'),
    ('Wrath of a god', r'wrath of'),
    ('Slipped mounting a steed', r'slipped while mounting'),
    ('Contaminated potion, acid', r'contaminated|potion of acid'),
    ('Boulder or scroll of earth', r'^killed by a boulder|scroll of earth'),
]
out = []
for name, p in cats:
    k = sum(1 for r in dead if re.search(p, r['death']))
    out.append((name, k, f'{100 * k / len(dead):.1f}%'))
out.sort(key=lambda x: -x[1])
open('figures/self-inflicted.svg', 'w').write(hbars(out, 'Deaths that name a hazard, not a monster',
    f'out of {len(dead):,} deaths in games of 1,000+ turns; share of deaths after each count', unit='', fmt='{:.0f}',
    max_v=470, label_w=220, note='From the death text alone: it shows what ended the game, not who chose it.', bar_h=18, gap=6))
print(out)
