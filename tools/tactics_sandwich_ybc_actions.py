import json, sys, glob, collections, os
trdir, games, cap = sys.argv[1], sys.argv[2], int(sys.argv[3])
G = {json.loads(l)['seed']: json.loads(l) for l in open(games)}
def state(n, a):
    if a <= 0: return None
    if n <= 2 and a >= 2 and a >= n: return 'sandwich'
    if n >= 3 and a >= n: return 'boxed_open'
    return None
RANK = ['pray', 'elbereth', 'quaff', 'read', 'zap', 'stairs', 'throw', 'melee', 'step', 'wait/other']
out = collections.defaultdict(collections.Counter); waitk = collections.defaultdict(collections.Counter)
for f in sorted(glob.glob(trdir + '/*.log')):
    s = int(os.path.basename(f)[:-4]); g = G.get(s)
    if not g: continue
    a = g['analysis']
    ev = collections.defaultdict(set)
    for p in a.get('prayers', []): ev[p[0]].add('pray')
    for it in a.get('items', []): ev[it[0]].add(it[1])
    for z in a.get('zaps', []): ev[z[0]].add('zap')
    for l in a.get('levels', []):
        if l[3] == 'stairs': ev[l[0]].add('stairs')
    rows = []  # (t, x, y, st, kinds)
    cur = None
    for line in open(f, errors='replace'):
        if line.startswith('fight-pos '):
            p = line.split(); t = int(p[1])
            if t >= cap: break
            if rows and rows[-1][0] == t: continue
            nm=' '.join(p[9:]); rows.append([t, int(p[2]), int(p[3]), None if nm=='floating eye' else state(int(p[4]), int(p[5])), set()])
        elif rows and not line.startswith('n '):
            rows[-1][4].add(line.split(' ', 1)[0])
    for i, r in enumerate(rows):
        if not r[3]: continue
        t = r[0]; k = set()
        for tt in (t, t + 1):
            for e in ev.get(tt, ()): k.add(e)
        if 'strike' in r[4]: k.add('melee')
        if 'missile' in r[4] or 'eye-unblock-throw' in r[4]: k.add('throw')
        if i + 1 < len(rows) and rows[i+1][0] - t <= 1 and (rows[i+1][1], rows[i+1][2]) != (r[1], r[2]): k.add('step')
        act = min(k, key=RANK.index) if k else 'wait/other'
        out[r[3]][act] += 1
        if act == 'wait/other':
            for kk in r[4]: waitk[r[3]][kk] += 1
print(json.dumps({st: dict(c.most_common()) for st, c in out.items()}))
print(json.dumps({st: c.most_common(25) for st, c in waitk.items()}))
