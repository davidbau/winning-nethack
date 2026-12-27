"""XL at death for near-ascender and ascender dumplogs (needs data/dumplogs-all-scan/, copied from the dumplog archive)."""
import sys, glob, re, collections, statistics as st, os, json
sys.path.insert(0, os.path.dirname(__file__))
import cohort_util as cu, killers_stage as ks
c = cu.load()
by = collections.defaultdict(list)
for r in c: by[(r['name'], r['turns'])].append(r)
g = collections.defaultdict(list); asc = []; miss = 0
for f in glob.glob('data/dumplogs-all-scan/*.txt'):
    name = os.path.basename(f)[:-4].rsplit('.', 1)[0]
    m = re.search(r'Xp:(\d+)(?:/\d+)?\s+T:(\d+)', open(f, errors='replace').read())
    rs = by.get((name, m.group(2))) if m else None
    if not rs: miss += 1; continue
    r = rs[0]
    if r['death'] == 'ascended': asc.append(int(m.group(1)))
    elif ks.near(r) and r['dead']: g[ks.stage(r)].append(int(m.group(1)))
out = {s: [len(v), st.median(v), st.quantiles(v, n=4) if len(v) > 4 else None] for s, v in g.items()}
out['ascended'] = [len(asc), st.median(asc), st.quantiles(asc, n=4)]
json.dump(out, open('data/killers-xl.json', 'w'), indent=1)
print(miss, json.dumps(out, indent=0))
