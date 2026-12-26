#!/usr/bin/env python3
# v2 copy of shopgold2_report.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Writes data/shopgold2-detail.md (the summary page data/shopgold2-summary.md was written by hand from it) from data/shopgold2-tables.json, data/shopgold2-gold.json, data/shopgold2-protection-rows.json."""
import json, os, collections
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'v2')
T = json.load(open(D + '/shopgold2-tables.json')); G = json.load(open(D + '/shopgold2-gold.json')); PR = json.load(open(D + '/shopgold2-protection-rows.json'))
OLD = json.load(open(D + '/gold-audit.json'))
K = ('ascended', 'near'); N = {'ascended': 'ascenders', 'near': 'near-ascenders'}
L = []
def ci(a): return '%.2f (%.2f-%.2f)' % (a[0], a[1][0], a[1][1]) if a[1][0] is not None else '%.2f' % a[0]
def rr(r, key): return '%.2f (%.2f-%.2f)' % (r[key + '_per1k'], r[key + '_ci'][0], r[key + '_ci'][1]) if r[key + '_per1k'] is not None else '-'
L += ['# Shops and gold without the credit loops (shopgold2)', '',
 'Source: per-message records of the 708 recorded ascender and near-ascender games (277 and 431) with at least one native-size or curses piece, shop messages from `tools/shopgold2_extract.py`,',
 'trick windows from `tools/shopgold2_windows.py`, gold ledger from `tools/shopgold2_gold.py` (a copy of the gold audit with the windows relabelled), tables from `tools/shopgold2_analyze.py`.',
 'Rates are per 1,000 observed turns (turns where the recording shows the purse; coverage is partial, so counts are lower bounds). Intervals are 90% from resampling accounts.', '',
 '## What was removed, and how', '',
 'The loops are removed by window, not by account. A window is a burst of loop rounds at one Dlvl: first round minus 3 turns to last round plus 40 turns. Events inside a window are tagged "trick" and kept apart. The same account\'s ordinary shopping outside windows stays in.', '',
 '- **clone**: the pet credit cloning loop from the credit detector: 11 games, 9 accounts (beginnerplayer 3 games, bobapplepie, Terpander, plus six small cases: Perugi, khawaga, Lemni, Brudee, vikingjs, iab). In the five strong games every burst counts; in the six weak ones only bursts with a detected clone round.',
 '- **resale**: a second pattern found in this redo, with no pet needed. The same sale (same Dlvl, shop, item text and price) repeats 4 or more times, each within 60 turns of the last, over 3 or more distinct turns. The largest case is efot, who drops a sack holding 15,000 gold in a shop, sells the sack\'s other contents (131 gold), picks the sack up and pays the 352 asking price from the credit the gold in the sack created, and repeats every 4 turns: about 16 rounds in 120 turns at one lighting store in game 1791729823, and 172 such sales in 9 games. Same engine as the clone loop (gold in a dropped bag becomes credit; credit pays the buy-back), no pet involved. Smaller resale cases: SlipperyJim, Sathar, levoittiel, Brudee, choedev, and some rounds inside the clone games. Not frame-checked except efot (read the message log).', '',
 '| trick | ascender games / accounts | near games / accounts | ascender sale gold in windows | near sale gold in windows | ascender buy-backs (buybag) | near |', '|---|---|---|---:|---:|---:|---:|']
tt = T['trick_totals']
for m in ('clone', 'resale'):
    a, n = tt['ascended'][m], tt['near'][m]
    L.append('| %s | %d / %d | %d / %d | %d | %d | %d | %d |' % (m, a['games'], a['accounts'], n['games'], n['accounts'], a['sale_gold_in_windows'], n['sale_gold_in_windows'], a['bagbuy_n'], n['bagbuy_n']))
