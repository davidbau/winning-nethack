#!/usr/bin/env python3
"""Analysis half of tools/foodsource_scan.py.

    python3 tools/foodsource_analyze.py RAW.json data/foodsource-nutrition.json data/foodsource-summary.json data/foodsource-summary.md

Headline cohorts: strong (ascended and near-ascended games of 1,000+ turns, accounts under the book caps) against ordinary (the ordinary
cohort of data/ordinary-summary.md, same caps; games from capped accounts are left out of the headline).  Every count comes from message text
in partial recordings, so it is a lower bound; rates are per 1,000 recorded turns.  Intervals are 5th to 95th percentiles of 1,000 account
resamples; NOT DIFFERENT means the intervals overlap.  Windows: 'all' (every recorded turn) and 'early' (game turns 0 to 15,000, the stretch
both groups have recordings for).
"""
import sys, json, re, random, statistics, collections, math
import numpy as np

sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from foodsource_scan import BIN

WINDOWS = collections.OrderedDict([('all', None), ('early', (0, 1, 2)), ('late', tuple(range(6, 400)))])
NB = 1000


# ------------------------------------------------------------------ per-game accessors
def keys_sum(g, bins, prefix):
    """sum of counts for keys 'prefix|...' (or exactly prefix) in the bins"""
    tot = 0
    pre = prefix + '|'
    for b in bins:
        e = g['ev'].get(str(b))
        if not e:
            continue
        for k, v in e.items():
            if k == prefix or k.startswith(pre):
                tot += v
    return tot


def keys_by_name(g, bins, prefix):
    c = collections.Counter()
    pre = prefix + '|'
    for b in bins:
        e = g['ev'].get(str(b))
        if not e:
            continue
        for k, v in e.items():
            if k.startswith(pre):
                c[k[len(pre):]] += v
    return c


def game_bins(g, win):
    allb = sorted(int(b) for b in g['obs_bins'])
    return allb if WINDOWS[win] is None else [b for b in allb if b in WINDOWS[win]]


def obs_turns(g, bins):
    return sum(g['obs_bins'].get(str(b), 0) for b in bins)


# ------------------------------------------------------------------ resampling statistics
class Cohort:
    """a list of games with per-game numerators and denominators for one metric"""

    def __init__(self, games, num, den=None, win='all'):
        self.rows = []
        for g in games:
            bins = game_bins(g, win)
            o = obs_turns(g, bins)
            if o <= 0:
                continue
            n = num(g, bins)
            d = (den(g, bins) if den else o / 1000.0)
            self.rows.append((g['name'], n, d, o))
        acc = collections.OrderedDict()
        for a, n, d, o in self.rows:
            acc.setdefault(a, []).append((n, d, o))
        self.acc = acc
        self.names = list(acc)
        self.A = len(self.names)
        self.an = np.array([sum(x[0] for x in acc[a]) for a in self.names], float)
        self.ad = np.array([sum(x[1] for x in acc[a]) for a in self.names], float)
        self.ah = np.array([sum(1 for x in acc[a] if x[0] >= 1) for a in self.names], float)
        self.ag = np.array([len(acc[a]) for a in self.names], float)

    def pooled(self, seed=11):
        if not self.A or self.ad.sum() <= 0:
            return None
        rnd = np.random.RandomState(seed)
        pt = self.an.sum() / self.ad.sum()
        idx = rnd.randint(0, self.A, size=(NB, self.A))
        num = self.an[idx].sum(1)
        den = self.ad[idx].sum(1)
        v = np.sort(num / np.maximum(den, 1e-9))
        return [round(pt, 3), round(float(v[int(NB * .05)]), 3), round(float(v[int(NB * .95)]), 3)]

    def share(self, seed=7):
        if not self.A:
            return None
        rnd = np.random.RandomState(seed)
        idx = rnd.randint(0, self.A, size=(NB, self.A))
        v = np.sort(100.0 * self.ah[idx].sum(1) / self.ag[idx].sum(1))
        return [round(100.0 * self.ah.sum() / self.ag.sum(), 1), round(float(v[int(NB * .05)]), 1), round(float(v[int(NB * .95)]), 1)]

    def median_any(self, seed=5, n=300):
        rates = {a: [x[0] / x[1] for x in rows if x[0] >= 1 and x[1] > 0] for a, rows in self.acc.items()}
        allr = [r for v in rates.values() for r in v]
        if not allr:
            return None
        pt = statistics.median(allr)
        rnd = random.Random(seed)
        names = [a for a in self.names]
        vals = []
        for _ in range(n):
            pool = []
            for _ in names:
                pool.extend(rates[names[rnd.randrange(len(names))]])
            if pool:
                vals.append(statistics.median(pool))
        vals.sort()
        return [round(pt, 3), round(vals[int(len(vals) * .05)], 3), round(vals[int(len(vals) * .95)], 3)]

    def summary(self):
        ng = len(self.rows)
        return dict(games=ng, accounts=self.A, games_with=int(self.ah.sum()), total=round(float(self.an.sum()), 1),
                    share_any=self.share(), median_per_1000_among_with=self.median_any(), pooled_per_1000=self.pooled())


def overlap(a, b):
    if a is None or b is None:
        return 'no data'
    if a[2] < b[1]:
        return 'strong lower'
    if b[2] < a[1]:
        return 'strong higher'
    return 'NOT DIFFERENT'


def compare(S, O, num, den=None, win='all'):
    cs, co = Cohort(S, num, den, win), Cohort(O, num, den, win)
    s, o = cs.summary(), co.summary()
    return dict(strong=s, ordinary=o, verdict_rate=overlap(s['pooled_per_1000'], o['pooled_per_1000']), verdict_share=overlap(s['share_any'], o['share_any']))


# ------------------------------------------------------------------ monster and food tables
class Tables:
    def __init__(self, path):
        d = json.load(open(path))
        self.foods = d['foods']
        self.mons = {k.lower(): v for k, v in d['monsters'].items()}
        self.alias = {'ettin zombie': 'ettin zombie'}

    def mon(self, name):
        n = name.lower().strip()
        n = re.sub(r'^(?:invisible|peaceful|tame|poor|large|small) ', '', n) if n not in self.mons else n
        if n in self.mons:
            return self.mons[n]
        if n.endswith('s') and n[:-1] in self.mons:
            return self.mons[n[:-1]]
        return None

    def p_corpse(self, name):
        """expected corpses per kill, corpse_chance() of mon.c; None when the species is not in monsters.h"""
        m = self.mon(name)
        if m is None:
            return None
        if m['sym'] in ('S_LICH',) or name.lower().startswith('vlad'):
            return 0.0
        if m['nocorpse'] and m['sym'] not in ('S_ZOMBIE', 'S_MUMMY'):
            return 0.0
        if m['sym'] == 'S_GOLEM' and name.lower() != 'flesh golem':
            return 0.0
        if m['size'] in ('MZ_LARGE', 'MZ_HUGE', 'MZ_GIGANTIC') or name.lower() == 'lizard' or m['sym'] == 'S_GOLEM':
            return 1.0
        return 1.0 / (2 + (1 if m['freq'] < 2 else 0) + (1 if m['size'] == 'MZ_TINY' else 0))

    def klass(self, name):
        """'safe' staple, 'resist' (poisonous or acidic: needs resistance), 'never' (petrifier, slime, undead, were, human, pets, Riders) or 'unknown'"""
        m = self.mon(name)
        low = name.lower()
        if m is None:
            return 'unknown'
        f = set(m['flags'])
        if low in ('cockatrice', 'chickatrice', 'green slime', 'death', 'pestilence', 'famine') or m['sym'] in ('S_COCKATRICE',):
            return 'never'
        if 'M2_UNDEAD' in f and low != 'wraith':
            return 'never'
        if 'M2_WERE' in f or 'M2_HUMAN' in f or 'M2_DOMESTIC' in f:
            return 'never'
        if 'M1_POIS' in f or 'M1_ACID' in f:
            return 'resist'
        return 'safe'

    def nutr(self, name):
        m = self.mon(name)
        return m['cnutrit'] if m else None


