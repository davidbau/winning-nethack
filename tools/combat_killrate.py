#!/usr/bin/env python3
"""Why a low-HP fight ends in a kill less often for ybc (teleport #4179): candidate causes, measured per
episode from the combat scan.

The episodes are combat_lib's.  The "low" ones reach 1/3 HP or below while the monster is adjacent, at Dlvl
5-14.  For each low episode this measures, from the scan's messages and samples in the episode's turns:

1. melee: hero hits and misses on the episode's species, hit rate, and (killed by the hero) hero hits per kill;
   also over ALL episodes of the species, the damage proxy "hero hits per hero kill" by species;
2. wounded first: hero hits landed on the species before the first low decision;
3. position at the first low decision: hostile letters adjacent (not highlighted), pet adjacent (a highlighted
   letter), corridor squares around the hero ('#' among the 8 neighbours);
4. pet: pet hits on the species ("The kitten bites the jackal") in the episode;
5. tempo: hero actions (command waits) per game turn, and monster attacks on the hero per hero action;
6. HP: HP lost per monster attack (status HP falls), HP regained in the episode (status rises), and the
   share of low episodes with a heal action (quaff, pray, cast);
7. Elbereth: low episodes with an engraved Elbereth, and of those, with "<species> turns to flee" after it.

Kill rate is "the hero or another named killer killed the species before the episode ended".  Each human group
is also reweighted to ybc's species mix (species ybc meets at low HP) to remove the monster mix.

usage: combat_killrate.py NAO_SCANDIR OUT.json YBC_LABEL=SCANDIR[,SCANDIR...] [...]
"""
import collections, json, multiprocessing as mp, os, re, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl, combat_analyze as ca, combat_lowhp as lh

HERE = os.path.dirname(os.path.abspath(__file__))
FLEE = re.compile(r'^(?P<m>.+?) turns to flee[.!]$')


def low_episode_features(args):
    path, letters = args
    recs = cl.load(path)
    eps, _ = cl.piece_episodes(recs, letters)
    msgs = [r for r in recs if r['k'] == 'm' and r.get('t') is not None]
    samples = [r for r in recs if r['k'] == 'P']
    out_low, by_species = [], []
    for e in eps:
        if e['d'] is None or not 5 <= e['d'] <= 14: continue
        sp = e['sp']; t0, t1 = e['start_t'], e['end_t']
        killed_by_hero = e['kill'] == 'hero'
        by_species.append((sp, e['hits'], killed_by_hero))
        low = [(t, hp, mhp, act) for t, hp, mhp, act in e['decisions'] if hp is not None and mhp and hp * 3 <= mhp]
        if not low: continue
        tl = low[0][0]
        f = {'sp': sp, 'xl': e['xl'], 'd': e['d'], 'killed': bool(e['kill']), 'killed_by_hero': bool(killed_by_hero),
             'died': e['end'] == 'hero_died', 'hits': e['hits'], 'misses': e['misses'], 'mon_atk': e['mon_atk'],
             'pet_strikes': e['pet_strikes'], 'first_act': ca.ACTGROUP.get(low[0][3], low[0][3]),
             'hpfrac': round(low[0][1] / low[0][2], 3), 'low_t': tl}
        hits_before = 0; flee = False; elb_t = None; heal_act = False
        after = collections.Counter()
        for r in msgs:
            if r['t'] < t0 or r['t'] > t1: continue
            kind, g = cl.classify(r['x'])
            if kind == 'hero_hit' and cl.norm(g['m']) == sp and r['t'] < tl: hits_before += 1
            if r['t'] >= tl:
                if kind in ('hero_hit', 'hero_miss') and cl.norm(g['m']) == sp: after[kind] += 1
                elif kind == 'mon_attack' and cl.norm(g['a']) == sp: after['mon_atk'] += 1
                elif kind == 'mvm' and cl.norm(g['m']) == sp: after['pet'] += 1
            if kind == 'elbereth' and elb_t is None: elb_t = r['t']
            if kind in ('quaff', 'pray') : heal_act = True
            m = FLEE.match(r['x'])
            if m and cl.norm(m.group('m')) == sp and elb_t is not None and r['t'] >= elb_t: flee = True
        f['hits_before_low'] = hits_before
        f['hits_after'] = after['hero_hit']; f['miss_after'] = after['hero_miss']
        f['mon_atk_after'] = after['mon_atk']; f['pet_after'] = after['pet']
        f['actions_after'] = sum(1 for s in samples if tl <= s['t'] <= t1)
        f['elbereth'] = elb_t is not None; f['flee_after_elbereth'] = flee; f['heal_action'] = heal_act
        ss = [s for s in samples if t0 <= s['t'] <= t1]
        turns = len({s['t'] for s in ss})
        f['actions'] = len(ss); f['turns'] = turns
        lost = gained = 0
        prev = None
        for s in ss:
            if s['hp'] is not None and prev is not None:
                if s['hp'] < prev: lost += prev - s['hp']
                elif s['hp'] > prev: gained += s['hp'] - prev
            if s['hp'] is not None: prev = s['hp']
        f['hp_lost'] = lost; f['hp_gained'] = gained; f['mhp'] = e['mhp']
        at = [s for s in ss if s['t'] >= tl][:1]
        if at:
            s = at[0]
            adj = [m for m in s['mon'] if max(abs(m[3]), abs(m[4])) == 1]
            f['adj_hostile'] = sum(1 for m in adj if 'u' not in m[2] and 'r' not in m[2] and m[0] not in '@I')
            f['pet_adjacent'] = any(('u' in m[2] or 'r' in m[2]) for m in adj)
            f['corridor_nb'] = sum(1 for c in s['nb'] if cl.is_corridor(*c))
            f['door_nb'] = sum(1 for c in s['nb'] if cl.is_door(*c))
        out_low.append(f)
    return out_low, by_species


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 3) if xs else None


