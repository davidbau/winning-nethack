#!/usr/bin/env python3
"""Enabler -> activity ordering tables from tools/ordering_scan.py output.
usage (repository root):  python3 tools/ordering_analyze.py RAW.json data/ordering-summary.json data/ordering-summary.md

Event model.  Every event of a game is (t, lim): t = first turn it was seen (None = not seen), lim = how far into the game its ABSENCE is known.
  exact events (dumplog Major events) have lim = infinity (the list is complete) but exist only for strong players with a dumplog;
  message events (recording pieces) have lim = the end of the game's recording that runs unbroken from the start (gaps over 300 turns break it;
  a game whose recording does not start by turn 300 has lim = -1), so an event seen at t is the true first only if t <= lim, and 'not seen' means
  'did not happen before lim'.  A composite (e.g. bag = seen in a message, or the Sokoban prize) takes the earliest t and the smallest lim.
Order of enabler E and activity A in one game, decided only when the recording allows it:
  E first      : tE < tA (or A unseen) and A is known absent until tE (lim_A >= tE)
  A first      : tA < tE (or E unseen) and E is known absent until tA (lim_E >= tA)
  otherwise the game is left out of that pair (undecided).
Shares are of decided games; 'games' counts are decided games.  Gaps are turns between the two first events.
Soon-after table: among games where E was seen at tE: A before E, A within 2,000 turns after E, A later or never (decided only when A is
known absent until tE + 2000, or A seen after that).
"""
import json, sys, math, statistics, collections, os

RAW, OUTJ, OUTM = sys.argv[1:4]
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
INF = float('inf')
SOON = 2000


def wilson(k, n, z=1.645):
    if n == 0: return (0.0, 1.0)
    p = k / n; z2 = z * z
    c = (p + z2 / (2 * n)) / (1 + z2 / n)
    h = z * math.sqrt(p * (1 - p) / n + z2 / (4 * n * n)) / (1 + z2 / n)
    return (max(0.0, c - h), min(1.0, c + h))


def quart(v):
    v = sorted(v)
    if not v: return None
    if len(v) == 1: return [v[0], v[0], v[0]]
    q = statistics.quantiles(v, n=4, method='inclusive')
    return [round(q[0]), round(statistics.median(v)), round(q[2])]


def pct(k, n):
    lo, hi = wilson(k, n)
    return dict(k=k, n=n, pct=round(100 * k / n, 1) if n else None, ci90=[round(100 * lo), round(100 * hi)])


class Ev:
    __slots__ = ('t', 'lim')
    def __init__(self, t, lim): self.t, self.lim = t, lim


def combine(*evs):
    ts = [e.t for e in evs if e.t is not None]
    return Ev(min(ts) if ts else None, min(e.lim for e in evs))


NOEV = Ev(None, -1)


def prefix_cov(cov):
    """End of the recording that runs unbroken from the start (-1 if the recording does not start by turn 300)."""
    cov = sorted(cov)
    if not cov or cov[0][0] > 300: return -1
    end = cov[0][1]
    for a, b in cov[1:]:
        if a <= end + 300: end = max(end, b)
        else: break
    return end


camp = {}
for a in json.load(open(os.path.join(D, 'v2/group1/altar2-analysis.json')))['altars']:
    if a['n'] >= 4:
        k = a['game'] + '|' + a['start']
        if k not in camp or a['t0'] < camp[k]: camp[k] = a['t0']
heist = {}
for r in json.load(open(os.path.join(D, 'vaultheist-rows.json'))):
    k = r['game'] + '|' + r['start']
    if k not in heist or r['t0'] < heist[k]['t0']: heist[k] = r
theft = {}
for r in json.load(open(os.path.join(D, 'petshop-thefts.json'))):
    if r.get('theft'):
        if r['game'] not in theft or r['t'] < theft[r['game']]['t']: theft[r['game']] = r
