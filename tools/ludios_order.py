"""Order of Fort Ludios against Medusa, Castle, Gehennom from dumplog Major events; deaths there; portal depth."""
import json, re, os, sys, glob, statistics as st, collections
DL = sys.argv[1]; 
G = {(d['name'], d['file'].split('.')[1]): d for d in json.load(open('/tmp/ludios_dumplog.json'))}
rows = []
for k, d in G.items():
    f = os.path.join(DL, d['file']); t = open(f, errors='replace').read()
    ev = {}
    for m in re.finditer(r'^\s*(\d+): (.+)$', t, re.M):
        ev.setdefault(m.group(2).strip(), int(m.group(1)))
    def first(pat):
        v = [tt for s, tt in ev.items() if re.search(pat, s)]
        return min(v) if v else None
    d['t_croesus'] = first(r'killed Croesus'); d['t_medusa'] = first(r'killed Medusa'); d['t_gehen'] = first(r'entered Gehennom')
    d['t_quest'] = first(r'entered the Quest|Quest'); d['t_castle'] = first(r'Castle|wand of wishing')
    d['t_amulet'] = first(r'Bell|Candelabrum')
    dm = re.search(r'(?:killed|turned to stone|died|burned|dissolved|crushed|drowned)[^\n]{0,80} in Fort Ludios', t[:8000])
    d['died_in_ludios'] = bool(re.search(r'in Fort Ludios', t[:3000]))
    rows.append(d)
json.dump(rows, open('/tmp/ludios_order.json', 'w'))
for g in ('asc', 'near'):
    R = [d for d in rows if d['grp'] == g]
    V = [d for d in R if d['ludios_section']]
    C = [d for d in V if d['t_croesus']]
    print(g, 'games', len(R), 'visited', len(V), 'croesus turn', len(C), 'died there', sum(d['died_in_ludios'] for d in R))
    pre = [d for d in C if d['t_medusa'] and d['t_croesus'] < d['t_medusa']]
    post = [d for d in C if d['t_medusa'] and d['t_croesus'] >= d['t_medusa']]
    print('  croesus before medusa', len(pre), 'after medusa', len(post), 'no medusa event', sum(1 for d in C if not d['t_medusa']))
    pg = [d for d in C if d['t_gehen'] and d['t_croesus'] > d['t_gehen']]
    print('  croesus after entering Gehennom', len(pg), 'of', sum(1 for d in C if d['t_gehen']))
    ts = [d['t_croesus'] for d in C]
    print('  croesus turn quartiles', [int(x) for x in st.quantiles(ts, n=4)] if len(ts) > 3 else ts)
    pl = collections.Counter(d['portal_level'] for d in V)
    print('  portal level dist', sorted(pl.items(), key=lambda z: (z[0] is None, z[0])))
    # role split
    rc = collections.Counter(d['role'] for d in V); rn = collections.Counter(d['role'] for d in R)
    print('  by role visited/n', {r: f'{rc[r]}/{rn[r]}' for r in sorted(rn)})
    # K-ration holders
    for lab, S_ in (('visited', V), ('not visited', [d for d in R if not d['ludios_section']])):
        n = len(S_); k = [d['k'] for d in S_]
        print('  ', lab, n, 'hold K', sum(1 for x in k if x), 'mean K', round(sum(k) / max(n, 1), 2), 'median among holders', st.median([x for x in k if x]) if any(k) else None, 'hold C', sum(1 for d in S_ if d['c']))
