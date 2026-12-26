#!/usr/bin/env python3
"""Validate curses_extract output against the dumplog 'Major events' turns.

For each piece in a raw3 directory: find its game (xlog row of the same account whose time span holds the piece
start), read the dumplog's events, and compare
  - 'attained the rank of ... (level N)' turn against the turn of the 'Welcome to experience level N' message,
  - 'entered Home 1, the Quest' / 'entered Fort Ludios' / 'Astral Plane' against the first status location change,
  - the piece's last_T against the game's turns when the piece holds the end of the game.
usage: curses_validate.py RAW3DIR XLOG DUMPLOGDIR OUT.json
"""
import json, os, re, sys, glob, collections

raw3, xlog, dldir, out = sys.argv[1:5]
games = collections.defaultdict(list)
for line in open(xlog, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r and 'starttime' in r:
        games[r['name']].append(r)
RANK = re.compile(r'^\s*(\d+): attained the rank of .*\(level (\d+)\)')
EV = re.compile(r'^\s*(\d+): (.*)$')
res = []
for f in sorted(glob.glob(raw3 + '/*.jsonl')):
    base = os.path.basename(f)[:-6]
    m = re.match(r'(.+?)-(\d{9,10})', base)
    if not m: continue
    name, ts = m.group(1), int(m.group(2))
    cand = [g for g in games.get(name, []) if int(g['starttime']) <= ts + 3600 and int(g.get('endtime', g['starttime'])) >= ts - 3600]
    if not cand: res.append({'piece': base, 'status': 'no game'}); continue
    g = max(cand, key=lambda g: int(g['starttime']))
    dl = os.path.join(dldir, '%s.%s.txt' % (name, g['starttime']))
    recs = [json.loads(l) for l in open(f)]
    H = recs[0]
    row = {'piece': base, 'status': 'ok', 'game_turns': int(g.get('turns', 0)), 'first_T': H.get('first_T'), 'last_T': H.get('last_T'),
           'n_msgs': H.get('n_msgs'), 'layout': H.get('layout') is not None, 'rank_pairs': [], 'loc_pairs': []}
    welcome = {}
    for r in recs[1:]:
        if r.get('k') == 'm':
            mm = re.search(r'Welcome to experience level (\d+)', r['x'])
            if mm and int(mm.group(1)) not in welcome: welcome[int(mm.group(1))] = r['t']
    firstloc = {}
    for r in recs[1:]:
        if r.get('k') == 'L' and r['to'][0] and r['to'][0] not in firstloc:
            firstloc[r['to'][0]] = r['t']
    if os.path.exists(dl):
        for line in open(dl, errors='replace'):
            mm = RANK.match(line)
            if mm:
                t, lv = int(mm.group(1)), int(mm.group(2))
                inside = H['first_T'] is not None and H['first_T'] <= t <= (H['last_T'] or 0)
                if inside: row['rank_pairs'].append([lv, t, welcome.get(lv)])
            mm = EV.match(line)
            if mm:
                t, txt = int(mm.group(1)), mm.group(2)
                for key, pat in (('Home 1', r'entered Home 1'), ('Fort Ludios', r'entered Fort Ludios'), ('Astral Plane', r'Astral Plane')):
                    if re.search(pat, txt) and key in firstloc and H['first_T'] <= t <= H['last_T']:
                        row['loc_pairs'].append([key, t, firstloc[key]])
    row['ends_game'] = H['last_T'] is not None and abs(H['last_T'] - row['game_turns']) <= 3
    res.append(row)
json.dump(res, open(out, 'w'))
ok = [r for r in res if r['status'] == 'ok']
pairs = [(a, b) for r in ok for lv, a, b in r['rank_pairs']]
hit = [(a, b) for a, b in pairs if b is not None]
d = [b - a for a, b in hit]
print('pieces', len(res), 'matched games', len(ok), 'rank events inside piece', len(pairs), 'with Welcome message', len(hit))
if d:
    import statistics
    print('turn diff (curses - dumplog): median', statistics.median(d), 'exact', sum(x == 0 for x in d), 'within 2', sum(abs(x) <= 2 for x in d), 'of', len(d))
lp = [(a, b) for r in ok for k, a, b in r['loc_pairs']]
print('location events', len(lp), 'within 3 turns', sum(abs(a - b) <= 3 for a, b in lp))
print('pieces holding game end', sum(r['ends_game'] for r in ok))
