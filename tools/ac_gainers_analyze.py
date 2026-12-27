#!/usr/bin/env python3
"""Compare ascender and ordinary games on where their armor class comes from, and on the actions that gain AC.

usage: ac_gainers_analyze.py OUT.json SCAN.jsonl [SCAN2.jsonl ...]
  SCAN.jsonl   merged output of ac_gainers_scan.py (data/ac-gainers-scan/acg.all.jsonl; acg.rawn.jsonl for the rawN pieces)
  OUT.json     data/ac-gainers.json  (tables are written to data/ac-gainers.md by ac_gainers_report.py)

Cells (matched points): XL 3, 5, 8, 10 and turn 3,000, 6,000, 10,000.
  A game is 'reaching' a cell when its recording (from the start of the game) shows Xp >= k (XL cell) or T >= c (turn cell).
  A game is 'covered' when a usable inventory screen exists: for an XL cell the last full-inventory screen shown while the
  status line said Xp = k; for a turn cell the full-inventory screen nearest to c within 500 turns.  The screen's own status
  line AC is used with it, so the decomposition of that screen is exact:
      protection P = 10 - AC = sum over worn armor of (base AC + enchantment - min(erosion, base AC))
                               + enchantment of worn rings of protection + 2 for an amulet of guarding   [do_wear.c find_ac]
                               + other   (other = P minus the listed pieces: priest protection points, the spell of
                                 protection, unidentified or unparsed pieces, rounding of unknown enchantments)
  Weighting: every mean is the mean over accounts of the account's mean over its games, so a prolific account counts once.
  Pooled (per-game) means are written beside them.  Intervals are bootstrap percentile 5 to 95 over accounts (1,000 draws).
"""
import collections, json, os, random, re, statistics, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ac_gainers_lib as L

XL_CELLS = [3, 5, 8, 10]
TURN_CELLS = [3000, 6000, 10000]
SLOTS = list(L.SLOTS)
BOOT = 1000
MAX_READ_GAIN = 4         # an AC change near a read bigger than this is another change (a piece put on), not the read
MAX_REWARD_GAIN = 8
DELTA_WINDOW = 3          # turns after an event within which an AC change is credited to it
TURN_RADIUS = 500
GROUPS = ('ascended', 'ordinary', 'ordinary_15k')   # ordinary_15k: ordinary games whose whole length is 15,000+ turns (survivors)
SRC = ('start', 'wish', 'bought', 'petpick', 'other')


def ac_at(series, T):
    """AC shown at turn T: the last change with time <= T (None before the first)."""
    v = None
    for t, a in series:
        if t > T:
            break
        v = a
    return v


def valid_gain(d, hi):
    return d if d is not None and 1 <= d <= hi else 0


def ac_gain_after(series, T, window=DELTA_WINDOW):
    """AC points gained (positive) by the first AC change in [T, T+window] against the AC shown at T."""
    before = ac_at(series, T - 1) if T > 0 else None
    for t, a in series:
        if T <= t <= T + window:
            if before is not None and a != before:
                return before - a
            before = a if before is None else before
    return None


def reach_time_xl(g, k):
    for t, x in g['xl']:
        if x >= k:
            return t
    return None


UNION_WINDOW = 100


def snapshot_for(snaps, kind, k):
    """The chosen full-inventory screen, with its worn list completed from the other screens of the same game shown within
    UNION_WINDOW turns of it at the same status AC (a menu that leaves worn items out, such as a put-in-container list, is
    completed by the full inventory shown a few turns later; a (being worn) row is true whatever menu it is in)."""
    cands = [s for s in snaps if s['type'] == 'inv' and s['ac'] is not None and s['T'] is not None]
    if kind == 'xl':
        c = [s for s in cands if s['xp'] == k]
        if not c:
            return None
        s0 = c[-1]
    else:
        c = [s for s in cands if abs(s['T'] - k) <= TURN_RADIUS]
        if not c:
            return None
        s0 = min(c, key=lambda s: (abs(s['T'] - k), -s['T']))
    return complete_worn(snaps, s0)


