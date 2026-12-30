#!/usr/bin/env python3
"""Analysis half of tools/petpeaceful_scan.py.

    python3 tools/petpeaceful_scan.py analyze OUT.json data/petpeaceful-summary.json data/petpeaceful-summary.md
"""
import collections, json, math, os, random, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from theft_analysis import cat_slot            # item classes of the theft chapter
import petpeaceful_scan as ps

BOOT = 1000
PEACEFUL = ('P_tracked', 'P_rule', 'P_race')      # peaceful at the kill, by evidence or by rule
LIKELY = ('P_species',)
HOSTILE = ('H_tracked', 'H_rule', 'H_angry')
CLASSES = ('P_tracked', 'P_rule', 'P_race', 'P_species', 'A_angered', 'H_tracked', 'H_angry', 'H_rule', 'U')
CLASS_NAME = {'P_tracked': 'peaceful: swapped with that monster before', 'P_rule': 'peaceful: always-peaceful species', 'P_race': 'peaceful: kept peaceful by the hero\'s race',
              'P_species': 'likely peaceful: species seen peaceful on the level', 'A_angered': 'angered by the hero 60 turns or less before',
              'H_tracked': 'hostile: it attacked the hero or he attacked it', 'H_angry': 'hostile: angered earlier', 'H_rule': 'hostile: alignment, race or species rule',
              'U': 'unknown'}
OWN_GEAR = re.compile(r'\((?:in quiver|at the ready|alternate weapon|weapon in|wielded|being worn|in quiver pouch)')
TURN_BANDS = [(0, 2000, '0-2k'), (2000, 5000, '2-5k'), (5000, 15000, '5-15k'), (15000, 30000, '15-30k'), (30000, 10 ** 9, '30k+')]
DLVL_BANDS = [(1, 4, 'Dlvl 1-4'), (5, 9, 'Dlvl 5-9'), (10, 24, 'Dlvl 10-24'), (25, 999, 'Dlvl 25+')]


def band(v, bands):
    for a, b, n in bands:
        if v is not None and a <= v <= b:
            return n
    return 'other'


# ------------------------------------------------------------------ cohort
def dedupe(g):
    """events seen in two overlapping pieces of one game counted once: per (kind, turn, species) keep the piece with the most of them
    (and, on a tie, the one with a located victim)"""
    by = collections.defaultdict(lambda: collections.defaultdict(list))
    for e in g['events']:
        by[(e['k'], e['t'], e.get('sp', e.get('vid', '')) if e['k'] != 'pn' else (e['vid'], e.get('piece')))][e['piece']].append(e)
    out = []
    for key, pcs in by.items():
        best = max(pcs.values(), key=lambda L: (len(L), sum(1 for e in L if e.get('vpos'))))
        out.extend(best)
    return out


def load(inf):
    D = json.load(open(inf))
    games = D['games']
    for g in games:
        g['ev'] = dedupe(g)
        g['petkills'] = [e for e in g['ev'] if e['k'] == 'petkill']
        for e in g['petkills']:
            e['acct'] = g['name']
    return D, games


def cohorts(games):
    return collections.OrderedDict([
        ('strong', [g for g in games if g['kind'] == 'strong']),
        ('ordinary', [g for g in games if g['kind'] == 'ordinary' and not g['capped']]),
        ('ordinary_with_capped', [g for g in games if g['kind'] == 'ordinary']),
    ])


# ------------------------------------------------------------------ statistics
def boot_ratio(units, n=BOOT, seed=7, scale=1.0):
    """units: list of (account, num, den).  ratio sum(num)/sum(den) * scale with the 5th-95th percentile over account resamples"""
    by = collections.defaultdict(lambda: [0, 0])
    for a, num, den in units:
        by[a][0] += num; by[a][1] += den
    ac = list(by)
    tn = sum(v[0] for v in by.values()); td = sum(v[1] for v in by.values())
    if not ac or td == 0:
        return None
    rnd = random.Random(seed)
    vals = []
    for _ in range(n):
        a = b = 0
        for _ in ac:
            v = by[ac[rnd.randrange(len(ac))]]
            a += v[0]; b += v[1]
        if b:
            vals.append(scale * a / b)
    vals.sort()
    return [round(scale * tn / td, 3), round(vals[int(len(vals) * .05)], 3), round(vals[min(len(vals) - 1, int(len(vals) * .95))], 3), len(ac)]


