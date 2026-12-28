#!/usr/bin/env python3
"""Time budget per dungeon level, people against ybc of the same role (teleport #4179).

From the combat scans' command-wait samples (P records: turn, Dlvl, hero square, HP, monsters around), per game:
- stay: turns from the first arrival on Dlvl d to the first arrival on any deeper Dlvl (games that went deeper);
- total: all turns spent on Dlvl d, returns included (gaps over GAP turns between samples are not counted);
- the turns on d split by what the screen shows: moving (the hero's square changed), still with a hostile
  adjacent (fight), still with none adjacent (rest or search), and of those, still at HP below half (rest at low HP);
- for ybc, the same turns split by the strategy that owned the decision (the last trace "strategy" line at or
  before the turn; a fight-pos or strike line counts as fight for its own turn), grouped into the categories
  below, overall and separately for moving and still turns.
NAO ttyrecs hold no keys, so for people rest and search cannot be told apart.

Human games are the cohort manifests' tty games recorded from turn 1 (first piece first_T <= 10), pieces joined.
usage: level_time.py NAO_SCANDIR OUT.json YBC_PANEL=STRAT_JSON [...]   (YBC_PANEL holds games.jsonl and scan/)
"""
import bisect, collections, glob, json, os, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

GAP = 300
LEVELS = range(1, 13)
CATS = {
    'explore': ['exploreBasic', 'goAndOpenDoor', 'pushBoulderToExplore', 'crossTrapToFrontier', 'goalRouter',
                'mineReconnect', 'sweepLingeringLevel', 'exitStalledLevel', 'heldMinesTrip'],
    'search': ['walkAndSearch', 'searchCamp', 'searchWhenStuck', 'deepSearchWhenNoDownStair', 'deepSearchCamp',
               'searchVaultHint'],
    'wait': ['waitLastResort', 'waitForSpawns'],
    'hold or ward': ['holdElberethEmergency', 'holdWardForFastThreat', 'holdForRangedSlowFrontier', 'postPrayerDisengage',
                     'fleeWhenInDanger', 'sokoZooRetreat', 'halluHold', 'backtrackFromUnseenFire'],
    'fight': ['FIGHT', 'lureEyeToRoomAndKill', 'huntDistantHostile', 'clearBlockingPassive', 'meleeLastResort',
              'meleeAdjacent', 'fightUnseenAttacker', 'zapCombatWand', 'respondToLostFight', 'throwAtGasSpore',
              'hold-eye-projectile-recovery'],
    'items': ['recoverThrownWeapons', 'leftItems', 'goToConsumableToPickup', 'pickUpEverything', 'goToGoldOrFoodToPickup',
              'grabAdjacentFreeItem', 'goToItemToPickup', 'recoverShedArmorUnderfoot', 'wieldBestWeapon',
              'dropExcessWeight', 'heavyAvoid', 'goldBag', 'prepared-potion-experiment'],
    'altar': ['altarFarmCamp', 'altarCamp', 'sacrificeBeforeEating', 'collectCorpseForSacrifice', 'altarCampTravel',
              'altarFarmTravel'],
    'vault': ['digTowardHeardVault', 'inspectVaultEngraving', 'vaultTeleporterRecover', 'revisitVault', 'digOutOfVault',
              'followVaultGuard', 'pursueProtection'],
    'stairs and pet': ['descendStairs', 'descendStairsWhenSearchStale', 'descendStairsWhenOutOfFood', 'fetchPetBeforeDescent',
                       'swapWithPet', 'digDownWhenStuck', 'halluStair'],
}
CAT_OF = {s: c for c, ss in CATS.items() for s in ss}


def cat_of(name):
    if name.startswith('<goal:'): return 'explore' if 'navigation' in name else 'other'
    return CAT_OF.get(name, 'other')


def samples(paths):
    out = []
    for p in paths:
        for line in open(p):
            r = json.loads(line)
            if r['k'] == 'P' and r.get('t') is not None and r.get('d') is not None and r.get('h'):
                out.append(r)
    out.sort(key=lambda r: r['t'])
    return out


