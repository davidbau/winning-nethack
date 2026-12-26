#!/usr/bin/env python3
"""Aggregate the per-game gold ledgers.  usage: gold_analyze.py GAMEDIR OUT.json"""
import collections, json, os, random, statistics as S, sys

D, OUT = sys.argv[1:3]
G = [json.load(open(os.path.join(D, f))) for f in sorted(os.listdir(D)) if f.endswith('.json')]
random.seed(7)
KINDS = ('ascended', 'near')
TRANSFER = ('take-out of container', 'put into container')


def med(v):
    v = [x for x in v if x is not None]
    return S.median(v) if v else None


def boot(items, fn, n=400):
    """90% interval of fn(list of items), resampling whole accounts (item['name'])"""
    acc = collections.defaultdict(list)
    for g in items: acc[g['name']].append(g)
    names = list(acc); vals = []
    for _ in range(n):
        s = []
        for _ in names: s += acc[random.choice(names)]
        v = fn(s)
        if v is not None: vals.append(v)
    vals.sort()
    if len(vals) < 10: return None
    return [round(vals[int(.05 * len(vals))], 3), round(vals[min(len(vals) - 1, int(.95 * len(vals)))], 3)]


def external(d):
    return {k: v for k, v in d.items() if k not in TRANSFER}


def obs_turns(g): return sum(p['obs_turns'] for p in g['pieces'])


