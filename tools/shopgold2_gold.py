#!/usr/bin/env python3
"""Loop-free copy of gold_audit_analyze.py (shopgold2): rises that fall inside a trick window and are sales or credit become
category trick; SG2_NOTRICK=1 reproduces the original run.  Patched parts are marked SG2.

Gold audit, step 2: re-label the gold ledger with pickup-level evidence.

usage: gold_audit_analyze.py AUDITDIR LEDGERDIR OUTJSON

AUDITDIR  per-game files from gold_audit_extract.py
LEDGERDIR per-game files from gold_ledger.py (needed for priest contacts and piece boundaries)

What it does
  1. filters the pickup messages (screen listings of the purse are not pickups), merges screen redraws,
     and flags container take-outs with more context than the ledger used (menu fragments 'Do'/'Tak', the
     apply-bag prompt, '#loot', 'trouble removing')
  2. finds vault visits: a 2x2 floor block with the wall ring intact or with one opening (the dug wall),
     or 3 or more pickups on one level within 15 turns whose hero positions all lie in one 2x2 block
  3. matches pickups to the hero's own earlier drops on the same level (and to thefts for kill drops)
  4. maps pickups onto the ledger's carried-gold rises and re-labels each rise
  5. tallies the source mix with account-resampled intervals and traces protection payments back
"""
import collections, glob, json, os, random, re, statistics, sys

AUD, LED, OUT = (sys.argv[1:4] + ["", "", ""])[:3] if len(sys.argv) >= 4 else (os.path.expanduser("~/nao/events/gold/audit/games"), os.path.expanduser("~/nao/events/gold/games"), "/tmp/gaud_out")
random.seed(11)
# SG2: trick windows
WIN = {} if os.environ.get('SG2_NOTRICK') else {k: v['windows'] for k, v in json.load(open(os.environ.get('SG2_WIN', '/tmp/shopgold2-windows.json'))).items()}

def relabel_trick(g, rr):
    ws = WIN.get('%s|%s' % (g['name'], g['start']))
    if not ws: return rr
    out = []
    for s, parts in rr:
        hit = [w for w in ws if str(s['loc']) == str(w[3]) and w[1] <= s['t'] <= w[2]]
        if hit:
            tc = 'trick' if any(w[4] == 'clone' for w in hit) else 'trick_resale'
            parts = [(tc, a) if c in ('sale', 'credit', 'unexplained_plain', 'unexplained_menu') else (c, a) for c, a in parts]
        out.append((s, parts))
    return out


R_PICK = re.compile(r'\$ - (\d+) gold pieces?(?: \((\d+) in total\))?\.')
TROUBLE = re.compile(r'^(?:.{0,3})?(?:You have (?:a little |much |extreme )?trouble (lifting|removing) )$')
KILLNAME = re.compile(r'You (?:kill|destroy) (?:the |an? )?([\w\' -]+?)[!.]|(?:The |An? )([\w\' -]+?) (?:is killed|dies|is destroyed)[!.]')
SOLD1 = re.compile(r'(?:You sold|you sold) (.+?) for (\d+) gold pieces?')
SOLD2 = re.compile(r'you sold it for (\d+) gold pieces?')
FLOOR_CONT = ('chest', 'large box', 'box', 'ice box')
ROOMKINDS = ('room_zoo', 'room_court', 'room_leprehall', 'room_morgue', 'room_beehive', 'room_cocknest',
             'room_barracks', 'room_anthole', 'room_swamp')


def tk_ctx(ctx):
    """Do-what-with then Take-out menu fragments, no 'You see here .. gold' after the menu"""
    idx = None
    for i, s in enumerate(ctx):
        st = s.strip()
        if st == 'T' or s.startswith('Tak') or 'Take o' in s or 'ut what' in s or 'Take out' in s or 'Take what out' in s:
            idx = i
    if idx is None: return False
    if not any(s.strip() == 'D' or s.startswith('Do w') or 'Do what' in s for s in ctx[:idx + 1]): return False
    return not any('You see here' in s and 'gold' in s for s in ctx[idx + 1:])


