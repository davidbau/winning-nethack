#!/usr/bin/env python3
"""Write data/early-summary.md from early-analysis-min300.json plus per-account medians from the scans.
usage: early_report.py 'e0.jsonl,e1.jsonl,e2.jsonl' labels.json analysis.json OUT.md   (runs on quadro)"""
import sys, json, collections, statistics
scans = [json.loads(l) for f in sys.argv[1].split(',') for l in open(f)]
lab = {x[0].split('/')[-1]: x for x in json.load(open(sys.argv[2]))}
R = json.load(open(sys.argv[3]))
G = ['ascended', 'other']
WIN = {'0-2k': [0], '0-5k': [0, 1], '5-10k': [2], '10-15k': [3], '0-15k': [0, 1, 2, 3]}
acc = {g: collections.defaultdict(lambda: {'t': collections.Counter(), 'c': collections.defaultdict(collections.Counter)}) for g in G}
for s in scans:
    L = lab.get(s['file'])
    if not L or L[1] not in G: continue
    a = acc[L[1]][L[2]]
    for k, v in s['turns'].items(): a['t'][int(k.split('|')[0])] += v
    for k, d in s['cnt'].items():
        for kb, v in d.items(): a['c'][k][int(kb.split('|')[0])] += v
GOOD = ['travel', 'farlook', 'apply_prompt', 'overview', 'callmon', 'swap', 'twoweap_on', 'multishot', 'count', 'pickup_menu', 'pray_begin',
        'shop_enter', 'bought', 'sold', 'corpse_eat', 'hungry_msg', 'weak_msg', 'faint_msg', 'find_hidden', 'dig', 'engrave_dust', 'fountain_dip',
        'altar_look', 'offer', 'holy_altar', 'hw_dip', 'marker_write', 'temple', 'izchak', 'petdeath', 'autopickup_toggle', 'annotate']
def med_rate(g, k, ws, mint=300):
    rs = []
    for a in acc[g].values():
        t = sum(a['t'][w] for w in ws)
        if t >= mint: rs.append(1000 * sum(a['c'][k][w] for w in ws) / t)
    rs.sort(); return (statistics.median(rs), len(rs)) if rs else (None, 0)
def f(x, d=2): return '-' if x is None else ('%.' + str(d) + 'f') % x
o = []
o.append('# The first 15,000 turns: ascenders against ordinary games\n')
o.append('Ordinary = games of 5,000+ turns that ended above Dlvl 20 without entering Gehennom (240 accounts with pieces starting before turn 15,000). Ascenders: 75 accounts have a piece that starts before turn 15,000, but their pieces are mostly short late starts.\n')
o.append('**The sample rule is not met.** Only 16 ascender accounts have 300 or more observed turns in the 0 to 5,000 window (17 at 200, 16 at 1,000); 12 in 5,000 to 10,000; 10 in 10,000 to 15,000. The rule asks for 30. Everything below is read at 300 observed turns and the ascender n is shown. Treat it as direction, not rates. Intervals are 5th to 95th percentile of account resamples and are wide.\n')
o.append('Detectors infer commands from screens. Unreliable ones are left out of the rankings: `kick` (the "In what direction?" prompt is shared by many commands), `eat_done` (matches "You finish your prayer"), `pray_good` (matches "You feel much better"), `gray_see` and `gray_pick` (match inventory listings), `elb_read` (matches stepping on an engraving), `engrave_elb` (the typed text is often split by cursor moves, so Elbereth is undercounted; use `engrave_dust`, all engrave prompts), `fountain_quaff` (counts the prompt, answered or not), `shop_enter` (includes zoos and other "Welcome to" rooms).\n')
o.append('## Accounts per window\n')
o.append('| Window | Ascender accounts | Ordinary accounts |\n|---|---|---|')
for wn in WIN: o.append('| %s | %d | %d |' % (wn, *R['rates'][wn]['n_acc']))
o.append('\nAt a threshold of 1,000 observed turns: ' + '; '.join('%s %s' % (wn, v) for wn, v in R['acc_by_threshold']['1000'].items()) + '.\n')
S = R['surv']
o.append('## Survivorship\n')
o.append('| | Ascenders | Ordinary |\n|---|---|---|')
o.append('| Games with a result row | %d | %d |' % (S['ascended']['games_with_xlog'], S['other']['games_with_xlog']))
o.append('| Median game length (turns) | %s | %s |' % (f(S['ascended']['median_turns'], 0), f(S['other']['median_turns'], 0)))
for c in ('2000', '5000', '10000', '15000'):
    o.append('| Share still alive at %s | %.0f%% | %.0f%% |' % (c, 100 * S['ascended']['alive'][c], 100 * S['other']['alive'][c]))
for c in ('2000', '5000', '10000', '15000'):
    o.append('| Pieces recorded from the start that cover turn %s | %d | %d |' % (c, S['ascended']['from_start_pieces_covering'][c], S['other']['from_start_pieces_covering'][c]))
