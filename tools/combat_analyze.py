#!/usr/bin/env python3
"""Tactical combat statistics from combat_scan pieces: ascenders, near-ascenders, ordinary players (and any other
panel, such as ybc, through summarize()).

usage: combat_analyze.py SCANDIR OUT.json [OUT.md]       (run on quadro; reads the rawN and ordinary manifests)

Units.  An episode is one hostile species engaging the hero (tools/combat_lib.py).  Rates are pooled over pieces
(sum of numerators over sum of denominators); "per game" medians are over pieces with at least 5 episodes.
Turns are observed turns: the forward steps of T between consecutive messages, steps over 200 dropped.
Stage = Dlvl at the episode's start in depth bands (the scan has no branch).  Only tty pieces are used.
"""
import collections, json, os, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl

STAGES = [(1, 4, 'Dlvl 1-4'), (5, 9, 'Dlvl 5-9'), (10, 14, 'Dlvl 10-14'), (15, 24, 'Dlvl 15-24'), (25, 99, 'Dlvl 25+')]
XLS = [(1, 5, 'XL 1-5'), (6, 9, 'XL 6-9'), (10, 13, 'XL 10-13'), (14, 99, 'XL 14+')]
ACTGROUP = {'zap': 'item', 'read': 'item', 'quaff': 'item', 'apply': 'item', 'cast': 'item', 'fell': 'other',
            'eat': 'other', 'wield': 'other', 'xswap': 'other', 'kick': 'melee', 'throw': 'ranged', 'fire': 'ranged'}
DEC_ACTS = ('melee', 'ranged', 'step_away', 'sidestep', 'stairs', 'elbereth', 'pray', 'item', 'other')
MAGIC = ('zap', 'cast', 'read', 'quaff', 'elbereth', 'pray', 'apply')


def band(v, bands):
    if v is None: return None
    for lo, hi, name in bands:
        if lo <= v <= hi: return name
    return None


def observed_turns(records):
    """{stage: turns} from consecutive message records."""
    out = collections.Counter()
    prev = None
    for r in records:
        if r['k'] != 'm' or r.get('t') is None: continue
        if prev is not None:
            dt = r['t'] - prev['t']
            if 0 < dt <= 200:
                out[band(prev.get('d'), STAGES) or 'other'] += dt
        prev = r
    return out


def piece_summary(records, letters):
    eps, tot = cl.piece_episodes(records, letters)
    turns = observed_turns(records)
    # actions inside a combat window (any episode open), counted once
    covered = set()
    for e in eps:
        covered.update(range(e['start_t'] - 1, e['end_t'] + 1))
    def in_combat(t):
        return t in covered
    acts_in = collections.Counter(a[1] for a in tot['actions'] if in_combat(a[0]))
    prays = [(a[2], a[3], in_combat(a[0])) for a in tot['actions'] if a[1] == 'pray' and a[2] is not None and a[3]]
    return {'eps': eps, 'turns': dict(turns), 'acts_in': dict(acts_in), 'prays': prays,
            'acts_all': dict(collections.Counter(a[1] for a in tot['actions'])), 'died': tot['hero_died']}