def apply_ctx(ctx):
    """apply-bag prompt or #loot with no floor-pile line after it"""
    idx = None
    for i, s in enumerate(ctx):
        if 'use or apply' in s or '# loot' in s or '#loot' in s or 'loot it' in s or 'You succeed in unlocking' in s or 'Unlock it with' in s:
            idx = i
    if idx is None: return False
    return not any(('You see here' in s and 'gold' in s) or 'Pick up what' in s or 'There are several' in s for s in ctx[idx + 1:])


def load_games():
    G = []
    for f in sorted(glob.glob(os.path.join(AUD, '*.json'))):
        g = json.load(open(f)); G.append(g)
        P = []; last = {}
        for p in g['pickups']:
            x = p['ctx'][-1] if p['ctx'] else ''
            m = R_PICK.search(x)
            if not m: continue
            pre = x[:m.start()]
            tr = TROUBLE.match(pre)
            # a pickup message may follow other messages on the line ('You swap places with X.  $ - 9 gold pieces.');
            # a purse line inside an inventory or menu listing sits after a long run of blanks or a menu border
            if not tr and (re.search(r'\s{3,}', pre) or re.search(r'[\u2500-\u257f]', pre[1:])):
                continue
            key = (p['amt'], p['tot'], p['loc'])
            if key in last and abs(p['t'] - last[key]) <= 2: continue
            last[key] = p['t']
            p['takeout3'] = bool(p['takeout'] or (tr and tr.group(1) == 'removing') or tk_ctx(p['ctx']) or apply_ctx(p['ctx']))
            nm = None
            for s in p['ctx'][::-1]:
                mk = KILLNAME.search(s)
                if mk: nm = (mk.group(1) or mk.group(2)).strip(); break
            p['mon'] = nm
            p['ludios'] = p['loc'] == 'Fort Ludios'
            P.append(p)
        g['pk'] = P
        # room entry tags
        g['rooms'] = [s for s in g['signals'] if s['kind'] in ROOMKINDS]
    return G


def clusters(g):
    P = sorted((p for p in g['pk'] if not p['takeout3']), key=lambda p: p['t'])
    out = []; cur = []
    for p in P:
        if cur and (p['loc'] != cur[-1]['loc'] or p['t'] - cur[-1]['t'] > 15): out.append(cur); cur = []
        cur.append(p)
    if cur: out.append(cur)
    return out


def box2(cl):
    pos = {tuple(p['hero']) for p in cl if p['hero']}
    if len(pos) < 3: return False
    xs = [a for a, b in pos]; ys = [b for a, b in pos]
    return max(xs) - min(xs) <= 1 and max(ys) - min(ys) <= 1


def vault_visits(g):
    """list of visits: dict(pickups, how) for 2x2-box clusters (all piles >= 51) and for geometry hits"""
    vis = []
    for cl in clusters(g):
        gm0 = [p for p in cl if p['geom0'] is not None]
        gm1 = [p for p in cl if p['geom1'] is not None]
        b = box2(cl) and all(p['amt'] >= 51 for p in cl)
        if b or len(gm1) >= 2:
            members = cl if b else gm1
            vis.append({'pk': members, 'strict': len(gm0) >= 2, 'geom': len(gm1) >= 2, 'box': b,
                        't0': members[0]['t'], 't1': members[-1]['t'], 'loc': members[0]['loc'], 'd': members[0]['d']})
    return vis


def regain_match(g):
    """(regained from own drops, regained after a theft) per non-takeout pickup; level key = status location"""
    ev = []
    for p in g['pk']:
        if not p['takeout3']: ev.append((p['t'], 1, 'pick', p))
    for d in g['drops']: ev.append((d['t'], 0, 'drop', d))
    for th in g['thefts']: ev.append((th['t'], 0, 'theft', th))
    ev.sort(key=lambda e: (e[0], e[1]))
    pool = collections.defaultdict(list); tpool = []; res = {}
    for t, _, k, e in ev:
        if k == 'drop': pool[e['loc']].append([e['amt'], t])
        elif k == 'theft': tpool.append([e['amt'], t])
        else:
            rem = e['amt']; rd = rt = 0
            for ent in pool[e['loc']]:
                if rem <= 0: break
                tk = min(rem, ent[0]); ent[0] -= tk; rem -= tk; rd += tk
            if rem > 0 and e['kill']:
                for ent in tpool:
                    if rem <= 0: break
                    tk = min(rem, ent[0]); ent[0] -= tk; rem -= tk; rt += tk
            res[id(e)] = (rd, rt)
    return res


