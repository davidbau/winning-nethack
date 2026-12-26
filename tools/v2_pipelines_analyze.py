#!/usr/bin/env python3
# v2 copy of pipelines_analyze.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Pipelines and camps analysis.  Input ~/nao/events/pipelines/scan.json (from pipelines_scan.py).
Output ~/nao/events/pipelines/summary.json (copy to nethack-briefing/data/pipelines-summary.json).
"""
import os, json, collections, random, statistics, re

OUT = os.path.expanduser('~/nao/events/v2/pipelines')
G = json.load(open(OUT + '/scan.json'))
BANDS = [('1-4', 1, 4), ('5-9', 5, 9), ('10-14', 10, 14), ('15-19', 15, 19), ('20-24', 20, 24), ('25-34', 25, 34), ('35+', 35, 99)]


def band(d):
    if d is None:
        return None
    for n, lo, hi in BANDS:
        if lo <= d <= hi:
            return n
    return None


# ---- activities: (event types, min events N, max gap G between consecutive events, filter)
ACT = {
    'dilute_or_blank':   dict(types=['dilute', 'fade'], N=5, gap=150),
    'dilute_potions':    dict(types=['dilute'], N=4, gap=150),
    'blank_scrolls':     dict(types=['fade'], N=4, gap=150),
    'holy_water_batches': dict(types=['holy_water'], N=2, gap=3000),
    'protection_buys':   dict(types=['protection'], N=2, gap=400),
    'altar_sacrifice':   dict(types=['sacrifice'], N=5, gap=200),
    'wraith_xp':         dict(types=['xp_up'], N=2, gap=600, extra='wraith'),
    'pudding_farm':      dict(types=['pudding'], N=10, gap=100),
    'troll_farm':        dict(types=['troll_revive'], N=3, gap=300),
    'marker_writing':    dict(types=['write'], N=4, gap=300),
    'charging_loop':     dict(types=['charged'], N=2, gap=400),
    'unicorn_gems':      dict(types=['unicorn'], N=2, gap=400),
    'elbereth_camp':     dict(types=['elbereth'], N=3, gap=150),
}


def dedupe_writes(ev):
    # a typed prompt shows up many times; keep the longest text per burst within 3 turns
    out = []
    last = None
    for e in sorted(ev, key=lambda z: z[1]):
        if last and e[1] - last[1] <= 3 and e[3] == last[3] and (e[5] or '').startswith((last[5] or '')[:3]):
            if len(e[5] or '') >= len(last[5] or ''):
                out[-1] = e
                last = e
            continue
        out.append(e); last = e
    return out


def episodes(events, spec):
    ev = [e for e in events if e[0] in spec['types'] and (not spec.get('extra') or e[5] == spec['extra'])]
    if 'write' in spec['types']:
        ev = dedupe_writes(ev)
    by = collections.defaultdict(list)
    for e in ev:
        by[(e[6], e[3], e[2])].append(e)          # same piece and level
    eps = []
    for k, L in by.items():
        L.sort(key=lambda z: z[1])
        cur = [L[0]]
        for e in L[1:]:
            if e[1] - cur[-1][1] <= spec['gap']:
                cur.append(e)
            else:
                if len(cur) >= spec['N']:
                    eps.append(cur)
                cur = [e]
        if len(cur) >= spec['N']:
            eps.append(cur)
    return ev, eps


# ---- observed time by band
def obs_by_band(g):
    t = collections.Counter()
    for pname, loc, d, secs, feat in g['levels']:
        b = band(d) if d is not None and not loc.startswith('Home') else None
        if b:
            t[b] += secs
    return t


for g in G:
    g['obs'] = obs_by_band(g)
    g['obs_total'] = sum(sum(s for _, _, _, s, _ in [lv]) for lv in g['levels'])

summary = dict(games={k: sum(1 for g in G if g['kind'] == k) for k in ('ascended', 'near')})
summary['observed_turns'] = {k: sum(g['obs_total'] for g in G if g['kind'] == k) for k in ('ascended', 'near')}

# games that have enough observed time to count (>=1000 turns)
GG = [g for g in G if g['obs_total'] >= 1000]
summary['games_with_1000_observed'] = {k: sum(1 for g in GG if g['kind'] == k) for k in ('ascended', 'near')}


def mh_ratio(rows):
    """rows: list of per-account dicts {kind: {band: (events, turns)}}; Mantel-Haenszel rate ratio asc/near."""
    num = den = 0.0
    for b, _, _ in BANDS:
        ea = sum(r['ascended'].get(b, (0, 0))[0] for r in rows); ta = sum(r['ascended'].get(b, (0, 0))[1] for r in rows)
        en = sum(r['near'].get(b, (0, 0))[0] for r in rows); tn = sum(r['near'].get(b, (0, 0))[1] for r in rows)
        T = ta + tn
        if ta < 500 or tn < 500:
            continue
        num += ea * tn / T
        den += en * ta / T
    return (num / den) if den > 0 else None


results = {}
for name, spec in ACT.items():
    per_game = []
    for g in G:
        ev, eps = episodes(g['events'], spec)
        per_game.append((g, ev, eps))
    res = dict(spec={k: v for k, v in spec.items() if k != 'types'}, types=spec['types'])
    for kind in ('ascended', 'near'):
        S = [x for x in per_game if x[0]['kind'] == kind and x[0]['obs_total'] >= 1000]
        n = len(S)
        any_ev = sum(1 for g, ev, eps in S if ev)
        any_ep = sum(1 for g, ev, eps in S if eps)
        neps = sum(len(eps) for g, ev, eps in S)
        events = sum(len(ev) for g, ev, eps in S)
        turns = sum(g['obs_total'] for g, ev, eps in S)
        first_t = [min(e[1] for e in ev) for g, ev, eps in S if ev]
        ep_t = [eps[0][0][1] for g, ev, eps in S if eps]
        ep_xl = [eps[0][0][4] for g, ev, eps in S if eps and eps[0][0][4] is not None]
        ep_band = collections.Counter(band(ep[0][2]) if ep[0][2] is not None else 'other' for g, ev, eps in S for ep in eps)
        vol = [len(ep) for g, ev, eps in S for ep in eps]
        r = dict(games=n, observed_turns=turns, games_with_event=any_ev, games_with_episode=any_ep, episodes=neps,
                 events=events, episode_size_median=statistics.median(vol) if vol else None,
                 episode_size_max=max(vol) if vol else None,
                 first_event_turn_median=statistics.median(first_t) if first_t else None,
                 episode_turn_median=statistics.median(ep_t) if ep_t else None,
                 episode_xl_median=statistics.median(ep_xl) if ep_xl else None,
                 episodes_by_band=dict(ep_band))
        if name == 'protection_buys':
            amt = [e[5] for g, ev, eps in S for e in ev if e[5]]
            r['gold_drop_per_reward_median'] = statistics.median(amt) if amt else None
            # protection points seen vs selfless (maxed or over-offer) messages
            r['selfless_messages'] = sum(1 for g in S for e in g[0]['events'] if e[0] == 'selfless')
        res[kind] = r
    # matched-depth ratio with account bootstrap
    acct = collections.defaultdict(lambda: {'ascended': {}, 'near': {}})
    for g, ev, eps in per_game:
        if g['obs_total'] < 1000:
            continue
        for b, secs in g['obs'].items():
            ee = sum(1 for ep in eps if band(ep[0][2]) == b)
            cur = acct[g['account']][g['kind']].get(b, (0, 0))
            acct[g['account']][g['kind']][b] = (cur[0] + ee, cur[1] + secs)
    rows = list(acct.values())
    point = mh_ratio(rows)
    boots = []
    rnd = random.Random(7)
    for _ in range(400):
        samp = [rows[rnd.randrange(len(rows))] for _ in rows]
        v = mh_ratio(samp)
        if v is not None:
            boots.append(v)
    boots.sort()
    res['mh_ratio_asc_over_near'] = point
    res['mh_ci'] = [boots[int(0.025 * len(boots))], boots[int(0.975 * len(boots))]] if len(boots) > 40 else None
    res['accounts'] = len(rows)
    results[name] = res
summary['pipelines'] = results

# ---- other counts: sacrifice outcomes, protection, prayer timing
extra = {}
for kind in ('ascended', 'near'):
    S = [g for g in G if g['kind'] == kind and g['obs_total'] >= 1000]
    c = collections.Counter()
    for g in S:
        for e in g['events']:
            c[e[0]] += 1
    extra[kind] = dict(c)
    pr = []
    for g in S:
        T = sorted({(e[1], e[6]) for e in g['events'] if e[0] == 'pray'})
        for (a, pa), (b, pb) in zip(T, T[1:]):
            if pa == pb and 0 < b - a < 5000:
                pr.append(b - a)
    extra[kind]['prayer_gaps_n'] = len(pr)
    extra[kind]['prayer_gap_quartiles'] = statistics.quantiles(pr, n=4) if len(pr) > 3 else None
    extra[kind]['prayer_gaps_under_1000'] = sum(1 for v in pr if v < 1000)
summary['event_totals'] = extra

# ---- camps
def branch(loc, d, feat):
    if loc.startswith('Home'):
        return 'Quest'
    if loc == 'Fort Ludios':
        return 'Fort Ludios'
    if loc in ('End Game',) or loc.startswith('Plane') or loc.startswith('Astral'):
        return 'Endgame planes'
    if d is None:
        return 'unknown'
    if d >= 30:
        return 'Gehennom (Dlvl 30+)'
    if d >= 26:
        return 'Castle / Valley zone (26-29)'
    if feat.get('boulder', 0) >= 20 and d <= 10:
        return 'Sokoban (boulders)'
    if feat.get('mines_mon', 0) >= 3 and 3 <= d <= 13:
        return 'Gnomish Mines (gnomes/dwarves)'
    if feat.get('temple', 0) >= 1 and 5 <= d <= 8 and feat.get('mines_mon', 0) >= 1:
        return 'Minetown'
    return 'main dungeon or unlabelled (Dlvl %s)' % ('1-9' if d <= 9 else '10-25')


def classify(feat, secs):
    f = feat
    labels = []
    farm = dict(pudding=f.get('pudding', 0) >= 10, troll=f.get('troll_revive', 0) >= 3, wraith=f.get('xp_up', 0) >= 3)
    if f.get('boulder', 0) >= 20:
        labels.append('Sokoban puzzle work')
    altar = f.get('sacrifice', 0) + f.get('holy_water', 0) + f.get('protection', 0) + f.get('altar', 0) + f.get('temple', 0)
    if altar >= 3:
        labels.append('altar or temple work')
    if f.get('protection', 0) >= 1:
        labels.append('buying protection')
    if f.get('dilute', 0) + f.get('fade', 0) >= 4:
        labels.append('dilute / blank pipeline')
    if f.get('write', 0) >= 4:
        labels.append('marker writing')
    if f.get('shop', 0) >= 3:
        labels.append('shop trading')
    if any(farm.values()):
        labels.append('farming (%s)' % ','.join(k for k, v in farm.items() if v))
    if f.get('elbereth', 0) >= 3:
        labels.append('Elbereth rest')
    if f.get('dig', 0) >= 5:
        labels.append('digging')
    if f.get('kill', 0) >= 25:
        labels.append('heavy fighting')
    if f.get('search', 0) >= 3:
        labels.append('searching for hidden passages')
    dens = 100.0 * f.get('msgs', 0) / max(secs, 1)
    if not labels and dens < 4:
        labels.append('quiet: few messages (waiting / resting / searching)')
    if not labels:
        labels.append('unexplained')
    return labels, dens


camps = []
for g in G:
    for pname, loc, d, secs, feat in g['levels']:
        if secs >= 2500:
            labels, dens = classify(feat, secs)
            camps.append(dict(kind=g['kind'], account=g['account'], role=g['role'], piece=pname, loc=loc, d=d,
                              secs=secs, branch=branch(loc, d, feat), labels=labels, density=round(dens, 1), feat=feat))
summary['camps_total'] = {k: sum(1 for c in camps if c['kind'] == k) for k in ('ascended', 'near')}
tab = collections.defaultdict(lambda: collections.Counter())
for c in camps:
    tab[c['kind']][c['labels'][0]] += 1
summary['camps_primary_label'] = {k: dict(v) for k, v in tab.items()}
btab = collections.defaultdict(lambda: collections.Counter())
for c in camps:
    btab[c['kind']][c['branch']] += 1
summary['camps_branch'] = {k: dict(v) for k, v in btab.items()}
summary['camps_unexplained_share'] = {k: round(sum(1 for c in camps if c['kind'] == k and c['labels'][0] == 'unexplained') / max(1, sum(1 for c in camps if c['kind'] == k)), 2) for k in ('ascended', 'near')}
summary['camps_by_account_top'] = collections.Counter(c['account'] for c in camps).most_common(8)
summary['camps_longest'] = sorted(({k: c[k] for k in ('kind', 'account', 'd', 'loc', 'secs', 'branch', 'labels')} for c in camps), key=lambda z: -z['secs'])[:15]
json.dump(summary, open(OUT + '/summary.json', 'w'), indent=1, default=str)
json.dump(camps, open(OUT + '/camps.json', 'w'), default=str)
print(json.dumps(summary, indent=1, default=str)[:12000])
