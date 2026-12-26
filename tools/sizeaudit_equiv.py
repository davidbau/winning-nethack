#!/usr/bin/env python3
"""Check that sizeaudit_extract --std reproduces events_extract exactly on a few pieces.
usage: sizeaudit_equiv.py SAMPLE.json CMPROOT N"""
import json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events_extract as ee
sample = json.load(open(sys.argv[1]))['sample']; root = sys.argv[2]; n = int(sys.argv[3])
pick = [x for x in sample if x['stratum'] in ('std', 'wide81-100', 'tall+wide81-120')][:n]
tmp = tempfile.mkdtemp()
for it in pick:
    ee.process(os.path.expanduser('~/nao/ttyrec-cache/' + it['file']), tmp)
    a = [json.loads(l) for l in open(os.path.join(tmp, it['file'] + '.jsonl'))][1:]
    b = [json.loads(l) for l in open(os.path.join(root, 'std', it['file'] + '.jsonl'))][1:]
    same = a == b
    diff = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), None)
    print(it['file'], 'records', len(a), len(b), 'identical' if same else 'DIFFERENT at %s' % diff)
