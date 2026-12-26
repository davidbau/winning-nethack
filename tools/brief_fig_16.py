"""Section 16 (wishes and genocide) lead figure, built from the per-game livelog in data/late2-timeline.json."""
import os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit_late import *
from brief_late_data import *

A, N = games('ascended'), games('near')
def has(g, kind): return sum(any(e[1] == kind for e in v['ev']) for v in g)
def w(k, n): p, lo, hi = wilson(k, n); return (p, lo, hi, n)
def gen(g, pred): return sum(any(e[1] == 'genocide' and pred(e[2]) for e in v['ev']) for v in g)
def wsh(g, pred): return sum(any(e[1] == 'wish' and pred(wish_request(e).lower()) for e in v['ev']) for v in g)
rows = [('At least one wish', w(has(A, 'wish'), len(A)), w(has(N, 'wish'), len(N))),
        ('Wished for a magic marker', w(wsh(A, lambda t: 'magic marker' in t), len(A)), w(wsh(N, lambda t: 'magic marker' in t), len(N))),
        ('At least one genocide', w(has(A, 'genocide'), len(A)), w(has(N, 'genocide'), len(N)))]
CL = [('Liches (class L)', lambda t: 'class L' in t), ('Sea monsters (class ;)', lambda t: 'class ;' in t),
      ('Mind flayers (class h)', lambda t: 'class h' in t or 'mind flayer' in t), ('Rust monsters, disenchanters (class R)', lambda t: 'class R' in t or 'disenchanter' in t)]
crows = [(lab, w(gen(A, f), len(A)), w(gen(N, f), len(N))) for lab, f in CL]

def nth_marker(g, i):
    k = n = 0
    for v in g:
        ws = sorted(e for e in v['ev'] if e[1] == 'wish')
        if len(ws) > i:
            n += 1; k += 'magic marker' in wish_request(ws[i]).lower()
    return w(k, n)
mrows = [(f'Wish number {i+1}', nth_marker(A, i), nth_marker(N, i)) for i in range(5)]

def per_game(g, kind): return [sum(1 for e in v['ev'] if e[1] == kind) for v in g if any(e[1] == kind for e in v['ev'])]
print('wishes per game', quart(per_game(A, 'wish')), quart(per_game(N, 'wish')))
blocks = [legend(),
          share_block(rows, 'Share of games that wished or genocided (90% interval)', label_w=270),
          share_block(mrows, 'Share of the nth wish that was a magic marker (90% interval)', label_w=270, xmax=60, ticks=(0, 10, 20, 30, 40, 50, 60)),
          share_block(crows, 'Share of games that genocided each class (90% interval)', label_w=270)]
open('brief/figures/wishes-genocide.svg', 'w').write(compose(blocks, 'Wishes and genocide',
    'ascenders (filled) against near-ascenders (ring)',
    note='Source: dumplog livelog for 383 ascenders and 571 near-ascenders (whole games), request text read as written. Intervals are 90% Wilson over games,\nnot resampled by account. Marker shares for wishes 1 to 4 have overlapping intervals; only wish 5 separates. Near-ascender games end earlier,\nso their wishes come earlier by construction.',
    label='Wishes and genocide'))
print(rows, crows, mrows, sep='\n')
