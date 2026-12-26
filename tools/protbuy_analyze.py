#!/usr/bin/env python3
"""Analyse ~/nao/events/protbuy/events.json (from protbuy_scan.py): protection purchases, share who buy,
first-purchase timing (Kaplan-Meier), purchases per buyer, temple visits without a try, stacking with worn
protection (dumplogs).  Writes summary.json and spotcheck.txt next to events.json.  Run on quadro."""
import collections, glob, json, math, os, random, re, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn

D = os.path.expanduser('~/nao/events/protbuy')
DUMP = os.path.expanduser(os.environ.get('DUMPLOGS', '~/nao/dumplogs'))
EV = json.load(open(os.path.join(D, 'events.json')))


def classify(e):
    """purchase class of an 'offer' event: 'confirmed', 'probable', 'nogain' (offer in the protection window,
    'selfless generosity'), 'pious', 'cheapskate', 'thanks', 'regret', 'high' (3S or more, selfless), 'other'."""
    s2, off, tier = e['s2'], e['offer'], e['tier']
    inwin = off is not None and s2 <= off < 1.5 * s2
    if tier == 'protection': return 'confirmed'
    if tier is None:
        return 'probable' if inwin else 'unknown'
    if tier == 'selfless':
        if inwin: return 'nogain'
        return 'high' if off is not None and off >= 1.5 * s2 else 'selfless_other'
    return tier


# ---- games ---------------------------------------------------------------------------------------------
G = {}
for pid, v in EV.items():
    key = tuple(v['game'])
    g = G.setdefault(key, dict(group=v['group'], role=v['role'], game_turns=v['game_turns'], pieces=[], death=v['death'], ev=[]))
    g['pieces'].append((v['first_T'], v['last_T'], v['layout']))
    for e in v['ev']:
        g['ev'].append(e)
for key, g in G.items():
    g['pieces'].sort()
    seen = set(); evs = []
    for e in sorted(g['ev'], key=lambda e: (e['t'], e['k'])):
        sig = (e['t'], e['k'], e.get('s2'), e.get('offer'), e.get('what'))
        if sig in seen: continue
        seen.add(sig); evs.append(e)
    g['ev'] = evs
    for e in evs:
        if e['k'] == 'offer': e['cls'] = classify(e)
    obs = 0; last = None
    for a, b, _ in g['pieces']:
        lo = max(a, last) if last is not None else a
        if b > lo: obs += b - lo
        last = b if last is None else max(last, b)
    g['observed'] = obs
    gt = g['game_turns'] or max(b for _, b, _ in g['pieces'])
    g['cov'] = min(1.0, obs / gt) if gt else 0
    # chain from the start: pieces linked while the next starts within 500 turns of the covered end
    g['fromstart'] = g['pieces'][0][0] <= 300
    chain_end = None
    if g['fromstart']:
        chain_end = g['pieces'][0][1]
        for a, b, _ in g['pieces'][1:]:
            if a <= chain_end + 500: chain_end = max(chain_end, b)
            else: break
    g['chain_end'] = chain_end
    g['complete'] = bool(chain_end is not None and gt and chain_end >= 0.97 * gt)
    g['gt'] = gt
    g['buys'] = [e for e in evs if e['k'] == 'offer' and e['cls'] in ('confirmed', 'probable')]
    g['buys_conf'] = [e for e in evs if e['k'] == 'offer' and e['cls'] == 'confirmed']

S = {}
LOGS = {'ascended': 'ascenders', 'near': 'near-ascenders'}


def stat_share(rows, pred):
    n = len(rows); k = sum(1 for g in rows if pred(g))
    return k, n


