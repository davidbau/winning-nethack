"""Section 17 (Medusa) lead figure.  Revised 2026-12-26: kit panel dropped (return-trip visits), crossing rows ordered by combined
frequency, whole-cohort death count shown as text, the 'both' row folded into the note."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit_late import *
from brief_late_data import *
L = j('v2/group1/late1-summary.json')  # native-size rerun (2026-12-26); dumplog sections are identical to data/late1-summary.json
def w(k, n): p, lo, hi = wilson(k, n); return (p, lo, hi, n)
ma, mn = L['medusa_method']['ascended'], L['medusa_method']['near']
na, nn = sum(ma.values()), sum(mn.values())
meth = [('Levitation', 'levitation'), ('Flying (amulet or boots)', 'flying'), ('Dug down past her', 'dig down'),
        ('No crossing seen (not a method)', 'no crossing evidence seen')]
mrows = [(lab, w(ma.get(k, 0), na), w(mn.get(k, 0), nn)) for lab, k in meth]
lv = L['medusa_level']
drows = [('Fell below 1/3 of max HP', w(lv['ascended']['below_third'], lv['ascended']['games']), w(lv['near']['below_third'], lv['near']['games']))]
nd = L['near_death_stage']
blocks = [legend(),
          share_block(mrows, 'How the water was crossed (recorded games with 30+ messages on the level, 90% interval)', label_w=250, xmax=100),
          share_block(drows, 'Danger on the level (recorded games)', label_w=250),
          bar_block([('Died on her level (whole near cohort)', nd['at Medusa']), ('Died before reaching her', nd['before Medusa']),
                     ('Died at the Castle', nd['at the Castle'])], 'Near-ascender deaths by place, all 570 games (counts)', label_w=250, max_v=40)]
open('brief/figures/medusa-crossing.svg', 'w').write(compose(blocks, 'Medusa: how she is crossed, and what it costs',
    'ascenders (filled) against near-ascenders (ring); bottom panel counts near-ascenders only',
    note='Recordings are partial (lower bounds). Crossing methods are exclusive; 4 ascender games show levitation and flying together and are not drawn.\nThe 10 near-ascender deaths seen in recordings are a partial count. The whole-cohort table has 3 deaths at her level and 155 on Dungeon levels\nwhose depth could not be resolved. Ascenders cannot die on the way to ascending, so the death panel is near-ascenders only.',
    label='Medusa crossing and danger'))