def complete_worn(snaps, s0):
    seen = {}
    for q in snaps:
        if q['ac'] == s0['ac'] and q['T'] is not None and abs(q['T'] - s0['T']) <= UNION_WINDOW and q['xp'] == s0['xp']:
            for w in q['worn']:
                seen.setdefault((w[0], w[1][:30]), w)
    out = dict(s0)
    out['worn'] = list(seen.values())
    out['n_union_added'] = len(out['worn']) - len(s0['worn'])
    return out


def validation(games):
    """Content checks of the decomposition: the unlisted part ('other') of full-inventory screens at XL 1 (should be 0),
    and after / without a recorded priest reward message (start-recorded games)."""
    out = {}
    for grp in ('ascended', 'ordinary'):
        xl1 = []; after = []; without = []
        for g in games:
            if g['group'] != grp:
                continue
            st = g['start']
            for s0 in g['snaps']:
                if s0['type'] != 'inv' or s0['ac'] is None:
                    continue
                d = decompose(complete_worn(g['snaps'], s0))
                if s0['xp'] == 1:
                    xl1.append(d['other'])
                if st is not None and s0['xp'] >= 4 and any(s0['T'] == q['T'] for q in st['snaps']):
                    (after if any(e[0] == 'rew' and e[1] <= s0['T'] for e in st['ev']) else without).append(d['other'])
        out[grp] = {'xl1_screens': len(xl1), 'xl1_share_other_zero': (sum(1 for x in xl1 if x == 0) / len(xl1)) if xl1 else None,
                    'after_reward_screens': len(after), 'after_reward_share_other_positive': (sum(1 for x in after if x > 0) / len(after)) if after else None,
                    'after_reward_median_other': statistics.median(after) if after else None,
                    'no_reward_screens': len(without), 'no_reward_share_other_positive': (sum(1 for x in without if x > 0) / len(without)) if without else None}
    return out


def decompose(s):
    """Per-piece breakdown of a worn-items screen."""
    pieces = {}; rings = 0; guard = 0; unparsed = 0; unknown_ench = 0
    for lt, txt, fl in s['worn']:
        if fl == 'r':
            rp = L.ring_prot(txt)
            if rp:
                rings += rp
            continue
        it = L.parse_item(txt)
        if it is None:
            unparsed += 1; continue
        if it['slot'] == 'amulet':
            guard += it['ac']; continue
        if it['ench'] is None:
            unknown_ench += 1
        pieces[it['slot']] = it       # one piece per slot
    P = 10 - s['ac']
    base = sum(p['ac'] for p in pieces.values())
    ench = sum(p['ench'] or 0 for p in pieces.values())
    ero = -sum(min(p['ero'], p['ac']) for p in pieces.values())
    other = P - base - ench - ero - rings - guard
    return {'P': P, 'base': base, 'ench': ench, 'ero': ero, 'rings': rings, 'guard': guard, 'other': other,
            'nslots': len(pieces), 'pieces': pieces, 'unparsed': unparsed, 'unknown_ench': unknown_ench}


def name_key(text):
    r, _ = L.find_armor(text)
    return r['name'] if r else None


def acquisitions(g, t_end):
    """Names of armor objects the recording shows as wished, bought, pet-picked or in the opening kit before t_end."""
    wished = set(); bought = set(); pet = set(); start = set()
    ev = [e for e in g['ev'] if e[1] is not None and e[1] <= t_end]
    wishT = [e for e in ev if e[0] == 'wish']
    for w in wishT:
        for e in ev:
            if e[0] == 'got' and w[1] <= e[1] <= w[1] + 3:
                k = name_key(e[5])
                if k:
                    wished.add(k)
    for e in ev:
        if e[0] == 'bought':
            k = name_key(e[5])
            if k: bought.add(k)
        elif e[0] == 'petpick':
            k = name_key(e[6])
            if k: pet.add(k)
    for s in g['snaps']:
        if s['type'] == 'inv' and s['T'] is not None and s['T'] <= 300:
            for lt, txt, fl in s['worn']:
                it = L.parse_item(txt)
                if it and fl == 'w':
                    start.add(it['name'])
    return start, wished, bought, pet


