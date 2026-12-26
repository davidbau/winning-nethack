"""Spot-check Ludios entries/exits: replay a piece at native size and print the frames at the first and last Ludios status."""
import os, sys, json, glob, re, bz2
sys.path.insert(0, '/tmp'); import scene_render as S
CACHE = os.path.expanduser('~/nao/ttyrec-cache')
J = {}
for f in glob.glob(os.path.expanduser('~/nao/events/ludios/pieces_*.json')): J.update(json.load(open(f)))
picks = sys.argv[1:]
for b in picks:
    v = J[b]; f = CACHE + '/' + b
    print('=' * 100); print(b, v['grp'], v['role'], 'stays', len(v['stays']))
    rp = S.Replay(f); prev = None; shown = 0
    for n, (ts, data) in enumerate(S.records(f)):
        rp.feed(data)
        if b'Fort Ludios' not in data and b'Dlvl:' not in data: continue
        rowsT = [''.join(rp.screen.buffer[r][c].data for c in range(S.COLS)).rstrip() for r in range(S.ROWS)]
        st = [r for r in range(S.ROWS) if 'St:' in rowsT[r] and 'Dx:' in rowsT[r]]
        if not st: continue
        l2 = rowsT[st[-1] + 1] if st[-1] + 1 < S.ROWS else ''
        here = l2.lstrip().startswith('Fort Ludios')
        if prev is None or here != prev:
            tag = 'ENTER' if here else 'EXIT'
            if prev is None and not here: prev = here; continue
            print('--', tag, 'frame', n)
            print('   top:', rowsT[0][:100]); print('   st1:', rowsT[st[-1]][:100]); print('   st2:', l2[:100])
            at = [(r, rowsT[r].find('@')) for r in range(1, st[-1]) if '@' in rowsT[r]]
            print('   hero rows:', at[:2])
            shown += 1
        prev = here
        if shown >= 6: break
