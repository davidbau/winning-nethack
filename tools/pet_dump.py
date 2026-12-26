#!/usr/bin/env python3
"""Dump distinct screens of a record range (run on quadro).  usage: pet_dump.py PIECE LO HI [rows=24] [width=100]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_render as S
path = os.path.join(os.path.expanduser('~/nao/ttyrec-cache'), sys.argv[1])
lo, hi = int(sys.argv[2]), int(sys.argv[3]); nr = int(sys.argv[4]) if len(sys.argv) > 4 else 24
w = int(sys.argv[5]) if len(sys.argv) > 5 else 100
rp = S.Replay(path); last = None
for i, (ts, data) in enumerate(S.records(path)):
    rp.feed(data)
    if lo <= i <= hi:
        sn = S.snapshot(rp.screen)
        t = '\n'.join(S.text(sn, r)[:w].rstrip() for r in range(nr))
        if t != last:
            print(f'=== rec {i} T={S.turn_of(sn)} cur=({sn["cx"]},{sn["cy"]})'); print(t); last = t
    if i > hi: break