R = {'method_notes': {'ledger games': len(G)}}
for kind in KINDS:
    gs = [g for g in G if g['kind'] == kind]
    r = {'games': len(gs), 'accounts': len({g['name'] for g in gs})}
    obs = [obs_turns(g) for g in gs]
    cov = [o / max(1, g['turns']) for o, g in zip(obs, gs)]
    r['observed_turns_total'] = sum(obs)
    r['game_turns_total'] = sum(g['turns'] for g in gs)
    r['observed_share_of_all_turns'] = round(sum(obs) / sum(g['turns'] for g in gs), 3)
    r['median_game_coverage'] = round(med(cov), 3)
    r['games_cov_ge_50'] = sum(c >= .5 for c in cov); r['games_cov_ge_90'] = sum(c >= .9 for c in cov)
    r['games_with_any_gold_obs'] = sum(o > 0 for o in obs)
    ext = collections.Counter(); extout = collections.Counter()
    for g in gs:
        for k, v in external(g['rise']).items(): ext[k] += v
        for k, v in external(g['fall']).items(): extout[k] += v
    tot = sum(ext.values()); r['external_in_total'] = tot
    r['external_in_per_1000_obs_turns'] = round(tot / max(1, sum(obs)) * 1000, 1)
    r['external_in_mix'] = {k: round(v / tot, 3) for k, v in ext.most_common()}
    r['external_in_mix_ci'] = {}
    for lab in list(ext)[:8]:
        r['external_in_mix_ci'][lab] = boot(gs, lambda s, lab=lab: (lambda a, b: a / b if b else None)(
            sum(g['rise'].get(lab, 0) for g in s), sum(sum(external(g['rise']).values()) for g in s)))
    totout = sum(extout.values()); r['external_out_total'] = totout
    r['external_out_mix'] = {k: round(v / totout, 3) for k, v in extout.most_common()}
    r['container_moves'] = {'put_in': sum(g['fall'].get('put into container', 0) for g in gs),
                            'taken_out': sum(g['rise'].get('take-out of container', 0) for g in gs)}
    # gold per 1000 observed turns by Dlvl band
    bands = collections.defaultdict(collections.Counter); obsb = collections.Counter()
    for g in gs:
        for b, d in g['rise_band'].items():
            for k, v in external(d).items(): bands[b][k] += v
        for p in g['pieces']:
            for b, v in p.get('obs_by_band', {}).items(): obsb[b] += v
    r['by_band'] = {b: {'obs_turns': obsb[b], 'in_per_1000': round(sum(bands[b].values()) / obsb[b] * 1000, 1) if obsb[b] else None,
                        'mix': {k: round(v / max(1, sum(bands[b].values())), 3) for k, v in bands[b].most_common(5)}}
                    for b in ('1-4', '5-9', '10-14', '15-19', '20-24', '25-29', '30+') if b in bands or obsb[b]}
    st = collections.defaultdict(collections.Counter)
    for g in gs:
        for s, d in g['rise_stage'].items():
            for k, v in external(d).items(): st[int(s)][k] += v
    r['by_stage_thousand_turns'] = {str(s): {k: v for k, v in st[s].most_common(4)} for s in sorted(st)}
    sale = sum(v for k, v in ext.items() if k.startswith('sale'))
    r['sales'] = {'share_of_external_in': round(sale / tot, 4),
                  'share_ci': boot(gs, lambda s: (lambda a, b: a / b if b else None)(
                      sum(v for g in s for k, v in g['rise'].items() if k.startswith('sale')),
                      sum(sum(external(g['rise']).values()) for g in s)))}
    sold = collections.Counter(); soldn = collections.Counter()
    for g in gs:
        for e in g['sold']: sold[e['cls']] += e['amt']; soldn[e['cls']] += 1
    r['sales']['amount'] = dict(sold); r['sales']['count'] = dict(soldn)
    deep = sum(v for b in ('10-14', '15-19', '20-24', '25-29', '30+') for k, v in bands[b].items() if k in ('floor gold', 'vault gold', 'monster drop (kill nearby)'))
    r['deep_floor_vault_drop_share'] = round(deep / tot, 3)
    r['deep_share_ci'] = boot(gs, lambda s: (lambda a, b: a / b if b else None)(
        sum(v for g in s for b in ('10-14', '15-19', '20-24', '25-29', '30+') for k, v in g['rise_band'].get(b, {}).items()
            if k in ('floor gold', 'vault gold', 'monster drop (kill nearby)')),
        sum(sum(external(g['rise']).values()) for g in s)))
    # per-game external totals in games with good coverage
    good = [g for g in gs if obs_turns(g) >= .5 * g['turns']]
    r['n_cov50'] = len(good)
    r['cov50_median_external_in'] = med([sum(external(g['rise']).values()) for g in good])
    r['cov50_median_by_source'] = {k: med([g['rise'].get(k, 0) for g in good]) for k in ext}
    # gold level over time: peak and typical carried gold (samples)
    pk = [max((v for _, v in g['gold_samples']), default=0) for g in gs if g['gold_samples']]
    r['peak_carried_gold_median'] = med(pk)
    # containers
    cs = [c for g in gs for c in g['container'].values()]
    r['containers'] = {'games_with_gold_put': sum(any(c['put'] > 0 for c in g['container'].values()) for g in gs),
                       'put_total_observed': sum(c['put'] for c in cs), 'take_total_observed': sum(c['take'] for c in cs),
                       'games_with_look_inside': sum(any(c['looks'] for c in g['container'].values()) for g in gs),
                       'games_with_menu_gold_anchor': sum(any(c['anchors'] and any(a[2] == 'menu' for a in c['anchors']) for c in g['container'].values()) for g in gs),
                       'median_looks_per_game_with_container': med([sum(c['looks'] for c in g['container'].values()) for g in gs if g['container']])}
    # end state: dumplog
    dl = [g for g in gs if g['dumplog']]
    fin = [(g['dumplog']['carried'], sum(g['dumplog']['containers'].values()), g['xlog_gold']) for g in dl]
    r['end_state'] = {'games_with_dumplog': len(dl), 'median_carried': med([a for a, b, c in fin]),
                      'median_in_containers': med([b for a, b, c in fin]), 'median_total': med([a + b for a, b, c in fin]),
                      'median_xlog_gold': med([c for a, b, c in fin]),
                      'share_more_in_containers_than_carried': round(sum(b > a for a, b, c in fin) / max(1, len(fin)), 3),
                      'share_with_container_gold_ge_1000': round(sum(b >= 1000 for a, b, c in fin) / max(1, len(fin)), 3),
                      'xlog_vs_carried_equal_share': round(sum(a == c for a, b, c in fin) / max(1, len(fin)), 3),
                      'carried_ci': boot(dl, lambda s: med([x['dumplog']['carried'] for x in s])),
                      'container_ci': boot(dl, lambda s: med([sum(x['dumplog']['containers'].values()) for x in s]))}
    # big spends
    big = [dict(b, name=g['name']) for g in gs for b in g['big']]
    bs = collections.defaultdict(list)
    for b in big: bs[b['label']].append(b['amt'])
    r['big_spends_ge500'] = {k: {'n': len(v), 'total': sum(v), 'median': med(v), 'max': max(v)} for k, v in bs.items()}
    r['largest_spends'] = sorted([(b['amt'], b['label'], b['d'] or 0, b['xl'] or 0) for b in big], reverse=True)[:8]
    R[kind] = r

# protection and priest
rows = []
for g in G:
    gp = [b for b in g['big'] if b['label'] == 'priest donation']
    for p in g['priest']:
        status = 'confirmed' if p['tier'] == 'protection' else 'probable' if (p['tier'] is None and p['tier_inferred'] == 'protection?') else \
            'no gain (generous msg)' if p['tier'] == 'generous' and p['tier_inferred'] == 'protection?' else 'other'
        m = [b for b in gp if abs(b['t'] - p['t']) <= 8 and p['offer'] and abs(b['amt'] - p['offer']) <= max(5, .02 * p['offer'])]
        b = m[0] if m else None
        rows.append(dict(p, kind=g['kind'], name=g['name'], start=g['start'], status=status, matched=bool(b), big=b))
