#!/usr/bin/env python3
"""Altar identity, per-altar offering table and conversion analysis.
usage: altar2_analyze.py ALTAR2DIR DUMPLOGDIR OUT.json
Input: offers.jsonl / visits.jsonl from altar2_extract.py; dumplogs (dungeon overview per game)."""
import os, sys, json, re, collections, random, statistics as st

D2, DL, OUT = sys.argv[1:4]
random.seed(7)
offers = [json.loads(l) for l in open(os.path.join(D2, 'offers.jsonl'))]
visits = [json.loads(l) for l in open(os.path.join(D2, 'visits.jsonl'))]
G = lambda o: (o['game'], o['start'])
ALIGN = {'Law': 'lawful', 'Neu': 'neutral', 'Cha': 'chaotic', 'lawful': 'lawful', 'neutral': 'neutral', 'chaotic': 'chaotic'}


# ---------------------------------------------------------------- dumplog overview: Dlvl -> {branch: text}
def overview(path):
    t = open(path, errors='replace').read()
    i = t.find('The Elemental Planes:')
    sec = t[i:] if i >= 0 else t
    out = {}; br = None; lev = None; rng = {}
    for line in sec.splitlines():
        m = re.match(r" (The Gnomish Mines|The Dungeons of Doom|Gehennom|Sokoban|Fort Ludios|The Quest|Vlad's Tower|The Elemental Planes)[^:]*:(?: levels? (\d+)(?: to (\d+))?)?", line)
        if m:
            br = m.group(1); lev = None
            if m.group(2):
                rng[br] = (int(m.group(2)), int(m.group(3) or m.group(2)))
            continue
        m = re.match(r'\s+Level (\d+):', line)
        if m:
            lev = int(m.group(1)); out[(br, lev)] = ''; continue
        if br and lev is not None and line.startswith('       '):
            out[(br, lev)] += ' ' + line.strip()
    return out, rng


OV = {}
for g in {G(o) for o in offers} | {(v['game'], v['start']) for v in visits}:
    p = os.path.join(DL, f'{g[0]}.{g[1]}.txt')
    if os.path.exists(p):
        OV[g] = overview(p)

# ---------------------------------------------------------------- per-game structures
vis_by_game = collections.defaultdict(list)
for v in visits:
    vis_by_game[(v['game'], v['start'])].append(v)
izchak = collections.defaultdict(set)      # (game) -> set of Dlvl with an Izchak greeting
for v in visits:
    for t, s in v['shops']:
        if 'Izchak' in s and v['d']:
            izchak[(v['game'], v['start'])].add(v['d'])
looks = collections.defaultdict(list)      # (game,d) -> (t, pos, god, align, highflag)
temple_d = collections.defaultdict(set)    # game -> Dlvl set with temple cues
TEMPLE_KINDS = {'intones', 'sacred', 'peace', 'forbidding', 'strange_forbidding'}
for v in visits:
    g = (v['game'], v['start'])
    for t, pos, god, al, hi in v['looks']:
        looks[(g, v['d'])].append((t, tuple(pos), god, al, hi, v['file'], v['vi']))
    if any(k in TEMPLE_KINDS for _, k in v['temple']) and v['d']:
        temple_d[g].add(v['d'])
god_align = collections.defaultdict(dict)
for (g, d), L in looks.items():
    for t, pos, god, al, hi, f, vi in L:
        god_align[g][god] = al
allegiance = collections.defaultdict(list)  # game -> turns of hero conversions
for o in offers:
    if 'allegiance' in o['res'] and 'strong_feeling' in o['res']:
        allegiance[G(o)].append(o['t'])


def hero_align(o):
    g = G(o)
    if any(tt <= o['t'] for tt in allegiance.get(g, [])):
        return ALIGN.get(o['align'], o['align'])
    return ALIGN.get(o['align0'], o['align0'])


