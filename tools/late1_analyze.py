#!/usr/bin/env python3
"""Aggregate the late-game (Quest / Medusa / Castle) detections.

usage: late1_analyze.py GAMES.json EVENTS.jsonl.gz XLOG DUMPDIR OUT_PREFIX
  writes OUT_PREFIX-summary.json and OUT_PREFIX-summary.md   (OUT_PREFIX like data/late1)

Two sources are combined.
  * dumplog livelog ('Major events', every turn stamped, whole game) for every ascender / near-ascender dumplog
    (954 games): Quest entry / access / completion, Medusa kill, Gehennom entry, wishes.  XL there is the rank
    level (3,6,10,14,18,22,...) reached by that turn, i.e. a lower bound.
  * ttyrec message tables (late1_detect.py): XL, HP, AC and behaviour on the stage levels; counts are lower bounds
    because most recordings are partial pieces.
Intervals are 90% account-resampled bootstrap intervals (accounts, not games, are resampled).
"""
import collections, gzip, json, math, os, random, re, statistics as st, sys

GAMES, EVENTS, XLOG, DUMP, OUTP = sys.argv[1:6]
random.seed(20261225)
G = json.load(open(GAMES))
E = [json.loads(l) for l in gzip.open(EVENTS, 'rt')]
KINDS = ('ascended', 'near')
ARTI = {'Orb of Detection', 'Heart of Ahriman', 'Sceptre of Might', 'Staff of Aesculapius', 'Magic Mirror of Merlin', 'Eyes of the Overworld',
        'Mitre of Holiness', 'Longbow of Diana', 'Master Key of Thievery', 'Tsurugi of Muramasa', 'Platinum Yendorian Express Card',
        'Orb of Fate', 'Eye of the Aethiopica'}
OUT = {}


# ------------------------------------------------------------------------------ stats helpers
def q(v, p):
    v = sorted(v)
    if not v:
        return None
    k = (len(v) - 1) * p
    lo, hi = int(math.floor(k)), int(math.ceil(k))
    return v[lo] + (v[hi] - v[lo]) * (k - lo)


