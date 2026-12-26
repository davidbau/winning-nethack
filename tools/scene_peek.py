#!/usr/bin/env python3
"""Print settled frames (record index, T, message rows) of a piece in a turn window.

usage: scene_peek.py PIECE T_LO T_HI [rows_to_show=2] [gap=0.18]   (PIECE: basename in ~/nao/ttyrec-cache)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_render as S
piece = os.path.join(os.path.expanduser('~/nao/ttyrec-cache'), sys.argv[1])
lo, hi = int(sys.argv[2]), int(sys.argv[3])
nrows = int(sys.argv[4]) if len(sys.argv) > 4 else 2
gap = float(sys.argv[5]) if len(sys.argv) > 5 else 0.18
fr = S.settled(piece, lo, hi, gap=gap)
print(len(fr), 'settled frames;', S.charset_of(piece))
for i, ts, sn in fr:
    msg = ' | '.join(S.text(sn, r).rstrip()[:78] for r in range(nrows) if S.text(sn, r).strip())
    print(f'{i:6d} T={S.turn_of(sn)} {msg}')