def sold_sum(msgs):
    seen = set(); tot = 0
    for s in msgs:
        for m in SOLD1.finditer(s):
            k = (m.group(1)[:30], m.group(2))
            if k not in seen: seen.add(k); tot += int(m.group(2))
        for m in SOLD2.finditer(s):
            k = ('it', m.group(1))
            if k not in seen: seen.add(k); tot += int(m.group(1))
    return tot


def menuish(msgs):
    txt = ' '.join(msgs)
    return bool(re.search(r'Do wha|Take o|Take out|ut what|#loot|Contents of|use or apply|Message History|Pick up what|Things th|Do what', txt)) \
        or sum(1 for s in msgs if s.strip().startswith('\u2502') or re.search(r'\s{12,}\S', s)) >= max(2, len(msgs) // 2)


def room_tag(g, p):
    for s in reversed(g['rooms']):
        if s['t'] <= p['t'] and p['t'] - s['t'] <= 200 and s['loc'] == p['loc']:
            return s['kind']
    return None


def pickup_class(g, p, vid, reg):
    a = p['amt']
    if p['takeout3']: return 'takeout'
    if id(p) in vid: return 'vault'
    rd, rt = reg.get(id(p), (0, 0))
    if rd >= 0.5 * a: return 'regained_drop'
    if rt >= 0.5 * a: return 'regained_theft'
    if p['ludios']: return 'ludios'
    if p['kill']: return 'monster_drop'
    rt_ = room_tag(g, p)
    if rt_: return rt_
    if a >= 1000: return 'floor_pile_1000plus'
    return 'floor_new'


def reclassify(g, vid, reg):
    """each ledger rise -> list of (category, amount)"""
    P = sorted(g['pk'], key=lambda p: p['t'])
    steps = sorted(g['steps'], key=lambda s: s['t'])
    assigned = {}
    for p in P:
        best = None
        for s in steps:
            if s['loc'] != p['loc']: continue
            dt = s['t'] - p['t']
            if -1 <= dt <= 6 and (best is None or dt < best[0]): best = (dt, id(s))
        if best: assigned.setdefault(best[1], []).append(p)
    out = []
    for s in steps:
        amt = s['amt']; lab = s['label']
        if lab.startswith('sale'): out.append((s, [('sale', amt)])); continue
        if lab in ('credit/refund', 'priest ale'): out.append((s, [('credit', amt)])); continue
        pk = assigned.get(id(s), [])
        pk_sum = sum(p['amt'] for p in pk)
        parts = []
        if pk and pk_sum > 0:
            scale = min(1.0, amt / pk_sum); used = 0
            for p in pk:
                a = p['amt'] * scale; c = pickup_class(g, p, vid, reg)
                if c in ('regained_drop', 'regained_theft'):
                    rd, rt = reg.get(id(p), (0, 0))
                    f = (rd + rt) / p['amt']
                    parts.append((c, a * f))
                    rest = a * (1 - f)
                    if rest > 0.5: parts.append(('floor_new' if not p['kill'] else 'monster_drop', rest))
                else:
                    parts.append((c, a))
                used += a
            if amt - used > 0.5: parts.append(('unattributed', amt - used))
        else:
            ss = sold_sum(s['msgs'])
            if ss >= 0.4 * amt: parts.append(('sale', amt))
            elif lab == 'take-out of container': parts.append(('takeout', amt))
            elif menuish(s['msgs']): parts.append(('unexplained_menu', amt))
            else: parts.append(('unexplained_plain', amt))
        out.append((s, parts))
    return out


def boot(accts, cats, base, n=1000):
    """share of each category in the sum of `base` categories, resampling accounts"""
    names = list(accts); out = {}
    tot = {c: sum(accts[a].get(c, 0) for a in names) for c in cats}
    T = sum(tot[c] for c in base) or 1
    pt = {c: tot[c] / T for c in cats}
    draws = {c: [] for c in cats}
    for _ in range(n):
        smp = random.choices(names, k=len(names))
        sm = {c: sum(accts[a].get(c, 0) for a in smp) for c in cats}
        TT = sum(sm[c] for c in base) or 1
        for c in cats: draws[c].append(sm[c] / TT)
    for c in cats:
        d = sorted(draws[c]); out[c] = (pt[c], d[int(0.05 * n)], d[int(0.95 * n)])
    return out


def main():
    G = load_games()
    led = {}
    for f in glob.glob(os.path.join(LED, '*.json')):
        d = json.load(open(f)); led[(d['name'], str(d['start']))] = d
    R = {'meta': {'games': len(G)}}
    cat_by_game = {}
    vaultinfo = {k: {'visits': 0, 'games': set(), 'gold': 0, 'strict': 0, 'strict_gold': 0, 'geomonly_gold': 0,
                      'with_guard': 0, 'with_opening': 0, 'by_depth': collections.Counter()} for k in ('ascended', 'near')}
    bigclass = {k: collections.defaultdict(lambda: collections.Counter()) for k in ('ascended', 'near')}
    bigcount = {k: collections.defaultdict(lambda: collections.Counter()) for k in ('ascended', 'near')}
    examples = collections.defaultdict(list)
    mon_gold = collections.defaultdict(collections.Counter)
    room_gold = collections.defaultdict(collections.Counter)
    dropstat = {k: collections.Counter() for k in ('ascended', 'near')}
    dropsizes = {k: [] for k in ('ascended', 'near')}
    ledger_floor_with_vault = {k: [0, 0] for k in ('ascended', 'near')}
    all_steps = {}
    for g in G:
        kind = g['kind']
        vv = vault_visits(g); vid = set()
        for v in vv:
            for p in v['pk']: vid.add(id(p))
        reg = regain_match(g)
        # vault accounting
        for v in vv:
            vi = vaultinfo[kind]; vi['visits'] += 1; vi['games'].add(g['name'])
            gold = sum(p['amt'] for p in v['pk']); vi['gold'] += gold
            if v['strict']: vi['strict'] += 1; vi['strict_gold'] += gold
            if not v['strict'] and not v['geom']: vi['geomonly_gold'] += gold
            vi['by_depth'][('1-9' if (v['d'] or 0) < 10 else '10-19' if v['d'] < 20 else '20+')] += 1
            sig = [s for s in g['signals'] if s['loc'] == v['loc'] and v['t0'] - 400 <= s['t'] <= v['t1'] + 400]
            if any(s['kind'] in ('hello', 'guard_enters') for s in sig): vi['with_guard'] += 1
            if any(s['kind'] == 'opening' for s in sig): vi['with_opening'] += 1
        # big pickups by class
        for p in g['pk']:
            c = pickup_class(g, p, vid, reg); a = p['amt']
            b = '<100' if a < 100 else '100-499' if a < 500 else '500-999' if a < 1000 else '1000-4999' if a < 5000 else '5000+'
            bigclass[kind][b][c] += a; bigcount[kind][b][c] += 1
            if c == 'monster_drop': mon_gold[kind][p['mon'] or '?'] += a
            if c.startswith('room_'): room_gold[kind][c] += a
            if a >= 1000 and len(examples[(kind, c)]) < 60 and c not in ('takeout',):
                examples[(kind, c)].append({'game': g['name'], 't': p['t'], 'loc': p['loc'], 'amt': a, 'xl': p['xl'],
                                            'ctx': [s[:70] for s in p['ctx'][-3:]]})
            if a >= 1000 and c == 'takeout' and len(examples[(kind, 'takeout')]) < 60:
                examples[(kind, 'takeout')].append({'game': g['name'], 't': p['t'], 'loc': p['loc'], 'amt': a, 'xl': p['xl'],
                                                    'ctx': [s[:70] for s in p['ctx'][-3:]]})
        # drops
        ds = dropstat[kind]
        if g['drops']: ds['games_with_drops'] += 1
        pool_for = {}
        for d in g['drops']:
            ds['drops'] += 1; ds['drop_gold'] += d['amt']; dropsizes[kind].append(d['amt'])
            if d['shop']: ds['shop'] += 1
            elif d['lep_adj']: ds['leprechaun_adjacent'] += 1
            elif d['nymph_adj']: ds['nymph_adjacent'] += 1
            elif d['altar']: ds['altar'] += 1
            elif d['pet_adj']: ds['pet_adjacent'] += 1
            else: ds['no_clue'] += 1
            if d['amt'] >= 1000: ds['drops_1000plus'] += 1
        # drop re-pickup
        picked = sum(reg.get(id(p), (0, 0))[0] for p in g['pk'] if not p['takeout3'])
        ds['drop_gold_repicked'] += picked
        # rises
        rr = relabel_trick(g, reclassify(g, vid, reg))  # SG2
        cat = collections.Counter()
        for s, parts in rr:
            for c, a in parts: cat[c] += a
            if s['label'] == 'floor gold' and any(c == 'vault' for c, a in parts):
                ledger_floor_with_vault[kind][0] += sum(a for c, a in parts if c == 'vault'); ledger_floor_with_vault[kind][1] += s['amt']
        cat_by_game[(g['name'], g['start'])] = (kind, dict(cat), rr)
    # vault summary
    VS = {}
    for k, vi in vaultinfo.items():
        VS[k] = {'visits': vi['visits'], 'games_with_visit': len(vi['games']), 'gold': vi['gold'], 'strict_2x2_visits': vi['strict'],
                 'strict_gold': vi['strict_gold'], 'visits_with_guard_message': vi['with_guard'],
                 'visits_with_opening_message': vi['with_opening'], 'by_depth': dict(vi['by_depth'])}
    R['vault'] = VS
    R['ledger_floor_gold_holding_vault'] = {k: {'vault_gold_inside_floor_rises': round(v[0]), 'those_rises_total': round(v[1])} for k, v in ledger_floor_with_vault.items()}
    # big pickup table
    BT = {}
    for k in bigclass:
        BT[k] = {}
        for b in ('<100', '100-499', '500-999', '1000-4999', '5000+'):
            tot = sum(bigclass[k][b].values())
            BT[k][b] = {'pickups': sum(bigcount[k][b].values()), 'gold': tot,
                        'share_by_class': {c: round(v / tot, 3) for c, v in bigclass[k][b].most_common()} if tot else {}}
    R['pickup_sizes'] = BT
    R['monster_drop_gold_by_monster'] = {k: mon_gold[k].most_common(15) for k in mon_gold}
    R['special_room_gold'] = {k: dict(room_gold[k]) for k in room_gold}
    R['drops'] = {k: dict(v, median_size=(statistics.median(dropsizes[k]) if dropsizes[k] else None)) for k, v in dropstat.items()}
    R['examples'] = {f'{k[0]}|{k[1]}': v[:10] for k, v in examples.items()}
    # source mix with account resampling
    mixcats = ['floor_new', 'floor_pile_1000plus', 'monster_drop', 'vault', 'ludios', 'special_room', 'sale', 'credit',
               'unexplained_menu', 'unexplained_plain', 'unattributed', 'trick', 'trick_resale']  # SG2: trick
    MIX = {}
    for k in ('ascended', 'near'):
        accts = collections.defaultdict(collections.Counter)
        allc = collections.Counter()
        for (nm, st), (kind, cat, rr) in cat_by_game.items():
            if kind != k: continue
            for c, a in cat.items():
                cc = 'special_room' if c.startswith('room_') else c
                accts[nm][cc] += a; allc[cc] += a
        base = [c for c in mixcats]
        explained = ['floor_new', 'floor_pile_1000plus', 'monster_drop', 'vault', 'ludios', 'special_room', 'sale', 'credit']
        tot_rises = sum(allc.values())
        MIX[k] = {'games': len({nm for (nm, st), v in cat_by_game.items() if v[0] == k}), 'accounts': len(accts),
                  'all_rises_gold': round(tot_rises),
                  'takeout_gold': round(allc['takeout']), 'regained_gold': round(allc['regained_drop'] + allc['regained_theft']),
                  'regained_drop': round(allc['regained_drop']), 'regained_theft': round(allc['regained_theft']),
                  'share_of_new_income_incl_unexplained': {c: tuple(round(x, 3) for x in v) for c, v in
                                                           boot(accts, mixcats, base).items()},
                  'share_of_new_income_excluding_trick': {c: tuple(round(x, 3) for x in v) for c, v in boot(accts, [c for c in mixcats if not c.startswith('trick')], [c for c in mixcats if not c.startswith('trick')]).items()},
                  'share_of_explained_income': {c: tuple(round(x, 3) for x in v) for c, v in
                                                boot(accts, explained, explained).items()},
                  'gold': {c: round(allc[c]) for c in mixcats}}
    R['mix'] = MIX
    # unexplained sample
    un = [(g['kind'], g['name'], s) for g in G for s in g['steps']
          if s['label'] == 'unlabelled rise']
    R['ledger_unlabelled_before'] = {'steps': len(un), 'gold': sum(s['amt'] for _, _, s in un)}
    json.dump(R, open(OUT, 'w'), indent=1, default=str)
    # protection traceback
    PT = {}
    for k in ('ascended', 'near'):
        rows = []
        for (nm, st), (kind, cat, rr) in cat_by_game.items():
            if kind != k: continue
            L = led.get((nm, str(st)))
            if not L: continue
            starts = [pc['first_T'] for pc in L['pieces']]
            for pr in L.get('priest', []):
                prot = pr.get('tier') == 'protection' or (pr.get('tier') is None and pr.get('tier_inferred') == 'protection?')
                if not prot or not pr.get('offer'): continue
                t = pr['t']
                # cumulative new income before the purchase in the observed pieces (regained and take-outs excluded)
                inc = collections.Counter()
                for s, parts in rr:
                    if s['t'] <= t:
                        for c, a in parts:
                            if c in ('takeout', 'regained_drop', 'regained_theft'): continue
                            inc['special_room' if c.startswith('room_') else c] += a
                tot = sum(inc.values())
                from_start = any(pc['first_T'] <= 100 and pc['last_T'] >= t for pc in L['pieces'])
                rows.append({'game': nm, 'kind': k, 't': t, 'offer': pr['offer'], 'xl': pr.get('xl'), 'd': pr.get('d'),
                             'confirmed': pr.get('tier') == 'protection', 'income_before': tot, 'inc': dict(inc),
                             'from_start': from_start})
        PT[k] = rows
    R['protection'] = {}
    for k, rows in PT.items():
        def summarize(rs):
            accts = collections.defaultdict(collections.Counter)
            for r in rs:
                for c, a in r['inc'].items():
                    accts[r['game']][c] += a * (r['offer'] / max(r['income_before'], 1))   # weight so each purchase contributes its price
            cats = ['floor_new', 'floor_pile_1000plus', 'monster_drop', 'vault', 'ludios', 'special_room', 'sale', 'credit',
                    'unexplained_menu', 'unexplained_plain', 'unattributed', 'trick', 'trick_resale']
            if not accts: return None
            b = boot(accts, cats, cats, 500)
            bx = boot(accts, [c for c in cats if not c.startswith('trick')], [c for c in cats if not c.startswith('trick')], 500)  # SG2
            return {'purchases': len(rs), 'games': len({r['game'] for r in rs}), 'median_offer': statistics.median(r['offer'] for r in rs),
                    'median_income_observed_before': statistics.median(r['income_before'] for r in rs),
                    'share': {c: tuple(round(x, 3) for x in v) for c, v in b.items()},
                    'share_excluding_trick': {c: tuple(round(x, 3) for x in v) for c, v in bx.items()},
                    'trick_gold_in_price': round(sum((r['inc'].get('trick', 0) + r['inc'].get('trick_resale', 0)) / max(r['income_before'], 1) * r['offer'] for r in rs)),
                    'offers_total': round(sum(r['offer'] for r in rs))}
        enough = [r for r in rows if r['income_before'] >= 0.5 * r['offer']]
        R['protection'][k] = {'all': summarize(rows), 'income_seen_at_least_half_price': summarize(enough),
                              'from_game_start': summarize([r for r in rows if r['from_start']]),
                              'confirmed_only': summarize([r for r in rows if r['confirmed']]),
                              'purchases_listed': len(rows)}
    json.dump(R, open(OUT, 'w'), indent=1, default=str)
    json.dump(PT, open(OUT.replace('.json', '-protection-rows.json'), 'w'))
    print('done')


main()