def summ(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return dict(n=len(v), q1=round(q(v, .25), 2), med=round(q(v, .5), 2), q3=round(q(v, .75), 2))


def boot_stat(rows, key, stat, B=1500):
    """rows: dicts with 'name'; key(row)->value or None; stat(list)->number.  90% account-resampled interval."""
    by = collections.defaultdict(list)
    for r in rows:
        v = key(r)
        if v is not None:
            by[r['name']].append(v)
    accs = list(by)
    flat = [x for a in accs for x in by[a]]
    if not flat:
        return None
    pt = stat(flat)
    if len(accs) < 3:
        return dict(n=len(flat), accounts=len(accs), est=round(pt, 3), lo=None, hi=None)
    out = []
    for _ in range(B):
        s = [x for a in random.choices(accs, k=len(accs)) for x in by[a]]
        out.append(stat(s))
    out.sort()
    return dict(n=len(flat), accounts=len(accs), est=round(pt, 3), lo=round(out[int(.05 * B)], 3), hi=round(out[int(.95 * B)], 3))


def share(rows, pred, B=1500):
    r = boot_stat(rows, lambda x: 1.0 if pred(x) else 0.0, lambda l: sum(l) / len(l), B)
    if r:
        r['k'] = int(round(r['est'] * r['n']))
    return r


def med(rows, key):
    return boot_stat(rows, key, lambda l: st.median(l))


def fmt(r, pct=False, digits=1):
    if not r:
        return 'n/a'
    f = (lambda v: '%.0f%%' % (100 * v)) if pct else (lambda v: ('%.*f' % (digits, v)).rstrip('0').rstrip('.') if digits else '%d' % round(v))
    if r.get('lo') is None:
        return '%s (n=%d)' % (f(r['est']), r['n'])
    return '%s (%s to %s; n=%d)' % (f(r['est']), f(r['lo']), f(r['hi']), r['n'])


# ------------------------------------------------------------------------------ xlog / dumplogs
def load_xlog():
    x = {}
    for line in open(XLOG, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'name' in r:
            x[(r['name'], r['starttime'])] = r
    return x


def kind_of(r):
    a = r.get('achieveX', '')
    if r['death'] == 'ascended':
        return 'ascended'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20:
        return 'near'
    return None


def livelog(name, start):
    p = os.path.join(DUMP, '%s.%s.txt' % (name, start))
    if not os.path.exists(p):
        return None
    t = open(p, errors='replace').read()
    m = re.search(r'Major events:\n Turn\n(.*?)\n\n', t, re.S)
    if not m:
        return None
    ev = []
    for line in m.group(1).split('\n'):
        mm = re.match(r'\s*(\d+): (.*)', line)
        if mm:
            ev.append((int(mm.group(1)), mm.group(2)))
    return ev


def timeline(ev):
    T = dict(quest_levels={}, wishes=[], ranks=[])
    for t, x in ev:
        mm = re.match(r'entered Home (\d+), the Quest', x)
        if mm:
            n = int(mm.group(1)); T['quest_levels'].setdefault(n, t)
            if n == 1:
                T.setdefault('quest_enter', t)
        elif 'has granted access to proceed deeper into the quest' in x:
            T.setdefault('quest_access', t)
        elif 'has expelled you from the quest' in x:
            T.setdefault('quest_expelled', t)
        elif re.match(r'(?:found|acquired) the (.+?)(?: on the floor| carried by a monster)?$', x) and \
                re.match(r'(?:found|acquired) the (.+?)(?: on the floor| carried by a monster)?$', x).group(1) in ARTI:
            T.setdefault('quest_artifact', t)
            T.setdefault('quest_artifact_how', 'monster' if 'carried by a monster' in x else 'floor')
        elif x == 'acquired the Bell of Opening':
            T.setdefault('bell', t)
        elif x == 'killed Medusa':
            T.setdefault('medusa', t)
        elif x == 'entered Gehennom':
            T.setdefault('gehennom', t)
        elif x.startswith('destroyed Vlad'):
            T.setdefault('vlad', t)
        elif x == 'killed the Wizard of Yendor':
            T.setdefault('wizard', t)
        elif x == 'entered the Astral Plane':
            T.setdefault('astral', t)
        elif re.match(r'(?:made (?:his|her|their) first wish|wished for)', x):
            T['wishes'].append(t)
        mm = re.match(r'attained the rank of .* \(level (\d+)\)', x)
        if mm:
            T['ranks'].append((t, int(mm.group(1))))
    if 'bell' in T:
        for t, x in ev:
            if x.startswith('killed ') and 0 <= T['bell'] - t <= 4 and x != 'killed Medusa':
                T['nemesis'] = x[len('killed '):]
    return T


def xl_lb(T, t):
    v = 1
    for tt, n in T['ranks']:
        if tt <= t:
            v = max(v, n)
    return v


X = load_xlog()
LL = []   # livelog rows (all dumplog games)
for (name, start), r in X.items():
    k = kind_of(r)
    if k is None:
        continue
    ev = livelog(name, start)
    if ev is None:
        continue
    T = timeline(ev)
    LL.append(dict(name=name, game=name + '|' + start, kind=k, role=r['role'], T=T, xr=r))

# ------------------------------------------------------------------------------ section 1: livelog stage table
sec = {}
sec['cohort'] = {k: dict(games=sum(1 for g in LL if g['kind'] == k), accounts=len({g['name'] for g in LL if g['kind'] == k})) for k in KINDS}
STAGES = [('quest_enter', 'enter Quest (Home 1)'), ('quest_access', 'leader grants access'), ('quest_artifact', 'find quest artifact'),
          ('bell', 'Quest done (Bell of Opening)'), ('medusa', 'kill Medusa'), ('gehennom', 'enter Gehennom (Valley)'),
          ('vlad', 'destroy Vlad'), ('wizard', 'kill the Wizard'), ('astral', 'enter Astral Plane')]
tab = {}
for key, label in STAGES:
    row = {}
    for k in KINDS:
        rows = [g for g in LL if g['kind'] == k]
        have = [g for g in rows if key in g['T']]
        row[k] = dict(reached=share(rows, lambda g, key=key: key in g['T']),
                      turn=med(have, lambda g, key=key: g['T'][key]),
                      turn_q=summ([g['T'][key] for g in have]),
                      xl_rank_lb=med(have, lambda g, key=key: xl_lb(g['T'], g['T'][key])))
    tab[key] = dict(label=label, **row)
sec['stages'] = tab

# quest anatomy
quest = {}
for k in KINDS:
    rows = [g for g in LL if g['kind'] == k and 'quest_enter' in g['T']]
    quest[k] = dict(
        entered=len(rows),
        entry_to_access=summ([g['T']['quest_access'] - g['T']['quest_enter'] for g in rows if 'quest_access' in g['T']]),
        access_to_bell=summ([g['T']['bell'] - g['T']['quest_access'] for g in rows if 'quest_access' in g['T'] and 'bell' in g['T']]),
        entry_to_bell=summ([g['T']['bell'] - g['T']['quest_enter'] for g in rows if 'bell' in g['T']]),
        access_share=share(rows, lambda g: 'quest_access' in g['T']),
        completed_share=share(rows, lambda g: 'bell' in g['T']),
        expelled=sum(1 for g in rows if 'quest_expelled' in g['T']),
        deepest_level=collections.Counter(max(g['T']['quest_levels']) for g in rows),
        artifact_on_floor=sum(1 for g in rows if g['T'].get('quest_artifact_how') == 'floor'),
        artifact_from_monster=sum(1 for g in rows if g['T'].get('quest_artifact_how') == 'monster'),
        nemesis=collections.Counter(g['T'].get('nemesis') for g in rows if g['T'].get('nemesis')).most_common(14))
    quest[k]['deepest_level'] = dict(sorted(quest[k]['deepest_level'].items()))
sec['quest_livelog'] = quest

# order of the three big events
order = {}
for k in KINDS:
    rows = [g for g in LL if g['kind'] == k]
    both = [g for g in rows if 'quest_enter' in g['T'] and 'medusa' in g['T']]
    bg = [g for g in rows if 'bell' in g['T'] and 'gehennom' in g['T']]
    order[k] = dict(
        quest_entry_before_medusa=share(both, lambda g: g['T']['quest_enter'] < g['T']['medusa']),
        quest_done_before_gehennom=share(bg, lambda g: g['T']['bell'] < g['T']['gehennom']),
        quest_entry_minus_medusa=summ([g['T']['quest_enter'] - g['T']['medusa'] for g in both]),
        gehennom_minus_medusa=summ([g['T']['gehennom'] - g['T']['medusa'] for g in rows if 'medusa' in g['T'] and 'gehennom' in g['T']]),
        n_both=len(both))
sec['order'] = order

# wishes by window (castle window = after Medusa, before the Valley)
wish = {}
for k in KINDS:
    rows = [g for g in LL if g['kind'] == k]
    r2 = []
    for g in rows:
        T = g['T']
        W = T['wishes']
        if not W:
            continue
        m_, h_ = T.get('medusa'), T.get('gehennom')
        r2.append(dict(name=g['name'], n=len(W), first=min(W),
                       first_where=('before Medusa' if m_ is not None and min(W) < m_ else
                                    'between Medusa and Gehennom' if m_ is not None and h_ is not None and m_ <= min(W) < h_ else
                                    'after Gehennom entry' if h_ is not None and min(W) >= h_ else 'unplaced'),
                       in_window=sum(1 for w in W if m_ is not None and h_ is not None and m_ <= w < h_),
                       before_med=sum(1 for w in W if m_ is not None and w < m_),
                       after_geh=sum(1 for w in W if h_ is not None and w >= h_)))
    wish[k] = dict(games_with_wish=len(r2), games=len(rows),
                   wish_count=summ([r['n'] for r in r2]),
                   first_wish_turn=summ([r['first'] for r in r2]),
                   first_where=dict(collections.Counter(r['first_where'] for r in r2)),
                   window_wishes=summ([r['in_window'] for r in r2 if r['first_where'] != 'unplaced']),
                   before_medusa_wishes=summ([r['before_med'] for r in r2]),
                   after_gehennom_wishes=summ([r['after_geh'] for r in r2]),
                   xlog_wish_cnt=summ([int(g['xr'].get('wish_cnt', 0)) for g in rows]))
sec['wishes_livelog'] = wish

# ------------------------------------------------------------------------------ section 2: ttyrec detail
GAMEROWS = []
for gk, v in G.items():
    GAMEROWS.append(dict(v, name=v['name'], game=gk))
by_game = {g['game']: g for g in GAMEROWS}
EV = collections.defaultdict(list)
for e in E:
    EV[e['game']].append(e)

cov = collections.Counter()
for g in GAMEROWS:
    r = g['roles']; c = g['coverage']; k = g['kind']
    cov[(k, 'games')] += 1
    if g['has_dump']:
        cov[(k, 'with_dumplog')] += 1
    if any(l.startswith('Home') for l in c):
        cov[(k, 'quest_observed')] += 1
    if any(a['to_loc'] == 'Home 1' for a in g['arrivals']):
        cov[(k, 'quest_entry_arrival_seen')] += 1
    if r['medusa'] is not None:
        cov[(k, 'medusa_level_resolved')] += 1
        if g['medusa_method'] and g['medusa_method']['n_records'] >= 30:
            cov[(k, 'medusa_level_observed>=30msgs')] += 1
    if r['castle'] is not None:
        cov[(k, 'castle_level_resolved')] += 1
        if c.get(str(r['castle']), 0) > 0:
            cov[(k, 'castle_level_observed')] += 1
        if c.get(str(r['castle']), 0) >= 300:
            cov[(k, 'castle_level_observed>=300turns')] += 1
sec['coverage'] = {k: {kk: cov[(k, kk)] for kk in ('games', 'with_dumplog', 'quest_observed', 'quest_entry_arrival_seen', 'medusa_level_resolved',
                                                  'medusa_level_observed>=30msgs', 'castle_level_resolved', 'castle_level_observed',
                                                  'castle_level_observed>=300turns')} for k in KINDS}


def arr_ctx(a):
    c = a.get('ctx')
    if not c or a.get('hallu'):
        return None
    return dict(t=a['t'], xl=c.get('xl'), hp=c.get('hp'), mhp=c.get('mhp'), ac=c.get('ac'),
                frac=(c['hp'] / c['mhp']) if c.get('hp') is not None and c.get('mhp') else None)


def arrivals(pred):
    out = []
    for g in GAMEROWS:
        seen = set()
        for a in g['arrivals']:
            if pred(g, a) and a['t'] not in seen:
                seen.add(a['t']); c = arr_ctx(a)
                if c:
                    out.append(dict(name=g['name'], game=g['game'], kind=g['kind'], role=g['role'], a=a, **c))
                break   # first arrival per game
    return out


def arrival_table(rows):
    res = {}
    for k in KINDS:
        R = [r for r in rows if r['kind'] == k]
        res[k] = dict(n=len(R), accounts=len({r['name'] for r in R}), turn=med(R, lambda r: r['t']), xl=med(R, lambda r: r['xl']),
                      hp=med(R, lambda r: r['hp']), maxhp=med(R, lambda r: r['mhp']), hp_frac=med(R, lambda r: r['frac']),
                      ac=med(R, lambda r: r['ac']),
                      hp_below_half=share([r for r in R if r['frac'] is not None], lambda r: r['frac'] < 0.5),
                      pet_adjacent=share(R, lambda r: r['a']['pets_dfu'] > 0),
                      pet_highlighted=share(R, lambda r: r['a']['pets_hilite'] > 0))
    return res


# --- Quest
qa = arrivals(lambda g, a: a['to_loc'] == 'Home 1' and a['from_loc'] and not a['from_loc'].startswith('Home'))
sec['quest_arrival'] = arrival_table(qa)
sec['quest_arrival']['portal_level'] = {k: dict(collections.Counter(r['a']['from_d'] for r in qa if r['kind'] == k)) for k in KINDS}
sec['quest_arrival']['xl_distribution'] = {k: dict(sorted(collections.Counter(r['xl'] for r in qa if r['kind'] == k).items())) for k in KINDS}
qtext = collections.defaultdict(lambda: collections.defaultdict(list))
for g in GAMEROWS:
    for e in EV[g['game']]:
        if e['trick'].startswith('quest_text:'):
            qtext[e['trick'][11:]][g['kind']].append(e)
sec['quest_text'] = {key: {k: dict(games=len({e['game'] for e in v.get(k, [])}), events=len(v.get(k, [])),
                                   xl=summ([e['xl'] for e in v.get(k, [])]), turn=summ([e['t'] for e in v.get(k, [])]))
                           for k in KINDS} for key, v in sorted(qtext.items())}
# time on quest levels, low hp, kills
qlev = {k: collections.defaultdict(list) for k in KINDS}
qlow = {k: [] for k in KINDS}
qkill = {k: collections.Counter() for k in KINDS}
for g in GAMEROWS:
    for loc, ls in g['level_summary'].items():
        if loc.startswith('Home'):
            n = int(loc.split()[1])
            qlev[g['kind']][n].append(dict(name=g['name'], obs=g['coverage'].get(loc, 0), frac=ls['min_frac'], low=ls['low_turns'], n=ls['n']))
    for loc, kk in g['kills'].items():
        if loc.startswith('Home'):
            for m, c in kk.items():
                qkill[g['kind']][m] += c
sec['quest_levels'] = {k: {str(n): dict(games=len(v), observed_turns=summ([x['obs'] for x in v]),
                                        min_hp_frac=summ([x['frac'] for x in v if x['frac'] is not None]),
                                        games_below_third=sum(1 for x in v if x['frac'] is not None and x['frac'] < 1 / 3))
                           for n, v in sorted(qlev[k].items())} for k in KINDS}
sec['quest_kills'] = {k: qkill[k].most_common(15) for k in KINDS}
# quest levels: share of observed quest games whose hero's pet was lost etc: skipped (pet follows only portal-adjacent)

# --- Medusa
ma = arrivals(lambda g, a: g['roles']['medusa'] is not None and a['to_loc'] == str(g['roles']['medusa']) and a['from_loc'] != str(g['roles']['medusa']))
sec['medusa_arrival'] = arrival_table(ma)
meth = {k: collections.Counter() for k in KINDS}; methrows = {k: [] for k in KINDS}
for g in GAMEROWS:
    m = g['medusa_method']
    if m and m['n_records'] >= 30:
        ms = m['methods']
        if 'dig_down' in ms:
            lab = 'dig down'
        elif 'levitation' in ms and 'flying' not in ms:
            lab = 'levitation'
        elif 'flying' in ms:
            lab = 'flying' if 'levitation' not in ms else 'levitation+flying'
        elif 'water_walking' in ms:
            lab = 'water walking'
        else:
            lab = 'no crossing evidence seen'
        meth[g['kind']][lab] += 1
        methrows[g['kind']].append(dict(name=g['name'], lab=lab, ms=ms, obs=m['observed_turns']))
sec['medusa_method'] = {k: dict(meth[k]) for k in KINDS}
sec['medusa_method_share'] = {k: {lab: share(methrows[k], lambda r, lab=lab: r['lab'] == lab) for lab in meth[k]} for k in KINDS}
mev = {k: collections.Counter() for k in KINDS}; mevg = {k: collections.defaultdict(set) for k in KINDS}
for g in GAMEROWS:
    for e in EV[g['game']]:
        if e['level_name'] == 'medusa' and e['trick'].startswith(('med_', 'inv_')):
            mev[g['kind']][e['trick']] += 1; mevg[g['kind']][e['trick']].add(g['game'])
sec['medusa_events'] = {k: {t: dict(events=c, games=len(mevg[k][t])) for t, c in sorted(mev[k].items())} for k in KINDS}
mlev = {k: [] for k in KINDS}
for g in GAMEROWS:
    md = g['roles']['medusa']
    if md is None:
        continue
    ls = g['level_summary'].get(str(md))
    if ls and ls['n'] >= 30:
        mlev[g['kind']].append(dict(name=g['name'], obs=g['coverage'].get(str(md), 0), frac=ls['min_frac'], low=ls['low_turns'], n=ls['n']))
sec['medusa_level'] = {k: dict(games=len(v), observed_turns=summ([x['obs'] for x in v]),
                               min_hp_frac=summ([x['frac'] for x in v if x['frac'] is not None]),
                               below_third=sum(1 for x in v if x['frac'] is not None and x['frac'] < 1 / 3)) for k, v in mlev.items()}
# deaths at Medusa (stoning/drowning)
deaths = {k: collections.Counter() for k in KINDS}
for g in GAMEROWS:
    md = g['roles']['medusa']
    if g['kind'] == 'near' and md is not None and g['deathlev'] and int(g['deathlev']) == md and str(g['deathdnum']) == '0':
        deaths[g['kind']][g['death'][:60]] += 1
sec['medusa_deaths'] = {k: deaths[k].most_common(12) for k in KINDS}

# --- Castle
ca = arrivals(lambda g, a: g['roles']['castle'] is not None and a['to_loc'] == str(g['roles']['castle']) and a['from_loc'] != str(g['roles']['castle']))
sec['castle_arrival'] = arrival_table(ca)
cev = {k: collections.Counter() for k in KINDS}; cevg = {k: collections.defaultdict(set) for k in KINDS}
castle_games = {k: [] for k in KINDS}
for g in GAMEROWS:
    cd_ = g['roles']['castle']
    if cd_ is None:
        continue
    obs = g['coverage'].get(str(cd_), 0)
    if obs <= 0:
        continue
    ev = [e for e in EV[g['game']] if e['level_name'] == 'castle']
    row = dict(name=g['name'], game=g['game'], obs=obs, kind=g['kind'])
    ls = g['level_summary'].get(str(cd_), {})
    row['min_frac'] = ls.get('min_frac'); row['n'] = ls.get('n')
    for e in ev:
        cev[g['kind']][e['trick']] += 1; cevg[g['kind']][e['trick']].add(g['game'])
    row['bridge_down'] = any(e['trick'] in ('castle_bridge_down_seen', 'castle_bridge_down_heard') for e in ev)
    row['tune_hints'] = any(e['trick'] in ('castle_tumblers', 'castle_gears') for e in ev)
    row['instrument'] = any(e['trick'] == 'castle_instrument' for e in ev)
    row['destroyed'] = any(e['trick'] == 'castle_bridge_destroyed' for e in ev)
    row['wish_prompts'] = sum(1 for e in ev if e['trick'] == 'castle_wish_prompt')
    row['wand_seen'] = any(e['trick'] == 'castle_wand_wishing' for e in ev)
    row['soldiers'] = sum(1 for e in ev if e['trick'] == 'castle_soldier_kill')
    row['gold'] = sum(e['n'] or 0 for e in ev if e['trick'] == 'castle_gold')
    row['elbereth'] = sum(1 for e in ev if e['trick'] == 'castle_elbereth')
    row['moat_falls'] = sum(1 for e in ev if e['trick'] in ('castle_moat_fall',))
    row['float'] = sum(1 for e in ev if e['trick'] == 'med_float_up') > 0 or (g['coverage'] and False)
    castle_games[g['kind']].append(row)
sec['castle_events'] = {k: {t: dict(events=c, games=len(cevg[k][t])) for t, c in sorted(cev[k].items())} for k in KINDS}
sec['castle_games'] = {}
for k in KINDS:
    R = castle_games[k]
    sec['castle_games'][k] = dict(
        games=len(R), observed_turns=summ([r['obs'] for r in R]),
        bridge_down_seen=share(R, lambda r: r['bridge_down']), tune_hints=share(R, lambda r: r['tune_hints']),
        instrument_played=share(R, lambda r: r['instrument']), bridge_destroyed=share(R, lambda r: r['destroyed']),
        wand_of_wishing_seen=share(R, lambda r: r['wand_seen']), wish_prompt_at_castle=share(R, lambda r: r['wish_prompts'] > 0),
        wish_prompts=summ([r['wish_prompts'] for r in R if r['wish_prompts']]),
        soldiers_killed=summ([r['soldiers'] for r in R if r['soldiers']]), gold=summ([r['gold'] for r in R if r['gold']]),
        elbereth_read=share(R, lambda r: r['elbereth'] > 0), moat_fall=share(R, lambda r: r['moat_falls'] > 0),
        min_hp_frac=summ([r['min_frac'] for r in R if r['min_frac'] is not None]))
# castle descents
desc = {k: collections.Counter() for k in KINDS}
for g in GAMEROWS:
    cd_ = g['roles']['castle']; v_ = g['roles']['valley']
    if cd_ is None:
        continue
    for a in g['arrivals']:
        if a['from_loc'] == str(cd_) and a['to_loc'] == str(cd_ + 1):
            if a['trapdoor']:
                desc[g['kind']]['trap door or hole'] += 1
            else:
                desc[g['kind']]['stairs/other (no fall message seen)'] += 1
            break
sec['castle_descent'] = {k: dict(desc[k]) for k in KINDS}
sec['castle_pickups'] = {}
pk = {k: collections.Counter() for k in KINDS}
for g in GAMEROWS:
    for e in EV[g['game']]:
        if e['trick'] == 'castle_pickup' and e['level_name'] == 'castle':
            m = re.match(r'[a-zA-Z] - (?:an? |the |\d+ )?(?:(?:un)?cursed |blessed )?(?:[+-]\d+ )?(.+?)(?: \(.*)?[.]?$', e['x'])
            if m:
                pk[g['kind']][re.sub(r'\s+', ' ', m.group(1))[:40]] += 1
sec['castle_pickups'] = {k: pk[k].most_common(20) for k in KINDS}
kills = {k: collections.Counter() for k in KINDS}
for g in GAMEROWS:
    cd_ = g['roles']['castle']
    if cd_ is not None:
        for m, c in g['kills'].get(str(cd_), {}).items():
            kills[g['kind']][m] += c
sec['castle_kills'] = {k: kills[k].most_common(18) for k in KINDS}

# --- Survival of near-ascenders by stage (xlog death data)
surv = {k: collections.Counter() for k in KINDS}; killers = collections.defaultdict(collections.Counter)
# dnum of Gehennom etc: use castle depth from dumplog overview via games.json when resolved, else unknown
for g in LL:
    if g['kind'] != 'near':
        continue
    r = g['xr']; gk = by_game.get(g['game'])
    C = gk['roles']['castle'] if gk else None
    M = gk['roles']['medusa'] if gk else None
    dl = int(r['deathlev']); dn = int(r['deathdnum']); mx = int(r['maxlvl'])
    kmed = 'medusa' in g['T']; geh = 'gehennom' in g['T']
    if dn == 0 and C is not None:
        if dl == C:
            st_ = 'at the Castle'
        elif M is not None and dl == M:
            st_ = 'at Medusa'
        elif M is not None and M < dl < C:
            st_ = 'between Medusa and the Castle'
        elif dl < (M if M is not None else C - 4):
            st_ = 'before Medusa'
        else:
            st_ = 'Medusa-to-Castle band (Medusa level unresolved)'
    elif dn == 0:
        st_ = 'Dungeons of Doom (castle depth unknown)'
    elif geh or 'entered_gehennom' in r.get('achieveX', ''):
        st_ = 'Gehennom or another branch after entering Gehennom'
    else:
        st_ = 'other branch (Quest, Ludios, Mines, ...)'
    surv['near'][st_] += 1
    killers[st_][re.sub(r'\b(a|an|the)\b ', '', r['death'])[:50]] += 1
sec['near_death_stage'] = dict(surv['near'])
sec['near_killers_by_stage'] = {s: c.most_common(8) for s, c in killers.items()}

json.dump(sec, open(OUTP + '-summary.json', 'w'), indent=1, default=str)
print('wrote', OUTP + '-summary.json')

# ------------------------------------------------------------------------------ markdown
L = []
w = L.append
w('# Late-game catalog: Quest, Medusa, Castle')
w('')
w('Cohort: ascenders and near-ascenders (killed Medusa, entered Gehennom or reached Dlvl 20, not ascended). Livelog ("Major events" in the dumplog) covers %d ascender and %d near-ascender games from start to end; the ttyrec message tables cover %d games but only partial stretches. Every ttyrec count is a lower bound. Intervals are 90%% account-resampled; "n" is games.' % (
    sec['cohort']['ascended']['games'], sec['cohort']['near']['games'], len(GAMEROWS)))
w('')
w('## 1. Stage timing (dumplog livelog, whole games)')
w('')
w('| Stage | Group | Reached | Turn (median, 90% interval) | Turn quartiles | XL at least (rank level) |')
w('|---|---|---|---|---|---|')
for key, label in STAGES:
    for k in KINDS:
        r = tab[key][k]
        qq = r['turn_q']
        w('| %s | %s | %s | %s | %s | %s |' % (label, k, fmt(r['reached'], True), fmt(r['turn'], digits=0),
                                              '%d / %d / %d' % (qq['q1'], qq['med'], qq['q3']) if qq else 'n/a', fmt(r['xl_rank_lb'], digits=0)))
w('')
w('Order of the big three. Quest entry before Medusa: ascenders %s, near-ascenders %s. Quest finished before entering Gehennom: ascenders %s, near-ascenders %s. Medusa-to-Gehennom gap (turns): ascenders %s, near-ascenders %s.' % (
    fmt(order['ascended']['quest_entry_before_medusa'], True), fmt(order['near']['quest_entry_before_medusa'], True),
    fmt(order['ascended']['quest_done_before_gehennom'], True), fmt(order['near']['quest_done_before_gehennom'], True),
    order['ascended']['gehennom_minus_medusa'], order['near']['gehennom_minus_medusa']))
w('')
w('## 2. Quest')
w('')
for k in KINDS:
    qk = sec['quest_livelog'][k]
    w('- %s: %d entered the Quest. Entry to leader access (turns) %s. Access to Bell %s. Access granted: %s; finished: %s. Deepest quest level reached: %s. Artifact found on the floor in %d games, carried by a monster in %d. Nemesis killed: %s.' % (
        k, qk['entered'], qk['entry_to_access'], qk['access_to_bell'], fmt(qk['access_share'], True), fmt(qk['completed_share'], True),
        qk['deepest_level'], qk['artifact_on_floor'], qk['artifact_from_monster'], qk['nemesis'][:8]))
w('')
w('Arrival at Home 1 (ttyrec, first observed arrival through the portal): ')
w('')
w('| Group | Games | Turn | XL | HP | Max HP | HP/MaxHP | AC | HP < half | Pet adjacent |')
w('|---|---|---|---|---|---|---|---|---|---|')
for k in KINDS:
    r = sec['quest_arrival'][k]
    w('| %s | %d | %s | %s | %s | %s | %s | %s | %s | %s |' % (k, r['n'], fmt(r['turn'], digits=0), fmt(r['xl'], digits=0), fmt(r['hp'], digits=0),
                                                         fmt(r['maxhp'], digits=0), fmt(r['hp_frac'], digits=2), fmt(r['ac'], digits=0),
                                                         fmt(r['hp_below_half'], True), fmt(r['pet_adjacent'], True)))
w('')
w('Portal level (Dlvl): %s. XL at entry: %s.' % (sec['quest_arrival']['portal_level'], sec['quest_arrival']['xl_distribution']))
w('')
w('Quest text events seen on screen (games / events):')
w('')
w('| Event | ascended games | near games | XL (asc) | XL (near) |')
w('|---|---|---|---|---|')
for key, v in sec['quest_text'].items():
    w('| %s | %d / %d | %d / %d | %s | %s |' % (key, v['ascended']['games'], v['ascended']['events'], v['near']['games'], v['near']['events'],
                                              v['ascended']['xl'] and v['ascended']['xl']['med'], v['near']['xl'] and v['near']['xl']['med']))
w('')
w('Observed time and danger per quest level (turns observed; min HP as share of max):')
w('')
for k in KINDS:
    w('- %s: ' % k + '; '.join('Home %s: %d games, %s turns, min HP frac %s, %d below 1/3' % (n, v['games'], v['observed_turns'] and v['observed_turns']['med'],
                                                                                          v['min_hp_frac'] and v['min_hp_frac']['med'], v['games_below_third'])
                                for n, v in sec['quest_levels'][k].items()))
w('')
w('Quest-level kills (most common): ascenders %s; near-ascenders %s.' % (sec['quest_kills']['ascended'][:10], sec['quest_kills']['near'][:10]))
w('')
w('## 3. Medusa')
w('')
w('Arrival (ttyrec, first observed arrival):')
w('')
w('| Group | Games | Turn | XL | HP | HP/MaxHP | AC | Pet adjacent |')
w('|---|---|---|---|---|---|---|---|')
for k in KINDS:
    r = sec['medusa_arrival'][k]
    w('| %s | %d | %s | %s | %s | %s | %s | %s |' % (k, r['n'], fmt(r['turn'], digits=0), fmt(r['xl'], digits=0), fmt(r['hp'], digits=0),
                                                  fmt(r['hp_frac'], digits=2), fmt(r['ac'], digits=0), fmt(r['pet_adjacent'], True)))
w('')
w('Crossing method (games whose Medusa level is resolved and has at least 30 recorded messages): %s.' % sec['medusa_method'])
w('')
w('Events on the Medusa level (events / games): %s' % {k: {t: (v['events'], v['games']) for t, v in sec['medusa_events'][k].items()} for k in KINDS})
w('')
w('Medusa level, observed: %s. Deaths of near-ascenders at the Medusa level: %s.' % (sec['medusa_level'], sec['medusa_deaths']))
w('')
w('## 4. Castle')
w('')
w('| Group | Games | Turn | XL | HP | HP/MaxHP | AC | Pet adjacent |')
w('|---|---|---|---|---|---|---|---|')
for k in KINDS:
    r = sec['castle_arrival'][k]
    w('| %s | %d | %s | %s | %s | %s | %s | %s |' % (k, r['n'], fmt(r['turn'], digits=0), fmt(r['xl'], digits=0), fmt(r['hp'], digits=0),
                                                  fmt(r['hp_frac'], digits=2), fmt(r['ac'], digits=0), fmt(r['pet_adjacent'], True)))
w('')
for k in KINDS:
    w('- %s castle games with recording on the level: %s' % (k, sec['castle_games'][k]))
w('')
w('Castle descent (castle level to the Valley): %s. Kills at the Castle: asc %s; near %s.' % (sec['castle_descent'], sec['castle_kills']['ascended'][:10], sec['castle_kills']['near'][:10]))
w('')
w('Items picked up at the Castle: asc %s; near %s.' % (sec['castle_pickups']['ascended'][:14], sec['castle_pickups']['near'][:14]))
w('')
w('Wishes by window (livelog): %s' % sec['wishes_livelog'])
w('')
w('## 5. Where near-ascenders died')
w('')
w('%s' % sec['near_death_stage'])
for s, v in sec['near_killers_by_stage'].items():
    w('- %s: %s' % (s, v))
w('')
w('## Coverage')
w('')
w('%s' % sec['coverage'])
open(OUTP + '-summary.md', 'w').write('\n'.join(L) + '\n')
print('wrote', OUTP + '-summary.md')
