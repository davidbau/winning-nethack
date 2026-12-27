#!/usr/bin/env python3
"""Enchant-armor study: tables for the four questions (blessed vs not, slot order, erodeproofing, greasing).

usage: enchant_armor_analyze.py SCAN.jsonl END.json OUT.json
  SCAN.jsonl  merged output of enchant_armor_scan.py
  END.json    output of enchant_armor_end.py (dumplog end states)
  OUT.json    data/enchant-armor.json (data/enchant-armor.md is written by enchant_armor_report.py)
Weighting: every mean is the mean over accounts of the account's value, so a prolific account counts once; pooled
values are in the JSON beside them.  Intervals are bootstrap 5-95 percentiles over accounts."""
import collections, json, os, re, statistics, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import enchant_armor_lib as E
import enchant_armor_reads as R
import ac_gainers_lib as L

GROUPS = ('ascended', 'near', 'ordinary')
TBINS = [(0, 3000), (3000, 10000), (10000, 30000), (30000, 10 ** 7)]
SLOTS = E.SLOTS


def cover_in(g, a, b):
    return sum(max(0, min(y, b) - max(x, a)) for x, y in g['iv'])


def rate_stats(games, count_fn, a=0, b=10 ** 7):
    """Events per 10,000 covered turns inside [a, b): pooled and account-weighted (mean over accounts of the account's
    pooled rate, accounts with at least 1,000 covered turns in the window), with n games and accounts."""
    by = collections.defaultdict(lambda: [0, 0])
    ng = set()
    for g in games:
        c = cover_in(g, a, b)
        if c <= 0:
            continue
        k = count_fn(g, a, b)
        by[g['name']][0] += k; by[g['name']][1] += c
        ng.add(g['key'])
    use = {n: v for n, v in by.items() if v[1] >= 1000}
    if not use:
        return {'n_games': len(ng), 'n_accounts': 0}
    pooled = 10000 * sum(v[0] for v in use.values()) / sum(v[1] for v in use.values())
    accw = 10000 * statistics.mean(v[0] / v[1] for v in use.values())
    names = list(use)
    ci = E.boot(lambda ns: 10000 * statistics.mean(use[n][0] / use[n][1] for n in ns), names, n=300)
    return {'events': sum(v[0] for v in use.values()), 'covered_turns': sum(v[1] for v in use.values()),
            'per10k_pooled': round(pooled, 3), 'per10k_acct': round(accw, 3), 'ci90': ci and [round(x, 3) for x in ci],
            'n_games': len(ng), 'n_accounts': len(use)}


def in_win(e, a, b):
    return a <= e[1] < b


def share_ci(pairs):
    """pairs [(account, 0/1)] -> account-weighted share with bootstrap interval."""
    by = collections.defaultdict(list)
    for a, v in pairs:
        by[a].append(v)
    if not by:
        return None
    names = list(by)
    f = lambda ns: statistics.mean(statistics.mean(by[n]) for n in ns)
    ci = E.boot(f, names, n=300)
    return {'share_acct': round(f(names), 4), 'share_pooled': round(sum(v for a, v in pairs) / len(pairs), 4),
            'ci90': ci and [round(x, 4) for x in ci], 'n': len(pairs), 'n_accounts': len(names)}


