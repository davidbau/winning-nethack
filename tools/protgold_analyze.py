#!/usr/bin/env python3
"""Gold ledger before the first protection purchase: tables from tools/protgold_scan.py output.
usage (repository root):  python3 tools/protgold_analyze.py RAW.json data/protgold-summary.json data/protgold-summary.md

Games kept: the first purchase ('Thou hast been rewarded for thy devotion') falls inside the recording that runs unbroken from the start.
Credit-loop games (3 or more shop-credit messages before the purchase) are listed apart: their status-line gold moves with shop credit and
the ledger cannot follow it.  Shares are pooled (gold of one source over gold of all sources, all games) with 90% intervals from 2,000
resamples of accounts, and per game (median share, and the share of games where the source gave at least 10%).
"""
import collections, json, random, statistics, sys

RAW, OUTJ, OUTM = sys.argv[1:4]
SEED = 20261230
random.seed(SEED)


def q(v, p):
    v = sorted(v)
    if not v: return None
    k = (len(v) - 1) * p; f = int(k); c = min(f + 1, len(v) - 1)
    return v[f] + (v[c] - v[f]) * (k - f)


def quart(v):
    v = [x for x in v if x is not None]
    return dict(n=len(v), med=q(v, .5), q1=q(v, .25), q3=q(v, .75), lo=min(v) if v else None, hi=max(v) if v else None) if v else dict(n=0)


def fq(d, unit=''):
    if not d.get('n'): return 'none'
    return '%s (%s to %s)%s' % (f0(d['med']), f0(d['q1']), f0(d['q3']), unit)


def f0(x): return '{:,.0f}'.format(x)
def pc(x): return '%.0f%%' % (100 * x)


SRC_ORDER = ['floor gold, Dlvl 1-4', 'floor gold, Dlvl 5+', 'floor gold, Mines', 'monster drops, Mines', 'monster drops, Dlvl 1-4', 'monster drops, Dlvl 5+',
             'vault', 'dug out of rock', 'loot of a floor chest or box', 'starting gold', 'sold: gems', 'sold: other items', 'sold: contents of a container',
             'taken from a stash whose filling was not seen', 'cause not found']
GROUPING = {'floor gold': ['floor gold, Dlvl 1-4', 'floor gold, Dlvl 5+', 'floor gold, Mines'],
            'monster drops': ['monster drops, Mines', 'monster drops, Dlvl 1-4', 'monster drops, Dlvl 5+'],
            'vault': ['vault'], 'selling': ['sold: gems', 'sold: other items', 'sold: contents of a container'],
            'starting gold': ['starting gold'], 'digging and chests': ['dug out of rock', 'loot of a floor chest or box'],
            'unseen (stash origin, no message)': ['taken from a stash whose filling was not seen', 'cause not found']}
PLACE = {'floor gold': 'floor gold', 'monster drop': 'monster drops'}


def place(e):
    if e.get('mines'): return 'Mines'
    return 'Dlvl 1-4' if (e.get('d') or 0) <= 4 else 'Dlvl 5+'


def ledger(g):
    """per-source gold gained before the purchase prompt, internal moves netted out"""
    L = collections.Counter(); internal = collections.Counter()
    L['starting gold'] += g.get('opening_gold') or 0
    stolen = 0
    tl = sorted([(e['t'], 0, e) for e in g['events']] + [(f['t'], -1, f) for f in g['falls'] if f['label'].startswith('theft')], key=lambda x: (x[0], x[1]))
    for t_, kind, e in tl:
        if kind == -1:
            stolen += -e['amt']; continue
        lab, a = e['label'], e['amt']
        if lab == 'monster drop' and stolen > 0:
            take = min(a, stolen); stolen -= take; a -= take; internal['gold recovered from a thief'] += take
            if a <= 0: continue
        if lab in ('floor gold', 'monster drop'):
            L['%s, %s' % (PLACE[lab], place(e))] += a
        elif lab == 'vault': L['vault'] += a
        elif lab == 'dug out': L['dug out of rock'] += a
        elif lab == 'loot of a floor chest or box': L[lab] += a
        elif lab == 'sale: gems': L['sold: gems'] += a
        elif lab == 'sale: other items': L['sold: other items'] += a
        elif lab == 'sale: container contents': L['sold: contents of a container'] += a
        elif lab in ('take-out of own container', 'own dropped gold re-picked'): internal[lab] += a
        elif lab == 'unobserved gap': internal['unobserved gap change'] += a
        else: L['cause not found'] += a
    # a stash is a hand-off: take-outs beyond what the hero was seen to put in are gold of unseen origin
    bal = 0; excess = 0
    for t, take, put, cn in sorted(g['cont'], key=lambda c: c[0]):
        if put: bal += put
        if take:
            ex = max(0, take - bal); excess += ex; bal = max(0, bal - take)
    L['taken from a stash whose filling was not seen'] += excess
    return L, bal, internal


