#!/usr/bin/env python3
"""Compare two ybc arms on blindness (teleport #4179): deaths, deaths while blind, attacked-while-blind episodes and
whether the hero struck back, and signs of the hero striking its pet or a peaceful.
usage: blind_fix_compare.py ARM_DIR..."""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tactics_blindness as tb
import combat_lib as cl

PET_HARM = {'hero killed its pet (mon.c 3722: "rumble of distant thunder")': re.compile(r'rumble of distant thunder|studio audience applaud'),
            'hero killed a peaceful human (mon.c 3678: "You murderer!")': re.compile(r'You murderer!'),
            'pet died out of sight ("sad feeling")': re.compile(r'You have a sad feeling'),
            'stopped by the pet ("is in your way")': re.compile(r'You stop\..* is in your way')}


def arm(d):
    games = [json.loads(l) for l in open(os.path.join(d, 'games.jsonl'))]
    o = collections.Counter(); o['games'] = len(games)
    o['deaths'] = sum(g['stopReason'] == 'death' for g in games)
    for g in games:
        f = os.path.join(d, 'scan', '%s.ttyrec.jsonl' % g['seed'])
        if not os.path.exists(f): o['missing scans'] += 1; continue
        for e in tb.piece((f,)):
            o['blind episodes'] += 1
            o['died while blind'] += e['died_blind']
            if e['acts'].get('attacked'):
                o['attacked while blind'] += 1
                o['struck back while blind'] += bool(e['acts'].get('melee'))
                o['attacked, did not strike back, died'] += (not e['acts'].get('melee')) and e['died_blind']
        for r in cl.load(f):
            if r['k'] == 'm':
                for k, p in PET_HARM.items():
                    if p.search(r['x']): o[k] += 1
    return dict(o)


if __name__ == '__main__':
    for d in sys.argv[1:]:
        print(d, json.dumps(arm(d)))
