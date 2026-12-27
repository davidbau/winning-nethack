#!/usr/bin/env python3
"""Compare ascender and ordinary games on where their armor class comes from, and on the actions that gain AC.

usage: ac_gainers_analyze.py SCAN.jsonl OUT.json [OUT.md]
  SCAN.jsonl   the merged output of ac_gainers_scan.py (data/ac-gainers-scan/acg.all.jsonl)
  OUT.json     data/ac-gainers.json;  OUT.md  data/ac-gainers.md (tables written by ac_gainers_report.py from OUT.json)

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
DELTA_WINDOW = 3          # turns after an event within which an AC change is credited to it
TURN_RADIUS = 500
SRC = ('start', 'wish', 'bought', 'petpick', 'other')


def ac_at(series, T):
    """AC shown at turn T: the last change with time <= T (None before the first)."""
    v = None
    for t, a in series:
        if t > T:
            break
        v = a
    return v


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


def snapshot_for(snaps, kind, k):
    cands = [s for s in snaps if s['type'] in ('inv', 'armor') and s['ac'] is not None and s['T'] is not None]
    if kind == 'xl':
        c = [s for s in cands if s['xp'] == k and s['type'] == 'inv']
        return c[-1] if c else None
    c = [s for s in cands if s['type'] == 'inv' and abs(s['T'] - k) <= TURN_RADIUS]
    return min(c, key=lambda s: (abs(s['T'] - k), -s['T'])) if c else None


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
                if d is None:
                    c['enchant_silver_unmeasured'] += 1
                else:
                    pts['enchant_silver'] += d
        elif k == 'merge':
            c['scales_merged'] += 1
        elif k == 'rew':
            c['priest_rewards'] += 1
            d = ac_gain_after(g['ac'], e[1])
            if d is None:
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


def merge_games(pieces):
    """One entry per game (xlog key): the piece recorded from the start (first T <= 300; the undated file first, as
    pace_curves does) supplies the action history, the AC and XL series; the screens of every piece of the game feed the
    composition cells."""
    by = collections.defaultdict(list)
    for p in pieces:
        by[p['key']].append(p)
    games = []
    for key, ps in by.items():
        ps.sort(key=lambda p: p['id'])
        starts = [p for p in ps if p['first_T'] is not None and p['first_T'] <= 300]
        st = starts[0] if starts else None
        games.append({'key': key, 'name': ps[0]['name'], 'group': ps[0]['group'], 'role': ps[0]['role'], 'start': st,
                      'snaps': [s for p in ps for s in p['snaps'] if s['T'] is not None],
                      'pieces': ps})
    return games


def build_cells(games):
    cells = {}
    todo = [('xl', k) for k in XL_CELLS] + [('turn', c) for c in TURN_CELLS]
    for kind, k in todo:
        name = ('XL%d' % k) if kind == 'xl' else ('T%d' % k)
        cell = {g: {'reaching': [], 'covered': [], 'covered_start': []} for g in ('ascended', 'ordinary')}
        for g in games:
            grp = g['group']; st = g['start']
            rec = {'acct': g['name'], 'id': g['key'], 'role': g['role']}
            if st is not None:
                if kind == 'xl':
                    t = reach_time_xl(st, k)
                else:
                    t = k if (st['last_T'] is not None and st['last_T'] >= k) else None
                if t is not None:
                    rec.update({'t': t, 'ac': ac_at(st['ac'], t)})
                    rec['act'], rec['pts'] = actions_upto(st, t)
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
            cell[grp]['covered'].append(rec2)
            if st is not None and any(s['T'] == q['T'] for q in st['snaps']):
                cell[grp]['covered_start'].append(rec2)
        cells[name] = cell
    return cells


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
                net = collections.Counter()
                prev = a0
                for t, a in acs:
                    d = prev - a
                    prev = a
                    if d == 0:
                        continue
                    near = [q for q in p['ev'] if q[1] is not None and t - 3 <= q[1] <= t]
                    kinds = {q[0] for q in near}
                    if any(q[0] == 'glow' and q[6] in ('silver', '-') and not q[9] for q in near):
                        cause = 'enchant'
                    elif any(q[0] == 'glow' for q in near):
                        cause = 'enchant'   # black or violent glow: the sign shows in the change itself
                    elif 'rew' in kinds:
                        cause = 'priest'
                    elif 'spellprot' in kinds:
                        cause = 'spell'
                    elif kinds & {'wear', 'dress', 'off', 'got', 'bought'}:
                        cause = 'equipment'
                    else:
                        cause = 'unattributed'
                    net[cause] += d       # a piece taken off and put on again cancels
                c = collections.Counter(q[0] for q in ev)
                rows.append({'acct': g['name'], 'group': g['group'], 'xl': j, 'turns': x - e, 'net': a0 - a1,
                             'net_by_cause': dict(net), 'ev': dict(c),
                             'silver': sum(1 for q in ev if q[0] == 'glow' and q[6] in ('silver', '-') and not q[9] and q[7] != 'violently'),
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


def summarize_cell(cell):
    out = {}
    for grp in ('ascended', 'ordinary'):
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
        o['ac_points_measured'] = {k: acc_mean(rc, lambda r, k=k: float(r['pts'].get(k, 0)))[0] for k in ('enchant_silver', 'enchant_black', 'priest')}
        # armor-wish path: share of games with >= 1 armor wish before the point
        o['by_role'] = dict(collections.Counter(r['role'] for r in rc))
        out[grp] = o
    A = cell['ascended']['covered']; O = cell['ordinary']['covered']
    out['gap'] = {'components': {}, 'slot_decomposition': gap_decomp(A, O)}
    for c in COMP:
        a = out['ascended']['components'][c]['acct_mean']; o_ = out['ordinary']['components'][c]['acct_mean']
        if a is None or o_ is None:
            continue
        ci = bootstrap(A, O, lambda sa, so, c=c: (acc_mean(sa, feature(c))[0] or 0) - (acc_mean(so, feature(c))[0] or 0))
        out['gap']['components'][c] = {'gap': a - o_, 'ci90': ci}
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
            for k in ('rew', 'gen', 'offer', 'spellprot', 'wish', 'bought', 'petpick', 'merge', 'wear'):
                o['n_' + k] = acc_mean(rs, lambda r, k=k: r['ev'].get(k, 0))[0]
            o['n_enchant_silver'] = acc_mean(rs, lambda r: r['silver'])[0]
            o['n_wish_armor'] = acc_mean(rs, lambda r: r['wish_armor'])[0]
            o['share_with_silver_read'] = acc_mean(rs, lambda r: 1.0 if r['silver'] else 0.0)[0]
            o['share_with_priest_reward'] = acc_mean(rs, lambda r: 1.0 if r['ev'].get('rew') else 0.0)[0]
            o['share_with_spellprot'] = acc_mean(rs, lambda r: 1.0 if r['ev'].get('spellprot') else 0.0)[0]
            o['share_with_wish'] = acc_mean(rs, lambda r: 1.0 if r['ev'].get('wish') else 0.0)[0]
            o['share_with_armor_wish'] = acc_mean(rs, lambda r: 1.0 if r['wish_armor'] else 0.0)[0]
            o['share_with_purchase'] = acc_mean(rs, lambda r: 1.0 if r['ev'].get('bought') else 0.0)[0]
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


def main(scanf, outj):
    pieces = [json.loads(l) for l in open(scanf)]
    games = merge_games(pieces)
    cells = build_cells(games)
    spans = span_stats(games)
    res = {'meta': {'pieces_scanned': len(pieces), 'games': len(games),
                    'groups': dict(collections.Counter(g['group'] for g in games)),
                    'accounts': {gr: len({g['name'] for g in games if g['group'] == gr}) for gr in ('ascended', 'ordinary')},
                    'games_with_start_piece': dict(collections.Counter(g['group'] for g in games if g['start'] is not None)),
                    'xl_cells': XL_CELLS, 'turn_cells': TURN_CELLS, 'bootstrap_draws': BOOT, 'turn_radius': TURN_RADIUS,
                    'delta_window': DELTA_WINDOW},
           'cells': {name: summarize_cell(cell) for name, cell in cells.items()},
           'spans': summarize_spans(spans)}
    json.dump(res, open(outj, 'w'), indent=1)
    print(json.dumps(res['meta']))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
