#!/usr/bin/env python3
"""List the cohort recording pieces (those with a raw/ table) by layout, for native-size re-extraction.
usage: rx2_select.py RAWDIR LAYOUTS.json OUT.json
Layouts come from data/sizeaudit-layouts.json: file -> [layout, rows, cols].
Writes {layout: [piece names]} for every piece in RAWDIR, and prints counts."""
import collections, json, os, sys
raw, layouts, out = sys.argv[1:4]
L = json.load(open(layouts))
by = collections.defaultdict(list)
for f in sorted(os.listdir(raw)):
    if not f.endswith('.jsonl'): continue
    name = f[:-6]
    lay = L.get(name, ['unknown'])[0]
    by[lay].append(name)
json.dump(by, open(out, 'w'), indent=1)
print({k: len(v) for k, v in by.items()})
