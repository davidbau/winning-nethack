#!/usr/bin/env python3
"""How much of each ascension was recorded: the per-game table data/ascension-recording-coverage.json and the counts.

usage: ascension_recording_coverage.py SCAN.jsonl MANIFEST.json TIMES.json XLOG OUT.json
Turn coverage is the enchant-armor study's (enchant_armor_lib.load_games / coverage: the status-line turn counter of each
recorded piece, clipped at the game length + 50).  'starts' is the first covered turn, 'ends' the last covered turn.
  from_start   starts <= 300                         to_end   game turns - ends <= 300
  both         from_start and to_end                 both80   both and covered fraction >= 0.8
  loose        starts <= 300 and ends >= 0.9 x turns
Games that were not scanned (accounts over the study's caps) are covered from the manifest's first_T / last_T of their
pieces, the same way (source 'manifest').  File-timestamp test (TIMES.json from ttyrec_times.py): first_ok when the earliest
file's first record is at or before game start + 10 s, last_ok when the latest file's last record is at or after the game's
endtime - 60 s; file_complete is both (middle gaps are not checked by it)."""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import enchant_armor_lib as E

scan, manf, timesf, xlog, out = sys.argv[1:6]
games = E.load_games(scan)
G = {}
for k, g in games.items():
    if g['group'] != 'ascended':
        continue
    iv = g['iv']
    G[k] = {'source': 'scan', 'name': g['name'], 'role': g['role'], 'turns': g['turns'], 'pieces': len(g['pieces']),
            'first_T': iv[0][0] if iv else None, 'last_T': iv[-1][1] if iv else None, 'covered': round(g['frac'], 3)}
xrows = {}
for l in open(xlog, errors='replace'):
    d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
    if d.get('death') == 'ascended' and 'name' in d:
        xrows[d['name'] + '-' + d['starttime']] = d
man = collections.defaultdict(list)
for m in json.load(open(manf)):
    if m['group'] == 'ascended':
        man[m['game'][0] + '-' + m['game'][1]].append(m)
for k, ms in man.items():
    if k in G:
        continue
    g = {'pieces': [{'first_T': m['first_T'], 'last_T': m['last_T']} for m in ms], 'turns': int(xrows[k]['turns'])}
    cov, starts, iv = E.coverage(g)
    G[k] = {'source': 'manifest', 'name': xrows[k]['name'], 'role': xrows[k]['role'], 'turns': g['turns'], 'pieces': len(ms),
            'first_T': iv[0][0] if iv else None, 'last_T': iv[-1][1] if iv else None, 'covered': round(cov / max(1, g['turns']), 3)}
T = json.load(open(timesf))
rows = []
for k, x in sorted(xrows.items()):
    g = G.get(k, {'source': 'none', 'name': x['name'], 'role': x['role'], 'turns': int(x['turns']), 'pieces': 0, 'first_T': None,
                  'last_T': None, 'covered': 0.0})
    t = T[k]; fs = [f for f in t['files'] if f[1] is not None]
    first_ok = last_ok = None
    if fs:
        first_ok = min(f[1] for f in fs) <= t['start'] + 10
        last_ok = max(f[2] for f in fs) >= t['end'] - 60
    from_start = g['first_T'] is not None and g['first_T'] <= 300
    to_end = g['last_T'] is not None and g['turns'] - g['last_T'] <= 300
    rows.append(dict(key=k, **g, files=len(fs), file_first_ok=first_ok, file_last_ok=last_ok,
                     file_complete=bool(first_ok and last_ok), from_start=from_start, to_end=to_end,
                     both=from_start and to_end, both80=from_start and to_end and g['covered'] >= 0.8,
                     loose=from_start and g['last_T'] >= 0.9 * g['turns']))
json.dump(rows, open(out, 'w'), indent=1)


def count(rs):
    return {'games': len(rs), 'accounts': len({r['name'] for r in rs}), 'start_le_300': sum(r['from_start'] for r in rs),
            'end_within_300': sum(r['to_end'] for r in rs), 'both': sum(r['both'] for r in rs), 'both80': sum(r['both80'] for r in rs),
            'loose': sum(r['loose'] for r in rs), 'file_complete': sum(r['file_complete'] for r in rs)}


S = [r for r in rows if r['source'] == 'scan']
print('scanned (study set)', count(S))
print('all with recordings', count([r for r in rows if r['source'] != 'none']))
print('all ascensions', count(rows))
print('file-complete:', ', '.join('%s(%s,%d turns,cov %.2f)' % (r['key'], r['role'], r['turns'], r['covered']) for r in rows if r['file_complete']))
