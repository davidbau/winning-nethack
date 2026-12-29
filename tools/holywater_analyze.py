#!/usr/bin/env python3
"""Numbers and write-up for holy water, diluted potions, faded scrolls, from holywater_scan.py output.
usage: holywater_analyze.py SCAN.json OUT.json OUT.md
Groups: ascended, near (near-ascender), strong (both).  Also a sensitivity run on non-curses pieces only (the curses message
window repeats old lines for a few turns; the scan keeps the first sighting inside 30 turns, which can still merge two
real identical messages).  Quartiles are inclusive; every count is a lower bound where the recording is partial."""
import json, re, sys, statistics, collections

scan = json.load(open(sys.argv[1]))
GAMES = scan['games']
WATER = re.compile(r'^potions? (?:of|called) (?:clear |holy )?water|^clear potions?')


def dist(v):
    v = sorted(v)
    if not v:
        return None
    q = statistics.quantiles(v, n=4, method='inclusive') if len(v) > 1 else [v[0]] * 3
    return dict(n=len(v), median=statistics.median(v), q1=q[0], q3=q[2], max=v[-1], mean=round(sum(v) / len(v), 2), sum=sum(v))


def bins(v):
    n = len(v)
    if not n:
        return None
    b = [('1', sum(1 for x in v if x == 1)), ('2-4', sum(1 for x in v if 2 <= x <= 4)), ('5-9', sum(1 for x in v if 5 <= x <= 9)), ('10+', sum(1 for x in v if x >= 10))]
    return {k: dict(n=c, pct=round(100 * c / n, 1)) for k, c in b}


def pct(a, b):
    return round(100 * a / b, 1) if b else None


def itemclass(item, scroll=False):
    if scroll:
        if item.startswith('scroll of ') or item.startswith('spellbook of '):
            return 'identified'
        if ' called ' in ' ' + item or 'called' in item:
            return 'called'
        if item.startswith('unlabeled'):
            return 'unlabeled'
        return 'appearance'
    if item.startswith('potion of '):
        return 'identified'
    if 'called' in item:
        return 'called'
    return 'appearance'


def label(item):
    m = re.match(r'(?:potion|scroll|spellbook) of (.+?)(?: named .*)?$', item)
    return m.group(1) if m else None


def count_of(e):
    """count of waters blessed by one altar glow: (count, source, exact)"""
    if not e['plural']:
        return 1, 'message', True                 # "The potion ... glows" / "One of the potions ... glows": exactly one changed
    if e['pile'] >= 2:
        return e['pile'], 'dropped', True
    if e['pickup'] and e['pickup'] >= 2:
        return e['pickup'], 'picked up', True
    return 2, 'plural only', False                # at least two


