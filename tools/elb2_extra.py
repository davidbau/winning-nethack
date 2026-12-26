#!/usr/bin/env python3
"""Concentration, from-start timing and old-vs-new for the Elbereth scan.  usage: elb2_extra.py 's0.jsonl,..' labels.json OUT.json 'e0.jsonl,..'"""
import sys, json, collections, statistics, random
scans = [json.loads(l) for f in sys.argv[1].split(',') for l in open(f)]
lab = {x[0].split('/')[-1]: x for x in json.load(open(sys.argv[2]))}
old = [json.loads(l) for f in sys.argv[4].split(',') for l in open(f)]
G = ['ascended', 'near', 'other']
R = {}
# concentration: events per account, top shares
acc = {g: collections.Counter() for g in G}; accT = {g: collections.Counter() for g in G}
for s in scans:
    L = lab.get(s['file'])
    if not L or L[1] not in G: continue
    acc[L[1]][L[2]] += sum(1 for e in s['ev'] if not e[9]); accT[L[1]][L[2]] += sum(s['turns'].values())
R['concentration'] = {}
for g in G:
    tot = sum(acc[g].values()); top = acc[g].most_common(5)
    R['concentration'][g] = {'events': tot, 'accounts_total': len(accT[g]), 'accounts_with_any': sum(1 for v in acc[g].values() if v),
                             'top1_share': round(top[0][1] / tot, 3), 'top3_share': round(sum(v for _, v in top[:3]) / tot, 3),
                             'top5': [(n.__class__ and ('acct%d' % i), v, accT[g][n]) for i, (n, v) in enumerate(top)]}
# from-start pieces: share with an Elbereth engraving by a cutoff, among pieces that were observed at least to the cutoff
R['fromstart'] = {}
for g in G:
    P = [s for s in scans if lab.get(s['file']) and lab[s['file']][1] == g and (s['firstT'] or 9999) < 300]
    row = {'pieces': len(P)}
    for cut in (1000, 2000, 5000, 10000):
        ok = [s for s in P if (s['lastT'] or 0) >= cut]
        hit = [s for s in ok if any(e[0] <= cut and not e[9] for e in s['ev'])]
        row[str(cut)] = [len(hit), len(ok), round(len(hit) / len(ok), 3) if ok else None]
    R['fromstart'][g] = row
# old vs new, all pieces, first 15,000 turns
def first15(s):
    return sum(v for k, v in s['turns'].items() if int(k.split('|')[0]) <= 2)
oldnew = {}
for g in G:
    o_pieces = [s for s in old if lab.get(s['file']) and lab[s['file']][1] == g]
    n_pieces = [s for s in scans if lab.get(s['file']) and lab[s['file']][1] == g]
    oT = sum(sum(s['turns'].values()) for s in o_pieces)
    o_elb = sum(sum(s['cnt'].get('engrave_elb', {}).values()) for s in o_pieces)
    o_dust = sum(sum(s['cnt'].get('engrave_dust', {}).values()) for s in o_pieces)
    o_acc = {lab[s['file']][2] for s in o_pieces if sum(s['cnt'].get('engrave_elb', {}).values())}
    nT = sum(first15(s) for s in n_pieces)
    n_ev = [(lab[s['file']][2], e) for s in n_pieces for e in s['ev'] if e[0] < 15000 and not e[9]]
    oldnew[g] = {'old_pieces': len(o_pieces), 'old_turns': oT, 'old_elb': o_elb, 'old_elb_accounts': len(o_acc), 'old_dust_prompts': o_dust,
                 'new_pieces': len(n_pieces), 'new_turns_0_15k': nT, 'new_elb': len(n_ev), 'new_elb_accounts': len({a for a, _ in n_ev}),
                 'new_prompts_0_15k': None}
R['old_vs_new_0_15k'] = oldnew
# trimmed rates: drop the top-1 account of each cohort
tr = {}
for g in G:
    top = acc[g].most_common(1)[0][0]
    ev = sum(v for n, v in acc[g].items() if n != top); T = sum(v for n, v in accT[g].items() if n != top)
    tr[g] = {'rate_without_top_account': round(1000 * ev / T, 3), 'rate_all': round(1000 * sum(acc[g].values()) / sum(accT[g].values()), 3)}
R['trimmed_all_turns'] = tr
json.dump(R, open(sys.argv[3], 'w'), indent=1)
print(json.dumps(R, indent=1))
