#!/usr/bin/env python3
"""Write data/enchant-armor.md from data/enchant-armor.json.
usage: enchant_armor_report.py data/enchant-armor.json data/enchant-armor.md"""
import json, sys

d = json.load(open(sys.argv[1]))
G = ('ascended', 'near', 'ordinary')
NAME = {'ascended': 'ascenders', 'near': 'near-ascenders', 'ordinary': 'ordinary play'}
SL = ('cloak', 'body', 'shirt', 'helm', 'gloves', 'boots', 'shield')
o = []
w = o.append


def pc(x, n=0):
    return '-' if x is None else ('%.' + str(n) + 'f%%') % (100 * x)


def ci(c, n=0):
    return '' if not c else ' (%s to %s)' % (pc(c[0], n), pc(c[1], n))


w('# Enchant armor, erodeproofing and grease: ascenders against ordinary play\n')
w('Built from message scans of NAO recordings (`tools/enchant_armor_*.py`), checked against NetHack 5.0 C (read.c seffect_enchant_armor, '
  'seffect_destroy_armor, do_wear.c some_armor, apply.c use_grease, mhitu.c u_slip_free, write.c, mkobj.c). Weighting is by account '
  '(mean over accounts of the account mean); pooled values are in data/enchant-armor.json. Intervals are 90% bootstrap over accounts.\n')
w('## Sample\n')
w('| group | games | accounts | covered turns | games with 80%+ of turns recorded | games recorded from the start |')
w('|---|---|---|---|---|---|')
for g in G:
    c = d['cohort'][g]
    w('| %s | %d | %d | %s | %d | %d |' % (NAME[g], c['games'], c['accounts'], format(c['covered_turns'], ','), c['games_frac80'], c['games_from_start']))
w('\nThe recordings are fragments. Ascenders: on average 13% of each game is recorded, only 12 games have 80%+. So per-game counts '
  '(reads per game, order within a game) are not available for ascenders; rates are per 10,000 recorded turns. Ordinary play is 69% recorded. '
  'Dumplogs (end of game) exist for 318 ascender and 358 near-ascender games, none for ordinary games.\n')

w('## What the C source says (5.0, differs from 3.4.3/3.6)\n')
w('- Target: some_armor() takes the cloak, else body armor, else shirt; then helm, gloves, boots, shield each replace it with chance 1/4 if worn. '
  'All worn: cloak 32%, helm 11%, gloves 14%, boots 19%, shield 25% (no shield: cloak 42%). Shirt only if no cloak and no body armor.')
w('- Gain: s = (4 - spe) / 2 (C truncation), +1 if the armor is not magic, +1 if elven, +1 if the scroll is blessed; s <= 0 gives 0 '
  '(or 1 with chance 1/spe when spe > 0), otherwise rnd(s). Message "for a moment" means gain 1 (or 0 with "violently"), "for a while" gain 2+. '
  'The "glows for a while = blessed" rule of older versions does not hold: an uncursed scroll gives 2 or 3 on plain armor at +0.')
w('- Above +3 (+5 elven) the armor evaporates with chance (spe-1)/spe. Blessed scroll also blesses the armor.')
w('- At +3 on magic armor an uncursed scroll gives 0 with chance 2/3; a blessed one always gives exactly 1. This is why +4 is the usual stop.')
w('- Confused read of enchant armor: "covered by a shimmering golden shield" sets erodeproof (cursed: "mottled black glow" removes it). Confused '
  'destroy armor: "glows purple for a moment", erodeproofs only if the scroll is cursed. Both work on any armor, including dragon scale mail.')
w('- Grease: "You cover your X with a thick layer of grease." Protects against hug and wrap attacks (u_slip_free: cloak, else body armor, else shirt; '
  'mind flayer tentacles use the helm), but not engulfing. Half the time the grease then wears off. Also blocks erosion (50% dissolves).')
w('- Random generation: 1% of damageable armor is erodeproof, 0.1% greased. Written scrolls are blessed when marker + paper have a positive sum and none negative.\n')

w('## 1. Blessed against not blessed\n')
w('### How often scrolls are read (reads per 10,000 recorded turns, pooled / account-weighted)\n')
w('| turn window | ascenders | near | ordinary |\n|---|---|---|---|')
for k in ('0-3000', '3000-10000', '10000-30000', '30000-10000000', '0-10000000'):
    row = []
    for g in G:
        v = d['rates'][g]['reads'][k]
        row.append('%s / %s (%s games)' % (v.get('per10k_pooled', '-'), v.get('per10k_acct', '-'), v.get('n_games')))
    w('| %s | %s |' % (k.replace('10000000', 'end'), ' | '.join(row)))