FOOD_GROUP = {
    'food ration': 'food rations', 'lembas wafer': 'lembas and cram', 'cram ration': 'lembas and cram', 'K-ration': 'K- and C-rations',
    'C-ration': 'K- and C-rations', 'tripe ration': 'tripe, eggs, meat', 'egg': 'tripe, eggs, meat', 'meatball': 'tripe, eggs, meat',
    'meat stick': 'tripe, eggs, meat', 'meat ring': 'tripe, eggs, meat', 'enormous meatball': 'tripe, eggs, meat', 'tin': 'tins',
}
TIN_NUTRITION = 80   # mean of tin_variety (homemade 50 ... pureed 500, spinach 600, rotten -50, the monster's meat flavours); an assumption


def food_nutrition(T, item):
    if item == 'tin':
        return TIN_NUTRITION
    if item == 'egg':
        return T.foods['egg']['nutrition']
    f = T.foods.get(item)
    return f['nutrition'] if f else 0


def meals_noncorpse(T, g, bins):
    """Counter item -> meals: finish lines for foods of delay 2+, 'This X is' lines for delay 1, opened tins"""
    c = collections.Counter()
    fin = keys_by_name(g, bins, 'finish')
    thi = keys_by_name(g, bins, 'thisis')
    for item, n in fin.items():
        if item == 'other':
            continue
        if T.foods.get(item, {}).get('delay', 2) >= 2:
            c[item] += n
    for item, n in thi.items():
        if T.foods.get(item, {}).get('delay', 1) < 2:
            c[item] += n
    return c


def tin_opens(g, bins):
    n = 0
    for b in bins:
        n += g['ev'].get(str(b), {}).get('msg|tin_open', 0)
    return n


def msg(g, bins, k):
    return sum(g['ev'].get(str(b), {}).get('msg|' + k, 0) for b in bins)


def nutrition_by_source(T, g, bins):
    """nutrition (best estimate) eaten from each source in the window"""
    out = collections.Counter()
    for name, n in keys_by_name(g, bins, 'corpse_finish').items():
        cn = T.nutr(name)
        out['corpses' if cn is not None else 'corpses_unmapped'] += n * (cn if cn is not None else 0)
    for item, n in meals_noncorpse(T, g, bins).items():
        grp = FOOD_GROUP.get(item, 'fruit and vegetables')
        out[grp] += n * food_nutrition(T, item)
    out['tins'] += tin_opens(g, bins) * TIN_NUTRITION
    return out


def hunger_time(g, bins):
    c = collections.Counter()
    for b in bins:
        for k, v in g['states'].get(str(b), {}).items():
            c[k] += v
    return c


def fmt_rate(r):
    return '-' if r is None else ('%.2f (%.2f to %.2f)' % tuple(r) if r[0] < 100 else '%.0f (%.0f to %.0f)' % tuple(r))


def fmt_share(r):
    return '-' if r is None else '%.0f%% (%.0f to %.0f)' % tuple(r)


def fmt_med(r):
    return '-' if r is None else '%.2f (%.2f to %.2f)' % tuple(r)


