#!/usr/bin/env python3
"""Coverage and usable-turn numbers for the curses reader (tools/curses_extract.py).

usage: curses_report.py RAW3DIR LAYOUTS.json CMDS_DIR OUT.json
A piece is 'clean' when a layout was found, the T parse rate over its message records is >= 95%, the T never runs
backwards by more than 2 steps more than 5 times, and it has at least one message.
Weights are observed turns per piece from the cmds scan (the same weights data/sizeaudit-exposure.json uses),
so 'usable share of curses turns' is comparable with the 32% / 17% / 21% curses exposure.
"""
import collections, glob, json, os, sys

raw3, layf, cmds, outf = sys.argv[1:5]
lay = json.load(open(layf))
labels = {os.path.basename(p): (kind if kind != 'other' else 'ordinary') for p, kind, name, game, role in json.load(open(os.path.join(cmds, 'labels.json')))}
turns = {}
for sf in glob.glob(os.path.join(cmds, 'scan*.jsonl')):
    for l in open(sf):
        r = json.loads(l); turns[r['file']] = sum(r.get('turns', {}).values())
pieces = {}
for f in sorted(glob.glob(raw3 + '/*.jsonl')):
    base = os.path.basename(f)[:-6]
    with open(f) as fh:
        H = json.loads(fh.readline())
        n = nT = nhp = back = 0; prevT = None; nL = 0
        for l in fh:
            r = json.loads(l)
            if r['k'] == 'm':
                n += 1
                if r['t'] is not None:
                    nT += 1
                    if prevT is not None and r['t'] < prevT - 2: back += 1
                    prevT = r['t']
                if r.get('hp') is not None: nhp += 1
            elif r['k'] == 'L': nL += 1
    clean = bool(H.get('layout')) and n > 0 and nT >= 0.95 * n and back <= 5
    pieces[base] = {'layout': bool(H.get('layout')), 'msgs': n, 'T_rate': round(nT / n, 3) if n else None, 'hp_rate': round(nhp / n, 3) if n else None,
                    'T_back': back, 'levels': nL, 'first_T': H.get('first_T'), 'last_T': H.get('last_T'), 'overlay_frames': H.get('overlay_frames'),
                    'layout_changes': H.get('layout_changes'), 'inv': bool(H.get('layout') and H['layout'].get('inv')), 'clean': clean,
                    'cols': H.get('cols'), 'rows': H.get('rows'),
                    'msg_h': (H['layout']['msg'][1] - H['layout']['msg'][0] + 1) if H.get('layout') else None,
                    'group': labels.get(base), 'w': turns.get(base)}
tot = collections.Counter(); use = collections.Counter(); cnt = collections.Counter(); ccl = collections.Counter()
for b, p in pieces.items():
    g = p['group']
    if g is None or p['w'] is None: continue
    tot[g] += p['w']; cnt[g] += 1
    if p['clean']: use[g] += p['w']; ccl[g] += 1
res = {'pieces': len(pieces), 'with_layout': sum(p['layout'] for p in pieces.values()), 'clean': sum(p['clean'] for p in pieces.values()),
       'by_group': {g: {'pieces': cnt[g], 'clean_pieces': ccl[g], 'turns': tot[g], 'clean_turns': use[g], 'clean_turn_share': round(use[g] / tot[g], 3) if tot[g] else None} for g in tot},
       'msg_window_heights': collections.Counter(p['msg_h'] for p in pieces.values() if p['msg_h']).most_common(),
       'inventory_panel': sum(p['inv'] for p in pieces.values()), 'layout_changes': sum(1 for p in pieces.values() if p['layout_changes']),
       'failures': [{'piece': b, **{k: p[k] for k in ('rows', 'cols', 'msgs', 'T_rate', 'T_back', 'layout')}} for b, p in pieces.items() if not p['clean']],
       'pieces_detail': pieces}
json.dump(res, open(outf, 'w'), indent=1)
print({k: v for k, v in res.items() if k not in ('pieces_detail', 'failures')})
print(len(res['failures']), 'failures')
for f in res['failures'][:30]: print(f)
