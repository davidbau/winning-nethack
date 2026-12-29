# Luck events beyond sacrifice and the luckstone: strong against ordinary players

Tool: `tools/luckevents_scan.py` (scan on minisforum, `analyze` here). Cohorts: strong = ascended and near-ascended games of 1,000+ turns, accounts over the book caps left out; ordinary = the 656-game ordinary cohort of `data/ordinary-summary.md` with the same caps (377 of the 656 games come from accounts over the caps and are left out of the headline; the cohort `ordinary_with_capped` in the json and the Monk, Archeologist, unicorn and throne blocks is the sensitivity check). Strong games are 6 times longer than ordinary games (median 46,907 against 7,885 turns) and the recordings cover 16% of strong turns against 46% of ordinary turns, so compare the rates per 10,000 recorded turns as well as the shares of games. One game = (account, start time); curses re-displays within 30 turns dropped. Recordings are partial, so every count from messages is a lower bound; "well covered" = the recording spans 80% or more of the game's turns. Intervals are 5th to 95th percentiles of account resamples; NOT DIFFERENT means the intervals overlap. Numbers: `data/luckevents-summary.json`.

- strong: 463 games, 200 accounts, 3725786 recorded turns of 23395118, median game 46907 turns
- ordinary: 279 games, 169 accounts, 1233277 recorded turns of 2691285, median game 7885 turns
- strong_well: 23 games, 19 accounts, 1592158 recorded turns of 951835, median game 42212 turns
- ordinary_well: 82 games, 62 accounts, 620090 recorded turns of 634964, median game 7022 turns
- ordinary_with_capped: 656 games, 233 accounts, 3371218 recorded turns of 6324464, median game 7959 turns

Excluded while building the cohort: {'capped account': 318, 'legacy or failed status piece': 128, 'under 1000 turns': 1, 'no xlog row': 181}; 79 capped accounts.

## Per-game table (share of games with at least one; median count among games that have any)

