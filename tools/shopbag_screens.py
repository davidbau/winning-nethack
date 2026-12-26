#!/usr/bin/env python3
"""Spot-check shopbag baskets against replayed screens.
usage: shopbag_screens.py baskets.json N  -> replays the ttyrec for N baskets (spread over games) and prints
the screen top lines near each purchase (You bought / sold / put / credit)."""
import glob, json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events_extract as E

KEY = re.compile(r'You bought|You sold|You put|added to your credit|credit is reduced|offers \d+ gold|price is deducted|Pay for|unpaid')
CACHE = os.path.expanduser('~/nao/ttyrec-cache')

def find(name, start):
    c = glob.glob('%s/%s-%s*' % (CACHE, name, start))
    return sorted(c)

def check(rec, want):
    lo, hi = rec['t'] - 45, rec['t'] + 2
    files = find(rec['game'], rec['start'])
    if not files: return None
    ctx = E.Ctx(); got = []; lastseen = None
    for ts, chunk in E.records(files[0]):
        ctx.stream.feed(chunk)
        d = ctx.screen.dirty
        if 22 in d or 23 in d: ctx.status()
        if ctx.T is not None and lo <= ctx.T <= hi and (0 in d or 1 in d or 2 in d):
            txt = ' '.join(ctx.line(r).strip() for r in range(0, 3))
            if KEY.search(txt) and txt != lastseen:
                lastseen = txt; got.append((ctx.T, re.sub(r'\s+', ' ', txt)[:230]))
        if ctx.T is not None and ctx.T > hi + 2: break
    return got

if __name__ == '__main__':
    B = json.load(open(sys.argv[1])); n = int(sys.argv[2])
    per = collections.Counter(); pick = []
    for b in B:
        if per[b['game']] < 3: per[b['game']] += 1; pick.append(b)
    for b in pick[:n]:
        print('====', b['game'], b['start'], 'T', b['t'], 'Dlvl', b['d'], b['item'][:50], b['amount'], flush=True)
        r = check(b, None)
        if r is None: print('   (no ttyrec in cache)'); continue
        for t, x in r[-10:]: print('   ', t, x)