cred = {r['game']: r for r in json.load(open(os.path.join(D, 'credclone-games.json'))) if r.get('t_first') is not None}

G = json.load(open(RAW))
for g in G:
    g['Tc'] = prefix_cov(g['cov'])


def build(g):
    Tc = g['Tc']; F = g['first']; dump = g['dump']; ov = g['ov'] or {}
    E = {}
    def msg(k): return Ev(F[k][0], Tc) if k in F else Ev(None, Tc)
    def ex(k):
        if not dump: return NOEV
        return Ev(dump[k], INF) if k in dump else Ev(None, INF)
    for k in ('M', 'T', 'S', 'P', 'E', 'B', 'Q', 'QL', 'Med', 'Gom', 'Croesus', 'Oracle', 'Excalibur', 'Bell'): E[k] = ex(k)
    E['soko4'] = (Ev(dump['soko_done'][3], INF) if len(dump['soko_done']) >= 4 else Ev(None, INF)) if dump else NOEV
    E['gift'] = (Ev(min(dump['gifts']), INF) if dump['gifts'] else Ev(None, INF)) if dump else NOEV
    wl = dump['wishes'] if dump else []
    def wish(rx):
        ts = [t for t, s in wl if rx in s]
        return Ev(min(ts) if ts else None, INF) if dump else NOEV
    E['wish'] = (Ev(wl[0][0], INF) if wl else Ev(None, INF)) if dump else NOEV
    E['markerwish'] = wish('magic marker')
    arc = Ev(0, INF) if g['role'] == 'Arc' else Ev(None, INF)
    E['pickaxe'] = combine(msg('digtool'), msg('dig_apply'), arc)
    E['dig'] = combine(E['pickaxe'], msg('wdig'))
    pbag = Ev(dump['P'], INF) if dump and dump.get('Pkind') == 'bag' and 'P' in dump else Ev(None, INF)
    E['bag'] = combine(msg('bag'), pbag, wish('bag of holding'))
    E['marker'] = combine(msg('marker'), E['markerwish'])
    pamu = Ev(dump['P'], INF) if dump and dump.get('Pkind') == 'amulet' and 'P' in dump else Ev(None, INF)
    E['refl'] = combine(msg('refl'), pamu, wish('reflection'), wish('silver dragon'))
    for k, n in (('blindfold', 'blindfold'), ('lev', 'lev'), ('speedb', 'speedb'), ('uhorn', 'uhorn'), ('tainted', 'tainted'), ('write', 'write'),
                 ('blank', 'blank'), ('holy', 'holy'), ('sacr', 'sacrifice'), ('pray', 'pray'), ('altar_seen', 'altar_seen'), ('altar_drop', 'altar_drop'),
                 ('telepathy', 'telepathy'), ('blind_on', 'blind_on'), ('fireres', 'fireres'), ('coldres', 'coldres')):
        E[k] = msg(n)
    E['wishmark'] = E['marker']
    E['medaid'] = combine(E['refl'], E['blindfold'], E['lev'])
    pr = g['lists'].get('prot')
    E['prot'] = Ev(min(p[0] for p in pr), Tc) if pr else Ev(None, Tc)
    h = heist.get(g['key'])
    E['heist'] = Ev(h['t0'], Tc) if h else Ev(None, Tc)
    E['camp'] = Ev(camp[g['key']], Tc) if g['key'] in camp else Ev(None, Tc)
    th = theft.get(g['key'])
    E['theft'] = Ev(th['t'], Tc) if th else Ev(None, Tc)
    cr = cred.get(g['key'])
    E['credit'] = Ev(cr['t_first'], Tc) if cr else Ev(None, Tc)
    dep = {int(k): v for k, v in g['depth'].items()}
    for th_ in (5, 10, 14):
        ts = [v for d, v in dep.items() if d >= th_]
        E['d%d' % th_] = Ev(min(ts) if ts else None, Tc)
    cl = ov.get('castle')
    E['castle'] = Ev(dep.get(cl), Tc) if cl else NOEV
    return E


