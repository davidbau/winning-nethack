#!/usr/bin/env python3
"""Detectors for the tricks that were not measured in the first pass.

usage: events_more.py EVENTS_DIR PIECES_JSON
Writes EVENTS_DIR/more/<game>.jsonl.  Message strings checked in the 5.0 source:
 pray.c (altar conflict), read.c (enchant glow, remove curse), potion.c (full healing, steadier, less confused, can see again),
 pickup.c (bag of tricks teeth), eat.c (tin opening), trap.c (start to float), dig.c (dig a pit/hole), zap.c (water freezes).
"""
import collections, json, os, re, sys

R = re.compile
SIMPLE = [
    ('altar_conflict', R(r'You sense a conflict between')),
    ('altar_converted', R(r'You feel the power of .* increase')),
    ('altar_conv_failed', R(r'Unluckily, you feel the power of .* decrease')),
    ('ench_armor_read', R(r'^Your [\w\' -]+ (?:violently )?glows? silver for a (?:moment|while)')),
    ('ench_armor_cursed', R(r'^Your [\w\' -]+ (?:violently )?glows? black for a (?:moment|while)')),
    ('ench_weapon_read', R(r'^Your [\w\' -]+ glows? blue for a (?:moment|while)')),
    ('remove_curse_read', R(r'You feel like someone is helping you')),
    ('full_healing_quaff', R(r'You feel completely healed')),
    ('bag_of_tricks_bite', R(r'It develops a huge set of teeth and bites you')),
    ('tin_opened', R(r'You succeed in opening the tin')),
    ('water_freezes', R(r'The water freezes')),
    ('dig_pit', R(r'You dig a pit')),
    ('dig_hole', R(r'You dig a hole through')),
    ('start_float', R(r'You start to float in the air')),
    ('troll_eat', R(r'You finish eating the (?:\w+ )?(?:troll|Olog-hai)')),
    ('troll_tin', R(r'(?:troll|Olog-hai).* tin\b|tin of (?:\w+ )?(?:troll|Olog-hai)')),
]
CURES = [('confusion', R(r'You feel less confused now')), ('stun', R(r'You feel a bit steadier now')), ('blind', R(r'You can see again'))]
APPLY = R(r'What do you want to use or apply\?')
DROP = R(r'^You drop (.+?)\.?$')


def main():
    ev_dir, pieces = sys.argv[1:3]
    G = json.load(open(pieces)); out = os.path.join(ev_dir, 'more'); os.makedirs(out, exist_ok=True)
    for g in G:
        ms = []; seen = set()
        for p in sorted(g['pieces'], key=lambda p: (p['first_T'] is None, p['first_T'] or 0)):
            f = os.path.join(ev_dir, 'raw', p['file'] if p['file'].endswith('.jsonl') else p['file'] + '.jsonl')
            if not os.path.exists(f): continue
            for l in open(f):
                try: r = json.loads(l)
                except ValueError: continue
                if r.get('k') != 'm' or r.get('t') is None: continue
                key = (r['t'], r['x'][:60])
                if key in seen: continue
                seen.add(key); ms.append(r)
        ev = []
        def add(trick, r, **kw):
            e = {'t': r['t'], 'd': r.get('d'), 'xl': r.get('xl'), 'hp': r.get('hp'), 'mhp': r.get('mhp'), 'ac': r.get('ac'),
                 'trick': trick, 'x': r['x'][:90]}; e.update(kw); ev.append(e)
        for i, r in enumerate(ms):
            x = re.sub(r'^\W+', '', r['x'])
            for tid, rx in SIMPLE:
                if rx.search(x): add(tid, r)
            for kind, rx in CURES:
                if rx.search(x):
                    after_apply = any(APPLY.search(q['x']) and 0 <= r['t'] - q['t'] <= 3 for q in ms[max(0, i - 8):i])
                    add('cure_' + kind, r, after_apply=after_apply)
            m = DROP.match(x)
            if m:
                it = re.sub(r'^(?:an?|the|\d+) ', '', re.sub(r'\b(?:uncursed|blessed|cursed|greased|rustproof|fireproof|fixed)\b ?', '', m.group(1)).strip())
                it = re.sub(r'^[+-]\d+ ', '', it)
                add('drop_norm', r, item=it[:50])
        # medusa crossing: levels where the status conditions show Lev/Fly after a Medusa message
        med = [r.get('d') for r in ms if re.search(r'Medusa', r['x']) and r.get('d')]
        if med:
            md = collections.Counter(med).most_common(1)[0][0]
            rows = [r for r in ms if r.get('d') == md]
            cond = collections.Counter()
            for r in rows:
                for c in r.get('cd', []): cond[c] += 1
            e = {'t': rows[0]['t'], 'd': md, 'trick': 'medusa_level', 'msgs': len(rows), 'lev': cond.get('Lev', 0), 'fly': cond.get('Fly', 0),
                 'dig': any(re.search(r'You dig a hole through|You dig a pit', r['x']) for r in rows),
                 'froze': any(re.search(r'The water freezes', r['x']) for r in rows)}
            ev.append(e)
        with open(os.path.join(out, g['game'] + '.jsonl'), 'w') as fh:
            for e in ev: fh.write(json.dumps(e) + '\n')


main()