def actions_upto(g, t_end):
    """Counts of the AC-gaining actions in the recording up to turn t_end, with measured AC points."""
    c = collections.Counter(); pts = collections.Counter()
    for e in g['ev']:
        if e[1] is None or e[1] > t_end:
            continue
        k = e[0]
        if k == 'glow':
            item, color, viol, dur, evap = e[5], e[6], e[7], e[8], e[9]
            if evap:
                c['enchant_evaporated'] += 1
            elif color == 'black':
                c['enchant_black'] += 1
                d = ac_gain_after(g['ac'], e[1])
                pts['enchant_black'] += d if d is not None else 0
            elif viol:
                c['enchant_violent_zero'] += 1
            else:
                c['enchant_silver'] += 1
                d = ac_gain_after(g['ac'], e[1])
                if d is None or not 1 <= d <= MAX_READ_GAIN:
                    c['enchant_silver_unmeasured'] += 1
                else:
                    pts['enchant_silver'] += d
        elif k == 'merge':
            c['scales_merged'] += 1
        elif k == 'rew':
            c['priest_rewards'] += 1
            d = ac_gain_after(g['ac'], e[1])
            if d is None or not 1 <= d <= MAX_REWARD_GAIN:
                c['priest_rewards_unmeasured'] += 1
            else:
                pts['priest'] += d
        elif k == 'gen': c['priest_no_gain'] += 1
        elif k == 'offer': c['priest_offers'] += 1
        elif k == 'cheap': c['priest_cheapskate'] += 1
        elif k == 'spellprot': c['spell_protection_casts'] += 1
        elif k == 'wish': c['wishes'] += 1
        elif k == 'bought':
            c['shop_purchases_armor'] += 1 if name_key(e[5]) else 0
            c['shop_purchases_all'] += 1
        elif k == 'petpick': c['pet_armor_pickups'] += 1
        elif k == 'wear': c['wear_messages'] += 1
    # wished armor: a wish followed within 3 turns by a pick-up row for an armor item
    for w in [e for e in g['ev'] if e[0] == 'wish' and e[1] is not None and e[1] <= t_end]:
        if any(e[0] == 'got' and w[1] <= e[1] <= w[1] + 3 for e in g['ev']):
            c['wishes_armor'] += 1
    return c, pts


def piece_order(p):
    m = re.search(r'-(\d{4}-\d\d-\d\d\.[\d_.]+)\.ttyrec', p['id'])
    return (m.group(1) if m else '', p['id'])      # the undated file first, then by date, as pace_curves does


def merge_games(pieces):
    """One entry per game (xlog key): the piece recorded from the start (first T <= 300; the undated file first, as
    pace_curves does) supplies the action history, the AC and XL series; the screens of every piece of the game feed the
    composition cells."""
    by = collections.defaultdict(list)
    for p in pieces:
        by[p['key']].append(p)
    games = []
    for key, ps in by.items():
        ps.sort(key=piece_order)
        starts = [p for p in ps if p['first_T'] is not None and p['first_T'] <= 300]
        st = starts[0] if starts else None
        games.append({'key': key, 'name': ps[0]['name'], 'group': ps[0]['group'], 'role': ps[0]['role'], 'start': st,
                      'turns': ps[0]['turns'],
                      'snaps': [s for p in ps for s in p['snaps'] if s['T'] is not None],
                      'pieces': ps})
    return games


