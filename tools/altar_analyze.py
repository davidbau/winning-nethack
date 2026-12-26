#!/usr/bin/env python3
"""Analyze sacrifice events. usage: altar_analyze.py EVDIR DUMPLOGS OUT_JSON OUT_MD"""
import os, sys, json, re, collections, random, statistics as st
EV, DL, OUTJ, OUTM = sys.argv[1:5]
random.seed(5)
E = [json.loads(l) for l in open(EV + '/events.jsonl')]
P = [json.loads(l) for l in open(EV + '/pieces.jsonl')]
def gk(e): return (e['game'], e['start'])
# dedupe
seen = set(); O = []
for e in sorted((e for e in E if e['ev'] == 'offer'), key=lambda e: (gk(e), e['t'])):
    k = (gk(e), e['t'])
    if k in seen: continue
    seen.add(k); O.append(e)
A = [e for e in E if e['ev'] == 'attempt']
seen = set(); PC = []
for p in P:
    if p['first_T'] is None or p['last_T'] is None: continue
    k = (gk(p), p['first_T'], p['last_T'])
    if k in seen: continue
    seen.add(k); PC.append(p)
games = {}
for p in PC:
    g = games.setdefault(gk(p), dict(kind=p['kind'], name=p['game'], role=p['role'], align0=p['align0'], turns=p['turns'], pieces=[]))
    g['pieces'].append((p['first_T'], p['last_T']))
for g in games.values(): g['pieces'].sort()
# coverage from start
def cover_start(g):
    ps = g['pieces']
    if not ps or ps[0][0] > 300: return None
    end = ps[0][1]
    for a, b in ps[1:]:
        if a <= end + 40: end = max(end, b)
    return end
for g in games.values(): g['cov_end'] = cover_start(g)
# dumplog parse
def parse_dump(name, start):
    f = os.path.join(DL, f'{name}.{start}.txt')
    if not os.path.exists(f): return None
    t = open(f, errors='replace').read()
    gifts = [(int(m.group(1)), m.group(2), m.group(3)) for m in re.finditer(r'^\s*(\d+): was bestowed with (.+?) by (.+?)\s*$', t, re.M)]
    ov = {}; br = None; lv = None
    i = t.find('The Dungeons of Doom:')
    sec = t[i - 1:] if i >= 0 else ''
    j = sec.find('\n\n')
    for line in (sec[:j if j > 0 else len(sec)]).splitlines():
        m = re.match(r'^ ([A-Z][A-Za-z\' ]+?):(?: levels? \d+(?: to \d+)?)?\s*$', line)
        if m and not line.strip().startswith('Level'): br = m.group(1); ov.setdefault(br, {}); lv = None; continue
        m = re.match(r'^\s+Level (\d+):', line)
        if m and br: lv = int(m.group(1)); ov[br].setdefault(lv, []); continue
        if lv is not None and br and line.strip(): ov[br][lv].append(line.strip())
    return dict(gifts=gifts, ov=ov)
dump = {}
for k in games:
    dump[k] = parse_dump(*k)
def branch_of(e):
    loc = str(e['loc'])
    if not loc.isdigit(): return loc.split()[0] if loc else '?'
    d = int(loc); D = dump.get(gk(e))
    if not D or not D['ov']: return 'unknown'
    c = [b for b, lv in D['ov'].items() if d in lv and any('altar' in x for x in lv[d])]
    if len(c) == 1: return c[0].replace('The ', '')
    if len(c) > 1: return 'ambiguous'
    return 'no-overview-altar'
for e in O: e['branch'] = branch_of(e); e['akey'] = (e['branch'] if e['branch'] not in ('ambiguous', 'unknown', 'no-overview-altar') else '?', str(e['loc']))
def boot(vals_by_acct, stat, n=2000):
    accts = list(vals_by_acct)
    if len(accts) < 2: return None
    out = []
    for _ in range(n):
        s = [v for a in random.choices(accts, k=len(accts)) for v in vals_by_acct[a]]
        if s: out.append(stat(s))
    out.sort()
    return (round(out[int(.05 * len(out))], 2), round(out[int(.95 * len(out))], 2)) if out else None
def by_acct(rows, f):
    d = collections.defaultdict(list)
    for r in rows: d[r[0]].append(f(r))
    return d