| event | strong | ordinary | all recorded | well-covered games | per 10,000 recorded turns (strong, ordinary, verdict) |
|---|---|---|---|---|---|
| mirror broken (melee line or "shatters into a thousand pieces") | 1 of 463: 0.2% (0.0 to 0.6); median 1, total 1 | 0 of 279: 0.0% (0.0 to 0.0); median None, total 0 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.0, 0.0, 0.01], [0.0, 0.0, 0.0]: NOT DIFFERENT |
| melee mirror break "That's bad luck!" | 0 of 463: 0.0% (0.0 to 0.0); median None, total 0 | 0 of 279: 0.0% (0.0 to 0.0); median None, total 0 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]: NOT DIFFERENT |
| pet killed by you ("rumble of distant thunder" or applause) | 33 of 463: 7.1% (5.1 to 9.4); median 1, total 48 | 10 of 279: 3.6% (1.8 to 5.9); median 1.0, total 11 | NOT DIFFERENT | strong 13.0% (3.8 to 25.0), ordinary 4.9% (1.2 to 9.2): NOT DIFFERENT | [0.13, 0.08, 0.22], [0.09, 0.04, 0.14]: NOT DIFFERENT |
| "You murderer!" | 11 of 463: 2.4% (1.4 to 3.4); median 1, total 21 | 1 of 279: 0.4% (0.0 to 1.0); median 5, total 5 | strong higher | strong 21.7% (8.7 to 36.0), ordinary 0.0% (0.0 to 0.0): strong higher | [0.06, 0.03, 0.1], [0.04, 0.0, 0.12]: NOT DIFFERENT |
| "Really attack?" prompt (peaceful or pet) | 5 of 463: 1.1% (0.4 to 1.8); median 1, total 5 | 1 of 279: 0.4% (0.0 to 1.1); median 1, total 1 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.01, 0.0, 0.03], [0.01, 0.0, 0.02]: NOT DIFFERENT |
| prompt then kill of the same monster within 2 turns | 1 of 463: 0.2% (0.0 to 0.6); median 1, total 1 | 0 of 279: 0.0% (0.0 to 0.0); median None, total 0 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.0, 0.0, 0.01], [0.0, 0.0, 0.0]: NOT DIFFERENT |
| "You cannibal!" | 5 of 463: 1.1% (0.4 to 2.0); median 1, total 5 | 1 of 279: 0.4% (0.0 to 1.1); median 1, total 1 | NOT DIFFERENT | strong 4.3% (0.0 to 11.5), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.01, 0.0, 0.03], [0.01, 0.0, 0.02]: NOT DIFFERENT |
| killed a co-aligned unicorn ("You feel guilty...") | 7 of 463: 1.5% (0.6 to 2.4); median 1, total 8 | 0 of 279: 0.0% (0.0 to 0.0); median None, total 0 | strong higher | strong 4.3% (0.0 to 13.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.02, 0.01, 0.04], [0.0, 0.0, 0.0]: strong higher |
| saw a white, gray or black unicorn | 202 of 463: 43.6% (37.8 to 49.1); median 1.0, total 331 | 64 of 279: 22.9% (19.1 to 26.6); median 1.0, total 83 | strong higher | strong 95.7% (87.0 to 100.0), ordinary 41.5% (32.5 to 49.5): strong higher | [0.89, 0.63, 1.2], [0.67, 0.55, 0.8]: NOT DIFFERENT |
| threw anything a unicorn caught | 45 of 463: 9.7% (6.6 to 12.6); median 1, total 94 | 7 of 279: 2.5% (1.1 to 4.2); median 1, total 10 | strong higher | strong 39.1% (22.7 to 54.5), ordinary 2.4% (0.0 to 5.3): strong higher | [0.25, 0.15, 0.39], [0.08, 0.03, 0.15]: NOT DIFFERENT |
| "gratefully accepts your gift" | 38 of 463: 8.2% (5.3 to 10.9); median 1.0, total 72 | 2 of 279: 0.7% (0.0 to 1.6); median 1.0, total 2 | strong higher | strong 39.1% (22.7 to 54.5), ordinary 1.2% (0.0 to 3.7): strong higher | [0.19, 0.12, 0.3], [0.02, 0.0, 0.04]: strong higher |
| "hesitatingly accepts your gift" | 4 of 463: 0.9% (0.2 to 1.5); median 2.5, total 11 | 1 of 279: 0.4% (0.0 to 1.1); median 1, total 1 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 1.2% (0.0 to 3.6): NOT DIFFERENT | [0.03, 0.01, 0.06], [0.01, 0.0, 0.02]: NOT DIFFERENT |
| "graciously accepts your gift" | 4 of 463: 0.9% (0.2 to 1.8); median 1.0, total 8 | 4 of 279: 1.4% (0.4 to 2.7); median 1.0, total 4 | NOT DIFFERENT | strong 4.3% (0.0 to 13.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.02, 0.0, 0.05], [0.03, 0.01, 0.06]: NOT DIFFERENT |
| "is not interested in your junk" | 2 of 463: 0.4% (0.0 to 0.9); median 1.5, total 3 | 2 of 279: 0.7% (0.0 to 1.7); median 1.5, total 3 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.01, 0.0, 0.02], [0.02, 0.0, 0.06]: NOT DIFFERENT |
| sat on a throne | 66 of 463: 14.3% (11.0 to 17.4); median 4.0, total 312 | 6 of 279: 2.2% (0.7 to 3.8); median 2.0, total 14 | strong higher | strong 69.6% (50.0 to 84.6), ordinary 3.7% (0.0 to 8.4): strong higher | [0.84, 0.54, 1.26], [0.11, 0.03, 0.21]: strong higher |
| prayed (merged within 40 turns) | 169 of 463: 36.5% (31.4 to 41.5); median 2, total 436 | 138 of 279: 49.5% (43.1 to 55.1); median 2.0, total 267 | strong lower | strong 87.0% (73.9 to 96.4), ordinary 73.2% (64.8 to 81.7): NOT DIFFERENT | [1.17, 0.77, 1.74], [2.16, 1.88, 2.46]: strong lower |
| a bad-prayer line (displeased, angered, relearn, durst, bolt, minion) | 8 of 463: 1.7% (0.8 to 2.9); median 1.0, total 10 | 14 of 279: 5.0% (3.1 to 7.2); median 1.0, total 25 | strong lower | strong 8.7% (0.0 to 19.0), ordinary 9.8% (4.9 to 15.8): NOT DIFFERENT | [0.03, 0.01, 0.05], [0.2, 0.08, 0.37]: strong lower |
| "The blind X cannot defend itself" (1 in 500: -1) | 0 of 463: 0.0% (0.0 to 0.0); median None, total 0 | 0 of 279: 0.0% (0.0 to 0.0); median None, total 0 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]: NOT DIFFERENT |
| quest leader or guardian killed ("bad idea") | 0 of 463: 0.0% (0.0 to 0.0); median None, total 0 | 0 of 279: 0.0% (0.0 to 0.0); median None, total 0 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]: NOT DIFFERENT |
| "uneasy feeling about wielding cold iron" | 0 of 463: 0.0% (0.0 to 0.0); median None, total 0 | 0 of 279: 0.0% (0.0 to 0.0); median None, total 0 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]: NOT DIFFERENT |
| altar converted ("power of X increase") | 56 of 463: 12.1% (9.0 to 15.4); median 1.0, total 74 | 25 of 279: 9.0% (6.0 to 12.5); median 1, total 30 | NOT DIFFERENT | strong 60.9% (42.1 to 76.9), ordinary 17.1% (8.6 to 25.6): strong higher | [0.2, 0.13, 0.28], [0.24, 0.15, 0.34]: NOT DIFFERENT |
| conversion failed ("Unluckily") | 29 of 463: 6.3% (4.5 to 8.1); median 1, total 39 | 16 of 279: 5.7% (3.3 to 8.2); median 1.5, total 27 | NOT DIFFERENT | strong 30.4% (16.0 to 47.6), ordinary 12.2% (6.4 to 18.5): NOT DIFFERENT | [0.1, 0.07, 0.16], [0.22, 0.13, 0.33]: NOT DIFFERENT |
| desecrated another god's altar ("Thou shalt pay, infidel!") | 1 of 463: 0.2% (0.0 to 0.6); median 2, total 2 | 1 of 279: 0.4% (0.0 to 1.1); median 2, total 2 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.01, 0.0, 0.02], [0.02, 0.0, 0.05]: NOT DIFFERENT |
| desecrated your own altar ("How darest thou") | 1 of 463: 0.2% (0.0 to 0.7); median 1, total 1 | 0 of 279: 0.0% (0.0 to 0.0); median None, total 0 | NOT DIFFERENT | strong 0.0% (0.0 to 0.0), ordinary 0.0% (0.0 to 0.0): NOT DIFFERENT | [0.0, 0.0, 0.01], [0.0, 0.0, 0.0]: NOT DIFFERENT |