def build_cells(games):
    cells = {}
    todo = [('xl', k) for k in XL_CELLS] + [('turn', c) for c in TURN_CELLS]
    for kind, k in todo:
        name = ('XL%d' % k) if kind == 'xl' else ('T%d' % k)
        cell = {g: {'reaching': [], 'covered': [], 'covered_start': []} for g in GROUPS}
        for g in games:
            groups = [g['group']] + (['ordinary_15k'] if g['group'] == 'ordinary' and g['turns'] >= 15000 else [])
            st = g['start']
            rec = {'acct': g['name'], 'id': g['key'], 'role': g['role']}
            if st is not None:
                if kind == 'xl':
                    t = reach_time_xl(st, k)
                else:
                    t = k if (st['last_T'] is not None and st['last_T'] >= k) else None
                if t is not None:
                    rec.update({'t': t, 'ac': ac_at(st['ac'], t)})
                    rec['act'], rec['pts'] = actions_upto(st, t)
                    a_first = st['ac'][0][1] if st['ac'] else None
                    rec['ac0'] = a_first
                    rec['ac_cause'] = dict(attribute_changes(st, st['first_T'], t, a_first)) if a_first is not None else {}
                    for grp in groups:
                        cell[grp]['reaching'].append(rec)
            s = snapshot_for(g['snaps'], kind, k)
            if s is None:
                continue
            d = decompose(s)
            rec2 = {'acct': g['name'], 'id': g['key'], 'role': g['role'], 'snap_T': s['T'], 'snap_ac': s['ac'], 'd': d}
            src_ev = st if st is not None else {'ev': [], 'snaps': []}
            start, wished, bought, pet = acquisitions(src_ev, s['T']) if st is not None else (set(), set(), set(), set())
            rec2['src'] = {slot: ('start' if p['name'] in start else 'wish' if p['name'] in wished else 'bought' if p['name'] in bought
                                  else 'petpick' if p['name'] in pet else 'other') for slot, p in d['pieces'].items()}
            rec2['has_start_piece'] = st is not None
            if st is not None:
                rec2['priest_pts'] = sum(valid_gain(ac_gain_after(st['ac'], e[1]), MAX_REWARD_GAIN) for e in st['ev'] if e[0] == 'rew' and e[1] <= s['T'])
            for grp in groups:
                cell[grp]['covered'].append(rec2)
                if st is not None and any(s['T'] == q['T'] for q in st['snaps']):
                    cell[grp]['covered_start'].append(rec2)
        cells[name] = cell
    return cells


def attribute_changes(p, e, x, a0):
    """Net AC points gained by cause in [e, x]: each change of the status AC is credited to the event seen in the 3 turns
    before it (a piece taken off and put on again cancels).  Causes: enchant (a glow message), priest (a reward), spell
    (the protection spell), equipment (a wear, take-off, dressing or pick-up message), unattributed."""
    net = collections.Counter(); prev = a0
    for t, a in p['ac']:
        if t < e or t > x:
            continue
        d = prev - a
        prev = a
        if d == 0:
            continue
        kinds = {q[0] for q in p['ev'] if q[1] is not None and t - 3 <= q[1] <= t}
        if 'glow' in kinds:
            cause = 'enchant'
        elif 'rew' in kinds:
            cause = 'priest'
        elif 'spellprot' in kinds:
            cause = 'spell'
        elif kinds & {'wear', 'dress', 'off', 'got', 'bought'}:
            cause = 'equipment'
        else:
            cause = 'unattributed'
        net[cause] += d
    return net


def span_stats(games):
    """Per complete XL span (entry and exit of an Xp value both seen inside a piece, any piece of the game): the AC change
    during the span split by cause, and the AC-gaining actions in it.  A change of the status AC is credited to the
    event seen in the 3 turns before it."""
    rows = []
    for g in games:
        for p in g['pieces']:
            xl = p['xl']
            for i in range(len(xl) - 1):
                if i == 0 and not (p['first_T'] is not None and p['first_T'] <= 300 and xl[0][1] == 1):
                    continue
                j = xl[i][1]; e = xl[i][0]; x = xl[i + 1][0]
                if xl[i + 1][1] != j + 1 or x < e:
                    continue          # an Xp jump of 2 or more (level drain / potion) is not a plain span
                ev = [q for q in p['ev'] if q[1] is not None and e <= q[1] <= x]
                acs = [(t, a) for t, a in p['ac'] if e <= t <= x]
                a0 = ac_at(p['ac'], e); a1 = ac_at(p['ac'], x)
                if a0 is None or a1 is None:
                    continue
                net = attribute_changes(p, e, x, a0)
                c = collections.Counter(q[0] for q in ev)
                rows.append({'acct': g['name'], 'group': g['group'], 'xl': j, 'turns': x - e, 'net': a0 - a1,
                             'net_by_cause': dict(net), 'ev': dict(c),
                             'silver': sum(1 for q in ev if q[0] == 'glow' and q[6] in ('silver', '-') and not q[9] and q[7] != 'violently'),
                             'bought_armor': sum(1 for q in ev if q[0] == 'bought' and name_key(q[5])),
                             'wish_armor': sum(1 for q in ev if q[0] == 'wish' and any(r[0] == 'got' and q[1] <= r[1] <= q[1] + 3 for r in p['ev']))})
    return rows


