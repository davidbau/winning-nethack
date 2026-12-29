import json, sys, glob, collections, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sw_ybcact_core.py')).read()) if False else None
trdir, games = sys.argv[1], sys.argv[2]
G = {json.loads(l)['seed']: json.loads(l) for l in open(games)}
def state(n, a):
    if a <= 0: return None
    if n <= 2 and a >= 2 and a >= n: return 'sandwich'
    return None
res = collections.defaultdict(lambda: [0, 0])
for f in sorted(glob.glob(trdir + '/*.log')):
    s = int(os.path.basename(f)[:-4]); g = G.get(s)
    if not g: continue
    dturn = g['turns'] if g.get('stopReason') == 'death' else None
    a = g['analysis']; ev = collections.defaultdict(set)
    for p in a.get('prayers', []): ev[p[0]].add('pray')
    for it in a.get('items', []): ev[it[0]].add(it[1])
    rows = []
    for line in open(f, errors='replace'):
        if line.startswith('fight-pos '):
            p = line.split(); t = int(p[1])
            if rows and rows[-1][0] == t: continue
            nm = ' '.join(p[9:])
            rows.append([t, None if nm == 'floating eye' else state(int(p[4]), int(p[5])), set()])
        elif rows and not line.startswith('n '):
            rows[-1][2].add(line.split(' ', 1)[0])
    ep = None
    def close(e):
        a0, b0, ks = e
        died = dturn is not None and a0 <= dturn <= b0 + 30
        cls = 'pray' if 'pray' in ks else 'elbereth' if 'elbereth' in ks else 'attack only' if ks & {'melee', 'throw'} else 'neither'
        res[cls][0] += 1; res[cls][1] += died
    for r in rows:
        if r[1] != 'sandwich':
            if ep and r[0] - ep[1] > 2: close(ep); ep = None
            continue
        ks = set()
        for tt in (r[0], r[0] + 1): ks |= ev.get(tt, set())
        if 'strike' in r[2]: ks.add('melee')
        if 'missile' in r[2]: ks.add('throw')
        if ep and r[0] - ep[1] <= 2: ep = (ep[0], r[0], ep[2] | ks)
        else:
            if ep: close(ep)
            ep = (r[0], r[0], ks)
    if ep: close(ep)
print(json.dumps({k: v for k, v in res.items()}))
