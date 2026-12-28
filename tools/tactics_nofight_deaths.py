#!/usr/bin/env python3
"""Dlvl 5-9 deaths with no fight open in tactics_dlvl59's data, split by killer and by what the screen shows in the
last 20 turns (teleport #4179).
usage: tactics_nofight_deaths.py T59.json NAO_SCANDIR ROLE=YBC_PANEL..."""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl

RANGED_K = re.compile(r'zapped|exhaled|breath|blast|bolt|arrow|dagger|aklys|dart|spear|shuriken|knife|crossbow|boulder|iron ball|missile|spell')
ATTACK = re.compile(r'^(The |It |You feel an unseen)|hits!|bites!|misses|touches you|stings|butts|kicks|claws')


def cause(killer, msgs, samples_late):
    k = (killer or '').lower()
    if 'starv' in k or any('faint from lack of food' in m for m in msgs): return 'starvation'
    if 'poison' in k or 'corpse' in k: return 'poison or bad corpse'
    if 'drown' in k: return 'drowning'
    if 'stone' in k or 'petrif' in k: return 'petrification'
    if 'fall' in k or 'trap' in k or 'land mine' in k: return 'trap or fall'
    if k.startswith('invisible') or any(m.startswith('It ') or 'unseen monster' in m for m in msgs): return 'unseen attacker'
    if RANGED_K.search(k): return 'ranged attack'
    if not samples_late and any(ATTACK.search(m) for m in msgs): return 'hero not drawn as @ (blind, invisible or engulfed): melee fight the scan cannot see'
    return 'melee fight the episode code did not tie to the death'


def main(t59, nao, *panels):
    rows = json.load(open(t59))
    killers = {}; paths = {}
    for spec in panels:
        role, d = spec.split('=')
        for g in map(json.loads, open(os.path.join(d, 'games.jsonl'))):
            killers[(role, str(g['seed']))] = g.get('deathReason') or g.get('killer')
            paths[(role, str(g['seed']))] = os.path.join(d, 'scan', '%s.ttyrec.jsonl' % g['seed'])
    res = {}
    for side in ('ybc', 'people'):
        c = collections.Counter(); kc = collections.defaultdict(collections.Counter); total = 0; ex = collections.defaultdict(list)
        for r in rows:
            if (r['group'] == 'ybc') != (side == 'ybc') or r['group'] == 'people ascended': continue
            if r['died'] is None or r['death_d'] is None or not 5 <= r['death_d'] <= 9: continue
            total += 1
            if any(e['end'] == 'hero_died' for e in r['eps']): continue
            path = paths[(r['role'], r['account'])] if side == 'ybc' else os.path.join(nao, r['file'])
            recs = cl.load(path)
            msgs = [m['x'] for m in recs if m['k'] == 'm' and m.get('t') is not None and r['died'] - 20 <= m['t'] <= r['died']]
            late = any(p['k'] == 'P' and p.get('t') is not None and r['died'] - 20 <= p['t'] <= r['died'] for p in recs)
            killer = killers.get((r['role'], r['account'])) if side == 'ybc' else next(
                (m['x'] for m in recs if m['k'] == 'm' and m['x'].startswith('Killed by')), None)
            cs = cause(killer, msgs, late)
            c[cs] += 1; kc[cs][killer] += 1
            if len(ex[cs]) < 4: ex[cs].append([r['role'], r['account'] if side == 'ybc' else r['file'], r['died'], killer])
        res[side] = {'deaths_dlvl5_9': total, 'no_fight_open': sum(c.values()), 'by_cause': dict(c.most_common()),
                     'killers': {k: dict(v.most_common(8)) for k, v in kc.items()}, 'examples': ex}
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    main(*sys.argv[1:])
