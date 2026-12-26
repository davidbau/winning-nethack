"""Soldiers killed (dumplog Vanquished list) for Ludios visitors vs others; K-ration holding against soldiers killed."""
import json, re, os, sys, statistics as st
DL = sys.argv[1]
rows = json.load(open('/tmp/ludios_order.json'))
def vanq(path):
    t = open(path, errors='replace').read()
    m = re.search(r'Vanquished creatures:\n(.*?)(?:\n\n|\n\d+ creatures vanquished)', t, re.S)
    out = {'soldier': 0, 'sergeant': 0, 'lieutenant': 0, 'captain': 0}
    if not m: return None
    for ln in m.group(1).split('\n'):
        mm = re.match(r'\s*(\d+|an?|the) (soldiers?|sergeants?|lieutenants?|captains?)(?! ants?)\b', ln)
        if mm:
            n = 1 if not mm.group(1).isdigit() else int(mm.group(1))
            out[mm.group(2).rstrip('s')] += n
    return out
for d in rows:
    v = vanq(os.path.join(DL, d['file'])); d['vq'] = v
json.dump(rows, open('/tmp/ludios_vq.json', 'w'))
for g in ('asc', 'near'):
    for lab, S_ in (('visited', [d for d in rows if d['grp'] == g and d['ludios_section'] and d['vq'] is not None]),
                    ('not visited', [d for d in rows if d['grp'] == g and not d['ludios_section'] and d['vq'] is not None])):
        tot = [sum(d['vq'].values()) for d in S_]
        print(g, lab, len(S_), 'soldiers+officers killed median', st.median(tot), 'quartiles', [int(x) for x in st.quantiles(tot, n=4)], 'share with 30+', round(sum(1 for x in tot if x >= 30) / len(tot), 2))
        hk = [d for d in S_ if d['k']]; nk = [d for d in S_ if not d['k']]
        print('   K-ration holders', len(hk), 'median soldiers', st.median([sum(d['vq'].values()) for d in hk]) if hk else None, '| non-holders', len(nk), st.median([sum(d['vq'].values()) for d in nk]) if nk else None)