def main(scan, endf, out):
    games = E.load_games(scan)
    for g in games.values():
        g['reads'] = R.collect_reads(g)
        R.attach_context(g, g['reads'])
        for r in g['reads']:
            r['buc'] = R.buc_class(r)
            r['name'] = g['name']
    G = collections.defaultdict(list)
    for g in games.values():
        G[g['group']].append(g)
    res = {'cohort': {}, 'rates': {}, 'gain': {}, 'blessed': {}, 'confused': {}, 'slots': {}, 'order': {}, 'strip': {},
           'dips': {}, 'writes': {}, 'end': {}, 'origin': {}, 'grease': {}}
    for grp in GROUPS:
        gs = G[grp]
        res['cohort'][grp] = {'games': len(gs), 'accounts': len({g['name'] for g in gs}),
                              'covered_turns': sum(g['cov'] for g in gs),
                              'games_frac80': sum(1 for g in gs if g['frac'] >= 0.8),
                              'games_from_start': sum(1 for g in gs if g['starts'] is not None and g['starts'] <= 300),
                              'mean_cov_frac': round(statistics.mean(g['frac'] for g in gs), 3)}

    # ---- 1. reads per covered turn, by turn window and overall
    def nreads(kinds):
        return lambda g, a, b: sum(1 for r in g['reads'] if r['kind'] in kinds and a <= r['T'] < b)
    for grp in GROUPS:
        res['rates'][grp] = {'reads': {}, 'confused': {}}
        for a, b in TBINS + [(0, 10 ** 7)]:
            key = '%d-%d' % (a, b)
            res['rates'][grp]['reads'][key] = rate_stats(G[grp], nreads(('glow',)), a, b)
            res['rates'][grp]['confused'][key] = rate_stats(G[grp], nreads(('conf',)), a, b)
        res['rates'][grp]['games_with_read'] = share_ci([(g['name'], 1 if any(r['kind'] == 'glow' for r in g['reads']) else 0)
                                                         for g in G[grp] if g['frac'] >= 0.8])
    # ---- 1b. gain per read
    for grp in GROUPS:
        reads = [r for g in G[grp] for r in g['reads'] if r['kind'] == 'glow']
        known = [r for r in reads if r.get('s') is not None]
        d = {'reads': len(reads), 'evaporated': sum(1 for r in reads if r.get('evap')),
             'cursed_scroll_glow': sum(1 for r in reads if r.get('cursed_scroll')),
             'moment': sum(1 for r in reads if r.get('dur') == 'moment' and not r.get('vio') and not r.get('evap')),
             'while': sum(1 for r in reads if r.get('dur') == 'while' and not r.get('evap')),
             'violently_zero': sum(1 for r in reads if r.get('vio') and not r.get('evap')),
             'while_gain_known': sum(1 for r in reads if r.get('dur') == 'while' and r.get('s') is not None)}
        pos = [r for r in known if not r.get('cursed_scroll')]
        d['mean_gain_known'] = round(statistics.mean(r['s'] for r in pos), 3) if pos else None
        d['mean_gain_acct'] = E.acct_mean([(r['name'], r['s']) for g in G[grp] for r in g['reads']
                                           if r['kind'] == 'glow' and r.get('s') is not None and not r.get('cursed_scroll')])[0]
        d['share_gain_ge2'] = round(sum(1 for r in pos if r['s'] >= 2) / len(pos), 3) if pos else None
        d['gain_hist'] = sorted(collections.Counter(r['s'] for r in pos).items())
        # by enchantment before the read (verified or at least known)
        bysp = collections.defaultdict(list)
        for r in reads:
            if r.get('spe_before') is not None and r.get('spe_after') is not None and not r.get('stale'):
                b = r['spe_before']
                key = '<=-1' if b < 0 else str(b) if b <= 3 else '4+'
                bysp[key].append(r)
        d['by_spe_before'] = {}
        for key, lst in sorted(bysp.items()):
            ok = [r for r in lst if r.get('usable') and r.get('s') is not None]
            d['by_spe_before'][key] = {'reads': len(lst), 'evap': sum(1 for r in lst if r.get('evap')),
                                       'mean_gain_verified': round(statistics.mean(r['s'] for r in ok), 2) if ok else None,
                                       'verified': len(ok)}
        sb = [r for r in reads if r.get('spe_before') is not None and not r.get('stale')]
        d['spe_known'] = len(sb)
        d['share_at_risk_ge4'] = round(sum(1 for r in sb if r['spe_before'] >= 4) / len(sb), 3) if sb else None
        strict = [r for r in sb if not r.get('chained') and not r['elven'] and r['spe_before'] >= 4]
        d['risk_strict'] = {'reads': len(strict), 'evaporated': sum(1 for r in strict if r.get('evap')),
                            'accounts': len({r['name'] for r in strict}),
                            'items': dict(collections.Counter(r['obj'] for r in strict).most_common(6))}
        d['risk_reads_ge4'] = sum(1 for r in sb if r['spe_before'] >= 4)
        d['risk_evap_ge4'] = sum(1 for r in sb if r['spe_before'] >= 4 and r.get('evap'))
        d['safe_0to3'] = sum(1 for r in sb if 0 <= r['spe_before'] <= 3)
        d['spe_before_hist'] = sorted(collections.Counter(r['spe_before'] for r in sb).items())
        res['gain'][grp] = d
    # ---- 1c. blessed evidence
    for grp in GROUPS:
        reads = [r for g in G[grp] for r in g['reads'] if r['kind'] == 'glow']
        nz = [r for r in reads if not r.get('cursed_scroll')]
        cls = collections.Counter(r['buc'] for r in nz)
        pi, nobs, ninf = R.em_blessed(nz)
        by = collections.defaultdict(list)
        for g in G[grp]:
            for r in g['reads']:
                if r['kind'] == 'glow' and not r.get('cursed_scroll'):
                    by[g['name']].append(r)
        names = list(by)
        ci = None
        if nobs >= 10:
            def f(ns):
                rs = [r for n in ns for r in by[n]]
                p, _, _ = R.em_blessed(rs, iters=60)
                return p
            ci = E.boot(f, names, n=100)
        # EM at low enchantment only (0 to 2): where blessed and uncursed differ most
        low = [r for r in nz if r.get('spe_before') is not None and 0 <= r['spe_before'] <= 2]
        pi_low, n_low, inf_low = R.em_blessed(low)
        spe3 = [r for r in nz if r.get('spe_before') == 3 and r.get('usable') and r.get('s') is not None]
        res['blessed'][grp] = {
            'reads': len(nz), 'evidence_classes': dict(cls),
            'certain_blessed_share': round(cls.get('cert', 0) / len(nz), 3) if nz else None,
            'any_evidence_blessed_share': round(sum(cls.get(k, 0) for k in ('cert', 'dip', 'row', 'altar')) / len(nz), 3) if nz else None,
            'em_share': pi and round(pi, 3), 'em_n': nobs, 'em_informative': ninf, 'em_ci90': ci and [round(x, 3) for x in ci],
            'em_low_0to2': pi_low and round(pi_low, 3), 'em_low_n': n_low, 'em_low_informative': inf_low,
            'at_spe3': {'reads': len(spe3), 'gain_ge1': sum(1 for r in spe3 if r['s'] >= 1),
                        'gain_0': sum(1 for r in spe3 if r['s'] == 0)}}
    # dips and writes (holy-water dips of enchant armor scrolls)
    for grp in GROUPS:
        gs = G[grp]
        def dip_ea(g, a, b):
            return sum(int(e[5]) if e[5].isdigit() else 1 for e in g['ev'] if e[0] == 'dip' and e[7] == 'light blue' and 'enchant armor' in e[6] and in_win(e, a, b))
        def dip_blank(g, a, b):
            return sum(int(e[5]) if e[5].isdigit() else 1 for e in g['ev'] if e[0] == 'dip' and e[7] == 'light blue' and ('blank' in e[6] or 'unlabeled' in e[6]) and in_win(e, a, b))
        def n_dip_ea(g, a, b):
            return sum(1 for e in g['ev'] if e[0] == 'dip' and e[7] == 'light blue' and 'enchant armor' in e[6] and in_win(e, a, b))
        def n_dip_any(g, a, b):
            return sum(1 for e in g['ev'] if e[0] == 'dip' and e[7] == 'light blue' and in_win(e, a, b))
        def n_write(g, a, b):
            return sum(1 for e in g['ev'] if e[0] == 'write' and 'enchant armor' in e[5].lower() and in_win(e, a, b))
        def n_amber(g, a, b):
            return sum(1 for e in g['ev'] if e[0] == 'dip' and e[7] == 'amber' and 'enchant armor' in e[6] and in_win(e, a, b))
        res['dips'][grp] = {'dip_events_ea': rate_stats(gs, n_dip_ea), 'scrolls_dipped_ea': rate_stats(gs, dip_ea),
                            'dip_events_blank_paper': rate_stats(gs, n_dip_ea if False else (lambda g, a, b: sum(1 for e in g['ev'] if e[0] == 'dip' and e[7] == 'light blue' and ('blank' in e[6] or 'unlabeled' in e[6]) and in_win(e, a, b)))),
                            'dip_events_any': rate_stats(gs, n_dip_any),
                            'write_prompts_ea': rate_stats(gs, n_write),
                            'amber_dips_ea': rate_stats(gs, n_amber),
                            'games_with_dip_ea': share_ci([(g['name'], 1 if n_dip_ea(g, 0, 10 ** 7) else 0) for g in gs]),
                            'games_with_write_ea': share_ci([(g['name'], 1 if n_write(g, 0, 10 ** 7) else 0) for g in gs]),
                            'games_with_dip_ea_cov80': share_ci([(g['name'], 1 if n_dip_ea(g, 0, 10 ** 7) else 0) for g in gs if g['frac'] >= 0.5]),
                            'games_with_dip_ea_late_cov': share_ci([(g['name'], 1 if n_dip_ea(g, 0, 10 ** 7) else 0) for g in gs if g['cov'] >= 10000])}
    # ---- confused reads
    for grp in GROUPS:
        cs = [r for g in G[grp] for r in g['reads'] if r['kind'] == 'conf']
        allr = [r for g in G[grp] for r in g['reads'] if r['kind'] in ('glow', 'conf')]
        res['confused'][grp] = {'conf_reads': len(cs), 'golden': sum(1 for r in cs if r['mode'] == 'shimmering'),
                                'mottled_black': sum(1 for r in cs if r['mode'] == 'mottled'),
                                'share_of_reads': round(len(cs) / len(allr), 3) if allr else None,
                                'games_with_conf': len({g['key'] for g in G[grp] for r in g['reads'] if r['kind'] == 'conf'}),
                                'by_slot': dict(collections.Counter(r['slot'] for r in cs)),
                                'T_median': statistics.median(r['T'] for r in cs) if cs else None,
                                'dlvl_median': statistics.median(r['d'] for r in cs if r['d']) if cs else None,
                                'xl_median': statistics.median(r['xl'] for r in cs if r['xl']) if cs else None,
                                'good_as_new': sum(1 for g in G[grp] for e in g['ev'] if e[0] == 'good'),
                                'skin_nothing_worn': sum(1 for g in G[grp] for r in g['reads'] if r['kind'] == 'skin'),
                                'purple_destroy_armor_confused': sum(1 for g in G[grp] for r in g['reads'] if r['kind'] == 'purple'),
                                'purple_by_slot': dict(collections.Counter(r['slot'] for g in G[grp] for r in g['reads'] if r['kind'] == 'purple')),
                                'games_with_purple': len({g['key'] for g in G[grp] for r in g['reads'] if r['kind'] == 'purple'}),
                                'warm_blind': sum(1 for g in G[grp] for r in g['reads'] if r['kind'] == 'warm')}
    # ---- 2. slots
    exp_cache = {}
    def expected(worn):
        """Probability of each slot being the target by some_armor() for a set of worn slots (do_wear.c):
        cloak, else body, else shirt, then each of helm, gloves, boots, shield (in that order) replaces it with
        chance 1/4 if worn (or always if nothing yet)."""
        key = tuple(sorted(worn))
        if key in exp_cache:
            return exp_cache[key]
        base = 'cloak' if 'cloak' in worn else 'body' if 'body' in worn else 'shirt' if 'shirt' in worn else None
        dist = {base: 1.0} if base else {}
        for sl in ('helm', 'gloves', 'boots', 'shield'):
            if sl in worn:
                nd = {}
                for k, p in dist.items():
                    if k is None:
                        continue
                    nd[k] = nd.get(k, 0) + p * 0.75
                    nd[sl] = nd.get(sl, 0) + p * 0.25
                if None in dist:
                    nd[sl] = nd.get(sl, 0) + dist[None]
                dist = nd
        exp_cache[key] = dist
        return dist
    for grp in GROUPS:
        reads = [r for g in G[grp] for r in g['reads'] if r['kind'] == 'glow' and r.get('slot')]
        cnt = collections.Counter(r['slot'] for r in reads)
        known = [r for r in reads if r['worn_known'] and r['worn_n'] > 0 and r['slot'] in r['worn_slots']]
        wn = collections.Counter(min(r['worn_n'], 7) for r in known)
        expd = collections.Counter()
        for r in known:
            for k, p in expected(r['worn_slots']).items():
                expd[k] += p
        strip = [r for r in reads if r['offs_before']]
        # per-account shares
        byacct = {}
        res['slots'][grp] = {
            'reads': len(reads), 'by_slot': {s: cnt.get(s, 0) for s in SLOTS},
            'share_acct': {s: (share_ci([(r['name'], 1 if r['slot'] == s else 0) for g in G[grp] for r in g['reads'] if r['kind'] == 'glow' and r.get('slot')]) or {}).get('share_acct') for s in SLOTS},
            'n_accounts': len({g['name'] for g in G[grp] for r in g['reads'] if r['kind'] == 'glow' and r.get('slot')}),
            'worn_known_reads': len(known), 'worn_n_hist': sorted(wn.items()),
            'observed_by_slot_known': dict(collections.Counter(r['slot'] for r in known)),
            'expected_if_random_by_slot_known': {k: round(v, 1) for k, v in expd.items() if k},
            'T_median_by_slot': {s: statistics.median(r['T'] for r in reads if r['slot'] == s) for s in SLOTS if cnt.get(s)},
            'xl_median_by_slot': {s: statistics.median(r['xl'] for r in reads if r['slot'] == s and r['xl']) for s in SLOTS if cnt.get(s)},
            'spe_before_first_ge1': {s: None for s in SLOTS}}
        # strip evidence
        offs = collections.Counter(len(r['offs_before']) for r in reads)
        res['strip'][grp] = {'reads': len(reads), 'with_takeoff_60_before': sum(1 for r in reads if r['offs_before']),
                             'with_wear_150_after': sum(1 for r in reads if r['wears_after']),
                             'both': sum(1 for r in reads if r['offs_before'] and r['wears_after']),
                             'n_takeoffs_hist': sorted(offs.items()),
                             'single_piece_worn_of_known': sum(1 for r in known if r['worn_n'] == 1),
                             'known': len(known),
                             'target_is_default_cloak_when_cloak_worn': None}
        cl = [r for r in known if 'cloak' in r['worn_slots']]
        res['strip'][grp]['cloak_worn_known'] = len(cl)
        res['strip'][grp]['cloak_worn_target_cloak'] = sum(1 for r in cl if r['slot'] == 'cloak')
        res['strip'][grp]['cloak_worn_target_nocloak_expected_random'] = round(sum(expected(r['worn_slots']).get('cloak', 0) for r in cl), 1)
        # was cloak taken off just before when target was body/shirt
        bs = [r for r in reads if r['slot'] in ('body', 'shirt')]
        res['strip'][grp]['body_or_shirt_reads'] = len(bs)
        res['strip'][grp]['body_or_shirt_with_cloak_off_before'] = sum(1 for r in bs if 'cloak' in r['offs_before'])
        res['strip'][grp]['shirt_reads'] = sum(1 for r in bs if r['slot'] == 'shirt')
        res['strip'][grp]['shirt_with_body_and_cloak_off_before'] = sum(1 for r in bs if r['slot'] == 'shirt' and 'cloak' in r['offs_before'] and 'body' in r['offs_before'])
    # slot order inside games: games with a recording from the start and at least half of the game
    for grp in GROUPS:
        seqs = []
        for g in G[grp]:
            rs = [r for r in g['reads'] if r['kind'] == 'glow' and r.get('slot')]
            if not rs:
                continue
            seqs.append({'key': g['key'], 'name': g['name'], 'from_start': g['starts'] is not None and g['starts'] <= 300,
                         'frac': round(g['frac'], 2), 'seq': [(r['slot'], r['T'], r['buc']) for r in rs]})
        res['order'][grp] = {'games_with_reads': len(seqs)}
        for label, filt in (('all', lambda s: True), ('from_start', lambda s: s['from_start']),
                            ('from_start_cov50', lambda s: s['from_start'] and s['frac'] >= 0.5)):
            sub = [s for s in seqs if filt(s)]
            first = collections.Counter(s['seq'][0][0] for s in sub)
            second = collections.Counter(s['seq'][1][0] for s in sub if len(s['seq']) > 1)
            third = collections.Counter(s['seq'][2][0] for s in sub if len(s['seq']) > 2)
            # first blessed (certain or dip) read
            fb = collections.Counter()
            for s in sub:
                for sl, T, buc in s['seq']:
                    if buc in ('cert', 'dip', 'row', 'altar'):
                        fb[sl] += 1; break
            # order of first appearance of each slot
            firstslot_rank = collections.defaultdict(list)
            for s in sub:
                seen = []
                for sl, T, buc in s['seq']:
                    if sl not in seen:
                        seen.append(sl)
                for i, sl in enumerate(seen):
                    firstslot_rank[sl].append(i + 1)
            trans = collections.Counter()
            for s in sub:
                for (a, _, _), (b, _, _) in zip(s['seq'], s['seq'][1:]):
                    trans[a + '>' + b] += 1
            res['order'][grp][label] = {'games': len(sub), 'accounts': len({s['name'] for s in sub}),
                                        'first': dict(first), 'second': dict(second), 'third': dict(third),
                                        'first_blessed_class_read': dict(fb),
                                        'mean_rank_of_first_read': {k: round(statistics.mean(v), 2) for k, v in firstslot_rank.items() if len(v) >= 3},
                                        'n_rank': {k: len(v) for k, v in firstslot_rank.items()},
                                        'transitions': dict(trans.most_common(15))}
        res['order'][grp]['examples_from_start'] = [{'name': s['name'], 'frac': s['frac'], 'seq': s['seq'][:12]} for s in seqs if s['from_start'] and len(s['seq']) >= 3][:12]
    # per-slot blessed reads: read share with evidence of blessed by slot (ascenders)
    for grp in GROUPS:
        by = collections.defaultdict(lambda: [0, 0])
        for g in G[grp]:
            for r in g['reads']:
                if r['kind'] == 'glow' and r.get('slot') and not r.get('cursed_scroll'):
                    by[r['slot']][1] += 1
                    if r['buc'] in ('cert', 'dip', 'row', 'altar'):
                        by[r['slot']][0] += 1
        res['slots'][grp]['blessed_evidence_by_slot'] = {k: v for k, v in by.items()}
        # mean gain by slot and magic
        byg = collections.defaultdict(list)
        for g in G[grp]:
            for r in g['reads']:
                if r['kind'] == 'glow' and r.get('slot') and r.get('s') is not None and not r.get('cursed_scroll'):
                    byg[(r['slot'], 'magic' if r.get('magic') else 'plain')].append(r['s'])
        res['slots'][grp]['mean_gain_by_slot_magic'] = {'%s/%s' % k: [round(statistics.mean(v), 2), len(v)] for k, v in sorted(byg.items())}
    for grp in GROUPS:
        res['gain'][grp]['observed_vs_expected'] = expected_vs_observed(G[grp])
        res['order'][grp]['sessions'] = sessions(G[grp])
        res['order'][grp]['pairwise_first_read'] = pairwise(G[grp])
    res['profile'] = {grp: profile(G[grp]) for grp in GROUPS}
    res['visible_end'] = {grp: visible_end(G[grp]) for grp in GROUPS}
    # ---- 3 / 4. end state
    end = json.load(open(endf))
    res['end'] = end_tables(end)
    # visible state of the pieces seen in the recordings (all three groups, same method)
    res['origin'] = origin_tables(G)
    res['grease'] = grease_tables(G)
    json.dump(res, open(out, 'w'), indent=1, default=list)
    print('wrote', out)


