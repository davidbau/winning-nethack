#!/usr/bin/env python3
"""For games that differ between two arms: the first differing trace line's turn, and whether the hero was blind
(a blindness episode open in the base arm's screen scan) at or just before it.
usage: blind_fix_divergence.py BASE_ARM FIX_ARM"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tactics_blindness as tb

TURN = re.compile(r'^(?:n |fight-pos |wait-counter |kill-site |impaired |farlook |hold-window )(\d+)')
LINENO = re.compile(r'[a-z_]+\.[ch]:\d+')


def first_diff_turn(a, b):
    turn = 0
    with open(a, errors='replace') as fa, open(b, errors='replace') as fb:
        for la, lb in zip(fa, fb):
            m = TURN.match(la)
            if m: turn = int(m.group(1))
            if LINENO.sub('', la) != LINENO.sub('', lb): return turn
    return None


base, fix = sys.argv[1], sys.argv[2]
A = {json.loads(l)['seed']: json.loads(l) for l in open(os.path.join(base, 'games.jsonl'))}
B = {json.loads(l)['seed']: json.loads(l) for l in open(os.path.join(fix, 'games.jsonl'))}
blind_at = 0; other = []
for s in sorted(B):
    if (A[s]['turns'], A[s]['steps']) == (B[s]['turns'], B[s]['steps']): continue
    t = first_diff_turn(os.path.join(base, 'tr', '%s.log' % s), os.path.join(fix, 'tr', '%s.log' % s))
    eps = tb.piece((os.path.join(base, 'scan', '%s.ttyrec.jsonl' % s),))
    blind = t is not None and any(e['t0'] <= t <= e['t0'] + (e['len'] if e['len'] is not None else 500) + 1 for e in eps)
    if blind: blind_at += 1
    else: other.append((s, t))
print(json.dumps({'differ': blind_at + len(other), 'first_difference_while_blind': blind_at, 'other': other}))