L += ['', 'Credit minted in clone windows (credit detector totals): ascenders %d, near-ascenders %d. Cash actually drained from shopkeepers in those windows: %d and %d.' % (tt['ascended']['clone']['credit_minted'], tt['near']['clone']['credit_minted'], tt['ascended']['clone']['cash_drained'], tt['near']['clone']['cash_drained']), '']
sh = T['trick_share']
for k in K:
    a = sh[k]; tot_s = sum(a[m]['sell_gold'] for m in a); tot_b = sum(a[m]['buys'] for m in a)
    L.append('- %s: of %d sale gold in shops, %d (%.0f%%) falls in clone windows and %d (%.0f%%) in resale windows; of %d purchases, %d (%.0f%%) are in windows (mostly bag buy-backs).' % (
        N[k], tot_s, a['clone']['sell_gold'], 100.0 * a['clone']['sell_gold'] / tot_s, a['resale']['sell_gold'], 100.0 * a['resale']['sell_gold'] / tot_s, tot_b, a['clone']['buys'] + a['resale']['buys'], 100.0 * (a['clone']['buys'] + a['resale']['buys']) / tot_b))
L += ['', '## 1. Shop buying, selling and stealing by level (windows removed)', '',
 'Buy and sell items are ordinary purchases and sales; "sell gold" adds sales of a whole bag\'s contents. Steal = pet thefts (with the hero shoplifting, 3 events in total). The observed turns have the window turns taken out. Dlvl 1 has no shops. Shops exist only on Dlvl 2 to Medusa.', '']
