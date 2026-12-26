#!/usr/bin/env python3
"""Pick 200 cohort recording pieces, stratified by layout, for a native-size re-extraction into raw2/.
usage: sizeaudit_select_raw2.py SIZES_DIR EVENTS_PIECES.json OUT.json"""
import collections, glob, json, os, random, sys
sizes = {}
for f in glob.glob(os.path.join(sys.argv[1], 'v2_sizes*.jsonl')):
    for l in open(f):
        d = json.loads(l)
        if 'err' in d: continue
        dl = d['dlvl_row']
        d['layout'] = ('none' if dl is None else 'tty' if dl == 24 else 'tty3' if dl == 25 else
                       'curses' if (dl > 25 or (dl < 24 and d['rows'] - dl > 4)) else 'small')
        sizes[d['file']] = d
random.seed(11)
pool = collections.defaultdict(list)
for g in json.load(open(sys.argv[2])):
    for p in g['pieces']:
        f = p['file'].replace('.jsonl', ''); d = sizes.get(f)
        if d and 150_000 <= d['bytes'] <= 4_000_000:
            pool[d['layout']].append({'file': f, 'kind': g['kind'], 'stratum': d['layout'], 'rows': d['rows'], 'cols': d['cols']})
want = {'tty': 90, 'curses': 60, 'tty3': 9, 'small': 2, 'none': 39}
sample = []
for k, n in want.items():
    random.shuffle(pool[k]); sample += pool[k][:n]
json.dump({'sample': sample}, open(sys.argv[3], 'w'), indent=1)
print(len(sample), collections.Counter(x['stratum'] for x in sample), collections.Counter(x['kind'] for x in sample))