class Acc:
    """Pooled counters for one cell of a table (a group, or group x stage, ...)."""
    def __init__(self):
        self.c = collections.Counter(); self.blows = []; self.dis_hp = []; self.pray_hp = []; self.pray_hp_combat = []
        self.pieces = set(); self.accounts = set(); self.by_acct = collections.defaultdict(collections.Counter)

    def add_ep(self, e, piece, account):
        c = self.c
        self.pieces.add(piece); self.accounts.add(account)
        c['episodes'] += 1
        ba = self.by_acct[account]; ba['episodes'] += 1
        for k, v in e['acts'].items(): ba[k] += v
        c['hits'] += e['hits']; c['misses'] += e['misses']
        c['rhits'] += e['rhits']; c['rmiss'] += e['rmiss']
        c['mon_atk'] += e['mon_atk']; c['pet_strikes'] += e['pet_strikes']
        if e['kill'] == 'hero':
            c['hero_kills'] += 1
            c['kill_' + e['kill_by']] += 1
            if e['kill_by'] == 'melee':
                self.blows.append(e['hits'] + 1)
        elif e['kill'] == 'other':
            c['other_kills'] += 1
        for k, v in e['acts'].items():
            c['ep_act_' + k] += v
        if e['adj_samples']:
            c['ep_adjacent'] += 1; c['adj_samples'] += e['adj_samples']
            if e['step_away']: c['ep_stepped_away'] += 1
        c['step_away'] += e['step_away']; c['sidestep'] += e['sidestep']
        c['to_corridor'] += e['to_corridor']; c['to_door'] += e['to_door']
        if e.get('stairs'):
            c['ep_stairs'] += 1
            if e.get('stairs_back') is not None: c['ep_stairs_back'] += 1
        if e['end'] == 'hero_died': c['ep_hero_died'] += 1
        if e['disengage_hp'] is not None:
            self.dis_hp.append(e['disengage_hp']); c['dis_by_' + e['disengage_act']] += 1
        elif e['decisions']:
            c['ep_adjacent_no_disengage'] += 1
        low = None
        for t, hp, mhp, act in e['decisions']:
            if hp is None or not mhp: continue
            b = 'low' if hp * 3 <= mhp else ('mid' if hp * 3 <= 2 * mhp else 'high')
            c['dec_' + b] += 1; c['dec_' + b + '_' + ACTGROUP.get(act, act)] += 1
            if b == 'low' and low is None: low = act
        if low is not None:
            c['low_ep'] += 1; c['low_first_' + ACTGROUP.get(low, low)] += 1
            c['low_out_' + ('died' if e['end'] == 'hero_died' else 'killed' if e['kill'] else 'escaped' if e['end'] in ('level', 'gap') else 'other')] += 1
        if e['hpmin'] is not None and e.get('mhp'):
            c['ep_hp_known'] += 1
            if e['hpmin'] * 3 < e['mhp']: c['ep_below_third'] += 1
            if e['hpmin'] * 2 < e['mhp']: c['ep_below_half'] += 1
        if e['kill'] is None and e['end'] in ('gap', 'level') and (e['hits'] + e['misses'] + e['rhits'] + e['rmiss']) == 0:
            c['ep_no_attack_no_kill'] += 1

    def result(self):
        c = self.c
        def r(a, b, k=1.0, nd=2):
            return round(k * a / b, nd) if b else None
        melee_att = c['hits'] + c['misses'] + c['kill_melee']
        ranged_kills = c['kill_throw'] + c['kill_fire']
        kills = c['hero_kills'] + c['other_kills']
        return {
            'episodes': c['episodes'], 'pieces': len(self.pieces), 'accounts': len(self.accounts),
            # the largest single account's share, the briefing's one-account check
            **{'top_account_share_' + k: r(max([b[k] for b in self.by_acct.values()] + [0]), sum(b[k] for b in self.by_acct.values()))
               for k in ('episodes', 'wield', 'xswap', 'apply', 'cast', 'zap', 'elbereth')},
            'hero_kills': c['hero_kills'], 'other_kills': c['other_kills'],
            # 1 melee
            'blows_per_melee_kill_mean': round(statistics.mean(self.blows), 2) if self.blows else None,
            'blows_per_melee_kill_median': statistics.median(self.blows) if self.blows else None,
            'hits_per_hero_kill': r(c['hits'] + c['kill_melee'], c['hero_kills']),
            'misses_per_hero_kill': r(c['misses'], c['hero_kills']),
            'to_hit': r(c['hits'] + c['kill_melee'], melee_att),
            # 3 ranged
            'kill_share_melee': r(c['kill_melee'], c['hero_kills']),
            'kill_share_missile': r(ranged_kills, c['hero_kills']),
            'kill_share_zap': r(c['kill_zap'], c['hero_kills']),
            'kill_share_spell': r(c['kill_cast'], c['hero_kills']),
            'ranged_actions_per_100_ep': r(sum(c['ep_act_' + k] for k in cl.RANGED), c['episodes'], 100, 1),
            # 4 moving away
            'share_adjacent_ep_stepped_away': r(c['ep_stepped_away'], c['ep_adjacent']),
            'step_aways_per_100_adjacent_turns': r(c['step_away'], c['adj_samples'], 100, 1),
            'step_away_to_corridor_share': r(c['to_corridor'], c['step_away']),
            'step_away_to_door_share': r(c['to_door'], c['step_away']),
            'disengage_hp_median': round(statistics.median(self.dis_hp), 2) if self.dis_hp else None,
            'n_disengage': len(self.dis_hp),
            'disengage_hp_q1': round(statistics.quantiles(self.dis_hp, n=4)[0], 2) if len(self.dis_hp) >= 4 else None,
            'disengage_hp_q3': round(statistics.quantiles(self.dis_hp, n=4)[2], 2) if len(self.dis_hp) >= 4 else None,
            'share_disengage_at_or_below_third': r(sum(1 for v in self.dis_hp if v <= 1 / 3), len(self.dis_hp)),
            'share_adjacent_ep_never_disengaged': r(c['ep_adjacent_no_disengage'], c['ep_adjacent']),
            **{'disengage_by_' + k: r(c['dis_by_' + k], len(self.dis_hp)) for k in ('step_away', 'stairs', 'elbereth', 'pray', 'quaff', 'read', 'zap', 'apply', 'cast')},
            # low HP: decisions with an episode monster adjacent, by HP band before the key
            **{'dec_%s_n' % b: c['dec_' + b] for b in ('high', 'mid', 'low')},
            **{'dec_%s_%s' % (b, a): r(c['dec_%s_%s' % (b, a)], c['dec_' + b], 1, 3) for b in ('high', 'mid', 'low') for a in DEC_ACTS},
            'low_ep': c['low_ep'],
            **{'low_first_' + a: r(c['low_first_' + a], c['low_ep'], 1, 3) for a in DEC_ACTS},
            **{'low_outcome_' + a: r(c['low_out_' + a], c['low_ep'], 1, 3) for a in ('killed', 'escaped', 'died', 'other')},
            # 5 magic and items, per 100 episodes (actions inside an episode's turns)
            **{'per100ep_' + k: r(c['ep_act_' + k], c['episodes'], 100, 1) for k in MAGIC + ('eat', 'wield', 'xswap', 'throw', 'fire', 'kick')},
            # 6 stairs
            'share_ep_ended_by_stairs': r(c['ep_stairs'], c['episodes'], 1, 3),
            'share_stairs_came_back_100t': r(c['ep_stairs_back'], c['ep_stairs']),
            # 7 pet
            'pet_kill_share': r(c['other_kills'], kills),
            'pet_strikes_per_hero_melee_attack': r(c['pet_strikes'], melee_att),
            # 8 hp
            'share_ep_hp_below_half': r(c['ep_below_half'], c['ep_hp_known'], 1, 3),
            'share_ep_hp_below_third': r(c['ep_below_third'], c['ep_hp_known'], 1, 3),
            'hero_deaths_per_1000_ep': r(c['ep_hero_died'], c['episodes'], 1000, 1),
            'mon_attacks_per_episode': r(c['mon_atk'], c['episodes']),
            'pray_hp_median': round(statistics.median(self.pray_hp), 2) if self.pray_hp else None,
            'pray_hp_combat_median': round(statistics.median(self.pray_hp_combat), 2) if self.pray_hp_combat else None,
            'n_prayers': len(self.pray_hp), 'n_prayers_combat': len(self.pray_hp_combat),
            'turns': c['turns'],
            'episodes_per_1000_turns': r(c['episodes'], c['turns'], 1000, 1),
            'combat_actions_per_1000_turns': r(melee_att + c['rhits'] + c['rmiss'] + sum(c['ep_act_' + k] for k in ('zap', 'cast')), c['turns'], 1000, 1),
        }


