#!/usr/bin/env python3
"""Reproduce strong-player fountain scans: replay N rawN pieces per layout class with ordinary_fountain_scan's code path and compare the
json with ~/nao/events/v2/fount/<piece>.json (made by v2_screens.py, whose FountainScan is the same object).
usage: ordinary_fountain_check.py N OUTDIR"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_optional_replay as O
n, out = int(sys.argv[1]), sys.argv[2]
os.makedirs(out, exist_ok=True)
mf = json.load(open(os.path.expanduser('~/nao/events/v2/rawNs/MANIFEST.json')))
same = tot = 0
for cls in ('tty', 'curses'):
    for e in [e for e in mf if e['layout_class'] == cls][:n]:
        os.environ['CX_MARGIN'] = '80,40' if e['source'] in ('raw3fixed', 'reex') else '8,2'
        O.process(e['id'], cls, out)
        a = json.load(open('%s/%s.json' % (out, e['id']))); b = json.load(open(os.path.expanduser('~/nao/events/v2/fount/%s.json' % e['id'])))
        tot += 1; same += a == b
        print(cls, e['id'], len(a['feats']), 'features', 'identical' if a == b else 'DIFFERENT')
print(same, 'of', tot, 'identical')