def analyze(rawf, nutf, outj, outm):
    D = json.load(open(rawf))
    T = Tables(nutf)
    G = D['games']
    well = lambda g: g['observed'] >= 0.8 * g['turns']
    S = [g for g in G if g['kind'] == 'strong']
    O = [g for g in G if g['kind'] == 'ordinary' and not g['capped']]
    Ocap = [g for g in G if g['kind'] == 'ordinary']
    R = collections.OrderedDict()
    meta = dict(strong_games=len(S), strong_accounts=len({g['name'] for g in S}), ordinary_games=len(O), ordinary_accounts=len({g['name'] for g in O}),
                ordinary_games_with_capped=len(Ocap), strong_recorded_turns=sum(g['observed'] for g in S), ordinary_recorded_turns=sum(g['observed'] for g in O),
                strong_game_turns=sum(g['turns'] for g in S), ordinary_game_turns=sum(g['turns'] for g in O),
                strong_median_turns=statistics.median(g['turns'] for g in S), ordinary_median_turns=statistics.median(g['turns'] for g in O),
                strong_well_covered=sum(1 for g in S if well(g)), ordinary_well_covered=sum(1 for g in O if well(g)),
                strong_ascended=sum(1 for g in S if g['group'] == 'ascended'), strong_near=sum(1 for g in S if g['group'] == 'near'),
                excluded=D['excluded'], capped_accounts=D['capped_accounts'])
    R['meta'] = meta
    R['roles'] = {k: dict(collections.Counter(g['role'] for g in grp)) for k, grp in (('strong', S), ('ordinary', O))}

    def cmp_(key, num, den=None, wins=('all', 'early')):
        R[key] = {w: compare(S, O, num, den, w) for w in wins}
        Sw, Ow = [g for g in S if well(g)], [g for g in O if well(g)]
        R[key]['all_well_covered'] = compare(Sw, Ow, num, den, 'all')

    # ---------------- 1. combat
    cmp_('kills', lambda g, b: keys_sum(g, b, 'kill'))
    cmp_('petkills', lambda g, b: keys_sum(g, b, 'petkill'))

    def exp_corpses(g, b, which):
        tot = 0.0
        for name, n in keys_by_name(g, b, 'kill').items():
            p = T.p_corpse(name)
            if p is None:
                continue
            kl = T.klass(name)
            if which == 'any' or (which == 'safe' and kl == 'safe') or (which == 'edible' and kl in ('safe', 'resist')):
                tot += p * n
        return tot

    cmp_('expected_corpses_any', lambda g, b: exp_corpses(g, b, 'any'))
    cmp_('expected_corpses_edible', lambda g, b: exp_corpses(g, b, 'edible'))
    cmp_('expected_corpses_safe', lambda g, b: exp_corpses(g, b, 'safe'))
    unm = {}
    for k, grp in (('strong', S), ('ordinary', O)):
        tot = mapped = 0
        for g in grp:
            for name, n in keys_by_name(g, game_bins(g, 'all'), 'kill').items():
                tot += n
                if T.p_corpse(name) is not None:
                    mapped += n
        unm[k] = dict(kills=tot, species_found_in_table_pct=round(100.0 * mapped / tot, 1))
    R['kill_species_mapped'] = unm
    # share of kills that leave an edible corpse (expected), pooled with account resampling
    R['edible_per_kill'] = {w: compare(S, O, lambda g, b: exp_corpses(g, b, 'edible'), lambda g, b: float(keys_sum(g, b, 'kill')), w) for w in ('all', 'early')}
    R['safe_per_kill'] = {w: compare(S, O, lambda g, b: exp_corpses(g, b, 'safe'), lambda g, b: float(keys_sum(g, b, 'kill')), w) for w in ('all', 'early')}
    R['anycorpse_per_kill'] = {w: compare(S, O, lambda g, b: exp_corpses(g, b, 'any'), lambda g, b: float(keys_sum(g, b, 'kill')), w) for w in ('all', 'early')}

    # ---------------- 2. corpses eaten
    cmp_('corpse_meals_started', lambda g, b: keys_sum(g, b, 'corpse_start'))
    cmp_('corpse_meals_finished', lambda g, b: keys_sum(g, b, 'corpse_finish'))
    cmp_('corpse_onspot', lambda g, b: keys_sum(g, b, 'corpse_onspot'))
    cmp_('kills_eaten_on_spot', lambda g, b: keys_sum(g, b, 'kill_eaten'))

    def cls_count(g, b, kl, key='corpse_start'):
        return sum(n for name, n in keys_by_name(g, b, key).items() if T.klass(name) == kl)

    for kl in ('safe', 'resist', 'never', 'unknown'):
        cmp_('corpse_meals_' + kl, lambda g, b, kl=kl: cls_count(g, b, kl))
    for nm in ('wraith', 'lichen', 'lizard', 'floating eye', 'newt', 'jackal'):
        cmp_('corpse_' + nm.replace(' ', '_'), lambda g, b, nm=nm: keys_by_name(g, b, 'corpse_start').get(nm, 0))
    giants = ('stone giant', 'hill giant', 'fire giant', 'frost giant', 'storm giant', 'giant', 'ettin', 'titan', 'minotaur')
    cmp_('corpse_giants', lambda g, b: sum(n for k, n in keys_by_name(g, b, 'corpse_start').items() if k in giants[:5]))
    for w in ('all', 'early'):
        R.setdefault('ratios', {})[w] = dict(
            corpse_meals_per_kill=compare(S, O, lambda g, b: keys_sum(g, b, 'corpse_start'), lambda g, b: float(keys_sum(g, b, 'kill')), w),
            corpse_meals_per_expected_edible=compare(S, O, lambda g, b: keys_sum(g, b, 'corpse_start'), lambda g, b: exp_corpses(g, b, 'edible'), w),
            onspot_per_kill=compare(S, O, lambda g, b: keys_sum(g, b, 'kill_eaten'), lambda g, b: float(keys_sum(g, b, 'kill')), w),
            onspot_share_of_meals=compare(S, O, lambda g, b: keys_sum(g, b, 'corpse_onspot'), lambda g, b: float(keys_sum(g, b, 'corpse_start')), w))
    # corpses picked up (carried)
    cmp_('corpses_picked_up', lambda g, b: keys_sum(g, b, 'pick_corpse'))

    # ---------------- 3. pets
    cmp_('pet_eats_corpse', lambda g, b: keys_sum(g, b, 'peteat_corpse'))
    cmp_('pet_eats_food', lambda g, b: keys_sum(g, b, 'peteat_food'))
    cmp_('pet_eats_rations', lambda g, b: sum(n for k, n in keys_by_name(g, b, 'peteat_food').items() if k in ('food ration', 'lembas wafer', 'cram ration', 'K-ration', 'C-ration')))
    cmp_('pet_eats_tripe', lambda g, b: keys_by_name(g, b, 'peteat_food').get('tripe ration', 0))
    cmp_('swap_pet', lambda g, b: msg(g, b, 'swap_pet'))
    R['pet_food_items'] = {k: dict(sum((keys_by_name(g, game_bins(g, 'all'), 'peteat_food') for g in grp), collections.Counter()).most_common(8)) for k, grp in (('strong', S), ('ordinary', O))}

    # ---------------- 4. found food
    RATIONS = ('food ration', 'lembas wafer', 'cram ration', 'K-ration', 'C-ration')
    cmp_('pickup_food_any', lambda g, b: keys_sum(g, b, 'pick'))
    cmp_('pickup_rations', lambda g, b: sum(n for k, n in keys_by_name(g, b, 'pick').items() if k in RATIONS))
    for it in RATIONS + ('tin', 'tripe ration', 'egg', 'apple', 'orange', 'banana'):
        cmp_('pickup_' + it.replace(' ', '_').replace('-', '_'), lambda g, b, it=it: keys_by_name(g, b, 'pick').get(it, 0))
    cmp_('pickup_fruit_veg', lambda g, b: sum(n for k, n in keys_by_name(g, b, 'pick').items() if FOOD_GROUP.get(k) is None and k != 'tin'))
    cmp_('drops_food', lambda g, b: keys_sum(g, b, 'drop'))
    cmp_('net_rations_picked', lambda g, b: max(0, sum(n for k, n in keys_by_name(g, b, 'pick').items() if k in RATIONS) - sum(n for k, n in keys_by_name(g, b, 'drop').items() if k in RATIONS)))

    # ---------------- 5. shops, soldiers, wishes, theft
    cmp_('bought_food', lambda g, b: keys_sum(g, b, 'bought'))
    cmp_('bought_rations', lambda g, b: sum(n for k, n in keys_by_name(g, b, 'bought').items() if k in RATIONS))
    cmp_('shop_pickups_food', lambda g, b: keys_sum(g, b, 'pick_shop'))
    cmp_('soldier_rations', lambda g, b: keys_sum(g, b, 'pick_soldier'))
    cmp_('wish_food', lambda g, b: keys_sum(g, b, 'pick_wish'))
    cmp_('food_stolen', lambda g, b: keys_sum(g, b, 'stolen'))
    cmp_('wishes_made', lambda g, b: msg(g, b, 'wish'))

    # ---------------- 6. waste and hunger states
    cmp_('stop_eating', lambda g, b: keys_sum(g, b, 'stop'))
    cmp_('hardtime', lambda g, b: msg(g, b, 'hardtime'))
    cmp_('choke', lambda g, b: msg(g, b, 'choke'))
    cmp_('vomit', lambda g, b: msg(g, b, 'vomit'))
    cmp_('rotten', lambda g, b: msg(g, b, 'rotten'))
    cmp_('tin_opened', lambda g, b: msg(g, b, 'tin_open'))
    cmp_('hungry_msgs', lambda g, b: msg(g, b, 'hungry_msg'))
    cmp_('weak_msgs', lambda g, b: msg(g, b, 'weak_msg'))
    cmp_('faint_msgs', lambda g, b: msg(g, b, 'faint_msg'))
    cmp_('prayers', lambda g, b: msg(g, b, 'pray'))
    cmp_('prayers_while_weak', lambda g, b: keys_by_name(g, b, 'pray_hg').get('Weak', 0) + keys_by_name(g, b, 'pray_hg').get('Fainting', 0) + keys_by_name(g, b, 'pray_hg').get('Fainted', 0))
    tracked = lambda g, b: sum(hunger_time(g, b).values()) / 1000.0
    for st, ks in (('hungry_or_worse', ('Hungry', 'Weak', 'Fainting', 'Fainted')), ('weak_or_worse', ('Weak', 'Fainting', 'Fainted')), ('satiated', ('Satiated',)), ('not_hungry', ('Normal',))):
        R['time_' + st] = {w: compare(S, O, lambda g, b, ks=ks: sum(hunger_time(g, b).get(k, 0) for k in ks) / 1000.0, tracked, w) for w in ('all', 'early')}
    # prayers when Weak per prayer
    R['weak_prayer_share'] = {w: compare(S, O, lambda g, b: keys_by_name(g, b, 'pray_hg').get('Weak', 0) + keys_by_name(g, b, 'pray_hg').get('Fainting', 0), lambda g, b: float(msg(g, b, 'pray')), w) for w in ('all', 'early')}
    # per-meal waste
    nmeals = lambda g, b: float(keys_sum(g, b, 'corpse_finish') + sum(meals_noncorpse(T, g, b).values()) + tin_opens(g, b))
    R['stop_per_meal'] = {w: compare(S, O, lambda g, b: keys_sum(g, b, 'stop'), nmeals, w) for w in ('all', 'early')}
    R['hardtime_per_meal'] = {w: compare(S, O, lambda g, b: msg(g, b, 'hardtime'), nmeals, w) for w in ('all', 'early')}

    # ---------------- 7. hunger drain: rings, amulets, casting
    ring_names = ['slow digestion', 'regeneration', 'hunger', 'conflict', 'free action', 'levitation', 'increase damage', 'protection', 'invisibility', 'teleport control',
                  'polymorph control', 'see invisible', 'warning', 'searching', 'stealth', 'fire resistance', 'cold resistance', 'shock resistance', 'poison resistance', 'sustain ability']
    rr = {}
    for nm in ring_names + ['life saving', 'reflection', 'ESP', 'magical breathing', 'guarding', 'strangulation', 'restful sleep', 'flying', 'unchanging', 'versus poison']:
        def share(grp, nm=nm):
            n = sum(1 for g in grp if nm in g['rings'])
            return n, len(grp)
        s_, o_ = share(S), share(O)
        itemsS = [(g['name'], g) for g in S]
        rr[nm] = dict(strong_games=s_[0], strong_n=s_[1], ordinary_games=o_[0], ordinary_n=o_[1])
    # bootstrap shares for slow digestion, regeneration, hunger, conflict
    def share_boot(grp, nm, seed=3):
        by = collections.defaultdict(list)
        for g in grp:
            by[g['name']].append(1 if nm in g['rings'] else 0)
        names = list(by)
        rnd = np.random.RandomState(seed)
        a = np.array([sum(by[n]) for n in names], float); c = np.array([len(by[n]) for n in names], float)
        idx = rnd.randint(0, len(names), size=(NB, len(names)))
        v = np.sort(100.0 * a[idx].sum(1) / c[idx].sum(1))
        return [round(100.0 * a.sum() / c.sum(), 1), round(float(v[int(NB * .05)]), 1), round(float(v[int(NB * .95)]), 1)]
    R['rings_worn_message'] = {}
    Sw, Ow = [g for g in S if well(g)], [g for g in O if well(g)]
    for nm in ('slow digestion', 'regeneration', 'hunger', 'conflict'):
        a, b2 = share_boot(S, nm), share_boot(O, nm)
        aw, bw = share_boot(Sw, nm), share_boot(Ow, nm)
        R['rings_worn_message'][nm] = dict(strong=a, ordinary=b2, verdict=overlap(a, b2), strong_well=aw, ordinary_well=bw, verdict_well=overlap(aw, bw), raw=rr[nm])
    R['rings_other'] = rr
    # dumplog end state (strong only)
    dumps = [g for g in S if g.get('dump') and g['dump']['has_inv']]
    dd = {}
    for grp_name, pred in (('strong', lambda g: True), ('ascended', lambda g: g['group'] == 'ascended'), ('near', lambda g: g['group'] == 'near')):
        gs = [g for g in dumps if pred(g)]
        n = len(gs)
        if not n:
            continue
        food_items = ('food ration', 'lembas wafer', 'cram ration', 'K-ration', 'C-ration', 'tin', 'tripe ration')
        row = dict(games=n, slow_digestion_worn_pct=round(100.0 * sum(1 for g in gs if 'slow digestion' in g['dump']['worn']) / n, 1),
                   slower_digestion_final_attr_pct=round(100.0 * sum(1 for g in gs if g['dump']['slower_digestion']) / n, 1),
                   regeneration_worn_pct=round(100.0 * sum(1 for g in gs if 'regeneration' in g['dump']['worn']) / n, 1),
                   hunger_ring_worn_pct=round(100.0 * sum(1 for g in gs if 'hunger' in g['dump']['worn']) / n, 1),
                   conflict_worn_pct=round(100.0 * sum(1 for g in gs if 'conflict' in g['dump']['worn']) / n, 1),
                   any_food_pct=round(100.0 * sum(1 for g in gs if g['dump']['food']) / n, 1))
        for it in food_items:
            v = [g['dump']['food'].get(it, 0) for g in gs]
            row['pct_with_' + it] = round(100.0 * sum(1 for x in v if x) / n, 1)
            row['median_' + it] = statistics.median(v)
            row['median_among_with_' + it] = statistics.median([x for x in v if x]) if any(v) else None
        wt = {'food ration': 20, 'lembas wafer': 5, 'cram ration': 15, 'K-ration': 10, 'C-ration': 10, 'tin': 10, 'tripe ration': 10}
        nut = {'food ration': 800, 'lembas wafer': 800, 'cram ration': 600, 'K-ration': 400, 'C-ration': 300, 'tin': TIN_NUTRITION, 'tripe ration': 200}
        wts = [sum(g['dump']['food'].get(k, 0) * wt[k] for k in wt) for g in gs]
        nus = [sum(g['dump']['food'].get(k, 0) * nut[k] for k in nut) for g in gs]
        row['median_food_weight_listed'] = statistics.median(wts)
        row['median_food_nutrition_listed'] = statistics.median(nus)
        row['median_nutrition_per_weight'] = round(statistics.median([n / w for n, w in zip(nus, wts) if w]), 1)
        row['end_hunger'] = dict(collections.Counter((g['dump']['end_hunger'] or 'Not hungry') for g in gs))
        row['vegetarian_text_pct'] = round(100.0 * sum(1 for g in gs if g['dump']['vegetarian']) / n, 1)
        dd[grp_name] = row
    R['dumplog_end_state'] = dd
    # kills: complete count from the dumplog against message count, same games
    cal = []
    for g in dumps:
        v = g['dump']['vanquished']
        if v:
            km = keys_sum(g, game_bins(g, 'all'), 'kill')
            cal.append((g['turns'], g['observed'], v, km))
    if cal:
        R['kills_dumplog'] = dict(games=len(cal), vanquished_per_1000_game_turns_median=round(statistics.median(1000.0 * v / t for t, o, v, k in cal), 2),
                                  vanquished_per_1000_game_turns_pooled=round(1000.0 * sum(c[2] for c in cal) / sum(c[0] for c in cal), 2),
                                  message_kills_per_1000_recorded_pooled=round(1000.0 * sum(c[3] for c in cal) / sum(c[1] for c in cal), 2),
                                  note='vanquished counts every kill of the game by anyone (pets included) except genocide; the message count sees only the hero kills in the recorded stretch')
    # casting
    cmp_('spell_menus', lambda g, b: msg(g, b, 'spell_menu'))
    cmp_('spell_fail', lambda g, b: msg(g, b, 'spell_fail'))
    R['spell_by_role'] = {}
    for k, grp in (('strong', S), ('ordinary', O)):
        for role_set, lab in ((('Wiz',), 'Wizard'), (('Pri', 'Hea'), 'Priest or Healer'), (('Arc', 'Bar', 'Cav', 'Kni', 'Mon', 'Ran', 'Rog', 'Sam', 'Tou', 'Val'), 'other roles')):
            gs = [g for g in grp if g['role'] in role_set]
            n = sum(msg(g, game_bins(g, 'all'), 'spell_menu') for g in gs)
            o = sum(obs_turns(g, game_bins(g, 'all')) for g in gs)
            R['spell_by_role'].setdefault(lab, {})[k] = dict(games=len(gs), spell_menus_per_1000=round(1000.0 * n / o, 2) if o else None)

    # ---------------- 8. length of games, nutrition supply
    R['game_length'] = {k: dict(median_turns=statistics.median(g['turns'] for g in grp), mean_turns=round(sum(g['turns'] for g in grp) / len(grp)),
                                recorded_turns_median=statistics.median(g['observed'] for g in grp)) for k, grp in (('strong', S), ('ordinary', O))}
    for w in ('all', 'early'):
        R.setdefault('nutrition', {})[w] = {}
    SRC = ['corpses', 'food rations', 'lembas and cram', 'K- and C-rations', 'fruit and vegetables', 'tripe, eggs, meat', 'tins']
    for w in ('all', 'early'):
        tot_cmp = compare(S, O, lambda g, b: sum(v for k, v in nutrition_by_source(T, g, b).items() if k != 'corpses_unmapped'), None, w)
        R['nutrition'][w]['total'] = tot_cmp
        R['nutrition'][w]['demand_note'] = 'plain hunger burns 1 per turn: 1,000 per 1,000 turns before rings, regeneration, encumbrance and spells'
        for src in SRC:
            R['nutrition'][w][src] = compare(S, O, lambda g, b, src=src: nutrition_by_source(T, g, b).get(src, 0), None, w)
        for sub, kl in (('corpses_safe', 'safe'), ('corpses_resist', 'resist'), ('corpses_never', 'never')):
            R['nutrition'][w][sub] = compare(S, O, lambda g, b, kl=kl: sum((T.nutr(n) or 0) * c for n, c in keys_by_name(g, b, 'corpse_finish').items() if T.klass(n) == kl), None, w)
        # shares of nutrition by source, pooled over games (ratio of sums)
        for k, grp in (('strong', S), ('ordinary', O)):
            tot = collections.Counter()
            for g in grp:
                tot.update(nutrition_by_source(T, g, game_bins(g, w)))
            tot.pop('corpses_unmapped', None)
            s = sum(tot.values())
            R['nutrition'][w].setdefault('shares_pct', {})[k] = {kk: round(100.0 * v / s, 1) for kk, v in tot.most_common()} if s else {}
    # late game (30,000+ turns): strong players only have the data; ordinary recorded turns there are few
    late = {}
    for k, grp in (('strong', S), ('ordinary', O)):
        row = {}
        for key, num in (('kills', lambda g, b: keys_sum(g, b, 'kill')), ('corpse_meals_started', lambda g, b: keys_sum(g, b, 'corpse_start')),
                         ('pickup_rations', lambda g, b: sum(n for kk, n in keys_by_name(g, b, 'pick').items() if kk in RATIONS)),
                         ('soldier_rations', lambda g, b: keys_sum(g, b, 'pick_soldier')), ('nutrition_total', lambda g, b: sum(v for kk, v in nutrition_by_source(T, g, b).items() if kk != 'corpses_unmapped')),
                         ('nutrition_corpses', lambda g, b: nutrition_by_source(T, g, b).get('corpses', 0)),
                         ('nutrition_KC', lambda g, b: nutrition_by_source(T, g, b).get('K- and C-rations', 0)),
                         ('nutrition_food_rations', lambda g, b: nutrition_by_source(T, g, b).get('food rations', 0)),
                         ('nutrition_lembas_cram', lambda g, b: nutrition_by_source(T, g, b).get('lembas and cram', 0))):
            c = Cohort(grp, num, None, 'late')
            row[key] = dict(games=len(c.rows), accounts=c.A, pooled_per_1000=c.pooled())
        c = Cohort(grp, lambda g, b: sum(hunger_time(g, b).get(kk, 0) for kk in ('Hungry', 'Weak', 'Fainting', 'Fainted')) / 1000.0, tracked, 'late')
        row['time_hungry_or_worse'] = dict(games=len(c.rows), accounts=c.A, pooled=c.pooled())
        c = Cohort(grp, lambda g, b: hunger_time(g, b).get('Satiated', 0) / 1000.0, tracked, 'late')
        row['time_satiated'] = dict(games=len(c.rows), accounts=c.A, pooled=c.pooled())
        late[k] = row
    R['late_30000_plus'] = late
    # slow digestion split (strong and ordinary): nutrition eaten per 1,000 turns with and without the ring
    sd = {}
    for k, grp in (('strong', S), ('ordinary', O)):
        for lab, pred in (('with slow digestion ring seen', lambda g: 'slow digestion' in g['rings']), ('without', lambda g: 'slow digestion' not in g['rings'])):
            gs = [g for g in grp if pred(g)]
            c = Cohort(gs, lambda g, b: sum(v for kk, v in nutrition_by_source(T, g, b).items() if kk != 'corpses_unmapped'), None, 'all')
            sd.setdefault(k, {})[lab] = dict(games=len(gs), accounts=c.A, nutrition_per_1000_recorded_turns=c.pooled())
    R['slow_digestion_split'] = sd
    # deaths by starvation
    st = {}
    for k, grp in (('strong', S), ('ordinary', O), ('ordinary_with_capped', Ocap)):
        n = len(grp)
        st[k] = dict(games=n, starved_pct=round(100.0 * sum(1 for g in grp if g.get('death') and 'starv' in g['death']) / n, 2), starved_games=sum(1 for g in grp if g.get('death') and 'starv' in g['death']))
    R['starved'] = st
    try:
        sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
        import cohort_util
        xl = cohort_util.load()
        R['starved']['all_cohort_games'] = dict(games=len(xl), starved=sum(1 for r in xl if 'starv' in r['death']), ascended=sum(1 for r in xl if r['death'] == 'ascended'),
                                                starved_among_ascensions=sum(1 for r in xl if r['death'] == 'ascended' and 'starv' in r['death']))
    except Exception as e:
        R['starved']['all_cohort_games'] = 'unavailable: %s' % e
    json.dump(R, open(outj, 'w'), indent=1)
    write_md(R, outm)
    print('wrote', outj, outm)


