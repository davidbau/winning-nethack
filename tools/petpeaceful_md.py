#!/usr/bin/env python3
"""Markdown writer of tools/petpeaceful_analysis.py: data/petpeaceful-summary.md from the summary dictionary."""
import collections


def iv(x, d=1):
    """'3.1 (1.9 to 5.0)' from [point, lo, hi, accounts]"""
    if not x:
        return 'n/a'
    return '%.*f (%.*f to %.*f)' % (d, x[0], d, x[1], d, x[2])


def pt(x, d=1):
    return 'n/a' if not x else '%.*f' % (d, x[0])


def vd(S, k):
    return S['verdicts'].get(k, 'n/a')


def write(S, C, outm):
    L = []
    w = L.append
    ov = S['overview']; R = S['rates']; H = S['hero_own']; LT = S['loot']; PT = S['pattern']; SP = S['splits']; SI = S['species_items']
    st, od = 'strong', 'ordinary'
    V = lambda k: vd(S, k)
    rs, ro = R[st], R[od]
    pp = PT[st]['peaceful_or_angered']; po = PT[od]['peaceful_or_angered']
    ls = LT[st]['peaceful']; lo = LT[od]['peaceful']; lh = LT[st]['hostile_dlvl_1_9']; lho = LT[od]['hostile_dlvl_1_9']
    nr = S['non_gnome_dwarf']
    hs, ho = H[st], H[od]
    cats = SI[st]['pickup_item_classes']
    ncat = sum(cats.values()) or 1

    w('# Pets that kill peaceful monsters, and what the hero picks up: strong against ordinary players\n')
    w('Tool: `tools/petpeaceful_scan.py` (scan on quadro, `analyze` here; analysis in `tools/petpeaceful_analysis.py` and `tools/petpeaceful_md.py`). '
      'Numbers: `data/petpeaceful-summary.json`. Intervals are 5th to 95th percentiles of account resamples; "NOT DIFFERENT" means the intervals overlap.\n')
    w('## Findings\n')
    w('1. The question has a clear answer in the source and a thin one in the recordings. A pet attacks a peaceful monster freely. dogmove.c:1121-1127 skips only a target of too high a level, another pet, '
      'a target whose passive damage could kill it, and a peaceful target when the pet is under 25% HP or the target is a quest leader or guardian; shopkeepers, priests and watchmen are not exempt. '
      'Its kill goes through `mattackm` and `monkilled` (mhitm.c:1088, mon.c:3377) with no `adjalign`, `change_luck` or `mpeaceful` test anywhere in mhitm.c. '
      'The hero killing the same monster takes -5 alignment (mon.c:3722), Luck -1 half the time (mon.c:3664-3665) and the monster\'s negative `malign` (mon.c:3725), and "You murderer!" for a peaceful human (mon.c:3647-3661). '
      'The -5 Luck and the "shrieks" messages of older versions are not in 5.0.1. A monster the hero angered first is no longer peaceful for these tests, but its `malign` stays negative (mon.c:4296 does not call `set_malign`), so the hero still pays that part if he kills it himself.')
    w('2. A pet kill is a minor part of what a hero sees die: %s%% of the kills on screen are the pet\'s for strong players against %s%% for ordinary players (%s). '
      'Per 1,000 observed turns the rate is %s against %s (%s); per 1,000 turns with a highlighted pet in view it is %s against %s (%s), because strong players have the pet in view %s%% of the time against %s%% (%s).' % (
          pt(rs['pet_kill_share_of_kills']), pt(ro['pet_kill_share_of_kills']), V('pet_kill_share_of_kills'),
          pt(rs['pet_kills_per_1000_turns']), pt(ro['pet_kills_per_1000_turns']), V('pet_kills_per_1000_turns'),
          pt(rs['pet_kills_per_1000_pet_visible_turns']), pt(ro['pet_kills_per_1000_pet_visible_turns']), V('pet_kills_per_1000_pet_visible_turns'),
          pt(rs['pet_visible_share_of_observed'], 0), pt(ro['pet_visible_share_of_observed'], 0), V('pet_visible_share_of_observed')))
    npe = sum(rs['class_counts'][c] for c in ('P_tracked', 'P_rule', 'P_race'))
    w('3. Few of those kills are peaceful ones. Of the pet kills, %s%% of the strong players\' and %s%% of the ordinary players\' are peaceful by evidence or rule (%s), %s%% and %s%% more are of a monster the hero angered 60 turns or less before (%s), '
      'and %s%% and %s%% are hostile by evidence or rule. %s%% and %s%% stay unknown (%s), mostly co-aligned species whose peacefulness depends on the roll at creation. '
      'The peaceful ones are mostly the Mines: %d%% of the strong players\' peaceful kills are gnomes, dwarves and gnome lords that a gnomish or dwarvish hero\'s race keeps peaceful, and pets also killed %d watchmen and watch captains (hostile ones included).' % (
          pt(rs['peaceful_confident_share']), pt(ro['peaceful_confident_share']), V('peaceful_confident_share'),
          pt(rs['angered_share'], 2), pt(ro['angered_share'], 2), V('angered_share'),
          pt(rs['hostile_share'], 0), pt(ro['hostile_share'], 0), pt(rs['unknown_share'], 0), pt(ro['unknown_share'], 0), V('unknown_share'),
          round(100.0 * rs['class_counts']['P_race'] / max(1, npe)), SI[st]['watchmen_kills']))
    w('4. After a pet kills a peaceful monster the hero usually goes to the square and sometimes loots it. Within 20 turns the strong hero stands on the square after %s%% of located peaceful kills (ordinary %s%%, %s) '
      'and picks something up after %s%% (ordinary %s%%, %s), against %s%% and %s%% after hostile kills on Dlvl 1 to 9 (the chance level). The median visit is turn %s after the kill and the median first pickup turn %s. '
      'What is taken: armor %d%%, weapons %d%%, tools %d%%, gold %d%% of the pickup events (strong events: %d dwarvish iron helms, %d pick-axes, %d mithril coats; ordinary events: %d pick-axes, %d mithril coats).' % (
          pt(ls['visited_within_20'], 0), pt(lo['visited_within_20'], 0), V('loot_peaceful_visited_within_20'),
          pt(ls['picked_up_within_20'], 0), pt(lo['picked_up_within_20'], 0), V('loot_peaceful_picked_up_within_20'),
          pt(lh['picked_up_within_20'], 0), pt(lho['picked_up_within_20'], 0),
          '%g' % ls['median_turns_to_visit'], '%g' % ls['median_turns_to_first_pickup'],
          round(100.0 * cats.get('armor', 0) / ncat), round(100.0 * cats.get('weapon', 0) / ncat), round(100.0 * cats.get('tool', 0) / ncat), round(100.0 * cats.get('gold', 0) / ncat),
          SI[st]['notable'].get('dwarvish iron helm', 0), SI[st]['notable'].get('pick-axe', 0), SI[st]['notable'].get('mithril', 0), SI[od]['notable'].get('pick-axe', 0), SI[od]['notable'].get('mithril', 0)))
    w('5. The kill-then-loot pattern (a pet kills a peaceful monster or one the hero angered, and the hero picks up at the square within 20 turns) happens %s times per 1,000 observed turns for strong players and %s for ordinary players (%s), '
      'and in %s%% of strong games and %s%% of ordinary games (%s). Per 1,000 turns with the pet in view it is %s against %s (%s). It is not an expert hallmark: it needs a Mines level with a peaceful dwarf or gnome and a pet that is near, which an ordinary game has as often. Without gnomish and dwarvish heroes the rate is %s against %s (%s).' % (
          pt(pp['per_1000_observed_turns'], 3), pt(po['per_1000_observed_turns'], 3), V('pattern_peaceful_or_angered_per_1000_observed_turns'),
          pt(pp['games_with']), pt(po['games_with']), V('pattern_peaceful_or_angered_games_with'),
          pt(pp['per_1000_pet_visible_turns'], 3), pt(po['per_1000_pet_visible_turns'], 3), V('pattern_peaceful_or_angered_per_1000_pet_visible_turns'),
          pt(nr[st]['pattern_per_1000_turns'], 3), pt(nr[od]['pattern_per_1000_turns'], 3), V('nongd_pattern_per_1000_turns')))
    w('6. The hero\'s own route is no more common. A hero kill of a monster he angered within 60 turns before happens %s times per 1,000 observed turns for strong players and %s for ordinary players (%s); '
      '"You murderer!" is seen in %s%% of strong games and %s%% of ordinary games (%s); killing his own pet ("rumble of distant thunder") in %s%% and %s%% (%s). '
      'Across the strong games the hero made %d such kills and pets made %d peaceful or angered kills.' % (
          pt(hs['hero_kills_angered_per_1000_turns'], 3), pt(ho['hero_kills_angered_per_1000_turns'], 3), V('hero_kills_angered_per_1000_turns'),
          pt(hs['games_with_murderer']), pt(ho['games_with_murderer']), V('murderer_per_1000_turns'),
          pt(hs['games_with_petmurder']), pt(ho['games_with_petmurder']), V('petmurder_per_1000_turns'),
          hs['hero_kills_angered_count'], sum(rs['class_counts'][c] for c in ('P_tracked', 'P_rule', 'P_race', 'A_angered'))))
    w('7. Account concentration and stage: the %d strong pattern events come from %d accounts, the top account %s%%, the top three %s%%; %d accounts have three or more; the ordinary %d events come from %d accounts, top account %s%%. '
      'The strong pattern rate falls from %s per 1,000 turns before turn 2,000 to %s after turn 30,000 because the Mines and Minetown are early (peaceful or angered kills are %d%% of the strong players\' pet kills at Dlvl 5-9 and %d%% at Dlvl 25 and deeper). '
      'Selection: strong players have a highlighted pet in %s%% of their recorded games against %s%%, keep it in view %s%% of the time against %s%%, and the pet takes %s%% of their kills against %s%%.' % (
          pp['events'], pp['concentration']['accounts'], pp['concentration']['top1'], pp['concentration']['top3'], pp['accounts_with_3_or_more'], po['events'], po['concentration']['accounts'], po['concentration']['top1'],
          pt(SP[st]['by_turn_band']['0-2k']['pattern_per_1000_turns'], 3), pt(SP[st]['by_turn_band']['30k+']['pattern_per_1000_turns'], 3),
          round(100.0 * SP[st]['by_dlvl_band']['Dlvl 5-9']['peaceful_or_angered'] / max(1, SP[st]['by_dlvl_band']['Dlvl 5-9']['pet_kills'])), round(100.0 * SP[st]['by_dlvl_band']['Dlvl 25+']['peaceful_or_angered'] / max(1, SP[st]['by_dlvl_band']['Dlvl 25+']['pet_kills'])),
          pt(S['selection'][st]['games_with_highlighted_pet'], 0), pt(S['selection'][od]['games_with_highlighted_pet'], 0),
          pt(rs['pet_visible_share_of_observed'], 0), pt(ro['pet_visible_share_of_observed'], 0),
          pt(rs['pet_kill_share_of_kills'], 0), pt(ro['pet_kill_share_of_kills'], 0)))
    w('8. What the recordings cannot show: whether the pet was moved toward the peaceful on purpose (a pet next to a monster the hero had swapped with lasts three turns or more in %s%% of strong games and %s%% of ordinary games, %s; '
      'no key log separates a deliberate wait from a pause), whether the hero would have been refused or punished for the kill himself, the identity of a victim that was never swapped with, and every kill out of the hero\'s sight (the game prints no line then).' % (
          pt(S['lure'][st]['games_with_long'], 0), pt(S['lure'][od]['games_with_long'], 0), V('lure_games_with_long')))

    w('\n## Mechanics checked in the 5.0.1 source (`nethack-c/upstream/src`)\n')
    w('| question | where | what the code does |')
    w('|---|---|---|')
    for a, b, c in [
        ('a) which monsters a pet attacks', 'mon.c:2081 (`mon_allowflags`), dogmove.c:1102-1128', 'a tame monster gets `ALLOW_M`, so every adjacent monster is a candidate. It skips a target when the target\'s level is at least `balk` = pet level + 5*HP/maxHP - 2 (a full-HP pet attacks up to level +2 above its own), another pet (unless Conflict), a target whose passive damage could kill it, and peacefuls only when the pet is under 25% HP or the target is a quest leader or guardian (`msound` MS_LEADER, MS_GUARDIAN). Nothing excludes shopkeepers, priests or watchmen; Conflict removes the pet and guardian tests. Floating eyes, gelatinous cubes and cockatrices are avoided by a roll (dogmove.c:1130-1139).'),
        ('a) ranged and breath targets', 'dogmove.c:742-806 (`score_targ`)', 'a peaceful target is scored 10 below a hostile one (`!mtarg->mpeaceful` adds 10); leaders and guardians are never targeted (-5000).'),
        ('a) the attack itself', 'dogmove.c:1151, mhitm.c:1088', '`mattackm(pet, target)`; on a kill `monkilled(mdef, "", adtyp)`. mhitm.c has no `adjalign`, `change_luck`, `setmangry` or `mpeaceful` reference, so the hero is not charged.'),
        ('b) the hero kills a peaceful', 'mon.c:3477 (`xkilled`), 3647-3661, 3664-3665, 3722, 3725', '"You murderer!" and Luck -2 only for a human that is not always hostile, with `malign <= 0`, hero not chaotic; Luck -1 half the time for a peaceful (always for a tame monster); alignment -5 for a peaceful, -15 and the thunder message for a pet, `adjalign(malign)` for every kill (negative for a peaceful: -3*max(3,|alignment|) when co-aligned, -3*max(5,|alignment|) when always peaceful, makemon.c:2321-2365). Quest leader: -(record+ALIGNLIM/2), Luck -20.'),
        ('b) the monster was angered first', 'mon.c:4296-4303 (`setmangry`)', '`mpeaceful = 0`, alignment -1 (priests -5 if co-aligned), "The X gets angry!" or a growl; `set_malign` is not called, so `malign` stays as it was.'),
        ('b) hero sees a pet die', 'mon.c:3100, 3386', '"You have a sad feeling for a moment" when the pet dies out of sight; "The X is killed!" or "is destroyed!" when the square is seen. There is no "shrieks of anguish" string in 5.0.1.'),
        ('c) telling a monster is peaceful', 'pager.c:437-442, hack.c:2169-2176, hack.c:1175, uhitm.c:308-320, uhitm.c:462-495', 'farlook and autodescribe print "peaceful X"; with `safe_pet` on (the default) walking into a visible peaceful swaps places and prints "You swap places with the peaceful X." (or "You stop.  X doesn\'t want to swap places." for a shopkeeper, priest, quest leader or unsafe square, 1 in 7 "You stop.  X is in the way!"); the "Really attack the X?" prompt appears only when the swap is off the table (F-fight, confusion excepted) and names no "peaceful". Behavior alone (a monster that stands next to the hero and does not attack) is no sign.'),
        ('c) pet kill message', 'mhitm.c (`hitmm`), mon.c:3386', '"The little dog bites the gnome." then "The gnome is killed!" (or "destroyed" for the nonliving). No "by the", no "peaceful" in either line. Printed only when the square is seen.'),
    ]:
        w('| %s | %s | %s |' % (a, b, c))

    w('\n## Tables\n')
    w('### Cohorts\n')
    w('| | strong | ordinary |')
    w('|---|---|---|')
    for k, nm in (('games', 'games'), ('accounts', 'accounts'), ('observed_turns', 'observed turns'), ('median_game_turns', 'median game turns'), ('games_with_highlighted_pet', 'games with a highlighted pet seen'),
                  ('pet_visible_turns', 'turns with a highlighted pet in view'), ('pet_kills', 'pet kills (seen)'), ('hero_kills', 'hero kills'), ('tracked_kills', 'pet kills with the victim located'), ('killer_named_pet', 'pet kills with the attacker named as a known pet')):
        w('| %s | %s | %s |' % (nm, '{:,}'.format(ov[st][k]), '{:,}'.format(ov[od][k])))
    w('\nOrdinary with the capped accounts (sensitivity): %d games, %d accounts, %d pet kills. Excluded while building the cohorts: %s; %d capped accounts.\n' % (
        ov['ordinary_with_capped']['games'], ov['ordinary_with_capped']['accounts'], ov['ordinary_with_capped']['pet_kills'], S['excluded'], S['capped_accounts']))

    pc = PT['ordinary_with_capped']['peaceful_or_angered']
    w('With the capped ordinary accounts the kill-then-loot pattern is %s per 1,000 observed turns and %s%% of games (%s events, %s accounts), against %s and %s%% for the headline ordinary cohort.\n' % (
        pt(pc['per_1000_observed_turns'], 3), pt(pc['games_with']), pc['events'], pc['concentration']['accounts'], pt(po['per_1000_observed_turns'], 3), pt(po['games_with'])))
    w('### Pet kills and their classes\n')
    w('| measure | strong | ordinary | verdict |')
    w('|---|---|---|---|')
    for k, nm, d in (('pet_kills_per_1000_turns', 'pet kills per 1,000 observed turns', 2), ('pet_kills_per_1000_pet_visible_turns', 'pet kills per 1,000 turns with the pet in view', 1),
                     ('hero_kills_per_1000_turns', 'hero kills per 1,000 observed turns', 1), ('pet_kill_share_of_kills', 'pet kills as % of all kills seen', 1), ('pet_visible_share_of_observed', '% of observed time with a highlighted pet in view', 1),
                     ('games_with_pet_kill', '% of games with a pet kill', 1), ('peaceful_per_1000_turns', 'peaceful pet kills per 1,000 turns (by evidence or rule)', 3),
                     ('peaceful_or_likely_per_1000_turns', 'peaceful or likely peaceful per 1,000 turns', 3), ('angered_per_1000_turns', 'angered-then-killed per 1,000 turns', 3),
                     ('games_with_peaceful_pet_kill', '% of games with a peaceful pet kill', 1), ('games_with_angered', '% of games with an angered-then-killed', 1),
                     ('classified_share', '% of pet kills classified', 1), ('unknown_share', '% unknown', 1)):
        w('| %s | %s | %s | %s |' % (nm, iv(rs[k], d), iv(ro[k], d), V(k)))
    w('\nClass of each pet kill (share of pet kills, pooled over accounts):\n')
    w('| class | strong | ordinary | strong n | ordinary n |')
    w('|---|---|---|---|---|')
    names = {'P_tracked': 'peaceful: swapped with that monster before', 'P_rule': 'peaceful: always-peaceful species (watchmen, priests, shopkeepers)', 'P_race': 'peaceful: species the hero\'s race keeps peaceful',
             'P_species': 'likely peaceful: that species seen peaceful on the level within 150 turns', 'A_angered': 'angered by the hero 60 turns or less before',
             'H_tracked': 'hostile: attacked the hero, or the hero attacked it', 'H_angry': 'hostile: angered earlier', 'H_rule': 'hostile by rule (other alignment, always hostile, race hostile)', 'U': 'unknown'}
    for c in names:
        w('| %s | %s | %s | %d | %d |' % (names[c], iv(rs['classes'][c], 2), iv(ro['classes'][c], 2), rs['class_counts'][c], ro['class_counts'][c]))
    w('\nUnknown kills with a monster table entry: expected peaceful by the creation rule (`peace_minded`, makemon.c:2268, alignment record taken as 10): strong %s of %s, ordinary %s of %s; this is an estimate, not an observation.\n' % (
        rs['unknown_expected']['expected_peaceful'], rs['unknown_expected']['unknown_with_table'], ro['unknown_expected']['expected_peaceful'], ro['unknown_expected']['unknown_with_table']))

    w('### After the kill: the hero and the square (victim located; window 20 turns)\n')
    w('| victim class | cohort | kills | located | stands on the square | picks something up | picks up (not gold) | pickup given a visit | median turn of visit | median first pickup | sees objects there |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for g, nm in (('peaceful', 'peaceful (evidence or rule)'), ('peaceful_or_likely', 'peaceful or likely'), ('angered', 'angered by the hero'), ('hostile_rule_or_tracked', 'hostile (control, all levels)'), ('hostile_dlvl_1_9', 'hostile (control, Dlvl 1-9)'), ('unknown', 'unknown')):
        for cn in (st, od):
            x = LT[cn][g]
            w('| %s | %s | %d | %d | %s | %s | %s | %s | %s | %s | %s |' % (nm, cn, x['kills'], x['located'], iv(x['visited_within_20'], 0), iv(x['picked_up_within_20'], 0), iv(x['picked_up_non_gold_within_20'], 0),
                                                                 iv(x['picked_up_given_visit'], 0), x['median_turns_to_visit'], x['median_turns_to_first_pickup'], iv(x['saw_objects_here'], 0)))
    w('\nVerdicts strong against ordinary: peaceful visited %s, peaceful picked up %s, angered picked up %s. A pickup is a line "x - item" printed with the hero on the death square after the kill, leaving out his own quiver and wielded gear.\n' % (
        V('loot_peaceful_visited_within_20'), V('loot_peaceful_picked_up_within_20'), V('loot_angered_picked_up_within_20')))
    w('Item classes picked up after peaceful, likely peaceful and angered pet kills (kills with at least one such item): strong %s; ordinary %s.\n' % (SI[st]['pickup_item_classes'], SI[od]['pickup_item_classes']))

    w('### The kill-then-loot pattern\n')
    w('| definition | cohort | events | accounts | per 1,000 observed turns | per 1,000 turns pet in view | % of games | top account % | top 3 % | rate without the top account | accounts with 3+ |')
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for pn, nm in (('peaceful', 'peaceful (evidence or rule)'), ('peaceful_or_angered', 'peaceful or angered'), ('peaceful_or_likely', 'peaceful or likely'), ('peaceful_likely_or_angered', 'peaceful, likely or angered')):
        for cn in (st, od):
            x = PT[cn][pn]
            w('| %s | %s | %d | %d | %s | %s | %s | %s | %s | %s | %d |' % (nm, cn, x['events'], x['concentration']['accounts'], iv(x['per_1000_observed_turns'], 3), iv(x['per_1000_pet_visible_turns'], 3), iv(x['games_with'], 1),
                                                                     x['concentration']['top1'], x['concentration']['top3'], iv(x['per_1000_observed_turns_without_top_account'], 3), x['accounts_with_3_or_more']))
    w('\nVerdicts (strong against ordinary): peaceful or angered: per 1,000 observed turns %s, per 1,000 turns with pet in view %s, share of games %s. Peaceful, likely or angered: per 1,000 turns with pet in view %s.\n' % (
        V('pattern_peaceful_or_angered_per_1000_observed_turns'), V('pattern_peaceful_or_angered_per_1000_pet_visible_turns'), V('pattern_peaceful_or_angered_games_with'), V('pattern_peaceful_likely_or_angered_per_1000_pet_visible_turns')))
    w('Without gnomish and dwarvish heroes (the Mines inhabitants are peaceful to them by race):\n')
    w('| measure | strong | ordinary | verdict |')
    w('|---|---|---|---|')
    w('| games | %d | %d | |' % (nr[st]['games'], nr[od]['games']))
    for k, nm, d in (('peaceful_per_1000_turns', 'peaceful pet kills per 1,000 turns', 3), ('peaceful_or_angered_per_1000_turns', 'peaceful or angered per 1,000 turns', 3), ('pattern_per_1000_turns', 'kill-then-loot per 1,000 turns', 3), ('pattern_games', '% of games with the pattern', 1)):
        w('| %s | %s | %s | %s |' % (nm, iv(nr[st][k], d), iv(nr[od][k], d), V('nongd_' + k)))

    w('\n### The hero\'s own kills of peacefuls\n')
    w('| measure | strong | ordinary | verdict |')
    w('|---|---|---|---|')
    for k, nm, d, vk in (('hero_kills_angered_per_1000_turns', 'hero kills of a monster angered 60 turns or less before, per 1,000 turns', 3, 'hero_kills_angered_per_1000_turns'),
                         ('hero_kills_angered_share_of_hero_kills', '% of hero kills that are of an angered monster', 2, 'hero_kills_angered_share_of_hero_kills'),
                         ('games_with_hero_kill_angered', '% of games with such a kill', 1, 'games_with_hero_kill_angered'),
                         ('murderer_per_1000_turns', '"You murderer!" per 1,000 turns', 3, 'murderer_per_1000_turns'), ('games_with_murderer', '% of games with "You murderer!"', 1, 'murderer_per_1000_turns'),
                         ('petmurder_per_1000_turns', '"rumble of distant thunder" (hero killed his pet) per 1,000 turns', 3, 'petmurder_per_1000_turns'), ('games_with_petmurder', '% of games with it', 1, 'petmurder_per_1000_turns'),
                         ('hypocrite_per_1000_turns', '"You feel like a hypocrite" (attacking from Elbereth) per 1,000 turns', 3, None)):
        w('| %s | %s | %s | %s |' % (nm, iv(hs[k], d), iv(ho[k], d), V(vk) if vk else ''))
    w('\nCounts: angered kills by the hero strong %d, ordinary %d; "You murderer!" strong %d, ordinary %d; thunder strong %d, ordinary %d. "Really attack?" was not found as a line in either cohort: with `safe_pet` on the game swaps instead of asking (uhitm.c:462-495).\n' % (
        hs['hero_kills_angered_count'], ho['hero_kills_angered_count'], hs['murderer_count'], ho['murderer_count'], hs['petmurder_count'], ho['petmurder_count']))

    w('### Splits (strong players first, then ordinary; the cell is peaceful-or-angered pet kills per 1,000 turns and, in brackets, kill-then-loot events)\n')
    w('By turn of the kill:\n')
    w('| band | strong kills/1,000 turns | strong accounts | ordinary kills/1,000 turns | ordinary accounts |')
    w('|---|---|---|---|---|')
    for nm in SP[st]['by_turn_band']:
        a = SP[st]['by_turn_band'][nm]; b = SP[od]['by_turn_band'][nm]
        w('| %s | %s [pattern %s] | %d | %s [pattern %s] | %d |' % (nm, iv(a['peaceful_or_angered_kills_per_1000_turns'], 3), pt(a['pattern_per_1000_turns'], 3), a['accounts'], iv(b['peaceful_or_angered_kills_per_1000_turns'], 3), pt(b['pattern_per_1000_turns'], 3), b['accounts']))
    w('\nBy dungeon level of the kill (counts):\n')
    w('| band | strong pet kills | strong peaceful or angered | strong pattern | ordinary pet kills | ordinary peaceful or angered | ordinary pattern |')
    w('|---|---|---|---|---|---|---|')
    for nm in SP[st]['by_dlvl_band']:
        a = SP[st]['by_dlvl_band'][nm]; b = SP[od]['by_dlvl_band'][nm]
        w('| %s | %d | %d | %d | %d | %d | %d |' % (nm, a['pet_kills'], a['peaceful_or_angered'], a['pattern'], b['pet_kills'], b['peaceful_or_angered'], b['pattern']))
    w('\nBy hero race (peaceful: confident peaceful pet kills; pattern: kill-then-loot events):\n')
    w('| race | cohort | games | accounts | pet kills | peaceful | pattern | pattern per 1,000 turns |')
    w('|---|---|---|---|---|---|---|---|')
    for cn in (st, od):
        for race, x in SP[cn]['by_race'].items():
            w('| %s | %s | %d | %d | %d | %d | %d | %s |' % (race, cn, x['games'], x['accounts'], x['pet_kills'], x['peaceful_kills'], x['pattern'], iv(x['pattern_per_1000_turns'], 3)))
    w('\nBy role:\n')
    w('| role | strong games | strong pet kills | strong peaceful or angered | strong pattern | ordinary games | ordinary pet kills | ordinary peaceful or angered | ordinary pattern |')
    w('|---|---|---|---|---|---|---|---|---|')
    roles = list(SP[st]['by_role'])
    for r in roles + [r for r in SP[od]['by_role'] if r not in roles]:
        a = SP[st]['by_role'].get(r, {}); b = SP[od]['by_role'].get(r, {})
        w('| %s | %d | %d | %d | %d | %d | %d | %d | %d |' % (r, a.get('games', 0), a.get('pet_kills', 0), a.get('peaceful_or_angered_kills', 0), a.get('pattern', 0), b.get('games', 0), b.get('pet_kills', 0), b.get('peaceful_or_angered_kills', 0), b.get('pattern', 0)))

    w('\n### Which monsters and which items\n')
    w('Pet kills of peaceful, likely peaceful or angered monsters by species (kills; kills followed by a pickup at the square):\n')
    w('| species | strong | ordinary |')
    w('|---|---|---|')
    sps = list(SI[st]['species'])[:16]
    for s_ in sps + [s_ for s_ in list(SI[od]['species'])[:10] if s_ not in sps]:
        a = SI[st]['species'].get(s_); b = SI[od]['species'].get(s_)
        w('| %s | %s | %s |' % (s_, '%d; %d' % (a['kills'], a['with_pickup']) if a else '0', '%d; %d' % (b['kills'], b['with_pickup']) if b else '0'))
    w('\nShopkeepers killed by a pet: strong %d, ordinary %d. Watchmen and watch captains: strong %d, ordinary %d (many of those are hostile after the hero angered the Watch; the Watch messages "under arrest" and "gets angry" were used to mark them). Temple priests (aligned, high): strong %d, ordinary %d.\n' % (
        SI[st]['shopkeeper_kills'], SI[od]['shopkeeper_kills'], SI[st]['watchmen_kills'], SI[od]['watchmen_kills'], SI[st]['priest_kills'], SI[od]['priest_kills']))
    w('Items picked up after a kill-then-loot event (counts of pickup lines): strong top items %s; notable: %s. Ordinary top items %s; notable: %s.\n' % (
        dict(list(SI[st]['top_items'].items())[:14]), SI[st]['notable'], dict(list(SI[od]['top_items'].items())[:10]), SI[od]['notable']))

    w('### A pet next to a monster the hero swapped with\n')
    w('| measure | strong | ordinary | verdict |')
    w('|---|---|---|---|')
    lu = S['lure']
    w('| episodes (a highlighted pet within 1 square of a monster swapped with as peaceful) | %d | %d | |' % (lu[st]['episodes'], lu[od]['episodes']))
    w('| episodes of 3 turns or more | %d | %d | |' % (lu[st]['episodes_3plus_turns'], lu[od]['episodes_3plus_turns']))
    w('| episodes per 1,000 turns | %s | %s | %s |' % (iv(lu[st]['episodes_per_1000_turns'], 3), iv(lu[od]['episodes_per_1000_turns'], 3), V('lure_episodes_per_1000_turns')))
    w('| episodes of 3 turns or more per 1,000 turns | %s | %s | %s |' % (iv(lu[st]['long_episodes_per_1000_turns'], 3), iv(lu[od]['long_episodes_per_1000_turns'], 3), V('lure_long_episodes_per_1000_turns')))
    w('| %% of games with one | %s | %s | %s |' % (iv(lu[st]['games_with_long'], 1), iv(lu[od]['games_with_long'], 1), V('lure_games_with_long')))
    w('| share of episode turns with the hero on one square | %s%% | %s%% | |' % (lu[st]['still_share'], lu[od]['still_share']))
    w('| episodes whose monster was then killed by a pet | %d | %d | |' % (lu[st]['episodes_ending_in_pet_kill'], lu[od]['episodes_ending_in_pet_kill']))

    w('\n## Audit\n')
    w('Inference. Recordings are NAO ttyrecs without keys; everything is read from screens. The scan is the tty-piece combat scan (`tools/combat_scan.py`, every top-line sentence with turn, status and hero square, and every command wait with the monster letters within 7 squares and their highlight), '
      'run over the pieces of the strong cohort (ascended and near-ascended games of 1,000+ turns, accounts over the book caps dropped) and the ordinary cohort (`tools/ordinary_*.py`, same caps; capped accounts kept as a sensitivity row). '
      'Curses pieces are left out (different map origin), so %d strong and %d ordinary games are the tty part of the cohorts. One game is an account and start time; an event seen in two overlapping pieces counts once. '
      'A pet kill is a line "The X is killed!" or "is destroyed!" with no "by" and no "Your": the hero saw a kill he did not make. The attacker line before it names a known pet (swap and "is in the way" lines give the pet names) for %d%% of the strong and %d%% of the ordinary kills that have an attacker line; the rest are pets not yet named in the piece, tame monsters, unseen allies and conflict. '
      'Kills of a pet by something else ("Your X is killed", named pets) are left out. Victims are tracked from the map letters of consecutive command waits (same letter, nearest, at most 3 squares per turn); '
      'the victim is the tracked monster of that species that vanishes at the kill, preferably the one nearest a highlighted pet. %d of %d strong and %d of %d ordinary kills have the victim located; the loot rates are for those only. '
      'A monster is marked peaceful when the hero swapped with it; hostile when it attacked the hero or the hero attacked it while it was the only adjacent letter of its species. '
      'A species is peaceful by rule when it is always peaceful (M2_PEACEFUL, quest leaders and guardians) or kept peaceful by the hero\'s race (xlog race: gnomes and dwarves for dwarvish and gnomish heroes, elves for elves); hostile by rule when it is always hostile, hated by the hero\'s race, or of a different alignment sign than the hero\'s starting alignment, none of which `peace_minded` (makemon.c:2268) lets through. '
      'Neutral and co-aligned species that are none of these stay unknown unless the hero swapped with that monster (tracked) or the species was seen peaceful on the level within 150 turns (likely). '
      'Classification rates: %s%% of strong and %s%% of ordinary pet kills are classified (peaceful, angered or hostile); %s%% and %s%% are unknown. The peaceful shares are therefore lower bounds, and the estimate for the unknown ones by the creation rule is in the table above. '
      'The hero\'s attacks and "You murderer!" are read from messages; an angered kill needs a "gets angry" line (humanoids; others only growl). Pickups are "x - item" lines on the death square; autopickup of gold and a pickup of an item the pet carried there cannot be told from taking the victim\'s drop, and a pickup of the hero\'s own thrown weapon is left out only when the line names the quiver or wielded slot. '
      'Hero position is the position at the message, so a hero standing on the square in the same command as the kill is not counted. The control row (hostile kills on Dlvl 1 to 9) shows how much of a pickup is chance: %s%% for strong players against %s%% after peaceful kills.' % (
          ov[st]['games'], ov[od]['games'],
          round(100.0 * ov[st]['killer_named_pet'] / max(1, ov[st]['killer_named'])), round(100.0 * ov[od]['killer_named_pet'] / max(1, ov[od]['killer_named'])),
          ov[st]['tracked_kills'], ov[st]['pet_kills'], ov[od]['tracked_kills'], ov[od]['pet_kills'],
          pt(rs['classified_share'], 0), pt(ro['classified_share'], 0), pt(rs['unknown_share'], 0), pt(ro['unknown_share'], 0),
          pt(lh['picked_up_within_20'], 0), pt(ls['picked_up_within_20'], 0)))
    w('\nCaveats. Recordings are partial (strong games are recorded for %d%% of their turns, ordinary for %d%%), so every count is a lower bound, and rates are per observed turn. Strong players keep the pet in view a smaller share of the time (selection, not skill: the earlier finding is a pet within 2 squares in 8%% of strong crowds against 21%%), '
      'so the table gives rates per 1,000 turns with the pet in view as well. '
      'Accounts matter: the strong events come from %d accounts and the ordinary from %d, with a top account of %s%% and %s%%. Nothing here tells what the hero intended; "the hero stood on the square and picked something up" is the observable. '
      'Kills outside the hero\'s sight print no line and are missing. Unknown victims whose species is co-aligned would be peaceful at the creation rate shown above, so the true peaceful share is higher than the confident share. '
      'Quest leaders, guardians and the Watch were checked by species only. The Watch can turn hostile through events whose lines were not searched, so some watchmen counted as peaceful may not have been.' % (
          round(100.0 * ov[st]['observed_turns'] / max(1, ov[st]['game_turns'])), round(100.0 * ov[od]['observed_turns'] / max(1, ov[od]['game_turns'])),
          pp['concentration']['accounts'], po['concentration']['accounts'], pp['concentration']['top1'], po['concentration']['top1']))
    open(outm, 'w').write('\n'.join(L) + '\n')
