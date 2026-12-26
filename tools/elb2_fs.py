#!/usr/bin/env python3
"""From-start pieces: share with an Elbereth engraving by turn N, account-resampled 90% intervals; also asc role mix of those pieces.
usage: elb2_fs.py 's0.jsonl,..' labels.json OUT.json"""
import sys, json, collections, random
scans = [json.loads(l) for f in sys.argv[1].split(',') for l in open(f)]
lab = {x[0].split('/')[-1]: x for x in json.load(open(sys.argv[2]))}
G = ['ascended', 'near', 'other']; out = {}
random.seed(3)
for g in G:
    P = [(lab[s['file']][2], lab[s['file']][4], s) for s in scans if lab.get(s['file']) and lab[s['file']][1] == g and (s['firstT'] or 9999) < 300]
    out[g] = {'accounts': len({a for a, _, _ in P}), 'pieces': len(P), 'roles': dict(collections.Counter(r for _, r, _ in P).most_common(6))}
    for cut in (1000, 2000, 5000, 10000):
        ok = [(a, s) for a, _, s in P if (s['lastT'] or 0) >= cut]
        hit = lambda s: any(e[0] <= cut and not e[9] for e in s['ev'])
        by = collections.defaultdict(list)
        for a, s in ok: by[a].append(hit(s))
        accs = list(by)
        def share(sel):
            h = n = 0
            for a in sel:
                h += sum(by[a]); n += len(by[a])
            return h / n if n else None
        vals = sorted(v for v in (share([random.choice(accs) for _ in accs]) for _ in range(500)) if v is not None)
        out[g][str(cut)] = {'hit': sum(hit(s) for _, s in ok), 'n': len(ok), 'accts': len(accs), 'share': round(share(accs), 3),
                            'ci': [round(vals[25], 3), round(vals[474], 3)]}
    f1 = sorted(min(e[0] for e in s['ev'] if not e[9]) for _, _, s in P if any(not e[9] for e in s['ev']))
    out[g]['first_turn'] = {'n': len(f1), 'median': f1[len(f1) // 2] if f1 else None, 'q1': f1[len(f1) // 4] if f1 else None, 'q3': f1[3 * len(f1) // 4] if f1 else None}
json.dump(out, open(sys.argv[3], 'w'), indent=1); print(json.dumps(out))
