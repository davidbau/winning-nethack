#!/usr/bin/env python3
"""Scan raw message tables for intrinsic-acquisition and skill messages.

usage: kitskills_scan.py LEDGER_JSONL RAWDIR OUT_JSONL
One output line per game: events = [[t, depth, xl, key, [previous messages]]] and piece starts.
Message strings were checked against eat.c (givit), attrib.c (adjabil), potion.c, do_wear.c, weapon.c.
"""
import json, os, re, sys
ledger, rawdir, outf = sys.argv[1:4]
PAT = [
 ('fire_res', r'You feel a momentary chill\.'), ('sleep_res', r'You feel wide awake\.'),
 ('cold_res', r'You feel full of hot air\.'), ('disint_res', r'You feel very firm\.'),
 ('shock_res', r'Your health currently feels amplified!'), ('poison_res_eat', r'You feel (?:especially )?healthy\.'),
 ('teleportitis', r'You feel very jumpy\.'), ('tele_control_eat', r'You feel in control of yourself\.'),
 ('telepathy', r'You feel a strange mental acuity\.'),
 ('role_fast', r'You feel quick!'), ('role_stealth', r'You feel stealthy!'), ('role_warning', r'You feel sensitive!'),
 ('role_search', r'You feel perceptive!'), ('role_telectl', r'You feel controlled!'), ('role_poison', r'You feel (?:healthy|hardy)!'),
 ('role_fire', r'You feel cool!'), ('role_cold', r'You feel warm!'), ('role_shock', r'You feel insulated!'),
 ('speed_natural', r'Your quickness feels very natural\.'), ('speed_dsm', r'You speed up(?: a bit more)?\.'),
 ('speed_boots_on', r'You feel yourself speed up'), ('speed_boots_off', r'You feel yourself slow down'),
 ('speed_potion_temp', r'You are suddenly moving (?:much )?faster\.'),
 ('see_self', r'Suddenly you can see yourself\.'),
 ('skill_ready', r'You feel more confident in your'), ('skill_up', r'You are now (?:\w+) skilled in '),
 ('enh_menu', r'Pick a skill to advance'),
 ('mr_ring_msg', r'You feel (?:a )?(?:strange|magic)'),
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
        prev = []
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
                    ev.append([e['t'], e.get('d'), e.get('xl'), k, list(prev[-7:]), x[:90]])
                    break
            prev.append(x[:100]); prev = prev[-10:]
    out.write(json.dumps(dict(name=g['name'], start=g['start'], cls=g['cls'], role=g.get('role'), turns=g['turns'],
                              piece_first=(min(starts) if starts and min(starts)<10**9 else None), events=ev)) + '\n')
out.close()
