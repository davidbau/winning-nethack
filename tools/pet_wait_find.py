#!/usr/bin/env python3
"""Find 'waited for the pet on the stairs, then went down with it' moments (run on quadro).
usage: pet_wait_find.py [maxpieces]   Candidates come from rawN level records (pet adjacent when leaving a Dlvl <= 3,
turn < 3000, 80-column tty piece).  The ttyrec is replayed; a hit is a stretch where the cursor stays put for >= 3 turns,
no d/f/u is adjacent at its start and one is adjacent at its end, followed by the Dlvl change."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_render as S
R = os.path.expanduser('~/nao/events/rawN'); C = os.path.expanduser('~/nao/ttyrec-cache')
m = json.load(open(R + '/MANIFEST.json'))
cands = []
for e in m:
    if e['layout_class'] != 'tty' or e['group'] not in ('ascended', 'near'): continue
    h = json.loads(open(os.path.join(R, e['path'])).readline())
    if (h.get('cols') or 999) > 100 or (h.get('rows') or 99) > 27: continue
    for l in open(os.path.join(R, e['path'])):
        if '"k":"L"' not in l: continue
        r = json.loads(l)
        if r['t'] is None or r['t'] > 3000 or r['hallu'] or not r['to'] or r['to'][1] <= r['from'][1] or r['from'][1] > 3: continue
        if any(c[0] in 'dfu' for c in r['before']):
            cands.append((h['file'], r['t'], r['from'][1], r['to'][1], e['id'])); break
print(len(cands), 'candidate pieces', flush=True)
DL = re.compile(r'Dlvl:(\d+)')
def pets_adj(sn, cx, cy):
    n = 0
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if (dx or dy) and 0 <= cy + dy < len(sn['rows']) and 0 <= cx + dx < len(sn['rows'][0]):
                if sn['rows'][cy + dy][cx + dx][0] in 'dfu': n += 1
    return n
for fn, t, fd, td, pid in cands[:int(sys.argv[1]) if len(sys.argv) > 1 else 40]:
    p = os.path.join(C, fn)
    if not os.path.exists(p): p = p + '.bz2' if not os.path.exists(p + '.bz2') is False else p
    if not os.path.exists(p): continue
    rp = S.Replay(p); hist = []; lastd = None
    for i, (ts, data) in enumerate(S.records(p)):
        rp.feed(data)
        T = S.fast_T(rp.screen)
        if T is None: continue
        if T > t + 3: break
        sn = S.snapshot(rp.screen)
        line = S.text(sn, S.status_row(sn)+1) if S.status_row(sn) is not None else ''
        d = DL.search(line); d = int(d.group(1)) if d else None
        if d is None: continue
        if lastd is not None and d == td and lastd == fd:
            # descent: look back
            w = [h for h in hist if h[1] >= T - 25]
            stat = None
            run = []
            for h in w:
                if run and h[2] == run[0][2]: run.append(h)
                else: run = [h]
            same = [h for h in w if h[2] == w[-1][2]]
            ts_ = sorted({h[1] for h in same})
            if os.environ.get('DBG'): print(fn, 'descent T', T, 'wait turns', len(ts_), [h[3] for h in same][:3], [h[3] for h in same][-3:], flush=True)
            if len(ts_) >= 4:
                a0 = [h for h in same if h[1] == ts_[0]][0]; a1 = [h for h in same if h[1] == ts_[-1]][-1]
                if a0[3] == 0 and a1[3] > 0:
                    print(fn, 'rec', same[0][0], '->', i, 'T', ts_[0], ts_[-1], 'Dlvl', fd, '->', td, flush=True)
            if os.environ.get('DBG2'):
                for h in hist[-6:]: print(h)
            break
        lastd = d
        if sn['cy'] >= 1: hist.append((i, T, (sn['cx'], sn['cy']), pets_adj(sn, sn['cx'], sn['cy'])))