Pz = {'contacts': len(rows), 'by_status': {f'{k}/{s}': n for (k, s), n in collections.Counter((r['kind'], r['status']) for r in rows).most_common()}}
for kind in KINDS:
    ps = [r for r in rows if r['kind'] == kind and r['status'] in ('confirmed', 'probable')]
    conf = [r for r in ps if r['status'] == 'confirmed']
    d = {'purchases_confirmed': len(conf), 'purchases_confirmed_or_probable': len(ps),
         'games_with_purchase': len({(r['name'], r['start']) for r in ps}),
         'accounts': len({r['name'] for r in ps}),
         'median_offer': med([r['offer'] for r in ps]), 'median_xl': med([r['xl'] for r in ps]),
         'median_turn': med([r['t'] for r in ps]), 'median_dlvl': med([r['d'] for r in ps]),
         'median_gold_on_hand_before': med([r['gold_before'] for r in ps]),
         'median_offer_per_xl': med([r['offer'] / r['xl'] for r in ps if r['offer'] and r['xl']]),
         'median_suggested_unit': med([r['suggested'] for r in ps]),
         'share_gold_before_covers_offer': round(sum((r['gold_before'] or 0) >= (r['offer'] or 1e9) for r in ps) / max(1, len(ps)), 3),
         'median_container_known_at_purchase': med([r['container_known'] for r in ps]),
         'share_container_gold_known_positive': round(sum(r['container_known'] > 0 for r in ps) / max(1, len(ps)), 3),
         'ci_median_offer': boot([dict(name=r['name'], offer=r['offer']) for r in ps], lambda s: med([x['offer'] for x in s]))}
    per_game = collections.Counter((r['name'], r['start']) for r in ps)
    d['purchases_per_game_median'] = med(list(per_game.values())); d['purchases_per_game_max'] = max(per_game.values()) if per_game else None
    # gaps between purchases within a game
    gaps = []
    bygame = collections.defaultdict(list)
    for r in ps: bygame[(r['name'], r['start'])].append(r['t'])
    for ts in bygame.values():
        ts.sort(); gaps += [b - a for a, b in zip(ts, ts[1:]) if b - a > 5]
    d['median_turns_between_purchases'] = med(gaps)
    # funding: matched purchases that have a ledger entry
    mt = [r for r in ps if r['big']]
    d['matched_to_ledger'] = len(mt)
    full = [r for r in mt if r['big']['piece_starts_at_game_start']]
    d['matched_from_game_start_piece'] = len(full)

    def origin(items):
        agg = collections.Counter(); open_gold = 0; spent = 0
        for r in items:
            b = r['big']
            for k, v in b['cum_ext_in'].items(): agg[k] += v
            open_gold += b['piece_open_gold']
        tot = sum(agg.values()) + open_gold
        out = {k: round(v / tot, 3) for k, v in agg.most_common()}
        out['held_at_piece_start'] = round(open_gold / tot, 3)
        return out, tot
    if mt:
        d['origin_all_matched'], _ = origin(mt)
    if full:
        d['origin_game_start_pieces'], _ = origin(full)
    # sources since the previous big spend (carried-gold view, excludes container transfers)
    sp = collections.Counter(); sp_all = collections.Counter()
    for r in mt:
        for k, v in r['big']['since_prev_big'].items():
            sp_all[k] += v
            if k not in TRANSFER: sp[k] += v
    tt = sum(sp_all.values())
    d['carried_sources_since_prev_big'] = {k: round(v / tt, 3) for k, v in sp_all.most_common()} if tt else {}
    Pz[kind] = d
R['protection'] = Pz
# top protection games table
rows_out = []
for r in rows:
    if r['status'] in ('confirmed', 'probable'):
        b = r['big']
        rows_out.append({k: r[k] for k in ('kind', 'name', 'start', 't', 'd', 'xl', 'offer', 'suggested', 'suggested2', 'gold_before', 'container_known', 'status')})
        rows_out[-1]['cum_ext_in'] = b['cum_ext_in'] if b else None
        rows_out[-1]['since_prev'] = b['since_prev_big'] if b else None
R['protection_rows'] = rows_out
json.dump(R, open(OUT, 'w'), indent=1, default=str)
for k in KINDS:
    print(k, json.dumps({x: y for x, y in R[k].items() if x not in ('by_stage_thousand_turns', 'by_band')}, default=str)[:3500])
print(json.dumps(R['protection'], default=str)[:4500])