def expected_vs_observed(games):
    """Mean gain per read at each enchantment before the read, against what uncursed and blessed scrolls would give on
    the same pieces (the pieces' magic / elven flags; read.c formula).  Only reads whose enchantment before is confirmed."""
    out = {}
    for lo, hi, label in ((-3, -1, '<=-1'), (0, 0, '0'), (1, 2, '1-2'), (3, 3, '3')):
        rs = [r for g in games for r in g['reads'] if r['kind'] == 'glow' and r.get('usable') and r.get('s') is not None
              and r.get('magic') is not None and not r.get('cursed_scroll') and lo <= r['spe_before'] <= hi]
        if not rs:
            continue
        def mean_of(blessed):
            tot = 0.0
            for r in rs:
                pev, d = E.gain_dist(r['spe_before'], bool(r['magic']), r['elven'], blessed)
                tot += sum(k * v for k, v in d.items())
            return tot / len(rs)
        out[label] = {'reads': len(rs), 'accounts': len({r['name'] for r in rs}),
                      'observed': round(statistics.mean(r['s'] for r in rs), 2),
                      'expected_all_uncursed': round(mean_of(False), 2), 'expected_all_blessed': round(mean_of(True), 2)}
    return out


def sessions(games):
    """A session is consecutive reads of one slot within 80 turns of each other (one stripping, one piece taken up)."""
    ses = collections.defaultdict(list)
    for g in games:
        rs = [r for r in g['reads'] if r['kind'] == 'glow' and r.get('slot')]
        cur = None
        for r in rs:
            if cur and cur['slot'] == r['slot'] and r['T'] - cur['T1'] <= 80:
                cur['T1'] = r['T']; cur['n'] += 1
            else:
                if cur:
                    ses[cur['slot']].append(cur)
                cur = {'slot': r['slot'], 'T1': r['T'], 'n': 1, 'name': g['name']}
        if cur:
            ses[cur['slot']].append(cur)
    return {sl: {'sessions': len(v), 'accounts': len({x['name'] for x in v}),
                 'reads_per_session_mean': round(statistics.mean(x['n'] for x in v), 2),
                 'reads_per_session_hist': sorted(collections.Counter(min(x['n'], 6) for x in v).items())}
            for sl, v in ses.items()}