for g in G:
    g['E'] = build(g)


def known_first(e):
    """The event's first turn is known (exact, or seen inside the unbroken recording)."""
    return e.t is not None and e.t <= e.lim


def pair(games, en, ac):
    """Both tables for one enabler -> activity pair.  Inclusion never depends on the order itself:
    (a) a game counts if its activity's first turn is known and the enabler's recording (or exact list) covers everything up to that turn;
        the enabler is 'already in hand' if seen at or before it.  lower_bound: all games with a known activity turn, enabler seen before it.
    (b) a game counts if the enabler's first turn is known and the activity's record covers up to 2,000 turns past it."""
    first = []; act_first = []; gaps_e = []; gaps_a = []; never = 0; lb_k = lb_n = 0
    for g in games:
        E, A = g['E'][en], g['E'][ac]
        if not known_first(A): continue
        lb_n += 1
        if E.t is not None and E.t <= A.t: lb_k += 1
        if E.lim < A.t: continue
        if E.t is not None and E.t <= A.t: first.append(g); gaps_e.append(A.t - E.t)
        else:
            act_first.append(g)
            if E.t is None: never += 1
            else: gaps_a.append(E.t - A.t)
    n = len(first) + len(act_first)
    t1 = dict(decided_games_with_activity=n, enabler_already=pct(len(first), n) if n else None,
              gap_enabler_to_activity=quart(gaps_e), activity_without_enabler_yet=pct(len(act_first), n) if n else None,
              of_which_enabler_never_seen=never, gap_activity_to_enabler=quart(gaps_a),
              lower_bound_enabler_seen_before=pct(lb_k, lb_n) if lb_n else None)
    before = within = later = 0
    gb = []
    for g in games:
        E, A = g['E'][en], g['E'][ac]
        if not known_first(E): continue
        if A.lim < E.t + SOON and not (A.t is not None and A.t <= A.lim and A.t < E.t + SOON): continue
        if A.t is not None and A.t <= E.t and A.t <= A.lim: before += 1
        elif A.t is not None and A.t <= E.t + SOON and A.t <= A.lim: within += 1; gb.append(A.t - E.t)
        elif A.lim >= E.t + SOON and (A.t is None or A.t > E.t + SOON): later += 1
    m = before + within + later
    t2 = dict(games_with_enabler=m, activity_before=pct(before, m) if m else None, within_2000_after=pct(within, m) if m else None,
              later_or_never=pct(later, m) if m else None, gap_when_within=quart(gb))
    return dict(table_activity=t1, table_enabler=t2)


GROUPS = {'ascended': lambda g: g['group'] == 'ascended', 'near': lambda g: g['group'] == 'near',
          'strong': lambda g: g['group'] in ('ascended', 'near'), 'ordinary': lambda g: g['group'] == 'ordinary'}