w('\nAscenders read about 0.6 per 10k turns early (like ordinary play) and about 7 per 10k after turn 30,000: ten times the ordinary rate.\n')
w('### Gain per read, against what uncursed and blessed scrolls would give on the same pieces\n')
w('Reads whose enchantment before is confirmed by the next inventory text. Expected values use each piece\'s magic flag and the 5.0 formula.\n')
w('| enchantment before | group | reads (accounts) | observed mean gain | all uncursed | all blessed |\n|---|---|---|---|---|---|')
for g in G:
    for k, v in d['gain'][g]['observed_vs_expected'].items():
        if v['reads'] >= 5:
            w('| %s | %s | %d (%d) | %s | %s | %s |' % (k, NAME[g], v['reads'], v['accounts'], v['observed'], v['expected_all_uncursed'], v['expected_all_blessed']))
w('')
w('### Share of reads that were blessed\n')
w('| group | reads | certain (gain beyond what uncursed can give) | any evidence (certain, holy-water dip, inventory row, altar flash) | maximum-likelihood share blessed (n confirmed reads) | same, enchantment +0 to +2 |\n|---|---|---|---|---|---|')
for g in G:
    b = d['blessed'][g]
    w('| %s | %d | %s | %s | %s%s (%d) | %s (%d) |' % (NAME[g], b['reads'], pc(b['certain_blessed_share']), pc(b['any_evidence_blessed_share']),
                                                  pc(b['em_share']), ci(b['em_ci90']), b['em_n'], pc(b['em_low_0to2']), b['em_low_n']))
w('\nNear-ascender numbers rest on 13 confirmed reads: too few. At +3, %d of %d ascender reads gained 1 or more (a blessed scroll always does on magic armor); '
  'ordinary play %d of %d.\n' % (d['blessed']['ascended']['at_spe3']['gain_ge1'], d['blessed']['ascended']['at_spe3']['reads'],
                                 d['blessed']['ordinary']['at_spe3']['gain_ge1'], d['blessed']['ordinary']['at_spe3']['reads']))
w('### Blessing the scrolls first\n')
w('| group | holy-water dips of enchant armor scrolls per 10k turns | games with one (all games) | games with one, 10k+ recorded turns | marker write prompts for enchant armor per 10k |\n|---|---|---|---|---|')
for g in G:
    x = d['dips'][g]
    w('| %s | %s (%s scrolls) | %s | %s | %s |' % (NAME[g], x['dip_events_ea'].get('per10k_pooled'), x['scrolls_dipped_ea'].get('per10k_pooled'),
                                                pc(x['games_with_dip_ea']['share_acct'], 1), pc(x['games_with_dip_ea_late_cov']['share_acct']),
                                                x['write_prompts_ea'].get('per10k_pooled')))
w('\nAscenders also dip blank paper (%s per 10k turns) before writing. No amber (unholy) dips of these scrolls were seen. '
  'Many ascender scrolls are written with a magic marker, and a dip of the blank paper blesses what is written.\n' % d['dips']['ascended']['dip_events_blank_paper'].get('per10k_pooled'))
w('### Safe or risky\n')
w('| group | reads with enchantment known | at +0..+3 | at +4 or more (strict: not chained, not elven) | evaporations seen |\n|---|---|---|---|---|')
for g in G:
    x = d['gain'][g]
    w('| %s | %d | %d | %d (%d evaporated) | %d |' % (NAME[g], x['spe_known'], x['safe_0to3'], x['risk_strict']['reads'], x['risk_strict']['evaporated'], x['evaporated']))
w('\nMost reads are on pieces at +0 to +3. Ascender reads recorded as starting at +4 or more (35, mostly a cloak of magic resistance) cannot be reconciled '
  'with the evaporation rule (75% loss at +4); the logs show repeated take-off and put-on cycles around them, so I treat those pre-read values as unreliable.\n')