def pairwise(games):
    """For each pair of slots read in the same game: which slot's first observed read came first.  Counted once per game;
    the share is account-weighted."""
    wins = collections.defaultdict(list)
    for g in games:
        first = {}
        for r in g['reads']:
            if r['kind'] == 'glow' and r.get('slot') and r['slot'] not in first:
                first[r['slot']] = r['T']
        for a in first:
            for b in first:
                if a < b:
                    wins[(a, b)].append((g['name'], 1 if first[a] < first[b] else 0 if first[a] > first[b] else 0.5))
    out = {}
    for (a, b), v in wins.items():
        if len(v) >= 3:
            out['%s<%s' % (a, b)] = {'games': len(v), 'accounts': len({x[0] for x in v}),
                                     'a_first_share': round(statistics.mean(x[1] for x in v), 2)}
    return out


PBINS = [(0, 10000, '0-10k'), (10000, 30000, '10-30k'), (30000, 50000, '30-50k'), (50000, 10 ** 7, '50k+')]


def profile(games):
    """Worn piece enchantment by slot from the last inventory row of the slot inside each turn window (full row texts only)."""
    out = {}
    for lo, hi, label in PBINS:
        per = {sl: [] for sl in SLOTS}
        for g in games:
            last = {}
            for e in g['ev']:
                if e[0] == 'wrow' and lo <= e[1] < hi:
                    sl, row = E.armor_info(e[5])
                    en = E.enchant_of(e[5])
                    if sl and en is not None:
                        last[sl] = en
            for sl, en in last.items():
                per[sl].append((g['name'], en))
        out[label] = {sl: {'n_games': len(v), 'mean_acct': (E.acct_mean(v)[0] and round(E.acct_mean(v)[0], 2)),
                           'share_ge3': round(statistics.mean(1 if x[1] >= 3 else 0 for x in v), 2) if v else None,
                           'share_ge4': round(statistics.mean(1 if x[1] >= 4 else 0 for x in v), 2) if v else None}
                      for sl, v in per.items()}
    return out


