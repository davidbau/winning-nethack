#!/usr/bin/env python3
"""How many pieces/frames relay out cleanly to 80x24?  usage: scene_stats.py N_PIECES [seed]  (run on quadro)"""
import glob, os, random, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_render as S, scene_size as Z
files = sorted(glob.glob(os.path.expanduser('~/nao/ttyrec-cache/*.ttyrec*')))
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
sample = random.sample(files, int(sys.argv[1]))
tot = collections.Counter(); sizes = collections.Counter(); piece_ok = 0; pieces = 0
for f in sample:
    try:
        n = sum(1 for _ in S.records(f))
        if n < 400:
            continue
        rows = Z.terminal_rows(f)
        step = max(1, n // 40)
        rp = S.Replay(f); ok = clean = 0; frames = 0; cols = 80
        for i, (ts, data) in enumerate(S.records(f)):
            rp.feed(data)
            if i % step == 0 and i > 100:
                sn = S.snapshot(rp.screen)
                if S.status_row(sn) is None:
                    continue
                frames += 1; cols = max(cols, S.extents(sn)[1])
                if S.clean(sn):
                    clean += 1
                    if S.relayout(sn) is not None:
                        ok += 1
        pieces += 1
        sizes[(('24' if rows <= 24 else '25-30' if rows <= 30 else '31+'), ('80' if cols <= 80 else '81-100' if cols <= 100 else '101+'))] += 1
        tot['frames'] += frames; tot['clean'] += clean; tot['ok'] += ok
        if frames and ok / frames >= 0.5:
            piece_ok += 1
    except Exception as e:
        print('skip', f, e)
print('pieces', pieces, 'pieces with >=50% frames relaying out', piece_ok, dict(tot))
print('sizes (rows, cols):', dict(sizes))