# ---------------------------------------------------------------- branch classification
def branch_of(o):
    loc = o['loc']
    d = o['d']
    if loc is None:
        return 'unresolved', 'no status location'
    if not re.fullmatch(r'\d+', str(loc)):
        if str(loc).startswith('Home'): return 'Quest', 'status'
        if 'Ludios' in str(loc): return 'Fort Ludios', 'status'
        return 'Endgame', 'status'
    d = int(loc)
    g = G(o)
    iz = d in izchak.get(g, ())
    if g in OV:
        ov, rng = OV[g]
        c = []
        for (b, l), txt in ov.items():
            if l == d and b in ('The Gnomish Mines', 'The Dungeons of Doom', 'Gehennom') and re.search(r'temple|altar', txt, re.I):
                c.append(b)
        c = sorted(set(c))
        if len(c) == 1:
            return {'The Gnomish Mines': 'Mines', 'The Dungeons of Doom': 'Main', 'Gehennom': 'Gehennom'}[c[0]], 'overview'
        if len(c) > 1:
            if iz: return 'Mines', 'overview+Izchak'
            return 'ambiguous', '+'.join(x.split()[-1] for x in c)
        if iz: return 'Mines', 'Izchak'
        return 'unresolved', 'overview lists no altar at this Dlvl'
    if iz:
        return 'Mines', 'Izchak'
    return 'unresolved', 'no dumplog, no Izchak cue'


def visit_cues(o):
    """cues of the offering's visit (same piece, visit index) and of any visit at the same game and Dlvl"""
    g = G(o)
    own = [v for v in vis_by_game[g] if v['file'] == o['file'] and v['vi'] == o['vi']]
    same = [v for v in vis_by_game[g] if v['d'] == o['d'] and str(v['loc']) == str(o['loc'])]
    return own, same


def altar_features(o):
    own, same = visit_cues(o)
    temple = set(); looks_here = []
    for v in own + [x for x in same if x not in own]:
        for tt, k in v['temple']:
            temple.add(k)
        for l in v['looks']:
            if o['pos'] and tuple(l[1]) == tuple(o['pos']):
                looks_here.append((l[2], l[3], l[4]))
    return temple, looks_here


# ---------------------------------------------------------------- per-offering annotation
for o in offers:
    o['pos'] = tuple(o['pos']) if o['pos'] else None
    b, why = branch_of(o)
    o['branch'] = b; o['branch_why'] = why
    temple, lk = altar_features(o)
    o['temple_cues'] = sorted(temple)
    o['look'] = lk[0] if lk else None
    ha = hero_align(o)
    o['hero_align'] = ha
    ev = None
    r = o['res']
    if 'conflict' in r: ev = 'cross'
    elif any(k in r for k in ('hopeful', 'reconcile', 'clover', 'gift', 'absolved', 'mollified', 'inadequate')): ev = 'co'
    elif o['look']:
        a = o['look'][1]
        ev = 'unaligned' if a == 'unaligned' else ('co' if a == ha else 'cross')
    elif 'peace' in temple and 'forbidding' not in temple: ev = 'co'
    elif 'forbidding' in temple and 'peace' not in temple: ev = 'cross?'
    o['align_ev'] = ev or 'unknown'
    o['is_temple'] = bool(temple & TEMPLE_KINDS)
    d = o['d'] if o['d'] is not None else (int(o['loc']) if re.fullmatch(r'\d+', str(o['loc'])) else None)
    o['dd'] = d
    # class
    if o['branch'] == 'Mines':
        o['cls'] = 'Minetown temple' if o['is_temple'] or o['branch_why'] != 'x' else 'Mines altar'
        if not o['is_temple'] and o['align_ev'] in ('unaligned',):
            o['cls'] = 'Mines altar'
    elif o['branch'] == 'Main':
        o['cls'] = 'Main temple' if o['is_temple'] else 'Main altar'
    elif o['branch'] == 'Gehennom':
        o['cls'] = 'Gehennom temple/altar'
    elif o['branch'] in ('Quest', 'Fort Ludios', 'Endgame'):
        o['cls'] = o['branch']
    else:
        o['cls'] = o['branch']   # ambiguous / unresolved

