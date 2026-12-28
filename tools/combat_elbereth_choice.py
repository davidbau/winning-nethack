#!/usr/bin/env python3
"""When do people engrave Elbereth in a low-HP fight (teleport #4179)?  Low-HP fights as in combat_killrate.py
(Dlvl 5-14, HP at or below 1/3 with the monster adjacent).  For the human groups, compares fights with an
Elbereth engraving against fights whose first low-HP decision was melee (no engraving), on:
- the monster's speed against the hero's 12 (monster_stats.json);
- whether it respects Elbereth: not @ (humans and elves), not a minotaur, not a shopkeeper, guard or priest
  (monmove.c onscary; peaceful and blind monsters are not in these fights);
- hostiles adjacent and HP fraction at the first low-HP decision.
Prints shares and counts per group, then the kill and death rate in each cell of a simple rule.
usage: combat_elbereth_choice.py NAO_SCANDIR OUT.json [YBC_LABEL=SCANDIR[,...]]"""
import collections, json, multiprocessing as mp, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_killrate as kr, combat_analyze as ca, combat_lowhp as lh

HERE = os.path.dirname(os.path.abspath(__file__))
STATS = {k.lower(): v for k, v in json.load(open(os.path.join(HERE, 'monster_stats.json'))).items()}
IGNORES = {'minotaur', 'shopkeeper', 'watchman', 'watch captain', 'aligned priest', 'high priest', 'guard'}


def mon(sp):
    st = STATS.get(sp)
    if not st: return None
    return {'speed': st['speed'], 'diff': st['difficulty'],
            'respects': st['sym'] != 'S_HUMAN' and sp not in IGNORES}


def tag(f):
    m = mon(f['sp'])
    if m is None: return None
    hp = f['hpfrac']
    return {'speed': 'faster' if m['speed'] > 12 else 'equal' if m['speed'] == 12 else 'slower',
            'respects': m['respects'], 'adj': min(f.get('adj_hostile', 1) or 1, 3),
            'hp': 'hp <= 1/6' if hp <= 1 / 6 else 'hp 1/6-1/3', 'hard': m['diff'] - (f['xl'] or 1) >= 2}


def share(rows, key, val):
    return round(sum(1 for r in rows if r[key] == val) / len(rows), 3) if rows else None


def main(nao_dir, outp, *ybc):
    letters = json.load(open(os.path.join(HERE, 'monster_letters.json')))
    pieces = [(p['group'], os.path.join(nao_dir, p['id'] + '.jsonl')) for p in ca.cohort_pieces()
              if os.path.exists(os.path.join(nao_dir, p['id'] + '.jsonl'))]
    for spec in ybc:
        lab, dirs = spec.split('=')
        for d in dirs.split(','): pieces += [(lab, p['path']) for p in lh.ybc_pieces(d)]
    with mp.Pool(int(os.environ.get('JOBS', 20))) as pool:
        got = pool.map(kr.low_episode_features, [(f, letters) for _, f in pieces], chunksize=4)
    rows = collections.defaultdict(list)
    for (g, _), (low, _) in zip(pieces, got):
        for f in low:
            t = tag(f)
            if t is None: continue
            arm = 'elbereth' if f['elbereth'] else 'melee first' if f['first_act'] == 'melee' else None
            if arm is None: continue
            r = dict(t, arm=arm, killed=f['killed'], died=f['died'], fled=f['flee_after_elbereth'])
            rows[g].append(r)
            if g in ('ascended', 'near', 'ordinary'): rows['humans'].append(r)
    res = {}
    for g, rs in rows.items():
        for arm in ('elbereth', 'melee first'):
            a = [r for r in rs if r['arm'] == arm]
            res[g + ' | ' + arm] = {
                'n': len(a), 'killed': round(sum(r['killed'] for r in a) / len(a), 3) if a else None,
                'died': round(sum(r['died'] for r in a) / len(a), 3) if a else None,
                'speed': {v: share(a, 'speed', v) for v in ('slower', 'equal', 'faster')},
                'respects_elbereth': share(a, 'respects', True),
                'adjacent': {v: share(a, 'adj', v) for v in (1, 2, 3)},
                'hp': {v: share(a, 'hp', v) for v in ('hp <= 1/6', 'hp 1/6-1/3')},
                'hard_monster': share(a, 'hard', True)}
        # engrave share and outcomes by cell
        cells = collections.defaultdict(lambda: collections.Counter())
        for r in rs:
            key = '%s | %s | adj %s | %s' % ('respects' if r['respects'] else 'ignores', r['speed'], r['adj'], r['hp'])
            c = cells[key]; c['n'] += 1; c[r['arm']] += 1
            c[r['arm'] + ' killed'] += r['killed']; c[r['arm'] + ' died'] += r['died']
        res[g + ' | cells'] = {k: dict(v) for k, v in sorted(cells.items(), key=lambda kv: -kv[1]['n'])}
        # engrave share, and kill and death rates of each arm, under single conditions and the candidate rule
        conds = {'faster': lambda r: r['speed'] == 'faster', 'not faster': lambda r: r['speed'] != 'faster',
                 'hard': lambda r: r['hard'], 'not hard': lambda r: not r['hard'],
                 'hp <= 1/6': lambda r: r['hp'] == 'hp <= 1/6', 'hp 1/6-1/3': lambda r: r['hp'] != 'hp <= 1/6',
                 'adj 2+': lambda r: r['adj'] >= 2, 'adj 1': lambda r: r['adj'] == 1,
                 'ignores Elbereth': lambda r: not r['respects'],
                 'rule: respects and (faster or hard or hp <= 1/6)':
                     lambda r: r['respects'] and (r['speed'] == 'faster' or r['hard'] or r['hp'] == 'hp <= 1/6'),
                 'rule not met': lambda r: not (r['respects'] and (r['speed'] == 'faster' or r['hard'] or r['hp'] == 'hp <= 1/6'))}
        rates = {}
        for name, fn in conds.items():
            a = [r for r in rs if fn(r)]
            o = {'n': len(a), 'engrave_share': round(sum(r['arm'] == 'elbereth' for r in a) / len(a), 3) if a else None}
            for arm in ('elbereth', 'melee first'):
                b = [r for r in a if r['arm'] == arm]
                o[arm] = [len(b), round(sum(r['killed'] for r in b) / len(b), 3) if b else None,
                          round(sum(r['died'] for r in b) / len(b), 3) if b else None]
            rates[name] = o
        res[g + ' | conditions'] = rates
    json.dump(res, open(outp, 'w'), indent=1)
    for k, v in res.items():
        if k.endswith('conditions'):
            print(k)
            for c, o in v.items(): print('   %-50s %s' % (c, json.dumps(o)))


if __name__ == '__main__':
    main(*sys.argv[1:])
