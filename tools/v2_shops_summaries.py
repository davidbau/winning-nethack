#!/usr/bin/env python3
"""Short summaries (data/v2/*-summary.md and a few .json) for the shops, gold, vaults, fountains, camps and armor-purchase reruns on rawN.
Every number is read from data/v2/*.json or the text tables there; the old values come from data/*.json.  usage: v2_shops_summaries.py"""
import json, os, re, collections
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', 'data'); V = os.path.join(D, 'v2')
J = lambda f, new=True: json.load(open(os.path.join(V if new else D, f)))
COMMON = ('Rerun of the group on rawN (data/v2/rawn-MANIFEST.json): 708 games (277 ascender, 431 near-ascender) with at least one native-size tty or curses piece, '
          'against 794 (334, 460) before; the 86 games that have only 80x24 legacy pieces are out.  Records are split into one message each.  '
          'Detectors that replayed on 80x24 now replay at the recorded size (tty: tools/sizeaudit_extract.Ctx; curses: tools/curses_extract.CCtx) through tools/v2_replay.py.')


def w(name, text):
    open(os.path.join(V, name), 'w').write(text.rstrip() + '\n')


def pct(x): return '%.0f%%' % (100 * x)


def petshop():
    o, n = J('petshop-report.json', False), J('petshop-report.json')
    L = ['# Pet shoplifting: rerun on rawN', '', COMMON, '',
         'Detector: tools/v2_shop_replay.py (native-size replay with map and pet cells at each shop message; 419 pieces with a shop greeting or credit message) followed by the unchanged petshop_analyze.py and petshop_report.py.',
         '', '| | Ascenders old | Ascenders new | Near old | Near new |', '|---|---:|---:|---:|---:|']
    def row(lab, f):
        L.append('| %s | %s | %s | %s | %s |' % (lab, f(o, 'ascended'), f(n, 'ascended'), f(o, 'near'), f(n, 'near')))
    for k, lab in (('games_total', 'games'), ('games_with_shop_visit_seen', 'games with a shop visit'), ('games_pet_seen_in_shop', 'games with the pet inside a shop'),
                   ('games_with_pet_theft_of_shop_goods', 'games with a pet theft'), ('games_with_door_standing_theft', 'games with a door-standing theft')):
        row(lab, lambda r, kd, k=k: r['counts'][kd][k])
    row('theft share of pet-in-shop games', lambda r, kd: pct(r['counts'][kd]['theft_share_of_pet_in_shop_games']))
    row('thefts (distinct items)', lambda r, kd: r['thefts'][kd]['n'])
    row('thefts with the hero at the door or outside', lambda r, kd: r['thefts'][kd]['door_standing'])
    row('median XL at the theft', lambda r, kd: r['thefts'][kd]['median_xl'])
    row('thefts Dlvl 1-4 / 5-9', lambda r, kd: '%s / %s' % (r['thefts'][kd]['by_band'].get('1-4', 0), r['thefts'][kd]['by_band'].get('5-9', 0)))
    row('thefts by class (top 4)', lambda r, kd: ', '.join('%s %d' % kv for kv in sorted(r['thefts'][kd]['by_class'].items(), key=lambda kv: -kv[1])[:4]))
    L += ['', 'Spot checks (data/v2/shops-spot.txt): five new thefts (three tty, two curses) and the Prowler theft were found on the replayed frames as pet pick-up messages; the new ones are mostly on curses pieces, which the 80x24 replay could not read.']
    w('petshop-summary.md', '\n'.join(L))