# ---------------------------------------------------------------- altar table
altars = collections.defaultdict(list)
for o in offers:
    altars[(o['game'], o['start'], o['cls'], o['dd'], o['pos'])].append(o)
# merge altars that differ only by offset of a cell (hero pos jitter): keep exact
table = []
for key, L in altars.items():
    L.sort(key=lambda o: o['t'])
    ts = sorted({o['t'] for o in L})
    first = L[0]
    conv_up = [o['t'] for o in L if 'conv_up' in o['res']]
    ev0 = first['align_ev']
    table.append(dict(game=key[0], start=key[1], cls=key[2], d=key[3], pos=key[4], kind=first['kind'], role=first['role'], n=len(ts),
                      t0=ts[0], t1=ts[-1], span=ts[-1] - ts[0], xl0=first['xl'], first_ev=ev0, converted=bool(conv_up), conv_t=(conv_up[0] if conv_up else None),
                      n_before_conv=sum(1 for o in L if conv_up and o['t'] < conv_up[0]), n_after_conv=sum(1 for o in L if conv_up and o['t'] > conv_up[0]),
                      temple=any(o['is_temple'] for o in L), gifts=sum(1 for o in L if 'gift' in o['res']),
                      branch_why=first['branch_why']))

# observed dwell time at altar levels (sum of visits at (game,d)); used for camp comparison
dwell = collections.defaultdict(int)
for v in visits:
    if v['d'] and v['t0'] is not None and v['t1'] is not None:
        dwell[(v['game'], v['start'], int(v['d']) if str(v['d']).isdigit() else v['d'])] += max(0, v['t1'] - v['t0'])
for a in table:
    a['dwell'] = dwell.get((a['game'], a['start'], a['d']), 0)

# ---------------------------------------------------------------- bootstrap helper (resample accounts)
def acct_boot(items, num, den, B=1500):
    """items: list of (account, value-tuple); return point estimate and 90% interval of sum(num)/sum(den) resampling accounts"""
    by = collections.defaultdict(list)
    for a, v in items: by[a].append(v)
    accts = list(by)
    def est(sel):
        n = sum(num(v) for a in sel for v in by[a]); d = sum(den(v) for a in sel for v in by[a])
        return n / d if d else None
    pt = est(accts)
    bs = []
    for _ in range(B):
        e = est([random.choice(accts) for _ in accts])
        if e is not None: bs.append(e)
    bs.sort()
    return pt, (bs[int(.05 * len(bs))], bs[int(.95 * len(bs))]) if len(bs) > 20 else (None, None), len(accts)


def med(x): return st.median(x) if x else None


S = {}
# ---------------------------------------------------------------- A: resolution rates
for k in ('ascended', 'near'):
    O = [o for o in offers if o['kind'] == k]
    S[f'A_resolution_{k}'] = dict(offers=len(O), games=len({G(o) for o in O}),
                                  branch=dict(collections.Counter(o['branch'] for o in O)),
                                  branch_why=dict(collections.Counter(o['branch_why'] for o in O)),
                                  align_ev=dict(collections.Counter(o['align_ev'] for o in O)),
                                  cls=dict(collections.Counter(o['cls'] for o in O)),
                                  with_dumplog=sum(1 for o in O if G(o) in OV))

# ---------------------------------------------------------------- B: per-altar table
def altar_summary(k, thr):
    T = [a for a in table if a['kind'] == k and a['n'] >= thr]
    c = collections.Counter(a['cls'] for a in T)
    return dict(altars=len(T), games=len({(a['game'], a['start']) for a in T}), cls=dict(c))
