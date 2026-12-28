#!/usr/bin/env python3
"""Append games to data/armor-ledger.json from an armor_ledger.py output, trimmed as armor_report.py trims its ledger.
usage: armor_ledger_add.py LED_NEW.json data/armor-ledger.json
Games already in the ledger (same name and start) are skipped; the existing entries are written back unchanged."""
import json, sys
new, ledf = sys.argv[1:3]
old = json.load(open(ledf))
have = {(g['name'], g['start']) for g in old}
add = []
for g in json.load(open(new)):
    if not g.get('n_snap') or (g['name'], g['start']) in have:
        continue
    sl = {s: [{k: st[k] for k in ('name', 't_on', 'd', 'xl', 'tenure', 'replaced', 'ench0', 'ench1') if k in st} for st in sts if st['kept']] for s, sts in g['slots'].items()}
    tr = {s: [{k: st[k] for k in ('name', 't_on', 'd', 'xl', 'back_to') if k in st} for st in sts if st['tryon']] for s, sts in g['slots'].items()}
    wp = [{'name': w['nm'], 't': w['t_first'], 'd': w['d'], 'xl': w['xl'], 'e0': w['e0'], 'e1': w['e1']} for w in g['weapons'] if w['last'] - w['t_first'] >= 300]
    add.append({'name': g['name'], 'start': g['start'], 'cls': g['cls'], 'role': g['role'], 'turns': g['turns'], 'first_T': g['first_T'],
                'last_T': g['last_T'], 'n_snap': g['n_snap'], 'kept': sl, 'tryons': tr, 'weapons': wp})
json.dump(old + add, open(ledf, 'w'), separators=(',', ':'))
print(len(old), '+', len(add), 'games;', [(g['name'], g['start'], g['n_snap'], g['first_T'], g['last_T'], g['turns']) for g in add])
