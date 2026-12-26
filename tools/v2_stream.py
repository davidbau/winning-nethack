#!/usr/bin/env python3
"""Message-table replacement for the byte-regex readers (cmds_scan.read and its copies).

read(path) takes a rawN piece (a .jsonl path from tools/rawn.py: tty pieces from the native-size replay, curses pieces
from the curses reader) and returns the old reader's kind of byte string: the messages in order, each preceded by the
status fields that CHANGED since the previous record, written the way the tty status line prints them
(' T:123 Dlvl:4 Xp:5 AC:6 HP:7(8) Pw').  The scanners' regexes then run unchanged, but T, Dlvl, Xp, AC and HP come from
the parsed status of the record instead of from digits matched in a redrawn byte stream (the byte-T problem on curses
pieces), and a message is seen once per record, not once per redraw.  Messages are separated by '|' as the old reader
separated escape sequences.  The end-of-game disclosure cut is the same as in cmds_scan.read.
"""
import json


def read(path):
    out = []
    last = {}
    with open(path) as fh:
        fh.readline()
        for l in fh:
            r = json.loads(l)
            if r['k'] != 'm':
                continue
            s = ''
            for key, fmt in (('t', ' T:%d'), ('d', ' Dlvl:%d'), ('xl', ' Xp:%d'), ('ac', ' AC:%d')):
                v = r.get(key)
                if v is not None and last.get(key) != v:
                    s += fmt % v; last[key] = v
            hp, mhp = r.get('hp'), r.get('mhp')
            if hp is not None and (last.get('hp'), last.get('mhp')) != (hp, mhp):
                s += ' HP:%d(%d) Pw' % (hp, mhp if mhp is not None else hp); last['hp'] = hp; last['mhp'] = mhp
            out.append(s + '|' + r['x'] + '|')
    t = ''.join(out).encode('utf-8', 'replace')
    cut = [t.find(x) for x in (b'You die...', b'Do you want your possessions identified', b'You ascend to the status', b'You escaped the dungeon')]
    cut = [c for c in cut if c >= 0]
    return t[:min(cut)] if cut else t
