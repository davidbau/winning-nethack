#!/usr/bin/env python3
"""Check the 'Elb' prefix detector against a pyte replay of whole pieces.  usage: elb2_spot.py s*.jsonl-list OUT.txt N
The replay reads the top screen row: while 'What do you want to ... here?' is up, the last frame before the row clears holds the
typed text.  Truth = those texts that start with 'Elb'.  Compared with the scan detections of the same piece."""
import sys, re, json, struct, random, collections, os
import pyte
random.seed(21)
PROMPT = re.compile(r'What do you want to (?:write|engrave|burn|melt|scribble|scrawl|add)[a-z ]*? the [a-z ]{3,12}? here\?\s*(.*)$')
STAT = re.compile(r' T:(\d+)')
def replay(path):
    d = open(path, 'rb').read(); i = 0
    scr = pyte.Screen(80, 24); st = pyte.ByteStream(scr); T = None; inp = False; last = ''; out = []
    while i + 12 <= len(d):
        s, u, l = struct.unpack_from('<III', d, i); i += 12
        st.feed(d[i:i + l]); i += l
        for r in (22, 23):
            m = STAT.search(scr.display[r])
            if m: T = int(m.group(1))
        m = PROMPT.search(scr.display[0].rstrip())
        if m: inp = True; last = m.group(1).strip()
        elif inp:
            out.append((T, last, scr.display[0].rstrip(), scr.display[1].rstrip())); inp = False
    return out
if __name__ == '__main__':
    scans = {}
    for f in sys.argv[1].split(','):
        for l in open(f):
            r = json.loads(l); scans[r['file']] = r
    cand = [f for f, r in scans.items() if len(r['ev']) >= 2 and r['nprompt'] >= 3 and r['nprompt'] <= 80]
    random.shuffle(cand)
    N = int(sys.argv[3]); tot = collections.Counter(); lines = []
    for f in cand[:N]:
        path = '/share/u/davidbau/nao/ttyrec-cache/' + f
        try: truth = replay(path)
        except Exception as e: lines.append('ERR %s %r' % (f, e)); continue
        tr = [t for t in truth if t[1].lower().startswith('elb') and 'Never mind' not in t[2]]
        sc = [e for e in scans[f]['ev'] if not e[9]]
        tot['pieces'] += 1; tot['truth_prompts'] += len(truth); tot['truth_elb'] += len(tr); tot['scan_elb'] += len(sc)
        lines.append('== %s: replay prompts %d, replay Elb %d, scan Elb %d (scan prompts %d)' % (f, len(truth), len(tr), len(sc), scans[f]['nprompt']))
        for t in tr[:3]: lines.append('   replay Elb  T:%s  text=%r' % (t[0], t[1]))
        for t in [t for t in truth if not t[1].lower().startswith('elb')][:3]: lines.append('   replay other T:%s  text=%r after=%r' % (t[0], t[1], t[2][:60]))
    lines.insert(0, 'TOTAL %s' % dict(tot))
    open(sys.argv[2], 'w').write('\n'.join(lines) + '\n')
    print(dict(tot))
