#!/usr/bin/env python3
"""Spot-check detections on replayed native-size frames (run on quadro).
usage: v2_spot.py SPEC.json OUT.txt
SPEC = [{"piece": "<ttyrec name>", "layout": "tty"|"curses", "t": turn, "phrase": regex, "label": text, "expect": "present"|"absent"}, ...]
Replays the ttyrec at its native size (tty: inferred size + 8 columns, 2 rows as sizeaudit_extract; curses: +80 columns, +40 rows
as curses_extract, with curses_replay.RScreen for the REP sequence).  From the first frame whose status shows turn >= t - 2 it looks at
every frame up to turn t + 6 for the phrase anywhere on screen, and prints the matching screen rows (and one row above and below)
with the status turn.  'expect absent' is for lines the dedupe filter dropped: the phrase should be on screen only as an old window line."""
import json, os, re, sys, bz2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pyte
import events_extract as ee
import curses_replay as crp
from sizeaudit_size import infer_size

CACHE = os.path.expanduser('~/nao/ttyrec-cache')
TT = re.compile(r'\bT:(\d+)')
TT2 = re.compile(r'\bTime\s*:\s*(\d+)')


def path_of(name):
    p = os.path.join(CACHE, name)
    return p if os.path.exists(p) else p + '.bz2'


def run(spec, out):
    path = path_of(spec['piece'])
    info = infer_size(path)
    if spec['layout'] == 'curses':
        cols, rows = info['cols'] + 80, info['rows'] + 40
        scr, st = crp.make(cols, rows)
    else:
        cols, rows = max(80, info['cols'] + 8), max(24, info['rows'] + 2)
        scr = pyte.Screen(cols, rows); st = pyte.ByteStream(scr); st.use_utf8 = False
    rx = re.compile(spec['phrase']); t0 = spec['t']
    hit = None; Tseen = None; first_after = None
    for ts, chunk in ee.records(path):
        st.feed(chunk)
        lines = [''.join(scr.buffer[r][c].data for c in range(cols)).rstrip() for r in range(rows)]
        T = None
        for ln in lines[-6:] + lines:
            m = TT.search(ln) or TT2.search(ln)
            if m: T = int(m.group(1)); break
        if T is None: continue
        Tseen = T
        if T < t0 - 2: continue
        if T > t0 + 6: break
        for r, ln in enumerate(lines):
            if rx.search(ln):
                hit = (T, r, lines); break
        if hit: break
    out.write('=== %s  [%s]  piece %s  turn %s  phrase /%s/  expect %s\n' % (spec['label'], spec['layout'], spec['piece'], t0, spec['phrase'], spec.get('expect', 'present')))
    if hit:
        T, r, lines = hit
        out.write('  FOUND at status turn %d, screen size %dx%d, row %d\n' % (T, cols, rows, r))
        for k in range(max(0, r - 1), min(rows, r + 2)):
            out.write('   | ' + lines[k][:200] + '\n')
    else:
        out.write('  NOT FOUND within turns %d..%d (last turn seen %s)\n' % (t0 - 2, t0 + 6, Tseen))
    out.flush()


if __name__ == '__main__':
    specs = json.load(open(sys.argv[1]))
    with open(sys.argv[2], 'w') as out:
        for s in specs:
            try: run(s, out)
            except Exception as e: out.write('=== %s ERROR %r\n' % (s['label'], e))