def summarize(pieces):
    """pieces: list of dicts {id, group, role, account, summary (piece_summary)}.  Returns nested tables."""
    tabs = collections.defaultdict(lambda: collections.defaultdict(Acc))
    species = collections.defaultdict(lambda: collections.defaultdict(Acc))
    for p in pieces:
        g, s = p['group'], p['summary']
        for st, n in s['turns'].items():
            tabs['all'][g].c['turns'] += n
            if st != 'other': tabs['stage'][(g, st)].c['turns'] += n
        for e in s['eps']:
            keys = [('all', g), ('stage', (g, band(e['d'], STAGES))), ('xl', (g, band(e['xl'], XLS))),
                    ('role', (g, p['role']))]
            for tab, k in keys:
                if k is None or (isinstance(k, tuple) and k[1] is None): continue
                tabs[tab][k].add_ep(e, p['id'], p['account'])
            species[e['sp']][g].add_ep(e, p['id'], p['account'])
        for hp, mhp, comb in s['prays']:
            tabs['all'][g].pray_hp.append(hp / mhp)
            if comb: tabs['all'][g].pray_hp_combat.append(hp / mhp)
    out = {}
    for tab, cells in tabs.items():
        out[tab] = {(k if isinstance(k, str) else ' | '.join(map(str, k))): a.result() for k, a in sorted(cells.items(), key=lambda kv: str(kv[0]))}
    top = sorted(species, key=lambda sp: -sum(a.c['episodes'] for a in species[sp].values()))[:40]
    out['species'] = {sp: {g: species[sp][g].result() for g in species[sp]} for sp in top}
    return out


def cohort_pieces():
    H = os.path.expanduser('~/nao')
    m = json.load(open(H + '/events/rawN/MANIFEST.json'))
    om = json.load(open(os.path.expanduser('~/scratch-ordinary/ord/MANIFEST.json')))
    out = []
    for e in m + om:
        if e['layout_class'] != 'tty': continue
        out.append({'id': e['id'].removesuffix('.bz2'), 'group': e['group'], 'role': e.get('role'), 'account': e['game'][0]})
    return out


def _summ(a):
    return piece_summary(cl.load(a[0]), a[1])


def main():
    scandir, outp = sys.argv[1], sys.argv[2]
    letters = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monster_letters.json')))
    todo = [p for p in cohort_pieces() if os.path.exists(os.path.join(scandir, p['id'] + '.jsonl'))]
    import multiprocessing as mp
    with mp.Pool(int(os.environ.get('JOBS', '16'))) as pool:
        sums = pool.map(_summ, [(os.path.join(scandir, p['id'] + '.jsonl'), letters) for p in todo], chunksize=4)
    pieces = []
    for p, sm in zip(todo, sums):
        p['summary'] = sm; pieces.append(p)
    res = summarize(pieces)
    res['_meta'] = {'pieces': collections.Counter(p['group'] for p in pieces),
                    'accounts': {g: len({p['account'] for p in pieces if p['group'] == g}) for g in ('ascended', 'near', 'ordinary')}}
    json.dump(res, open(outp, 'w'), indent=1, default=str)
    print(json.dumps(res['all'], indent=1))


if __name__ == '__main__':
    main()