PAIRS = [
    ('luckstone', 'E', 'sacr', 'Mines End luckstone -> first sacrifice at an altar'),
    ('luckstone', 'E', 'camp', 'Mines End luckstone -> start of an altar camp (an altar with 4+ offerings)'),
    ('luckstone', 'E', 'gift', 'Mines End luckstone -> first artifact gift'),
    ('luckstone', 'E', 'pray', 'Mines End luckstone -> first prayer'),
    ('bag', 'bag', 'theft', 'bag or sack -> first pet theft from a shop'),
    ('bag', 'bag', 'credit', 'bag or sack -> first shop credit trick'),
    ('bag', 'bag', 'heist', 'bag or sack -> first vault heist'),
    ('bag', 'bag', 'prot', 'bag or sack -> first protection purchase'),
    ('pickaxe', 'pickaxe', 'heist', 'pick-axe or mattock -> first vault heist'),
    ('dig', 'dig', 'heist', 'any digging tool (incl. wand) -> first vault heist'),
    ('dig', 'dig', 'Croesus', 'any digging tool -> Fort Ludios (Croesus killed)'),
    ('pickaxe', 'pickaxe', 'T', 'pick-axe -> reaching Minetown'),
    ('heist', 'heist', 'prot', 'vault gold -> first protection purchase'),
    ('uhorn', 'uhorn', 'tainted', 'unicorn horn -> eating tainted meat (an accident)'),
    ('refl', 'refl', 'Med', 'reflection -> killing Medusa'),
    ('blindfold', 'blindfold', 'Med', 'blindfold or towel -> killing Medusa'),
    ('lev', 'lev', 'Med', 'levitation item -> killing Medusa'),
    ('medaid', 'medaid', 'Med', 'any of reflection, blindfold, levitation -> killing Medusa'),
    ('marker', 'marker', 'write', 'magic marker -> first scroll written'),
    ('blank', 'blank', 'write', 'blank scrolls -> first scroll written'),
    ('marker', 'marker', 'Med', 'magic marker -> killing Medusa'),
    ('altar_seen', 'altar_seen', 'altar_drop', 'altar seen -> first drop-test on an altar'),
    ('altar_seen', 'altar_seen', 'sacr', 'altar seen -> first sacrifice'),
    ('speedb', 'speedb', 'Q', 'speed boots -> entering the Quest'),
    ('lev', 'lev', 'Q', 'levitation item -> entering the Quest'),
    ('speedb', 'speedb', 'castle', 'speed boots -> reaching the Castle'),
    ('lev', 'lev', 'castle', 'levitation item -> reaching the Castle'),
    ('fireres', 'fireres', 'Gom', 'fire resistance gained -> entering Gehennom'),
    ('telepathy', 'telepathy', 'blind_on', 'telepathy gained -> first time blinding yourself'),
    ('prot', 'prot', 'd10', 'priest protection -> first Dlvl 10'),
    ('prot', 'prot', 'd14', 'priest protection -> first Dlvl 14'),
    ('prot', 'prot', 'Med', 'priest protection -> killing Medusa'),
    ('prot', 'prot', 'Q', 'priest protection -> entering the Quest'),
    ('prot', 'prot', 'Gom', 'priest protection -> entering Gehennom'),
]

res = dict(n_games={k: sum(1 for g in G if f(g)) for k, f in GROUPS.items()}, pairs={})
res['n_start_covered'] = {k: sum(1 for g in G if f(g) and g['Tc'] >= 0) for k, f in GROUPS.items()}
res['n_with_dumplog'] = {k: sum(1 for g in G if f(g) and g['dump']) for k, f in GROUPS.items()}
for name, en, ac, label in PAIRS:
    r = dict(label=label)
    for gk, f in GROUPS.items():
        gs = [g for g in G if f(g)]
        if gk == 'ordinary' and (en in ('E', 'P', 'Excalibur') or ac in ('Med', 'Q', 'Gom', 'Croesus', 'gift', 'T', 'castle', 'heist', 'theft', 'credit', 'camp')):
            continue
        r[gk] = pair(gs, en, ac)
    res['pairs'][name + '>' + ac] = r

# ---- protection money: the order of what came before the first purchase
SEQ = {'M': 'Mines', 'T': 'Minetown', 'S': 'Sokoban', 'E': 'luckstone', 'heist': 'vault gold', 'pickaxe': 'pick-axe', 'bag': 'bag', 'd10': 'Dlvl 10'}


def resolved(g, keys, at):
    """Every key event is known up to turn `at`: seen by then, or its record shows it absent until then."""
    return all((g['E'][k].t is not None and g['E'][k].t <= at) or g['E'][k].lim >= at for k in keys)