for k in ('ascended', 'near'):
    for thr in (4, 7, 10):
        S[f'B_altars_ge{thr}_{k}'] = altar_summary(k, thr)
# per class detail for >=4
for k in ('ascended', 'near'):
    det = {}
    for cl in sorted({a['cls'] for a in table}):
        T = [a for a in table if a['kind'] == k and a['n'] >= 4 and a['cls'] == cl]
        if not T: continue
        det[cl] = dict(n=len(T), games=len({(a['game'], a['start']) for a in T}), median_offers=med([a['n'] for a in T]), max_offers=max(a['n'] for a in T),
                       median_span=med([a['span'] for a in T]), median_t0=med([a['t0'] for a in T]), median_xl0=med([a['xl0'] for a in T if a['xl0']]),
                       dlvl=sorted(collections.Counter(a['d'] for a in T).items(), key=lambda z: (z[0] is None, z[0])),
                       first_ev=dict(collections.Counter(a['first_ev'] for a in T)),
                       converted_first=sum(1 for a in T if a['converted'] and a['n_before_conv'] < a['n']),
                       median_dwell=med([a['dwell'] for a in T if a['dwell']]), temple=sum(1 for a in T if a['temple']))
    S[f'B_class_detail_ge4_{k}'] = det
# games with >=4 at one altar
for k in ('ascended', 'near'):
    gs = {(o['game'], o['start']) for o in offers if o['kind'] == k}
    g4 = {(a['game'], a['start']) for a in table if a['kind'] == k and a['n'] >= 4}
    g10 = {(a['game'], a['start']) for a in table if a['kind'] == k and a['n'] >= 10}
    S[f'B_games_{k}'] = dict(games_with_offering=len(gs), games_ge4_one_altar=len(g4), games_ge10=len(g10))
# denominators: games observed at an altar-bearing level of each class
def vis_class(v):
    g = (v['game'], v['start'])
    d = v['d']
    if d is None: return None
    loc = v['loc']
    pseudo = dict(game=v['game'], start=v['start'], loc=loc, d=d)
    b, why = branch_of(pseudo)
    return b
seen_altar = {'ascended': collections.defaultdict(set), 'near': collections.defaultdict(set)}
for v in visits:
    if v['nrec'] < 5: continue
    has = v['looks'] or any(kk in TEMPLE_KINDS for _, kk in v['temple']) or any('Izchak' in s for _, s in v['shops'])
    if not has: continue
    b = vis_class(v)
    g = (v['game'], v['start'])
    if b in ('Mines', 'Main', 'Gehennom'):
        seen_altar[v['kind']][b].add(g)
    elif b: seen_altar[v['kind']][b].add(g)
for k in ('ascended', 'near'):
    for b in ('Mines', 'Main'):
        gs = seen_altar[k][b]
        cl = ('Minetown temple', 'Mines altar') if b == 'Mines' else ('Main temple', 'Main altar')
        g4 = {(a['game'], a['start']) for a in table if a['kind'] == k and a['n'] >= 4 and a['cls'] in cl}
        S[f'B_denominator_{k}_{b}'] = dict(games_seen_altar_or_temple=len(gs), games_ge4_there=len(g4 & gs), games_ge4_total=len(g4))