w('### Confused reads for erodeproofing\n')
w('| group | golden-shield reads (enchant armor) | purple glows (confused destroy armor) | share of all armor-scroll reads | games with either | median turn / Dlvl / XL of golden reads |\n|---|---|---|---|---|---|')
for g in G:
    c = d['confused'][g]
    tot = d['gain'][g]['reads'] + c['conf_reads'] + c['purple_destroy_armor_confused']
    w('| %s | %d | %d | %s | %d | %s / %s / %s |' % (NAME[g], c['conf_reads'], c['purple_destroy_armor_confused'],
                                                    pc((c['conf_reads'] + c['purple_destroy_armor_confused']) / tot), c['games_with_conf'] + c['games_with_purple'],
                                                    c['T_median'], c['dlvl_median'], c['xl_median']))
w('')

w('## 2. Slot order\n')
w('### Which slot gets the read (ascenders: all reads with a slot)\n')
w('| slot | ascender reads | share of reads (account-weighted) | sessions (reads per session) | blessed-evidence reads | near reads | ordinary reads |\n|---|---|---|---|---|---|---|')
a = d['slots']['ascended']
for s in SL:
    se = d['order']['ascended']['sessions'].get(s, {})
    be = a['blessed_evidence_by_slot'].get(s, [0, 0])
    w('| %s | %d | %s | %s (%s) | %d of %d | %d | %d |' % (s, a['by_slot'][s], pc(a['share_acct'][s]), se.get('sessions', '-'), se.get('reads_per_session_mean', '-'),
                                                      be[0], be[1], d['slots']['near']['by_slot'][s], d['slots']['ordinary']['by_slot'][s]))
w('\nOnly %d ascender accounts contribute reads with a slot. A session is consecutive reads of one slot within 80 turns.\n' % a['n_accounts'])
w('### First read, second read (games with any ascender read seen; from-start games in brackets)\n')
oa = d['order']['ascended']
for lab, key in (('first read', 'first'), ('second read', 'second'), ('first read with blessed evidence', 'first_blessed_class_read')):
    w('- %s: all %s [from start %s]' % (lab, json.dumps(oa['all'][key]), json.dumps(oa['from_start'][key])))
w('- games: %d (%d accounts); from start: %d (%d accounts); ordinary first read: %s' % (oa['all']['games'], oa['all']['accounts'], oa['from_start']['games'],
                                                                                  oa['from_start']['accounts'], json.dumps(d['order']['ordinary']['all']['first'])))
w('\n### Enchantment of the worn piece by slot over time (ascenders; mean enchantment, share at +4 or more; games)\n')
w('| window | ' + ' | '.join(SL) + ' |\n|---|' + '---|' * len(SL))
for k, v in d['profile']['ascended'].items():
    w('| %s | ' % k + ' | '.join('%s, %s (%d)' % (v[s]['mean_acct'], pc(v[s]['share_ge4']), v[s]['n_games']) for s in SL) + ' |')
w('\nThis is the most robust evidence on order, because it needs inventory rows, not whole games: helm and shirt reach +4 first, then body armor and gloves, '
  'cloak and boots last. Pairwise first-read comparisons inside games (data/enchant-armor.json, order.pairwise_first_read) agree only loosely '
  '(helm before gloves 76%, boots before body 75%), from 5 to 25 games per pair.\n')
w('### Do they strip to a single piece\n')
w('| group | reads | take-off in 60 turns before | 4+ different slots taken off | put-on in 150 turns after | reads with only the target worn (of reads with a known worn set) |\n|---|---|---|---|---|---|')
for g in G:
    s = d['strip'][g]
    n4 = sum(c for k, c in s['n_takeoffs_hist'] if k >= 4)
    w('| %s | %d | %s | %s | %s | %d of %d |' % (NAME[g], s['reads'], pc(s['with_takeoff_60_before'] / s['reads']), pc(n4 / s['reads']),
                                              pc(s['with_wear_150_after'] / s['reads']), s['single_piece_worn_of_known'], s['known']))
w('\nAscenders strip: 98%% of reads follow a take-off, 72%% follow take-offs of five or more slots, and %d of %d body or shirt reads follow a cloak take-off. '
  'Ordinary players mostly read dressed: %d of %d have no take-off, and the cloak gets %d of %d reads when worn (random expectation %s).\n'
  % (d['strip']['ascended']['body_or_shirt_with_cloak_off_before'], d['strip']['ascended']['body_or_shirt_reads'],
     d['strip']['ordinary']['n_takeoffs_hist'][0][1], d['strip']['ordinary']['reads'], d['strip']['ordinary']['cloak_worn_target_cloak'],
     d['strip']['ordinary']['cloak_worn_known'], d['strip']['ordinary']['cloak_worn_target_nocloak_expected_random']))