def verdict(a, b):
    if not a or not b:
        return 'n/a'
    if a[2] >= b[1] and b[2] >= a[1]:
        return 'NOT DIFFERENT'
    return 'strong higher' if a[0] > b[0] else 'strong lower'


def fmt(iv, pct=False, d=1):
    if not iv:
        return 'n/a'
    f = (lambda x: '%.*f' % (d, x))
    return '%s (%s to %s)' % (f(iv[0]), f(iv[1]), f(iv[2]))


def acct_conc(items):
    """items: list of account names, one per event"""
    c = collections.Counter(items)
    n = sum(c.values())
    top = c.most_common(3)
    return dict(events=n, accounts=len(c), top1=round(100.0 * top[0][1] / n, 1) if n else None, top3=round(100.0 * sum(v for _, v in top) / n, 1) if n else None,
                top_account=top[0][0] if top else None)


# ------------------------------------------------------------------ pieces of the analysis
def is_loot_item(txt):
    return not OWN_GEAR.search(txt)


def item_class(txt):
    s = txt.lower()
    if re.search(r'gold piece', s):
        return 'gold'
    if re.search(r'mithril', s):
        return 'armor'
    c, slot = cat_slot(txt)
    return c


def loot_of(e):
    """pickups at the death square within the window that are not the hero's own gear; the classes they fall in"""
    items = [p for p in e['pick'] if is_loot_item(p[1])]
    return items


def per_game_rate(games, pred, scale=1000.0):
    """events per 1,000 observed turns: units (account, count, observed turns)"""
    return boot_ratio([(g['name'], sum(1 for e in g['petkills'] if pred(e)), g['observed']) for g in games], scale=scale)


def per_game_share(games, pred_game):
    return boot_ratio([(g['name'], 1 if pred_game(g) else 0, 1) for g in games], scale=100.0)


def shares_by_class(games):
    """share of pet kills in each class (pooled, account resampled)"""
    out = {}
    for c in CLASSES:
        out[c] = boot_ratio([(g['name'], sum(1 for e in g['petkills'] if e['cls'] == c), len(g['petkills'])) for g in games], scale=100.0)
    return out


def unknown_expected_peaceful(games, rules_cache={}):
    """for kills left unknown: the chance peace_minded() would have made the species peaceful (coaligned species only), with Luck-free alignment 10"""
    mon = {k.lower(): v for k, v in json.load(open(ps.MONFILE)).items()}
    exp = 0.0; n = 0; nomap = 0
    for g in games:
        for e in g['petkills']:
            if e['cls'] != 'U':
                continue
            m = mon.get(e['sp'])
            if m is None or ps.ALN.get(g['align0']) is None:
                nomap += 1
                continue
            n += 1
            p = (1 - 1 / 26.0) * (1 - 1 / (2.0 + abs(m['aln'])))
            exp += p
    return dict(unknown_with_table=n, expected_peaceful=round(exp, 1), no_table=nomap)


def stratify(games, keyf):
    d = collections.defaultdict(list)
    for g in games:
        d[keyf(g)].append(g)
    return d


def obs_in_band(g, a, b):
    """recorded turns of the game inside the turn band [a, b)"""
    iv = sorted((p['first_T'] or 0, p['last_T'] or 0) for p in g['pieces'])
    c = 0; cur = None
    merged = []
    for x, y in iv:
        if cur is None or x > cur[1]:
            if cur:
                merged.append(cur)
            cur = [x, y]
        else:
            cur[1] = max(cur[1], y)
    if cur:
        merged.append(cur)
    for x, y in merged:
        c += max(0, min(y, b) - max(x, a))
    return c