def route(g, P):
    E = g['E']; t = P.t
    if E['M'].t is not None and t < E['M'].t: return 'bought before entering the Mines (a main-dungeon temple)'
    T = E['T'].t
    if T is not None and t - T <= 1000: return 'bought on the first Minetown visit (within 1,000 turns of arriving)'
    had = lambda k: E[k].t is not None and E[k].t <= t
    if had('heist'): return 'bought on a later visit, after robbing a vault'
    if had('pickaxe'): return 'bought on a later visit, digging tool in hand, no vault seen'
    return 'bought on a later visit, no vault and no digging tool seen'


prot = {}
for gk in ('ascended', 'near', 'strong', 'ordinary'):
    gs = [g for g in G if GROUPS[gk](g)]
    keys = ['M', 'T', 'S', 'E', 'heist', 'pickaxe'] if gk != 'ordinary' else ['heist', 'pickaxe']
    dec = [g for g in gs if g['E']['prot'].t is not None and g['E']['prot'].t <= g['Tc'] and resolved(g, keys, g['E']['prot'].t)]
    n = len(dec); c = collections.Counter(); ro = collections.Counter(); before = collections.Counter()
    for g in dec:
        P = g['E']['prot']
        ev = sorted((g['E'][k].t, k) for k in keys if g['E'][k].t is not None and g['E'][k].t <= P.t)
        c[' > '.join([SEQ[k] for t, k in ev if k in ('T', 'S', 'E', 'heist', 'pickaxe')] + ['PROTECTION'])] += 1
        ro[route(g, P)] += 1
        for t, k in ev: before[SEQ[k]] += 1
    prot[gk] = dict(decided_games=n, orders=[dict(order=o, games=v, pct=round(100 * v / n, 1)) for o, v in c.most_common(8)] if n else [],
                    routes=[dict(route=o, games=v, pct=round(100 * v / n, 1)) for o, v in ro.most_common()] if n else [],
                    had_before_first_purchase={k: pct(v, n) for k, v in before.items()} if n else {})
    rows = [g['lists']['prot'][0] for g in dec]
    prot[gk]['first_purchase_in_unbroken_recording'] = dict(n=len(rows), turn=quart([r[0] for r in rows]), xl=quart([r[2] for r in rows if r[2]]),
                                                            dlvl=quart([r[1] for r in rows if r[1]]), gold_on_status_line=quart([r[3] for r in rows if r[3] is not None]))
    gaps = [g['E']['prot'].t - g['E']['T'].t for g in dec if g['E']['T'].t is not None]
    prot[gk]['first_purchase_minus_first_minetown_arrival'] = dict(n=len(gaps), turns=quart(gaps))
    loc = collections.Counter()
    for g in gs:
        ov = g['ov'] or {}
        if not g['lists'].get('prot') or not ov: continue
        d = g['lists']['prot'][0][1]
        mt = ov.get('minetown'); mains = ov.get('main_temples', [])
        a = d == mt; b = d in mains
        loc['Minetown' if a and not b else 'main-dungeon temple' if b and not a else 'both levels have a temple' if a and b else 'other'] += 1
    prot[gk]['where_first_purchase_seen_any_recording'] = dict(loc)
    allp = [p for g in gs for p in g['lists'].get('prot', []) if p[2]]
    bands = collections.Counter()
    for p in allp: bands['XL %s' % ('1-5' if p[2] <= 5 else '6-8' if p[2] <= 8 else '9-11' if p[2] <= 11 else '12-14' if p[2] <= 14 else '15+')] += 1
    prot[gk]['recorded_purchases_by_xl'] = dict(bands)
    prot[gk]['recorded_purchases_per_buyer'] = quart([len(g['lists']['prot']) for g in gs if g['lists'].get('prot')])
    # the gold: what else was in hand before the first purchase; depth reached
    prot[gk]['dlvl10_before_first_purchase'] = pct(sum(1 for g in dec if g['E']['d10'].t is not None and g['E']['d10'].t <= g['E']['prot'].t), n) if n else None
res['protection'] = prot