w('Reasons seen in the numbers: plain (non-magic) pieces gain more per scroll (shirt %s, plain helm %s, against magic helm %s, magic boots %s, magic gloves %s, '
  'DSM body %s mean gain), so scrolls go first where they pay most; body armor and shirt need the cloak (and body armor) removed; the +3 to +4 step on magic '
  'pieces needs a blessed scroll.\n' % tuple(a['mean_gain_by_slot_magic'][k][0] for k in ('shirt/plain', 'helm/plain', 'helm/magic', 'boots/magic', 'gloves/magic', 'body/magic')))

w('## 3. Erodeproofing\n')
w('### Worn pieces at the end (dumplogs)\n')
w('| measure | ascenders | near-ascenders |\n|---|---|---|')
for lab, k in (('proofed, all worn pieces', 'proof_all_pieces'), ('proofed, damageable pieces', 'proof_damageable'), ('proofed, non-damageable (DSM, mithril, silver)', 'proof_non_damageable'),
               ('eroded (rusty etc.), damageable', 'eroded_damageable'), ('games with at least one proofed damageable piece', 'games_any_proof_dmg'),
               ('games with every damageable piece proofed', 'games_all_dmg_proof'), ('worn pieces blessed', 'blessed_all')):
    w('| %s | %s%s | %s%s |' % (lab, pc(d['end']['asc'][k]['share_acct']), ci(d['end']['asc'][k]['ci90']), pc(d['end']['near'][k]['share_acct']), ci(d['end']['near'][k]['ci90'])))
w('\nAscenders: %d games, %d accounts, %d pieces; near-ascenders: %d games, %d accounts, %d pieces. From recordings (what is shown on screen, ordinary play included): '
  'ordinary proofed damageable pieces %s, ascenders %s, near %s. Ordinary figures understate (the flag shows only once learned).\n'
  % (d['end']['asc']['games'], d['end']['asc']['accounts'], d['end']['asc']['pieces'], d['end']['near']['games'], d['end']['near']['accounts'], d['end']['near']['pieces'],
     pc(d['visible_end']['ordinary']['proof_dmg']['share_acct']), pc(d['visible_end']['ascended']['proof_dmg']['share_acct']), pc(d['visible_end']['near']['proof_dmg']['share_acct'])))
w('| slot | ascender proofed (damageable) | near proofed | ascender blessed | ascender mean enchantment |\n|---|---|---|---|---|')
for s in SL:
    x = d['end']['asc']['by_slot'][s]; y = d['end']['near']['by_slot'][s]
    w('| %s | %s (%d) | %s (%d) | %s | %s |' % (s, pc(x['proof_dmg_share_acct']), x['damageable'], pc(y['proof_dmg_share_acct']), y['damageable'], pc(x['blessed_share_acct']), x['mean_ench']))
w('\nFinal enchantment: ascenders\' magic pieces end at +4 in %s of cases (+5 or more %s); plain pieces +4 in %s and +5 or more in %s. Near-ascenders: magic %s at +4, plain %s at +5 or more.\n'
  % (pc(d['end']['asc']['final_ench_by_magic']['magic']['share_eq4']), pc(d['end']['asc']['final_ench_by_magic']['magic']['share_ge5']),
     pc(d['end']['asc']['final_ench_by_magic']['plain']['share_eq4']), pc(d['end']['asc']['final_ench_by_magic']['plain']['share_ge5']),
     pc(d['end']['near']['final_ench_by_magic']['magic']['share_eq4']), pc(d['end']['near']['final_ench_by_magic']['plain']['share_ge5'])))
w('### How it was obtained (transformations seen: a piece shown unmarked, later marked, inside 3,000 turns)\n')
for g in G:
    w('- %s: %s; median turn of the cause %s' % (NAME[g], json.dumps({k: v for k, v in d['origin'][g]['transformations'].items() if k.startswith('proof')}), d['origin'][g]['cause_T_median'].get('proof/T')))
w('\nAscenders: proofing came from a confused enchant armor read (golden shield) and a confused destroy armor read (purple glow) in about equal parts, '
  'at median turn about 43,000, Dlvl 10, XL 17. Wishes were not seen as a source of proofing (arrivals of marked armor within 12 turns of a wish prompt: %s). '
  'Purple glows were never followed by a loss of proofing, so those scrolls were cursed.\n' % json.dumps(d['origin']['ascended']['arrivals_with_mark']))