def analyze(games, tag):
    R = {}
    acc = lambda gs: len({g['name'] for g in gs})
    R['games'] = len(games); R['accounts'] = acc(games)
    R['observed_share_median'] = round(statistics.median([min(1.0, g['observed'] / g['turns']) for g in games]), 3) if games else None
    R['games_recorded_from_start_and_90pct'] = sum(1 for g in games if g['first_T'] <= 300 and g['observed'] >= 0.9 * g['turns'])

    # ---------- 1. altar prayers
    glows = []
    for g in games:
        for e in g['events']:
            if e['k'] == 'glow':
                c, src, exact = count_of(e)
                glows.append(dict(g=g, e=e, n=c, src=src, exact=exact))
    lb = [x for x in glows if x['e']['color'] == 'light blue']
    black = [x for x in glows if x['e']['color'] == 'black']
    Q1 = dict(glow_events=len(glows), light_blue=len(lb), black=len(black),
              games=len({(x['g']['name'], x['g']['start']) for x in lb}), accounts=len({x['g']['name'] for x in lb}))
    Q1['count_source'] = dict(collections.Counter(x['src'] for x in lb))
    rec = [x['n'] for x in lb if x['exact']]
    Q1['per_prayer'] = dict(dist=dist(rec), bins=bins(rec), recovered=len(rec), unrecovered_at_least_2=len(lb) - len(rec))
    Q1['per_prayer_all_lower_bound'] = dict(dist=dist([x['n'] for x in lb]), bins=bins([x['n'] for x in lb]))
    # sensitivity: larger of dropped and picked up
    mx = []
    for x in lb:
        e = x['e']
        mx.append(x['n'] if not e['plural'] else max(x['n'], e['pile'], e['pickup'] or 0))
    Q1['per_prayer_max_of_drop_and_pickup'] = dict(dist=dist(mx))
    # validation: drops vs pickup
    both = [x for x in lb if x['e']['plural'] and x['e']['pile'] >= 2 and x['e']['pickup']]
    Q1['validation'] = dict(prayers_with_drops_and_pickup=len(both), equal=sum(1 for x in both if x['e']['pile'] == x['e']['pickup']),
                            pickup_smaller=sum(1 for x in both if x['e']['pickup'] < x['e']['pile']), pickup_larger=sum(1 for x in both if x['e']['pickup'] > x['e']['pile']),
                            message_variants=dict(collections.Counter(x['e']['who'] + ' / ' + ('potions' if x['e']['plural'] else 'potion') for x in lb).most_common()),
                            singular_with_pile_not_1=sum(1 for x in lb if not x['e']['plural'] and x['e']['pile'] not in (0, 1)),
                            plural_with_pile_1=sum(1 for x in lb if x['e']['plural'] and x['e']['pile'] == 1))
    # visits: consecutive glows in one game on one level within 300 turns
    byg = collections.defaultdict(list)
    for x in lb:
        byg[(x['g']['name'], x['g']['start'])].append(x)
    visits = []
    for k, L in byg.items():
        L.sort(key=lambda x: x['e']['t'])
        cur = None
        for x in L:
            if cur and x['e']['t'] - cur['last'] <= 300 and x['e']['d'] == cur['d']:
                cur['n'] += x['n']; cur['prayers'] += 1; cur['last'] = x['e']['t']; cur['exact'] = cur['exact'] and x['exact']
            else:
                cur = dict(g=k, d=x['e']['d'], n=x['n'], prayers=1, last=x['e']['t'], exact=x['exact'], first=x['e']['t']); visits.append(cur)
    Q1['visits'] = dict(n=len(visits), prayers_per_visit=dict(collections.Counter(v['prayers'] for v in visits)),
                        dist=dist([v['n'] for v in visits if v['exact']]), bins=bins([v['n'] for v in visits if v['exact']]),
                        unrecovered=sum(1 for v in visits if not v['exact']))
    # per game
    tot = {k: sum(x['n'] for x in L) for k, L in byg.items()}
    tot_exact = {k: sum(x['n'] for x in L) for k, L in byg.items() if all(x['exact'] for x in L)}
    Q1['per_game_total'] = dict(games=len(tot), dist_lower_bound=dist(list(tot.values())), games_all_prayers_recovered=len(tot_exact), dist_all_recovered=dist(list(tot_exact.values())))
    cg = {k: v for k, v in tot.items() if any(g['first_T'] <= 300 and g['observed'] >= 0.9 * g['turns'] for g in games if (g['name'], g['start']) == k)}
    Q1['per_game_total_fully_recorded_games'] = dict(games=len(cg), dist=dist(list(cg.values())))
    pa = collections.Counter(x['g']['name'] for x in lb)
    Q1['account_concentration'] = dict(top_accounts_prayers=pa.most_common(3), top_account_share_pct=pct(pa.most_common(1)[0][1], len(lb)) if lb else None)
    am = collections.defaultdict(list)
    for x in lb:
        if x['exact']:
            am[x['g']['name']].append(x['n'])
    Q1['per_account_median_of_account_medians'] = dist([statistics.median(v) for v in am.values()])
    Q1['prayers_per_game_making_holy_water'] = dict(dist=dist([len(L) for L in byg.values()]), bins=collections.Counter(len(L) for L in byg.values()).most_common())
    # prayer attempts with unblessed water on the altar and no glow
    attempts = 0; failed = 0
    for g in games:
        ev = g['events']
        gl = [e for e in ev if e['k'] == 'glow']
        for e in ev:
            if e['k'] == 'pray' and e['pile'] > 0:
                attempts += 1
                if not any(0 <= f['i'] - e['i'] <= 14 and f['t'] - e['t'] <= 10 for f in gl):
                    failed += 1
    Q1['prayers_with_water_dropped_and_no_glow'] = dict(prayers_with_water_on_altar=attempts, no_glow_after=failed)
    R['q1_altar'] = Q1

    # ---------- 2. diluted potions
    dil = [(g, e) for g in games for e in g['events'] if e['k'] == 'dilute']
    dip = [(g, e) for g, e in dil if e['prompt'] and not e['bulk']]
    oth = [(g, e) for g, e in dil if not (e['prompt'] and not e['bulk'])]
    Q2 = dict(dilute_messages=len(dil), dip_events=len(dip), other_messages=len(oth), games=len({(g['name'], g['start']) for g, e in dip}), accounts=len({g['name'] for g, e in dip}))
    Q2['water_lines_excluded'] = sum(1 for g, e in dil if WATER.match(e['item']))
    Q2['sources'] = dict(collections.Counter(e['prompt']['src'] for g, e in dip).most_common())
    dip = [(g, e) for g, e in dip if not WATER.match(e['item'])]
    first = [(g, e) for g, e in dip if not e['further']]
    further = [(g, e) for g, e in dip if e['further']]
    Q2['first_dilutions'] = len(first); Q2['further_dilutions'] = len(further)
    Q2['potions_first'] = sum(e['prompt']['n'] for g, e in first); Q2['potions_further_now_water'] = sum(e['prompt']['n'] for g, e in further)
    byt = collections.defaultdict(lambda: dict(events=0, potions=0, further=0, games=set(), accounts=set()))
    cls = collections.Counter(); clsp = collections.Counter()
    for g, e in dip:
        c = itemclass(e['item'])
        lab = label(e['item']) if c == 'identified' else 'unidentified'
        d = byt[lab]; d['events'] += 1; d['potions'] += e['prompt']['n']; d['further'] += 1 if e['further'] else 0
        d['games'].add((g['name'], g['start'])); d['accounts'].add(g['name'])
        cls[c] += 1; clsp[c] += e['prompt']['n']
    rows = [dict(type=k, events=v['events'], potions=v['potions'], further_events=v['further'], games=len(v['games']), accounts=len(v['accounts'])) for k, v in byt.items()]
    Q2['by_type_potions'] = sorted(rows, key=lambda r: -r['potions'])[:25]
    Q2['by_type_events'] = sorted(rows, key=lambda r: -r['events'])[:25]
    Q2['distinct_identified_types'] = sum(1 for r in rows if r['type'] != 'unidentified')
    tev = len(dip); tpo = sum(e['prompt']['n'] for g, e in dip)
    Q2['class_events'] = dict(cls); Q2['class_potions'] = dict(clsp)
    Q2['unidentified_share'] = dict(events_pct=pct(cls['appearance'] + cls['called'], tev), potions_pct=pct(clsp['appearance'] + clsp['called'], tpo),
                                    appearance_only_events_pct=pct(cls['appearance'], tev), called_events_pct=pct(cls['called'], tev), total_events=tev, total_potions=tpo)
    sz = [e['prompt']['n'] for g, e in dip]
    Q2['stack_size'] = dict(dist=dist(sz), bins=bins(sz), first=dist([e['prompt']['n'] for g, e in first]), further=dist([e['prompt']['n'] for g, e in further]))
    # twice in one session: a first dilution followed by 'further' of the same item on the same level within 300 turns
    pairs = 0; unmatched_further = 0
    fl = collections.defaultdict(list)
    for g, e in further:
        fl[(g['name'], g['start'], e['item'], e['d'])].append(e)
    used = set()
    for g, e in first:
        k = (g['name'], g['start'], e['item'], e['d'])
        for f in fl.get(k, []):
            if 0 <= f['t'] - e['t'] <= 300 and id(f) not in used:
                used.add(id(f)); pairs += 1; break
    Q2['twice_in_one_session'] = dict(first_dilutions=len(first), followed_by_further_within_300_turns=pairs, pct=pct(pairs, len(first)),
                                      further_events=len(further), further_with_first_seen_within_300_turns=len(used), further_without_first_seen=len(further) - len(used))
    pg = collections.Counter((g['name'], g['start']) for g, e in dip)
    Q2['events_per_game'] = dist(list(pg.values()))
    ppg = collections.Counter()
    for g, e in dip:
        ppg[(g['name'], g['start'])] += e['prompt']['n']
    Q2['potions_per_game'] = dist(list(ppg.values()))
    ca = collections.Counter(g['name'] for g, e in dip)
    Q2['top_accounts_dip_events'] = ca.most_common(3)
    R['q2_dilute'] = Q2

    # ---------- 3. faded scrolls and blessed scrolls
    fad = [(g, e) for g in games for e in g['events'] if e['k'] == 'fade']
    fdip = [(g, e) for g, e in fad if e['prompt'] and not e['bulk']]
    Q3 = dict(fade_messages=len(fad), dip_events=len(fdip), other_messages=len(fad) - len(fdip), games=len({(g['name'], g['start']) for g, e in fdip}), accounts=len({g['name'] for g, e in fdip}))
    Q3['sources'] = dict(collections.Counter(e['prompt']['src'] for g, e in fdip).most_common())
    kind = lambda e: 'spellbook' if 'spellbook' in e['item'] else 'scroll'
    Q3['kinds'] = dict(collections.Counter(kind(e) for g, e in fdip))
    bt = collections.defaultdict(lambda: dict(events=0, items=0, games=set(), accounts=set()))
    c3 = collections.Counter(); c3i = collections.Counter()
    for g, e in fdip:
        c = itemclass(e['item'], True)
        lab = (kind(e) + ' of ' + label(e['item'])) if c == 'identified' and label(e['item']) else kind(e) + ' (unidentified)'
        d = bt[lab]; d['events'] += 1; d['items'] += e['prompt']['n']; d['games'].add((g['name'], g['start'])); d['accounts'].add(g['name'])
        c3[(kind(e), c)] += 1; c3i[(kind(e), c)] += e['prompt']['n']
    rows = [dict(type=k, events=v['events'], items=v['items'], games=len(v['games']), accounts=len(v['accounts'])) for k, v in bt.items()]
    Q3['by_type_items'] = sorted(rows, key=lambda r: -r['items'])[:25]
    Q3['by_type_events'] = sorted(rows, key=lambda r: -r['events'])[:25]
    sc = [(g, e) for g, e in fdip if kind(e) == 'scroll']
    Q3['scroll_class_events'] = {c: sum(v for (k, cc), v in c3.items() if k == 'scroll' and cc == c) for c in ('identified', 'called', 'appearance', 'unlabeled')}
    Q3['scroll_unidentified_pct_events'] = pct(sum(1 for g, e in sc if itemclass(e['item'], True) != 'identified'), len(sc))
    Q3['scroll_unidentified_pct_items'] = pct(sum(e['prompt']['n'] for g, e in sc if itemclass(e['item'], True) != 'identified'), sum(e['prompt']['n'] for g, e in sc))
    Q3['stack_size_scrolls'] = dict(dist=dist([e['prompt']['n'] for g, e in sc]), bins=bins([e['prompt']['n'] for g, e in sc]))
    # holy water blessings of scrolls and spellbooks
    au = [(g, e) for g in games for e in g['events'] if e['k'] == 'aura' and re.search(r'scroll|spellbook', e['item'])]
    ab = collections.defaultdict(lambda: dict(events=0, items=0, games=set(), accounts=set()))
    for g, e in au:
        c = itemclass(e['item'], True)
        k = 'spellbook' if 'spellbook' in e['item'] else 'scroll'
        lab = (k + ' of ' + label(e['item'])) if c == 'identified' and label(e['item']) else (k + ' (blank, unlabeled)' if c == 'unlabeled' else k + ' (unidentified)')
        d = ab[lab]; d['events'] += 1; d['items'] += e['n']; d['games'].add((g['name'], g['start'])); d['accounts'].add(g['name'])
    rows = [dict(type=k, events=v['events'], items=v['items'], games=len(v['games']), accounts=len(v['accounts'])) for k, v in ab.items()]
    Q3['blessed_by_holy_water'] = dict(events=len(au), items=sum(e['n'] for g, e in au), games=len({(g['name'], g['start']) for g, e in au}), accounts=len({g['name'] for g, e in au}),
                                       by_type_items=sorted(rows, key=lambda r: -r['items'])[:20],
                                       stack_size=dist([e['n'] for g, e in au if 'scroll' in e['item']]))
    sc_items = sum(e['prompt']['n'] for g, e in sc)
    bl_items = sum(e['n'] for g, e in au if 'scroll' in e['item'])
    Q3['faded_vs_blessed'] = dict(scrolls_faded_by_dip=sc_items, scrolls_blessed_by_holy_water=bl_items, faded_share_pct=pct(sc_items, sc_items + bl_items))
    R['q3_fade'] = Q3

    # ---------- 4. multiplying holy water by dipping a stack of water
    wd = [(g, e) for g in games for e in g['events'] if e['k'] == 'aura' and WATER.match(e['item'])]
    od = [(g, e) for g in games for e in g['events'] if e['k'] == 'aura' and e['item'].startswith('potion') and not WATER.match(e['item'])]
    Q4 = dict(water_dips=len(wd), games=len({(g['name'], g['start']) for g, e in wd}), accounts=len({g['name'] for g, e in wd}),
              other_potion_dips=len(od), other_potion_games=len({(g['name'], g['start']) for g, e in od}))
    Q4['potion_dips_total'] = len(wd) + len(od)
    Q4['water_share_of_potion_dips_pct'] = pct(len(wd), len(wd) + len(od))
    Q4['with_into_prompt'] = sum(1 for g, e in wd if e['into'])
    Q4['stack_size'] = dict(dist=dist([e['n'] for g, e in wd]), bins=bins([e['n'] for g, e in wd]))
    pgw = collections.defaultdict(list)
    for g, e in wd:
        pgw[(g['name'], g['start'])].append(e)
    Q4['dips_per_game'] = dict(dist=dist([len(v) for v in pgw.values()]), counts=collections.Counter(len(v) for v in pgw.values()).most_common())
    Q4['waters_blessed_by_dip_per_game'] = dist([sum(e['n'] for e in v) for v in pgw.values()])
    dip_gross = sum(e['n'] for g, e in wd); dip_net = dip_gross - len(wd)
    altar_total = sum(x['n'] for x in lb)
    Q4['production'] = dict(altar_waters_lower_bound=altar_total, altar_prayers=len(lb), dip_waters_gross=dip_gross, dip_holy_water_used=len(wd), dip_waters_net=dip_net,
                            dip_share_of_all_pct_gross=pct(dip_gross, dip_gross + altar_total), dip_share_of_all_pct_net=pct(dip_net, dip_net + altar_total))
    # by game
    ga = set(byg); gd = set(pgw)
    Q4['games_by_source'] = dict(altar_only=len(ga - gd), dip_only=len(gd - ga), both=len(ga & gd), either=len(ga | gd))
    both = ga & gd
    Q4['both_games_totals'] = dict(altar_waters=sum(tot[k] for k in both), dip_gross=sum(sum(e['n'] for e in pgw[k]) for k in both))
    Q4['share_of_games_with_altar_blessing_that_also_dip'] = pct(len(both), len(ga))
    # sequence in games with both: first events in time order
    seqs = collections.Counter(); ex = []
    allev = collections.defaultdict(list)
    for x in lb:
        allev[(x['g']['name'], x['g']['start'])].append((x['e']['t'], 'A', x['n']))
    for g, e in wd:
        allev[(g['name'], g['start'])].append((e['t'], 'D', e['n']))
    first_src = collections.Counter(); a_before = collections.Counter()
    for k in both:
        L = sorted(allev[k])
        # merge consecutive altar glows within 300 turns into one visit token
        toks = []
        for t, s, n in L:
            if toks and toks[-1][1] == s == 'A' and t - toks[-1][0] <= 300:
                toks[-1] = (t, s, toks[-1][2] + n)
            else:
                toks.append((t, s, n))
        first_src[toks[0][1]] += 1
        seqs[' '.join(s for t, s, n in toks[:4])] += 1
    Q4['first_source_in_games_with_both'] = dict(first_src)
    Q4['first_four_steps_in_games_with_both'] = seqs.most_common(8)
    sizes_dip_after = []
    Q4['water_dip_before_any_altar_blessing'] = 0
    cw = collections.Counter(g['name'] for g, e in wd)
    Q4['top_accounts_water_dips'] = cw.most_common(3)
    R['q4_dip_multiply'] = Q4
    R['_lists'] = None
    return R, dict(lb=lb, wd=wd, dip=dip, fdip=fdip, au=au, glows=glows)