def visible_end(games):
    """The same measure as the dumplog end state, from what the recording showed: the last full inventory row of each slot
    in each game.  Proofing shows only when the player has learned it (rknown); grease always shows."""
    by = collections.defaultdict(list)
    n = 0
    for g in games:
        last = {}
        for e in g['ev']:
            if e[0] in ('wrow',) and not low_short(e[5]):
                sl, row = E.armor_info(e[5])
                if sl:
                    last[sl] = (e[5], row)
        if last:
            n += 1
        for sl, (txt, row) in last.items():
            low = txt.lower()
            dm = bool(row and row['damageable'] and row['name'] != 'oilskin cloak')
            by['all'].append((g['name'], 1 if E.PROOF_RE.search(low) else 0, 1 if 'greased' in low else 0, dm))
    out = {'games_with_rows': n, 'pieces': len(by['all'])}
    allp = by['all']
    dmg = [x for x in allp if x[3]]
    out['proof_dmg'] = share_ci([(x[0], x[1]) for x in dmg])
    out['greased_all'] = share_ci([(x[0], x[2]) for x in allp])
    out['greased_dmg'] = share_ci([(x[0], x[2]) for x in dmg])
    return out


def end_tables(end):
    out = {}
    for cls in ('asc', 'near'):
        gs = [g for g in end if g['cls'] == cls]
        accts = {g['name'] for g in gs}
        t = {'games': len(gs), 'accounts': len(accts), 'pieces': sum(len(g['worn']) for g in gs)}
        # piece level, account weighted: share of pieces with property
        def share(prop, pred):
            pairs = [(g['name'], 1 if prop(p) else 0) for g in gs for p in g['worn'] if pred(p)]
            return share_ci(pairs)
        t['proof_all_pieces'] = share(lambda p: p['proof'], lambda p: True)
        t['proof_damageable'] = share(lambda p: p['proof'], lambda p: p['damageable'])
        t['proof_non_damageable'] = share(lambda p: p['proof'], lambda p: not p['damageable'])
        t['greased_all'] = share(lambda p: p['greased'], lambda p: True)
        t['greased_damageable'] = share(lambda p: p['greased'], lambda p: p['damageable'])
        t['blessed_all'] = share(lambda p: p['blessed'], lambda p: True)
        t['cursed_all'] = share(lambda p: p['cursed'], lambda p: True)
        t['eroded_damageable'] = share(lambda p: p['eroded'], lambda p: p['damageable'])
        t['proof_or_grease_damageable'] = share(lambda p: p['proof'] or p['greased'], lambda p: p['damageable'])
        t['by_slot'] = {}
        for sl in SLOTS:
            pcs = [p for g in gs for p in g['worn'] if p['slot'] == sl]
            dm = [p for p in pcs if p['damageable']]
            t['by_slot'][sl] = {
                'games_worn': len({id(g) for g in gs for p in g['worn'] if p['slot'] == sl}),
                'pieces': len(pcs), 'damageable': len(dm),
                'proof_dmg': sum(p['proof'] for p in dm), 'proof_all': sum(p['proof'] for p in pcs),
                'greased_dmg': sum(p['greased'] for p in dm), 'greased_all': sum(p['greased'] for p in pcs),
                'blessed': sum(p['blessed'] for p in pcs),
                'proof_dmg_share_acct': (share_ci([(g['name'], 1 if p['proof'] else 0) for g in gs for p in g['worn'] if p['slot'] == sl and p['damageable']]) or {}).get('share_acct'),
                'greased_share_acct': (share_ci([(g['name'], 1 if p['greased'] else 0) for g in gs for p in g['worn'] if p['slot'] == sl]) or {}).get('share_acct'),
                'blessed_share_acct': (share_ci([(g['name'], 1 if p['blessed'] else 0) for g in gs for p in g['worn'] if p['slot'] == sl]) or {}).get('share_acct'),
                'mean_ench': round(statistics.mean(p['ench'] for p in pcs if p['ench'] is not None), 2) if any(p['ench'] is not None for p in pcs) else None,
                'ench_hist': sorted(collections.Counter(p['ench'] for p in pcs if p['ench'] is not None).items())}
        # game level: any / all / counts
        t['games_any_proof_dmg'] = share_ci([(g['name'], 1 if any(p['proof'] and p['damageable'] for p in g['worn']) else 0) for g in gs])
        t['games_any_grease'] = share_ci([(g['name'], 1 if any(p['greased'] for p in g['worn']) else 0) for g in gs])
        t['games_all_dmg_proof'] = share_ci([(g['name'], 1 if all(p['proof'] for p in g['worn'] if p['damageable']) and any(p['damageable'] for p in g['worn']) else 0) for g in gs])
        t['games_cloak_greased'] = share_ci([(g['name'], 1 if any(p['greased'] for p in g['worn'] if p['slot'] == 'cloak') else 0) for g in gs if any(p['slot'] == 'cloak' for p in g['worn'])])
        # magic vs plain final enchantment (why +4 is the mode)
        mp = {}
        for tag, pred in (('magic', lambda p: p['magic']), ('plain', lambda p: p['magic'] == 0 or (p['magic'] is None and False))):
            ps = [p for g in gs for p in g['worn'] if pred(p) and p['ench'] is not None and p['slot'] != 'shield']
            mp[tag] = {'pieces': len(ps), 'hist': sorted(collections.Counter(p['ench'] for p in ps).items()),
                       'share_ge5': round(sum(1 for p in ps if p['ench'] >= 5) / len(ps), 3) if ps else None,
                       'share_eq4': round(sum(1 for p in ps if p['ench'] == 4) / len(ps), 3) if ps else None}
        t['final_ench_by_magic'] = mp
        out[cls] = t
    return out