w('## 4. Grease\n')
w('| measure | ascenders | near-ascenders |\n|---|---|---|')
for lab, k in (('greased, all worn pieces (dumplog)', 'greased_all'), ('games with at least one greased piece', 'games_any_grease'), ('games with greased cloak (of those wearing one)', 'games_cloak_greased')):
    w('| %s | %s%s | %s%s |' % (lab, pc(d['end']['asc'][k]['share_acct']), ci(d['end']['asc'][k]['ci90']), pc(d['end']['near'][k]['share_acct']), ci(d['end']['near'][k]['ci90'])))
w('| greased pieces seen on screen (ordinary %s) | %s | %s |' % (pc(d['visible_end']['ordinary']['greased_all']['share_acct'], 1), pc(d['visible_end']['ascended']['greased_all']['share_acct']), pc(d['visible_end']['near']['greased_all']['share_acct'])))
w('\n| slot | ascender greased | near greased |\n|---|---|---|')
for s in SL:
    w('| %s | %s | %s |' % (s, pc(d['end']['asc']['by_slot'][s]['greased_share_acct']), pc(d['end']['near']['by_slot'][s]['greased_share_acct'])))
w('\n### Applying grease and whether it works (recorded turns)\n')
w('| group | grease applications on armor | games | by slot | median turn / Dlvl / XL | "slips off / cannot hold onto" messages | games | grease wears off |\n|---|---|---|---|---|---|---|---|')
for g in G:
    x = d['grease'][g]
    w('| %s | %d | %d | %s | %s / %s / %s | %d | %d | %d |' % (NAME[g], x['applications_armor'], x['games_with_armor_grease'], json.dumps(x['by_slot']), x['T_median'], x['dlvl_median'], x['xl_median'],
                                                         x['slip_events'], x['games_with_slip'], x['grease_off_events']))
w('\nHelm and cloak are the pieces greased most (the cloak against hugs and wraps, the helm against mind flayers); the protection fired %d times in %d ascender games. '
  'Grease comes from applying a can of grease (%d ascender applications), wishes (%d armor arrivals within 12 turns of a wish prompt) or found/other.\n'
  % (d['grease']['ascended']['slip_events'], d['grease']['ascended']['games_with_slip'], d['grease']['ascended']['applications_armor'],
     d['origin']['ascended']['arrivals_with_mark'].get('wish/-/greased', 0)))

w('## Caveats\n')
w('- Survivorship: ascenders are survivors and strong players; a gap to ordinary play mixes skill, resources (marker, holy water, wishes) and time.')
w('- Fragments: ascenders have 13% of their turns recorded, concentrated late in the game for many. Rates per recorded turn, not per game. Order inside a game is partial.')
w('- BUC is inferred: gain statistics (maximum likelihood), holy-water dips, inventory rows and altar flashes. The shares are estimates, not counts.')
w('- Enchantment before a read comes from the last inventory text of the same piece in the same recorded stretch; swaps and spare copies break it (see risky reads).')
w('- Ordinary proofing and grease come from on-screen rows; proofing shows only once known to the player.')
w('- Two readers (ttyrec text, rawN tables) agree on counts (230 and 223 glow events in overlapping stretches); duplicates are merged within 3 turns across readers.')
w('- Dumplog classes: near = not ascended and Medusa defeated, Gehennom entered or depth 20+.\n')
w('## Rerun\n')
w('```\npython3 tools/enchant_armor_table.py nethack-c/upstream/include/objects.h data/enchant-armor-table.json\n'
  'python3 tools/enchant_armor_plan.py XLOG RAWN_DIR AC_PLAN2.json PLAN.json\n'
  'python3 tools/enchant_armor_scan.py OUT.jsonl PLAN.json SHARD 28   # once per shard, resumable\n'
  'python3 tools/enchant_armor_end.py DUMPLOGS XLOG data/enchant-scan/end.json\n'
  'python3 tools/enchant_armor_analyze.py SCAN.jsonl data/enchant-scan/end.json data/enchant-armor.json\n'
  'python3 tools/enchant_armor_report.py data/enchant-armor.json data/enchant-armor.md\n```')
w('Scratch files are under data/enchant-scan/ (git-ignored). Also tools/enchant_armor_lib.py and enchant_armor_reads.py.')
open(sys.argv[2], 'w').write('\n'.join(o) + '\n')
print('wrote', sys.argv[2])