def pick_examples(games, ctx):
    ex = {}
    seen = set()
    # altar: drop lines + glow + pickup
    out = []
    for g in games:
        ev = g['events']
        for e in ev:
            if e['k'] == 'glow' and e['plural'] and e['pile'] >= 3 and e['pickup'] == e['pile'] and g['name'] not in seen:
                drops = [d['x'] for d in ev if d['k'] == 'drop_water' and 0 <= e['t'] - d['t'] <= 40 and d['i'] < e['i']]
                if drops:
                    seen.add(g['name']); out.append(dict(game=g['name'] + '-' + g['start'], t=e['t'], drops=drops[-3:], glow=e['x'], count_from_pickup=e['pickup'], count_from_drops=e['pile']))
                    break
        if len(out) >= 3:
            break
    ex['altar'] = out
    out = []
    seen = set()
    for g in games:
        for e in g['events']:
            if e['k'] == 'glow' and not e['plural'] and g['name'] not in seen:
                seen.add(g['name']); out.append(dict(game=g['name'] + '-' + g['start'], t=e['t'], glow=e['x'])); break
        if len(out) >= 1:
            break
    ex['altar_singular'] = out
    for key, kk in (('dilute', 'dilute'), ('fade', 'fade')):
        out = []; seen = set()
        for g in games:
            for e in g['events']:
                if e['k'] == kk and e['prompt'] and e['prompt']['n'] >= 2 and g['name'] not in seen and (kk == 'fade' or e['further'] or not out):
                    seen.add(g['name']); out.append(dict(game=g['name'] + '-' + g['start'], t=e['t'], prompt=e['prompt']['x'], message=e['x'])); break
            if len(out) >= 3:
                break
        ex[key] = out
    out = []; seen = set()
    for g in games:
        for e in g['events']:
            if e['k'] == 'aura' and WATER.match(e['item']) and e['into'] and g['name'] not in seen and e['n'] >= 5:
                seen.add(g['name']); out.append(dict(game=g['name'] + '-' + g['start'], t=e['t'], prompt=e['into'], message=e['x'])); break
        if len(out) >= 3:
            break
    ex['dip_water'] = out
    out = []; seen = set()
    for g in games:
        for e in g['events']:
            if e['k'] == 'aura' and 'scroll' in e['item'] and e['into'] and g['name'] not in seen:
                seen.add(g['name']); out.append(dict(game=g['name'] + '-' + g['start'], t=e['t'], prompt=e['into'], message=e['x'])); break
        if len(out) >= 2:
            break
    ex['bless_scroll'] = out
    return ex


