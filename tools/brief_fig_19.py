"""Section 19 (Gehennom) lead figure.  Revised 2026-12-26: union funnel (ascenders plus near-ascenders who got this far) replaces the
rows that are 100% for ascenders by definition; the kit panel is dropped; deaths include the planes and Astral so they sum to 299."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit_late import *
from brief_late_data import *
S = late2(); T = S['timeline']['reached']
A, N = games('ascended'), games('near')
def w(k, n): p, lo, hi = wilson(k, n); return (p, lo, hi, n)
def cnt(kind): return sum(any(e[1] == kind for e in v['ev']) for v in A + N)
na, nn = T['ascended']['entered_gehennom'], T['near']['entered_gehennom']
funnel = [('Entered Gehennom', cnt('entered_gehennom')), ('Destroyed Vlad', cnt('vlad')), ('Killed the Wizard', cnt('wizard_kill')),
          ('Performed the invocation', cnt('invocation'))]
def row(lab, key): return (lab, w(T['ascended'][key], na), w(T['near'][key], nn))
rows = [row('Killed Juiblex', 'killed_juiblex'), row('Killed Orcus', 'killed_orcus'), row('Killed Baalzebub', 'killed_baalzebub'),
        row('Killed Asmodeus', 'killed_asmodeus'), row('Killed Yeenoghu', 'killed_yeenoghu')]
nd = S['near_death_level']
deaths = [('Above the Valley (32)', nd['above Valley']), ('In the Valley', nd['Valley']), ('Levels 1 to 5 below it', nd['Gehennom d-valley=1-5']),
          ('Levels 6 to 11 below it', nd['Gehennom d-valley=6-11']), ('Level 12 or more below', nd['Gehennom d-valley=12+']),
          ('Vibrating square level', nd['Vibrating square level']), ('Sanctum', nd['Sanctum']),
          ('Planes (earth, air, fire, water)', nd['Plane of earth'] + nd['Plane of air'] + nd['Plane of fire'] + nd['Plane of water']),
          ('Astral Plane', nd['Astral'])]
deaths[0] = ('Above the Valley', nd['above Valley'])
blocks = [bar_block(funnel, 'Strong players who got this far (ascenders and near-ascenders pooled): the 382 + 377 who entered Gehennom (games)', label_w=210, max_v=800),
          legend(),
          share_block(rows, f'Share of Gehennom entrants who killed each named demon (90% Wilson interval; n = {na} / {nn})', label_w=210),
          bar_block(deaths, 'Where near-ascenders died (counts, the 299 with a known death level; bands differ in length)', label_w=210, max_v=80)]
open('brief/figures/gehennom-sinks.svg', 'w').write(compose(blocks, 'Gehennom: who gets through, and where the rest end',
    'ascenders (filled) against near-ascenders (ring)',
    note='Source: 954 dumplog livelogs (383 ascenders, 571 near-ascenders). Vlad and the Wizard are not compared by group: every ascender did both,\nso the contrast is the cohort definition. "Killed" is the livelog line and does not say the hero struck the blow.\nPrayer is not an escape here; the invocation and the planes are in the next chapter.',
    label='Gehennom funnel, demons killed and where near-ascenders died'))
