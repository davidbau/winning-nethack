#!/usr/bin/env python3
"""Summaries of the event table: shares, first turns, stage rates per observed 1,000 turns.

usage: events_analyze.py EVENTDIR OUT.json
"""
import collections, json, os, statistics, sys

WIN = [(0, 10000), (10000, 20000), (20000, 30000), (30000, 40000), (40000, 50000), (50000, 60000), (60000, 200000)]


def q(v, p):
    v = sorted(v)
    return v[min(len(v) - 1, int(len(v) * p))] if v else None


def merged(pieces):
    iv = sorted((p['first_T'], p['last_T']) for p in pieces if p['first_T'] is not None and p['last_T'] is not None and p['last_T'] >= p['first_T'])
    out = []
    for a, b in iv:
        if out and a <= out[-1][1] + 50: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out


def main():
    d, outp = sys.argv[1:3]
    G = json.load(open(os.path.join(d, 'pieces.json')))
    ev = {}
    for g in G:
        ev[g['game']] = [json.loads(l) for l in open(os.path.join(d, g['game'] + '.jsonl'))]
    obs_turns = {k: collections.Counter() for k in ('ascended', 'near')}
    games_obs = collections.Counter(); games_start = collections.Counter()
    cover = {}
    for g in G:
        iv = merged(g['pieces']); cover[g['game']] = iv
        if not iv: continue
        games_obs[g['kind']] += 1
        if iv[0][0] <= 100: games_start[g['kind']] += 1
        for lo, hi in WIN:
            obs_turns[g['kind']][lo] += sum(max(0, min(b, hi) - max(a, lo)) for a, b in iv)
    tricks = collections.defaultdict(lambda: {'ascended': [], 'near': []})
    for g in G:
        for e in ev[g['game']]:
            tricks[e['trick']][g['kind']].append((g['game'], e))
    res = {'games_observed': dict(games_obs), 'games_from_start': dict(games_start),
           'observed_turns_by_window': {k: {str(w): v for w, v in c.items()} for k, c in obs_turns.items()}, 'tricks': {}}
    for t, by in sorted(tricks.items()):
        row = {}
        for kind in ('ascended', 'near'):
            L = by[kind]; gs = {g for g, e in L}
            ts = [e['t'] for g, e in L if e['t'] is not None]
            first = {}
            for g, e in L:
                if e['t'] is not None and (g not in first or e['t'] < first[g]): first[g] = e['t']
            f = list(first.values())
            rate = {}
            for lo, hi in WIN:
                n = sum(1 for g, e in L if e['t'] is not None and lo <= e['t'] < hi)
                ot = obs_turns[kind][lo]
                rate[str(lo)] = [n, round(1000 * n / ot, 3) if ot else None]
            fs = [v for g, v in first.items() if cover[g] and cover[g][0][0] <= 100]
            gs_start = {g for g in gs if cover[g] and cover[g][0][0] <= 100}
            row[kind] = {'events': len(L), 'games': len(gs), 'share_of_observed': round(len(gs) / games_obs[kind], 3) if games_obs[kind] else None,
                         'games_from_start_with_trick': len(gs_start), 'share_of_from_start': round(len(gs_start) / games_start[kind], 3) if games_start[kind] else None,
                         'first_turn_median_from_start': q(fs, .5), 'first_turn_iqr_from_start': [q(fs, .25), q(fs, .75)],
                         'first_turn_median': q(f, .5), 'first_turn_iqr': [q(f, .25), q(f, .75)],
                         'xl_median': q([e['xl'] for g, e in L if e.get('xl')], .5), 'dlvl_median': q([e['d'] for g, e in L if e.get('d')], .5),
                         'hp_frac_median': q([e['hp'] / e['mhp'] for g, e in L if e.get('hp') and e.get('mhp')], .5),
                         'rate_per_1000_obs_turns': rate}
        res['tricks'][t] = row
    # pets: share of level changes made with the pet, by window; last trip with pet for fully covered games
    trips = collections.defaultdict(lambda: collections.Counter())
    last = {'ascended': [], 'near': []}
    for g in G:
        pe = [e for e in ev[g['game']] if e['trick'] == 'pet_trip' and e['t'] is not None]
        for e in pe:
            for lo, hi in WIN:
                if lo <= e['t'] < hi:
                    trips[g['kind']][(lo, 'with' if e['with_pet'] else 'without')] += 1
        iv = cover[g['game']]
        full = bool(iv) and iv[0][0] <= 100 and iv[-1][1] >= 0.97 * g['turns'] and len(iv) == 1
        w = [e for e in pe if e['with_pet']]
        if full:
            last[g['kind']].append({'game': g['game'], 'trips': len(pe), 'last_with_pet_t': w[-1]['t'] if w else None, 'last_with_pet_d': w[-1]['d'] if w else None,
                                    'first_pet_free_t': next((e['t'] for e in pe if not e['with_pet']), None), 'turns': g['turns']})
    res['pet_trips_by_window'] = {k: {str(lo): [c[(lo, 'with')], c[(lo, 'without')]] for lo, hi in WIN} for k, c in trips.items()}
    res['pet_last_goodbye_full_games'] = last
    json.dump(res, open(outp, 'w'), indent=1)
    print(json.dumps({k: res[k] for k in ('games_observed', 'games_from_start')}))


if __name__ == '__main__':
    main()
