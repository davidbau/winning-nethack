#!/usr/bin/env python3
"""Old against new (rawN) for every headline number of brief chapters 03, 04, 05, 11 and 13 that comes from the shops, gold, pet theft,
credit trick, vault, fountain and sink, armor-purchase, armor-ledger and camps analyses.
usage: v2_shops_compare.py  ->  data/v2/shops-compare.md and data/v2/shops-compare.json
Old values are read from data/*.json (the published runs), new values from data/v2/*.json (same scripts on rawN).  A row is flagged
'>10%' when the relative change exceeds 10%, 'SIGN' when an ascender-versus-near comparison changes sign (pair rows)."""
import collections, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', 'data'); V = os.path.join(D, 'v2')
ROWS = []; PAIRS = []; MISSING = []


def J(name, new=False):
    p = os.path.join(V if new else D, name)
    return json.load(open(p)) if os.path.exists(p) else None


def T(name, new=False):
    p = os.path.join(V if new else D, name)
    return open(p).read() if os.path.exists(p) else None


def get(d, path, default=None):
    for k in path.split('/'):
        if d is None: return default
        if isinstance(d, list):
            try: d = d[int(k)]
            except (ValueError, IndexError): return default
        elif k in d: d = d[k]
        else: return default
    return d


def add(ch, label, grp, old, new, n_old='', n_new='', unit=''):
    if old is None or new is None:
        MISSING.append((ch, label, grp)); return
    rel = None
    if isinstance(old, (int, float)) and isinstance(new, (int, float)) and old != 0:
        rel = (new - old) / abs(old)
    flag = ''
    if rel is not None and abs(rel) > 0.10: flag = '>10%'
    elif rel is None and old != new: flag = 'changed'
    elif old == 0 and new != 0: flag = '>10%'
    ROWS.append(dict(ch=ch, label=label, grp=grp, old=old, new=new, rel=rel, n_old=n_old, n_new=n_new, flag=flag, unit=unit))


def pair(ch, label, oa, on, na, nn, higher_label='ascender above near'):
    """ascender-versus-near comparison: sign of (asc - near) old against new"""
    if None in (oa, on, na, nn): MISSING.append((ch, label, 'pair')); return
    so = (oa > on) - (oa < on); sn = (na > nn) - (na < nn)
    PAIRS.append(dict(ch=ch, label=label, old_asc=oa, old_near=on, new_asc=na, new_near=nn, flag='SIGN' if so != sn else ''))


def band_rate(tab, kind, band, key):
    b = get(tab, 'bands/%s/%s' % (kind, band))
    return None if not b or not b['obs'] else 1000.0 * b[key] / b['obs']


