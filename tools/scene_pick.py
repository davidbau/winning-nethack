#!/usr/bin/env python3
"""For a message regex, list pieces where the message appears on a CLEAN frame.

usage: scene_pick.py REGEX [maxpieces=30] [charsets=dec,ibm,ascii]   (run on quadro)
prints: piece, record index of the first clean frame showing the message, T, Dlvl, charset
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_render as S
RAW = os.path.expanduser('~/nao/events/raw'); CACHE = os.path.expanduser('~/nao/ttyrec-cache')
pat = re.compile(sys.argv[1]); maxp = int(sys.argv[2]) if len(sys.argv) > 2 else 30
want = (sys.argv[3] if len(sys.argv) > 3 else 'dec,ibm,ascii').split(',')
tf_list = []
for f in sorted(glob.glob(RAW + '/*.jsonl')):
    first = None; hit = False
    with open(f) as fh:
        for line in fh:
            if first is None and '"k": "H"' in line:
                first = json.loads(line); continue
            if pat.search(line):
                hit = True; break
    if hit and first:
        tf_list.append(first['file'])
n = 0
for tf in tf_list:
    path = os.path.join(CACHE, tf)
    if not os.path.exists(path):
        continue
    cs = S.charset_of(path)
    if cs not in want:
        continue
    found = None
    for i, ts, scr in S.Replay(path):
        top = ' '.join(''.join(c.data for c in (scr.buffer[r][x] for x in range(80))) for r in range(3))
        if pat.search(top):
            sn = S.snapshot(scr)
            if S.clean(sn):
                found = (i, S.turn_of(sn), S.text(sn, 23)[:12].strip()); break
    print(tf, cs, found, flush=True)
    n += 1
    if n >= maxp:
        break
