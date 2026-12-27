#!/usr/bin/env python3
"""Reads of scrolls of enchant armor: per-read records and the per-game tables (questions 1 and 2 of the enchant-armor study).

usage: enchant_armor_reads.py SCAN.jsonl OUT.json
SCAN.jsonl is the merged output of enchant_armor_scan.py.  Per read the record holds slot, piece, T / Dlvl / XL, the gain s
(glow message: "for a moment" is s = 1, "violently" s = 0; "for a while" is s >= 2 and the status-line AC change gives the
value), the piece's enchantment before the read (from the last "You are now wearing" / "You finish taking off" /
inventory row of that slot) and the evidence of the scroll's BUC.  See enchant_armor_report.py for the tables."""
import collections, json, os, re, statistics, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import enchant_armor_lib as E

GROUPS = ('ascended', 'near', 'ordinary')
SLOT_ORDER = ('body', 'cloak', 'shirt', 'helm', 'gloves', 'boots', 'shield')
SUPPLY_WINDOW = 5000      # turns after a holy-water dip within which a read counts as drawing on the blessed stock
ROW_WINDOW = 2000
STRIP_BEFORE = 60
WEAR_AFTER = 150


def acct(g):
    return g['name']


def slot_timeline(g):
    """Per slot, [(T, enchant or None, text, kind)] from wear / off / wrow events."""
    tl = collections.defaultdict(list)
    for e in g['ev']:
        if e[0] in ('wear', 'off', 'wrow'):
            sl, row = E.armor_info(e[5])
            if sl:
                tl[sl].append((e[1], E.enchant_of(e[5]), e[5], e[0], row['name'] if row else None))
    return tl


def worn_state_at(g, T, conf_window=1500):
    """Slots worn at T from the event stream (wrow adds, wear adds, off removes) and whether a wrow row was seen in the
    window before T (so the state is not just a guess from partial information)."""
    state = {}; last_row = None
    for e in g['ev']:
        if e[1] > T:
            break
        if e[0] in ('wear', 'wrow'):
            sl, row = E.armor_info(e[5])
            if sl:
                state[sl] = e[5]
            if e[0] == 'wrow':
                last_row = e[1]
        elif e[0] == 'off':
            sl, row = E.armor_info(e[5])
            if sl:
                state.pop(sl, None)
    return state, (last_row is not None and T - last_row <= conf_window)


def collect_reads(g):
    """The enchant-armor reads of a game, time ordered."""
    tl = slot_timeline(g)
    reads = []
    evs = g['ev']
    for i, e in enumerate(evs):
        kind = e[0]
        if kind not in ('glow', 'conf', 'skin', 'merge', 'purple', 'warm'):
            continue
        T, xl, ac, d = e[1], e[2], e[3], e[4]
        r = {'kind': kind, 'T': T, 'xl': xl, 'd': d, 'ac_before': ac}
        sl = row = None
        if kind == 'glow':
            name, col, vio, dur, evap = e[5:10]
            sl, row = E.armor_info(name)
            if row is None and sl is None:
                continue          # a weapon or other object glowing
            nxt = e[10:12]
            delta = None
            if len(nxt) == 2 and nxt[1] is not None and ac is not None and nxt[1] - T <= 3:
                delta = ac - nxt[0]
            r.update({'item': name, 'slot': sl, 'col': col, 'dur': dur, 'vio': bool(vio), 'evap': evap == 'evap',
                      'delta': delta})
            if evap == 'evap':
                s = None
            elif col == 'black':
                s = -1 if dur == 'moment' else None
                r['cursed_scroll'] = True
            elif vio:
                s = 0
            elif dur == 'moment':
                s = 1
            else:
                s = delta if (delta is not None and 2 <= delta <= 5) else None
            r['s'] = s
        elif kind == 'conf':
            name = e[5]
            sl, row = E.armor_info(name)
            if sl is None:
                continue          # a weapon
            r.update({'item': name, 'slot': sl, 'mode': e[6], 'shape': e[7], 'cursed_scroll': e[6] == 'mottled'})
        elif kind in ('purple', 'warm'):
            name = e[5]
            sl, row = E.armor_info(name)
            if sl is None:
                continue
            r.update({'item': name, 'slot': sl})
        elif kind == 'merge':
            r.update({'item': e[5], 'slot': 'body', 'dsm': True})
        else:
            r.update({'item': None, 'slot': None})
        r['magic'] = None if row is None else row['magic']
        r['elven'] = False if row is None else row['elven']
        r['obj'] = None if row is None else row['name']
        # enchantment before: the last text of the slot before the read
        sl = r.get('slot')
        if sl and kind in ('glow', 'conf'):
            same = lambda x: r['obj'] is None or x[4] is None or x[4] == r['obj']
            # texts count only from the same recorded stretch: a read made in an unrecorded gap would change the piece
            lo, hi = next(((a, b) for a, b in g['iv'] if a <= T <= b), (T, T))
            pre = [x for x in tl.get(sl, []) if lo <= x[0] < T and x[1] is not None and same(x)]
            post = [x for x in tl.get(sl, []) if T <= x[0] <= hi and x[1] is not None and same(x)]
            r['spe_before'] = pre[-1][1] if pre else None
            r['spe_after'] = post[0][1] if post else None
            r['pre_age'] = T - pre[-1][0] if pre else None
        reads.append(r)
    return reads