# ------------------------------------------------------------------ chapter 03: shop rates, classes, gold, pet theft, credit trick
def shops():
    ot, nt = J('shopgold2-tables.json'), J('shopgold2-tables.json', True)
    if not (ot and nt): return
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        for band in ('1-4', '5-9', '10-14', '15+'):
            for key, nm in (('buy_items', 'buys'), ('sell_items', 'sells')):
                add('03', 'shop %s per 1,000 observed turns, Dlvl %s' % (nm, band), kn, band_rate(ot, kind, band, key), band_rate(nt, kind, band, key),
                    get(ot, 'bands/%s/%s/games_observed' % (kind, band)), get(nt, 'bands/%s/%s/games_observed' % (kind, band)))
            add('03', 'pet thefts, Dlvl %s' % band, kn, get(ot, 'bands/%s/%s/pet_thefts' % (kind, band)), get(nt, 'bands/%s/%s/pet_thefts' % (kind, band)))
        # Dlvl 2-9 pooled
        def pooled(t, key):
            o = [get(t, 'dlvl/%s/%d' % (kind, d)) for d in range(2, 10)]
            ob = sum(x['obs'] for x in o if x); k = sum(x[key] for x in o if x)
            return 1000.0 * k / ob if ob else None
        add('03', 'shop buys per 1,000 turns, Dlvl 2-9 pooled', kn, pooled(ot, 'buy_items'), pooled(nt, 'buy_items'))
        add('03', 'shop sells per 1,000 turns, Dlvl 2-9 pooled', kn, pooled(ot, 'sell_items'), pooled(nt, 'sell_items'))
        add('03', 'games with shop turns observed (all bands)', kn, get(ot, 'bands/%s/all/games_observed' % kind), get(nt, 'bands/%s/all/games_observed' % kind))
        add('03', 'ordinary purchases', kn, get(ot, 'items/%s/buys' % kind), get(nt, 'items/%s/buys' % kind))
        add('03', 'ordinary sales', kn, get(ot, 'items/%s/sells' % kind), get(nt, 'items/%s/sells' % kind))
        add('03', 'accounts purchasing', kn, get(ot, 'items/%s/buy_accounts' % kind), get(nt, 'items/%s/buy_accounts' % kind))
        add('03', 'accounts selling', kn, get(ot, 'items/%s/sell_accounts' % kind), get(nt, 'items/%s/sell_accounts' % kind))
        add('03', 'median purchase price', kn, get(ot, 'items/%s/buy_median' % kind), get(nt, 'items/%s/buy_median' % kind))
        add('03', 'median sale price', kn, get(ot, 'items/%s/sell_median' % kind), get(nt, 'items/%s/sell_median' % kind))
        for cl in ('potion', 'tool', 'scroll', 'food', 'armor', 'spellbook'):
            add('03', 'share of purchases that are %s' % cl, kn, get(ot, 'items/%s/buy_classes/%s/share' % (kind, cl)), get(nt, 'items/%s/buy_classes/%s/share' % (kind, cl)),
                get(ot, 'items/%s/buys' % kind), get(nt, 'items/%s/buys' % kind))
        for cl in ('potion', 'scroll'):
            add('03', 'share of purchase gold that is %s' % cl, kn, get(ot, 'items/%s/buy_classes/%s/gold_share' % (kind, cl)), get(nt, 'items/%s/buy_classes/%s/gold_share' % (kind, cl)))
        for cl in ('weapon', 'armor', 'spellbook', 'gem'):
            add('03', 'share of sales that are %s' % cl, kn, get(ot, 'items/%s/sell_classes/%s/share' % (kind, cl)), get(nt, 'items/%s/sell_classes/%s/share' % (kind, cl)))
        add('03', 'share of sale gold that is gems', kn, get(ot, 'items/%s/sell_classes/gem/gold_share' % kind), get(nt, 'items/%s/sell_classes/gem/gold_share' % kind))
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        for mech in ('clone', 'resale'):
            add('03', 'credit trick (%s windows): games' % mech, kn, get(ot, 'trick_totals/%s/%s/games' % (kind, mech)), get(nt, 'trick_totals/%s/%s/games' % (kind, mech)))
            add('03', 'credit trick (%s windows): accounts' % mech, kn, get(ot, 'trick_totals/%s/%s/accounts' % (kind, mech)), get(nt, 'trick_totals/%s/%s/accounts' % (kind, mech)))
            add('03', 'credit trick (%s windows): sale gold in windows' % mech, kn, get(ot, 'trick_totals/%s/%s/sale_gold_in_windows' % (kind, mech)), get(nt, 'trick_totals/%s/%s/sale_gold_in_windows' % (kind, mech)))
    for band in ('1-4', '5-9'):
        pair('03', 'buy rate, Dlvl %s' % band, band_rate(ot, 'ascended', band, 'buy_items'), band_rate(ot, 'near', band, 'buy_items'), band_rate(nt, 'ascended', band, 'buy_items'), band_rate(nt, 'near', band, 'buy_items'))
        pair('03', 'sell rate, Dlvl %s' % band, band_rate(ot, 'ascended', band, 'sell_items'), band_rate(ot, 'near', band, 'sell_items'), band_rate(nt, 'ascended', band, 'sell_items'), band_rate(nt, 'near', band, 'sell_items'))
    # asc: sells above buys on Dlvl 1-4 (chapter 03: "ascenders sell more than they buy")
    for band in ('1-4', '5-9'):
        pair('03', 'ascender sells vs buys per 1k, Dlvl %s (asc only)' % band, band_rate(ot, 'ascended', band, 'sell_items'), band_rate(ot, 'ascended', band, 'buy_items'),
             band_rate(nt, 'ascended', band, 'sell_items'), band_rate(nt, 'ascended', band, 'buy_items'))


def gold():
    og, ng = J('shopgold2-gold.json'), J('shopgold2-gold.json', True)
    if og and ng:
        for kind, kn in (('ascended', 'asc'), ('near', 'near')):
            add('03/05', 'sales as share of all new gold (loops out)', kn, get(og, 'mix/%s/share_of_new_income_incl_unexplained/sale/0' % kind), get(ng, 'mix/%s/share_of_new_income_incl_unexplained/sale/0' % kind),
                get(og, 'mix/%s/games' % kind), get(ng, 'mix/%s/games' % kind))
            add('05', 'vault share of all new gold', kn, get(og, 'mix/%s/share_of_new_income_incl_unexplained/vault/0' % kind), get(ng, 'mix/%s/share_of_new_income_incl_unexplained/vault/0' % kind),
                get(og, 'mix/%s/games' % kind), get(ng, 'mix/%s/games' % kind))
            add('05', 'vault visits', kn, get(og, 'vault/%s/visits' % kind), get(ng, 'vault/%s/visits' % kind), get(og, 'vault/%s/games_with_visit' % kind), get(ng, 'vault/%s/games_with_visit' % kind))
            add('05', 'vault gold', kn, get(og, 'vault/%s/gold' % kind), get(ng, 'vault/%s/gold' % kind))
            add('05', 'vault visits with an opening message', kn, get(og, 'vault/%s/visits_with_opening_message' % kind), get(ng, 'vault/%s/visits_with_opening_message' % kind))
            add('05', 'vault visits with a guard message', kn, get(og, 'vault/%s/visits_with_guard_message' % kind), get(ng, 'vault/%s/visits_with_guard_message' % kind))
            for sub, lab in (('all', 'all purchases'), ('from_game_start', 'games recorded from turn 1')):
                for src, sl in (('sale', 'ordinary sale'), ('vault', 'vault')):
                    add('03/05', 'protection money from %s, %s' % (sl, lab), kn, get(og, 'protection/%s/%s/share/%s/0' % (kind, sub, src)), get(ng, 'protection/%s/%s/share/%s/0' % (kind, sub, src)),
                        get(og, 'protection/%s/%s/purchases' % (kind, sub)), get(ng, 'protection/%s/%s/purchases' % (kind, sub)))
        pair('05', 'vault share of protection money (all purchases)', get(og, 'protection/ascended/all/share/vault/0'), get(og, 'protection/near/all/share/vault/0'),
             get(ng, 'protection/ascended/all/share/vault/0'), get(ng, 'protection/near/all/share/vault/0'))
        pair('03', 'sale share of protection money (all purchases)', get(og, 'protection/ascended/all/share/sale/0'), get(og, 'protection/near/all/share/sale/0'),
             get(ng, 'protection/ascended/all/share/sale/0'), get(ng, 'protection/near/all/share/sale/0'))
        pair('05', 'vault share of all new gold', get(og, 'mix/ascended/share_of_new_income_incl_unexplained/vault/0'), get(og, 'mix/near/share_of_new_income_incl_unexplained/vault/0'),
             get(ng, 'mix/ascended/share_of_new_income_incl_unexplained/vault/0'), get(ng, 'mix/near/share_of_new_income_incl_unexplained/vault/0'))


