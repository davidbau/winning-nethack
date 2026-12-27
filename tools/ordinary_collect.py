#!/usr/bin/env python3
"""Assemble the committed ordinary-comparison files data/ordinary-*.json from the outputs of tools/ordinary_run.sh (pulled from quadro).
usage: python3 tools/ordinary_collect.py WORKDIR        (WORKDIR holds the files named below; run from the repository root)
Strong players are ascenders and near-ascenders pooled, as tools/brief_pool.py does for the book's figures."""
import json, os, subprocess, sys, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brief_pool import pool_pct, pool_kn
W = sys.argv[1]; T = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(os.path.dirname(T), 'data')
def run(*a): subprocess.run([sys.executable] + [str(x) for x in a], check=True, stdout=subprocess.DEVNULL)
def jl(p): return json.load(open(p))
def dump(name, obj): json.dump(obj, open(os.path.join(D, name), 'w'), indent=1)

# 1. fountains and sinks
fs = {}
for g, kinds, units in (('ordinary', ['ordinary'], 'ord'), ('strong', ['ascended', 'near'], 'strong'), ('ascended', ['ascended'], 'strong'), ('near', ['near'], 'strong')):
    out = f'{W}/fs-{g}.json'; run(os.path.join(T, 'ordinary_fs_tables.py'), f'{W}/{units}-fs-units.json', out, *kinds); fs[g] = jl(out)
dump('ordinary-fountains.json', fs)

# 2. shops
sh = {}
run(os.path.join(T, 'ordinary_shops.py'), f'{W}/ord-events.json', f'{W}/shops-ordinary.json'); sh['ordinary'] = jl(f'{W}/shops-ordinary.json')
run(os.path.join(T, 'ordinary_shops.py'), f'{W}/strong-events.json', f'{W}/shops-strong.json', f'--windows={D}/v2/shopgold2-windows.json', '--no-resale', '--pool=strong'); sh['strong'] = jl(f'{W}/shops-strong.json')
dump('ordinary-shops.json', sh)

# 3. vaults
vt = {}
for g, kinds, rows in (('ordinary', ['ordinary'], 'ord'), ('strong', ['ascended', 'near'], 'strong'), ('ascended', ['ascended'], 'strong'), ('near', ['near'], 'strong')):
    out = f'{W}/vault-{g}.json'; run(os.path.join(T, 'ordinary_vault.py'), 'tables', f'{W}/{rows}-vault-rows.json', '--', out, g, *kinds); vt[g] = jl(out)
dump('ordinary-vaults.json', vt)

# 4. altars: heavy altars (4+ offerings) and conversion, strong from the committed v2 analysis
A = {'strong_source': 'data/v2/group1/altar2-analysis.json (tools/altar2_extract.py and altar2_analyze.py on rawN dd)', 'ordinary_source': 'tools/altar2_extract.py and altar2_analyze.py on the ordinary pieces, no dumplogs'}
st = jl(os.path.join(D, 'v2/group1/altar2-analysis.json')); od = jl(f'{W}/ord-altar2-analysis.json')
def heavy(alt):
    h = [a for a in alt if a['n'] >= 4]
    return {'altars': len(h), 'games': len({(a['game'], a['start']) for a in h}), 'median_offerings': statistics.median(a['n'] for a in h),
            'median_dlvl': statistics.median(a['d'] for a in h if a['d']), 'altars_on_dlvl_1': sum(1 for a in h if a['d'] == 1), 'altars_on_dlvl_5_or_deeper': sum(1 for a in h if a['d'] and a['d'] >= 5),
            'altars_ge10_offerings': sum(1 for a in alt if a['n'] >= 10), 'accounts': len({a['game'] for a in h})}
