"""Summarise Fort Ludios stays seen on tape (data from ludios_pieces.py or v2_ludios_pieces.py).  usage: v2_ludios_analyze.py PIECES_DIR OUT_DIR"""
import json, glob, os, sys, re, collections, statistics as st
D = {}
for f in glob.glob(sys.argv[1] + '/p3_*.json'): D.update(json.load(open(f)))
rows = []
for b, v in D.items():
    for s in v['stays']:
        e = s['entry']; end = s.get('exit') or s.get('last') or e
        T0 = e['T']; T1 = (s.get('exit') or {}).get('T') or s['last']['T']
        depth = None
        if s.get('to'):
            m = re.match(r'Dlvl:(\d+)', s['to']); depth = int(m.group(1)) if m else None
        rows.append(dict(piece=b, key=v['key'], grp=v['grp'], role=v['role'], T0=T0, T1=T1, dur=(T1 - T0) if T1 and T0 else None,
                         xl=e['xl'], hp=e['hp'], mhp=e['mhp'], ac=e['ac'], g_in=e['g'], g_out=end.get('g'), gain=s['gain'], gmax=s['gmax'],
                         depth=depth, ev=s['ev'], rations=s['rations'], conds=s['conds'], exited=bool(s.get('exit')), nmsg=len(s['msgs'])))
json.dump(rows, open(os.path.join(sys.argv[2], 'ludios-stays.json'), 'w'))
def med(l): l = [x for x in l if x is not None]; return (st.median(l), min(l), max(l), len(l)) if l else None
games = collections.defaultdict(list)
for r in rows: games[(r['grp'], r['key'])].append(r)
out = []
for g in ('asc', 'near', 'ord'):
    G = {k: v for k, v in games.items() if k[0] == g}
    S = [r for v in G.values() for r in v]
    long = [r for r in S if (r['dur'] or 0) >= 100]
    peek = [r for r in S if r['dur'] is not None and r['dur'] < 30]
    out.append(f'## {g}: {len(G)} games on tape, {len(S)} stays, {len(long)} of 100 or more turns, {len(peek)} of under 30 turns')
    for lab, L in (('long stays', long),):
        if not L: continue
        out.append(f'- {lab} ({len(L)} stays in {len({r["key"] for r in L})} games, {len({r["key"].split("|")[0] for r in L})} accounts)')
        out.append(f'  - entry turn {med([r["T0"] for r in L])}; XL {med([r["xl"] for r in L])}; HP {med([r["mhp"] for r in L])}; AC {med([r["ac"] for r in L])}; gold carried in {med([r["g_in"] for r in L])}; gold out {med([r["g_out"] for r in L if r["exited"]])}')
        out.append(f'  - duration turns {med([r["dur"] for r in L])}; portal level (from exit line) {med([r["depth"] for r in L])}')
        out.append(f'  - gold gained (sum of rises in $) {med([r["gain"] for r in L])}; max $ {med([r["gmax"] for r in L])}')
        ks = collections.Counter()
        for r in L:
            for k, n in r['ev'].items(): ks[k] += n
        out.append(f'  - messages (deduped): {dict(ks)}')
        out.append('  - stays with kill-soldier messages: %d of %d; with ration pickup messages: %d; with K-ration: %d; with Lev/Fly in status: %d' % (
            sum(1 for r in L if r['ev'].get('killsol')), len(L), sum(1 for r in L if r['rations']), sum(1 for r in L if any(x[2] == 'K' for x in r['rations'])), sum(1 for r in L if 'Lev' in r['conds'] or 'Fly' in r['conds'])))
        out.append('  - stays that fell in the water: %d; boulder/ice crossing messages: %d' % (sum(1 for r in L if r['ev'].get('water')), sum(1 for r in L if r['ev'].get('boulder') or r['ev'].get('ice'))))
    out.append('- every stay:')
    for r in sorted(S, key=lambda r: (r['key'], r['T0'])):
        rt = ','.join(f'{a}{c}' for _, a, c, _ in r['rations'][:3])
        out.append(f'  - {r["role"]} {r["key"].split("|")[0][:3]}.. T{r["T0"]}->{r["T1"]} ({r["dur"]}) depth {r["depth"]} XL{r["xl"]} HP{r["mhp"]} AC{r["ac"]} $in {r["g_in"]} out {r["g_out"]} gain {r["gain"]} ev {r["ev"]} rations [{rt}]')
open(os.path.join(sys.argv[2], 'ludios-stays-report.txt'), 'w').write('\n'.join(out))
print('\n'.join(out[:60]))
