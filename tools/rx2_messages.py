#!/usr/bin/env python3
"""Split native-size top-line records into one record per message.

A tty message window joins messages on the top line with two spaces, and on a wide terminal
several fit on one row, so events_extract style records ('m', one per top-line text) hold
1 to 6 messages. This writes SRC/*.jsonl to DST/*.jsonl with every 'm' record split on runs of
two or more spaces, each piece keeping the record's context (turn, Dlvl, HP, neighbours, ...).
'win' and 'hx' (map window, attached by the extractor when the whole line matched its map-tag pattern) stay on every piece that matches that pattern itself.
usage: rx2_messages.py SRC DST [--only-list LIST.txt]"""
import json, os, re, sys
SPLIT = re.compile(r'\s{2,}')
MAPTAG = re.compile(r'gold piece|opening in the wall|Welcome to|Vault|temple|altar|dig|shop|Closed for|vault|guard')   # as in events_extract
MORE = re.compile(r'\s*--More--\s*')

def split_file(src, dst):
    n_in = n_out = 0
    with open(src) as fi, open(dst, 'w') as fo:
        for line in fi:
            r = json.loads(line)
            if r.get('k') != 'm':
                fo.write(line); continue
            n_in += 1
            parts = [p for p in SPLIT.split(MORE.sub('  ', r['x'])) if p.strip()]
            if len(parts) <= 1:
                n_out += 1; r['x'] = parts[0] if parts else r['x']
                fo.write(json.dumps(r, separators=(',', ':')) + '\n'); continue
            for i, p in enumerate(parts):
                q = dict(r); q['x'] = p
                if not MAPTAG.search(p):
                    q.pop('win', None); q.pop('hx', None)
                fo.write(json.dumps(q, separators=(',', ':')) + '\n'); n_out += 1
    return n_in, n_out

if __name__ == '__main__':
    src, dst = sys.argv[1:3]
    os.makedirs(dst, exist_ok=True)
    names = sorted(f for f in os.listdir(src) if f.endswith('.jsonl'))
    if len(sys.argv) > 4 and sys.argv[3] == '--only-list':
        keep = set(l.strip() for l in open(sys.argv[4])); names = [f for f in names if f in keep]
    tin = tout = 0
    for f in names:
        a, b = split_file(os.path.join(src, f), os.path.join(dst, f)); tin += a; tout += b
    print(len(names), 'files,', tin, 'records ->', tout, 'messages')