def petshop():
    o, n = J('petshop-report.json'), J('petshop-report.json', True)
    if not (o and n): return
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        c = 'counts/%s/' % kind
        for key, lab in (('games_total', 'games in cohort'), ('games_with_shop_visit_seen', 'games with a shop visit seen'), ('games_pet_seen_in_shop', 'games with the pet seen in a shop'),
                         ('games_with_pet_theft_of_shop_goods', 'games with a pet theft of shop goods'), ('games_with_door_standing_theft', 'games with a door-standing theft'),
                         ('theft_share_of_pet_in_shop_games', 'theft share of pet-in-shop games')):
            add('03', lab, kn, get(o, c + key), get(n, c + key), get(o, c + 'games_pet_seen_in_shop'), get(n, c + 'games_pet_seen_in_shop'))
        add('03', 'pet thefts (distinct items)', kn, get(o, 'thefts/%s/n' % kind), get(n, 'thefts/%s/n' % kind))
        add('03', 'thefts with the hero at the door or outside', kn, get(o, 'thefts/%s/door_standing' % kind), get(n, 'thefts/%s/door_standing' % kind))
        add('03', 'median XL at the theft', kn, get(o, 'thefts/%s/median_xl' % kind), get(n, 'thefts/%s/median_xl' % kind))
        for band in ('1-4', '5-9', '10-14'):
            add('03', 'thefts in Dlvl %s' % band, kn, get(o, 'thefts/%s/by_band/%s' % (kind, band)), get(n, 'thefts/%s/by_band/%s' % (kind, band)))
        for cl in ('scroll', 'armor', 'spellbook', 'potion', 'food', 'ring'):
            add('03', 'thefts of %s' % cl, kn, get(o, 'thefts/%s/by_class/%s' % (kind, cl), 0), get(n, 'thefts/%s/by_class/%s' % (kind, cl), 0))
    pair('03', 'theft share of pet-in-shop games', get(o, 'counts/ascended/theft_share_of_pet_in_shop_games'), get(o, 'counts/near/theft_share_of_pet_in_shop_games'),
         get(n, 'counts/ascended/theft_share_of_pet_in_shop_games'), get(n, 'counts/near/theft_share_of_pet_in_shop_games'))
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        for b in ('1-4', '5-9'):
            vo = get(o, 'counts/%s/visits_pet_seen_by_band/%s' % (kind, b)); vn = get(n, 'counts/%s/visits_pet_seen_by_band/%s' % (kind, b))
            to = get(o, 'thefts/%s/by_band/%s' % (kind, b), 0); tn = get(n, 'thefts/%s/by_band/%s' % (kind, b), 0)
            add('03', 'thefts per visit with the pet inside, Dlvl %s' % b, kn, to / vo if vo else None, tn / vn if vn else None, vo, vn)


def credclone():
    o, n = J('credclone-games.json'), J('credclone-games.json', True)
    if o is None or n is None: return
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        so = [g for g in o if g['kind'] == kind]; sn = [g for g in n if g['kind'] == kind]
        add('03', 'credit cloning (pet) strict games', kn, len(so), len(sn))
        add('03', 'credit cloning strict games, accounts', kn, len({g['name'] for g in so}), len({g['name'] for g in sn}))
        add('03', 'credit minted in strict clone rounds', kn, sum(g['strict_minted'] for g in so), sum(g['strict_minted'] for g in sn))
    add('03', 'credit cloning strict games, all', 'both', len(o), len(n))
    add('03', 'credit cloning strict games, accounts', 'both', len({g['name'] for g in o}), len({g['name'] for g in n}))
    add('03', 'first strict round: earliest turn', 'both', min(g['t_first'] for g in o if g['t_first']), min(g['t_first'] for g in n if g['t_first']))
    add('03', 'first strict round: latest turn', 'both', max(g['t_first'] for g in o if g['t_first']), max(g['t_first'] for g in n if g['t_first']))
    add('03', 'rounds per strict game: max', 'both', max(g['strict'] for g in o), max(g['strict'] for g in n))
    add('03', 'credit minted per strict game: max', 'both', max(g['strict_minted'] for g in o), max(g['strict_minted'] for g in n))
    add('03', 'credit cloning strong games (8 or more strict rounds)', 'both', sum(1 for g in o if g['strict'] >= 8), sum(1 for g in n if g['strict'] >= 8))
    add('03', 'credit cloning strong games, accounts', 'both', len({g['name'] for g in o if g['strict'] >= 8}), len({g['name'] for g in n if g['strict'] >= 8}))
    add('03', 'strict rounds, total', 'both', sum(g['strict'] for g in o), sum(g['strict'] for g in n))