def bal_at(g, t):
    bal = 0
    for tt, take, put, cn in sorted(g['cont'], key=lambda c: c[0]):
        if tt > t: break
        bal += put; bal = max(0, bal - take)
    return bal


def carried_at(g, t):
    v = None
    for tt, x in g['samples']:
        if tt > t: break
        v = x
    return v


def peak_xl(g, t):
    m = 0
    for tt, x in g['xlt']:
        if tt > t: break
        m = max(m, x)
    return m


def boot_pooled(games, sources, B=2000):
    """pooled share of each source with account-resampled intervals; games = list of (account, Counter)"""
    acc = collections.defaultdict(list)
    for a, L in games: acc[a].append(L)
    names = list(acc)
    def share(sel):
        tot = collections.Counter(); T = 0
        for a in sel:
            for L in acc[a]:
                for k, v in L.items(): tot[k] += v; T += v
        return {s: (tot[s] / T if T else 0) for s in sources}
    point = share(names)
    reps = collections.defaultdict(list)
    for _ in range(B):
        sel = [random.choice(names) for _ in names]
        for s, v in share(sel).items(): reps[s].append(v)
    return point, {s: (q(reps[s], .05), q(reps[s], .95)) for s in sources}


def main():
    G = json.load(open(RAW))
    rows = [g for g in G if 'purchase' in g]
    for g in G:
        g['strong'] = g['group'] in ('ascended', 'near')
    for g in rows:
        g['loop'] = g['credit_msgs'] >= 3
    res = dict(n_games={}, cohort_note='games whose first purchase is inside the unbroken recording from the start')
    cohorts = {'strong': lambda g: g['strong'], 'ascended': lambda g: g['group'] == 'ascended', 'near': lambda g: g['group'] == 'near',
               'ordinary': lambda g: g['group'] == 'ordinary'}
    L = []
    out = {}
    sources = SRC_ORDER
    for cname, sel in cohorts.items():
        allg = [g for g in rows if sel(g)]
        gs = [g for g in allg if not g['loop']]
        c = dict(n_games_first_purchase_in_unbroken_recording=len(allg), n_credit_loop_games_left_out=len(allg) - len(gs), n_games=len(gs),
                 n_accounts=len({g['name'] for g in gs}))
        if not gs:
            out[cname] = c; continue
        led = [(g, *ledger(g)) for g in gs]
        tot_gain = [sum(l.values()) for g, l, b, i in led]
        point, ci = boot_pooled([(g['name'], l) for g, l, b, i in led], sources)
        grouped = {}
        for k, mem in GROUPING.items():
            grouped[k] = sum(point[m] for m in mem)
        gl = [(g['name'], collections.Counter({k: sum(l[m] for m in mem) for k, mem in GROUPING.items()})) for g, l, b, i in led]
        gpoint, gci = boot_pooled(gl, list(GROUPING))
        PL = {'Mines (floor gold and monster drops)': ['floor gold, Mines', 'monster drops, Mines'],
              'Dlvl 1-4 main dungeon (floor gold and monster drops)': ['floor gold, Dlvl 1-4', 'monster drops, Dlvl 1-4'],
              'Dlvl 5 and deeper main dungeon (floor gold and monster drops)': ['floor gold, Dlvl 5+', 'monster drops, Dlvl 5+'],
              'vault': ['vault'], 'sold to shopkeepers': GROUPING['selling'], 'everything else': ['starting gold', 'dug out of rock', 'loot of a floor chest or box', 'taken from a stash whose filling was not seen', 'cause not found']}
        plpoint, plci = boot_pooled([(g['name'], collections.Counter({k: sum(l[m] for m in mem) for k, mem in PL.items()})) for g, l, b, i in led], list(PL))
        nov = [(g['name'], collections.Counter({k: sum(l[m] for m in mem) for k, mem in GROUPING.items()})) for g, l, b, i in led if l['vault'] == 0 and not g['heists']]
        novpoint, novci = boot_pooled(nov, list(GROUPING)) if nov else ({}, {})
        spend = collections.Counter()
        for g in gs:
            for f in g['falls']:
                if f['label'] not in ('put into container',): spend[f['label']] += -f['amt']
        # per game shares
        per = {}
        for s in sources:
            sh = [(l[s] / sum(l.values())) if sum(l.values()) else 0 for g, l, b, i in led]
            per[s] = dict(median_share=q(sh, .5), games_ge_10pct=sum(1 for x in sh if x >= .10), games_any=sum(1 for g, l, b, i in led if l[s] > 0))
        pergrp = {}
        for k, mem in GROUPING.items():
            sh = [(sum(l[m] for m in mem) / sum(l.values())) if sum(l.values()) else 0 for g, l, b, i in led]
            pergrp[k] = dict(median_share=q(sh, .5), games_ge_10pct=sum(1 for x in sh if x >= .10), games_any=sum(1 for (g, l, b, i) in led if sum(l[m] for m in mem) > 0),
                             games_largest=0)
        for g, l, b, i in led:
            best = max(GROUPING, key=lambda k: sum(l[m] for m in GROUPING[k]))
            pergrp[best]['games_largest'] += 1
        # wealth identity: gained - falls (not puts) vs carried + stash at the prompt
        resid = []
        for g, l, b, i in led:
            fall = sum(-e['amt'] for e in g['falls'] if e['label'] != 'put into container')
            W = (g['purchase']['g'] or 0) + bal_at(g, g['purchase']['t_prompt'])
            model = sum(l.values()) - l['taken from a stash whose filling was not seen'] * 0 - fall
            resid.append((W, model))
        c.update(gain_total=quart(tot_gain), offer=quart([g['purchase']['offer'] for g, *_ in led]),
                 gold_on_hand_at_prompt=quart([g['purchase']['g'] for g, *_ in led]),
                 stash_known_at_prompt=quart([bal_at(g, g['purchase']['t_prompt']) for g, *_ in led]),
                 turn=quart([g['purchase']['t'] for g, *_ in led]), xl=quart([g['purchase']['xl'] for g, *_ in led]),
                 dlvl=quart([g['purchase']['d'] for g, *_ in led]), price_s2=quart([g['purchase']['s2'] for g, *_ in led]),
                 pooled_share={s: dict(share=point[s], lo=ci[s][0], hi=ci[s][1]) for s in sources}, grouped_share=grouped, grouped_ci={k: dict(share=gpoint[k], lo=gci[k][0], hi=gci[k][1]) for k in GROUPING},
                 no_vault_games=len(nov), no_vault_grouped={k: dict(share=novpoint[k], lo=novci[k][0], hi=novci[k][1]) for k in novpoint},
                 place_share={k: dict(share=plpoint[k], lo=plci[k][0], hi=plci[k][1]) for k in PL}, spending_before_purchase=dict(spend), internal_moves=dict(sum((i for g, l, b, i in led), collections.Counter())), per_game=per, per_game_grouped=pergrp,
                 pooled_gold={s: sum(l[s] for g, l, b, i in led) for s in sources}, n_games_with_dumplog=sum(1 for g in gs if g.get('ov')))
        # explained part: share of the gold on hand explained by labelled sources
        ok = [w for w, m in resid if w > 0]
        c['ledger_vs_wealth'] = dict(n=len(ok), median_ratio_model_to_wealth=q([m / w for w, m in resid if w > 0], .5),
                                     within_20pct=sum(1 for w, m in resid if w > 0 and abs(m - w) <= .2 * w))
        c['unobserved_turns_before_purchase'] = quart([g['unobserved_turns'] for g in gs])
        # stash use
        c['stash_games'] = dict(any_put=sum(1 for g in gs if g['cont']), with_stash_gold_at_prompt=sum(1 for g in gs if bal_at(g, g['purchase']['t_prompt']) > 0))
        # vault / digging
        c['games_with_vault'] = sum(1 for g in gs if g['heists'])
        c['games_vault_label'] = sum(1 for g, l, b, i in led if l['vault'] > 0)
        # largest-source by games (fine)
        out[cname] = c
        # milestones and price
        ms = collections.defaultdict(list); mw = collections.defaultdict(list)
        pr = []; first_visit = []
        for g in gs:
            p = g['purchase']; tp = p['t_prompt']
            dl = g['dl']
            def at(t):
                return dict(carried=carried_at(g, t), wealth=(carried_at(g, t) or 0) + bal_at(g, t), xl=peak_xl(g, t))
            d2 = next((t for t, d in dl if d == 2), None)
            M = (g.get('ev') or {}).get('M') or (g['trek']['t'] if g.get('trek') else None)
            T = (g.get('ev') or {}).get('T')
            if T is None and g.get('trek') and g['minetown_trek']:
                T = next((t for t, d in dl if t >= g['trek']['t'] and d == p['d']), None)
            if not g['minetown_trek']: T = None
            for name, t in (('Dlvl 2 arrival', d2), ('Mines entry', M if g['minetown_trek'] or (g.get('ev') or {}).get('M') else None), ('Minetown arrival', T), ('first purchase prompt', tp)):
                if t is not None and t <= tp and carried_at(g, t) is not None:
                    a = at(t); ms[name].append(a['carried']); mw[name].append(a['wealth'])
            # price and readiness
            unit2 = p['s2'] / max(1, peak_xl(g, tp)) if peak_xl(g, tp) else None
            if unit2 is None: continue
            pts = sorted({t for t, v in g['samples'] if t <= tp} | {t for t, x in g['xlt'] if t <= tp})
            def ratio(t):
                c_ = carried_at(g, t)
                if c_ is None: return None
                return (c_ + bal_at(g, t)) / (unit2 * max(1, peak_xl(g, t)))
            rr = [(t, ratio(t)) for t in pts]
            rr = [(t, r) for t, r in rr if r is not None]
            # final stretch at or above the price, up to the prompt
            start = None
            for t, r in reversed(rr):
                if r >= 1: start = t
                else: break
            row = dict(game=g['key'], role=g['role'], group=g['group'], t_prompt=tp, unit2=unit2, xl_purchase=peak_xl(g, tp), ready_from=start,
                       xl_ready=peak_xl(g, start) if start is not None else None, d_ready=next((d for t, d in reversed(dl) if t <= (start or 0)), None) if start is not None else None)
            if g['minetown_trek'] and T is not None:
                leave = next((t for t, d in dl if t > T and d != p['d']), None)
                inv = [(t, r) for t, r in rr if T <= t <= (leave if leave is not None and leave < tp else tp)]
                arr = ratio(T)
                bought_first = leave is None or tp <= leave
                row.update(minetown_T=T, leave=leave, bought_first_visit=bought_first, ratio_on_arrival=arr, ratio_max_first_visit=max([r for t, r in inv], default=None),
                           xl_arrival=peak_xl(g, T), ready_on_arrival=(arr is not None and arr >= 1),
                           enough_at_first_visit=any(r >= 1 for t, r in inv))
            pr.append(row)
        c['milestones_carried'] = {k: quart(v) for k, v in ms.items()}
        c['milestones_wealth'] = {k: quart(v) for k, v in mw.items()}
        c['price_rows'] = pr
        mt = [r for r in pr if 'minetown_T' in r]
        c['first_visit'] = dict(n=len(mt),
                                 bought_on_first_visit=sum(1 for r in mt if r['bought_first_visit']),
                                 had_price_on_arrival=sum(1 for r in mt if r['ready_on_arrival']),
                                 had_price_at_some_point_first_visit=sum(1 for r in mt if r['enough_at_first_visit']),
                                 first_visit_enough_but_bought_later=sum(1 for r in mt if (not r['bought_first_visit']) and r['enough_at_first_visit']),
                                 first_visit_short_bought_later=sum(1 for r in mt if (not r['bought_first_visit']) and not r['enough_at_first_visit']),
                                 xl_arrival=quart([r['xl_arrival'] for r in mt]), xl_purchase=quart([r['xl_purchase'] for r in mt if 'minetown_T' in r]),
                                 ratio_on_arrival=quart([r['ratio_on_arrival'] for r in mt]),
                                 wait_turns_arrival_to_prompt=quart([r['t_prompt'] - r['minetown_T'] for r in mt]))
        c['readiness'] = dict(n=len(pr), xl_when_gold_reached_price=quart([r['xl_ready'] for r in pr]), xl_at_purchase=quart([r['xl_purchase'] for r in pr]),
                              turns_ready_before_prompt=quart([r['t_prompt'] - r['ready_from'] for r in pr if r['ready_from'] is not None]),
                              ready_before_minetown_arrival=sum(1 for r in mt if r['ready_from'] is not None and r['ready_from'] <= r['minetown_T']),
                              price_per_xl=quart([r['unit2'] for r in pr]))
        # kills
        mon = collections.Counter(); mong = collections.Counter()
        for g in gs:
            for e in g['events']:
                if e['label'] == 'monster drop': mon[e.get('mon') or '?'] += e['amt']; mong[e.get('mon') or '?'] += 1
        c['monster_drop_by_monster'] = [(m, mon[m], mong[m]) for m, _ in mon.most_common(12)]
        # purchases total
        allg = [g for g in G if g['group'] in ('ascended', 'near', 'ordinary') and sel(g) and g.get('purchases_recorded')]
        cn = [len(g['purchases_recorded']) for g in allg]
        well = [len(g['purchases_recorded']) for g in allg if g.get('cov_turns', 0) >= 0.8 * g['turns']]
        c['purchases_recorded'] = dict(games=len(cn), median=q(cn, .5), mean=(sum(cn) / len(cn)) if cn else None, max=max(cn) if cn else None,
                                       well_covered_games=len(well), well_covered_median=q(well, .5))
        # examples
        ex = {}
        for lab in ('floor gold', 'monster drop', 'vault', 'dug out', 'loot of a floor chest or box', 'sale: gems', 'sale: other items', 'take-out of own container'):
            cand = [(e, g) for g in gs for e in g['events'] if e['label'] == lab and e['amt'] >= 20]
            if cand:
                med = q([e['amt'] for e, g in cand], .5)
                e, g = min(cand, key=lambda eg: abs(eg[0]['amt'] - med))
                ex[lab] = dict(game=g['key'], role=g['role'], t=e['t'], d=e['d'], amt=e['amt'], text=e['x'], mon=e.get('mon'), mines=e.get('mines'))
        c['examples'] = ex
        c['ledger_per_game'] = [dict(game=g['key'], role=g['role'], t=g['purchase']['t'], xl=g['purchase']['xl'], d=g['purchase']['d'], offer=g['purchase']['offer'],
                                     gold_on_hand=g['purchase']['g'], total_gain=sum(l.values()), minetown=g['minetown_trek'], sources={k: v for k, v in l.items() if v}) for g, l, b, i in led]
    json.dump(out, open(OUTJ, 'w'), indent=1)
    write_md(out, OUTM, G, rows)


