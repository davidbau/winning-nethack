#!/usr/bin/env python3
"""Size-class distribution over all pieces, the 1,192 cohort recording pieces and the cmds comparison pieces.

usage: sizeaudit_dist.py SIZES_DIR EVENTS_PIECES.json LABELS.json OUT.json
"""
import collections, glob, json, os, sys
sizes = {}
for f in glob.glob(os.path.join(sys.argv[1], 'v2_sizes*.jsonl')):
    for l in open(f):
        d = json.loads(l)
        if 'err' not in d: sizes[d['file']] = d; d['iface'] = ('unknown' if d['dlvl_row'] is None else 'tty' if d['dlvl_row'] == 24 else 'tty3' if d['dlvl_row'] == 25 else 'curses' if (d['dlvl_row'] > 25 or (d['dlvl_row'] < 24 and d['rows'] - d['dlvl_row'] > 4)) else 'small')
def cls(d): return ('tall' if d['tall'] else 'std') + ('+wide' if d['wide'] else '')
def dist(files):
    c = collections.Counter(); ifc = collections.Counter(); dec = 0; n = 0
    for f in files:
        d = sizes.get(f)
        if not d: continue
        n += 1; c[cls(d)] += 1; ifc[d['iface']] += 1; dec += d['decgraphics']
    return {'n': n, 'class': dict(c), 'iface': dict(ifc), 'decgraphics': dec,
            'exceeds_80x24': sum(v for k, v in c.items() if k != 'std')}
res = {'all': dist(sizes)}
ep = json.load(open(sys.argv[2]))
groups = collections.defaultdict(list)
for g in ep:
    for p in g['pieces']:
        f = p['file'].replace('.jsonl', '')
        groups[g['kind']].append(f)
        groups['cohort'].append(f)
for k, v in groups.items(): res['recording_' + k] = dist(v)
lab = json.load(open(sys.argv[3]))
g2 = collections.defaultdict(list)
for path, kind, name, game, role in lab: g2[kind].append(os.path.basename(path))
for k, v in g2.items(): res['cmds_' + k] = dist(v)
# size histogram of rows, cols (lower bounds)
def colbucket(d): c = d['cols']; return '<=80' if c <= 80 else '81-100' if c <= 100 else '101-140' if c <= 140 else '141-180' if c <= 180 else '181+'
res['cols_bucket_all'] = dict(collections.Counter(colbucket(d) for d in sizes.values()))
for k, v in g2.items(): res['cols_bucket_cmds_' + k] = dict(collections.Counter(colbucket(sizes[f]) for f in v if f in sizes))
rows = collections.Counter(min(d['rows'], 80) // 4 * 4 for d in sizes.values())
cols = collections.Counter(min(d['cols'], 240) // 10 * 10 for d in sizes.values())
res['rows_hist'] = sorted(rows.items()); res['cols_hist'] = sorted(cols.items())
res['status_rows'] = collections.Counter(str(d['status_rows']) for d in sizes.values()).most_common(8)
res['scroll_bottom'] = collections.Counter(d['scroll_bottom'] for d in sizes.values()).most_common(8)
res['resize_seen'] = sum(1 for d in sizes.values() if d['resize'])
json.dump(res, open(sys.argv[4], 'w'), indent=1)
for k, v in res.items():
    print(k, v)