# ---------------------------------------------------------------- aggregation


def acc_mean(items, f):
    """Mean over accounts of the account's mean of f(item) (items with f None skipped).  Returns (mean, pooled, n_games, n_accts)."""
    by = collections.defaultdict(list)
    for it in items:
        v = f(it)
        if v is not None:
            by[it['acct']].append(v)
    if not by:
        return None, None, 0, 0
    am = [statistics.fmean(v) for v in by.values()]
    allv = [x for v in by.values() for x in v]
    return statistics.fmean(am), statistics.fmean(allv), len(allv), len(by)


def acc_median(items, f):
    by = collections.defaultdict(list)
    for it in items:
        v = f(it)
        if v is not None:
            by[it['acct']].append(v)
    if not by:
        return None, 0, 0
    return statistics.median([statistics.median(v) for v in by.values()]), sum(len(v) for v in by.values()), len(by)


def bootstrap(items_a, items_o, fn, n=BOOT, seed=7):
    """Percentile 5-95 interval of fn(sample_a, sample_o) resampling accounts within each group."""
    rnd = random.Random(seed)

    def split(items):
        by = collections.defaultdict(list)
        for it in items:
            by[it['acct']].append(it)
        return list(by.values())
    A = split(items_a); O = split(items_o)
    if len(A) < 2 or len(O) < 2:
        return None
    out = []
    for _ in range(n):
        # a repeated draw of an account stays a separate account: the key carries the draw number
        sa = [dict(it, acct=(it['acct'], j)) for j, acc in enumerate(rnd.choice(A) for _ in A) for it in acc]
        so = [dict(it, acct=(it['acct'], j)) for j, acc in enumerate(rnd.choice(O) for _ in O) for it in acc]
        out.append(fn(sa, so))
    out = sorted(x for x in out if x is not None)
    if not out:
        return None
    return [out[int(0.05 * len(out))], out[min(len(out) - 1, int(0.95 * len(out)))]]


def feature(name):
    return lambda it: it['d'][name]


COMP = ['P', 'base', 'ench', 'ero', 'rings', 'guard', 'other']


def slot_stats(items, slot):
    """share wearing, mean base AC and mean enchantment given worn (account weighted), mean contribution."""
    def w(it): return 1.0 if slot in it['d']['pieces'] else 0.0
    def b(it): return it['d']['pieces'][slot]['ac'] if slot in it['d']['pieces'] else 0.0
    def e(it):
        p = it['d']['pieces'].get(slot)
        return ((p['ench'] or 0) - min(p['ero'], p['ac'])) if p else 0.0
    pw = acc_mean(items, w)[0]; pb = acc_mean(items, b)[0]; pe = acc_mean(items, e)[0]
    return pw, pb, pe


def gap_decomp(ia, io):
    """Per slot: contribution = p*(b+e) with p share wearing, b mean base AC given worn, e mean (ench - erosion) given worn.
    gap = (p_a - p_o)(b_o + e_o)  [filled slots]  +  p_a (b_a - b_o)  [base armor choice]  +  p_a (e_a - e_o)  [enchantment net of erosion]."""
    out = {}
    for s in SLOTS:
        pa, ba, ea = slot_stats(ia, s); po, bo, eo = slot_stats(io, s)
        if None in (pa, po):
            continue
        # ba, ea are means over all games (0 when empty): convert to given-worn
        qa = ba / pa if pa else 0; ra = ea / pa if pa else 0
        qo = bo / po if po else 0; ro = eo / po if po else 0
        out[s] = {'share_a': pa, 'share_o': po, 'base_a': qa, 'base_o': qo, 'ench_a': ra, 'ench_o': ro,
                  'contrib_a': pa * (qa + ra), 'contrib_o': po * (qo + ro),
                  'fill': (pa - po) * (qo + ro), 'base_choice': pa * (qa - qo), 'enchant': pa * (ra - ro)}
    return out


