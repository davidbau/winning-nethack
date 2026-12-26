#!/usr/bin/env python3
"""Extra prayer cuts: rate ratios, altar-water prayers, bad outcomes, first-prayer rows.  usage: prayer_extra.py 'scan files' OUT.json"""
import sys, json, collections, random, statistics
sys.argv = [sys.argv[0]] + sys.argv[1:]
S = [json.loads(l) for f in sys.argv[1].split(',') for l in open(f)]
def merge(prs):
    out = []
    for p in sorted(prs, key=lambda p: p['T']):
        if out and p['T'] - out[-1]['T'] <= 40 and p['god'] == out[-1]['god']:
            out[-1]['out'] = {**p['out'], **out[-1]['out']}
        else: out.append(dict(p))
    return out
for s in S: s['prayers'] = merge(s['prayers'])
G = ['ascended', 'near', 'other']
acc = {g: collections.defaultdict(lambda: {'t': 0, 'pr': []}) for g in G}
for s in S:
    a = acc[s['group']][s['acct']]; a['t'] += sum(s['turns'].values())
    for p in s['prayers']: a['pr'].append(dict(p, piece=s['file']))
E = {g: [a for a in acc[g].values() if a['t'] >= 1000] for g in G}
def rate(A): 
    n = sum(a['t'] for a in A); return 1000 * sum(len(a['pr']) for a in A) / n if n else None
def boot_ratio(A, B, reps=500):
    random.seed(9); o = []
    for _ in range(reps):
        a = rate([random.choice(A) for _ in A]); b = rate([random.choice(B) for _ in B])
        if a is not None and b: o.append(a / b)
    o.sort(); return [round(o[int(.05 * len(o))], 2), round(o[int(.95 * len(o)) - 1], 2)]
out = {'rate_ratio': {'asc_vs_ord': [round(rate(E['ascended']) / rate(E['other']), 2), boot_ratio(E['ascended'], E['other'])],
                      'near_vs_ord': [round(rate(E['near']) / rate(E['other']), 2), boot_ratio(E['near'], E['other'])]}, 'altar': {}, 'bad': {}, 'accounts': {}}
for g in G:
    A = [a for a in acc[g].values() if a['pr']]
    allp = [p for a in A for p in a['pr']]
    alt = [p for p in allp if 'altar_pot' in p['out']]
    byacct_alt = collections.Counter(p['piece'].split('-')[0] for p in alt)
    nt = [p for p in allp if p['HP'] is not None and not (p['hs'] in ('W', 'F', 'H'))]
    out['altar'][g] = {'prayers': len(allp), 'altar_water_prayers': len(alt), 'accounts_with_prayers': len(A),
                       'accounts_with_altar_water_prayer': len(byacct_alt), 'accounts_with_3plus': sum(1 for v in byacct_alt.values() if v >= 3),
                       'top_account_share_of_altar_prayers': round(max(byacct_alt.values()) / len(alt), 3) if alt else None,
                       'median_prayers_per_account': statistics.median([len(a['pr']) for a in A])}
    bad = [p for p in allp if any(k in p['out'] for k in ('displeased', 'relearn', 'angered', 'black_glow', 'minion', 'fry', 'gehennom')) and 'shimmer' not in p['out']]
    out['bad'][g] = [{'T': p['T'], 'D': p['D'], 'XL': p['XL'], 'HP': p['HP'], 'MHP': p['MHP'], 'hs': p['hs'], 'out': sorted(p['out'])} for p in bad]
    # prayers by hp-fraction bands (state before)
    fr = [p['HP'] / p['MHP'] for p in allp if p['HP'] is not None and p['MHP']]
    out['accounts'][g] = {'prayers_with_hp': len(fr), 'frac_ge_0.99': round(sum(1 for f in fr if f >= .99) / len(fr), 3) if fr else None,
                          'frac_le_0.34': round(sum(1 for f in fr if f <= .34) / len(fr), 3) if fr else None,
                          'weak_or_faint_state': round(sum(1 for p in allp if p['hs'] in ('W', 'F')) / len(allp), 3) if allp else None}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print(json.dumps(out, indent=1)[:3500])
