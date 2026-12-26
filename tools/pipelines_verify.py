#!/usr/bin/env python3
"""Screen check of pipeline detectors: replay the ttyrec piece with pyte and confirm that the
expected message text is on the top three screen rows near the logged turn.  Run on quadro.
Writes ~/nao/events/pipelines/verify.json
"""
import os, re, sys, json, random, signal, collections
sys.path.insert(0, os.path.expanduser('~/nao/tools'))
from events_extract import Ctx, records   # copied alongside in ~/nao/tools
from pipelines_scan import PAT

CACHE = os.path.expanduser('~/nao/ttyrec-cache')
OUT = os.path.expanduser('~/nao/events/pipelines')
SCREEN_PAT = dict(PAT)
SCREEN_PAT['write'] = re.compile(r"do you want to write")
SCREEN_PAT['xp_up'] = re.compile(r"You feel more experienced")
CHECK = ['dilute', 'fade', 'holy_water', 'protection', 'sacrifice', 'xp_up', 'pudding', 'troll_revive',
         'charged', 'write', 'unicorn', 'elbereth', 'pray']


class Timeout(Exception):
    pass


def alarm(*a):
    raise Timeout()


def piece_path(pname):
    base = pname[:-len('.jsonl')]
    for suf in ('', '.bz2'):
        p = os.path.join(CACHE, base + suf)
        if os.path.exists(p):
            return p
    return None


def check(path, t, rx):
    ctx = Ctx()
    signal.signal(signal.SIGALRM, alarm); signal.alarm(150)
    try:
        for ts, chunk in records(path):
            ctx.stream.feed(chunk)
            d = ctx.screen.dirty
            if 22 in d or 23 in d:
                ctx.status()
            hit = None
            if (0 in d or 1 in d or 2 in d) and ctx.T is not None and t - 3 <= ctx.T <= t + 6:
                for r in range(0, 4):
                    if rx.search(ctx.line(r)):
                        hit = ctx.line(r).strip()[:100]; break
            ctx.screen.dirty.clear()
            if hit:
                return True, hit
            if ctx.T is not None and ctx.T > t + 8:
                return False, 'passed turn %d without the text' % t
        return False, 'end of piece'
    except Timeout:
        return None, 'timeout'
    finally:
        signal.alarm(0)


def main():
    G = json.load(open(OUT + '/scan.json'))
    rnd = random.Random(11)
    by = collections.defaultdict(list)
    for g in G:
        for e in g['events']:
            if e[0] in CHECK and e[1] is not None:
                p = piece_path(e[6])
                if p and os.path.getsize(p) < 6_000_000:
                    by[e[0]].append((g['account'], g['kind'], e, p))
    res = {}
    for name in CHECK:
        L = by[name]; rnd.shuffle(L)
        seen = set(); pick = []
        for item in L:
            if item[0] in seen:
                continue
            seen.add(item[0]); pick.append(item)
            if len(pick) == 10:
                break
        rows = []
        for acct, kind, e, p in pick:
            ok, note = check(p, e[1], SCREEN_PAT[name])
            rows.append(dict(account=acct, kind=kind, t=e[1], ok=ok, note=note))
        n_ok = sum(1 for r in rows if r['ok']); n_dec = sum(1 for r in rows if r['ok'] is not None)
        res[name] = dict(n=len(rows), ok=n_ok, decided=n_dec, rows=rows)
        print(name, n_ok, '/', n_dec, flush=True)
    json.dump(res, open(OUT + '/verify.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
