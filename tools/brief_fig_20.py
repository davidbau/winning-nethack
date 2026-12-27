"""Section 20 (invocation, Amulet and the Planes) lead figure.  Revised 2026-12-26: the union funnel replaces the by-definition ascender rows;
kit panel dropped; Astral deaths shown as recorded killer text, a lower bound."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit_late import *
from brief_late_data import *
S = late2()
A, N = games('ascended'), games('near')
def cnt(kind): return sum(any(e[1] == kind for e in v['ev']) for v in A + N)
funnel = [('Performed the invocation', cnt('invocation')), ('Took the Amulet', cnt('amulet')), ('Entered the Planes', cnt('planes')),
          ('Reached the Astral Plane', cnt('astral')), ('Ascended', cnt('ascended'))]
dc = S['death_causes']['Astral']; d = dict((k, v) for k, v in dc)
riders = sum(v for k, v in dc if any(r in k for r in ('Death', 'Famine', 'Pestilence')))
priests = sum(v for k, v in dc if any(r in k for r in ('priest', 'Angel of Moloch')))
disgrace = d.get('escaped (in celestial disgrace)', 0)
astral_total = S['survival']['near']['Astral']['entered']
deaths = [('The three Riders', riders), ('Priests and Angels', priests), ('Wrong altar (escaped)', disgrace),
          ('Other or not listed', astral_total - riders - priests - disgrace)]
blocks = [bar_block(funnel, 'Strong players who got this far (ascenders and near-ascenders pooled, games)', label_w=210, max_v=550),
          bar_block(deaths, f'How the {astral_total} games that reached Astral and did not ascend ended (recorded killer text)', label_w=210, max_v=80)]
open('brief/figures/invocation-and-planes.svg', 'w').write(compose(blocks, 'The invocation, the Planes and Astral',
    'all 954 deep games; ascended = 383',
    note='Source: dumplog livelogs. One ascender log lacks the line for entering the Gehennom, so stage counts differ by one from the entrant tables.\nAstral deaths: only the twelve most common killer texts were tabulated, so Riders and priests are lower bounds.',
    label='Invocation funnel and Astral endings'))
print(funnel, riders, priests, disgrace, astral_total)