R = {}
kinds = ('ascended', 'near')
# --- A overall
R['overall'] = {}
for k in kinds:
    og = collections.defaultdict(list)
    for e in O:
        if e['kind'] == k: og[gk(e)].append(e)
    ng = sum(1 for g in games.values() if g['kind'] == k)
    cnt = sorted(len(v) for v in og.values())
    R['overall'][k] = dict(games=ng, games_with_offer=len(og), accounts_with=len({g[0] for g in og}), offers=sum(cnt),
                           per_game_median=st.median(cnt) if cnt else None, per_game_max=max(cnt) if cnt else None,
                           per_game_quartiles=[cnt[len(cnt) // 4], cnt[len(cnt) // 2], cnt[3 * len(cnt) // 4]] if cnt else None)
# --- B first offering (start-covered games)
def km(times, cens):
    """times: list of (t, observed bool); Kaplan-Meier survival of 'no offering yet'"""
    data = sorted(times); n = len(data); s = 1.0; curve = []; at_risk = n
    i = 0
    while i < n:
        t = data[i][0]; d = c = 0
        while i < n and data[i][0] == t:
            if data[i][1]: d += 1
            else: c += 1
            i += 1
        if d: s *= (1 - d / at_risk); curve.append((t, s))
        at_risk -= d + c
    return curve
def km_at(curve, T):
    s = 1.0
    for t, v in curve:
        if t <= T: s = v
        else: break
    return 1 - s
R['first'] = {}
for k in kinds:
    rows = []
    first_by_game = {}
    for e in O:
        if e['kind'] == k:
            g = gk(e)
            if g not in first_by_game or e['t'] < first_by_game[g]['t']: first_by_game[g] = e
    for g, gi in games.items():
        if gi['kind'] != k or gi['cov_end'] is None: continue
        fe = first_by_game.get(g)
        if fe and fe['t'] <= gi['cov_end']: rows.append((g, fe['t'], True, fe))
        else: rows.append((g, gi['cov_end'], False, None))
    curve = km([(r[1], r[2]) for r in rows], None)
    obs = [r for r in rows if r[2]]
    acct = collections.defaultdict(list)
    for r in obs: acct[r[0][0]].append(r)
    dl = [r[3]['d'] for r in obs if isinstance(r[3]['d'], int)]
    def km_med(curve):
        for t, v in curve:
            if v <= 0.5: return t
        return None
    long_rows = [r for r in rows if games[r[0]]['cov_end'] >= 10000]
    lo = [r for r in long_rows if r[2] and r[1] <= 10000]
    ldl = [r[3]['d'] for r in lo if isinstance(r[3]['d'], int)]
    R['first_long'] = R.get('first_long', {}); R['first_long'][k] = dict(games_with_10k_start_coverage=len(long_rows), accounts=len({r[0][0] for r in long_rows}),
        offered_by_10k=len(lo), share=round(len(lo) / len(long_rows), 3) if long_rows else None, dlvl_mean=round(st.mean(ldl), 2) if ldl else None,
        dlvl_median=st.median(ldl) if ldl else None, dlvl_dist=dict(sorted(collections.Counter(ldl).items())),
        turn_median=st.median(r[1] for r in lo) if lo else None, xl_median=st.median(r[3]['xl'] for r in lo if r[3]['xl']) if lo else None,
        dlvl_ci=boot({a: [r[3]['d'] for r in lo if r[0][0] == a and isinstance(r[3]['d'], int)] for a in {r[0][0] for r in lo}}, st.median))
    R['first'][k] = dict(km_median_turn=km_med(curve), start_covered_games=len(rows), accounts=len({r[0][0] for r in rows}), observed=len(obs),
                         km_by={str(T): round(km_at(curve, T), 3) for T in (2000, 5000, 10000, 20000, 30000, 50000)},
                         turn_median_obs=st.median(r[1] for r in obs) if obs else None,
                         dlvl_mean_obs=round(st.mean(dl), 2) if dl else None, dlvl_median_obs=st.median(dl) if dl else None,
                         dlvl_ci=boot({a: [r[3]['d'] for r in rs if isinstance(r[3]['d'], int)] for a, rs in acct.items()}, st.median),
                         dlvl_dist=dict(sorted(collections.Counter(dl).items())),
                         xl_median=st.median(r[3]['xl'] for r in obs if r[3]['xl']) if obs else None,
                         branch=dict(collections.Counter(r[3]['branch'] for r in obs).most_common()),
                         corpse=dict(collections.Counter(re.sub(r'^(an?|the) |uncursed ', '', (r[3]['corpse'] or '?'))[:22] for r in obs).most_common(6)),
                         median_cov_end=st.median(r[1] for r in rows if not r[2]) if any(not r[2] for r in rows) else None)
    # all games lower bound
    allfirst = list(first_by_game.values())
    dl2 = [e['d'] for e in allfirst if isinstance(e['d'], int)]
    R['first'][k]['all_games_first_seen'] = dict(n=len(allfirst), turn_median=st.median(e['t'] for e in allfirst),
                                                  dlvl_mean=round(st.mean(dl2), 2), dlvl_median=st.median(dl2),
                                                  dlvl_dist=dict(sorted(collections.Counter(dl2).items())),
                                                  xl_median=st.median(e['xl'] for e in allfirst if e['xl']))
# --- C streaks
streaks = []
byg = collections.defaultdict(list)
for e in O: byg[gk(e)].append(e)
for g, es in byg.items():
    es.sort(key=lambda e: e['t']); cur = [es[0]]
    for e in es[1:]:
        if e['akey'] == cur[-1]['akey'] and e['t'] - cur[-1]['t'] < 200: cur.append(e)
        else: streaks.append(cur); cur = [e]
    streaks.append(cur)
R['streaks'] = {}
for k in kinds:
    S = [s for s in streaks if s[0]['kind'] == k]
    L = sorted(len(s) for s in S)
    ng = len({gk(s[0]) for s in S})
    dur = [s[-1]['t'] - s[0]['t'] for s in S if len(s) > 1]
    allo = [e for s in S for e in s]
    kl = [e['kill_lag'] for e in allo if e['kill_lag'] is not None]
    klall = [e['kill_lag'] for e in allo]
    R['streaks'][k] = dict(streaks=len(S), games=ng, len_median=st.median(L), len_mean=round(st.mean(L), 2), len_max=max(L),
                           len_dist={str(n): sum(1 for x in L if x == n) for n in range(1, 11)} | {'11+': sum(1 for x in L if x >= 11)},
                           share_ge4=round(sum(1 for x in L if x >= 4) / len(L), 3), share_ge10=round(sum(1 for x in L if x >= 10) / len(L), 3),
                           streaks_per_game=round(len(S) / ng, 2), dur_median=st.median(dur) if dur else None, dur_max=max(dur) if dur else None,
                           corpses=dict(collections.Counter(re.sub(r'^(an?|the) |uncursed |blessed |cursed ', '', (e['corpse'] or '?'))[:22] for e in allo).most_common(10)),
                           kill_within_5=round(sum(1 for x in kl if x <= 5) / len(allo), 3), kill_6_to_60=round(sum(1 for x in kl if 5 < x <= 60) / len(allo), 3), no_recent_kill=round(sum(1 for x in klall if x is None) / len(allo), 3),
                           results=dict(collections.Counter(r for e in allo for r in e['res']).most_common()),
                           longest=[(s[0]['game'], len(s), s[0]['d'], s[0]['t'], s[-1]['t']) for s in sorted(S, key=lambda s: -len(s))[:6]])
# --- D thresholds: first altar with >= N cumulative offerings
R['thresholds'] = {}
for k in kinds:
    ng_off = len({g for g in byg if games[g]['kind'] == k})
    for N in (4, 7, 10):
        rows = []
        for g, es in byg.items():
            if games[g]['kind'] != k: continue
            cnt = collections.Counter(); hit = None
            for e in es:
                key = e['akey']; cnt[key] += 1
                if cnt[key] == N: hit = e; break
            if hit: rows.append(hit)
        dl = [e['d'] for e in rows if isinstance(e['d'], int)]
        accts = collections.defaultdict(list)
        for e in rows:
            if isinstance(e['d'], int): accts[e['game']].append(e['d'])
        R['thresholds'].setdefault(k, {})[str(N)] = dict(games=len(rows), of_offering_games=ng_off, share=round(len(rows) / ng_off, 3),
                                                         dlvl_median=st.median(dl) if dl else None, dlvl_mean=round(st.mean(dl), 2) if dl else None,
                                                         dlvl_ci=boot(accts, st.median), turn_median=st.median(e['t'] for e in rows) if rows else None,
                                                         xl_median=st.median(e['xl'] for e in rows if e['xl']) if rows else None,
                                                         dlvl_dist=dict(sorted(collections.Counter(dl).items())),
                                                         branch=dict(collections.Counter(e['branch'] for e in rows).most_common(5)))
# --- E gifts and luck
R['gifts'] = {}
for k in kinds:
    gl = []
    for g, D in dump.items():
        if games[g]['kind'] != k or not D: continue
        gl.append((g, D['gifts']))
    n_with = sum(1 for g, x in gl if x)
    firsts = [x[0][0] for g, x in gl if x]
    R['gifts'][k] = dict(dumplog_games=len(gl), games_with_gift=n_with, share=round(n_with / len(gl), 3),
                         gifts_total=sum(len(x) for g, x in gl), gifts_per_game_mean=round(sum(len(x) for g, x in gl) / len(gl), 2),
                         first_gift_turn_median=st.median(firsts) if firsts else None,
                         first_gift_quartiles=[sorted(firsts)[len(firsts) // 4], sorted(firsts)[len(firsts) // 2], sorted(firsts)[3 * len(firsts) // 4]] if firsts else None,
                         gift_counts=dict(sorted(collections.Counter(len(x) for g, x in gl).items())),
                         artifacts=dict(collections.Counter(a for g, x in gl for _, a, _ in x).most_common(8)))
    og = [e for e in O if e['kind'] == k]
    R['gifts'][k]['observed_offer_results'] = dict(collections.Counter(r for e in og for r in e['res']).most_common())
    R['gifts'][k]['games_hopeful'] = len({gk(e) for e in og if 'hopeful' in e['res']})
    R['gifts'][k]['games_reconcile'] = len({gk(e) for e in og if 'reconcile' in e['res']})
    R['gifts'][k]['games_gift_seen'] = len({gk(e) for e in og if 'gift' in e['res']})
    R['gifts'][k]['games_conversion_up'] = len({gk(e) for e in og if 'conv_up' in e['res']})
    # attempts on cross-aligned altars (not consumed): conflict / conv_up / conv_down / rejected
    at = [e for e in A if e['kind'] == k]
    R['gifts'][k]['attempt_results'] = dict(collections.Counter(r for e in at for r in e['res']).most_common())
    R['gifts'][k]['amulet_offers'] = sum(1 for e in at if e.get('amulet'))
# --- F where
R['where'] = {}
def dband(d):
    if not isinstance(d, int): return 'special'
    return '1-4' if d <= 4 else '5-9' if d <= 9 else '10-14' if d <= 14 else '15-19' if d <= 19 else '20-24' if d <= 24 else '25+'
for k in kinds:
    og = [e for e in O if e['kind'] == k]
    R['where'][k] = dict(by_dlvl_band=dict(sorted(collections.Counter(dband(e['d']) for e in og).items())),
                         by_dlvl=dict(sorted(collections.Counter(e['d'] for e in og if isinstance(e['d'], int)).items())),
                         by_branch=dict(collections.Counter(e['branch'] for e in og).most_common(8)),
                         by_turn={b: sum(1 for e in og if lo <= e['t'] < hi) for b, (lo, hi) in {'<5k': (0, 5000), '5-15k': (5000, 15000), '15-30k': (15000, 30000), '30-50k': (30000, 50000), '50k+': (50000, 10 ** 9)}.items()},
                         games_with_20_at_one_altar=len({g for g, es in byg.items() if games[g]['kind'] == k and max(collections.Counter(e['akey'] for e in es).values()) >= 20}),
                         top_altars=[(g[0], key, c) for g, es in byg.items() if games[g]['kind'] == k for key, c in collections.Counter(e['akey'] for e in es).items() if c >= 25][:12])
json.dump(R, open(OUTJ, 'w'), indent=1, default=str)
print(json.dumps(R, indent=1, default=str)[:12000])