o.append('\nThe ordinary group is defined as 5,000+ turns, so 100% are alive at 5,000 by construction; only 31% reach 10,000 and 10% reach 15,000. Ordinary games compared at 10,000 and 15,000 are the survivors (the strongest 10 to 30% of the ordinary group), which makes the later windows a conservative contrast. The ascender games with a result row are 36 (97% alive; one ascender game is shorter than 15,000 turns).\n')
o.append('## Pace at 2,000, 5,000, 10,000 and 15,000 turns (median, quartiles, n games observed at that turn)\n')
o.append('| Turn | Group | XL | max HP | AC | max Dlvl (from-start pieces) |\n|---|---|---|---|---|---|')
for c in ('2000', '5000', '10000', '15000'):
    for g, nm in (('ascended', 'ascender'), ('other', 'ordinary')):
        p = R['pace'][g][c]
        def m(x): return '-' if not x else '%s (%s-%s) n=%d' % (f(x[0], 0 if x[0] == int(x[0]) else 1), f(x[1], 0), f(x[2], 0), x[3])
        o.append('| %s | %s | %s | %s | %s | %s |' % (c, nm, m(p['XL']), m(p['maxHP']), m(p['AC']), m(p['maxDlvl_fromstart'])))
o.append('\nAscenders are one level ahead at 2,000 turns (XL 5 against 4) and have 13 more max HP and 4 points better AC; at 5,000 the XL is the same (7) and the AC gap is 2.5; at 10,000 and 15,000 the XL is 9 and 10 against 9 and 9, max HP 80 and 88 against 62 and 61, AC -3 and -4 against -1 and +1, and max Dlvl 10.5 against 8 at 10,000. Ascender n at 10,000 and 15,000 is 17 to 18 games from 10 accounts.\n')
o.append('## Milestones reached by the cutoff (games recorded from the start that cover the cutoff)\n')
o.append('Share of games that show the event by that turn; "x/n (accounts)". Ascender n is 22, 11 and 6.\n')
o.append('| Milestone | 5,000 asc | 5,000 ord | 10,000 asc | 10,000 ord | 15,000 asc | 15,000 ord |\n|---|---|---|---|---|---|---|')
M = R['miles']
for m in M['5000']:
    cells = []
    for c in ('5000', '10000', '15000'):
        for g in G:
            ok, n, na = M[c][m][g]
            cells.append('%d/%d (%.0f%%)' % (ok, n, 100 * ok / n) if n else '-')
    o.append('| %s | %s |' % (m, ' | '.join(cells)))
o.append('\nThe by-turn milestones Mines entry, Sokoban entry and prize are not visible on screen as messages. Share of games that ever reached them, among games lasting at least the cutoff (end-of-game achievement flags, so not by-cutoff):\n')
o.append('| Games lasting at least | Group | n | Mines | Minetown | Sokoban | Soko prize | Mines luckstone | Temple |\n|---|---|---|---|---|---|---|---|---|')
A = R['ach_end']
for c in ('5000', '10000', '15000'):
    for g, nm in (('ascended', 'ascender'), ('other', 'ordinary')):
        a = A[g][c]
        o.append('| %s | %s | %d | %.0f%% | %.0f%% | %.0f%% | %.0f%% | %.0f%% | %.0f%% |' % (c, nm, a['n'], *[100 * a[k] for k in ('entered_the_gnomish_mines', 'entered_mine_town', 'entered_sokoban', 'obtained_the_sokoban_prize', 'obtained_the_luckstone_from_the_mines', 'entered_a_temple')]))
o.append('\nAmong ordinary games that last 15,000 turns, 79% enter Sokoban and 33% finish it, against 100% and 83% for ascenders; Sokoban entry and prize are what separates them most.\n')
for wn in ('0-5k', '5-10k', '10-15k', '0-15k'):
    v = R['rates'][wn]
    o.append('## Rates per 1,000 observed turns, %s (ascender n=%d accounts, ordinary n=%d)\n' % (wn, *v['n_acc']))
    o.append('Pooled rate, per-account median, share of accounts using it, ratio of pooled rates with 90% interval. Sorted by ratio; * = interval excludes 1.\n')
    o.append('| Signal | Asc pooled (events) | Ord pooled (events) | Asc median | Ord median | Share asc / ord | Ratio [90%] |\n|---|---|---|---|---|---|---|')
    rows = [(k, v['rows'][k]) for k in GOOD if k in v['rows'] and v['rows'][k]['ratio'] is not None]
    rows.sort(key=lambda kd: -kd[1]['ratio'])
    for k, d in rows:
        ci = d['ci']; star = '*' if ci and (ci[0] > 1 or ci[1] < 1) else ''
        ma = med_rate('ascended', k, WIN[wn]); mo = med_rate('other', k, WIN[wn])
        o.append('| %s | %s (%d) | %s (%d) | %s | %s | %.0f%% / %.0f%% | %s [%s-%s]%s |' % (k, f(d['asc'][0]), d['asc'][1], f(d['ord'][0]), d['ord'][1], f(ma[0]), f(mo[0]), 100 * d['share'][0], 100 * d['share'][1], f(d['ratio'], 1), f(ci[0], 1) if ci else '-', f(ci[1], 1) if ci else '-', star))
    o.append('')
