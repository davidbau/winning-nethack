#!/usr/bin/env python3
"""Add games recorded after the first plan to the enchant-armor scan plan (data/enchant-scan/plan.json).

usage: enchant_armor_plan_add.py PLAN.json XLOG RAWN_DIR TTYREC_DIR OUT.json
Same rules as enchant_armor_plan.py: ascended-group pieces of the rawN manifest (reader 'jsonl', every layout) for games of
1,000+ turns whose account is under the caps, and, for pieces of layout class 'tty', the ttyrec itself (reader 'tty', cal 1) as
the plan has it for the games that came with the pace plan.  Pieces already in the plan (same id and reader) are kept as they
are; only manifest pieces missing from the plan are added, so old games are not re-planned.  Prints the account caps under
this xlog next to the plan's count so a change can be seen."""
import collections, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
plan, xlog, rawdir, ttydir, out = [os.path.expanduser(a) for a in sys.argv[1:6]]
P = json.load(open(plan))
rows = []
for l in open(xlog, errors='replace'):
    d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
    if 'name' in d and 'starttime' in d and 'turns' in d:
        rows.append(d)
n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
print('capped accounts under this xlog', len(skip), 'plan had', P['capped_accounts'])
X = {(r['name'], r['starttime']): r for r in rows}
have = {(p['id'], p['reader']) for p in P['pieces']}
add = []
for m in json.load(open(os.path.join(rawdir, 'MANIFEST.json'))):
    name, start = m['game']
    r = X.get((name, start))
    if r is None or name in skip or int(r['turns']) < 1000 or m['group'] != 'ascended':
        continue
    base = {'id': m['id'], 'key': name + '-' + start, 'name': name, 'start': start, 'group': 'ascended',
            'role': m.get('role') or r.get('role'), 'turns': int(r['turns'])}
    if (m['id'], 'jsonl') not in have:
        add.append(dict(base, reader='jsonl', cal=0, layout=m.get('layout_class'), first_T=m.get('first_T'), last_T=m.get('last_T'),
                        path=os.path.join(rawdir, m['path'])))
    if m['layout_class'] == 'tty' and (m['id'], 'tty') not in have:
        add.append(dict(base, path=os.path.join(ttydir, m['id']), reader='tty', cal=1, layout='tty'))
P['pieces'] += add
P['capped_accounts_new_xlog'] = len(skip)
json.dump(P, open(out, 'w'))
print('added', len(add), collections.Counter((p['reader'], p['layout']) for p in add), 'games', len({p['key'] for p in add}))
