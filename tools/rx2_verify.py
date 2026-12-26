#!/usr/bin/env python3
"""Compare native-size raw2 pieces with the old raw pieces on status fields and message coverage.
usage: rx2_verify.py OLDDIR NEWDIR LIST.txt N OUT.json   (random sample of N pieces from LIST)"""
import json, os, random, sys, statistics
old, new, lst, n, out = sys.argv[1:6]
names = [l.strip() for l in open(lst) if l.strip() and os.path.exists(os.path.join(new, l.strip()))]
random.seed(3); sample = random.sample(names, min(int(n), len(names)))
def load(p):
    H = None; M = []
    for line in open(p):
        r = json.loads(line)
        if r['k'] == 'H': H = r
        elif r['k'] == 'm': M.append(r)
    return H, M
rows = []
for f in sample:
    ho, mo = load(os.path.join(old, f)); hn, mn = load(os.path.join(new, f))
    # status agreement: for each old record find a new record with same t and compare hp/ac/d/xl/g
    bynew = {}
    for r in mn: bynew.setdefault(r['t'], r)
    agree = {k: [0, 0] for k in ('hp', 'ac', 'd', 'xl', 'g', 'mhp')}
    for r in mo:
        q = bynew.get(r['t'])
        if q is None: continue
        for k in agree:
            agree[k][1] += 1; agree[k][0] += (r.get(k) == q.get(k))
    # message coverage: each old text (stripped of --More--) appears as a prefix/substring in some new record at the same turn
    newtxt = {}
    for r in mn: newtxt.setdefault(r['t'], []).append(r['x'])
    cov = tot = 0
    for r in mo:
        tot += 1
        if any(r['x'][:60] in x for x in newtxt.get(r['t'], [])): cov += 1
    rows.append({'file': f, 'iface': hn.get('iface'), 'cols': hn.get('cols'), 'rows': hn.get('rows'), 'old_msgs': len(mo), 'new_msgs': len(mn),
                 'old_lastT': ho['last_T'], 'new_lastT': hn['last_T'], 'covered': cov, 'covtot': tot, 'agree': agree, 'long': hn.get('long_msgs')})
S = {k: [sum(r['agree'][k][0] for r in rows), sum(r['agree'][k][1] for r in rows)] for k in ('hp', 'ac', 'd', 'xl', 'g', 'mhp')}
tot = {'pieces': len(rows), 'old_msgs': sum(r['old_msgs'] for r in rows), 'new_msgs': sum(r['new_msgs'] for r in rows),
       'covered': sum(r['covered'] for r in rows), 'covtot': sum(r['covtot'] for r in rows), 'lastT_same': sum(r['old_lastT'] == r['new_lastT'] for r in rows), 'status_agree': S}
json.dump({'tot': tot, 'rows': rows}, open(out, 'w'), indent=1)
print(json.dumps(tot))