def role_adjusted(A, O):
    """Components of the ordinary games re-weighted to the ascenders' role mix (share of covered ascender games per role;
    a role with no ordinary game is dropped and the weights renormalised), and the ascender-minus-adjusted gap."""
    w = collections.Counter(r['role'] for r in A)
    roles = [r for r in w if any(o['role'] == r for o in O)]
    tot = sum(w[r] for r in roles)
    if not roles or tot == 0:
        return None
    out = {'roles_used': {r: w[r] / tot for r in roles}, 'ordinary_adjusted': {}, 'gap_vs_adjusted': {}}
    for c in COMP:
        v = 0.0
        for r in roles:
            m = acc_mean([o for o in O if o['role'] == r], feature(c))[0]
            v += w[r] / tot * m
        out['ordinary_adjusted'][c] = v
        a = acc_mean(A, feature(c))[0]
        out['gap_vs_adjusted'][c] = a - v
    return out


def summarize_cell(cell):
    out = {}
    for grp in GROUPS:
        rc = cell[grp]['reaching']; cv = cell[grp]['covered']
        o = {'reaching_games': len(rc), 'reaching_accounts': len({r['acct'] for r in rc}),
             'covered_games': len(cv), 'covered_accounts': len({r['acct'] for r in cv})}
        m, n, na = acc_median(rc, lambda r: r['ac'])
        o['status_ac_all_reaching'] = {'median': m, 'n': n, 'accounts': na,
                                       'mean': acc_mean(rc, lambda r: r['ac'])[0]}
        m, n, na = acc_median(cv, lambda r: r['snap_ac'])
        o['status_ac_covered'] = {'median': m, 'n': n, 'accounts': na}
        cs = cell[grp]['covered_start']
        o['covered_start_games'] = len(cs)
        o['other_split_start_pieces'] = {
            'priest_points_measured': acc_mean(cs, lambda r: r['priest_pts'])[0],
            'other_minus_priest': acc_mean(cs, lambda r: r['d']['other'] - r['priest_pts'])[0]}
        o['components_start_pieces_only'] = {c: acc_mean(cs, feature(c))[0] for c in COMP}
        o['components'] = {}
        for c in COMP:
            am, pm, n, na = acc_mean(cv, feature(c))
            o['components'][c] = {'acct_mean': am, 'pooled_mean': pm, 'n': n, 'accounts': na}
        am, pm, n, na = acc_mean(cv, feature('nslots'))
        o['slots_filled'] = {'acct_mean': am, 'pooled_mean': pm}
        o['unknown_ench_pieces_per_game'] = acc_mean(cv, feature('unknown_ench'))[0]
        o['unparsed_rows_per_game'] = acc_mean(cv, feature('unparsed'))[0]
        o['share_residual_positive'] = acc_mean(cv, lambda r: 1.0 if r['d']['other'] > 0 else 0.0)[0]
        o['share_ring_of_protection'] = acc_mean(cv, lambda r: 1.0 if r['d']['rings'] else 0.0)[0]
        o['share_amulet_of_guarding'] = acc_mean(cv, lambda r: 1.0 if r['d']['guard'] else 0.0)[0]
        # pieces worn per slot
        o['slots'] = {}
        for s in SLOTS:
            pw, pb, pe = slot_stats(cv, s)
            o['slots'][s] = {'share': pw, 'mean_base_all': pb, 'mean_ench_net_all': pe}
        # kinds worn per slot: shares of covered games
        kinds = {}
        for s in SLOTS:
            cnt = collections.defaultdict(list)
            for r in cv:
                p = r['d']['pieces'].get(s)
                cnt[r['acct']].append(p['name'] if p else '(none)')
            names = set(x for v in cnt.values() for x in v)
            kinds[s] = {n_: statistics.fmean(statistics.fmean([1.0 if x == n_ else 0.0 for x in v]) for v in cnt.values())
                        for n_ in names}
        o['kinds'] = {s: dict(sorted(kinds[s].items(), key=lambda kv: -kv[1])[:12]) for s in SLOTS}
        # enchantment given worn, medians
        o['ench_given_worn'] = {}
        for s in SLOTS:
            vals = [(r['acct'], r['d']['pieces'][s]['ench']) for r in cv if s in r['d']['pieces'] and r['d']['pieces'][s]['ench'] is not None]
            by = collections.defaultdict(list)
            for a, v in vals: by[a].append(v)
            o['ench_given_worn'][s] = {'mean': statistics.fmean(statistics.fmean(v) for v in by.values()) if by else None,
                                       'share_plus': statistics.fmean(statistics.fmean([1.0 if x > 0 else 0.0 for x in v]) for v in by.values()) if by else None,
                                       'n': len(vals)}
        # acquisition source of the worn pieces (share of pieces by source, account weighted)
        srcs = {}
        for s in SLOTS + ['all']:
            def f(srcname, s=s):
                def g_(r):
                    ps = r['src'] if s == 'all' else ({s: r['src'][s]} if s in r['src'] else {})
                    if not ps: return None
                    return sum(1.0 for v in ps.values() if v == srcname) / len(ps) if s == 'all' else (1.0 if ps[s] == srcname else 0.0)
                return g_
            srcs[s] = {n_: acc_mean(cv, f(n_))[0] for n_ in SRC}
        o['source_of_worn_pieces'] = srcs
        # actions up to the cell point
        acts = {}
        keys = set()
        for r in rc:
            keys |= set(r['act']) | set(r['pts'])
        for k in sorted(keys):
            vals_c = lambda r, k=k: float(r['act'].get(k, 0)) if k in r['act'] else float(r['pts'].get(k, 0))
            mean, pooled, n, na = acc_mean(rc, vals_c)
            share = acc_mean(rc, lambda r: 1.0 if vals_c(r) > 0 else 0.0)[0]
            acts[k] = {'mean_per_game': mean, 'pooled_mean': pooled, 'share_games_any': share}
        o['actions'] = acts
        o['ac_gain_since_start'] = {
            'start_ac': acc_mean(rc, lambda r: r.get('ac0'))[0],
            'ac_now': acc_mean(rc, lambda r: r['ac'])[0],
            'total_gain': acc_mean(rc, lambda r: (r['ac0'] - r['ac']) if r.get('ac0') is not None and r['ac'] is not None else None)[0],
            'by_cause': {c: acc_mean(rc, lambda r, c=c: r['ac_cause'].get(c, 0) if r.get('ac0') is not None else None)[0] for c in CAUSES}}
        o['ac_points_measured'] = {k: acc_mean(rc, lambda r, k=k: float(r['pts'].get(k, 0)))[0] for k in ('enchant_silver', 'enchant_black', 'priest')}
        # armor-wish path: share of games with >= 1 armor wish before the point
        o['by_role'] = dict(collections.Counter(r['role'] for r in rc))
        out[grp] = o
    A = cell['ascended']['covered']
    for key, grp in (('gap', 'ordinary'), ('gap_vs_ordinary_15k', 'ordinary_15k')):
        O = cell[grp]['covered']
        out[key] = {'components': {}, 'slot_decomposition': gap_decomp(A, O), 'role_adjusted': role_adjusted(A, O)}
        for c in COMP:
            a_ = out['ascended']['components'][c]['acct_mean']; o_ = out[grp]['components'][c]['acct_mean']
            if a_ is None or o_ is None:
                continue
            ci = bootstrap(A, O, lambda sa, so, c=c: (acc_mean(sa, feature(c))[0] or 0) - (acc_mean(so, feature(c))[0] or 0),
                           n=BOOT if key == 'gap' else 300)
            out[key]['components'][c] = {'gap': a_ - o_, 'ci90': ci}
    return out


