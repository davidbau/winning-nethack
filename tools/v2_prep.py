#!/usr/bin/env python3
"""Prepare the rawN-based inputs for the group-1 rerun (run on quadro).
usage: v2_prep.py VARIANT      VARIANT = dd   tty and curses pieces; curses pieces pass through v2_dedupe
                                         tty   tty pieces only (the control: no curses reader involved)
                                         raw   tty and curses pieces, no dedupe (the first v2 run)
Writes ~/nao/events/v2/ev_<VARIANT>/{raw (one record per message), pieces.json} and the fake home
~/nao/v2home_<VARIANT>/nao/{events/raw -> that directory, xlog500.txt, dumplogs}."""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn
import rx2_messages as rm
from v2_dedupe import dedupe

var = sys.argv[1]
base = os.path.expanduser('~/nao/events/v2/ev_' + var)
raw = base + '/raw'
os.makedirs(raw, exist_ok=True)
layouts = ('tty',) if var == 'tty' else ('tty', 'curses')
G = collections.OrderedDict()
x = {(r['name'], r['starttime']): r for r in rawn.load_xlog()}
nin = nout = ndrop = 0
stats = collections.defaultdict(lambda: [0, 0])
for e in rawn.iter_pieces(layouts=layouts):
    lines = open(e['full_path']).read().splitlines()
    recs = [json.loads(l) for l in lines]
    ms = [r for r in recs if r['k'] == 'm']
    drop = set()
    if var == 'dd' and e['layout_class'] == 'curses':
        drop = dedupe([(r['t'], r['x']) for r in ms])
    stats[e['layout_class']][0] += len(ms); stats[e['layout_class']][1] += len(drop)
    mi = 0
    with open(os.path.join(raw, e['id'] + '.jsonl'), 'w') as fo:
        for r in recs:
            if r['k'] != 'm':
                fo.write(json.dumps(r, separators=(',', ':')) + '\n'); continue
            keep = mi not in drop; mi += 1
            if not keep:
                continue
            nin += 1
            parts = [p for p in rm.SPLIT.split(rm.MORE.sub('  ', r['x'])) if p.strip()]
            if len(parts) <= 1:
                r['x'] = parts[0] if parts else r['x']; fo.write(json.dumps(r, separators=(',', ':')) + '\n'); nout += 1; continue
            for p in parts:
                q = dict(r); q['x'] = p
                if not rm.MAPTAG.search(p):
                    q.pop('win', None); q.pop('hx', None)
                fo.write(json.dumps(q, separators=(',', ':')) + '\n'); nout += 1
    k = tuple(e['game']); r = x[k]
    g = G.setdefault(k, {'game': '%s-%s' % k, 'kind': 'ascended' if r['death'] == 'ascended' else 'near', 'role': r['role'], 'pieces': [],
                         'turns': int(r['turns']), 'maxlvl': int(r['maxlvl']), 'death': r['death'][:30], 'name': k[0]})
    g['pieces'].append({'file': e['id'] + '.jsonl', 'first_T': e['first_T'], 'last_T': e['last_T'], 'layout': e['layout_class']})
print(var, nin, 'records kept ->', nout, 'messages;', len(G), 'games; dropped by layout', dict(stats))
json.dump(list(G.values()), open(base + '/pieces.json', 'w'))
home = os.path.expanduser('~/nao/v2home_%s/nao' % var)
os.makedirs(home + '/events', exist_ok=True)
for name, target in (('events/raw', raw), ('xlog500.txt', os.path.expanduser('~/nao/xlog500.txt')), ('dumplogs', os.path.expanduser('~/nao/dumplogs'))):
    t = os.path.join(home, name)
    if os.path.islink(t):
        os.remove(t)
    os.symlink(target, t)
