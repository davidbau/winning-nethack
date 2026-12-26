#!/usr/bin/env python3
"""List candidate moments for scenes: regex over the message tables, with the piece's charset.

usage: scene_find.py REGEX [maxhits]  (run on quadro)
"""
import glob, json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_render as S
RAW = os.path.expanduser('~/nao/events/raw')
CACHE = os.path.expanduser('~/nao/ttyrec-cache')
pat = re.compile(sys.argv[1]); maxhits = int(sys.argv[2]) if len(sys.argv) > 2 else 40
hits = collections.defaultdict(list)
for f in sorted(glob.glob(RAW + '/*.jsonl')):
    first = None; rows = []
    with open(f) as fh:
        for line in fh:
            if '"k": "H"' in line or '"k":"H"' in line:
                first = json.loads(line); continue
            if pat.search(line):
                try: e = json.loads(line)
                except Exception: continue
                if e.get('k') == 'm' and pat.search(e.get('x') or ''):
                    rows.append(e)
    if rows:
        hits[(os.path.basename(f), first['file'] if first else None)] = rows
print(len(hits), 'pieces with hits')
n = 0
for (jf, tf), rows in hits.items():
    e = rows[0]
    path = os.path.join(CACHE, tf) if tf else None
    ok = path and os.path.exists(path)
    cs = S.charset_of(path) if ok else '-'
    print(f'{jf[:-6]} hits={len(rows)} T={e["t"]} d={e["d"]} xl={e["xl"]} hp={e["hp"]}/{e["mhp"]} {cs} :: {e["x"][:100]}')
    n += 1
    if n >= maxhits: break
