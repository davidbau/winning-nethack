"""Milestone timing from NAO dumplogs ("Major events" turn stamps) of 954 games that got deep:
383 ascensions and 571 that killed Medusa, entered Gehennom or reached Dlvl 20 and did not ascend.
Usage: python3 tools/timeline.py DUMPLOG_DIR   ->  data/timeline.json"""
import os, re, sys, json, statistics
D = sys.argv[1]
x = {}
for line in open('data/xlogfile.nh500', errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: x[(r['name'], r['starttime'])] = r
MS = [('mines', 'Enter the Mines', r'entered the Gnomish Mines'), ('minetown', 'Reach Minetown', r'reached Mine Town'),
      ('soko', 'Enter Sokoban', r'entered Sokoban'), ('sokoprize', 'Sokoban prize', r'acquired the Sokoban'),
      ('luckstone', "Mines' End luckstone", r"acquired the Mines' End luckstone"), ('bigroom', 'Bigroom', r'entered the Bigroom'),
      ('quest', 'Enter the Quest', r'entered Home 1, the Quest'), ('medusa', 'Kill Medusa', r'killed Medusa'),
      ('gehennom', 'Enter Gehennom', r'entered Gehennom')]
G = []
for f in os.listdir(D):
    m = re.match(r'(.+)\.(\d+)\.txt$', f)
    r = m and x.get((m.group(1), m.group(2)))
    if not r: continue
    t = open(os.path.join(D, f), errors='replace').read()
    ev = {}; i = t.find('Major events:')
    if i >= 0:
        for l in t[i:].splitlines()[2:]:
            mm = re.match(r'\s*(\d+): (.*)', l)
            if not mm:
                if not l.strip(): break
                continue
            for k, _, p in MS:
                if k not in ev and re.search(p, mm.group(2)): ev[k] = int(mm.group(1))
    G.append(dict(asc=r['death'] == 'ascended', turns=int(r['turns']), ev=ev,
                  lud=bool(re.search(r'^ Fort Ludios:\n    Level 1', t, re.M))))
A = [g for g in G if g['asc']]
out = dict(n_asc=len(A), n_other=len(G) - len(A), ludios_asc=sum(g['lud'] for g in A), ludios_other=sum(g['lud'] for g in G if not g['asc']), rows=[])
def row(key, label, val):
    v = [val(g) for g in A]; v = [a for a in v if a is not None]
    q = statistics.quantiles(v, n=10); q4 = statistics.quantiles(v, n=4)
    bins = {'fast': [0, 0], 'typical': [0, 0], 'slow': [0, 0]}
    for g in G:
        t = val(g)
        if t is None: continue
        b = 'fast' if t < q4[0] else 'typical' if t <= q4[2] else 'slow'
        bins[b][0 if g['asc'] else 1] += 1
    vo = [val(g) for g in G if not g['asc']]; vo = [a for a in vo if a is not None]
    qo = statistics.quantiles(vo, n=4) if len(vo) >= 8 else None
    other = dict(n=len(vo), p25=qo[0], med=qo[1], p75=qo[2]) if qo else None
    out['rows'].append(dict(key=key, label=label, n=len(v), other=other, p10=q[0], p25=q4[0], med=q4[1], p75=q4[2], p90=q[8],
                            bins={b: dict(asc=c[0], other=c[1]) for b, c in bins.items()}))
for k, lab, _ in MS: row(k, lab, lambda g, k=k: g['ev'].get(k))
row('end', 'Game ends', lambda g: g['turns'])
json.dump(out, open('data/timeline.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'rows'}))