def game_stats(ss, strat=None):
    """strat: sorted [(turn, strategy)] for ybc, else None."""
    arrive, first_deeper = {}, {}
    for s in ss:
        d = s['d']
        if d not in arrive: arrive[d] = s['t']
        for e in list(arrive):
            if d > e and e not in first_deeper: first_deeper[e] = s['t']
    per = collections.defaultdict(collections.Counter)
    sq = collections.defaultdict(set)   # squares the hero stood on at a command wait, per Dlvl
    # the owning strategy: the last strategy line at or before the turn; a fight-pos or strike line counts as
    # fight for its own turn only
    named = [(t, n) for t, n in strat if n != 'FIGHT'] if strat else None
    st_t = [t for t, _ in named] if strat else None
    fight_t = {t for t, n in strat if n == 'FIGHT'} if strat else None
    for a, b in zip(ss, ss[1:]):
        dt = b['t'] - a['t']
        if dt <= 0 or dt > GAP: continue
        d = a['d']; c = per[d]
        c['total'] += dt
        adj = any(max(abs(m[3]), abs(m[4])) == 1 and 'u' not in m[2] and 'r' not in m[2] for m in a['mon'])
        moving = a['h'] != b['h'] or b['d'] != d
        sq[d].add(tuple(a['h']))
        if moving: c['moving'] += dt
        elif adj: c['still, hostile adjacent'] += dt
        else:
            c['still, none adjacent'] += dt
            if a.get('hp') is not None and a.get('mhp') and a['hp'] * 2 < a['mhp']: c['still at HP below half'] += dt
        if strat:
            i = bisect.bisect_right(st_t, a['t']) - 1
            k = 'fight' if a['t'] in fight_t else cat_of(named[i][1]) if i >= 0 else 'other'
            c['ybc: ' + k] += dt
            c[('ybc moving: ' if moving else 'ybc still: ') + k] += dt
    for d, v in sq.items(): per[d]['squares stood on'] = len(v)
    stays = {d: first_deeper[d] - arrive[d] for d in first_deeper}
    return stays, per


def pct(v, q):
    v = sorted(v); return v[min(len(v) - 1, int(q * len(v)))] if v else None


def main(nao_dir, outp, *panels):
    games = []   # (group, role, stays, per)
    man = json.load(open(os.path.expanduser('~/nao/events/rawN/MANIFEST.json'))) + \
        json.load(open(os.path.expanduser('~/scratch-ordinary/ord/MANIFEST.json')))
    by_game = collections.defaultdict(list)
    for e in man:
        if e['layout_class'] != 'tty': continue
        p = os.path.join(nao_dir, e['id'].removesuffix('.bz2') + '.jsonl')
        if os.path.exists(p): by_game[(e['group'], e.get('role'), tuple(e['game']))].append((e.get('first_T') or 99, p))
    for (g, role, _), ps in by_game.items():
        ps.sort()
        if ps[0][0] > 10 or not role: continue
        st, per = game_stats(samples([p for _, p in ps]))
        games.append((g, role, st, per))
    for spec in panels:
        pdir, sj = spec.split('=')
        strat = json.load(open(sj))
        for g in map(json.loads, open(os.path.join(pdir, 'games.jsonl'))):
            seed = str(g['seed']); f = os.path.join(pdir, 'scan', seed + '.ttyrec.jsonl')
            if not os.path.exists(f): continue
            st, per = game_stats(samples([f]), [tuple(x) for x in strat.get(seed, [])])
            games.append(('ybc', g['role'][:3], st, per))
    res = {}
    keys = sorted({(g if g == 'ybc' else 'people', r) for g, r, _, _ in games})
    for grp, role in keys:
        gs = [x for x in games if (x[0] == 'ybc') == (grp == 'ybc') and x[1] == role]
        for d in LEVELS:
            stays = [x[2][d] for x in gs if d in x[2]]
            pers = [x[3][d] for x in gs if d in x[3] and x[3][d]['total'] > 0]
            if not pers: continue
            o = {'games_on_level': len(pers), 'games_went_deeper': len(stays),
                 'stay_median': pct(stays, 0.5), 'stay_p75': pct(stays, 0.75),
                 'total_median': pct([p['total'] for p in pers], 0.5), 'total_mean': round(statistics.fmean(p['total'] for p in pers), 1)}
            tot = collections.Counter()
            for p in pers: tot.update(p)
            o['mean_turns'] = {k: round(v / len(pers), 1) for k, v in sorted(tot.items()) if k not in ('total', 'squares stood on')}
            o['mean_squares_stood_on'] = round(tot['squares stood on'] / len(pers), 1)
            o['moving_turns_per_square'] = round(tot['moving'] / max(1, tot['squares stood on']), 2)
            res['%s | %s | Dlvl %d' % (grp, role, d)] = o
    json.dump(res, open(outp, 'w'), indent=1)
    for k, v in res.items(): print(k, json.dumps(v))


if __name__ == '__main__':
    main(*sys.argv[1:])
