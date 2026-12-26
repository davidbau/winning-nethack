#!/usr/bin/env python3
"""Infer the terminal a ttyrec piece was recorded on.

rows: the largest absolute cursor row (CSI row;colH) and scroll-region bottom (CSI top;bottom r); NetHack
      draws its two status lines on the last two rows, so this is the terminal height.
cols: the widest text any frame used (menus are right-aligned to the terminal width, so a menu pins it);
      never less than 80.  Estimated from evenly spaced frames, so it is a lower bound.
usage: scene_size.py piece [piece ...]   (run where the ttyrecs are)
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_render as S

CUP = re.compile(rb'\x1b\[(\d+);(\d+)H')
DECSTBM = re.compile(rb'\x1b\[(\d+);(\d+)r')


def terminal_rows(path):
    mx = 0
    for ts, data in S.records(path):
        for m in CUP.finditer(data):
            mx = max(mx, int(m.group(1)))
        for m in DECSTBM.finditer(data):
            mx = max(mx, int(m.group(2)))
    return mx


def terminal_cols(path, samples=120):
    recs = sum(1 for _ in S.records(path))
    step = max(1, recs // samples)
    rp = S.Replay(path)
    mx = 80
    for n, (ts, data) in enumerate(S.records(path)):
        rp.feed(data)
        if n % step == 0:
            sn = S.snapshot(rp.screen)
            mx = max(mx, S.extents(sn)[1])
    return mx


def size_of(path):
    return terminal_rows(path), terminal_cols(path)


if __name__ == '__main__':
    base = os.path.expanduser('~/nao/ttyrec-cache')
    for p in sys.argv[1:]:
        print(p, size_of(p if os.path.exists(p) else os.path.join(base, p)))