def low_short(text):
    """A take-off message of the form 'your helm' or a wear message of a piece whose BUC is not known ('a dented pot') does
    not carry the marks of the piece, so it cannot be compared with a full inventory row."""
    return not re.match(r'^(?:an?|the|\d+)\s+(?:blessed|uncursed|cursed)\b', text.lower())


def piece_key(sl, text):
    r, _ = L.find_armor(text)
    return (sl, r['name'] if r else text[:20])


def origin_tables(G):
    """How treated pieces came about, from the recordings: a transformation is a piece of one slot seen without the
    mark and later seen with it (same object name); attribute it to a confused read or a grease application on that slot
    in between, or a wish prompt shortly before the first sighting.  Also arrivals ('got' rows) with a mark."""
    out = {}
    for grp in GROUPS:
        tr = collections.Counter(); arrivals = collections.Counter(); whens = collections.defaultdict(list)
        pieces_seen = 0; pieces_proof_seen = 0; pieces_grease_seen = 0
        games_proof = set(); games_grease = set()
        for g in G[grp]:
            last = {}
            ev = g['ev']
            for e in ev:
                if e[0] in ('wrow', 'wear', 'off'):
                    sl, row = E.armor_info(e[5])
                    if not sl or low_short(e[5]):
                        continue
                    low = e[5].lower()
                    mk = (bool(E.PROOF_RE.search(low)), 'greased' in low)
                    k = piece_key(sl, e[5])
                    prev = last.get(k)
                    if prev is not None and e[1] - prev[0] <= 3000:
                        T1, T2 = prev[0], e[1]
                        for idx, nm in ((0, 'proof'), (1, 'grease')):
                            if prev[1][idx] == mk[idx]:
                                continue
                            gold = [x for x in ev if x[0] == 'conf' and x[6] == 'shimmering' and T1 - 3 <= x[1] <= T2 and (E.armor_info(x[5])[0] == sl)]
                            purp = [x for x in ev if x[0] == 'purple' and T1 - 3 <= x[1] <= T2 and (E.armor_info(x[5])[0] == sl)]
                            gre = [x for x in ev if x[0] == 'grease' and T1 - 3 <= x[1] <= T2 and (E.armor_info(x[5])[0] == sl)]
                            wish = [x for x in ev if x[0] == 'wish' and T1 - 3 <= x[1] <= T2]
                            gain = mk[idx] and not prev[1][idx]
                            if nm == 'proof':
                                cause = 'confused_enchant_armor' if gold else 'confused_destroy_armor' if purp else 'wish_nearby' if (wish and gain) else 'unexplained'
                            else:
                                cause = 'grease_applied' if gre else 'wish_nearby' if (wish and gain) else 'unexplained'
                            tr[(nm, 'gained' if gain else 'lost', cause)] += 1
                            src = (gold or purp or gre or [None])[0]
                            if src and gain:
                                whens[(nm, 'T')].append(src[1]); whens[(nm, 'D')].append(src[4]); whens[(nm, 'XL')].append(src[2])
                            if gain:
                                (games_proof if nm == 'proof' else games_grease).add(g['key'])
                    last[k] = (e[1], mk)
                elif e[0] == 'got':
                    low = e[5].lower()
                    sl, row = E.armor_info(e[5])
                    if not sl:
                        continue
                    wish = [x for x in ev if x[0] == 'wish' and e[1] - 12 <= x[1] <= e[1]]
                    kind = 'proof' if E.PROOF_RE.search(low) else ''
                    kind2 = 'greased' if 'greased' in low else ''
                    arrivals[('wish' if wish else 'other', 'proof' if kind else '-', 'greased' if kind2 else '-')] += 1
        out[grp] = {'transformations': {'%s/%s/%s' % k: v for k, v in sorted(tr.items())},
                    'arrivals_with_mark': {'/'.join(k): v for k, v in sorted(arrivals.items())},
                    'cause_T_median': {'%s/%s' % k: statistics.median(v) for k, v in whens.items() if v and k[1] == 'T'},
                    'cause_D_median': {'%s/%s' % k: statistics.median([x for x in v if x]) for k, v in whens.items() if v and k[1] == 'D'},
                    'cause_XL_median': {'%s/%s' % k: statistics.median([x for x in v if x]) for k, v in whens.items() if v and k[1] == 'XL'},
                    'games_with_transformation': {'proof': len(games_proof), 'grease': len(games_grease)}}
    return out


