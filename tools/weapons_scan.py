#!/usr/bin/env python3
"""Scan raw message tables for two-weapon start/stop, weapon enchantment (blue glow) and skill messages with turns.
usage: weapons_scan.py LEDGER_JSONL RAWDIR OUT_JSONL
One line per game: events = [[turn, dlvl, xl, key, text]]; piece_first = earliest piece start turn.
Messages checked against wield.c (dotwoweapon, untwoweapon), wield.c chwepon, weapon.c skill_advance / give_may_advance_msg."""
import json, os, re, sys
ledger, rawdir, outf = sys.argv[1:4]
PAT = [
 ('twoweap_on', r'You begin two-weapon combat'),
 ('twoweap_off', r'You (?:switch to your primary weapon|can no longer use two weapons)'),
 ('ench_blue', r'^(?:Your|The) .* (?:glows?|glowing) blue for a (?:moment|while)'),
 ('ench_evap', r'(?:violently glows?) blue for a while and then evaporates?'),
 ('skill_up', r'You are now (?:more|most) skilled in '),
 ('skill_ready', r'You feel more confident in your'),
]
CP = [(k, re.compile(p)) for k, p in PAT]
out = open(outf, 'w')
for line in open(ledger):
    g = json.loads(line)
    ev = []; seen = set(); starts = []
    for pc in g['pieces']:
        p = os.path.join(rawdir, pc['f'])
        if not os.path.exists(p): continue
        starts.append(pc['first'] if pc['first'] is not None else 10**9)
        for l in open(p):
            try: e = json.loads(l)
            except Exception: continue
            if e.get('k') != 'm' or e.get('t') is None: continue
            x = e.get('x') or ''
            key = (e['t'], x)
            if key in seen: continue
            seen.add(key)
            for k, c in CP:
                if c.search(x):
                    ev.append([e['t'], e.get('d'), e.get('xl'), k, x[:120]])
    out.write(json.dumps(dict(name=g['name'], start=g['start'], cls=g['cls'], role=g.get('role'), turns=g['turns'],
                              piece_first=(min(starts) if starts and min(starts) < 10**9 else None), events=ev)) + '\n')
out.close()