# ---- exact-event facts (dumplog; strong players): Excalibur, wishes, Sokoban prize
ex = {}
for gk in ('ascended', 'near', 'strong'):
    gs = [g for g in G if GROUPS[gk](g) and g['dump']]
    d = {}
    xs = [g for g in gs if 'Excalibur' in g['dump']]
    d['games'] = len(gs)
    d['excalibur'] = dict(games=len(xs), roles=dict(collections.Counter(g['role'] for g in xs)), turn=quart([g['dump']['Excalibur'] for g in xs]))
    for k, lab in (('T', 'Minetown'), ('S', 'Sokoban entry'), ('P', 'Sokoban prize'), ('E', 'luckstone'), ('Med', 'Medusa'), ('Q', 'Quest entry')):
        both = [g for g in xs if k in g['dump']]
        d['excalibur'][lab] = dict(before=pct(sum(1 for g in both if g['dump']['Excalibur'] < g['dump'][k]), len(both)) if both else None,
                                   gap_to=quart([g['dump'][k] - g['dump']['Excalibur'] for g in both]))
    w = [g for g in gs if g['dump']['wishes']]
    mw = [g for g in w if any('magic marker' in s_ for t_, s_ in g['dump']['wishes'])]
    d['wishes'] = dict(games_with_a_wish=len(w), first_wish_turn=quart([g['dump']['wishes'][0][0] for g in w]),
                       marker_wished=pct(len(mw), len(w)) if w else None,
                       first_marker_wish_turn=quart([min(t_ for t_, s_ in g['dump']['wishes'] if 'magic marker' in s_) for g in mw]),
                       first_wish_is_marker=pct(sum(1 for g in mw if 'magic marker' in g['dump']['wishes'][0][1]), len(w)) if w else None,
                       marker_wish_before_medusa=pct(sum(1 for g in mw if 'Med' in g['dump'] and min(t_ for t_, s_ in g['dump']['wishes'] if 'magic marker' in s_) < g['dump']['Med']), sum(1 for g in mw if 'Med' in g['dump'])) if mw else None,
                       first_wish_before_medusa=pct(sum(1 for g in w if 'Med' in g['dump'] and g['dump']['wishes'][0][0] < g['dump']['Med']), sum(1 for g in w if 'Med' in g['dump'])) if w else None)
    pz = [g for g in gs if 'P' in g['dump']]
    d['sokoban_prize'] = dict(games=len(pz), bag=pct(sum(1 for g in pz if g['dump'].get('Pkind') == 'bag'), len(pz)) if pz else None)
    for kind in ('bag', 'amulet'):
        z = [g for g in pz if g['dump'].get('Pkind') == kind]
        d['sokoban_prize'][kind + '_turn'] = quart([g['dump']['P'] for g in z])
        d['sokoban_prize'][kind + '_before_minetown'] = pct(sum(1 for g in z if 'T' in g['dump'] and g['dump']['P'] < g['dump']['T']), sum(1 for g in z if 'T' in g['dump'])) if z else None
    ex[gk] = d
res['exact_events'] = ex

# ---- who has the enabler at all, and when (exact where possible)
timing = {}
for gk in ('ascended', 'near', 'ordinary'):
    gs = [g for g in G if GROUPS[gk](g)]
    row = {}
    for k in ('pickaxe', 'dig', 'bag', 'marker', 'refl', 'uhorn', 'heist', 'prot', 'theft', 'sacr', 'gift', 'E', 'P', 'Excalibur', 'Med', 'Q', 'M', 'T', 'S'):
        ts = [g['E'][k].t for g in gs if g['E'][k].t is not None and (g['E'][k].lim == INF or g['Tc'] >= g['E'][k].t)]
        if ts: row[k] = dict(n=len(ts), turn=quart(ts))
    timing[gk] = row
res['timing_true_first'] = timing

# bag source and digging tools among strong
src = collections.Counter(); arcn = 0
for g in G:
    if g['group'] == 'ordinary' or not g['dump']: continue
    if g['dump'].get('Pkind') == 'bag': src['Sokoban bag of holding prize'] += 1
    if 'bag' in g['first']: src['bag seen in messages'] += 1