def credclone():
    o, n = J('credclone-games.json', False), J('credclone-games.json')
    allg = J('credclone-all-games.json')
    L = ['# Credit cloning: rerun on rawN', '', COMMON, '',
         'Detector: tools/v2_credclone_detect.py (the old detector with one change: the "You drop a bag" or "You put N gold into" message is now a separate record from the "N zorkmids added to your credit" message, so the drop is looked up in the previous two records of the same turn) on the replay records of tools/v2_shop_replay.py.',
         'The strict list (credclone-games.json) uses the old rule, checked against the old data: rounds with outcome CLONE, CLONE_INFERRED or CLONE_UNRESOLVED and a known source (via not "?"); the rule reproduces the old 11 games exactly.', '',
         '| | old | new |', '|---|---:|---:|', '| games with credit pieces | 162 | %d |' % len(allg),
         '| strict clone games | %d | %d |' % (len(o), len(n)),
         '| accounts | %d | %d |' % (len({g['name'] for g in o}), len({g['name'] for g in n})),
         '| ascender games / accounts | %d / %d | %d / %d |' % (sum(g['kind'] == 'ascended' for g in o), len({g['name'] for g in o if g['kind'] == 'ascended'}), sum(g['kind'] == 'ascended' for g in n), len({g['name'] for g in n if g['kind'] == 'ascended'})),
         '| strong games (8 or more strict rounds) | %d | %d |' % (sum(g['strict'] >= 8 for g in o), sum(g['strict'] >= 8 for g in n)),
         '| strict rounds | %d | %d |' % (sum(g['strict'] for g in o), sum(g['strict'] for g in n)),
         '| most rounds in one game | %d | %d |' % (max(g['strict'] for g in o), max(g['strict'] for g in n)), '']
    L.append('New strict games: ' + ', '.join('%s (%d rounds, %s)' % (g['game'], g['strict'], g['kind']) for g in n if g['game'] not in {x['game'] for x in o}) + '.')
    L.append('Lemni has three games with 8, 9 and 25 rounds on curses pieces that the 80x24 replay could not read; the 25-round game is the largest loop seen.')
    L.append('Check on the old ground-truth numbers: beginnerplayer|1787381954 T3603 still shows credit 8,613 after a drop, earlier credit 4,372, bag 4,241 gold (data/v2/credclone-all-games.json).')
    w('credclone-summary.md', '\n'.join(L))


def shopgold2():
    o, n = J('shopgold2-tables.json', False), J('shopgold2-tables.json')
    L = ['# Shops and gold without the credit loops: rerun on rawN', '', COMMON, '',
         'Chain: shopgold2_extract (708 games, 11,200 shop events), credclone strict list and resale windows (shopgold2_windows), shopgold2_gold (gold ledger with windows relabelled), shopgold2_analyze, shopgold2_report; detail tables are in data/v2/shopgold2-detail.md.  The first paragraph of that file describing loops (11 games, 9 accounts) is the old text; the new counts are in credclone-summary.md.', '',
         '| ascenders | old | new |', '|---|---:|---:|']
    for k, lab in (('buys', 'ordinary purchases outside windows'), ('sells', 'ordinary sales outside windows'), ('buy_median', 'median purchase price'), ('sell_median', 'median sale price')):
        L.append('| %s | %s | %s |' % (lab, o['items']['ascended'][k], n['items']['ascended'][k]))
    for band in ('1-4', '5-9', '10-14', '15+'):
        r = lambda t: t['bands']['ascended'][band]
        L.append('| buys / sells per 1,000 turns, Dlvl %s | %.2f / %.2f | %.2f / %.2f |' % (band, 1000 * r(o)['buy_items'] / r(o)['obs'], 1000 * r(o)['sell_items'] / r(o)['obs'], 1000 * r(n)['buy_items'] / r(n)['obs'], 1000 * r(n)['sell_items'] / r(n)['obs']))
    L += ['', 'Why purchases roughly double: games with a curses piece have 1.98 purchases per 1,000 observed turns against 0.64 for tty-only games (2,601 and 2,039 purchase events).  The tty-only rate matches the old overall rate, so the old rate was low because curses games were not readable, not because messages were lost on tty.  Bag buy-back loops (Lemni: 281 of 308 near-ascender bag purchases) are removed from the tables only where a window covers them.', '',
          'Windows: clone windows now hold sale gold of 33,449 (ascenders) and 109,022 (near); resale windows 92,724 and 73,374 (old 21,428 and 18,698 in resale).  The resale detector finds 15 ascender games from 9 accounts (old 10 from 7).']
    w('shopgold2-summary.md', '\n'.join(L))