def vault_fs():
    for name, kind_tbl in (('optional-vault-tables.txt', 'vault'), ('optional-fs-tables.txt', 'fs')):
        o, n = T(name), T(name, True)
        if not (o and n): MISSING.append(('04/05', name, 'text tables')); continue
        for kind, kn in (('ascended', 'asc'), ('near', 'near')):
            bo, bn = block(o, kind, kind_tbl), block(n, kind, kind_tbl)
            for lab in sorted(set(bo) & set(bn)):
                (po, no_, go) = bo[lab]; (pn, nn_, gn) = bn[lab]
                add('05' if kind_tbl == 'vault' else '04', lab, kn, po, pn, no_, nn_, unit='%')


def block(text, kind, tbl):
    """label -> (percent, n, games) from the text tables of optional_vault_analyze.py / optional_fs_analyze.py (first block of the kind, per feature for fs)"""
    out = {}
    if tbl == 'vault':
        m = re.search(r'== %s: known vault levels (\d+) in (\d+) games.*?(?=\n== |\Z)' % kind, text, re.S)
        if not m: return out
        out['known vault levels'] = (float(m.group(1)), int(m.group(1)), int(m.group(2)))
        sec = ''
        for line in m.group(0).split('\n'):
            if line.startswith('  by '): sec = line.strip()
            mm = re.match(r'\s*(\S.*?)\s+known\s+(\d+) decidable\s+(\d+)\s+pursued\s+(\d+) =\s*([\d.]+)% \(90% [\d.]+ to [\d.]+\), games (\d+)', line)
            if mm:
                lab = mm.group(1).strip()
                out[(sec + ' ' + lab).strip() if lab[0].isdigit() or lab in ('tool', 'none', 'counting', 'footsteps/search') or len(lab) <= 3 else lab] = (float(mm.group(5)), int(mm.group(3)), int(mm.group(6)))
        return out
    # fountains and sinks
    for feat in ('FOUNTAINS', 'SINKS'):
        mf = re.search(r'######## %s\n(.*?)(?=\n########|\Z)' % feat, text, re.S)
        if not mf: continue
        mk = re.search(r'== %s: (\d+) \w+ cells seen on (\d+) \(game,level\) in (\d+) games.*?(?=\n== |\Z)' % kind, mf.group(1), re.S)
        if not mk: continue
        f = feat.lower()
        out['%s: cells seen' % f] = (float(mk.group(1)), int(mk.group(1)), int(mk.group(3)))
        out['%s: levels seen' % f] = (float(mk.group(2)), int(mk.group(2)), int(mk.group(3)))
        sec = ''
        for line in mk.group(0).split('\n'):
            m1 = re.match(r'\s{4}(cell walked onto|cell interacted|interacted: quaff|interacted: dip|interacted: other result)\s+n=\s*(\d+) games=\s*(\d+)\s+([\d.]+)%', line)
            if m1: out['%s: %s' % (f, m1.group(1))] = (float(m1.group(4)), int(m1.group(2)), int(m1.group(3)))
            m2 = re.match(r'\s*per game: (\d+) of (\d+) games', line)
            if m2: out['%s: games with an interaction' % f] = (100.0 * int(m2.group(1)) / int(m2.group(2)), int(m2.group(2)), int(m2.group(1)))
            if line.startswith('  by '): sec = line.strip().split(':')[0]
            m3 = re.match(r'\s{4}(\S+)\s+levels\s+(\d+) interacted\s+(\d+) =\s*([\d.]+)%', line)
            if m3: out['%s: %s %s' % (f, sec, m3.group(1))] = (float(m3.group(4)), int(m3.group(2)), int(m3.group(3)))
    return out