def boot_share(items, B=2000, seed=20261226, alpha=0.10):
    """items: [(account, 0/1)]; account-resampled interval of the mean."""
    by = collections.defaultdict(list)
    for a, x in items: by[a].append(x)
    accs = list(by); rnd = random.Random(seed); out = []
    for _ in range(B):
        xs = []
        for _ in accs: xs += by[rnd.choice(accs)]
        out.append(sum(xs) / len(xs))
    out.sort()
    return out[int(alpha / 2 * B)], out[int((1 - alpha / 2) * B) - 1]


def km(games, key_buy='buys'):
    """Kaplan-Meier of the first purchase over games recorded from the start (observed along the chain).
    Returns list of (t, S(t)), n.  Games whose chain covers the whole game and never bought are censored at the game end."""
    obs = []
    for g in games:
        b = [e['t'] for e in g[key_buy] if g['chain_end'] is not None and e['t'] <= g['chain_end']]
        if b: obs.append((min(b), 1))
        else: obs.append((g['gt'] if g['complete'] else g['chain_end'], 0))
    obs.sort()
    n = len(obs); S_ = 1.0; curve = [(0, 1.0)]; atrisk = n
    i = 0
    while i < n:
        t = obs[i][0]; d = c = 0
        while i < n and obs[i][0] == t:
            d += obs[i][1]; c += 1 - obs[i][1]; i += 1
        if d: S_ *= 1 - d / atrisk
        curve.append((t, S_))
        atrisk -= d + c
    return curve, n


def at(curve, t):
    v = 1.0
    for x, s in curve:
        if x <= t: v = s
        else: break
    return v


def quantile(curve, q):
    for x, s in curve:
        if s <= q: return x
    return None


def km_boot(games, ts=(5000, 10000, 20000, 40000), B=1000, seed=20261226):
    by = collections.defaultdict(list)
    for g in games: by[g['acc']].append(g)
    accs = list(by); rnd = random.Random(seed)
    res = {t: [] for t in ts}; med = []; q1 = []; q3 = []; plat = []
    for _ in range(B):
        gs = []
        for _ in accs: gs += by[rnd.choice(accs)]
        c, _ = km(gs)
        for t in ts: res[t].append(1 - at(c, t))
        for lst, qq in ((q1, .75), (med, .5), (q3, .25)):
            v = quantile(c, qq); lst.append(v if v is not None else float('inf'))
    ci = lambda xs: (sorted(xs)[int(.05 * len(xs))], sorted(xs)[int(.95 * len(xs)) - 1])
    return {t: ci(res[t]) for t in ts}, ci(med), ci(q1), ci(q3)


for key, g in G.items(): g['acc'] = key[0]