# ---------------------------------------------------------------- C: conversion
conv = [o for o in offers if 'conflict' in o['res']]
hero_conv = [o for o in offers if 'strong_feeling' in o['res'] or 'allegiance' in o['res']]
rej = [o for o in offers if 'rejected' in o['res'] or 'suffer' in o['res']]
attempts = []
for o in conv:
    succ = 'conv_up' in o['res']; fail = 'conv_down' in o['res']
    res = 'success' if succ else 'failure' if fail else 'unclear'
    # later offerings at the same altar
    key = (o['game'], o['start'], o['cls'], o['dd'], o['pos'])
    later = [z for z in altars[key] if z['t'] > o['t']]
    attempts.append(dict(game=o['game'], start=o['start'], kind=o['kind'], role=o['role'], align0=o['align0'], t=o['t'], d=o['dd'], cls=o['cls'], branch=o['branch'],
                         xl=o['xl'], hp=o['hp'], mhp=o['mhp'], res=res, corpse=o['corpse'], kill_lag=o['kill_lag'], temple=o['is_temple'] or bool(set(o['temple_cues']) & TEMPLE_KINDS),
                         glows=o['res'].get('glows'), priest_hit=o['priest_hit'], later_offers=len(later), later_gifts=sum(1 for z in later if 'gift' in z['res']),
                         altar_god=(o['res']['conflict'][1] if isinstance(o['res'].get('conflict'), list) and len(o['res']['conflict']) > 1 else None)))
# dedupe attempts (same game/turn)
seenk = set(); A2 = []
for a in sorted(attempts, key=lambda a: (a['game'], a['start'], a['t'])):
    key = (a['game'], a['start'], a['t'])
    if key in seenk: continue
    seenk.add(key); A2.append(a)
attempts = A2
for k in ('ascended', 'near'):
    A = [a for a in attempts if a['kind'] == k]
    gs = collections.defaultdict(list)
    for a in A: gs[(a['game'], a['start'])].append(a)
    S[f'C_attempts_{k}'] = dict(attempts=len(A), games=len(gs), success=sum(1 for a in A if a['res'] == 'success'), failure=sum(1 for a in A if a['res'] == 'failure'),
                                unclear=sum(1 for a in A if a['res'] == 'unclear'), games_with_success=sum(1 for g, L in gs.items() if any(a['res'] == 'success' for a in L)),
                                attempts_per_game_median=med([len(L) for L in gs.values()]), attempts_per_game_max=max([len(L) for L in gs.values()]) if gs else 0,
                                median_xl=med([a['xl'] for a in A if a['xl']]), median_turn=med([a['t'] for a in A]), median_dlvl=med([a['d'] for a in A if a['d']]),
                                median_hp_share=med([a['hp'] / a['mhp'] for a in A if a['hp'] and a['mhp']]),
                                by_cls=dict(collections.Counter((a['cls'], a['res']) .__str__() for a in A)),
                                temple=sum(1 for a in A if a['temple']), temple_success=sum(1 for a in A if a['temple'] and a['res'] == 'success'),
                                unattended=sum(1 for a in A if not a['temple']), unattended_success=sum(1 for a in A if not a['temple'] and a['res'] == 'success'),
                                priest_hostile_after_success=sum(1 for a in A if a['res'] == 'success' and a['priest_hit'] is not None),
                                success_then_ge4_more=sum(1 for a in A if a['res'] == 'success' and a['later_offers'] >= 4),
                                success_then_none=sum(1 for a in A if a['res'] == 'success' and a['later_offers'] == 0),
                                corpse_top=collections.Counter((a['corpse'] or '?') for a in A).most_common(8),
                                kill_lag_le60=sum(1 for a in A if a['kill_lag'] is not None),
                                by_role=dict(collections.Counter(a['role'] for a in A).most_common(14)))
    # success rate vs expected (rn2(8+XL) > 5)
    exp = []
    for a in A:
        if a['xl'] and a['res'] in ('success', 'failure'):
            u = a['xl']; exp.append(max(0, (u + 8 - 6)) / (u + 8))
    S[f'C_success_vs_expected_{k}'] = dict(n=len(exp), observed=sum(1 for a in A if a['res'] == 'success') / max(1, sum(1 for a in A if a['res'] in ('success', 'failure'))),
                                           expected_by_xl=(sum(exp) / len(exp) if exp else None))
