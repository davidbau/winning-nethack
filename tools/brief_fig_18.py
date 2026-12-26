"""Section 18 (Castle) lead figure."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit_late import *
from brief_late_data import *
L = j('v2/group1/late1-summary.json')  # native-size rerun (2026-12-26); dumplog sections are identical to data/late1-summary.json
def w(k, n): p, lo, hi = wilson(k, n); return (p, lo, hi, n)
ca, cn = L['castle_games']['ascended'], L['castle_games']['near']
def row(lab, key): return (lab, w(ca[key]['k'], ca[key]['n']), w(cn[key]['k'], cn[key]['n']))
rows = [row('Saw the drawbridge come down', 'bridge_down_seen'), row('Played an instrument', 'instrument_played'),
        row('Got tune hints (gears, tumblers)', 'tune_hints'), row('Destroyed the bridge', 'bridge_destroyed'),
        row('Wish prompt on the level', 'wish_prompt_at_castle')]
d = L['castle_descent']
drow = [('Left by trap door or hole', w(d['ascended']['trap door or hole'], sum(d['ascended'].values())), w(d['near']['trap door or hole'], sum(d['near'].values())))]
at_castle = [('Killed by a minotaur', 7), ('Crushed by the collapsing drawbridge', 3), ('Drowned by a giant eel', 3),
             ('Crushed by the exploding drawbridge', 2), ('Killed by a lieutenant', 2), ('All others (one or two each)', 37 - 7 - 3 - 3 - 2 - 2)]
wide = [('Killed by a minotaur', 28), ('Crushed by the collapsing drawbridge', 9), ('Quit', 9), ('Petrified by a cockatrice', 7),
        ('Drowned by a giant eel', 5), ('Killed by an Olog-hai', 5), ('Killed by a captain', 4), ('Brainlessness (mind flayer)', 4)]
blocks = [legend(),
          share_block(rows, 'What recordings of the Castle show (90% Wilson interval over games)', label_w=250, xmax=40, ticks=(0, 10, 20, 30, 40)),
          share_block(drow, 'Way down (recorded games where it was seen)', label_w=250),
          bar_block(at_castle, 'Where the 37 near-ascenders who died at the Castle itself were killed (counts)', label_w=250, max_v=40),
          bar_block(wide, 'Wider band: 155 deaths on Dungeon levels whose depth could not be resolved (top eight killers)', label_w=250, max_v=40)]
open('brief/figures/castle-kit.svg', 'w').write(compose(blocks, 'The Castle',
    'ascenders (filled) against near-ascenders (ring); the two bottom panels count near-ascenders only',
    note='Recordings of the Castle level are short (median 76 observed turns for ascenders, 98 for near-ascenders), so the middle panels give lower bounds.\nIncluding 9 deaths in the wide band, 12 near-ascenders were crushed by a collapsing drawbridge and 2 by an exploding one.\nThe wide band can include any Dungeon level from Dlvl 20 to the Castle, so it says what kills near-ascenders near the Castle, not at it.',
    label='Castle events and what kills near-ascenders'))