# ------------------------------------------------------------------ report
def row(R, key, label, unit='per 1,000 turns', win='all'):
    v = R[key][win]
    s, o = v['strong'], v['ordinary']
    return '| %s | %s | %s | %s | %s | %s | %s | %s |' % (
        label, fmt_share(s['share_any']), fmt_share(o['share_any']), fmt_med(s['median_per_1000_among_with']), fmt_med(o['median_per_1000_among_with']),
        fmt_rate(s['pooled_per_1000']), fmt_rate(o['pooled_per_1000']), v['verdict_rate'])


HDR = '| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |\n|---|---|---|---|---|---|---|---|'


def ratio_row(v, label):
    s, o = v['strong']['pooled_per_1000'], v['ordinary']['pooled_per_1000']
    return '| %s | %s | %s | %s |' % (label, fmt_rate(s), fmt_rate(o), v['verdict_rate'])


def pr(R, key, win):
    v = R[key][win]
    return v['strong']['pooled_per_1000'], v['ordinary']['pooled_per_1000'], v['verdict_rate']


def two(a, b):
    return '%s (%s to %s) against %s (%s to %s)' % (('%.2f' % a[0], '%.2f' % a[1], '%.2f' % a[2]) + ('%.2f' % b[0], '%.2f' % b[1], '%.2f' % b[2]))