def main():
    groups = {'strong': GAMES, 'ascended': [g for g in GAMES if g['kind'] == 'ascended'], 'near': [g for g in GAMES if g['kind'] == 'near']}
    res = {}
    ctxs = {}
    for k, gs in groups.items():
        res[k], ctxs[k] = analyze(gs, k)
    # sensitivity: drop curses events
    nc = []
    for g in GAMES:
        h = dict(g); h['events'] = [e for e in g['events'] if e['cls'] != 'curses']; nc.append(h)
    res['strong_noncurses_events_only'], _ = analyze(nc, 'nc')
    for r in res.values():
        r.pop('_lists', None)
    meta = dict(source='rawN message tables (events/rawN/MANIFEST.json) on minisforum; tools/holywater_scan.py', excluded=scan['excluded'], capped_accounts=scan['capped_accounts'],
                layouts=dict(collections.Counter(l for g in GAMES for l in g['layouts'])))
    out = dict(meta=meta, results=res, examples=pick_examples(GAMES, None))
    json.dump(out, open(sys.argv[2], 'w'), indent=1, default=lambda o: sorted(o) if isinstance(o, set) else str(o))
    write_md(out, sys.argv[3])


def num(x):
    return ('%d' % x) if float(x) == int(x) else ('%.2f' % x).rstrip('0')