Bad prayers per 100 prayers: {"strong": {"prayers": 436, "prayers_followed_by_bad_line": 6, "bad_per_100_prayers": 1.4, "bad_lines_not_after_a_prayer": 4, "line_kinds_after_prayers": {"p_displeased": 6}, "games_with_prayer": 169}, "ordinary": {"prayers": 267, "prayers_followed_by_bad_line": 15, "bad_per_100_prayers": 5.6, "bad_lines_not_after_a_prayer": 9, "line_kinds_after_prayers": {"p_displeased": 10, "p_relearn": 5, "p_angered": 1}, "games_with_prayer": 138}, "ordinary_with_capped": {"prayers": 889, "prayers_followed_by_bad_line": 38, "bad_per_100_prayers": 4.3, "bad_lines_not_after_a_prayer": 10, "line_kinds_after_prayers": {"p_displeased": 28, "p_relearn": 10, "p_angered": 1}, "games_with_prayer": 363}}

Murder victims: [[["strong", "Law", "watchman"], 11], [["ordinary", "Law", "watchman"], 4], [["ordinary_with_capped", "Law", "watchman"], 4], [["strong", "Law", "watch captain"], 1], [["strong", "Neu", "priestess of The Lady"], 1], [["strong", "Law", "priest of Lugh"], 1], [["strong", "Law", "high priestess of Moloch"], 1], [["strong", "Neu", "priest of Thoth"], 1], [["strong", "Neu", "priestess of Thoth"], 1], [["strong", "Neu", "it"], 1], [["strong", "Neu", "priestess of Crom"], 1], [["strong", "Law", "it"], 1], [["strong", "Law", "priestess of Lugh"], 1], [["ordinary", "Law", "watch captain"], 1], [["ordinary_with_capped", "Law", "watch captain"], 1], [["ordinary_with_capped", "Law", "priest of Susanowo"], 1], [["ordinary_with_capped", "Law", "Kinojevis"], 1]]

Throne, tty-only games: {"strong": {"games": 340, "games_with_sit": 40, "share": 11.8, "sits": 246, "median_sits_among": 4.5}, "ordinary": {"games": 229, "games_with_sit": 4, "share": 1.7, "sits": 11, "median_sits_among": 2.5}, "ordinary_with_capped": {"games": 515, "games_with_sit": 14, "share": 2.7, "sits": 32, "median_sits_among": 1.5}}


## The C effects (nethack-c/upstream/src, NetHack 5.0.1)