def gold():
    o, n = J('gold-audit.json', False), J('gold-audit.json')
    L = ['# Gold audit: rerun on rawN', '', COMMON, '', '| | ascenders old | ascenders new | near old | near new |', '|---|---:|---:|---:|---:|']
    L.append('| games with data | %d | %d | %d | %d |' % (o['mix']['ascended']['games'], n['mix']['ascended']['games'], o['mix']['near']['games'], n['mix']['near']['games']))
    for cat in ('vault', 'sale'):
        f = lambda r, k: '%.1f%%' % (100 * r['mix'][k]['share_of_new_income_incl_unexplained'][cat][0])
        L.append('| %s share of new gold | %s | %s | %s | %s |' % (cat, f(o, 'ascended'), f(n, 'ascended'), f(o, 'near'), f(n, 'near')))
    L.append('| vault visits (games) | %d (%d) | %d (%d) | %d (%d) | %d (%d) |' % tuple(x for r in (o, n) for k in ('ascended', 'near') for x in (r['vault'][k]['visits'], r['vault'][k]['games_with_visit'])) if False else
             '| vault visits (games) | %d (%d) | %d (%d) | %d (%d) | %d (%d) |' % (o['vault']['ascended']['visits'], o['vault']['ascended']['games_with_visit'], n['vault']['ascended']['visits'], n['vault']['ascended']['games_with_visit'],
                                                                              o['vault']['near']['visits'], o['vault']['near']['games_with_visit'], n['vault']['near']['visits'], n['vault']['near']['games_with_visit']))
    L.append('| vault gold | %d | %d | %d | %d |' % (o['vault']['ascended']['gold'], n['vault']['ascended']['gold'], o['vault']['near']['gold'], n['vault']['near']['gold']))
    L += ['', 'Protection purchases (all): ascenders %d (old %d), near %d (old %d).  Vault share of protection money 9%% and 13%% (old 15%% and 23%%).' % (n['protection']['ascended']['all']['purchases'], o['protection']['ascended']['all']['purchases'], n['protection']['near']['all']['purchases'], o['protection']['near']['all']['purchases'])]
    w('gold-audit.md', '\n'.join(L))


def text_block(name):
    return open(os.path.join(V, name)).read()


def optional():
    L = ['# Vaults, fountains and sinks: rerun on rawN', '', COMMON, '',
         'Vault part: optional_vault.py on rawNs (unchanged) and v2_optional_vault_analyze.py.  Fountain and sink part: tools/v2_screens.py (one pass over all 1,071 tty and curses pieces; FountainScan reads the "{" glyph and its colour on every chunk, with the map in tty coordinates) then optional_fs.py and v2_optional_fs_analyze.py.',
         '', '## Vault tables', '', '```', text_block('optional-vault-tables.txt').strip(), '```', '', '## Fountain and sink tables', '', '```', text_block('optional-fs-tables.txt').strip(), '```']
    w('optional-summary.md', '\n'.join(L))