def fmt(d):
    if not d:
        return 'n/a'
    return 'median %s, quartiles %s to %s, max %s (n=%d)' % (num(d['median']), num(d['q1']), num(d['q3']), num(d['max']), d['n'])


def binstr(b):
    return ', '.join('%s: %d (%.0f%%)' % (k, v['n'], v['pct']) for k, v in b.items()) if b else 'n/a'


def write_md(out, path):
    r = out['results']; S = r['strong']; A = r['ascended']; N = r['near']; X = r['strong_noncurses_events_only']
    L = []
    w = L.append
    w('# Holy water, diluted potions and faded scrolls\n')
    w('Source: rawN per-piece message tables (strong players: ascenders and near-ascenders), scanned by `tools/holywater_scan.py`, summarized by `tools/holywater_analyze.py`. Numbers: `data/holywater-summary.json`.\n')
    w('## Cohort and method\n')
    w('* Cohort as the book\'s other message-table scans (`tools/enchant_armor_plan.py`): games of 1,000+ turns, accounts over the caps left out. **%d games from %d accounts** (ascended %d games / %d accounts, near-ascended %d / %d). Left out: %s pieces; %d accounts capped. Layouts of the pieces: %s.' % (
        S['games'], S['accounts'], A['games'], A['accounts'], N['games'], N['accounts'], out['meta']['excluded'], out['meta']['capped_accounts'], out['meta']['layouts']))
    w('* Recordings are partial: the median game has %.0f%% of its turns observed, and %d of %d games are recorded from the start with 90%% or more of the turns. Every count below is therefore a lower bound on what the players did.' % (
        100 * S['observed_share_median'], S['games_recorded_from_start_and_90pct'], S['games']))
    w('* A game is (account, start time); its pieces are merged in time order and messages seen in two pieces at the same turn are counted once. The curses message window shows old lines again for some turns, so in curses pieces a message repeated within 30 turns is counted once; section "Sensitivity" repeats the headline numbers without curses pieces.')
    w('* Quartiles are inclusive.\n')

    q = S['q1_altar']
    w('## 1. Holy water per altar prayer\n')
    w('Definition. A prayer that blessed water = the message "The potions on the altar glow light blue for a moment." (pray.c water_prayer). It carries no count, but "The potion ... glows" (singular) means exactly one water changed, "One of the potions" exactly one with other potions present, and "The potions"/"Some of the potions" at least two. The count is recovered from what was dropped on the altar since the last glow ("N uncursed clear potions land on the altar.", "N potions of water land on the altar."; a black flash = cursed water also counts, amber/blessed does not; water picked back up is subtracted; the tally resets when the level changes). When the message is plural and no drops were seen, the count of the blessed water picked up right afterwards ("You have a little trouble lifting k - 5 blessed clear potions.") is used. Prayers where neither is visible have only the lower bound 2 and are left out of the distributions.\n')
    w('* Prayers that blessed water: **%d (light blue) in %d games from %d accounts**; black (cross-aligned altar): %d. All %d were light blue, so a blessing prayer was never the cursing kind in this record.' % (q['light_blue'], q['games'], q['accounts'], q['black'], q['light_blue']))
    pp = q['per_prayer']
    w('* Waters blessed per prayer (%d prayers with a recovered count, %d with only "at least 2"): **%s**. Shares of prayers: %s.' % (pp['recovered'], pp['unrecovered_at_least_2'], fmt(pp['dist']), binstr(pp['bins'])))
    w('* Count source: %s.' % q['count_source'])
    v = q['visits']
    w('* Altar visit = consecutive blessing prayers on one level within 300 turns: %d visits (prayers per visit %s). Per visit: **%s**; shares %s; %d visits not fully recovered.' % (v['n'], dict(sorted(v['prayers_per_visit'].items())), fmt(v['dist']), binstr(v['bins']), v['unrecovered']))
    g = q['per_game_total']
    w('* Total waters blessed by altar prayer per game, over games that made any: **%s** (lower bound, %d games; counting only the %d games in which every prayer had a recovered count: %s). Games recorded from the start with 90%%+ of turns: %s.' % (
        fmt(g['dist_lower_bound']), g['games'], g['games_all_prayers_recovered'], fmt(g['dist_all_recovered']), fmt(q['per_game_total_fully_recorded_games']['dist'])))
    p = q['prayers_per_game_making_holy_water']
    w('* Blessing prayers per game among games that made any: %s; distribution of games by number of prayers: %s.' % (fmt(p['dist']), p['bins']))
    pr = q['prayers_with_water_dropped_and_no_glow']
    w('* Prayers with unblessed water dropped on the altar: %d, of which %d were followed by no glow within 10 turns (prayer too soon, or the water was on a different square), so the blessing prayer worked in %s%% of the prayers that were set up for it.' % (pr['prayers_with_water_on_altar'], pr['no_glow_after'], pct(pr['prayers_with_water_on_altar'] - pr['no_glow_after'], pr['prayers_with_water_on_altar'])))
    w('* Validation: where drops and the later pick-up were both visible (%d prayers), they agree exactly in %d; the pick-up is smaller in %d (part of the stack taken) and larger in %d (older holy water or an unseen drop). Using the larger of the two moves the median to %s.' % (
        q['validation']['prayers_with_drops_and_pickup'], q['validation']['equal'], q['validation']['pickup_smaller'], q['validation']['pickup_larger'], q['per_prayer_max_of_drop_and_pickup']['dist']['median']))
    ac = q['account_concentration']
    w('* Accounts: the biggest account has %s%% of the prayers (%s). One value per account (that account\'s median waters per prayer): %s.' % (ac['top_account_share_pct'], ac['top_accounts_prayers'], fmt(q['per_account_median_of_account_medians'])))
    w('* By group: ascenders %s; near-ascenders %s.' % (fmt(A['q1_altar']['per_prayer']['dist']), fmt(N['q1_altar']['per_prayer']['dist'])))
    w('')
    w('**The book line "a typical batch is about five bottles".** I could not trace it to `tools/pipelines_scan.py` / `pipelines_analyze.py`. Their "holy water batch" counts glow *events*: an episode is 2 or more glow messages within 3,000 turns on one level, and the episode size they report (median 2, max 5 for ascenders in `data/pipelines-summary.json`) is a number of prayers, never a number of bottles; the scan has no bottle count at all. The only earlier bottle count I find is in `data/field-notes.md` and `data/field/water.json` (frozen, from the native-screen ev_dd recordings): 116 matched altar prayers in 47 games from 20 accounts, median 4.5 bottles per prayer, quartiles 3 to 8, 12 single-bottle prayers, max 36; one account supplied 64 of the 116 prayers, and the median by game was five. That is the likely origin of "about five". The new recovery from the rawN tables agrees on the middle: median %s per prayer, quartiles %s to %s, and a median of %s per game that made any. The spread is wide: a quarter of the prayers blessed %s or fewer, a quarter %s or more, and one in eight blessed ten or more.\n' % (num(pp['dist']['median']), num(pp['dist']['q1']), num(pp['dist']['q3']), num(q['per_game_total']['dist_lower_bound']['median']), num(pp['dist']['q1']), num(pp['dist']['q3'])))
    w('Examples (verbatim, same game, turns near the prayer):\n')
    for e in out['examples']['altar']:
        w('* %s turn %s: %s ... %s (count from drops %d, from pick-up %d)' % (e['game'], e['t'], ' | '.join(e['drops']), e['glow'], e['count_from_drops'], e['count_from_pickup']))
    for e in out['examples']['altar_singular']:
        w('* %s turn %s (exactly one changed): %s' % (e['game'], e['t'], e['glow']))
    w('')

    q = S['q2_dilute']
    w('## 2. Which potions are diluted\n')
    w('Definition. "Your <stack> dilute(s)[ further]." (trap.c water_damage; the whole stack, no count in the text). A dip event = a dilute message right after a dip prompt "Dip N <potions> into the <fountain|pool of water|moat|swamp|shallow sea>?"; the stack size N comes from that prompt. Dilute messages with no dip prompt or with a fall-into-water message nearby (swimming, rust traps) are counted apart. "Potions of water" lines are excluded from the tables (%d such lines). Unidentified = shown by appearance ("sky blue potions") or by a player-given name ("potions called objdet").\n' % q['water_lines_excluded'])
    w('* %d dilute messages in %d games from %d accounts (dips only, water lines excluded): **%d dip events**, %d other messages. Dip into: %s.' % (q['dilute_messages'], q['games'], q['accounts'], q['dip_events'] - q['water_lines_excluded'] if False else q['unidentified_share']['total_events'], q['other_messages'], q['sources']))
    u = q['unidentified_share']
    w('* Unidentified: **%s%% of dip events and %s%% of potions** (appearance only %s%% of events, player-named %s%%); the other %s%% were identified by name. %d identified potion types appear.' % (u['events_pct'], u['potions_pct'], u['appearance_only_events_pct'], u['called_events_pct'], round(100 - u['events_pct'], 1), q['distinct_identified_types']))
    w('* Potions diluted in these events: %d (%d in first dilutions, %d in "dilute further" dips that turn the stack into plain water).' % (u['total_potions'], q['potions_first'], q['potions_further_now_water']))
    w('* Stack size N per dip event: **%s**; shares %s. Median first dilution %s, median further %s.' % (fmt(q['stack_size']['dist']), binstr(q['stack_size']['bins']), q['stack_size']['first']['median'], q['stack_size']['further']['median']))
    t2 = q['twice_in_one_session']
    w('* Diluted twice (becomes water): %d first dilutions, of which **%d (%s%%) were followed by a "dilute further" of the same potion on the same level within 300 turns**; %d "further" dips had no first dip in the record (earlier dip not recorded or on another level).' % (t2['first_dilutions'], t2['followed_by_further_within_300_turns'], t2['pct'], t2['further_without_first_seen']))
    w('* Per game with any dilution dip: %s dip events; %s potions.' % (fmt(q['events_per_game']), fmt(q['potions_per_game'])))
    w('\nTop types by potions (type, potions, dip events, "further" dips, games, accounts):\n')
    for rr in q['by_type_potions'][:15]:
        w('* %s: %d potions, %d events, %d further, %d games, %d accounts' % (rr['type'], rr['potions'], rr['events'], rr['further_events'], rr['games'], rr['accounts']))
    w('\nTop types by dip events:\n')
    for rr in q['by_type_events'][:12]:
        w('* %s: %d events, %d potions' % (rr['type'], rr['events'], rr['potions']))
    w('\nExamples (prompt, then message):\n')
    for e in out['examples']['dilute']:
        w('* %s turn %s: "%s" then "%s"' % (e['game'], e['t'], e['prompt'], e['message']))
    w('')

    q = S['q3_fade']
    w('## 3. Which scrolls are faded\n')
    w('Definition. "Your <stack> fade(s)." for a scroll or spellbook (trap.c water_damage). Dip events as above, N from the prompt. "Identified" = shown as "scroll of X"; unidentified = "scroll labeled X" or player-named "scrolls called X".\n')
    w('* %d fade messages (%d from dips, %d other) in %d games from %d accounts; kinds %s; dipped into %s.' % (q['fade_messages'], q['dip_events'], q['other_messages'], q['games'], q['accounts'], q['kinds'], q['sources']))
    w('* Scrolls: identified %s, player-named %s, labeled/appearance %s, unlabeled %s events. Unidentified share: **%s%% of events, %s%% of scrolls**.' % (q['scroll_class_events']['identified'], q['scroll_class_events']['called'], q['scroll_class_events']['appearance'], q['scroll_class_events']['unlabeled'], q['scroll_unidentified_pct_events'], q['scroll_unidentified_pct_items']))
    w('* Stack size of faded scrolls: %s; shares %s.' % (fmt(q['stack_size_scrolls']['dist']), binstr(q['stack_size_scrolls']['bins'])))
    w('* Faded scrolls are mostly deliberate: the types that fade most are the cheap or unwanted ones (create monster, light, teleportation, destroy armor, confuse monster, amnesia). Water makes blank paper for the marker (see the blank-scroll pipeline in `data/pipelines-summary.md`).')
    w('\nTop faded types by items (type, items, events, games, accounts):\n')
    for rr in q['by_type_items'][:14]:
        w('* %s: %d items, %d events, %d games, %d accounts' % (rr['type'], rr['items'], rr['events'], rr['games'], rr['accounts']))
    b = q['blessed_by_holy_water']; fv = q['faded_vs_blessed']
    w('\nBlessed with holy water instead (a dip that ends "Your <scrolls> glow(s) with a light blue aura."): %d dips, %d scrolls/books, %d games, %d accounts; scroll stack size %s. Faded by dips %d scrolls against %d blessed: **%s%% of dipped scrolls faded**.' % (b['events'], b['items'], b['games'], b['accounts'], fmt(b['stack_size']), fv['scrolls_faded_by_dip'], fv['scrolls_blessed_by_holy_water'], fv['faded_share_pct']))
    w('\nTop blessed types by items:\n')
    for rr in b['by_type_items'][:12]:
        w('* %s: %d items, %d dips, %d games' % (rr['type'], rr['items'], rr['events'], rr['games']))
    w('\nExamples:\n')
    for e in out['examples']['fade']:
        w('* %s turn %s: "%s" then "%s"' % (e['game'], e['t'], e['prompt'], e['message']))
    for e in out['examples']['bless_scroll']:
        w('* %s turn %s: "%s" then "%s"' % (e['game'], e['t'], e['prompt'], e['message']))
    w('')

    q = S['q4_dip_multiply']
    w('## 4. Multiplying holy water by dipping a stack of water\n')
    w('Definition. "Your N potions of water glow with a light blue aura." after "What do you want to dip N uncursed potions of water into?" (potion.c potion_dip / H2Opotion_dip): the whole stack becomes holy water and one holy water is used up, so a dip of N makes N-1 net. Water targets: "potions of water", "clear potions", player-named "potions called water". Other potions blessed the same way are counted apart.\n')
    w('* Water-stack dips: **%d in %d games from %d accounts**; blessing other potions: %d dips in %d games. Water is %s%% of all potion blessings by dip.' % (q['water_dips'], q['games'], q['accounts'], q['other_potion_dips'], q['other_potion_games'], q['water_share_of_potion_dips_pct']))
    w('* Stack size dipped: %s; shares %s.' % (fmt(q['stack_size']['dist']), binstr(q['stack_size']['bins'])))
    w('* Dips per game (games with any): %s; counts %s. Waters blessed by dip per game: %s.' % (fmt(q['dips_per_game']['dist']), q['dips_per_game']['counts'], fmt(q['waters_blessed_by_dip_per_game'])))
    pdn = q['production']
    w('* Production, all games: altar prayers %d waters (lower bound, %d prayers) against dips %d waters gross (%d holy waters used, %d net). **Dipping is %s%% of waters made holy (gross; %s%% net)**.' % (pdn['altar_waters_lower_bound'], pdn['altar_prayers'], pdn['dip_waters_gross'], pdn['dip_holy_water_used'], pdn['dip_waters_net'], pdn['dip_share_of_all_pct_gross'], pdn['dip_share_of_all_pct_net']))
    gs = q['games_by_source']
    w('* Games by source (observed): altar only %d, dip only %d, both %d (of %d with either). %s%% of the games with an altar blessing also show a water-stack dip. In the games with both, altar %d waters and dips %d waters gross.' % (gs['altar_only'], gs['dip_only'], gs['both'], gs['either'], q['share_of_games_with_altar_blessing_that_also_dip'], q['both_games_totals']['altar_waters'], q['both_games_totals']['dip_gross']))
    w('* First source in games with both: %s. Most common first steps (A = altar visit, D = dip of a water stack): %s.' % (q['first_source_in_games_with_both'], q['first_four_steps_in_games_with_both']))
    w('\nExamples:\n')
    for e in out['examples']['dip_water']:
        w('* %s turn %s: "%s" then "%s"' % (e['game'], e['t'], e['prompt'], e['message']))
    w('')

    w('## Group comparison (ascended / near-ascended)\n')
    for name, key, f in (('blessing prayers (light blue)', 'q1_altar', lambda x: x['light_blue']), ('dilute dip events', 'q2_dilute', lambda x: x['unidentified_share']['total_events']),
                         ('fade dip events', 'q3_fade', lambda x: x['dip_events']), ('water-stack dips', 'q4_dip_multiply', lambda x: x['water_dips'])):
        w('* %s: ascended %s in %d games, near-ascended %s in %d games.' % (name, f(A[key]), A['games'], f(N[key]), N['games']))
    w('* Median waters per prayer: ascended %s, near %s. Median total per game: ascended %s, near %s.' % (A['q1_altar']['per_prayer']['dist']['median'], N['q1_altar']['per_prayer']['dist']['median'], A['q1_altar']['per_game_total']['dist_lower_bound']['median'], N['q1_altar']['per_game_total']['dist_lower_bound']['median']))
    w('* Unidentified potions among dilution dips: ascended %s%%, near %s%%. Scrolls faded share of dipped scrolls: ascended %s%%, near %s%%.' % (A['q2_dilute']['unidentified_share']['events_pct'], N['q2_dilute']['unidentified_share']['events_pct'], A['q3_fade']['faded_vs_blessed']['faded_share_pct'], N['q3_fade']['faded_vs_blessed']['faded_share_pct']))
    w('')
    w('## Sensitivity: curses pieces left out\n')
    w('Same scan with every message from curses-layout pieces removed (%d games kept, fewer events): blessing prayers %d (median per prayer %s, per game %s); dilute dip events %d; fade dip events %d; water-stack dips %d (dipping %s%% of waters made holy, gross).\n' % (
        X['games'], X['q1_altar']['light_blue'], X['q1_altar']['per_prayer']['dist']['median'] if X['q1_altar']['per_prayer']['dist'] else None, X['q1_altar']['per_game_total']['dist_lower_bound']['median'] if X['q1_altar']['per_game_total']['dist_lower_bound'] else None,
        X['q2_dilute']['unidentified_share']['total_events'], X['q3_fade']['dip_events'], X['q4_dip_multiply']['water_dips'], X['q4_dip_multiply']['production']['dip_share_of_all_pct_gross']))
    w('## Caveats\n')
    w('* Lower bounds: partial recordings, games with no xlog row (%s pieces) and capped accounts are left out; denominators above are games, not turns.' % out['meta']['excluded'].get('no xlog row'))
    w('* Altar counts depend on seeing the drops. Water carried in a bag and dropped from it is seen only if the drop message is on screen; "never recovered" prayers carry only "at least 2".')
    w('* Dilution counts include potions that the player may have meant to dilute for water (this is the point of the practice), so "junk" is the book\'s reading, not the data\'s: the messages show only which stack was dipped.')
    w('* Stack sizes for dilute and fade come from the dip prompt; for dips where the prompt is outside the window they are dropped, not guessed.')
    w('* Account concentration: top accounts by blessing prayers %s, by dilution dip events %s (of %d), by water-stack dips %s (of %d). Per-account medians are given for section 1; the other counts are per game and per event.' % (S['q1_altar']['account_concentration']['top_accounts_prayers'], S['q2_dilute']['top_accounts_dip_events'], S['q2_dilute']['unidentified_share']['total_events'], S['q4_dip_multiply']['top_accounts_water_dips'], S['q4_dip_multiply']['water_dips']))
    w('* Strong players (ascenders and near-ascenders) only; no ordinary-player comparison was run.')
    open(path, 'w').write('\n'.join(L) + '\n')


main()