| event | Luck | message | where |
|---|---|---|---|
| mirror broken by a melee hit | -2 | "You break the mirror.  That's bad luck!" | uhitm.c:1130-1133 |
| mirror broken by a kick, a throw or any hero-caused break | -2 | "A mirror shatters into a thousand pieces!" | dokick.c:444-445 and 1722-1724, dothrow.c:2494-2496 |
| egg laid by you broken | -1 each, at most -5 | "Splat!" | dokick.c:448-450 and 1727-1729, dothrow.c:2526-2528, uhitm.c:1196-1200 |
| pet killed by you | -1 (mon.c:3665), alignment -15 | "You hear the rumble of distant thunder..." (hallucinating: "You hear the studio audience applaud!"); there is no "shrieks of anguish" line in 5.0.1 | mon.c:3665, 3702-3712 |
| peaceful killed by you | -1 half of the time, alignment -5 | none of its own | mon.c:3665, 3722 |
| human peaceful or watchman killed, hero not chaotic | -2 more, telepathy lost | "You murderer!" | mon.c:3648-3662 |
| co-aligned unicorn killed | -5 | "You feel guilty..." | mon.c:3666-3669 |
| quest leader killed | -20, god angry +7 | "That was a bad idea..." | mon.c:3677-3682 |
| quest guardian killed | -4 | "That was probably a bad idea..." (hallucinating: "Whoopsie-daisy!") | mon.c:3688-3694 |
| hero's own race eaten (not for Orcs and Cavemen) | -2 to -5 (rn1(4,2)), permanent aggravate monster | "You cannibal!  You will regret this!" | eat.c:770-786 |
| gem thrown to a unicorn, co-aligned | +5 identified, +2 named or guessed, +1 unknown | "The X unicorn gratefully accepts your gift." | dothrow.c:2330-2332, 2345-2347, 2360-2362 |
| gem thrown to a unicorn, cross-aligned | random -3 to +3 identified, -1 to +1 otherwise | "... hesitatingly accepts your gift." | dothrow.c:2333-2335, 2348-2350, 2363-2365 |
| worthless glass or other non-gem thrown, unidentified | 0 | "... graciously accepts your gift."; identified or named non-gems: "... is not interested in your junk." | dothrow.c:2336-2339 (identified or named non-gem), 2366-2368 (unknown) |
| throne: curse | -1, or -rnd(2) if Luck is above 1; blinded 250 to 349 turns; at Luck 0 or less a random curse instead | "A curse upon thee for sitting upon this most holy throne!" | sit.c:134-142 |
| throne: luck is changing | +1 when Luck + rn2(5) is below 0, else a wish | "You feel your luck is changing." / "You may wish for an object." | sit.c:104-110 |
| throne: genocide, audience, others | no Luck | "By thine Imperious order, Sire..." and so on | sit.c:57-205; each sit has a 1 in 3 chance of an effect (sit.c:45), then 1 in 13 for each of the 13 effects |
| Archeologist puts on a fedora / takes it off | +1 / -1 | none | do_wear.c:437-440 and 523-526 |
| Archeologist wearing a fedora at a timeout | Luck times out toward +1, not 0 | none | timeout.c:603-604; the starting fedora is set with setworn (u_init.c:1271), so it gives no +1 until the first timeout (turn 600) |
| full moon at the start | +1 (and times out toward +1) | "You are lucky!  Full moon tonight." | allmain.c:58-61, timeout.c:595 |
| new moon at the start | none in 5.0.1 (every hissing cockatrice starts stoning, uhitm.c:4245) | "Be careful!  New moon tonight." | allmain.c:62 |
| Friday the 13th at the start | -1 (and times out toward -1, so prayer fails all day at Luck below 0) | "Watch out!  Bad things can happen on Friday the 13th." | allmain.c:65-68, timeout.c:597 |
| a save and restore | the moon and Friday adjustments are taken off at save and put back at restore | none | save.c:141-145 |
| prayer too soon | -3, prayer timeout up, god angry +1, then the angry-god roll | "You feel that X is displeased." is its mildest result; "Thou must relearn thy lessons!" (level lost), "Thou hast angered me." (curse, minions, lightning) | pray.c:2152-2154, 2318-2322, angrygods 700-790 |
| prayer with Luck below 0 | the angry-god roll with the Luck-weighted anger | as above | pray.c:2155-2156, 2323-2324 |
| altar converted to your god / the attempt fails | +1 / -1 | "You feel the power of X increase." / "Unluckily, you feel the power of X decrease." | pray.c:1667 and 1688 |
| you convert to the altar's god / sacrifice rejected | -3 / -5 | "Beware, Conversion is costly" | pray.c:1646 and 1653 |
| another god's altar desecrated (dig, kick, eat, engrave, sit) | -1 (5% -2) when Luck is above -5, odds falling toward -5; or Wis -1 and alignment -1 on your own altar | "Thou shalt pay, infidel!" / "How darest thou desecrate my altar!" | pray.c:2652-2673, callers dig.c:428, dokick.c:1071, eat.c:3776, engrave.c:1016, sit.c:532 |
| fake Amulet sacrificed | -1 unidentified / -3 known | "You realize you have made a mistake." | pray.c:1611-1622 |
| attacking a blinded floating eye | -1 with chance 1 in 500 | "The blind floating eye cannot defend itself." | uhitm.c:6048-6052 |
| elf wielding an iron weapon | would be -1, but the code is under `#if 0` | "You have an uneasy feeling about wielding cold iron." | wield.c:253-260 (disabled) |
| magic whistle sends a pet onto a deadly trap | -1 | none | apply.c:584 |
| Sokoban rule broken | -1 | see the book | trap.c:7043 |


## Recommendations for the Luck section

