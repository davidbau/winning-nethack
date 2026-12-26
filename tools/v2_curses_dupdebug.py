#!/usr/bin/env python3
"""Find why the curses reader re-emits old message-window lines: wrap curses_extract.new_messages and print the
previous and current window whenever one diff emits 8 or more lines.
usage: v2_curses_dupdebug.py PIECE.ttyrec [N=3]"""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import curses_extract as cx

path = os.path.expanduser(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 3
orig = cx.new_messages
shown = [0]


def wrapped(prev, cur):
    out = orig(prev, cur)
    if len(out) >= 8 and shown[0] < N:
        shown[0] += 1
        print('=== diff emitted', len(out), 'lines; prev', len(prev), 'cur', len(cur))
        print('--- prev'); [print('  |' + l.rstrip()[:100]) for l in prev]
        print('--- cur'); [print('  |' + l.rstrip()[:100]) for l in cur]
        print('--- emitted'); [print('  >' + t[:100], e) for t, e in out]
    return out


cx.new_messages = wrapped
cx.process(path, tempfile.mkdtemp())