res['bag_sources_strong_dumplog'] = dict(src)

# by role: pick-axe in hand before the first vault heist; protection buyers
rolesplit = {}
for gk in ('strong',):
    gs = [g for g in G if GROUPS[gk](g)]
    byrole = collections.defaultdict(list)
    for g in gs: byrole[g['role']].append(g)
    rolesplit['pickaxe_to_heist_by_arc'] = {'Arc': pair(byrole['Arc'], 'dig', 'heist'), 'other roles': pair([g for g in gs if g['role'] != 'Arc'], 'dig', 'heist')}
    rolesplit['luckstone_to_sacr_by_role_class'] = {}
res['by_role'] = rolesplit

json.dump(res, open(OUTJ, 'w'), indent=1)


# ---- markdown
def fq(q): return '%s (%s to %s)' % (q[1], q[0], q[2]) if q else 'n/a'
def fp(p): return '%s%% [%d-%d] (%d/%d)' % (p['pct'], p['ci90'][0], p['ci90'][1], p['k'], p['n']) if p and p['n'] else 'n/a'
L = ['# Enabler -> activity orderings', '',
     'Per-game first events: exact turns from the dumplog Major events (strong players: ascenders and near-ascenders), late bounds from the message tables (recordings are partial). `tools/ordering_scan.py` (minisforum) and `tools/ordering_analyze.py`. Cohort: games of 1,000+ turns, capped accounts left out.', '',
     'Games: ' + ', '.join('%s %d (%d recorded from the start, %d with a dumplog)' % (k, res['n_games'][k], res['n_start_covered'][k], res['n_with_dumplog'][k]) for k in GROUPS) + '.', '',
     'Caveats: (1) the protection routes use games whose first purchase falls inside the unbroken recording from the start, so late buyers are missing and the first-visit share is an upper bound; the full-population timing is in data/protbuy-summary.md (Kaplan-Meier first purchase turn 17,600, 87% of ascenders hold priest points at the end, and the first Minetown arrival is at turn 3,500). (2) vault heists are the ledger detector (a 2x2 box of gold pickups), a lower bound; the "no vault seen" routes may include unseen heists. (3) Only Archeologists start with a pick-axe (u_init.c); dwarvish characters of other roles do not. (4) Enablers are timed at first appearance in the pack under the identified name or first effect message, so a late bound. (5) Pairs where the enabler is seen in 75% or more of decided games are called WAITS, 25% or less DOES NOT WAIT.', '',
     'Method: an order is decided only when the recording rules out an unseen earlier event; shares are of decided games, intervals are 90% Wilson. Gap = turns between the two first events, median (quartiles).', '',
     '## 1. Protection money: what comes before the first purchase', '']
for gk in ('ascended', 'near', 'strong', 'ordinary'):
    p = prot[gk]
    L.append('**%s**: %d games where the first purchase is seen inside the unbroken recording from the start and the listed events are resolved.' % (gk, p['decided_games']))
    for o in p['routes']: L.append('- route: %s%% (%d) %s' % (o['pct'], o['games'], o['route']))
    for o in p['orders']: L.append('- order: %s%% (%d) %s' % (o['pct'], o['games'], o['order']))
    L.append('- already had before the first purchase: ' + ', '.join('%s %s' % (k, fp(v)) for k, v in p['had_before_first_purchase'].items()))
    f = p['first_purchase_in_unbroken_recording']
    L.append('- first purchase (n=%d): turn %s, XL %s, Dlvl %s, gold on the status line %s; Dlvl 10 already reached %s' % (f['n'], fq(f['turn']), fq(f['xl']), fq(f['dlvl']), fq(f['gold_on_status_line']), fp(p['dlvl10_before_first_purchase'])))
    m = p['first_purchase_minus_first_minetown_arrival']
    if m['n']: L.append('- first purchase minus first Minetown arrival (n=%d): %s turns' % (m['n'], fq(m['turns'])))
    L.append('- where the first purchase was seen (any recording): %s; all recorded purchases by XL: %s; purchases per buyer on tape: %s' % (p['where_first_purchase_seen_any_recording'], p['recorded_purchases_by_xl'], fq(p['recorded_purchases_per_buyer'])))
    L.append('')