def pct_ci(d):
    return '%s (%s to %s)' % (pc(d['share']), pc(d['lo']), pc(d['hi']))


def write_md(out, path, G, rows):
    M = ['# Where the gold comes from before the first protection purchase', '']
    st = out['strong']
    M += ['Per-game gold ledger from turn 1 to the offer prompt of the first protection purchase (priest.c: "Thou hast been rewarded for thy devotion"), for games recorded unbroken from the start. `tools/protgold_scan.py` (minisforum) and `tools/protgold_analyze.py`. Cohort: games of 1,000+ turns, capped accounts left out, strong = ascenders + near-ascenders; ordinary = the ordinary recordings. Curses re-display is de-duplicated as in `tools/ordering_scan.py`. Gold gained is the rise of the status-line gold between two stable readings, shared among the pickup, sale and kill messages in the window (`tools/gold_ledger.py` rules); falls are labelled with the same rules.', '']
    M += ['## Games', '']
    M += ['| | Ascenders | Near-ascenders | Strong | Ordinary |', '|---|---|---|---|---|']
    def row(label, key):
        return '| %s | %s |' % (label, ' | '.join(str(out[c].get(key, 0)) if c in out else '0' for c in ('ascended', 'near', 'strong', 'ordinary')))
    M += [row('first purchase inside the unbroken recording from the start', 'n_games_first_purchase_in_unbroken_recording'),
          row('credit-loop games left out of the ledger', 'n_credit_loop_games_left_out'), row('games in the ledger', 'n_games'), row('accounts', 'n_accounts'), '']
    M += ['The recording is partial for most games, so only players who bought while the recording ran unbroken from the start are here: early buyers, and every running total below is a total of what was seen. Later buyers (the Kaplan-Meier median first purchase is turn 17,600, data/protbuy-summary.md) are mostly missing, so the ledger describes the first purchases that come early. Credit-loop games (shop credit trick, data/credclone-summary.md) are left out because the status line moves with credit they hold in the shop.', '']
    for cname, title in (('strong', 'Strong players (ascenders and near-ascenders)'), ('ascended', 'Ascenders'), ('near', 'Near-ascenders'), ('ordinary', 'Ordinary players')):
        c = out.get(cname)
        if not c or not c.get('n_games'): continue
        M += ['## %s: %d games, %d accounts' % (title, c['n_games'], c['n_accounts']), '']
        M += ['- first purchase: turn %s, Dlvl %s, XL %s; offer %s; price shown by the prompt %s; gold on the status line at the prompt %s; stash gold known at the prompt %s' % (
            fq(c['turn']), fq(c['dlvl']), fq(c['xl']), fq(c['offer']), fq(c['price_s2']), fq(c['gold_on_hand_at_prompt']), fq(c['stash_known_at_prompt'])),
              '- total gold gained before the purchase (starting gold + every source, stash moves netted out): median %s' % fq(c['gain_total']),
              '- ledger check: opening + gains - spending (not counting stash moves) is within 20%% of the gold on hand plus stash at the prompt in %d of %d games' % (c['ledger_vs_wealth']['within_20pct'], c['ledger_vs_wealth']['n']),
              '- unobserved turns inside the pre-purchase recording (gold-status gaps over 300 turns): %s' % fq(c['unobserved_turns_before_purchase']),
              '- stash (a bag, sack or box) filled before the purchase in %d games; stash gold known at the prompt in %d' % (c['stash_games']['any_put'], c['stash_games']['with_stash_gold_at_prompt']),
              '- games where a vault heist was detected before the purchase: %d of %d' % (c['games_with_vault'], c['n_games']), '']
        M += ['### Where the gold comes from: grouped (pooled share, 90% interval from account resampling; per-game median; games where the group gave 10% or more; games where it was the largest)', '']
        M += ['| Source | Pooled share (90% interval) | Per-game median | Games with 10% or more | Largest source in |', '|---|---|---|---|---|']
        rank = sorted(c['grouped_share'].items(), key=lambda kv: -kv[1])
        for k, v in rank:
            pg = c['per_game_grouped'][k]; gc = c['grouped_ci'][k]
            M += ['| %s | %s (%s to %s) | %s | %d of %d | %d |' % (k, pc(v), pc(gc['lo']), pc(gc['hi']), pc(pg['median_share']), pg['games_ge_10pct'], c['n_games'], pg['games_largest'])]
        if c['no_vault_games']:
            M += ['', 'Games with no vault gold (%d of %d): %s.' % (c['no_vault_games'], c['n_games'], ', '.join('%s %s (%s to %s)' % (k, pc(v['share']), pc(v['lo']), pc(v['hi'])) for k, v in sorted(c['no_vault_grouped'].items(), key=lambda kv: -kv[1]['share']) if k != 'vault'))]
        M += ['', '### By place', '', '| Place | Pooled share (90% interval) |', '|---|---|']
        for k, v in sorted(c['place_share'].items(), key=lambda kv: -kv[1]['share']):
            M += ['| %s | %s |' % (k, pct_ci(v))]
        sp = c['spending_before_purchase']; tsp = sum(sp.values())
        M += ['', 'Spending before the purchase (status-line falls other than moves into a stash), all games: %s; total %s against %s gained. Gold moved into and out of the hero\'s own stash, own dropped gold picked up again and gold recovered from a thief are not counted as gains: %s.' % (
            ', '.join('%s %s' % (k, f0(v)) for k, v in sorted(sp.items(), key=lambda kv: -kv[1])), f0(tsp), f0(sum(c['pooled_gold'].values())),
            ', '.join('%s %s' % (k, f0(v)) for k, v in sorted(c['internal_moves'].items(), key=lambda kv: -kv[1])))]
        M += ['', '### Fine-grained sources', '', '| Source | Pooled share (90% interval) | Gold, all games | Games with any | Games with 10% or more | Per-game median |', '|---|---|---|---|---|---|']
        for s in sorted(SRC_ORDER, key=lambda s: -c['pooled_share'][s]['share']):
            if c['pooled_gold'][s] == 0: continue
            pg = c['per_game'][s]
            M += ['| %s | %s | %s | %d | %d | %s |' % (s, pct_ci(c['pooled_share'][s]), f0(c['pooled_gold'][s]), pg['games_any'], pg['games_ge_10pct'], pc(pg['median_share']))]
        M += ['']
        M += ['### Gold at milestones (status-line gold; with the stash balance the ledger saw in brackets)', '', '| Milestone | n | carried gold, median (quartiles) | carried + known stash |', '|---|---|---|---|']
        for k in ('Dlvl 2 arrival', 'Mines entry', 'Minetown arrival', 'first purchase prompt'):
            if k in c['milestones_carried']:
                a = c['milestones_carried'][k]; b = c['milestones_wealth'][k]
                M += ['| %s | %d | %s | %s |' % (k, a['n'], fq(a), fq(b))]
        M += ['']
        fv = c['first_visit']
        if fv['n']:
            M += ['### First Minetown visit versus the purchase (%d games where the purchase level is Minetown and the first arrival is known)' % fv['n'], '']
            M += ['- price used: the prompt\'s own S2 at the purchase scaled by the peak XL at each earlier moment (the suggested amount is the peak level times a per-game 150 to 250 per unit, doubled; protection needs an offer of S2 up to 1.5 times S2)',
                  '- bought on the first visit (before leaving the Minetown level): %d of %d' % (fv['bought_on_first_visit'], fv['n']),
                  '- carried + stash gold covered the price already on arrival: %d of %d; at some moment of the first visit: %d of %d' % (fv['had_price_on_arrival'], fv['n'], fv['had_price_at_some_point_first_visit'], fv['n']),
                  '- first visit enough gold but bought on a later visit: %d; first visit short of gold, bought later: %d' % (fv['first_visit_enough_but_bought_later'], fv['first_visit_short_bought_later']),
                  '- gold over price on arrival (ratio): %s; XL on arrival %s; XL at purchase %s; turns from arrival to the offer %s' % (
                      ('%.2f (%.2f to %.2f)' % (fv['ratio_on_arrival']['med'], fv['ratio_on_arrival']['q1'], fv['ratio_on_arrival']['q3'])) if fv['ratio_on_arrival'].get('n') else 'none',
                      fq(fv['xl_arrival']), fq(fv['xl_purchase']), fq(fv['wait_turns_arrival_to_prompt'])), '']
        rd = c['readiness']
        M += ['### When the gold first covered the price (the start of the unbroken stretch ending at the prompt)', '',
              '- XL when it did: %s; XL at the purchase: %s; turns between them: %s; price per XL (S2 over peak XL): %s' % (fq(rd['xl_when_gold_reached_price']), fq(rd['xl_at_purchase']), fq(rd['turns_ready_before_prompt']), fq(rd['price_per_xl'])), '']
        pr = c['purchases_recorded']
        M += ['- purchases recorded per buyer (partial recordings, a lower bound): %d games, median %s, mean %.1f, max %d; games recorded for 80%% or more of their turns (%d): median %s' % (pr['games'], pr['median'], pr['mean'], pr['max'], pr['well_covered_games'], pr['well_covered_median']), '']
        if c['monster_drop_by_monster']:
            M += ['### Monster drops by the monster killed (gold, pickups)', '', '; '.join('%s %s (%d)' % (m, f0(g_), n) for m, g_, n in c['monster_drop_by_monster']), '']
        M += ['### Per game (gold gained by source before the first purchase; shares of the game total)', '', '| Game | Role | Turn | XL | Dlvl | Offer | Gold on hand | Gained | Minetown | Largest sources |', '|---|---|---|---|---|---|---|---|---|---|']
        for r in c['ledger_per_game']:
            tot = r['total_gain'] or 1
            top = sorted(r['sources'].items(), key=lambda kv: -kv[1])[:3]
            M += ['| %s | %s | %d | %s | %s | %s | %s | %s | %s | %s |' % (r['game'].replace('|', ' '), r['role'], r['t'], r['xl'], r['d'], f0(r['offer']), f0(r['gold_on_hand'] or 0), f0(r['total_gain']), 'yes' if r['minetown'] else 'no',
                                                                     ', '.join('%s %s' % (k.replace('floor gold', 'floor').replace('monster drops', 'drops').replace('taken from a stash whose filling was not seen', 'stash'), pc(v / tot)) for k, v in top))]
        M += ['']
        M += ['### Verbatim examples (the message the gold rise was matched to; the median-sized case of each source)', '']
        for lab, e in c['examples'].items():
            M += ['- %s: %s, turn %d, Dlvl %s, +%s%s: `%s`' % (lab, e['game'].replace('|', ' '), e['t'], e['d'], f0(e['amt']), (' (killed: %s)' % e['mon']) if e.get('mon') else (', Mines' if e.get('mines') else ''), e['text'])]
        M += ['']
    M += ['## What the data cannot show', '',
          '- Recordings are partial. Only games recorded unbroken from the start up to the first purchase are here, so late first purchases are missing and the ledger describes early buyers. The shares are shares of gold seen, with the remainder shown as "cause not found" (a rise of the status line with no pickup, sale or kill message in the window) and "taken from a stash whose filling was not seen".',
          '- Stable-reading rule: a status value must persist over three readings, so a pickup immediately spent or lost is dropped, and two pickups within one window share one set of messages. Monster drops are pickups within 3 turns of a kill message, so a pet kill or a pickup next to a corpse can be miscounted either way. Vaults are the heist detector (three or more pickups of 51+ gold within 15 turns on one level in one 2x2 block), a lower bound.',
          '- Gold inside bags is invisible to the status line. The stash balance is the sum of puts and take-outs the ledger saw; contents screens were not read. A hero who put gold into a bag in an unrecorded stretch shows up as "taken from a stash whose filling was not seen".',
          '- Mines gold is the gold gained between the last descent from the branch level to the Minetown level and the purchase, plus (for games with a dumplog) the first Mines visit; Mines levels 3 and 4 share Dlvl numbers with main levels, so the split uses turns, not level numbers. For ordinary games, which have no dumplog, the branch level is inferred from the Minetown level (3 or 4 below the branch), so their Mines split is approximate.',
          '- The price comparison uses carried gold plus the stash the ledger saw. A hero who had enough gold but had not entered the temple, or who spent the gold on the way, is not distinguished from one who was short.', '']
    open(path, 'w').write('\n'.join(M) + '\n')


main()