def main(inf, outj, outm):
    D, games = load(inf)
    C = cohorts(games)
    S = collections.OrderedDict()
    S['excluded'] = D['excluded']; S['capped_accounts'] = D['capped_accounts']
    S['definitions'] = dict(peaceful=PEACEFUL, likely=LIKELY, hostile=HOSTILE, window=ps.WINDOW)

    # ---- cohort overview
    ov = {}
    for cn, gs in C.items():
        pk = [e for g in gs for e in g['petkills']]
        hk = [e for g in gs for e in g['ev'] if e['k'] == 'herokill']
        ov[cn] = dict(games=len(gs), accounts=len({g['name'] for g in gs}), observed_turns=sum(g['observed'] for g in gs), game_turns=sum(g['turns'] for g in gs),
                      games_with_highlighted_pet=sum(1 for g in gs if g['hl_seen']), pet_visible_turns=sum(g['petsec'] for g in gs),
                      pet_kills=len(pk), hero_kills=len(hk), tracked_kills=sum(1 for e in pk if e.get('vpos')),
                      killer_named_pet=sum(1 for e in pk if e.get('att_pet')), killer_named=sum(1 for e in pk if e.get('att')),
                      median_game_turns=statistics.median([g['turns'] for g in gs]) if gs else None)
    S['overview'] = ov

    # ---- pet kills: rates and classes
    rates = {}
    for cn, gs in C.items():
        r = {}
        r['pet_kills_per_1000_turns'] = per_game_rate(gs, lambda e: True)
        r['hero_kills_per_1000_turns'] = boot_ratio([(g['name'], sum(1 for e in g['ev'] if e['k'] == 'herokill'), g['observed']) for g in gs], scale=1000.0)
        r['pet_kill_share_of_kills'] = boot_ratio([(g['name'], len(g['petkills']), len(g['petkills']) + sum(1 for e in g['ev'] if e['k'] == 'herokill')) for g in gs], scale=100.0)
        hl = [g for g in gs if g['hl_seen']]
        r['pet_kills_per_1000_pet_visible_turns'] = boot_ratio([(g['name'], len(g['petkills']), g['petsec']) for g in hl], scale=1000.0)
        r['pet_visible_share_of_observed'] = boot_ratio([(g['name'], g['petsec'], g['observed']) for g in hl], scale=100.0)
        r['games_with_pet_kill'] = per_game_share(gs, lambda g: len(g['petkills']) > 0)
        r['classes'] = shares_by_class(gs)
        r['class_counts'] = {c: sum(1 for g in gs for e in g['petkills'] if e['cls'] == c) for c in CLASSES}
        r['peaceful_confident_share'] = boot_ratio([(g['name'], sum(1 for e in g['petkills'] if e['cls'] in PEACEFUL), len(g['petkills'])) for g in gs], scale=100.0)
        r['peaceful_or_likely_share'] = boot_ratio([(g['name'], sum(1 for e in g['petkills'] if e['cls'] in PEACEFUL + LIKELY), len(g['petkills'])) for g in gs], scale=100.0)
        r['angered_share'] = boot_ratio([(g['name'], sum(1 for e in g['petkills'] if e['cls'] == 'A_angered'), len(g['petkills'])) for g in gs], scale=100.0)
        r['hostile_share'] = boot_ratio([(g['name'], sum(1 for e in g['petkills'] if e['cls'] in HOSTILE), len(g['petkills'])) for g in gs], scale=100.0)
        r['unknown_share'] = boot_ratio([(g['name'], sum(1 for e in g['petkills'] if e['cls'] == 'U'), len(g['petkills'])) for g in gs], scale=100.0)
        r['classified_share'] = boot_ratio([(g['name'], sum(1 for e in g['petkills'] if e['cls'] != 'U'), len(g['petkills'])) for g in gs], scale=100.0)
        r['peaceful_per_1000_turns'] = per_game_rate(gs, lambda e: e['cls'] in PEACEFUL)
        r['peaceful_or_likely_per_1000_turns'] = per_game_rate(gs, lambda e: e['cls'] in PEACEFUL + LIKELY)
        r['angered_per_1000_turns'] = per_game_rate(gs, lambda e: e['cls'] == 'A_angered')
        r['peaceful_or_angered_per_1000_turns'] = per_game_rate(gs, lambda e: e['cls'] in PEACEFUL + ('A_angered',))
        r['peaceful_per_1000_pet_visible_turns'] = boot_ratio([(g['name'], sum(1 for e in g['petkills'] if e['cls'] in PEACEFUL), g['petsec']) for g in hl], scale=1000.0)
        r['games_with_peaceful_pet_kill'] = per_game_share(gs, lambda g: any(e['cls'] in PEACEFUL for e in g['petkills']))
        r['games_with_peaceful_or_likely'] = per_game_share(gs, lambda g: any(e['cls'] in PEACEFUL + LIKELY for e in g['petkills']))
        r['games_with_angered'] = per_game_share(gs, lambda g: any(e['cls'] == 'A_angered' for e in g['petkills']))
        r['unknown_expected'] = unknown_expected_peaceful(gs)
        rates[cn] = r
    S['rates'] = rates
    for k in ('pet_kills_per_1000_turns', 'pet_kills_per_1000_pet_visible_turns', 'peaceful_per_1000_turns', 'peaceful_or_likely_per_1000_turns', 'angered_per_1000_turns', 'peaceful_or_angered_per_1000_turns',
              'peaceful_per_1000_pet_visible_turns', 'games_with_pet_kill', 'games_with_peaceful_pet_kill', 'games_with_peaceful_or_likely', 'games_with_angered', 'peaceful_confident_share',
              'peaceful_or_likely_share', 'angered_share', 'hostile_share', 'unknown_share', 'classified_share', 'pet_visible_share_of_observed', 'pet_kill_share_of_kills', 'hero_kills_per_1000_turns'):
        S.setdefault('verdicts', {})[k] = verdict(rates['strong'][k], rates['ordinary'][k])

    # ---- the hero's own kills of peaceful (angered) monsters, murder and pet murder
    hero = {}
    for cn, gs in C.items():
        h = {}
        h['hero_kills_angered_per_1000_turns'] = boot_ratio([(g['name'], sum(1 for e in g['ev'] if e['k'] == 'herokill' and e['angered']), g['observed']) for g in gs], scale=1000.0)
        h['hero_kills_angered_share_of_hero_kills'] = boot_ratio([(g['name'], sum(1 for e in g['ev'] if e['k'] == 'herokill' and e['angered']), sum(1 for e in g['ev'] if e['k'] == 'herokill')) for g in gs], scale=100.0)
        h['games_with_hero_kill_angered'] = per_game_share(gs, lambda g: any(e['k'] == 'herokill' and e['angered'] for e in g['ev']))
        for k in ('murderer', 'petmurder', 'hypocrite'):
            h[k + '_per_1000_turns'] = boot_ratio([(g['name'], sum(1 for e in g['ev'] if e['k'] == k), g['observed']) for g in gs], scale=1000.0)
            h['games_with_' + k] = per_game_share(gs, lambda g, k=k: any(e['k'] == k for e in g['ev']))
            h[k + '_count'] = sum(1 for g in gs for e in g['ev'] if e['k'] == k)
        h['hero_kills_angered_count'] = sum(1 for g in gs for e in g['ev'] if e['k'] == 'herokill' and e['angered'])
        h['pet_peaceful_over_hero_angered'] = round(sum(1 for g in gs for e in g['petkills'] if e['cls'] in PEACEFUL + ('A_angered',)) / max(1, h['hero_kills_angered_count']), 2)
        hero[cn] = h
    S['hero_own'] = hero
    for k in ('hero_kills_angered_per_1000_turns', 'hero_kills_angered_share_of_hero_kills', 'games_with_hero_kill_angered', 'murderer_per_1000_turns', 'petmurder_per_1000_turns'):
        S['verdicts'][k] = verdict(hero['strong'][k], hero['ordinary'][k])

    # ---- loot after a pet kill
    loot = {}
    for cn, gs in C.items():
        L = {}
        groups = collections.OrderedDict([('peaceful', (PEACEFUL, 999)), ('peaceful_or_likely', (PEACEFUL + LIKELY, 999)), ('angered', (('A_angered',), 999)),
                                          ('hostile_rule_or_tracked', (HOSTILE, 999)), ('hostile_dlvl_1_9', (HOSTILE, 9)), ('unknown', (('U',), 999))])
        for gname, (cl, dmax) in groups.items():
            ks = [(g['name'], e) for g in gs for e in g['petkills'] if e['cls'] in cl and e.get('vpos') and (e['d'] or 0) <= dmax]
            allk = [(g['name'], e) for g in gs for e in g['petkills'] if e['cls'] in cl and (e['d'] or 0) <= dmax]
            row = dict(kills=len(allk), located=len(ks))
            row['visited_within_20'] = boot_ratio([(a, 1 if e['visit'] is not None else 0, 1) for a, e in ks], scale=100.0)
            row['picked_up_within_20'] = boot_ratio([(a, 1 if loot_of(e) else 0, 1) for a, e in ks], scale=100.0)
            row['picked_up_non_gold_within_20'] = boot_ratio([(a, 1 if any(item_class(p[1]) != 'gold' for p in loot_of(e)) else 0, 1) for a, e in ks], scale=100.0)
            row['picked_up_given_visit'] = boot_ratio([(a, 1 if loot_of(e) else 0, 1) for a, e in ks if e['visit'] is not None], scale=100.0)
            vis = [e['visit'] for a, e in ks if e['visit'] is not None]
            pk = [min(p[0] for p in loot_of(e)) for a, e in ks if loot_of(e)]
            row['median_turns_to_visit'] = statistics.median(vis) if vis else None
            row['median_turns_to_first_pickup'] = statistics.median(pk) if pk else None
            row['saw_objects_here'] = boot_ratio([(a, 1 if e['seen'] else 0, 1) for a, e in ks if e['visit'] is not None], scale=100.0)
            cls = collections.Counter()
            for a, e in ks:
                for c in {item_class(p[1]) for p in loot_of(e)}:
                    cls[c] += 1
            row['item_classes_kills'] = dict(cls.most_common())
            L[gname] = row
        loot[cn] = L
    S['loot'] = loot
    for gname in ('peaceful', 'peaceful_or_likely', 'angered'):
        for k in ('visited_within_20', 'picked_up_within_20', 'picked_up_non_gold_within_20'):
            S['verdicts']['loot_%s_%s' % (gname, k)] = verdict(loot['strong'][gname][k], loot['ordinary'][gname][k])
    # control: peaceful against hostile within a cohort
    S['loot_control'] = {cn: dict(peaceful_vs_hostile_pickup=[loot[cn]['peaceful']['picked_up_within_20'], loot[cn]['hostile_rule_or_tracked']['picked_up_within_20']]) for cn in loot}

    # ---- the pattern: pet kills a peaceful (or one the hero angered) and the hero picks up at the square within 20 turns
    def pattern(e, cl):
        return e['cls'] in cl and e.get('vpos') and loot_of(e)
    pat = {}
    for cn, gs in C.items():
        P = {}
        for pname, cl in (('peaceful', PEACEFUL), ('peaceful_or_likely', PEACEFUL + LIKELY), ('peaceful_or_angered', PEACEFUL + ('A_angered',)), ('peaceful_likely_or_angered', PEACEFUL + LIKELY + ('A_angered',))):
            row = {}
            row['per_1000_observed_turns'] = per_game_rate(gs, lambda e, cl=cl: pattern(e, cl))
            row['per_1000_pet_visible_turns'] = boot_ratio([(g['name'], sum(1 for e in g['petkills'] if pattern(e, cl)), g['petsec']) for g in gs if g['hl_seen']], scale=1000.0)
            row['games_with'] = per_game_share(gs, lambda g, cl=cl: any(pattern(e, cl) for e in g['petkills']))
            row['events'] = sum(1 for g in gs for e in g['petkills'] if pattern(e, cl))
            row['events_per_game_with'] = None
            ct = collections.Counter(e['acct'] for g in gs for e in g['petkills'] if pattern(e, cl))
            row['games_with_n'] = sum(1 for g in gs if any(pattern(e, cl) for e in g['petkills']))
            row['concentration'] = acct_conc([e['acct'] for g in gs for e in g['petkills'] if pattern(e, cl)])
            # leave the top account out
            top = row['concentration']['top_account']
            g2 = [g for g in gs if g['name'] != top]
            row['per_1000_observed_turns_without_top_account'] = per_game_rate(g2, lambda e, cl=cl: pattern(e, cl))
            row['accounts_with_3_or_more'] = sum(1 for v in ct.values() if v >= 3)
            P[pname] = row
        pat[cn] = P
    S['pattern'] = pat
    for pname in ('peaceful', 'peaceful_or_likely', 'peaceful_or_angered', 'peaceful_likely_or_angered'):
        for k in ('per_1000_observed_turns', 'per_1000_pet_visible_turns', 'games_with'):
            S['verdicts']['pattern_%s_%s' % (pname, k)] = verdict(pat['strong'][pname][k], pat['ordinary'][pname][k])

    # ---- splits: stage (turn band), role, hero race, Dlvl band
    split = {}
    for cn in ('strong', 'ordinary'):
        gs = C[cn]
        sp = {}
        cl = PEACEFUL + ('A_angered',)
        tb = {}
        for a, b, nm in TURN_BANDS:
            units = []; pu = []
            for g in gs:
                o = obs_in_band(g, a, b)
                if not o:
                    continue
                k1 = sum(1 for e in g['petkills'] if e['cls'] in cl and a <= e['t'] < b)
                k2 = sum(1 for e in g['petkills'] if pattern(e, cl) and a <= e['t'] < b)
                units.append((g['name'], k1, o)); pu.append((g['name'], k2, o))
            tb[nm] = dict(peaceful_or_angered_kills_per_1000_turns=boot_ratio(units, scale=1000.0), pattern_per_1000_turns=boot_ratio(pu, scale=1000.0),
                          accounts=len({u[0] for u in units}), observed_turns=sum(u[2] for u in units))
        sp['by_turn_band'] = tb
        db = {}
        for a, b, nm in DLVL_BANDS:
            ks = [e for g in gs for e in g['petkills'] if band(e['d'], [(a, b, nm)]) == nm]
            db[nm] = dict(pet_kills=len(ks), peaceful_or_angered=sum(1 for e in ks if e['cls'] in cl), classes={c: sum(1 for e in ks if e['cls'] == c) for c in CLASSES},
                          pattern=sum(1 for e in ks if pattern(e, cl)))
        sp['by_dlvl_band'] = db
        roles = collections.OrderedDict()
        for role, rg in sorted(stratify(gs, lambda g: g['role']).items(), key=lambda kv: -len(kv[1])):
            roles[role] = dict(games=len(rg), accounts=len({g['name'] for g in rg}), observed_turns=sum(g['observed'] for g in rg),
                               pet_kills=sum(len(g['petkills']) for g in rg),
                               peaceful_or_angered_kills=sum(1 for g in rg for e in g['petkills'] if e['cls'] in cl),
                               pattern=sum(1 for g in rg for e in g['petkills'] if pattern(e, cl)),
                               pattern_per_1000_turns=boot_ratio([(g['name'], sum(1 for e in g['petkills'] if pattern(e, cl)), g['observed']) for g in rg], scale=1000.0))
        sp['by_role'] = roles
        races = collections.OrderedDict()
        for race, rg in sorted(stratify(gs, lambda g: g['race']).items(), key=lambda kv: -len(kv[1])):
            races[race] = dict(games=len(rg), accounts=len({g['name'] for g in rg}), observed_turns=sum(g['observed'] for g in rg), pet_kills=sum(len(g['petkills']) for g in rg),
                               peaceful_kills=sum(1 for g in rg for e in g['petkills'] if e['cls'] in PEACEFUL),
                               peaceful_or_angered_kills=sum(1 for g in rg for e in g['petkills'] if e['cls'] in cl), pattern=sum(1 for g in rg for e in g['petkills'] if pattern(e, cl)),
                               pattern_per_1000_turns=boot_ratio([(g['name'], sum(1 for e in g['petkills'] if pattern(e, cl)), g['observed']) for g in rg], scale=1000.0))
        sp['by_race'] = races
        split[cn] = sp
    S['splits'] = split
    # the same rates without gnome and dwarf heroes, whose race keeps the Mines peaceful
    nr = {}
    for cn in ('strong', 'ordinary'):
        gs = [g for g in C[cn] if g['race'] not in ('Gno', 'Dwa')]
        cl = PEACEFUL + ('A_angered',)
        nr[cn] = dict(games=len(gs), peaceful_per_1000_turns=per_game_rate(gs, lambda e: e['cls'] in PEACEFUL),
                      peaceful_or_angered_per_1000_turns=per_game_rate(gs, lambda e: e['cls'] in cl), pattern_per_1000_turns=per_game_rate(gs, lambda e: pattern(e, cl)),
                      pattern_games=per_game_share(gs, lambda g: any(pattern(e, cl) for e in g['petkills'])))
    S['non_gnome_dwarf'] = nr
    for k in ('peaceful_per_1000_turns', 'peaceful_or_angered_per_1000_turns', 'pattern_per_1000_turns', 'pattern_games'):
        S['verdicts']['nongd_' + k] = verdict(nr['strong'][k], nr['ordinary'][k])

    # ---- species and items
    sc = {}
    for cn in ('strong', 'ordinary'):
        gs = C[cn]
        cl = PEACEFUL + LIKELY + ('A_angered',)
        spc = collections.Counter(e['sp'] for g in gs for e in g['petkills'] if e['cls'] in cl)
        spl = collections.Counter(e['sp'] for g in gs for e in g['petkills'] if pattern(e, cl))
        items = collections.Counter(); cats = collections.Counter(); notable = collections.Counter()
        for g in gs:
            for e in g['petkills']:
                if pattern(e, cl):
                    for p in loot_of(e):
                        items[re.sub(r'\s*\(.*', '', p[1])[:50]] += 1
                        cats[item_class(p[1])] += 1
                        s = p[1].lower()
                        for nm, rx in (('pick-axe', r'pick-axe'), ('dwarvish mattock', r'mattock'), ('mithril', r'mithril'), ('dwarvish iron helm', r'iron helm|hard hat'), ('gold', r'gold piece')):
                            if re.search(rx, s):
                                notable[nm] += 1
        ct = {}
        for sp_, n in spc.most_common(25):
            ct[sp_] = dict(kills=n, with_pickup=spl.get(sp_, 0))
        sc[cn] = dict(species=ct, pickup_item_classes=dict(cats.most_common()), top_items=dict(items.most_common(25)), notable=dict(notable),
                      watchmen_kills=sum(1 for g in gs for e in g['petkills'] if e['sp'] in ('watchman', 'watch captain')),
                      shopkeeper_kills=sum(1 for g in gs for e in g['petkills'] if e['sp'] in ('shopkeeper',)),
                      priest_kills=sum(1 for g in gs for e in g['petkills'] if e['sp'] in ('aligned priest', 'high priest', 'high priestess', 'aligned cleric')),
                      all_species_all_classes=dict(collections.Counter(e['sp'] for g in gs for e in g['petkills']).most_common(15)))
    S['species_items'] = sc

    # ---- lure: a pet next to a monster the hero swapped with
    lure = {}
    for cn, gs in C.items():
        eps = [e for g in gs for e in g['ev'] if e['k'] == 'pn']
        kills_vid = {(g['name'], e.get('piece'), e.get('vid')) for g in gs for e in g['petkills'] if e.get('vid')}
        n_kill = sum(1 for g in gs for e in g['ev'] if e['k'] == 'pn' and (g['name'], e.get('piece'), e['vid']) in kills_vid)
        long_eps = [e for e in eps if e['dur'] >= 3]
        lure[cn] = dict(episodes=len(eps), episodes_3plus_turns=len(long_eps), turns=sum(e['dur'] for e in eps), still_turns=sum(e['still'] for e in eps),
                        still_share=round(100.0 * sum(e['still'] for e in eps) / max(1, sum(e['dur'] for e in eps)), 1),
                        episodes_ending_in_pet_kill=n_kill,
                        episodes_per_1000_turns=boot_ratio([(g['name'], sum(1 for e in g['ev'] if e['k'] == 'pn'), g['observed']) for g in gs], scale=1000.0),
                        long_episodes_per_1000_turns=boot_ratio([(g['name'], sum(1 for e in g['ev'] if e['k'] == 'pn' and e['dur'] >= 3), g['observed']) for g in gs], scale=1000.0),
                        games_with_long=per_game_share(gs, lambda g: any(e['k'] == 'pn' and e['dur'] >= 3 for e in g['ev'])))
    S['lure'] = lure
    for k in ('episodes_per_1000_turns', 'long_episodes_per_1000_turns', 'games_with_long'):
        S['verdicts']['lure_' + k] = verdict(lure['strong'][k], lure['ordinary'][k])

    # ---- selection: how long the pet is around
    sel = {}
    for cn, gs in C.items():
        sel[cn] = dict(games_with_highlighted_pet=boot_ratio([(g['name'], 1 if g['hl_seen'] else 0, 1) for g in gs], scale=100.0),
                       pet_visible_share=C and boot_ratio([(g['name'], g['petsec'], g['observed']) for g in gs if g['hl_seen']], scale=100.0),
                       pet_kills_per_1000_turns_first_5k=boot_ratio([(g['name'], sum(1 for e in g['petkills'] if e['t'] < 5000), obs_in_band(g, 0, 5000)) for g in gs if obs_in_band(g, 0, 5000)], scale=1000.0),
                       peaceful_or_angered_per_1000_turns_first_5k=boot_ratio([(g['name'], sum(1 for e in g['petkills'] if e['t'] < 5000 and e['cls'] in PEACEFUL + ('A_angered',)), obs_in_band(g, 0, 5000)) for g in gs if obs_in_band(g, 0, 5000)], scale=1000.0))
    S['selection'] = sel

    # ---- example windows for the spot check
    ex = []
    for cn in ('strong', 'ordinary'):
        for g in C[cn]:
            for e in g['petkills']:
                if e['cls'] in PEACEFUL + ('A_angered',) and e.get('vpos') and loot_of(e) and len(ex) < 400:
                    ex.append(dict(cohort=cn, name=g['name'], start=g['start'], piece=e['piece'], t=e['t'], d=e['d'], sp=e['sp'], cls=e['cls'], why=e['why'], att=e['att'], visit=e['visit'], pick=e['pick'][:3]))
    S['examples'] = ex[:60]
    json.dump(S, open(outj, 'w'), indent=1, default=str)
    write_md(S, C, outm)
    print('written', outj, outm)


# ------------------------------------------------------------------ markdown
def write_md(S, C, outm):
    import petpeaceful_md
    petpeaceful_md.write(S, C, outm)