def attach_context(g, reads):
    """Worn pieces at the read, strip and re-dress evidence, scroll BUC evidence, spe consistency."""
    evs = g['ev']
    tl_all = slot_timeline(g)
    for r in reads:
        T = r['T']
        # worn pieces at the read
        st, conf = worn_state_at(g, T)
        r['worn_known'] = conf
        r['worn_n'] = len(st)
        r['worn_slots'] = sorted(st)
        # take-offs in the 60 turns before, wear-ons in the 150 turns after (armor items only)
        offs = {E.armor_info(e[5])[0] for e in evs if e[0] == 'off' and T - STRIP_BEFORE <= e[1] <= T and E.armor_info(e[5])[0]}
        wears = {E.armor_info(e[5])[0] for e in evs if e[0] == 'wear' and T < e[1] <= T + WEAR_AFTER and E.armor_info(e[5])[0]}
        r['offs_before'] = sorted(offs)
        r['wears_after'] = sorted(wears)
        # BUC evidence for the scroll
        dips = [e for e in evs if e[0] == 'dip' and e[7] == 'light blue' and e[1] <= T and T - e[1] <= SUPPLY_WINDOW]
        ea = [e for e in dips if 'enchant armor' in e[6]]
        blank = [e for e in dips if ('blank' in e[6] or 'unlabeled' in e[6])]
        writes = [e for e in evs if e[0] == 'write' and 'enchant' in e[5].lower() and e[1] <= T and T - e[1] <= SUPPLY_WINDOW]
        r['dip_ea'] = bool(ea)
        r['dip_blank_written'] = bool(blank and any(w[1] >= blank[0][1] for w in writes))
        rows = [e for e in evs if e[0] == 'scr' and e[1] <= T and T - e[1] <= ROW_WINDOW]
        bl = [x for x in rows if re.search(r'\bblessed\b', x[5])]
        un = [x for x in rows if re.search(r'\buncursed\b', x[5])]
        cu = [x for x in rows if re.search(r'\bcursed\b', x[5]) and not re.search(r'\buncursed\b', x[5])]
        r['row_bless'] = bool(bl) and not un and not cu
        r['row_mixed'] = bool(bl) and bool(un or cu)
        r['row_unc'] = bool(un) and not bl
        alt = [e for e in evs if e[0] == 'altar' and 'enchant armor' in e[6] and e[1] <= T and T - e[1] <= ROW_WINDOW]
        r['altar_amber'] = any(a[5] == 'amber' for a in alt)
        r['altar_black'] = any(a[5] == 'black' for a in alt)
    # reads of one piece after another: the later read's enchantment before is the earlier one's before plus its gain
    last = {}
    for r in reads:
        if r['kind'] != 'glow' or not r.get('slot'):
            continue
        key = (r['slot'], r['obj'])
        p = last.get(key)
        moved = p is not None and any(x[3] in ('off', 'wear') and p['T'] <= x[0] <= r['T'] for x in tl_all.get(r['slot'], []))
        if p is not None and moved:
            # the piece was taken off or put on between the two reads: no chain, and the older text is no longer the piece
            if r.get('pre_age') is None or r['T'] - r['pre_age'] < p['T']:
                r['stale'] = True
        elif p is not None and r['T'] - p['T'] <= 3000 and (r.get('pre_age') is None or r['T'] - r['pre_age'] < p['T']):
            # the last inventory text of this piece is older than the previous read: it is stale for this read
            if p.get('spe_before') is not None and p.get('s') is not None and not p.get('evap') and not p.get('stale'):
                r['spe_before'] = p['spe_before'] + p['s']; r['chained'] = True
                r['head'] = p.get('head', id(p))
            else:
                r['stale'] = True
        last[key] = r
    ok_heads = set()
    for r in reads:
        sb, sa, s = r.get('spe_before'), r.get('spe_after'), r.get('s')
        r['verified'] = bool(sb is not None and sa is not None and s is not None and sa == sb + s and not r.get('evap')
                             and not r.get('stale'))
        if r['verified']:
            ok_heads.add(r.get('head', id(r)))
    # a read is usable when its enchantment before is confirmed by the next inventory text: directly, or through a chain of
    # reads on one piece whose last member is confirmed
    for r in reads:
        h = r.get('head', id(r))
        r['usable'] = bool(r['verified'] or (r.get('chained') and h in ok_heads) or (h in ok_heads and r.get('spe_before') is not None and not r.get('stale')))
        if r.get('chained') and r.get('spe_before') is not None and r['spe_before'] > (5 if r.get('elven') else 3):
            # a chain of reads that climbs past the evaporation limit without an evaporation is not one piece (the player
            # swaps in spare copies of the piece between reads); do not trust it
            r['usable'] = False
        r.pop('head', None)
    return reads