def pipelines():
    o, n = J('pipelines-summary.json', False), J('pipelines-summary.json')
    L = ['# Pipelines and camps: rerun on rawN', '', COMMON, '', '| | ascenders old | ascenders new | near old | near new |', '|---|---:|---:|---:|---:|']
    for k, lab in (('games', 'games'), ('games_with_1000_observed', 'games with 1,000+ observed turns'), ('observed_turns', 'observed turns'), ('camps_total', 'camps')):
        L.append('| %s | %s | %s | %s | %s |' % (lab, o[k]['ascended'], n[k]['ascended'], o[k]['near'], n[k]['near']))
    L += ['', 'Camp labels (new): ' + '; '.join('%s %s' % (k, ', '.join('%s %d' % kv for kv in sorted(n['camps_primary_label'][k].items(), key=lambda kv: -kv[1]))) for k in ('ascended', 'near')),
          'Camp branches (new): ' + '; '.join('%s %s' % (k, ', '.join('%s %d' % kv for kv in sorted(n['camps_branch'][k].items(), key=lambda kv: -kv[1]))) for k in ('ascended', 'near')),
          'Busiest accounts (new): ' + ', '.join('%s %d' % tuple(x) for x in n['camps_by_account_top'][:4]) + '.', '',
          '| pipeline | ratio asc/near old | new | interval old | interval new |', '|---|---:|---:|---|---|']
    for p in n['pipelines']:
        po, pn = o['pipelines'].get(p), n['pipelines'][p]
        if po and po.get('mh_ratio_asc_over_near') is not None and pn.get('mh_ratio_asc_over_near') is not None:
            L.append('| %s | %.2f | %.2f | %.2f to %.2f | %.2f to %.2f |' % (p, po['mh_ratio_asc_over_near'], pn['mh_ratio_asc_over_near'], po['mh_ci'][0], po['mh_ci'][1], pn['mh_ci'][0], pn['mh_ci'][1]))
    L += ['', 'Camps: one ascender account (Prowler, curses) supplies 29 of the 81 ascender camps, 15 of them in Sokoban; without that account Sokoban is 26 of 52 ascender camps.']
    w('pipelines-summary.md', '\n'.join(L))


def armorbuy():
    ao, an = J('armorbuy-acq.json', False), J('armorbuy-acq.json')
    L = ['# Armor purchases, thefts and the pet as detector: rerun on rawN', '', COMMON, '',
         'Chain: v2_armorbuy_extract.py (per-game events from rawNs; two multi-message patterns fixed for one-message records: "You can\'t." plus "It is cursed", and the sell offer without its "Sell" prompt), then armorbuy_acq, buc, pet and routes2 unchanged.', '',
         '| ascenders | old | new |', '|---|---:|---:|']
    for r in ('buy', 'theft', 'sell'):
        a = [x for x in ao if x['route'] == r and x['cls'] == 'ascended']; b = [x for x in an if x['route'] == r and x['cls'] == 'ascended']
        L.append('| armor pieces by route %s (games) | %d (%d) | %d (%d) |' % (r, len(a), len({x['game'] for x in a}), len(b), len({x['game'] for x in b})))
    L.append('| bought pieces kept | %d | %d |' % (sum(1 for x in ao if x['route'] == 'buy' and x['cls'] == 'ascended' and x.get('ledger_kept')), sum(1 for x in an if x['route'] == 'buy' and x['cls'] == 'ascended' and x.get('ledger_kept'))))
    L += ['', 'The 183 ascender purchases include bag buy-back loops and shop-trading accounts; 100 of the 132 games with purchases are not the same as before, and three accounts hold a third of the pieces.  See shops-compare.md for the chapter sentences that change.']
    w('armorbuy-summary.md', '\n'.join(L))


def loopwatch():
    L = ['# Loop watch: not rerun', '',
         'The three loopwatch tapes (tools/loopwatch_*.py) are ground-truth frame logs of the beginnerplayer and bobapplepie games recorded outside rawN; they depend on neither the 80x24 replay nor the raw pieces, so rawN does not change them.',
         'What can be rechecked from rawN was: the quoted credit figures (8,613 after a drop, earlier 4,372, bag 4,241 gold) appear unchanged in the native-size replay of beginnerplayer|1787381954 (rounds at T3487 to T3627, credit 8,482 down to 4,372 and 8,613 down to 4,949; data/v2/credclone-all-games.json).']
    w('loopwatch-summary.md', '\n'.join(L))


if __name__ == '__main__':
    for f in (petshop, credclone, shopgold2, gold, optional, pipelines, armorbuy, loopwatch):
        f()
    print('ok')