Verdict language: DIFFERENT means the 5th to 95th percentile intervals of account resamples do not overlap; counts are lower bounds from partial recordings.

- List (strong players differ): throwing identified gems to a co-aligned unicorn. The book's line "Ascenders seldom bother" does not hold in these recordings: 37 strong games threw an identified gem that was accepted gratefully, 30% of the 125 strong games that met a co-aligned unicorn (22 of 70 such accounts; 28 ascended and 10 near-ascended games), against 1 of 24 ordinary games. Add the 3 values (+5, +2, +1) and that glass gives nothing.
- List (strong players differ): the throne. 14% of strong games sit on a throne (median 4 sits among those) against 2% of ordinary games; 3.5% of strong games got a wish and 3.0% a genocide that way. The Luck effects are small: a curse costs 1 or 2 Luck only when Luck is positive, and a wish needs Luck + rn2(5) of 0 or more, so bad Luck can turn the wish into +1 Luck.
- List (same for everyone, but cheap to state and rare to know): Friday the 13th is -1 Luck all game and the timeout target is -1, so prayer fails until you raise Luck; full moon is +1. 12% of games start on a full moon and 0.5% on Friday the 13th (clock of the start time, checked against the message in 99% of recorded games). Strong players are not different.
- List (same for everyone): killing your pet is -1 Luck and -15 alignment ("rumble of distant thunder"); praying too soon is -3 Luck; desecrating an altar of another god (kick, dig, eat, engrave, sit) is -1; Archeologist fedora is +1. Strong players kill pets as often as others by rate.
- Skip: elves and iron (code disabled in 5.0.1), attacking a blind monster (1 in 500, never seen), quest leader (-20) and guardians (-4; never seen), breaking a mirror (one kicked mirror in 742 games, none in melee; the book line stays), eggs, magic whistle.
- Alignment text, not Luck: the Monk "You feel guilty." is -1 alignment per meat meal. 38% of strong Monk games (9 of 24) show it, median 3 times among those, against 10% (1 of 10) of ordinary Monk games and 22% (5 of 23) with the capped accounts; the intervals overlap. The strong ones eat floating eye and wraith corpses on purpose.


## Unicorns

{
 "strong": {
  "games": 463,
  "games_meeting_any_unicorn": 202,
  "share_any": 43.6,
  "games_meeting_coaligned": 125,
  "share_coaligned": 27.0,
  "games_that_threw_gem": 45,
  "thrown_share_of_coaligned_games": 35.2,
  "gifts": 94,
  "by_kind": {
   "uni_gracious": 8,
   "uni_grateful": 72,
   "uni_hesitant": 11,
   "uni_junk": 3
  },
  "grateful_by_name_class": {
   "guess": 11,
   "identified": 59,
   "unknown": 2
  },
  "hesitant_by_name_class": {
   "identified": 8,
   "unidentified": 2,
   "guess": 1
  },
  "gracious_by_name_class": {
   "unidentified": 8
  },
  "games_grateful_identified": 37,
  "accounts_grateful_identified": 22,
  "accounts_meeting_coaligned": 70,
  "median_identified_per_game": 1,
  "games_grateful_any": 38,
  "thrown_samples": [
   "agate stone",
   "amber stone",
   "amethyst stone",
   "aquamarine stone",
   "chrysoberyl stone",
   "citrine stone",
   "diamond",
   "emerald",
   "fluorite stone",
   "garnet stone",
   "gem called black x",
   "gem called gem",
   "gem called goot black",
   "gem called white val1"
  ]
 },
 "ordinary": {
  "games": 279,
  "games_meeting_any_unicorn": 64,
  "share_any": 22.9,
  "games_meeting_coaligned": 24,
  "share_coaligned": 8.6,
  "games_that_threw_gem": 7,
  "thrown_share_of_coaligned_games": 16.7,
  "gifts": 10,
  "by_kind": {
   "uni_grateful": 2,
   "uni_hesitant": 1,
   "uni_junk": 3,
   "uni_gracious": 4
  },
  "grateful_by_name_class": {
   "identified": 1,
   "unidentified": 1
  },
  "hesitant_by_name_class": {
   "unidentified": 1
  },
  "gracious_by_name_class": {
   "unidentified": 4
  },
  "games_grateful_identified": 1,
  "accounts_grateful_identified": 1,
  "accounts_meeting_coaligned": 21,
  "median_identified_per_game": 1,
  "games_grateful_any": 2,
  "thrown_samples": [
   "garnet stone",
   "gem called gem",
   "gem called glass",
   "gem called violet gem",
   "green gem",
   "violet gem",
   "yellow gem",
   "yellowish brown gem"
  ]
 },
 "ordinary_with_capped": {
  "games": 656,
  "games_meeting_any_unicorn": 165,
  "share_any": 25.2,
  "games_meeting_coaligned": 66,
  "share_coaligned": 10.1,
  "games_that_threw_gem": 18,
  "thrown_share_of_coaligned_games": 19.7,
  "gifts": 29,
  "by_kind": {
   "uni_grateful": 14,
   "uni_hesitant": 5,
   "uni_gracious": 7,
   "uni_junk": 3
  },
  "grateful_by_name_class": {
   "identified": 11,
   "unidentified": 3
  },
  "hesitant_by_name_class": {
   "unidentified": 2,
   "identified": 2,
   "guess": 1
  },
  "gracious_by_name_class": {
   "unidentified": 7
  },
  "games_grateful_identified": 7,
  "accounts_grateful_identified": 5,
  "accounts_meeting_coaligned": 46,
  "median_identified_per_game": 1,
  "games_grateful_any": 9,
  "thrown_samples": [
   "black gem",
   "diamond",
   "emerald",
   "garnet stone",
   "gem called gem",
   "gem called glass",
   "gem called violet gem",
   "green gem",
   "jade stone",
   "jasper stone",
   "jet stone",
   "obsidian stone",
   "opal",
   "orange gem"
  ]
 }
}