def summarize(low, spec, weights=None):
    """weights: species -> weight (ybc's low-episode species mix) for the standardized kill rate."""
    n = len(low)
    o = {'low_episodes': n}
    if not n: return o
    hits = sum(f['hits'] for f in low); miss = sum(f['misses'] for f in low)
    o['kill_rate'] = mean([1.0 if f['killed'] else 0.0 for f in low])
    o['killed_by_hero'] = mean([1.0 if f['killed_by_hero'] else 0.0 for f in low])
    o['died'] = mean([1.0 if f['died'] else 0.0 for f in low])
    o['hit_rate'] = round(hits / (hits + miss), 3) if hits + miss else None
    o['hero_swings_per_episode'] = round((hits + miss) / n, 2)
    o['hits_per_hero_kill_low'] = round(sum(f['hits'] for f in low if f['killed_by_hero']) / max(1, sum(f['killed_by_hero'] for f in low)), 2)
    ha = sum(f['hits_after'] for f in low); ma = sum(f['miss_after'] for f in low)
    o['hit_rate_after_low'] = round(ha / (ha + ma), 3) if ha + ma else None
    o['swings_after_low_per_episode'] = round((ha + ma) / n, 2)
    o['mon_atk_after_low_per_action'] = round(sum(f['mon_atk_after'] for f in low) / max(1, sum(f['actions_after'] for f in low)), 3)
    o['swings_after_low_per_action'] = round((ha + ma) / max(1, sum(f['actions_after'] for f in low)), 3)
    o['pet_hits_after_low_per_episode'] = mean([f['pet_after'] for f in low])
    o['actions_after_low_per_episode'] = mean([f['actions_after'] for f in low])
    o['door_neighbours'] = mean([f.get('door_nb') for f in low])
    o['hits_before_low'] = mean([f['hits_before_low'] for f in low])
    o['adj_hostile'] = mean([f.get('adj_hostile') for f in low])
    o['share_two_plus_adjacent'] = mean([1.0 if (f.get('adj_hostile') or 0) >= 2 else 0.0 for f in low if 'adj_hostile' in f])
    o['pet_adjacent'] = mean([1.0 if f.get('pet_adjacent') else 0.0 for f in low if 'pet_adjacent' in f])
    o['corridor_neighbours'] = mean([f.get('corridor_nb') for f in low])
    o['pet_strikes_per_episode'] = mean([f['pet_strikes'] for f in low])
    o['actions_per_turn'] = round(sum(f['actions'] for f in low) / max(1, sum(f['turns'] for f in low)), 3)
    o['mon_attacks_per_action'] = round(sum(f['mon_atk'] for f in low) / max(1, sum(f['actions'] for f in low)), 3)
    o['hp_lost_per_mon_attack_frac'] = round(sum(f['hp_lost'] / f['mhp'] for f in low if f['mhp']) / max(1, sum(f['mon_atk'] for f in low)), 4)
    o['hp_gained_frac_per_episode'] = mean([f['hp_gained'] / f['mhp'] for f in low if f['mhp']])
    o['heal_action_share'] = mean([1.0 if f['heal_action'] else 0.0 for f in low])
    o['elbereth_share'] = mean([1.0 if f['elbereth'] else 0.0 for f in low])
    el = [f for f in low if f['elbereth']]
    o['elbereth_episodes'] = len(el)
    o['flee_after_elbereth_share'] = mean([1.0 if f['flee_after_elbereth'] else 0.0 for f in el])
    o['kill_rate_elbereth_episodes'] = mean([1.0 if f['killed'] else 0.0 for f in el])
    o['kill_rate_no_elbereth'] = mean([1.0 if f['killed'] else 0.0 for f in low if not f['elbereth']])
    o['kill_rate_first_melee'] = mean([1.0 if f['killed'] else 0.0 for f in low if f['first_act'] == 'melee'])
    o['first_melee_episodes'] = sum(1 for f in low if f['first_act'] == 'melee')
    # partition: Elbereth engraved / no Elbereth and the hero died / the rest; share and kill rate of each,
    # and in the rest, kill rate when melee is the first low decision and when it is not
    parts = {'elbereth': [f for f in low if f['elbereth']],
             'no_elbereth_died': [f for f in low if not f['elbereth'] and f['died']],
             'no_elbereth_lived': [f for f in low if not f['elbereth'] and not f['died']]}
    for k, fs in parts.items():
        o['part_' + k] = [len(fs), round(len(fs) / n, 3), mean([1.0 if f['killed'] else 0.0 for f in fs])]
    lv = parts['no_elbereth_lived']
    for k, fs in (('melee', [f for f in lv if f['first_act'] == 'melee']), ('other', [f for f in lv if f['first_act'] != 'melee'])):
        o['lived_first_' + k] = [len(fs), mean([1.0 if f['killed'] else 0.0 for f in fs]),
                                 round(sum(f['hits_after'] + f['miss_after'] for f in fs) / max(1, len(fs)), 2)]
    first = collections.Counter(f['first_act'] for f in lv)
    o['lived_first_act_mix'] = {a: round(c / max(1, len(lv)), 3) for a, c in first.most_common()}
    if weights:
        by = collections.defaultdict(list)
        for f in low: by[f['sp']].append(1.0 if f['killed'] else 0.0)
        cov = {s: w for s, w in weights.items() if by[s]}
        tot = sum(cov.values())
        o['kill_rate_std_species'] = round(sum(w / tot * statistics.fmean(by[s]) for s, w in cov.items()), 3) if tot else None
        o['species_coverage'] = round(tot / sum(weights.values()), 3)
    # damage proxy over all Dlvl 5-14 episodes of the species ybc meets at low HP: hero hits per hero kill
    if weights:
        k = collections.Counter(); h = collections.Counter()
        for sp, hits_, kh in spec:
            if kh: k[sp] += 1; h[sp] += hits_
        cov = {s: w for s, w in weights.items() if k[s] >= 3}
        tot = sum(cov.values())
        o['hits_per_hero_kill_std_species'] = round(sum(w / tot * h[s] / k[s] for s, w in cov.items()), 2) if tot else None
    return o


