"""First Mines visit: how deep before the first return to the branch level, from ascender recording pieces that
start at the beginning of the game.  Anchors (Mines entry turn, branch level) come from tools/dungeon_dumplog.py.

usage: dungeon_visits.py DD_JSON RAW_DIR OUT_JSON
"""
import sys, json, glob, os, collections

dd = {(g['name'], g['start']): g for g in json.load(open(sys.argv[1]))}
out = []
for f in sorted(glob.glob(sys.argv[2] + '/*.jsonl')):
    b = os.path.basename(f).replace('.ttyrec.jsonl', '')
    name, start = b.rsplit('-', 1)
    g = dd.get((name, start))
    if not g or 'M' not in g['ev'] or 'branch' not in g: continue
    ser = []
    for l in open(f):
        r = json.loads(l)
        if r.get('k') == 'm' and r.get('t') is not None and r.get('d') is not None:
            ser.append((r['t'], r['d']))
    if not ser: continue
    M, br = g['ev']['M'], g['branch']
    if ser[0][0] > M + 5: continue            # piece starts after Mines entry
    tail = [(t, d) for t, d in ser if t >= M]
    i0 = next((i for i, (t, d) in enumerate(tail) if d > br), None)
    if i0 is None: continue
    tail = tail[i0:]
    ret = next((t for t, d in tail if d <= br), None)
    last = ser[-1][0]
    rec = dict(game=b, branch=br, M=M, last_T=last, T=g['ev'].get('T'), S=g['ev'].get('S'), E=g['ev'].get('E'))
    if ret is None:
        rec['covered'] = False
    else:
        seg = [d for t, d in tail[:next(i for i, (t, d) in enumerate(tail) if d <= br)]]
        rec.update(covered=True, ret=ret, depth=max(seg) - br)   # Mines levels down on the first visit
    out.append(rec)
json.dump(out, open(sys.argv[3], 'w'), indent=1)
cov = [r for r in out if r['covered']]
print(len(out), 'pieces with Mines entry,', len(cov), 'with the first return recorded')
c = collections.Counter(r['depth'] for r in cov); print(sorted(c.items()))