## Throne

{
 "strong": {
  "sits": 312,
  "games_with_sit": 66,
  "accounts_with_sit": 48,
  "median_sits_among": 4.0,
  "outcomes": {
   "nothing_out_of_place": {
    "sits": 160,
    "games": 51
   },
   "vanished": {
    "sits": 102,
    "games": 57
   },
   "nothing_comfortable": {
    "sits": 38,
    "games": 9
   },
   "vlad": {
    "sits": 22,
    "games": 11
   },
   "wish": {
    "sits": 17,
    "games": 16
   },
   "genocide": {
    "sits": 15,
    "games": 14
   },
   "attr_loss": {
    "sits": 11,
    "games": 9
   },
   "no_gold": {
    "sits": 10,
    "games": 9
   },
   "shock": {
    "sits": 10,
    "games": 10
   },
   "heal": {
    "sits": 9,
    "games": 9
   },
   "confused": {
    "sits": 8,
    "games": 6
   },
   "map": {
    "sits": 7,
    "games": 6
   },
   "attr_gain": {
    "sits": 7,
    "games": 7
   },
   "curse": {
    "sits": 7,
    "games": 6
   },
   "teleport": {
    "sits": 7,
    "games": 6
   },
   "audience": {
    "sits": 5,
    "games": 5
   },
   "see_inv": {
    "sits": 4,
    "games": 4
   },
   "identify": {
    "sits": 3,
    "games": 3
   },
   "grease": {
    "sits": 2,
    "games": 2
   },
   "acid": {
    "sits": 1,
    "games": 1
   }
  },
  "sits_with_no_listed_outcome": 13
 },
 "ordinary": {
  "sits": 14,
  "games_with_sit": 6,
  "accounts_with_sit": 5,
  "median_sits_among": 2.0,
  "outcomes": {
   "nothing_out_of_place": {
    "sits": 10,
    "games": 5
   },
   "vanished": {
    "sits": 5,
    "games": 5
   },
   "identify": {
    "sits": 2,
    "games": 2
   },
   "audience": {
    "sits": 1,
    "games": 1
   },
   "attr_gain": {
    "sits": 1,
    "games": 1
   },
   "curse": {
    "sits": 1,
    "games": 1
   },
   "heal": {
    "sits": 1,
    "games": 1
   },
   "teleport": {
    "sits": 1,
    "games": 1
   },
   "attr_loss": {
    "sits": 1,
    "games": 1
   }
  },
  "sits_with_no_listed_outcome": 1
 },
 "ordinary_with_capped": {
  "sits": 40,
  "games_with_sit": 19,
  "accounts_with_sit": 12,
  "median_sits_among": 1,
  "outcomes": {
   "nothing_out_of_place": {
    "sits": 31,
    "games": 16
   },
   "vanished": {
    "sits": 19,
    "games": 17
   },
   "identify": {
    "sits": 4,
    "games": 4
   },
   "shock": {
    "sits": 2,
    "games": 2
   },
   "confused": {
    "sits": 2,
    "games": 2
   },
   "attr_gain": {
    "sits": 2,
    "games": 2
   },
   "teleport": {
    "sits": 2,
    "games": 2
   },
   "audience": {
    "sits": 1,
    "games": 1
   },
   "genocide": {
    "sits": 1,
    "games": 1
   },
   "curse": {
    "sits": 1,
    "games": 1
   },
   "heal": {
    "sits": 1,
    "games": 1
   },
   "attr_loss": {
    "sits": 1,
    "games": 1
   }
  },
  "sits_with_no_listed_outcome": 2
 }
}

## Monk, "You feel guilty."

