#!/usr/bin/env python3
"""Plan for the enchant-armor scan.  Pieces (one recording file each):
  group ascended / near : the rawN message tables (events/rawN, MANIFEST.json), every layout (tty, curses, small), reader 'jsonl'
  group ordinary        : ttyrec pieces from the pace plan (ac_gainers plan2.json, tty only), reader 'tty'
  group ascended, reader 'tty' with cal=1 : the ascenders' ttyrec pieces too, to compare the two readers on the same games
Account caps are the book cohort's (more than 100 games of 1,000+ turns or more than 500 games of 100+ turns: left out), and
games are 1,000+ turns (xlog).  'near' is the book's near-ascender class: not ascended and (Medusa defeated, Gehennom entered
or deepest level 20+).
usage: enchant_armor_plan.py XLOG RAWN_DIR AC_PLAN2.json OUT.json"""
import collections, json, os, sys
xlog, rawdir, plan2, out = [os.path.expanduser(a) for a in sys.argv[1:5]]
rows = []
for l in open(xlog, errors='replace'):
    d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
    if 'name' in d and 'starttime' in d and 'turns' in d:
        rows.append(d)
n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
X = {(r['name'], r['starttime']): r for r in rows}
pieces = []
man = json.load(open(os.path.join(rawdir, 'MANIFEST.json')))
seen = set()
for m in man:
    name, start = m['game']
    r = X.get((name, start))
    if r is None or name in skip or int(r['turns']) < 1000 or m['id'] in seen:
        continue
    seen.add(m['id'])
    pieces.append({'id': m['id'], 'key': name + '-' + start, 'name': name, 'start': start, 'group': m['group'],
                   'role': m.get('role') or r.get('role'), 'turns': int(r['turns']), 'reader': 'jsonl', 'cal': 0,
                   'layout': m.get('layout_class'), 'first_T': m.get('first_T'), 'last_T': m.get('last_T'),
                   'path': os.path.join(rawdir, m['path'])})
for p in json.load(open(plan2))['pieces']:
    if p['group'] == 'ordinary' or p['group'] == 'ascended':
        q = {k: p[k] for k in ('id', 'key', 'name', 'start', 'group', 'role', 'turns', 'path')}
        q.update({'reader': 'tty', 'cal': 1 if p['group'] == 'ascended' else 0, 'layout': 'tty'})
        pieces.append(q)
json.dump({'pieces': pieces, 'capped_accounts': len(skip)}, open(out, 'w'))
c = collections.Counter((p['group'], p['reader']) for p in pieces)
print(c, 'games', collections.Counter(g for g in {(p['key'], p['group'], p['reader']) for p in pieces} for g in [(g[1], g[2])]))