# hero-alignment conversions (the hero changes, not the altar)
S['C_hero_conversion'] = dict(events=len({(o['game'], o['start'], o['t']) for o in hero_conv}), games=len({G(o) for o in hero_conv}),
                              examples=[(o['game'], o['kind'], o['t'], o['dd'], sorted(o['res'])) for o in hero_conv[:6]],
                              rejected_events=len({(o['game'], o['start'], o['t']) for o in rej}), rejected_games=len({G(o) for o in rej}))

# denominator: games observed with a cross-aligned altar visit
cross_seen = collections.defaultdict(set)
for v in visits:
    if v['nrec'] < 3: continue
    g = (v['game'], v['start']); ha = ALIGN.get(v['align0'], v['align0'])
    for t, pos, god, al, hi in v['looks']:
        if al != ha and al != 'unaligned':
            cross_seen['look'].add(g)
        if al == 'unaligned': cross_seen['unaligned'].add(g)
    if any(kk == 'forbidding' for _, kk in v['temple']): cross_seen['forbidding'].add(g)
for a in attempts: cross_seen['attempt'].add((a['game'], a['start']))
kinds = {}
for o in offers: kinds[G(o)] = (o['kind'], o['game'], o['role'], o['align0'])
for v in visits: kinds.setdefault((v['game'], v['start']), (v['kind'], v['game'], v['role'], v['align0']))
dens = {}
for k in ('ascended', 'near'):
    allg = {g for g, z in kinds.items() if z[0] == k}
    cs = {g for g in (cross_seen['look'] | cross_seen['forbidding'] | cross_seen['attempt']) if kinds.get(g, [None])[0] == k}
    at = {(a['game'], a['start']) for a in attempts if a['kind'] == k}
    su = {(a['game'], a['start']) for a in attempts if a['kind'] == k and a['res'] == 'success'}
    items = [(kinds[g][1], (1 if g in at else 0, 1 if g in su else 0)) for g in cs]
    p_at = acct_boot(items, lambda v: v[0], lambda v: 1)
    p_su = acct_boot(items, lambda v: v[1], lambda v: 1)
    dens[k] = dict(games_all_pieces=len(allg), games_cross_aligned_altar_seen=len(cs), games_attempt=len(at & cs), games_success=len(su & cs),
                   share_attempt=p_at[0], share_attempt_90=p_at[1], share_success=p_su[0], share_success_90=p_su[1], accounts=p_at[2],
                   by_signal={s: len({g for g in cross_seen[s] if kinds.get(g, [None])[0] == k}) for s in ('look', 'forbidding', 'attempt')})
    # attempt success rate with account resample
    A = [a for a in attempts if a['kind'] == k and a['res'] in ('success', 'failure')]
    ps = acct_boot([(a['game'], a['res'] == 'success') for a in A], lambda v: 1 if v else 0, lambda v: 1)
    dens[k]['attempt_success_rate'] = ps[0]; dens[k]['attempt_success_rate_90'] = ps[1]; dens[k]['attempt_success_n'] = len(A)
    # per role
    role = collections.defaultdict(lambda: [0, 0, 0])
    for g in cs:
        z = kinds[g]; role[z[2]][0] += 1
        if g in at: role[z[2]][1] += 1
        if g in su: role[z[2]][2] += 1
    dens[k]['by_role'] = {r: v for r, v in sorted(role.items(), key=lambda z: -z[1][0])}
    al = collections.defaultdict(lambda: [0, 0, 0])
    for g in cs:
        z = kinds[g]; al[z[3]][0] += 1
        if g in at: al[z[3]][1] += 1
        if g in su: al[z[3]][2] += 1
    dens[k]['by_align'] = dict(al)
S['C_denominators'] = dens

# branch of attempts / minetown conversions
S['C_by_class_all'] = dict(collections.Counter((a['cls'], a['res']) .__str__() for a in attempts))

json.dump(dict(summary=S, altars=table, attempts=attempts), open(OUT, 'w'), default=str)
print('ok', len(table), 'altars', len(attempts), 'attempts')