{
 "strong": {
  "monk_games": 24,
  "accounts": 21,
  "games_guilty": 9,
  "share": 37.5,
  "interval": [
   20.7,
   54.5
  ],
  "total": 46,
  "median_among": 3,
  "max": 15,
  "scroll_guilt": 1,
  "by_kind": {
   "corpse": 36,
   "other": 10
  },
  "per_1000_observed_turns": 0.292,
  "examples": [
   [
    "There is a wraith corpse here; eat it? [ynq] (n)",
    "You see here a wraith corpse."
   ],
   [
    "There is a floating eye corpse here; eat it? [ynq] (n)",
    "You see here a floating eye corpse."
   ],
   [
    "There is a floating eye corpse here; eat it? [ynq] (n)",
    "You see here a floating eye corpse."
   ],
   []
  ],
  "well_covered_games": 1,
  "well_covered_share": 100.0
 },
 "ordinary": {
  "monk_games": 10,
  "accounts": 9,
  "games_guilty": 1,
  "share": 10.0,
  "interval": [
   0.0,
   30.0
  ],
  "total": 1,
  "median_among": 1,
  "max": 1,
  "scroll_guilt": 0,
  "by_kind": {
   "corpse": 0,
   "other": 1
  },
  "per_1000_observed_turns": 0.022,
  "examples": [
   []
  ],
  "well_covered_games": 2,
  "well_covered_share": 0.0
 },
 "ordinary_with_capped": {
  "monk_games": 23,
  "accounts": 15,
  "games_guilty": 5,
  "share": 21.7,
  "interval": [
   4.5,
   41.7
  ],
  "total": 37,
  "median_among": 3,
  "max": 17,
  "scroll_guilt": 0,
  "by_kind": {
   "corpse": 28,
   "other": 9
  },
  "per_1000_observed_turns": 0.26,
  "examples": [
   [
    "There is a hobbit corpse here; eat it? [ynq] (n)",
    "Things that are here:"
   ],
   [
    "There is a fox corpse here; eat it? [ynq] (n)",
    "You see here a fox corpse."
   ],
   [
    "There is a gnome lord corpse here; eat it? [ynq] (n)"
   ],
   [
    "There is a bugbear corpse here; eat it? [ynq] (n)",
    "You see here a bugbear corpse."
   ]
  ],
  "well_covered_games": 11,
  "well_covered_share": 27.3
 },
 "verdict": "NOT DIFFERENT"
}

## Archeologist fedora

{
 "strong": {
  "arc_games": 26,
  "accounts": 23,
  "took_fedora_off": 8,
  "share_off": 30.8,
  "put_fedora_on": 3,
  "share_on": 11.5,
  "dumplogs": 24,
  "fedora_worn_at_end": 0,
  "fedora_in_pack_not_worn": 1,
  "helm_worn_instead": [
   [
    "helm of brilliance",
    10
   ],
   [
    "elven leather helm",
    4
   ],
   [
    "helm of caution",
    2
   ],
   [
    "helm of opposite alignment",
    2
   ],
   [
    "burnt +7 elven leather helm",
    1
   ],
   [
    "helm of telepathy",
    1
   ]
  ]
 },
 "ordinary": {
  "arc_games": 19,
  "accounts": 12,
  "took_fedora_off": 12,
  "share_off": 63.2,
  "put_fedora_on": 4,
  "share_on": 21.1
 },
 "ordinary_with_capped": {
  "arc_games": 79,
  "accounts": 26,
  "took_fedora_off": 55,
  "share_off": 69.6,
  "put_fedora_on": 11,
  "share_on": 13.9
 }
}

## Moon and Friday the 13th

{
 "strong": {
  "games_from_start": 159,
  "accounts": 95,
  "full": 25,
  "new": 22,
  "fri13": 0,
  "share_full": 15.7,
  "interval_full": [
   11.8,
   20.4
  ],
  "share_new": 13.8,
  "interval_new": [
   9.3,
   18.4
  ],
  "share_fri13": 0.0,
  "interval_fri13": [
   0.0,
   0.0
  ]
 },
 "ordinary": {
  "games_from_start": 197,
  "accounts": 121,
  "full": 32,
  "new": 35,
  "fri13": 0,
  "share_full": 16.2,
  "interval_full": [
   11.5,
   21.3
  ],
  "share_new": 17.8,
  "interval_new": [
   12.7,
   23.2
  ],
  "share_fri13": 0.0,
  "interval_fri13": [
   0.0,
   0.0
  ]
 },
 "ordinary_with_capped": {
  "games_from_start": 481,
  "accounts": 177,
  "full": 71,
  "new": 76,
  "fri13": 0,
  "share_full": 14.8,
  "interval_full": [
   12.0,
   17.7
  ],
  "share_new": 15.8,
  "interval_new": [
   12.5,
   19.4
  ],
  "share_fri13": 0.0,
  "interval_fri13": [
   0.0,
   0.0
  ]
 },
 "calendar_all_uncapped_games_1000_turns": {
  "games": 17498,
  "full": 2093,
  "new": 2328,
  "fri13": 83,
  "share_full": 12.0,
  "share_new": 13.3,
  "share_fri13": 0.5
 },
 "calendar_strong": {
  "games": 463,
  "full": 60,
  "new": 65,
  "fri13": 4
 },
 "calendar_ordinary": {
  "games": 279,
  "full": 44,
  "new": 55,
  "fri13": 0
 },
 "calendar_check_recorded_vs_clock": [
  [
   [
    "new",
    "new",
    false,
    false
   ],
   98
  ],
  [
   [
    "none",
    "none",
    false,
    false
   ],
   443
  ],
  [
   [
    "full",
    "full",
    false,
    false
   ],
   95
  ],
  [
   [
    "full",
    "none",
    false,
    false
   ],
   1
  ],
  [
   [
    "none",
    "new",
    false,
    false
   ],
   3
  ]
 ]
}