CAUSES = ('enchant', 'priest', 'spell', 'equipment', 'unattributed')
BUCKETS = [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11, 14)]


def summarize_spans(rows):
    out = {}
    for grp in ('ascended', 'ordinary'):
        out[grp] = {}
        for lo, hi in BUCKETS:
            rs = [r for r in rows if r['group'] == grp and lo <= r['xl'] <= hi]
            if not rs:
                continue
            o = {'spans': len(rs), 'accounts': len({r['acct'] for r in rs}), 'games': None}
            o['turns'] = acc_mean(rs, lambda r: r['turns'])[0]
            o['net_ac_gain'] = acc_mean(rs, lambda r: r['net'])[0]
            for cause in CAUSES:
                o['net_' + cause] = acc_mean(rs, lambda r, c=cause: r['net_by_cause'].get(c, 0))[0]
            for k in ('rew', 'gen', 'offer', 'spellprot', 'wish', 'petpick', 'merge', 'wear'):
                o['n_' + k] = acc_mean(rs, lambda r, k=k: r['ev'].get(k, 0))[0]
            o['n_bought_armor'] = acc_mean(rs, lambda r: r['bought_armor'])[0]
            o['n_enchant_silver'] = acc_mean(rs, lambda r: r['silver'])[0]
            o['n_wish_armor'] = acc_mean(rs, lambda r: r['wish_armor'])[0]
            o['share_with_silver_read'] = acc_mean(rs, lambda r: 1.0 if r['silver'] else 0.0)[0]
            o['share_with_priest_reward'] = acc_mean(rs, lambda r: 1.0 if r['ev'].get('rew') else 0.0)[0]
            o['share_with_spellprot'] = acc_mean(rs, lambda r: 1.0 if r['ev'].get('spellprot') else 0.0)[0]
            o['share_with_wish'] = acc_mean(rs, lambda r: 1.0 if r['ev'].get('wish') else 0.0)[0]
            o['share_with_armor_wish'] = acc_mean(rs, lambda r: 1.0 if r['wish_armor'] else 0.0)[0]
            o['share_with_armor_purchase'] = acc_mean(rs, lambda r: 1.0 if r['bought_armor'] else 0.0)[0]
            out[grp]['%d-%d' % (lo, hi)] = o
    # gaps with bootstrap over accounts for net gain and the causes
    out['gap'] = {}
    for lo, hi in BUCKETS:
        ra = [r for r in rows if r['group'] == 'ascended' and lo <= r['xl'] <= hi]
        ro = [r for r in rows if r['group'] == 'ordinary' and lo <= r['xl'] <= hi]
        if not ra or not ro:
            continue
        g = {}
        for name, f in [('net_ac_gain', lambda r: r['net'])] + [('net_' + c, (lambda r, c=c: r['net_by_cause'].get(c, 0))) for c in CAUSES]:
            a = acc_mean(ra, f)[0]; b = acc_mean(ro, f)[0]
            ci = bootstrap(ra, ro, lambda sa, so, f=f: acc_mean(sa, f)[0] - acc_mean(so, f)[0], n=400)
            g[name] = {'gap': a - b, 'ci90': ci}
        out['gap']['%d-%d' % (lo, hi)] = g
    return out