def grease_tables(G):
    out = {}
    for grp in GROUPS:
        gs = G[grp]
        def armor_grease(g):
            res_ = []
            for e in g['ev']:
                if e[0] == 'grease':
                    sl, row = E.armor_info(e[5])
                    res_.append((e, sl))
            return res_
        allg = [(g, armor_grease(g)) for g in gs]
        arm = [(e, sl) for g, lst in allg for e, sl in lst if sl]
        oth = [(e, sl) for g, lst in allg for e, sl in lst if not sl]
        by_slot = collections.Counter(sl for e, sl in arm)
        out[grp] = {'applications_armor': len(arm), 'applications_other': len(oth),
                    'by_slot': dict(by_slot),
                    'games_with_armor_grease': len({g['key'] for g, lst in allg if any(sl for e, sl in lst)}),
                    'games_with_any_grease': len({g['key'] for g, lst in allg if lst}),
                    'rate_armor_per10k': rate_stats(gs, lambda g, a, b: sum(1 for e in g['ev'] if e[0] == 'grease' and E.armor_info(e[5])[0] and in_win(e, a, b))),
                    'T_median': statistics.median(e[1] for e, sl in arm) if arm else None,
                    'dlvl_median': statistics.median(e[4] for e, sl in arm if e[4]) if arm else None,
                    'xl_median': statistics.median(e[2] for e, sl in arm if e[2]) if arm else None,
                    'slip_events': sum(1 for g in gs for e in g['ev'] if e[0] == 'slip'),
                    'games_with_slip': len({g['key'] for g in gs for e in g['ev'] if e[0] == 'slip'}),
                    'slip_by_item': dict(collections.Counter(e[6] for g in gs for e in g['ev'] if e[0] == 'slip').most_common(8)),
                    'slip_rate_per10k': rate_stats(gs, lambda g, a, b: sum(1 for e in g['ev'] if e[0] == 'slip' and in_win(e, a, b))),
                    'grease_off_events': sum(1 for g in gs for e in g['ev'] if e[0] == 'greaseoff'),
                    'other_examples': dict(collections.Counter(re.sub(r'^(your|the) ', '', e[5])[:30] for e, sl in oth).most_common(8))}
    return out


if __name__ == '__main__':
    main(*sys.argv[1:4])