o.append('## By Dlvl band, 0 to 15,000 turns (ratio of pooled rates, ascender / ordinary)\n')
for b, v in R['band'].items():
    o.append('- Dlvl %s: ascender n=%d, ordinary n=%d accounts' % (b, *v['n_acc']))
o.append('')
for b, v in R['band'].items():
    if not v['rows']: continue
    o.append('Dlvl %s: ' % b + '; '.join('%s %s' % (k, f(v['rows'][k]['ratio'], 1)) for k in ('travel', 'farlook', 'swap', 'overview', 'callmon', 'shop_enter', 'bought', 'engrave_dust', 'pray_begin', 'corpse_eat') if k in v['rows'] and v['rows'][k]['ratio'] is not None))
o.append('')
P = R['prayer']
o.append('## Prayer and food\n')
o.append('| | Ascenders | Ordinary |\n|---|---|---|')
o.append('| First prayer turn (from-start pieces), median (quartiles), n | %s | %s |' % tuple('%s (%s-%s) n=%d' % (f(P[g]['first_turn'][0], 0), f(P[g]['first_turn'][1], 0), f(P[g]['first_turn'][2], 0), P[g]['first_turn'][3]) for g in G))
o.append('| First prayer Dlvl, median | %s | %s |' % tuple(f(P[g]['first_Dlvl'][0], 0) for g in G))
o.append('| HP fraction at the first prayer, median | %s | %s |' % tuple(f(P[g]['first_hp_frac'][0]) for g in G))
o.append('| Prayers in the first 15,000 turns | %d | %d |' % tuple(P[g]['prayers_in_15k'] for g in G))
o.append('| Prayers at low HP (under 1/7 or under 6) | %.0f%% | %.0f%% |' % tuple(100 * P[g]['low_hp_share'] for g in G))
o.append('| Prayers within 1,500 turns after "beginning to feel weak" | %.0f%% | %.0f%% |' % tuple(100 * P[g]['weak_share'] for g in G))
o.append('\nOrdinary players pray at low HP (12%) and when Weak (13%) three to eight times as often as ascenders (4% and 2%): the prayers that ascenders make are mostly not emergencies (the water-on-altar prayer is one of them); the "faint" message is 40 times less common for ascenders (0.01 against 0.42 per 1,000 turns, interval excludes 1 in every window).\n')
o.append('Corpses eaten (top, both groups): ' + '; '.join('%s %s' % (g, ', '.join('%s %d' % (n, c) for n, c in R['corpses'][g][:8])) for g in G) + '.\n')
Rr = R['roles']
o.append('## Role mix\n')
for g, nm in (('ascended', 'Ascender accounts'), ('other', 'Ordinary accounts')):
    o.append('- %s (role): %s' % (nm, ', '.join('%s %d' % (r, n) for r, n in Rr[g]['role_accounts'])))
    o.append('  Race (games): %s. Alignment (games): %s.' % (', '.join('%s %d' % tuple(x) for x in Rr[g]['race_games']), ', '.join('%s %d' % tuple(x) for x in Rr[g]['align_games'])))
o.append('\nAscender pieces here are Wizard and Tourist heavy (26 of 75 accounts), Valkyrie 10, no Dwarvish players. Ordinary accounts: Wizard 68, Valkyrie 41, and 84 dwarvish games. Role-matched contrasts (accounts with at least 8 per group, 300+ observed turns):\n')
for role, d in R['byrole'].items():
    for wn, v in d.items():
        o.append('- %s %s (n=%d asc, %d ord): ' % (role, wn, *v['n_acc']) + '; '.join('%s %s vs %s' % (k, f(v[k][0], 1), f(v[k][1], 1)) for k in ('travel', 'farlook', 'swap', 'pray_begin', 'engrave_dust', 'kill')))
if not R['byrole']: o.append('No role has 8 or more accounts in both groups.')
o.append('\n## Early deaths (xlog, survivorship-biased)\n')
D = R['deaths']
for g, v in D.items():
    o.append('- %s: %d games, %d under 5,000 turns. Top endings: %s.' % (g, v['games_total'], v['games_lt5000'], ', '.join('%s %d' % (n, c) for n, c in v['top'][:10])))
o.append('\nThese are all games by the accounts (not the recorded pieces). Most early endings are quits and escapes; the killers are Mines dwellers (dwarf, gnome, gnome lord, rothe), small mimics, giant bats and sewer rats. The recorded ordinary group has no early deaths by construction.\n')
open(sys.argv[4], 'w').write('\n'.join(o))