def findings(R):
    F = []
    k_e, k_a = pr(R, 'kills', 'early'), pr(R, 'kills', 'all')
    F.append('1. Stronger combat: SUPPORTED. Hero kills per 1,000 turns, game turns 0 to 15,000: %s, %s. Over every recorded turn: %s, %s. Edible corpses left by those kills (expected): %s early, %s over every turn, strong higher both times.' % (
        two(k_e[0], k_e[1]), k_e[2], two(k_a[0], k_a[1]), k_a[2], two(*pr(R, 'expected_corpses_edible', 'early')[:2]), two(*pr(R, 'expected_corpses_edible', 'all')[:2])))
    m_e, m_a = pr(R, 'corpse_meals_started', 'early'), pr(R, 'corpse_meals_started', 'all')
    r_e, r_a = R['ratios']['early']['corpse_meals_per_kill'], R['ratios']['all']['corpse_meals_per_kill']
    F.append('2. More corpses eaten per kill: NOT SUPPORTED. Corpse meals started per 1,000 turns: early %s, %s; every turn %s, %s. Per hero kill: early %s against %s (%s), every turn %s against %s (%s). Per expected edible corpse strong players eat a smaller share (early %.2f against %.2f; every turn %.2f against %.2f). The share eaten within 30 turns of the kill is the same (%.0f%% against %.0f%%).' % (
        two(m_e[0], m_e[1]), m_e[2], two(m_a[0], m_a[1]), m_a[2], '%.2f' % r_e['strong']['pooled_per_1000'][0], '%.2f' % r_e['ordinary']['pooled_per_1000'][0], r_e['verdict_rate'],
        r_a['strong']['pooled_per_1000'][0], r_a['ordinary']['pooled_per_1000'][0], r_a['verdict_rate'],
        R['ratios']['early']['corpse_meals_per_expected_edible']['strong']['pooled_per_1000'][0], R['ratios']['early']['corpse_meals_per_expected_edible']['ordinary']['pooled_per_1000'][0],
        R['ratios']['all']['corpse_meals_per_expected_edible']['strong']['pooled_per_1000'][0], R['ratios']['all']['corpse_meals_per_expected_edible']['ordinary']['pooled_per_1000'][0],
        100 * R['ratios']['all']['onspot_share_of_meals']['strong']['pooled_per_1000'][0], 100 * R['ratios']['all']['onspot_share_of_meals']['ordinary']['pooled_per_1000'][0]))
    pf, pc = pr(R, 'pet_eats_food', 'all'), pr(R, 'pet_eats_corpse', 'all')
    F.append('3. Pets eat less of the hero\'s food: NOT SUPPORTED as a source. Pets eating food the hero supplied per 1,000 turns: early %s (%s), every turn %s (%s); that is about one item in ten thousand turns, about 2%% or less of the nutrition either group eats. Pets eating corpses: %s (%s). Pet presence (swaps) early: %s (%s).' % (
        two(*pr(R, 'pet_eats_food', 'early')[:2]), pr(R, 'pet_eats_food', 'early')[2], two(pf[0], pf[1]), pf[2], two(pc[0], pc[1]), pc[2], two(*pr(R, 'swap_pet', 'early')[:2]), pr(R, 'swap_pet', 'early')[2]))
    ra_e, ra_a = pr(R, 'pickup_rations', 'early'), pr(R, 'pickup_rations', 'all')
    F.append('4. Food found and picked up: DIFFERENT, the largest gap. Rations, lembas, cram, K- and C-rations picked up: early %s (%s); every turn %s (%s). All food items picked up early: %s (%s). Food rations alone early: %s. Tins early: %s.' % (
        two(ra_e[0], ra_e[1]), ra_e[2], two(ra_a[0], ra_a[1]), ra_a[2], two(*pr(R, 'pickup_food_any', 'early')[:2]), pr(R, 'pickup_food_any', 'early')[2],
        two(*pr(R, 'pickup_food_ration', 'early')[:2]), two(*pr(R, 'pickup_tin', 'early')[:2])))
    F.append('5. Shops, soldiers, wishes: shop food bought early %s (%s); K- or C-ration picked up within 12 turns of a soldier kill, every turn: %s, in %.0f%% of strong games against %.1f%% of ordinary games; food picked up straight after a wish prompt is negligible.' % (
        two(*pr(R, 'bought_food', 'early')[:2]), pr(R, 'bought_food', 'early')[2], two(*pr(R, 'soldier_rations', 'all')[:2]),
        R['soldier_rations']['all']['strong']['share_any'][0], R['soldier_rations']['all']['ordinary']['share_any'][0]))
    th, tw, ts = R['time_hungry_or_worse'], R['time_weak_or_worse'], R['time_satiated']
    F.append('6. Wasting less: NOT DIFFERENT on interrupted meals (%.2f against %.2f per meal). What differs is the state: Hungry or worse %.1f%% of tracked turns against %.1f%%, Weak or worse %.1f%% against %.1f%%, Satiated %.1f%% against %.1f%% (every turn); prayers made while Weak, per prayer: %.2f against %.2f.' % (
        R['stop_per_meal']['all']['strong']['pooled_per_1000'][0], R['stop_per_meal']['all']['ordinary']['pooled_per_1000'][0],
        100 * th['all']['strong']['pooled_per_1000'][0], 100 * th['all']['ordinary']['pooled_per_1000'][0], 100 * tw['all']['strong']['pooled_per_1000'][0], 100 * tw['all']['ordinary']['pooled_per_1000'][0],
        100 * ts['all']['strong']['pooled_per_1000'][0], 100 * ts['all']['ordinary']['pooled_per_1000'][0],
        R['weak_prayer_share']['all']['strong']['pooled_per_1000'][0], R['weak_prayer_share']['all']['ordinary']['pooled_per_1000'][0]))
    rw = R['rings_worn_message']
    F.append('7. Hunger drain: strong players pay MORE, not less, for conflict (%s of games against %s) and regeneration (%s against %s), and wear a ring of slow digestion more (%s against %s). Casting (spell menus per 1,000 turns): %s.' % (
        fmt_share(rw['conflict']['strong']), fmt_share(rw['conflict']['ordinary']), fmt_share(rw['regeneration']['strong']), fmt_share(rw['regeneration']['ordinary']),
        fmt_share(rw['slow digestion']['strong']), fmt_share(rw['slow digestion']['ordinary']), pr(R, 'spell_menus', 'all')[2]))
    ta, te = R['nutrition']['all']['total'], R['nutrition']['early']['total']
    F.append('8. Longer games: median %s turns against %s, so a strong game eats about six times the food in total; per recorded turn the nutrition eaten is %s over every turn (%s) and %s early (%s).' % (
        '{:,}'.format(int(R['game_length']['strong']['median_turns'])), '{:,}'.format(int(R['game_length']['ordinary']['median_turns'])),
        two(ta['strong']['pooled_per_1000'], ta['ordinary']['pooled_per_1000']).replace(' against', ' against'), ta['verdict_rate'],
        two(te['strong']['pooled_per_1000'], te['ordinary']['pooled_per_1000']), te['verdict_rate']))
    F.append('9. Special sources: wraith corpses eaten in %.0f%% of strong games against %.0f%% (a level, no nutrition); giants in %.0f%% against %.0f%%; lizard NOT DIFFERENT; tins opened early %s.' % (
        R['corpse_wraith']['all']['strong']['share_any'][0], R['corpse_wraith']['all']['ordinary']['share_any'][0], R['corpse_giants']['all']['strong']['share_any'][0], R['corpse_giants']['all']['ordinary']['share_any'][0],
        two(*pr(R, 'tin_opened', 'early')[:2])))
    N = R['nutrition']
    F.append('Nutrition eaten by source, shares (strong against ordinary, every turn): ' + '; '.join('%s %s%% / %s%%' % (k, N['all']['shares_pct']['strong'].get(k, 0), N['all']['shares_pct']['ordinary'].get(k, 0)) for k in ['corpses', 'food rations', 'lembas and cram', 'K- and C-rations', 'fruit and vegetables', 'tins', 'tripe, eggs, meat']) +
             '. Game turns 0 to 15,000: ' + '; '.join('%s %s%% / %s%%' % (k, N['early']['shares_pct']['strong'].get(k, 0), N['early']['shares_pct']['ordinary'].get(k, 0)) for k in ['corpses', 'food rations', 'lembas and cram', 'K- and C-rations', 'fruit and vegetables', 'tins', 'tripe, eggs, meat']) + '.')
    return F