for k in K:
    L += ['### %s' % N[k], '', '| Dlvl band | observed turns | games observed | buy items | buy gold | buy items per 1k (90%) | sell items | sell gold (incl. bag sales) | sell items per 1k (90%) | pet thefts | games buy / sell / theft |', '|---|---:|---:|---:|---:|---|---:|---:|---|---:|---|']
    for b, r in T['bands'][k].items():
        L.append('| %s | %d | %d | %d | %d | %s | %d | %d | %s | %d | %d / %d / %d |' % (b, r['obs'], r['games_observed'], r['buy_items'], r['buy_gold'], rr(r, 'buy_items'), r['sell_items'], r['sell_gold'] + r['sellbag_gold'], rr(r, 'sell_items'), r['pet_thefts'], r['games_buy'], r['games_sell'], r['games_steal']))
    L += ['', '| Dlvl | observed turns | games observed | buy items | buy gold | sell items | sell gold (incl. bag sales) | pet thefts | buys per 1k | sells per 1k |', '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for d, r in T['dlvl'][k].items():
        if int(d) > 12 and r['buy_items'] + r['sell_items'] + r['pet_thefts'] == 0: continue
        L.append('| %s | %d | %d | %d | %d | %d | %d | %d | %.2f | %.2f |' % (d, r['obs'], r['games_observed'], r['buy_items'], r['buy_gold'], r['sell_items'], r['sell_gold'] + r['sellbag_gold'], r['pet_thefts'], r['buy_items_per1k'] or 0, r['sell_items_per1k'] or 0))
    L.append('')
L += ['Read: shopping is a Dlvl 2 to 8 activity. Ascenders buy about 0.6 items and sell about 0.7 to 0.8 per 1,000 turns in Dlvl 1-9, drop to 0.1 at Dlvl 10-14 and 0.03 beyond. Pet theft sits on Dlvl 2 for ascenders (18 of 30) and Dlvl 2-3 for near-ascenders (26 of 41).', '',
 '## 2. What is bought and sold (windows removed, buy-backs of the hero\'s own bag removed)', '']
for k in K:
    i = T['items'][k]
    L += ['### %s: %d purchases (%d gold, %d accounts, median price %s), %d sales (%d gold, %d accounts, median %s)' % (N[k], i['buys'], i['buy_gold'], i['buy_accounts'], i['buy_median'], i['sells'], i['sell_gold'], i['sell_accounts'], i['sell_median']), '',
          'Per visit (items within 120 turns at one shop and level, %d visits): median %s items bought, %s sold. Bag purchases: %s.' % (i['visits'], i['visit_median_buy_items'], i['visit_median_sell_items'], i['info']), '',
          '| class | buys | share (90%) | gold | gold share (90%) | sells | share (90%) | gold | gold share (90%) |', '|---|---:|---|---:|---|---:|---|---:|---|']
    for c in i['buy_classes']:
        b, s = i['buy_classes'][c], i['sell_classes'][c]
        L.append('| %s | %d | %d%% (%d-%d) | %d | %d%% (%d-%d) | %d | %d%% (%d-%d) | %d | %d%% (%d-%d) |' % (c, b['n'], 100 * b['share'], 100 * b['share_ci'][0], 100 * b['share_ci'][1], b['gold'], 100 * b['gold_share'], 100 * b['gold_ci'][0], 100 * b['gold_ci'][1],
              s['n'], 100 * s['share'], 100 * s['share_ci'][0], 100 * s['share_ci'][1], s['gold'], 100 * s['gold_share'], 100 * s['gold_ci'][0], 100 * s['gold_ci'][1]))
    L += ['', 'Most bought by count: ' + ', '.join('%s %d' % tuple(x) for x in i['top_bought_n'][:15]), '', 'Most bought by gold: ' + ', '.join('%s %d' % tuple(x) for x in i['top_bought_gold'][:10]), '',
          'Most sold by count: ' + ', '.join('%s %d' % tuple(x) for x in i['top_sold_n'][:15]), '', 'Most sold by gold: ' + ', '.join('%s %d' % tuple(x) for x in i['top_sold_gold'][:10]), '',
          'Shop types, purchases (count, gold): ' + ', '.join('%s %d/%d' % tuple(x) for x in i['shop_types_buy']), '', 'Shop types, sales: ' + ', '.join('%s %d/%d' % tuple(x) for x in i['shop_types_sell']), '']
L += ['## 3. Gold ledger source mix and protection traceback, loops taken out of the income', '',
 'Same ledger as `data/gold-audit.md` (the run with no windows reproduces its totals exactly). Rises that fall in a window and are sales, credit refunds or unexplained become `trick` (clone) or `trick_resale`.', '',
 '| source | ascenders as before | ascenders now (all new gold) | ascenders without trick gold | near-ascenders as before | near now | near without trick gold |', '|---|---:|---:|---:|---:|---:|---:|']
old = {k: OLD['mix'][k] for k in K}
cats = ['floor_new', 'floor_pile_1000plus', 'monster_drop', 'vault', 'ludios', 'special_room', 'sale', 'credit', 'unexplained_menu', 'unexplained_plain', 'unattributed', 'trick', 'trick_resale']
for c in cats:
    row = [c]
    for k in K:
        o = old[k]['share_of_new_income_incl_unexplained'].get(c); n = G['mix'][k]['share_of_new_income_incl_unexplained'][c]; x = G['mix'][k]['share_of_new_income_excluding_trick'].get(c)
        row += ['%.1f%%' % (100 * o[0]) if o else '-', '%.1f%% (%.1f-%.1f)' % (100 * n[0], 100 * n[1], 100 * n[2]), '%.1f%% (%.1f-%.1f)' % (100 * x[0], 100 * x[1], 100 * x[2]) if x else '-']
    L.append('| ' + ' | '.join(row) + ' |')
L += ['', 'Trick gold in the ledger: ascenders %d of %d new gold (%d clone, %d resale), near-ascenders %d of %d (%d clone, %d resale).' % (
      G['mix']['ascended']['gold']['trick'] + G['mix']['ascended']['gold']['trick_resale'], sum(G['mix']['ascended']['gold'][c] for c in cats), G['mix']['ascended']['gold']['trick'], G['mix']['ascended']['gold']['trick_resale'],
      G['mix']['near']['gold']['trick'] + G['mix']['near']['gold']['trick_resale'], sum(G['mix']['near']['gold'][c] for c in cats), G['mix']['near']['gold']['trick'], G['mix']['near']['gold']['trick_resale']), '',
 '### Protection money traceback (share of the price, each purchase weighted by its price)', '']
for k in K:
    L += ['**%s**' % N[k], '', '| subset | purchases | games | median offer | ordinary sale | trick (clone + resale) | share without trick: sale | vault | Ludios | monster drops | floor piles 1000+ | unexplained |', '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for sub in ('all', 'from_game_start', 'income_seen_at_least_half_price', 'confirmed_only'):
        s = G['protection'][k][sub]; a = s['share']; x = s['share_excluding_trick']
        L.append('| %s | %d | %d | %d | %.0f%% | %.0f%% | %.0f%% | %.0f%% | %.0f%% | %.0f%% | %.0f%% | %.0f%% |' % (sub, s['purchases'], s['games'], s['median_offer'], 100 * a['sale'][0], 100 * (a['trick'][0] + a['trick_resale'][0]), 100 * x['sale'][0], 100 * x['vault'][0], 100 * x['ludios'][0], 100 * x['monster_drop'][0], 100 * x['floor_pile_1000plus'][0], 100 * (x['unexplained_menu'][0] + x['unexplained_plain'][0] + x['unattributed'][0])))
    L.append('')
L += ['Old figures for comparison: protection money from shop sales 8%% (ascenders) and 11%% (near); early money (games recorded from turn 1) 39%% and 20%% from sales. Now: all purchases sale %.0f%% and %.0f%% plus trick %.0f%% and %.0f%%; early money sale %.0f%% and %.0f%% plus trick %.0f%% and %.0f%%.' % (
      100 * G['protection']['ascended']['all']['share']['sale'][0], 100 * G['protection']['near']['all']['share']['sale'][0],
      100 * (G['protection']['ascended']['all']['share']['trick'][0] + G['protection']['ascended']['all']['share']['trick_resale'][0]), 100 * (G['protection']['near']['all']['share']['trick'][0] + G['protection']['near']['all']['share']['trick_resale'][0]),
      100 * G['protection']['ascended']['from_game_start']['share']['sale'][0], 100 * G['protection']['near']['from_game_start']['share']['sale'][0],
      100 * (G['protection']['ascended']['from_game_start']['share']['trick'][0] + G['protection']['ascended']['from_game_start']['share']['trick_resale'][0]), 100 * (G['protection']['near']['from_game_start']['share']['trick'][0] + G['protection']['near']['from_game_start']['share']['trick_resale'][0])), '',
 '### How much of each trick account\'s protection money came from the trick', '', '(trick gold in income before the purchase, as a share of the price; income is cumulative, so this assumes the trick gold was spent on protection pro rata)', '',
 '| account | kind | purchases | offered | trick share of income before | est. trick gold in price |', '|---|---|---:|---:|---:|---:|']
agg = collections.defaultdict(lambda: [0, 0, 0.0, 0.0, 0.0])
for k in PR:
    for r in PR[k]:
        t = r['inc'].get('trick', 0) + r['inc'].get('trick_resale', 0)
        if t <= 0: continue
        a = agg[(r['game'], k)]; a[0] += 1; a[1] += r['offer']; a[2] += t / max(r['income_before'], 1) * r['offer']; a[3] += t; a[4] += r['income_before']
for (g, k), a in sorted(agg.items(), key=lambda z: -z[1][2]):
    L.append('| %s | %s | %d | %d | %.0f%% | %d |' % (g, k, a[0], a[1], 100 * a[2] / a[1], a[2]))
L += ['', 'Across all protection purchases: trick gold is about %d of %d offered by ascenders (%.1f%%) and %d of %d by near-ascenders (%.1f%%).' % (
      G['protection']['ascended']['all']['trick_gold_in_price'], G['protection']['ascended']['all']['offers_total'], 100.0 * G['protection']['ascended']['all']['trick_gold_in_price'] / G['protection']['ascended']['all']['offers_total'],
      G['protection']['near']['all']['trick_gold_in_price'], G['protection']['near']['all']['offers_total'], 100.0 * G['protection']['near']['all']['trick_gold_in_price'] / G['protection']['near']['all']['offers_total']), '']
open(D + '/shopgold2-detail.md', 'w').write('\n'.join(L))
print('\n'.join(L)[:200])
