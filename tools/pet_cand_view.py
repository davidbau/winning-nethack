#!/usr/bin/env python3
"""Show the screens just before and after a descent (run on quadro).  usage: pet_cand_view.py NAME START TURN [before=1] [after=2]"""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_render as S
name, start, T = sys.argv[1], sys.argv[2], int(sys.argv[3])
b = int(sys.argv[4]) if len(sys.argv) > 4 else 1; a = int(sys.argv[5]) if len(sys.argv) > 5 else 2
cache = os.path.expanduser('~/nao/ttyrec-cache')
files = sorted(glob.glob(f'{cache}/{name}-{start}*'))
shown = 0
for path in files:
    rp = S.Replay(path); last = None; seen_t = None
    try:
        for i, (ts, data) in enumerate(S.records(path)):
            rp.feed(data)
            sn = S.snapshot(rp.screen); tt = S.turn_of(sn)
            if tt is None or not (T - b <= tt <= T + a): continue
            txt = '\n'.join(S.text(sn, r)[:80].rstrip() for r in range(24))
            if txt != last and tt != seen_t:
                print(f'=== {os.path.basename(path)} rec {i} T={tt}'); print(txt); shown += 1; seen_t = tt
            last = txt
            if shown >= 6: break
    except Exception as e: print('ERR', e)
    if shown: break