def per_event_constants(pieces):
    """Mean AC gain per enchant-armor read and per priest reward over the events whose AC change is plausibly theirs."""
    r = []; w = []
    for p in pieces:
        for e in p['ev']:
            if e[1] is None:
                continue
            if e[0] == 'glow' and e[6] in ('silver', '-') and not e[9] and e[7] != 'violently':
                d = ac_gain_after(p['ac'], e[1])
                if d is not None and 1 <= d <= MAX_READ_GAIN:
                    r.append(d)
            elif e[0] == 'rew':
                d = ac_gain_after(p['ac'], e[1])
                if d is not None and 1 <= d <= MAX_REWARD_GAIN:
                    w.append(d)
    return {'ac_per_enchant_read': statistics.fmean(r), 'enchant_reads_measured': len(r), 'ac_per_priest_reward': statistics.fmean(w), 'priest_rewards_measured': len(w)}


def main(outj, *scanfs):
    pieces = [json.loads(l) for f in scanfs for l in open(f)]
    games = merge_games(pieces)
    cells = build_cells(games)
    spans = span_stats(games)
    res = {'meta': {'pieces_scanned': len(pieces), 'games': len(games),
                    'groups': dict(collections.Counter(g['group'] for g in games)),
                    'accounts': {gr: len({g['name'] for g in games if g['group'] == gr}) for gr in ('ascended', 'ordinary')},
                    'games_with_start_piece': dict(collections.Counter(g['group'] for g in games if g['start'] is not None)),
                    **per_event_constants(pieces), 'xl_cells': XL_CELLS, 'turn_cells': TURN_CELLS, 'bootstrap_draws': BOOT, 'turn_radius': TURN_RADIUS,
                    'delta_window': DELTA_WINDOW},
           'cells': {name: summarize_cell(cell) for name, cell in cells.items()},
           'spans': summarize_spans(spans), 'validation': validation(games)}
    json.dump(res, open(outj, 'w'), indent=1)
    print(json.dumps(res['meta']))


if __name__ == '__main__':
    main(*sys.argv[1:])
