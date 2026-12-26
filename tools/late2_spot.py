#!/usr/bin/env python3
"""Sample detections per detector with their neighbouring raw messages, for manual spot checks.

usage: late2_spot.py EVENTS_JSONL RAWDIR OUT_JSON [n=10]
Writes OUT_JSON = {trick: [{game, t, d, level_name, x, before:[...], after:[...]}]}.  The neighbours are the 3 raw top-line
messages before and after the hit (same game); the raw tables hold the message text exactly as the terminal showed it.
"""
import json, os, re, sys, glob, random, collections
random.seed(5)
ev = [json.loads(l) for l in open(sys.argv[1])]
rawdir = sys.argv[2]; out = sys.argv[3]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 10
by = collections.defaultdict(list)
for e in ev: by[e['trick']].append(e)
files = collections.defaultdict(list)
for f in glob.glob(os.path.join(rawdir, '*.jsonl')):
    m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
    if m: files[m.group(1) + '|' + m.group(2)].append(f)
pick = {}
for tid, L in by.items():
    gs = collections.defaultdict(list)
    for e in L: gs[e['game']].append(e)
    keys = list(gs); random.shuffle(keys)
    sel = []
    for k in keys[:n]: sel.append(random.choice(gs[k]))
    pick[tid] = sel
need = collections.defaultdict(list)
for tid, sel in pick.items():
    for e in sel: need[e['game']].append((tid, e))
res = collections.defaultdict(list)
for g, items in need.items():
    recs = []
    for f in files[g]:
        for l in open(f):
            try: r = json.loads(l)
            except Exception: continue
            if r.get('k') == 'm' and r.get('t') is not None: recs.append((r['t'], r.get('x') or ''))
    recs.sort(key=lambda z: z[0])
    for tid, e in items:
        idx = next((i for i, (t, x) in enumerate(recs) if t == e['t'] and x[:140] == e['x']), None)
        if idx is None: idx = next((i for i, (t, x) in enumerate(recs) if t == e['t']), 0)
        res[tid].append(dict(game=g, kind=e['kind'], t=e['t'], d=e['d'], level_name=e['level_name'], x=e['x'],
                             before=[x[:90] for t, x in recs[max(0, idx - 3):idx]], after=[x[:90] for t, x in recs[idx + 1:idx + 4]]))
json.dump(res, open(out, 'w'))