def pipelines():
    o, n = J('pipelines-summary.json'), J('pipelines-summary.json', True)
    if not (o and n): return
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        add('13', 'games in cohort', kn, get(o, 'games/%s' % kind), get(n, 'games/%s' % kind))
        add('13', 'games with 1,000+ observed turns', kn, get(o, 'games_with_1000_observed/%s' % kind), get(n, 'games_with_1000_observed/%s' % kind))
        add('13', 'observed turns', kn, get(o, 'observed_turns/%s' % kind), get(n, 'observed_turns/%s' % kind))
        add('13', 'camps (2,500+ turns on a level in one piece)', kn, get(o, 'camps_total/%s' % kind), get(n, 'camps_total/%s' % kind))
        add('13', 'camps unexplained share', kn, get(o, 'camps_unexplained_share/%s' % kind), get(n, 'camps_unexplained_share/%s' % kind))
        to, tn = get(o, 'camps_total/%s' % kind), get(n, 'camps_total/%s' % kind)
        for lab in ('Sokoban puzzle work', 'altar or temple work', 'heavy fighting', 'buying protection', 'shop trading', 'Elbereth rest', 'dilute / blank pipeline', 'unexplained'):
            co, cn = o['camps_primary_label'][kind].get(lab, 0), n['camps_primary_label'][kind].get(lab, 0)
            add('13', 'camps labelled "%s"' % lab, kn, co, cn, to, tn)
            add('13', 'share of camps labelled "%s"' % lab, kn, co / to if to else None, cn / tn if tn else None, to, tn)
        for lab in ('Sokoban (boulders)', 'Gnomish Mines (gnomes/dwarves)', 'main dungeon or unlabelled (Dlvl 1-9)', 'main dungeon or unlabelled (Dlvl 10-25)', 'Castle / Valley zone (26-29)', 'Gehennom (Dlvl 30+)'):
            co, cn = o['camps_branch'][kind].get(lab, 0), n['camps_branch'][kind].get(lab, 0)
            add('13', 'camps in %s' % lab, kn, co, cn, to, tn)
            add('13', 'share of camps in %s' % lab, kn, co / to if to else None, cn / tn if tn else None, to, tn)
    for p in ('altar_sacrifice', 'elbereth_camp', 'marker_writing', 'dilute_potions', 'blank_scrolls', 'holy_water_batches', 'protection_buys', 'wraith_xp', 'troll_farm'):
        po, pn = get(o, 'pipelines/%s' % p), get(n, 'pipelines/%s' % p)
        if not (po and pn): continue
        for kind, kn, i in (('ascended', 'asc', 0), ('near', 'near', 0)):
            add('13', '%s: games with an episode' % p, kn, po[kind]['games_with_episode'], pn[kind]['games_with_episode'], po[kind]['games'], pn[kind]['games'])
        add('13', '%s: Mantel-Haenszel ratio asc/near' % p, 'both', po['mh_ratio_asc_over_near'], pn['mh_ratio_asc_over_near'])
        if po.get('mh_ci') and pn.get('mh_ci') and po['mh_ci'] and pn['mh_ci']:
            add('13', '%s: ratio interval low' % p, 'both', po['mh_ci'][0], pn['mh_ci'][0]); add('13', '%s: ratio interval high' % p, 'both', po['mh_ci'][1], pn['mh_ci'][1])
        for kind, kn in (('ascended', 'asc'), ('near', 'near')):
            add('13', '%s: episode median turn' % p, kn, po[kind]['episode_turn_median'], pn[kind]['episode_turn_median'])
        ro, rn = po['mh_ratio_asc_over_near'], pn['mh_ratio_asc_over_near']
        if ro is not None and rn is not None:
            PAIRS.append(dict(ch='13', label='%s: ratio asc/near against 1' % p, old_asc=ro, old_near=1.0, new_asc=rn, new_near=1.0, flag='SIGN' if (ro > 1) != (rn > 1) else ''))


def flat(d, pre=''):
    """numeric scalar leaves of a JSON structure, path -> value (lists of numbers are skipped, dict keys joined with /)"""
    out = {}
    if isinstance(d, dict):
        for k, v in d.items(): out.update(flat(v, pre + '/' + str(k) if pre else str(k)))
    elif isinstance(d, (int, float)) and not isinstance(d, bool):
        out[pre] = d
    return out


def armor():
    ob, nb = J('armorbuy-acq.json'), J('armorbuy-acq.json', True)
    if ob is not None and nb is not None:
        for kind, kn in (('ascended', 'asc'), ('near', 'near')):
            for route in ('buy', 'theft', 'sell'):
                co = [a for a in ob if a['route'] == route and a['cls'] == kind]; cn = [a for a in nb if a['route'] == route and a['cls'] == kind]
                add('03/11', 'armor pieces by route "%s"' % route, kn, len(co), len(cn))
                add('03/11', 'armor "%s": games' % route, kn, len({a['game'] for a in co}), len({a['game'] for a in cn}))
    os_, ns = J('armor-summary.json'), J('armor-summary.json', True)
    if os_ and ns:
        fo, fn = flat(os_), flat(ns)
        for k in fo:
            if k in fn and not k.startswith('end_state_dumplogs'):
                add('11', 'armor summary: %s' % k, 'asc' if '/asc/' in '/' + k + '/' or k.startswith('asc') else 'near' if 'near' in k else 'both', fo[k], fn[k])
        for k in fo:
            if k in fn and k.startswith('end_state_dumplogs'):
                add('11', 'armor end state (dumplogs, re-run): %s' % k, 'both', fo[k], fn[k])
    for nm in ('buc', 'pet', 'routes'):
        o, n = J('armorbuy-%s.json' % nm), J('armorbuy-%s.json' % nm, True)
        if isinstance(o, dict) and isinstance(n, dict):
            fo, fn = flat(o), flat(n)
            for k in fo:
                if k in fn: add('03/11', 'armorbuy %s: %s' % (nm, k), 'asc' if 'ascended' in k else 'near' if 'near' in k else 'both', fo[k], fn[k])