def buc_class(r):
    """Evidence class of the scroll's BUC for a read: 'cert' (the gain is more than an uncursed scroll can give at the
    piece's enchantment), 'dip' (read within 5,000 turns of a holy-water dip of an enchant-armor scroll, or of blank
    paper that was then written on), 'row' (an inventory row said blessed), 'altar' (amber flash), else None."""
    if r.get('cursed_scroll'):
        return 'cursed'
    sb = r.get('spe_before')
    s = r.get('s')
    if sb is not None and s is not None and r.get('magic') is not None and not r.get('stale') and r.get('evap') is False:
        if s > E.max_uncursed_gain(sb, bool(r['magic']), r['elven']):
            return 'cert'
    if r.get('altar_amber'):
        return 'altar'
    if r.get('row_bless'):
        return 'row'
    if r.get('dip_ea') or r.get('dip_blank_written'):
        return 'dip'
    return None


def em_blessed(reads, iters=200):
    """Maximum-likelihood share of blessed scrolls among reads whose piece enchantment before the read is known and
    consistent with the next inventory text.  Likelihood of the observed gain under blessed and under uncursed."""
    obs = []
    for r in reads:
        if not r.get('usable') or r.get('s') is None or r.get('magic') is None or r.get('cursed_scroll'):
            continue
        sb = r['spe_before']; s = r['s']
        if not (-3 <= sb <= 9):
            continue
        _, db = E.gain_dist(sb, bool(r['magic']), r['elven'], True)
        _, du = E.gain_dist(sb, bool(r['magic']), r['elven'], False)
        pb = db.get(s, 0.0); pu = du.get(s, 0.0)
        if pb == 0 and pu == 0:
            continue
        obs.append((pb, pu, r['T']))
    if not obs:
        return None, 0, 0
    pi = 0.5
    for _ in range(iters):
        post = [pi * pb / (pi * pb + (1 - pi) * pu) if (pi * pb + (1 - pi) * pu) > 0 else pi for pb, pu, _ in obs]
        pi = sum(post) / len(post)
    informative = sum(1 for pb, pu, _ in obs if abs(pb - pu) > 1e-9)
    return pi, len(obs), informative


def main(scan, out):
    games = E.load_games(scan)
    res = {'games': {}, 'reads': []}
    for g in games.values():
        reads = collect_reads(g)
        attach_context(g, reads)
        for r in reads:
            r['buc'] = buc_class(r)
        g['reads'] = reads
        res['games'][g['key']] = {'name': g['name'], 'group': g['group'], 'role': g['role'], 'turns': g['turns'],
                                  'cov': g['cov'], 'iv': g['iv'], 'frac': round(g['frac'], 3), 'first': g['starts'],
                                  'n_events': len(g['ev']),
                                  'pieces': [p['reader'] for p in g['pieces']]}
        for r in reads:
            r2 = dict(r); r2['key'] = g['key']; r2['group'] = g['group']; r2['name'] = g['name']; r2['role'] = g['role']
            res['reads'].append(r2)
    json.dump(res, open(out, 'w'), separators=(',', ':'))
    print(len(games), 'games', len(res['reads']), 'reads')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