def main(nao_dir, outp, *ybc_specs):
    letters = json.load(open(os.path.join(HERE, 'monster_letters.json')))
    pieces = []
    for p in ca.cohort_pieces():
        f = os.path.join(nao_dir, p['id'] + '.jsonl')
        if os.path.exists(f): pieces.append((p['group'], p['role'], f))
    for spec in ybc_specs:
        label, dirs = spec.split('=')
        for d in dirs.split(','):
            for p in lh.ybc_pieces(d): pieces.append((label, p['role'], p['path']))
    with mp.Pool(int(os.environ.get('JOBS', 20))) as pool:
        got = pool.map(low_episode_features, [(f, letters) for _, _, f in pieces], chunksize=4)
    groups = collections.defaultdict(lambda: ([], []))
    for (g, role, _), (low, spec) in zip(pieces, got):
        for key in (g + ' | all', g + ' | ' + role):
            groups[key][0].extend(low); groups[key][1].extend(spec)
    res = {}
    ybc_labels = [s.split('=')[0] for s in ybc_specs]
    for lab in ybc_labels:
        for key in [k for k in groups if k.startswith(lab + ' | ')]:
            role = key.split(' | ')[1]
            w = collections.Counter(f['sp'] for f in groups[key][0])
            res[key] = summarize(*groups[key], weights=w)
            for hg in ('ascended', 'near', 'ordinary'):
                hk = hg + ' | ' + role
                if hk in groups:
                    res[hk + ' (std to ' + key + ')'] = summarize(*groups[hk], weights=w)
    json.dump(res, open(outp, 'w'), indent=1)
    for k, v in res.items(): print(k, json.dumps(v))


if __name__ == '__main__':
    main(*sys.argv[1:])