def fountain_dips():
    def classify(p):
        s_ = p.lower()
        if 'long sword' in s_: return 'long sword'
        if 'potion' in s_: return 'potion'
        if 'scroll' in s_: return 'scroll'
        if 'spellbook' in s_: return 'spellbook'
        return 'other'
    res = {}
    for tag, new in (('old', False), ('new', True)):
        u = J('optional-fs-units.json', new)
        if not u: return
        c = {k: collections.Counter() for k in ('ascended', 'near')}; dil = {k: [0, 0] for k in c}
        for x in u['units']:
            if x['feat'] != 'fountain': continue
            seen = set()
            for t in x['texts']:
                m = re.match(r'Dip (.*) into the fountain\?', t)
                if m:
                    key = re.sub(r'\d+', 'N', m.group(1))
                    if key in seen: continue
                    seen.add(key); cl = classify(m.group(1)); c[x['kind']][cl] += 1
                    if cl == 'potion':
                        dil[x['kind']][1] += 1; dil[x['kind']][0] += 'diluted' in m.group(1)
        res[tag] = (c, dil)
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        co, cn = res['old'][0][kind], res['new'][0][kind]
        add('04', 'distinct dip prompts per fountain cell', kn, sum(co.values()), sum(cn.values()))
        for cl in ('potion', 'long sword', 'scroll'):
            add('04', 'share of dip prompts that are %s' % cl, kn, co[cl] / sum(co.values()), cn[cl] / sum(cn.values()), sum(co.values()), sum(cn.values()))
        do, dn = res['old'][1][kind], res['new'][1][kind]
        add('04', 'share of potion dips already diluted', kn, do[0] / do[1], dn[0] / dn[1], do[1], dn[1])
    # Excalibur lines of the text table
    o, n = T('optional-fs-tables.txt'), T('optional-fs-tables.txt', True)
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        mo = re.search(r'%s: (\d+) of (\d+) games with a long-sword dip or Lady message; blessed (\d+), denied (\d+); median XL (\d+)' % kind, o)
        mn = re.search(r'%s: (\d+) of (\d+) games with a long-sword dip or Lady message; blessed (\d+), denied (\d+); median XL (\d+)' % kind, n)
        if mo and mn:
            add('04', 'Excalibur: games with a long-sword dip or Lady message', kn, int(mo.group(1)), int(mn.group(1)), mo.group(2), mn.group(2))
            add('04', 'Excalibur: blessed', kn, int(mo.group(3)), int(mn.group(3)))
            add('04', 'Excalibur: median XL', kn, int(mo.group(5)), int(mn.group(5)))


