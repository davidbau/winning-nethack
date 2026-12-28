#!/usr/bin/env python3
"""The owner's tactics list at Dlvl 5-9, ybc against people of the same role (teleport #4179).

Per fight (combat_lib episodes starting on Dlvl 5-9) and per 1,000 turns on Dlvl 5-9, from the screen only, the same
code for both sides:
  1. stairs during a fight (the episode ends by a change of level up or down with its monster in view), outcome;
  2. ranged before contact: a throw, fire, zap or cast prompt within 3 turns before the episode's first event, with
     a missile message on the monster;
  3. weapon changes (w and x prompts) per 1,000 turns; wielded at death (people: the last "(weapon in hand)" line;
     ybc: the run record's final loadout weapon);
  4. pet strikes against hero strikes on the same monster, by monster class (map letter);
  5. non-weapon item use in fights: zap (wand), read (scroll or book), quaff (potion), apply (tool), cast (spell),
     pray, Elbereth.
Deaths on Dlvl 5-9 are classed from the fights open at the death and the hero's responses in them.
usage: tactics_dlvl59.py NAO_SCANDIR OUT.json ROLE=YBC_PANEL... (YBC_PANEL holds games.jsonl and scan/)
"""
import collections, json, multiprocessing as mp, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl
import combat_analyze as ca

HERE = os.path.dirname(os.path.abspath(__file__))
LETTERS = json.load(open(os.path.join(HERE, 'monster_letters.json')))
LO, HI = 5, 9
WIELDED = re.compile(r'^[a-zA-Z$#] - (?P<o>.+?) \((?:weapon in (?:hand|hands)|wielded)[^)]*\)')
ITEMS = ('zap', 'read', 'quaff', 'apply', 'cast', 'pray', 'elbereth')
RANGED = ('throw', 'fire', 'zap', 'cast')


def piece(path):
    recs = cl.load(path)
    eps, tot = cl.piece_episodes(recs, LETTERS)
    samples = [r for r in recs if r['k'] == 'P' and r.get('t') is not None]
    # time on Dlvl 5-9 from every record carrying a turn and a Dlvl (messages and samples): samples alone exist
    # only with a monster in view, and stop when the hero is not drawn as '@' (invisible)
    timed = [r for r in recs if r['k'] in ('P', 'm') and r.get('t') is not None]
    turns = 0
    for a, b in zip(timed, timed[1:]):
        if a.get('d') is not None and LO <= a['d'] <= HI and 0 < b['t'] - a['t'] <= 300: turns += b['t'] - a['t']
    acts = [a for a in tot['actions'] if a[5] is not None and LO <= a[5] <= HI]
    wchanges = sum(1 for a in acts if a[1] in ('wield', 'xswap'))
    wield_msg = None; death_d = None
    died = tot['hero_died']
    for r in recs:
        if r['k'] != 'm' or r.get('t') is None: continue
        if died is not None and r['t'] > died: break
        m = WIELDED.match(r['x'])
        if m: wield_msg = m.group('o')
    if died is not None:
        before = [s for s in timed if s['t'] <= died and s.get('d') is not None]
        death_d = before[-1]['d'] if before else None
    out = []
    act_t = [(a[0], a[1]) for a in tot['actions']]
    for e in eps:
        if e['d'] is None or not LO <= e['d'] <= HI: continue
        let = LETTERS.get(e['sp'])
        rng_first = any(k in RANGED and e['start_t'] - 3 <= t <= e['start_t'] for t, k in act_t) and (e['rhits'] + e['rmiss']) > 0
        low = e['hpmin'] is not None and e['mhp'] and e['hpmin'] * 3 < e['mhp']
        overlap = sum(1 for f in eps if f is not e and f['start_t'] <= e['end_t'] and f['end_t'] >= e['start_t'])
        out.append({'sp': e['sp'], 'cls': let, 'd': e['d'], 'hits': e['hits'], 'misses': e['misses'], 'rhits': e['rhits'],
                    'rmiss': e['rmiss'], 'pet': e['pet_strikes'], 'matk': e['mon_atk'], 'acts': e['acts'],
                    'stairs': e['stairs'], 'stairs_back': e.get('stairs_back'), 'end': e['end'], 'kill': e['kill'],
                    'kill_by': e['kill_by'], 'low': bool(low), 'rng_first': rng_first, 'overlap': overlap,
                    'step_away': e['step_away'], 'start_t': e['start_t'], 'end_t': e['end_t']})
    return {'turns': turns, 'wchanges': wchanges, 'eps': out, 'died': died, 'death_d': death_d, 'wield_msg': wield_msg,
            'end_t': tot['end_t']}


def job(a):
    try: return a, piece(a[0])
    except Exception as ex: return a, {'error': repr(ex)}


def main(nao_dir, outp, *panels):
    todo = []
    for p in ca.cohort_pieces():
        role = (p['role'] or '')[:3]
        f = os.path.join(nao_dir, p['id'] + '.jsonl')
        if role in ('Val', 'Wiz', 'Arc', 'Mon') and os.path.exists(f): todo.append((f, 'people ' + p['group'], role, p['account'], None))
    for spec in panels:
        role, pdir = spec.split('=')
        for g in map(json.loads, open(os.path.join(pdir, 'games.jsonl'))):
            f = os.path.join(pdir, 'scan', '%s.ttyrec.jsonl' % g['seed'])
            if os.path.exists(f): todo.append((f, 'ybc', role, str(g['seed']), (((g.get('analysis') or {}).get('loadout') or {}).get('weapon') or {}).get('name')))
    with mp.Pool(int(os.environ.get('JOBS', '16'))) as pool:
        res = pool.map(job, todo, chunksize=2)
    rows = []
    for (f, grp, role, acct, wep), r in res:
        if 'error' in r: print('error', f, r['error'], file=sys.stderr); continue
        r.update(file=os.path.basename(f), group=grp, role=role, account=acct, ybc_weapon=wep)
        rows.append(r)
    json.dump(rows, open(outp, 'w'))
    print(len(rows), 'pieces')


if __name__ == '__main__':
    main(*sys.argv[1:])
