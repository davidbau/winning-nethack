"""Section 15 (Quest) lead figure: how far near-ascenders get, and where hit points collapse.  Run from the briefing root.
Revised 2026-12-26: the ascender rows (100% by definition) and the first-arrival kit panel are dropped."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit_late import *
from brief_late_data import *

L = j('v2/group1/late1-summary.json')  # native-size rerun (2026-12-26); dumplog sections are identical to data/late1-summary.json
def w(k, n): p, lo, hi = wilson(k, n); return (p, lo, hi, n)
nn = L['stages']['quest_enter']['near']['reached']['n']
fun = []
for lab, key in (('Entered the Quest', 'quest_enter'), ('Leader let them go down', 'quest_access'),
                 ('Found the artifact', 'quest_artifact'), ('Finished: Bell of Opening', 'bell')):
    r = L['stages'][key]['near']['reached']
    fun.append((lab, round(r['k'] / r['n'] * 100), f"of {r['n']}"))
ql = L['quest_levels']
drows = [(f'Quest level {i}', w(ql['ascended'][str(i)]['games_below_third'], ql['ascended'][str(i)]['games']),
          w(ql['near'][str(i)]['games_below_third'], ql['near'][str(i)]['games'])) for i in range(1, 7)]
blocks = [bar_block(fun, 'Near-ascenders: share of all 570 who got this far (percent)', label_w=210, max_v=100, unit='%', note_fmt='{:.0f}'),
          legend(),
          share_block(drows, 'Games where hit points fell below a third of the maximum, by Quest level (recordings, 90% Wilson interval)', label_w=210, xmax=100)]
open('brief/figures/quest-progress.svg', 'w').write(compose(blocks, 'The Quest: how far near-ascenders get, and where it hurts',
    'top panel: near-ascenders only; bottom panel: ascenders (filled) against near-ascenders (ring)',
    note='Top: dumplog livelogs, 570 near-ascenders (every ascender finishes the Quest by definition, so they are not shown). Bottom: partial ttyrec recordings, lower bounds;\nascenders cannot have died here, so the comparison is not like for like.  Why a game stopped on the first level cannot be told from the data.',
    label='Quest progress and hit-point danger by level'))