def verdict(a):
    p = a['table_activity']['enabler_already']
    if not p or p['n'] < 10: return 'too few decided games'
    return 'WAITS (enabler first in 75% or more)' if p['pct'] >= 75 else 'DOES NOT WAIT (enabler first in 25% or less)' if p['pct'] <= 25 else 'MIXED'
HEAD = ['## 0. One line per pair (strong players; ordinary where data allow)', '']
for key, r in res['pairs'].items():
    st = r['strong']; o = r.get('ordinary')
    line = '- %s: enabler already in hand at the first activity in %s over %d decided games, gap %s turns: %s' % (r['label'], fp(st['table_activity']['enabler_already']), st['table_activity']['decided_games_with_activity'], fq(st['table_activity']['gap_enabler_to_activity']), verdict(st))
    if o and o['table_activity']['enabler_already'] and o['table_activity']['decided_games_with_activity'] >= 10:
        sp, op = st['table_activity']['enabler_already'], o['table_activity']['enabler_already']
        line += '; ordinary %s (%s)' % (fp(op), 'NOT DIFFERENT' if not (sp['ci90'][1] < op['ci90'][0] or op['ci90'][1] < sp['ci90'][0]) else 'DIFFERENT')
    HEAD.append(line)
HEAD.append('')
L[L.index('## 1. Protection money: what comes before the first purchase'):L.index('## 1. Protection money: what comes before the first purchase')] = HEAD
L += ['## 2. Pairs', '', 'For each pair: (a) of decided games that did the activity, the share where the enabler was already in hand at the first activity, the gap, and the share that did the activity first; (b) of games that got the enabler, the share where the activity came before it, within 2,000 turns after, or later or never.', '']
for key, r in res['pairs'].items():
    L.append('### ' + r['label'])
    for gk in GROUPS:
        if gk not in r: continue
        a, b = r[gk]['table_activity'], r[gk]['table_enabler']
        L.append('- %s: (a) %d decided games did it: enabler already %s (lower bound over all games with a known activity turn: %s), gap %s; activity first %s (enabler never seen in %d), activity-to-enabler gap %s. (b) %d got the enabler: activity before %s, within 2,000 after %s, later or never %s; gap when soon %s' % (
            gk, a['decided_games_with_activity'], fp(a['enabler_already']), fp(a['lower_bound_enabler_seen_before']), fq(a['gap_enabler_to_activity']), fp(a['activity_without_enabler_yet']), a['of_which_enabler_never_seen'],
            fq(a['gap_activity_to_enabler']), b['games_with_enabler'], fp(b['activity_before']), fp(b['within_2000_after']), fp(b['later_or_never']), fq(b['gap_when_within'])))
    L.append('')
L += ['## 3. When the enablers and activities first happen (true firsts only: exact, or seen inside the unbroken recording)', '']
for gk, row in timing.items():
    L.append('- %s: ' % gk + '; '.join('%s n=%d median %s' % (k, v['n'], v['turn'][1]) for k, v in row.items()))
L += ['', '## 3b. Exact events (dumplog)', '', '```', json.dumps(res['exact_events']['strong'], indent=1), '```']
L += ['', '## 4. Digging tool before the first vault heist, Archeologists against the rest (strong)', '', '```', json.dumps(rolesplit['pickaxe_to_heist_by_arc'], indent=1)[:3000], '```', '']
open(OUTM, 'w').write('\n'.join(L) + '\n')
print('ok', len(G), 'games')