REVISE = [
 # (chapter file, quoted sentence or fragment, what the new data say)
 ('03-shops.md', 'Cohort: 334 ascender and 460 near-ascender recorded games', 'now 277 ascender and 431 near-ascender games (708 with a native-size tty or curses piece); 86 games with only 80x24 legacy pieces are out.'),
 ('03-shops.md', 'The median purchase costs 67 zorkmids, the median sale pays 23.', 'ascenders: purchase 67 (unchanged), sale 25; near-ascender purchase median falls 60 to 50.'),
 ('03-shops.md', 'Potions, tools and scrolls are each about a fifth of what players buy, then food and armor.', 'ascender purchases: potion 21%, tool 18%, scroll 18%, armor 15%, food 11%. Armor now ranks ahead of food (armor share 9% before, +64%).'),
 ('03-shops.md', 'which are a tenth of the sales and well over half of the sale gold', 'ascender gems: 12% of sales and 66% of sale gold (was 11% and 61%).'),
 ('03-shops.md', 'Honest sales are about 3% of the new gold a strong player picks up, and 4% of what ends up with a temple priest.', 'now 4.9% (90% 2.2 to 8.7) of new gold and 6.4% (2.7 to 9.0) of protection money for ascenders.'),
 ('03-shops.md', 'of 2,301 armor pieces worn at the end, 8 were bought and 2 were pet thefts, against 185 wished for', 'armorbuy-routes on rawN: 23 bought, 3 pet-stolen, 185 wished (ascender pieces); the 8 and 2 are now 23 and 3.'),
 ('03-shops.md', 'Strong players bought about fifty armor pieces in all, at median Dlvl 4 and a median price of 67.', '183 armor purchases in 51 ascender games (was 53 in 34); 22 kept (was 14). Most of the rise is bag buy-back and shop-trading games (Lemni, Katti, Prowler), not typical play: say "about two hundred, a third of them from three players" or keep the old figure with the loops out.'),
 ('03-shops.md', 'One player pulled it off nine times in one game.', 'the maximum is now 10 thefts in one game (LJY0408).'),
 ('03-shops.md', 'About one game in four where the pet goes into a shop ends with it carrying something out.', 'ascenders 28% (27 of 95 games), unchanged; near-ascenders 36% (was 30%).'),
 ('03-shops.md', 'Any one visit pays off only 4 to 8% of the time', 'per visit with the pet inside, ascenders: 6.6% on Dlvl 1-4 and 2.4% on 5-9 (was 7.6% and 4.5%): say "2 to 7%".'),
 ('03-shops.md', 'Players who do this run 5 to 13 rounds early in the game, around Dlvl 2 to 7, and mint 17,000 to 50,000 credit.', 'strong games (8 or more rounds): 10 games, 6 accounts (was 5, 3); 8 to 25 rounds (Lemni 25), Dlvl 2 to 7, 6,000 to 77,000 credit minted.'),
 ('03-shops.md', 'In one game the credit read 8,613 after a drop, when the earlier credit was 4,372 and the bag held 4,241 gold.', 'reproduced on the native-size replay (beginnerplayer|1787381954, T3603: 8,613, earlier 4,372, bag 4,241); no change.'),
 ('03-shops.md', 'It is rare among winners', 'strict clone games are 27 (11 before), 7 of them ascenders (3 before), 4 accounts (2 before); still rare, but the old "two accounts among ascenders" is now four.'),
 ('04-fountains.md', 'Strong players use about one fountain in eight', 'fountain cells interacted with: ascenders 14.2% (12.1% before), still about one in seven or eight; quaffed 0.7% (about one in 140; the chapter says about once in 170).'),
 ('04-fountains.md', 'levels on Dlvl 1 to 9 get used a fifth to a quarter of the time, deep ones about a tenth', 'ascenders: Dlvl 1-4 25.6%, 5-9 23.7%, 10-14 23.1% (was 15.6%), 15-19 10.6%, 20+ 10.0%. The "about a tenth" starts at Dlvl 15, not Dlvl 10.'),
 ('04-fountains.md', 'Seven in ten dip prompts are potions.', 'ascender dip prompts: 597 (was 383), 74.5% potions (70.8%), 6.2% long swords (9.4%), 11.6% scrolls (8.9%); diluted potions 42% (43%).'),
 ('04-fountains.md', 'Over two in five of the potion dips are potions already diluted', 'ascenders 42%, near-ascenders 42%: unchanged.'),
 ('04-fountains.md', 'ascender and near-ascender Excalibur counts and median XL (data note)', 'ascenders 12 of 277 games (was 10 of 334), blessed 9, median XL 11; near-ascenders 16 of 431 (was 15 of 460), blessed 10, median XL 9. The "seven who got it" TODO is now nine.'),
 ('04-fountains.md', 'Sinks look the same and are almost never used.', 'sink cells interacted: ascenders 4.7% (was 3.4%), 9 of 70 games (12.9%); near-ascenders 7.5% (6.3%), 12 of 103 games.'),
 ('05-vaults.md', 'Strong players\' vault visits run around 3,700 to 4,600 gold each.', 'vault gold per visit: ascenders 206,866 / 60 = 3,448 (was 183,619 / 49 = 3,747); near-ascenders 502,784 / 105 = 4,789 (was 4,610): say "3,400 to 4,800".'),
 ('05-vaults.md', 'vault 16% ascenders, 24% near (protection shares)', 'vault share of protection money, all purchases: ascenders 9% (was 15%), near-ascenders 13% (was 23%); games recorded from turn 1: ascenders 14%, near 8% (was 16% and 13%). The near-ascender vault share of protection roughly halves, still above sales (4% and 6%).'),
 ('05-vaults.md', 'vault share of all new gold (9.5% ascenders, 19% near)', 'ascenders 7.6% (4.3 to 12.5), near-ascenders 18.6% (13.5 to 25.5).'),
 ('05-vaults.md', 'about 20.6% of decidable ascender vault levels pursued, 14.7% heist only', 'now 26.4% (21 to 34) of 284 decidable levels pursued, heist only 12.0%; near-ascenders 33.1% (was 27.6%). The ascender-versus-near order is unchanged (asc below near).'),
 ('05-vaults.md', '130 of 142 heist levels with a sound heard (92%)', 'heist levels in the data: 164 (was 142), 148 with a sound heard (90%).'),
 ('11-armor-and-enchantment.md', 'screen snapshots of 272 ascender and 382 near-ascender recordings', 'now 261 ascender and 408 near-ascender games with snapshots, median 64 snapshots per game (was 30).'),
 ('11-armor-and-enchantment.md', 'enchant armor reads: 116 in 31 games (ascenders)', '721 reads in 78 games (median 5.5 per reading game; was 2); near-ascenders 403 in 91 games. Prowler alone has 195 and antsy 97 of the ascender reads: more than half the reads come from four accounts.'),
 ('11-armor-and-enchantment.md', 'confused reads: 54 in 22 games (ascenders) against 11 in 9', 'ascenders 132 in 36 games; near-ascenders 73 in 17 games (was 11 in 9): the ascender-versus-near gap shrinks from 5x to 1.8x in count and to 2.1x in games.'),
 ('11-armor-and-enchantment.md', '53 bought pieces in 34 ascender games, 14 kept; 169 pieces sold', '183 bought in 51 games, 22 kept; 268 sold (near-ascenders 426 bought, 61 kept, 551 sold).'),
 ('11-armor-and-enchantment.md', '"steps reluctantly onto" armor: 28 episodes, 0 worn afterward', 'dungeon armor episodes 70 (22 before); 2 worn afterward in the ascender data; shop episodes 51. The statement "none of those pieces was worn afterward" is no longer true: 2 were.'),
 ('11-armor-and-enchantment.md', 'no recorded test 11/395 (ascender), 12/382 (near); altar 1/117, 3/174; pet-picked 0/48, 1/57', 'cursed among worn pieces with a recorded pickup: no recorded test 11/506 (ascender), 16/509 (near); altar 2/254, 7/265; pet-picked 0/53, 1/84. "About 3% ... against about 1%" becomes 2% against 1% (ascenders) and 3% against 3% (near): the altar advantage is not visible among near-ascenders now.'),
 ('13-camps.md', 'There are 62 for ascenders (21 accounts) and 55 for near-ascenders (26 accounts)', '81 for ascenders (24 accounts) and 59 for near-ascenders (27 accounts); labelled 100% (ascender) and 98% (near).'),
 ('13-camps.md', 'The first is the ascenders\' (34% against 25%), the second the near-ascenders\' (51% against 29%)', 'Sokoban work: ascenders 51% (41 of 81), near-ascenders 24% (14 of 59); altar work: ascenders 31% (25), near-ascenders 53% (31). 15 of the 41 ascender Sokoban camps are Prowler\'s; without Prowler 26 of 52 (50%).'),
 ('13-camps.md', 'Sokoban and the Mines are 32% each of the ascender camps.', 'Sokoban 49% (40 of 81), Mines 36% (29), early main dungeon 10%, Dlvl 10 to 25 2%, Castle/Valley 1, Gehennom 1.'),
 ('13-camps.md', 'Five ascender camps are at the Castle or in the Valley and three in Gehennom, against one near-ascender camp.', 'now one at the Castle/Valley and one in Gehennom for ascenders; one near-ascender camp at the Castle/Valley. The deep-camp sentence should go.'),
 ('13-camps.md', 'One near-ascender account supplies 16 of the 117 camps and four of the six longest, and one ascender account supplies about 12 of the 62.', 'the busiest account is now an ascender: Prowler 29 of 140 camps (29 of the 81 ascender camps); choedev 16 near-ascender camps; the six longest camps are still Mines camps (choedev x4, rschaff, pugman).'),
 ('13-camps.md', 'Ascenders use Elbereth clusters half as often per turn as near-ascenders (ratio 0.5, interval 0.3 to 0.9).', 'ratio 0.65, interval 0.27 to 1.23: the interval now contains 1, so the claim "half as often" is no longer firm; 58 of 231 ascender games against 85 of 323 have an episode.'),
 ('13-camps.md', 'Runs of five or more in a short span are about equally common in both groups (42 of 214 ascender games, 55 of 308).', '52 of 231 ascender games, 63 of 323 near-ascender games; ratio 0.78 (0.34 to 2.09): still about equal.'),
 ('13-camps.md', 'Only 4 of the 62 ascender camps were resting or searching', 'in the new run no ascender camp is labelled quiet or searching (0 of 81; Elbereth rest 2): the sentence should say 2 of 81 were resting.'),
]