for grp in ('ascended', 'near'):
    gs = [g for g in G.values() if g['group'] == grp]
    r = {}
    r['games_recorded'] = len(gs)
    # offers
    offers = [e for g in gs for e in g['ev'] if e['k'] == 'offer']
    r['offers'] = len(offers)
    r['classes'] = dict(collections.Counter(e['cls'] for e in offers))
    r['games_with_offer'] = sum(1 for g in gs if any(e['k'] == 'offer' for e in g['ev']))
    r['games_with_ask'] = sum(1 for g in gs if any(e['k'] in ('ask', 'offer') for e in g['ev']))
    r['games_with_temple_event'] = sum(1 for g in gs if any(e['k'] in ('enter', 'mood', 'ask', 'offer') for e in g['ev']))
    # share who buy
    def share(rows, pred):
        k, n = stat_share(rows, pred)
        lo, hi = boot_share([(g['acc'], 1 if pred(g) else 0) for g in rows]) if n else (0, 0)
        return dict(k=k, n=n, share=round(k / n, 4) if n else None, lo=round(lo, 4), hi=round(hi, 4))
    r['buy_any_lowerbound'] = share(gs, lambda g: bool(g['buys']))
    r['buy_confirmed_lowerbound'] = share(gs, lambda g: bool(g['buys_conf']))
    for f in (.3, .5, .8, .95):
        r[f'buy_any_cov{int(f*100)}'] = share([g for g in gs if g['cov'] >= f], lambda g: bool(g['buys']))
    r['buy_any_among_temple_seen'] = share([g for g in gs if any(e['k'] in ('enter', 'mood', 'ask', 'offer') for e in g['ev'])], lambda g: bool(g['buys']))
    r['buy_any_complete'] = share([g for g in gs if g['complete']], lambda g: bool(g['buys']))
    fs = [g for g in gs if g['fromstart'] and g['chain_end'] and g['chain_end'] > 500]
    r['fromstart_games'] = len(fs); r['fromstart_complete'] = sum(1 for g in fs if g['complete'])
    c, n = km(fs)
    cis, cim, ciq1, ciq3 = km_boot(fs)
    r['km'] = {str(t): dict(buy_by=round(1 - at(c, t), 4), ci=[round(x, 4) for x in cis[t]]) for t in (5000, 10000, 20000, 40000)}
    r['km']['n'] = n
    r['km']['plateau'] = round(1 - c[-1][1], 4)
    r['km']['median'] = quantile(c, .5); r['km']['q1'] = quantile(c, .75); r['km']['q3'] = quantile(c, .25)
    r['km']['median_ci'] = cim; r['km']['q1_ci'] = ciq1; r['km']['q3_ci'] = ciq3
    r['km']['at_risk_at'] = {str(t): sum(1 for g in fs if (g['chain_end'] or 0) >= t or g['complete'] and g['gt'] >= t) for t in (5000, 10000, 20000, 40000)}
    # first purchases in from-start games
    firsts = []
    for g in fs:
        b = [e for e in g['buys'] if e['t'] <= g['chain_end']]
        if b: firsts.append(min(b, key=lambda e: e['t']))
    def q(xs):
        xs = sorted(x for x in xs if x is not None)
        if not xs: return None
        n = len(xs); return dict(n=n, q1=xs[n // 4], med=statistics.median(xs), q3=xs[(3 * n) // 4])
    r['first_purchase_fromstart_raw'] = dict(turn=q([e['t'] for e in firsts]), dlvl=q([e['d'] for e in firsts]),
                                             xl=q([e['xl'] for e in firsts]), offer=q([e['offer'] for e in firsts]))
    allbuy = [e for g in gs for e in g['buys']]
    r['all_purchases'] = dict(n=len(allbuy), turn=q([e['t'] for e in allbuy]), dlvl=q([e['d'] for e in allbuy]),
                              xl=q([e['xl'] for e in allbuy]), offer=q([e['offer'] for e in allbuy]))
    # purchases per buyer
    per = [len(g['buys']) for g in gs if g['buys']]
    perc = [len(g['buys_conf']) for g in gs if g['buys_conf']]
    r['per_buyer'] = dict(n=len(per), median=statistics.median(per) if per else None, max=max(per) if per else None,
                          mean=round(statistics.mean(per), 2) if per else None,
                          conf_median=statistics.median(perc) if perc else None, conf_max=max(perc) if perc else None)
    # implied points: first grant rn1(3,2)=2..4 (mean 3), later +1 below 9, then 1/ublessed
    def pts(n):
        if n <= 0: return 0.0
        p = 3.0
        for _ in range(n - 1):
            p += 1.0 if p < 9 else 1.0 / p
        return p
    r['implied_points_median_buyer'] = round(pts(int(statistics.median(per))), 1) if per else None
    # temple visits
    visits = []
    for g in gs:
        evs = [e for e in g['ev'] if e['k'] in ('enter', 'mood', 'ask', 'offer')]
        cur = None
        for e in evs:
            if cur and e['d'] == cur['d'] and e['t'] - cur['last'] <= 500:
                cur['evs'].append(e); cur['last'] = e['t']
            else:
                cur = dict(g=g, d=e['d'], first=e['t'], last=e['t'], evs=[e]); visits.append(cur)
    vs = collections.Counter(); vdet = []
    for v in visits:
        offers = [e for e in v['evs'] if e['k'] == 'offer']; asks = [e for e in v['evs'] if e['k'] in ('ask', 'offer')]
        gold = max([e['g'] for e in v['evs'] if e['g'] is not None] or [0]); xl = max([e['xl'] for e in v['evs'] if e['xl'] is not None] or [1])
        mood = [e['what'] for e in v['evs'] if e['k'] == 'mood']
        enter = [e['what'] for e in v['evs'] if e['k'] == 'enter']
        if offers and any(o['cls'] in ('confirmed', 'probable') for o in offers): kind = 'bought'
        elif offers: kind = 'tried_no_gain'
        elif asks: kind = 'chatted_no_offer'
        else:
            kind = 'no_try_poor' if gold < 300 * xl else 'no_try_had_gold'
        vs[kind] += 1
        vdet.append(dict(kind=kind, mood=mood[0] if mood else None, enter=enter[0] if enter else None, gold=gold, xl=xl, t=v['first'], d=v['d']))
    r['visits'] = dict(n=len(visits), kinds=dict(vs))
    r['visits_by_mood'] = {m: dict(collections.Counter(x['kind'] for x in vdet if x['mood'] == m)) for m in ('peace', 'forbidding', 'strange', None)}
    r['visits_gold_median_no_try'] = statistics.median([x['gold'] for x in vdet if x['kind'].startswith('no_try')]) if any(x['kind'].startswith('no_try') for x in vdet) else None
    # temple alignment of offers (latest mood on same level in the 800 turns before)
    al = collections.Counter()
    for g in gs:
        moods = [e for e in g['ev'] if e['k'] == 'mood']
        for e in g['buys']:
            m = [x for x in moods if x['d'] == e['d'] and 0 <= e['t'] - x['t'] <= 800]
            al[m[-1]['what'] if m else 'unknown'] += 1
    r['buy_temple_mood'] = dict(al)
    S[grp] = r
    S[grp]['_fs_games'] = [(g['acc'], g['role']) for g in fs]

# ---- divine protection at the end, from the dumplog ---------------------------------------------------------
# 5.0 insight.c (final attributes): 'You had a <small|moderate|large> defense bonus (+N)' where
#   N = enchantment of worn rings of protection + 2 for a worn amulet of guarding (the code reads the
#       amulet's property, not spe) + u.ublessed (priest protection, when HProtection is intrinsic) + spell protection.
# 'You were protected.' is NOT priest protection: it is magic cancellation level 3 (mc_types: warded, guarded, protected).
# So divine = N - rings - amulet.  Spell protection ends in a few turns and is ignored.
xl = {(r['name'], r['starttime']): r for r in rawn.load_xlog()}
dl = {}
for f in glob.glob(os.path.join(DUMP, '*.txt')):
    b_ = os.path.basename(f)[:-4]
    name, st_ = b_.rsplit('.', 1)
    t = open(f, errors='replace').read()
    carried = t.split('Final Attributes')[0] if 'Final Attributes' in t else t
    attrs = t[t.index('Final Attributes'):] if 'Final Attributes' in t else ''
    m = re.search(r'defense (?:bonus|penalty) \(([+-]\d+)\)', attrs)
    N = int(m.group(1)) if m else 0
    rings = sum(int(x) for x in re.findall(r'([+-]\d+) ring of protection \(on (?:left|right) hand\)', carried))
    amu = 2 if re.search(r'amulet of guarding[^\n]*being worn', carried) else 0
    cloak = bool(re.search(r'cloak of protection[^\n]*being worn', carried))
    dl[(name, st_)] = dict(N=N, rings=rings, amu=amu, div=N - rings - amu, cloak=cloak, has_attr=bool(attrs))
st = {}
for grp in ('ascended', 'near'):
    keys = [k for k, r in xl.items() if rawn.group_of(r) == grp and k in dl and dl[k]['has_attr']]
    d = [dl[k]['div'] for k in keys]
    st[grp] = dict(dumplogs=len(keys), divine_any=sum(1 for v in d if v > 0), divine_ge3=sum(1 for v in d if v >= 3),
                   median_points_among_holders=statistics.median([v for v in d if v > 0]) if any(v > 0 for v in d) else None,
                   max_points=max(d) if d else None, negative=sum(1 for v in d if v < 0),
                   ring_worn=sum(1 for k in keys if dl[k]['rings']), amulet_worn=sum(1 for k in keys if dl[k]['amu']),
                   points_hist=dict(sorted(collections.Counter(min(v, 12) for v in d).items())))
    lo, hi = boot_share([(k[0], 1 if dl[k]['div'] > 0 else 0) for k in keys])
    st[grp]['divine_share_ci90'] = [round(lo, 3), round(hi, 3)]
# validation: recorded confirmed buyers should have points
for grp in ('ascended', 'near'):
    gs = [(k, g) for k, g in G.items() if g['group'] == grp and k in dl and dl[k]['has_attr']]
    bc = [(k, g) for k, g in gs if g['buys_conf']]
    st[grp]['confirmed_buyers_with_dumplog'] = len(bc)
    st[grp]['confirmed_buyers_with_points'] = sum(1 for k, g in bc if dl[k]['div'] > 0)
    st[grp]['buyers_points_fewer_than_buys'] = sum(1 for k, g in bc if dl[k]['div'] < len(g['buys_conf']) and dl[k]['div'] > 0)
    nb = [(k, g) for k, g in gs if g['cov'] >= 0.8 and not g['buys']]
    st[grp]['covered80_no_buy_with_dumplog'] = len(nb)
    st[grp]['covered80_no_buy_but_points'] = sum(1 for k, g in nb if dl[k]['div'] > 0)
    # the dumplog-based divine share among well-covered games vs those with recorded purchases
    cv = [(k, g) for k, g in gs if g['cov'] >= 0.8]
    st[grp]['covered80_games'] = len(cv)
    st[grp]['covered80_points'] = sum(1 for k, g in cv if dl[k]['div'] > 0)
    st[grp]['covered80_recorded_buy'] = sum(1 for k, g in cv if g['buys'])
S['divine'] = st
S['dumplog_div'] = {f'{k[0]}.{k[1]}': v['div'] for k, v in dl.items()}

# ---- spot check ------------------------------------------------------------------------------------------
rnd = random.Random(7)
pool = [(k, e) for k, g in G.items() for e in g['buys']]
pick = rnd.sample(pool, min(15, len(pool)))
lines = []
pieces_by_game = collections.defaultdict(list)
for pid, v in EV.items(): pieces_by_game[tuple(v['game'])].append(pid)
for k, e in pick:
    for pid in pieces_by_game[k]:
        v = EV[pid]
        if v['first_T'] <= e['t'] <= v['last_T']:
            H, recs = rawn.load_piece(pid)
            M = [r for r in recs if r['k'] == 'm' and r.get('t') is not None]
            near = [r for r in M if e['t'] - 1 <= r['t'] <= e['t'] + 6 and re.search(r'offer|priest|rewarded|generosity|pious|blessing|Cheapskate|contribution|gold|thank', r['x'], re.I)]
            lines.append(f"=== {k[0]} {k[1]} {pid} T={e['t']} d={e['d']} xl={e['xl']} offer={e['offer']} sug={e['s1']}/{e['s2']} class={e['cls']}")
            for r in near[:10]: lines.append(f"    T{r['t']} g={r.get('g')} {r['x'][:110]}")
            break
open(os.path.join(D, 'spotcheck.txt'), 'w').write('\n'.join(lines) + '\n')
json.dump(S, open(os.path.join(D, 'summary.json'), 'w'), indent=1, default=str)

print(json.dumps(S['divine'], indent=1, default=str)[:4000])
