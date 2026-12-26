#!/usr/bin/env python3
"""Print screen crops around detected pet-shoplifting episodes for manual checking.
usage: petshop_spot.py REPLAY_DIR ANALYSIS.json OUTCOME_PREFIX N [seed]"""
import json, os, random, sys, re
rdir, an, pref, n = sys.argv[1:5]; n = int(n); seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
A = json.load(open(an)); cand = []
for p in A:
    for e in p['episodes']:
        if e['outcome'].startswith(pref): cand.append((p, e))
random.Random(seed).shuffle(cand)
def crop(rec, c, w=18, h=2):
    x0, y0 = max(0, c[0] - w), max(1, c[1] - h); rows = rec['map']
    out = []
    for y in range(y0, min(22, c[1] + h + 1)):
        row = list(rows[y - 1])
        for pc in rec['pets']:
            if pc[2] == y: row[pc[1]] = pc[0].upper() if pc[3] == 'r' else pc[0]
        if rec.get('hero') and rec['hero'][1] == y: row[rec['hero'][0]] = '@'
        out.append(''.join(row[x0:x0 + 2 * w + 1]))
    return out
for p, e in cand[:n]:
    recs = [json.loads(l) for l in open(os.path.join(rdir, p['file']))]
    print('=' * 70); print(p['game'], 'Dlvl', e['d'], e['shop'], '| item:', e['item'], '| outcome:', e['outcome'], '| t', e['t'])
    want = [('pick', e['t'], r'picks up'), ('drop', e.get('drop_t'), r'drops'), ('retrieve', e.get('retrieve_t'), r'^[a-zA-Z$] - ')]
    for lab, t, pat in want:
        if t is None: continue
        for r in recs:
            if r['k'] == 'm' and r['t'] == t and re.search(pat, re.sub(r'^\W+', '', r['x'])):
                c = [c for c in r['pets'] if c[3] == 'r'] or r['pets']
                cell = (c[0][1], c[0][2]) if c else tuple(r['hero'])
                print('--', lab, 't', t, ':', r['x'][:90], '| hero', r['hero'])
                print('\n'.join(crop(r, cell)))
                break