def main():
    for f in (shops, gold, petshop, credclone, vault_fs, fountain_dips, pipelines, armor):
        f()
    json.dump(dict(rows=ROWS, pairs=PAIRS, missing=MISSING), open(os.path.join(V, 'shops-compare.json'), 'w'), indent=1)
    fl = [r for r in ROWS if r['flag']]
    L = ['# Old against new: shops, gold, pet theft, credit tricks, vaults, fountains and sinks, camps', '',
         'Old = the published runs (data/*.json, tools on 80x24 raw/); new = the same scripts on rawN (data/v2/*.json): native-size tty pieces, curses pieces through the curses reader, one record per message, legacy-80x24 pieces left out.',
         'Rows flagged `>10%` moved more than 10% relative; `changed` means a non-numeric or zero-base change.  Counts of games use the xlog cohort that has at least one rawN piece: 708 games (277 ascender, 431 near-ascender) against 794 (334, 460): 86 games (57 ascender, 29 near) have only pieces with no usable status line.', '',
         'Summary: %d numeric rows, %d moved more than 10%%, %d ascender-versus-near comparisons, %d of them change sign.' % (len(ROWS), sum(1 for r in ROWS if r['flag'] == '>10%'), len(PAIRS), sum(1 for p in PAIRS if p['flag'])), '']
    def fmt(v):
        if isinstance(v, float): return ('%.3g' % v) if abs(v) < 1000 else '%d' % v
        return str(v)
    L += ['## Sign changes in ascender-versus-near (or against-1) comparisons', '', '| chapter | comparison | old asc | old near | new asc | new near | flag |', '|---|---|---:|---:|---:|---:|---|']
    for p in PAIRS: L.append('| %s | %s | %s | %s | %s | %s | %s |' % (p['ch'], p['label'], fmt(p['old_asc']), fmt(p['old_near']), fmt(p['new_asc']), fmt(p['new_near']), p['flag']))
    L += ['', '## Headline numbers', '', '| chapter | number | group | old | new | change | group n old / new | flag |', '|---|---|---|---:|---:|---:|---|---|']
    for r in ROWS:
        rel = '' if r['rel'] is None else '%+.0f%%' % (100 * r['rel'])
        L.append('| %s | %s | %s | %s | %s | %s | %s / %s | %s |' % (r['ch'], r['label'], r['grp'], fmt(r['old']), fmt(r['new']), rel, r['n_old'], r['n_new'], r['flag']))
    L += ['', '## Chapter sentences to revise', '', 'Chapter file, quoted sentence or fragment, and what the rawN rerun says.  Lines marked "no change" are listed because the number was checked.', '']
    for f, q, new in REVISE: L.append('- `%s`: "%s" -> %s' % (f, q, new))
    if MISSING:
        L += ['', '## Not computed (missing input)', ''] + ['- %s %s (%s)' % m for m in MISSING]
    open(os.path.join(V, 'shops-compare.md'), 'w').write('\n'.join(L) + '\n')
    print(len(ROWS), 'rows', len(fl), 'flagged', len(PAIRS), 'pairs', len(MISSING), 'missing')


if __name__ == '__main__':
    main()