## Cannibalism by race and role

[[["ordinary_with_capped", "Elf", "Pri"], 3], [["strong", "Elf", "Wiz"], 1], [["strong", "Hum", "Val"], 1], [["strong", "Hum", "Wiz"], 1], [["strong", "Hum", "Bar"], 1], [["strong", "Hum", "Mon"], 1], [["ordinary", "Dwa", "Val"], 1], [["ordinary_with_capped", "Dwa", "Arc"], 1], [["ordinary_with_capped", "Elf", "Wiz"], 1], [["ordinary_with_capped", "Gno", "Arc"], 1], [["ordinary_with_capped", "Dwa", "Val"], 1]]

Contexts:
- ["strong", "Elf", "Wiz", "You cannibal!", ["You have a bad feeling deep inside.", "You eat the Elvenqueen's brain!"]]
- ["strong", "Hum", "Val", "You cannibal!", ["This lieutenant corpse is tough.", "There is a lieutenant corpse here; eat it? [ynq] (n)"]]
- ["strong", "Hum", "Wiz", "You cannibal!", ["You feel rather light headed.", "Rotten food!"]]
- ["strong", "Hum", "Bar", "You cannibal!", ["This nurse corpse is stringy."]]
- ["strong", "Hum", "Mon", "You cannibal!", ["You seem unaffected by the poison.", "Ecch - that must have been poisonous!"]]
- ["ordinary", "Dwa", "Arc", "You cannibal!", ["This dwarf corpse is tough.", "There is a dwarf corpse here; eat it? [ynq] (n)"]]
- ["ordinary", "Elf", "Pri", "You cannibal!", ["This jackal corpse tastes okay.", "There is a jackal corpse here; eat it? [ynq] (n)"]]
- ["ordinary", "Elf", "Wiz", "You cannibal!", ["This wolf corpse is fatty.", "There is a wolf corpse here; eat it? [ynq] (n)"]]
- ["ordinary", "Gno", "Arc", "You cannibal!", []]
- ["ordinary", "Dwa", "Val", "You cannibal!", ["You consume homemade dwarf.", "Eat it? [yn] (n)"]]
- ["ordinary", "Elf", "Pri", "You cannibal!", ["This coyote corpse is fatty.", "There is a coyote corpse here; eat it? [ynq] (n)"]]
- ["ordinary", "Elf", "Pri", "You cannibal!", ["This jackal corpse is tough."]]

## Verbatim examples

- mirror_any: []
- pet_killed: ["You hear the rumble of distant thunder...", "You hear the rumble of distant thunder...distant thunder...", "You hear the studio audience applaud!"]
- murderer: ["You murderer!"]
- cannibal: ["You cannibal!"]
- uni_grateful: ["The black unicorn gratefully accepts your gift.", "The white unicorn gratefully accepts your gift.", "The gray unicorn gratefully accepts your gift."]
- uni_hesitant: ["The white unicorn hesitatingly accepts your gift.", "The gray unicorn hesitatingly accepts your gift."]
- uni_gracious: ["The black unicorn graciously accepts your gift.", "The white unicorn graciously accepts your gift.", "The gray unicorn graciously accepts your gift."]
- sit_throne: []
- blind_mon: ["The blind floating eye cannot defend itself."]
- quest_bad: []
- p_displeased: ["You feel that Set is displeased.", "You feel that Tyr is displeased.", "You feel that Odin is displeased."]
- p_angered: ["The voice of Ptah booms out: \"Thou hast angered me.\"", "The voice of Tyr booms out: \"Thou hast angered me.\"", "The voice of Camaxtli booms: \"Thou hast angered me.\""]
- unicorn_guilt: ["You feel guilty..."]
