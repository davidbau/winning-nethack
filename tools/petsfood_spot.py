#!/usr/bin/env python3
"""Spot-check the pets/food detectors on pyte-replayed screens.  usage: petsfood_spot.py OUT.txt N_PER_DET piece.ttyrec ...
For each detector regex, print the matching top-line message with the 3 messages before it and the status line, from the replayed screen."""
import os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from events_extract import Ctx, records
DET = collections.OrderedDict([
 ('mon_kill', r'^The [a-z][a-z -]{1,30} is (?:killed|destroyed)!'),
 ('pet_eat', r'^(?:Your [a-z][a-z -]*?|[A-Z][a-z]{2,12}) (?:devours|eats) '),
 ('pet_grow', r'grows up into an? '),
 ('swap', r'^You swap places with '),
 ('sad', r'^You have a sad feeling'),
 ('hungry', r'^You (?:are beginning to feel|feel) hungry'),
 ('weak', r'^You (?:are beginning to feel|feel) weak|needs food, badly'),
 ('corpse', r'^This [a-z][a-z -]{1,30} corpse (?:tastes|is) '),
 ('eat_finish', r'^You finish eating'),
 ('mount', r'^You mount '),
])
N = int(sys.argv[2]); got = collections.Counter(); out = []
for path in sys.argv[3:]:
    if all(got[k] >= N * 3 for k in DET): break
    ctx = Ctx(); hist = []; last = ''; per = collections.Counter()
    try:
        for ts, chunk in records(path):
            ctx.stream.feed(chunk)
            dirty = set(ctx.screen.dirty)
            if 22 in dirty or 23 in dirty: ctx.status()
            ctx.screen.dirty.clear()
            if 0 not in dirty: continue
            txt = re.sub(r'\s*--More--\s*$', '', ctx.line(0).rstrip()).strip()
            if not txt or txt == last: continue
            last = txt; hist.append(txt); hist = hist[-6:]
            for k, rx in DET.items():
                if re.search(rx, txt) and per[k] < 2 and got[k] < N * 3:
                    per[k] += 1; got[k] += 1
                    out.append((k, os.path.basename(path), ctx.T, hist[-4:-1], txt, ctx.line(22).strip(), ctx.line(23).strip()))
    except Exception as e:
        sys.stderr.write('ERR %s %r\n' % (path, e))
with open(sys.argv[1], 'w') as fh:
    for k in DET:
        fh.write('=== %s ===\n' % k)
        for o in [x for x in out if x[0] == k]:
            fh.write('%s T=%s\n   before: %s\n   HIT: %s\n   status: %s | %s\n' % (o[1], o[2], ' / '.join(o[3]), o[4], o[5][:60], o[6][:70]))