def write_md(R, path):
    L = []
    w = L.append
    m = R['meta']
    w('# Where the food comes from: strong players against ordinary players\n')
    w('Tools: `tools/foodsource_scan.py` (scan on minisforum, `nutrition` table from the NetHack 5.0 source) and `tools/foodsource_analyze.py`. Numbers: `data/foodsource-summary.json`, nutrition table `data/foodsource-nutrition.json`.\n')
    w('Cohorts: strong = ascended and near-ascended games of 1,000+ turns, accounts under the book caps (%d games, %d accounts: %d ascended, %d near); ordinary = the ordinary cohort of `data/ordinary-summary.md`, same caps, capped accounts left out of the headline (%d games, %d accounts; %d games with the capped accounts kept, used only as a check). Strong games last a median %s turns, ordinary games %s. The recordings are partial: %s recorded turns of %s strong game turns (%d%%) and %s of %s ordinary (%d%%). Every count from messages is a lower bound, so every rate is per 1,000 recorded turns, with the recorded turns of the same games as the denominator. Intervals are 5th to 95th percentiles of 1,000 account resamples. NOT DIFFERENT means the intervals overlap. "early" = game turns 0 to 15,000 only, the stretch where both groups have recordings and where the strong games are not yet in Gehennom or the Planes.\n' % (
        m['strong_games'], m['strong_accounts'], m['strong_ascended'], m['strong_near'], m['ordinary_games'], m['ordinary_accounts'], m['ordinary_games_with_capped'],
        '{:,.0f}'.format(m['strong_median_turns']), '{:,.0f}'.format(m['ordinary_median_turns']),
        '{:,}'.format(m['strong_recorded_turns']), '{:,}'.format(m['strong_game_turns']), round(100.0 * m['strong_recorded_turns'] / m['strong_game_turns']),
        '{:,}'.format(m['ordinary_recorded_turns']), '{:,}'.format(m['ordinary_game_turns']), round(100.0 * m['ordinary_recorded_turns'] / m['ordinary_game_turns'])))
    st = R['starved']
    ac = st.get('all_cohort_games')
    w('Starvation as a cause of death: strong %s of %d games, ordinary %s of %d. Over every game of 1,000+ turns in the book cohort: %s.\n' % (st['strong']['starved_games'], st['strong']['games'], st['ordinary']['starved_games'], st['ordinary']['games'], ('%d of %d games (%.2f%%), %d of %d ascensions' % (ac['starved'], ac['games'], 100.0 * ac['starved'] / ac['games'], ac['starved_among_ascensions'], ac['ascended'])) if isinstance(ac, dict) else ac))

    def block(title, items, wins=('all', 'early')):
        for win in wins:
            w('\n### %s (%s)\n' % (title, 'every recorded turn' if win == 'all' else 'game turns 0 to 15,000'))
            w(HDR)
            for key, label in items:
                w(row(R, key, label, win=win))

    w('\n## Findings (numbers are pooled rates per 1,000 recorded turns, strong against ordinary, 5th to 95th percentile of account resamples)\n')
    for line in findings(R):
        w('- ' + line)
    w('\n## 1. Stronger combat\n')
    block('Kills by the hero and by allies', [('kills', 'Hero kills ("You kill/destroy ...")'), ('petkills', 'Kills by pets and allies ("The X is killed!")')])
    w('\nShare of kills that leave a corpse one could eat (expected, from the species of each kill and `corpse_chance` in mon.c: big monsters always, small ones one in two to one in four; `safe` leaves out poisonous, acidic, undead, were, human, domestic, petrifying; `edible` = safe plus poisonous and acidic ones that a resistant player can eat). Species found in the monster table: strong %s%% of kills, ordinary %s%%.\n' % (R['kill_species_mapped']['strong']['species_found_in_table_pct'], R['kill_species_mapped']['ordinary']['species_found_in_table_pct']))
    w('| Window | Measure | Strong | Ordinary | Verdict |\n|---|---|---|---|---|')
    for win in ('all', 'early'):
        for key, lab in (('anycorpse_per_kill', 'Corpses left per kill (any)'), ('edible_per_kill', 'Edible corpses left per kill'), ('safe_per_kill', 'Safe-staple corpses left per kill')):
            v = R[key][win]
            w('| %s | %s | %s | %s | %s |' % (win, lab, fmt_rate(v['strong']['pooled_per_1000']), fmt_rate(v['ordinary']['pooled_per_1000']), v['verdict_rate']))
    block('Expected edible corpses left (per 1,000 turns)', [('expected_corpses_any', 'Corpses left, any'), ('expected_corpses_edible', 'Edible corpses left'), ('expected_corpses_safe', 'Safe-staple corpses left')])

    w('\n## 2. Corpses eaten per kill\n')
    block('Corpse meals', [('corpse_meals_started', 'Corpse meals started'), ('corpse_meals_finished', 'Corpse meals finished'), ('corpse_onspot', 'Eaten within 30 turns of own kill'),
                           ('corpse_meals_safe', 'Started: safe staples'), ('corpse_meals_resist', 'Started: poisonous or acidic'), ('corpse_meals_never', 'Started: never-eat class (undead, human, were ...)'),
                           ('corpse_meals_unknown', 'Started: species not in table'), ('corpses_picked_up', 'Corpses picked up (carried)')])
    w('\nRatios (pooled, intervals from account resamples):\n')
    w('| Window | Ratio | Strong | Ordinary | Verdict |\n|---|---|---|---|---|')
    for win in ('all', 'early'):
        for key, lab in (('corpse_meals_per_kill', 'Corpse meals per hero kill'), ('corpse_meals_per_expected_edible', 'Corpse meals per expected edible corpse'),
                         ('onspot_per_kill', 'Kills eaten within 30 turns, per kill'), ('onspot_share_of_meals', 'Share of corpse meals eaten within 30 turns of own kill')):
            v = R['ratios'][win][key]
            w('| %s | %s | %s | %s | %s |' % (win, lab, fmt_rate(v['strong']['pooled_per_1000']), fmt_rate(v['ordinary']['pooled_per_1000']), v['verdict_rate']))
    block('Particular corpses', [('corpse_wraith', 'Wraith'), ('corpse_lichen', 'Lichen'), ('corpse_lizard', 'Lizard'), ('corpse_floating_eye', 'Floating eye'), ('corpse_giants', 'Stone, hill, fire, frost or storm giant'), ('corpse_newt', 'Newt'), ('corpse_jackal', 'Jackal')], wins=('all',))

    w('\n## 3. Pets\n')
    block('Pet meals and presence', [('pet_eats_corpse', 'Pet eats a corpse'), ('pet_eats_food', 'Pet eats food the hero supplied'), ('pet_eats_rations', '... of which rations or lembas'), ('pet_eats_tripe', '... of which tripe'),
                                     ('swap_pet', 'Swaps places with a pet (presence proxy)')])
    w('\nFood items pets ate (all games): strong %s; ordinary %s.\n' % (R['pet_food_items']['strong'], R['pet_food_items']['ordinary']))

    w('\n## 4. Food found and picked up\n')
    block('Pickups (not in shops; "x - item." lines, so containers and re-pickups after a drop are included)', [
        ('pickup_food_any', 'Food items picked up (all kinds)'), ('pickup_rations', 'Rations, lembas, cram, K and C picked up'), ('pickup_food_ration', 'Food rations'), ('pickup_lembas_wafer', 'Lembas'),
        ('pickup_K_ration', 'K-rations'), ('pickup_C_ration', 'C-rations'), ('pickup_cram_ration', 'Cram'), ('pickup_tin', 'Tins'), ('pickup_tripe_ration', 'Tripe'), ('pickup_egg', 'Eggs'), ('pickup_fruit_veg', 'Fruit, vegetables and the rest'),
        ('drops_food', 'Food dropped'), ('net_rations_picked', 'Rations picked up minus rations dropped (floor at 0, per game)')])

    w('\n## 5. Shops, soldiers, wishes\n')
    block('Purchases and special sources', [('bought_food', 'Food bought'), ('bought_rations', 'Rations bought'), ('shop_pickups_food', 'Food picked up in shops (unpaid)'), ('soldier_rations', 'K- or C-ration picked up within 12 turns of a soldier kill'),
                                            ('wish_food', 'Food picked up within 3 turns of a wish prompt'), ('wishes_made', 'Wish prompts'), ('food_stolen', 'Food stolen from you')])

    w('\n## 6. Waste, hunger time, prayers\n')
    block('Interrupted and bad meals', [('stop_eating', 'You stop eating'), ('hardtime', "You're having a hard time getting all of it down"), ('choke', 'Choke'), ('vomit', 'Vomit'), ('rotten', 'Rotten food'),
                                        ('tin_opened', 'Tins opened'), ('hungry_msgs', 'Hungry messages'), ('weak_msgs', 'Weak messages'), ('faint_msgs', 'Faint messages'), ('prayers', 'Prayers'), ('prayers_while_weak', 'Prayers while Weak or Fainting')])
    w('\nTime in each hunger state, as a share of tracked turns (status line):\n')
    w('| Window | State | Strong | Ordinary | Verdict |\n|---|---|---|---|---|')
    for win in ('all', 'early'):
        for key, lab in (('time_not_hungry', 'Not hungry'), ('time_satiated', 'Satiated'), ('time_hungry_or_worse', 'Hungry or worse'), ('time_weak_or_worse', 'Weak or worse')):
            v = R[key][win]
            s, o = v['strong']['pooled_per_1000'], v['ordinary']['pooled_per_1000']
            w('| %s | %s | %s%% | %s%% | %s |' % (win, lab, '%.1f (%.1f to %.1f)' % tuple(100 * x for x in s), '%.1f (%.1f to %.1f)' % tuple(100 * x for x in o), v['verdict_rate']))
    w('\nPer meal and per prayer:\n')
    w('| Window | Ratio | Strong | Ordinary | Verdict |\n|---|---|---|---|---|')
    for win in ('all', 'early'):
        for key, lab in (('stop_per_meal', 'Interrupted meals per meal'), ('hardtime_per_meal', 'Too-full warnings per meal'), ('weak_prayer_share', 'Prayers made while Weak, per prayer')):
            v = R[key][win]
            w('| %s | %s | %s | %s | %s |' % (win, lab, fmt_rate(v['strong']['pooled_per_1000']), fmt_rate(v['ordinary']['pooled_per_1000']), v['verdict_rate']))

    w('\n## 7. Hunger drain: rings, amulets and spells\n')
    w('Share of games in which a ring was seen put on or worn (message "x - a ring of NAME (on left hand)" or "You were wearing a ring of NAME", i.e. only identified rings; intervals from account resamples):\n')
    w('| Ring | Strong | Ordinary | Verdict | Strong, well-covered games | Ordinary, well-covered games | Verdict |\n|---|---|---|---|---|---|---|')
    for nm, v in R['rings_worn_message'].items():
        w('| %s | %s | %s | %s | %s | %s | %s |' % (nm, fmt_share(v['strong']), fmt_share(v['ordinary']), v['verdict'], fmt_share(v['strong_well']), fmt_share(v['ordinary_well']), v['verdict_well']))
    w('\nEnd-of-game state of strong players from the final inventory screen (no such screens exist for the ordinary games):\n')
    w('| Measure | Ascended | Near-ascended |\n|---|---|---|')
    de = R['dumplog_end_state']
    keys = [k for k in de.get('ascended', {}) if k not in ('games',)]
    w('| games | %s | %s |' % (de['ascended']['games'], de['near']['games']))
    for k in keys:
        w('| %s | %s | %s |' % (k.replace('_', ' '), de['ascended'][k], de['near'][k]))
    w('\nSpell menus opened (cast attempts; casting costs 2 nutrition per point of Pw, none for a Wizard with Int 17 or more):\n')
    w(HDR)
    w(row(R, 'spell_menus', 'Spell menus opened'))
    w(row(R, 'spell_fail', 'Failed casts'))
    w('\nSpell menus per 1,000 recorded turns by role: ' + '; '.join('%s: strong %s (%d games), ordinary %s (%d games)' % (lab, v['strong']['spell_menus_per_1000'], v['strong']['games'], v['ordinary']['spell_menus_per_1000'], v['ordinary']['games']) for lab, v in R['spell_by_role'].items()) + '\n')
    if 'kills_dumplog' in R:
        w('Check on the kill detector: %s\n' % R['kills_dumplog'])

    w('\n## 8. Game length and nutrition supply\n')
    gl = R['game_length']
    w('Median game: strong %s turns, ordinary %s turns (recorded turns, median per game: %s and %s). A game 6 times longer has about 6 times the total food eaten; the rates per 1,000 turns below remove that.\n' % (
        '{:,}'.format(int(gl['strong']['median_turns'])), '{:,}'.format(int(gl['ordinary']['median_turns'])), '{:,}'.format(int(gl['strong']['recorded_turns_median'])), '{:,}'.format(int(gl['ordinary']['recorded_turns_median']))))
    w('Nutrition eaten per 1,000 recorded turns by source (completed meals only: corpse nutrition from monst.c, food from objects.h, a tin counted as %d, partly eaten and abandoned meals not counted; the hero burns 1,000 per 1,000 turns before rings, regeneration, encumbrance and spells):\n' % TIN_NUTRITION)
    for win in ('all', 'early'):
        w('\n### Nutrition per 1,000 recorded turns (%s)\n' % ('every recorded turn' if win == 'all' else 'game turns 0 to 15,000'))
        w('| Source | Strong: pooled | Ordinary: pooled | Verdict | Strong share of nutrition | Ordinary share |\n|---|---|---|---|---|---|')
        N = R['nutrition'][win]
        sh = N['shares_pct']
        for src in ['total', 'corpses', 'corpses_safe', 'corpses_resist', 'corpses_never', 'food rations', 'lembas and cram', 'K- and C-rations', 'fruit and vegetables', 'tripe, eggs, meat', 'tins']:
            v = N[src]
            w('| %s | %s | %s | %s | %s | %s |' % (src, fmt_rate(v['strong']['pooled_per_1000']), fmt_rate(v['ordinary']['pooled_per_1000']), v['verdict_rate'],
                                                   ('%s%%' % sh['strong'].get(src)) if src in sh['strong'] else '', ('%s%%' % sh['ordinary'].get(src)) if src in sh['ordinary'] else ''))
    w('\n### Late game, 30,000 turns and later (strong players; the ordinary cohort has %s recorded accounts there)\n' % R['late_30000_plus']['ordinary']['kills']['accounts'])
    w('| Measure per 1,000 recorded turns | Strong (%d games, %d accounts) | Ordinary (%d games, %d accounts) |\n|---|---|---|' % (
        R['late_30000_plus']['strong']['kills']['games'], R['late_30000_plus']['strong']['kills']['accounts'], R['late_30000_plus']['ordinary']['kills']['games'], R['late_30000_plus']['ordinary']['kills']['accounts']))
    for key in R['late_30000_plus']['strong']:
        a, b2 = R['late_30000_plus']['strong'][key], R['late_30000_plus']['ordinary'][key]
        f = lambda x: fmt_rate(x.get('pooled_per_1000') or x.get('pooled'))
        w('| %s | %s | %s |' % (key.replace('_', ' '), f(a), f(b2)))
    w('\nNutrition eaten per 1,000 recorded turns with and without a ring of slow digestion seen on the hero (all turns):\n')
    w('| Cohort | Ring | Games | Accounts | Nutrition per 1,000 turns |\n|---|---|---|---|---|')
    for k, v in R['slow_digestion_split'].items():
        for lab, x in v.items():
            w('| %s | %s | %s | %s | %s |' % (k, lab, x['games'], x['accounts'], fmt_rate(x['nutrition_per_1000_recorded_turns'])))
    w('\nRole mix: strong %s; ordinary %s.\n' % (R['roles']['strong'], R['roles']['ordinary']))
    open(path, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    analyze(*sys.argv[1:5])