A['strong'] = heavy(st['altars']); A['ordinary'] = heavy(od['altars'])
Cs = st['summary']['C_denominators']; Co = od['summary']['C_denominators']['ordinary']
def conv(c):
    return {'games_cross_aligned_altar_seen': c['games_cross_aligned_altar_seen'], 'games_attempt': c['games_attempt'], 'games_success': c['games_success'], 'accounts': c['accounts'],
            'share_attempt': [round(100 * c['share_attempt'], 1)] + [round(100 * x, 1) for x in c['share_attempt_90']],
            'share_success': [round(100 * c['share_success'], 1)] + [round(100 * x, 1) for x in c['share_success_90']],
            'tries': c['attempt_success_n'], 'tries_that_worked_share': round(100 * c['attempt_success_rate'], 1)}
A['conversion_ordinary'] = conv(Co)
pa = pool_pct([(100 * c['share_attempt'], 100 * c['share_attempt_90'][0], 100 * c['share_attempt_90'][1], c['games_cross_aligned_altar_seen']) for c in Cs.values()])
ps = pool_pct([(100 * c['share_success'], 100 * c['share_success_90'][0], 100 * c['share_success_90'][1], c['games_cross_aligned_altar_seen']) for c in Cs.values()])
A['conversion_strong'] = {'games_cross_aligned_altar_seen': sum(c['games_cross_aligned_altar_seen'] for c in Cs.values()), 'games_attempt': sum(c['games_attempt'] for c in Cs.values()),
                          'games_success': sum(c['games_success'] for c in Cs.values()), 'share_attempt': [round(x, 1) for x in pa[:3]], 'share_success': [round(x, 1) for x in ps[:3]],
                          'tries': sum(c['attempt_success_n'] for c in Cs.values()), 'tries_that_worked': sum(round(c['attempt_success_rate'] * c['attempt_success_n']) for c in Cs.values()),
                          'expected_by_xl_ascended': st['summary']['C_success_vs_expected_ascended']['expected_by_xl'], 'expected_by_xl_near': st['summary']['C_success_vs_expected_near']['expected_by_xl']}
A['conversion_ordinary']['expected_by_xl'] = od['summary']['C_success_vs_expected_ordinary']['expected_by_xl']
A['conversion_ordinary']['median_xl_of_tries'] = od['summary']['C_attempts_ordinary']['median_xl']
A['conversion_strong']['median_xl_of_tries'] = {k: st['summary'][f'C_attempts_{k}']['median_xl'] for k in ('ascended', 'near')}
A['offering_games'] = {'ordinary': od['summary']['B_games_ordinary'], 'ascended': st['summary']['B_games_ascended'], 'near': st['summary']['B_games_near']}
dump('ordinary-altars.json', A)

# 5. first holy water
run(os.path.join(T, 'ordinary_firsts_km.py'), f'{W}/firsts-km.json', 'strong=ascended,near', 'ordinary=ordinary', f'{W}/strong-firsts.json', f'{W}/ord-firsts.json')
H = jl(f'{W}/firsts-km.json'); osum = jl(f'{W}/ord-firsts-summary.json'); ssum = jl(os.path.join(D, 'v2/group1/firsts-summary.json'))
H['hw_made_start_covered_rows'] = {'ordinary': {k: osum['ordinary|hw_made']['fromstart'][k] for k in ('t', 'd', 'xl', 'n')}}
H['hw_made_start_covered_rows']['ordinary']['turns'] = sorted(r['t'] for r in osum['ordinary|hw_made']['rows'] if r['fromstart'])
rows = [r for k in ('ascended|hw_made', 'near|hw_made') for r in ssum[k]['rows'] if r['fromstart']]
H['hw_made_start_covered_rows']['strong'] = {'n': len(rows), 'turn_q1_median_q3': [sorted(r['t'] for r in rows)[int(len(rows) * .25)], statistics.median(r['t'] for r in rows), sorted(r['t'] for r in rows)[int(len(rows) * .75)]],
                                            'median_dlvl': statistics.median(r['d'] for r in rows if r['d']), 'median_xl': statistics.median(r['xl'] for r in rows if r['xl'])}
dump('ordinary-firsts.json', H)
print('wrote data/ordinary-{fountains,shops,vaults,altars,firsts}.json')
