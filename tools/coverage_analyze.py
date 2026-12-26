#!/usr/bin/env python3
"""Per-key use by group from coverage_scan output. usage: coverage_analyze.py scan0.jsonl,scan1.jsonl labels.json OUT.json
Accounts with >= MINT observed turns; per-account share using it at all, per-account median rate per 1,000 turns, pooled rate and ratio asc/other with account-resampled 90% interval."""
import sys, json, collections, random, os, statistics
MINT = 2000
BANDS = os.environ.get('BANDS', '').split(',') if os.environ.get('BANDS') else None
scan = [json.loads(l) for f in sys.argv[1].split(',') for l in open(f)]
lab = {os.path.basename(x[0]): x for x in json.load(open(sys.argv[2]))}
acc = collections.defaultdict(lambda: {'T': 0, 'c': collections.Counter(), 'grp': None, 'first': {}})
for s in scan:
    L = lab.get(s['file'])
    if not L: continue
    a = acc[(L[1], L[2])]; a['grp'] = L[1]; a['T'] += sum(v for b, v in s['turns'].items() if BANDS is None or b in BANDS)
    for k, d in s['cnt'].items(): a['c'][k] += sum(v for b, v in d.items() if BANDS is None or b in BANDS)
G = ['ascended', 'near', 'other']
keep = {g: [a for a in acc.values() if a['grp'] == g and a['T'] >= MINT] for g in G}
keys = sorted({k for a in acc.values() for k in a['c']})
def pooled(A, k):
    T = sum(a['T'] for a in A); return 1000 * sum(a['c'][k] for a in A) / T if T else 0
def ratio_ci(k, reps=300):
    A, O = keep['ascended'], keep['other']; random.seed(3); out = []
    for _ in range(reps):
        sa = [random.choice(A) for _ in A]; so = [random.choice(O) for _ in O]
        po = pooled(so, k)
        if po > 0: out.append(pooled(sa, k) / po)
    out.sort(); return (round(out[int(.05 * len(out))], 2), round(out[int(.95 * len(out))], 2)) if len(out) > 50 else None
rows = []
for k in keys:
    r = {'key': k}
    for g in G:
        A = keep[g]
        if not A: continue
        rates = [1000 * a['c'][k] / a['T'] for a in A]
        r[g] = {'n_acc': len(A), 'share': round(sum(1 for a in A if a['c'][k] > 0) / len(A), 3), 'median_rate': round(statistics.median(rates), 3), 'pooled': round(pooled(A, k), 3), 'events': sum(a['c'][k] for a in A)}
    if 'ascended' in r and 'other' in r and r['other']['pooled'] > 0 and r['ascended']['events'] >= 5:
        r['ratio'] = round(r['ascended']['pooled'] / r['other']['pooled'], 2); r['ratio_ci'] = ratio_ci(k)
    rows.append(r)
json.dump({'accounts': {g: len(keep[g]) for g in G}, 'rows': rows}, open(sys.argv[3], 'w'))
print({g: len(keep[g]) for g in G})
print('| key | asc share | near share | other share | asc median/1k | other median/1k | pooled ratio (90%) |'); print('|---|---|---|---|---|---|---|')
def f(r, g, f_): return r[g][f_] if g in r else '-'
for r in sorted(rows, key=lambda r: -(r.get('ratio') or 0)):
    if 'ascended' not in r or r['ascended']['events'] < 5: continue
    print(f"| {r['key']} | {f(r,'ascended','share')} | {f(r,'near','share')} | {f(r,'other','share')} | {f(r,'ascended','median_rate')} | {f(r,'other','median_rate')} | {r.get('ratio','-')} {r.get('ratio_ci','')} |")
