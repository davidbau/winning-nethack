# The first 15,000 turns: ascenders against ordinary games

Ordinary = games of 5,000+ turns that ended above Dlvl 20 without entering Gehennom (240 accounts with pieces starting before turn 15,000). Ascenders: 75 accounts have a piece that starts before turn 15,000, but their pieces are mostly short late starts.

**The sample rule is not met.** Only 16 ascender accounts have 300 or more observed turns in the 0 to 5,000 window (17 at 200, 16 at 1,000); 12 in 5,000 to 10,000; 10 in 10,000 to 15,000. The rule asks for 30. Everything below is read at 300 observed turns and the ascender n is shown. Treat it as direction, not rates. Intervals are 5th to 95th percentile of account resamples and are wide.

Detectors infer commands from screens. Unreliable ones are left out of the rankings: `kick` (the "In what direction?" prompt is shared by many commands), `eat_done` (matches "You finish your prayer"), `pray_good` (matches "You feel much better"), `gray_see` and `gray_pick` (match inventory listings), `elb_read` (matches stepping on an engraving), `engrave_elb` (the typed text is often split by cursor moves, so Elbereth is undercounted; use `engrave_dust`, all engrave prompts), `fountain_quaff` (counts the prompt, answered or not), `shop_enter` (includes zoos and other "Welcome to" rooms).

## Accounts per window

| Window | Ascender accounts | Ordinary accounts |
|---|---|---|
| 0-2k | 16 | 198 |
| 0-5k | 16 | 206 |
| 5-10k | 12 | 145 |
| 10-15k | 10 | 44 |
| 0-15k | 16 | 224 |

At a threshold of 1,000 observed turns: 0-2k [16, 187]; 0-5k [16, 193]; 5-10k [11, 117]; 10-15k [10, 30]; 0-15k [16, 206].

## Survivorship

| | Ascenders | Ordinary |
|---|---|---|
| Games with a result row | 36 | 686 |
| Median game length (turns) | 50370 | 7881 |
| Share still alive at 2000 | 97% | 100% |
| Share still alive at 5000 | 97% | 100% |
| Share still alive at 10000 | 97% | 31% |
| Share still alive at 15000 | 97% | 10% |
| Pieces recorded from the start that cover turn 2000 | 29 | 463 |
| Pieces recorded from the start that cover turn 5000 | 22 | 297 |
| Pieces recorded from the start that cover turn 10000 | 11 | 51 |
| Pieces recorded from the start that cover turn 15000 | 6 | 15 |

The ordinary group is defined as 5,000+ turns, so 100% are alive at 5,000 by construction; only 31% reach 10,000 and 10% reach 15,000. Ordinary games compared at 10,000 and 15,000 are the survivors (the strongest 10 to 30% of the ordinary group), which makes the later windows a conservative contrast. The ascender games with a result row are 36 (97% alive; one ascender game is shorter than 15,000 turns).

## Pace at 2,000, 5,000, 10,000 and 15,000 turns (median, quartiles, n games observed at that turn)

| Turn | Group | XL | max HP | AC | max Dlvl (from-start pieces) |
|---|---|---|---|---|---|
| 2000 | ascender | 5 (4-6) n=32 | 45 (35-63) n=20 | 2 (0-4) n=32 | 5 (4-6) n=28 |
| 2000 | ordinary | 4 (3-5) n=430 | 32 (25-40) n=345 | 6 (3-8) n=430 | 5 (4-6) n=428 |
| 5000 | ascender | 7 (7-7) n=26 | 57.5 (48-76) n=14 | -0.5 (-1-2) n=26 | 7 (7-8) n=21 |
| 5000 | ordinary | 7 (6-7) n=302 | 50 (40-62) n=238 | 2 (-1-6) n=302 | 7 (6-8) n=276 |
| 10000 | ascender | 9 (9-9) n=18 | 80.5 (71-93) n=10 | -3 (-6--1) n=18 | 10.5 (10-11) n=10 |
| 10000 | ordinary | 9 (7-9) n=61 | 62 (50-77) n=45 | -1 (-5-5) n=61 | 8 (6-10) n=50 |
| 15000 | ascender | 10 (10-11) n=17 | 88 (80-112) n=11 | -4 (-10--3) n=17 | 11 (11-11) n=6 |
| 15000 | ordinary | 9 (7-10) n=19 | 61 (32-81) n=11 | 1 (-3-4) n=19 | 9 (4-12) n=15 |

Ascenders are one level ahead at 2,000 turns (XL 5 against 4) and have 13 more max HP and 4 points better AC; at 5,000 the XL is the same (7) and the AC gap is 2.5; at 10,000 and 15,000 the XL is 9 and 10 against 9 and 9, max HP 80 and 88 against 62 and 61, AC -3 and -4 against -1 and +1, and max Dlvl 10.5 against 8 at 10,000. Ascender n at 10,000 and 15,000 is 17 to 18 games from 10 accounts.

## Milestones reached by the cutoff (games recorded from the start that cover the cutoff)

Share of games that show the event by that turn; "x/n (accounts)". Ascender n is 22, 11 and 6.

| Milestone | 5,000 asc | 5,000 ord | 10,000 asc | 10,000 ord | 15,000 asc | 15,000 ord |
|---|---|---|---|---|---|---|
| minetown_izchak | 10/22 (45%) | 72/297 (24%) | 6/11 (55%) | 29/51 (57%) | 5/6 (83%) | 8/15 (53%) |
| temple_entered | 15/22 (68%) | 100/297 (34%) | 10/11 (91%) | 31/51 (61%) | 6/6 (100%) | 8/15 (53%) |
| altar_use | 14/22 (64%) | 141/297 (47%) | 10/11 (91%) | 29/51 (57%) | 6/6 (100%) | 7/15 (47%) |
| holy_water | 4/22 (18%) | 27/297 (9%) | 6/11 (55%) | 10/51 (20%) | 5/6 (83%) | 5/15 (33%) |
| marker_write | 2/22 (9%) | 10/297 (3%) | 2/11 (18%) | 6/51 (12%) | 2/6 (33%) | 2/15 (13%) |
| gift | 3/22 (14%) | 4/297 (1%) | 1/11 (9%) | 0/51 (0%) | 1/6 (17%) | 0/15 (0%) |
| shop_entered | 21/22 (95%) | 227/297 (76%) | 10/11 (91%) | 38/51 (75%) | 6/6 (100%) | 8/15 (53%) |
| first_pray | 11/22 (50%) | 180/297 (61%) | 8/11 (73%) | 41/51 (80%) | 6/6 (100%) | 13/15 (87%) |
| gray_stone_picked | 11/22 (50%) | 92/297 (31%) | 9/11 (82%) | 27/51 (53%) | 6/6 (100%) | 9/15 (60%) |
| fountain_quaffed | 0/22 (0%) | 32/297 (11%) | 0/11 (0%) | 9/51 (18%) | 0/6 (0%) | 2/15 (13%) |
| elbereth | 10/22 (45%) | 68/297 (23%) | 7/11 (64%) | 20/51 (39%) | 6/6 (100%) | 9/15 (60%) |

The by-turn milestones Mines entry, Sokoban entry and prize are not visible on screen as messages. Share of games that ever reached them, among games lasting at least the cutoff (end-of-game achievement flags, so not by-cutoff):

| Games lasting at least | Group | n | Mines | Minetown | Sokoban | Soko prize | Mines luckstone | Temple |
|---|---|---|---|---|---|---|---|---|
| 5000 | ascender | 35 | 100% | 100% | 100% | 83% | 91% | 100% |
| 5000 | ordinary | 686 | 92% | 73% | 38% | 6% | 10% | 60% |
| 10000 | ascender | 35 | 100% | 100% | 100% | 83% | 91% | 100% |
| 10000 | ordinary | 213 | 94% | 87% | 66% | 17% | 23% | 76% |
| 15000 | ascender | 35 | 100% | 100% | 100% | 83% | 91% | 100% |
| 15000 | ordinary | 67 | 96% | 88% | 79% | 33% | 36% | 81% |

Among ordinary games that last 15,000 turns, 79% enter Sokoban and 33% finish it, against 100% and 83% for ascenders; Sokoban entry and prize are what separates them most.

## Rates per 1,000 observed turns, 0-5k (ascender n=16 accounts, ordinary n=206)

Pooled rate, per-account median, share of accounts using it, ratio of pooled rates with 90% interval. Sorted by ratio; * = interval excludes 1.

| Signal | Asc pooled (events) | Ord pooled (events) | Asc median | Ord median | Share asc / ord | Ratio [90%] |
|---|---|---|---|---|---|---|
| apply_prompt | 90.69 (14695) | 13.64 (30140) | 6.30 | 2.33 | 100% / 86% | 6.6 [0.5-13.8] |
| temple | 6.97 (1129) | 1.21 (2676) | 0.40 | 0.00 | 69% / 40% | 5.8 [0.7-12.1] |
| travel | 71.43 (11575) | 16.24 (35880) | 4.76 | 0.40 | 81% / 54% | 4.4 [0.2-9.0] |
| marker_write | 0.05 (8) | 0.01 (26) | 0.00 | 0.00 | 12% / 5% | 4.2 [0.0-13.0] |
| farlook | 25.73 (4170) | 6.22 (13741) | 4.67 | 0.62 | 81% / 68% | 4.1 [0.6-7.4] |
| petdeath | 0.28 (45) | 0.07 (150) | 0.00 | 0.00 | 12% / 8% | 4.1 [0.0-14.0] |
| shop_enter | 8.04 (1303) | 2.36 (5217) | 0.82 | 0.50 | 88% / 80% | 3.4 [0.8-5.8] |
| autopickup_toggle | 0.94 (152) | 0.32 (698) | 0.00 | 0.00 | 44% / 24% | 3.0 [0.2-6.6] |
| swap | 14.65 (2374) | 5.18 (11450) | 0.99 | 0.10 | 75% / 53% | 2.8 [0.3-7.4] |
| altar_look | 1.95 (316) | 0.76 (1682) | 0.20 | 0.07 | 62% / 52% | 2.6 [0.5-4.4] |
| annotate | 3.27 (530) | 1.35 (2983) | 0.00 | 0.00 | 38% / 32% | 2.4 [0.1-6.9] |
| izchak | 2.78 (450) | 1.18 (2607) | 0.22 | 0.00 | 56% / 29% | 2.4 [0.5-8.5] |
| bought | 5.81 (941) | 2.71 (5986) | 1.13 | 0.31 | 88% / 62% | 2.1 [0.6-4.1] |
| hungry_msg | 8.52 (1380) | 4.04 (8930) | 1.19 | 1.31 | 94% / 90% | 2.1 [0.5-3.6] |
| engrave_dust | 8.77 (1421) | 4.17 (9223) | 0.44 | 0.40 | 69% / 64% | 2.1 [0.2-4.3] |
| pickup_menu | 9.02 (1462) | 4.66 (10305) | 10.00 | 4.18 | 100% / 99% | 1.9 [1.6-2.2]* |
| sold | 8.31 (1347) | 4.42 (9760) | 1.16 | 0.43 | 88% / 64% | 1.9 [0.5-3.3] |
| corpse_eat | 4.06 (658) | 2.71 (5991) | 1.36 | 1.18 | 100% / 90% | 1.5 [0.5-2.4] |
| callmon | 0.66 (107) | 0.47 (1041) | 0.20 | 0.00 | 62% / 46% | 1.4 [0.4-2.9] |
| find_hidden | 5.44 (882) | 4.16 (9194) | 1.44 | 1.89 | 94% / 91% | 1.3 [0.4-2.1] |
| holy_altar | 0.04 (6) | 0.03 (74) | 0.00 | 0.00 | 12% / 11% | 1.1 [0.0-3.3] |
| dig | 3.27 (530) | 3.17 (7007) | 0.20 | 0.00 | 50% / 42% | 1.0 [0.1-2.2] |
| pray_begin | 0.81 (132) | 0.94 (2067) | 0.22 | 0.17 | 62% / 62% | 0.9 [0.3-1.6] |
| offer | 0.42 (68) | 0.49 (1080) | 0.00 | 0.00 | 19% / 29% | 0.9 [0.1-1.7] |
| overview | 0.14 (22) | 0.17 (377) | 0.00 | 0.00 | 44% / 32% | 0.8 [0.4-1.5] |
| count | 4.57 (740) | 6.30 (13924) | 3.80 | 1.75 | 75% / 70% | 0.7 [0.4-1.2] |
| fountain_dip | 0.24 (39) | 0.47 (1042) | 0.00 | 0.00 | 19% / 22% | 0.5 [0.0-1.6] |
| multishot | 1.09 (177) | 3.25 (7186) | 0.00 | 0.00 | 19% / 20% | 0.3 [0.0-1.1] |
| hw_dip | 0.01 (1) | 0.02 (47) | 0.00 | 0.00 | 6% / 2% | 0.3 [0.0-10.5] |
| weak_msg | 0.07 (12) | 0.68 (1498) | 0.00 | 0.00 | 12% / 30% | 0.1 [0.0-0.2]* |
| faint_msg | 0.01 (1) | 0.43 (945) | 0.00 | 0.00 | 6% / 27% | 0.0 [0.0-0.1]* |
| twoweap_on | 0.00 (0) | 0.01 (30) | 0.00 | 0.00 | 0% / 3% | 0.0 [0.0-0.0]* |

## Rates per 1,000 observed turns, 5-10k (ascender n=12 accounts, ordinary n=145)

Pooled rate, per-account median, share of accounts using it, ratio of pooled rates with 90% interval. Sorted by ratio; * = interval excludes 1.

| Signal | Asc pooled (events) | Ord pooled (events) | Asc median | Ord median | Share asc / ord | Ratio [90%] |
|---|---|---|---|---|---|---|
| holy_altar | 1.46 (156) | 0.06 (47) | 0.00 | 0.00 | 42% / 8% | 24.4 [2.2-131.8]* |
| fountain_dip | 12.06 (1291) | 0.82 (650) | 1.80 | 0.00 | 67% / 16% | 14.6 [2.0-55.4]* |
| hw_dip | 0.08 (9) | 0.01 (5) | 0.00 | 0.00 | 25% / 3% | 13.3 [1.1-69.7]* |
| petdeath | 0.40 (43) | 0.04 (30) | 0.00 | 0.00 | 8% / 11% | 10.6 [0.0-23.3] |
| apply_prompt | 201.11 (21524) | 21.36 (16834) | 22.70 | 5.72 | 100% / 87% | 9.4 [1.0-17.4] |
| twoweap_on | 0.09 (10) | 0.01 (8) | 0.00 | 0.00 | 8% / 4% | 9.2 [0.0-49.0] |
| travel | 129.24 (13832) | 17.30 (13630) | 4.30 | 0.94 | 75% / 53% | 7.5 [0.2-16.1] |
| temple | 11.40 (1220) | 1.53 (1208) | 0.23 | 0.00 | 50% / 41% | 7.4 [0.3-14.8] |
| marker_write | 0.19 (20) | 0.03 (25) | 0.00 | 0.00 | 25% / 6% | 5.9 [1.7-14.6]* |
| bought | 5.64 (604) | 1.11 (872) | 1.60 | 0.00 | 67% / 46% | 5.1 [1.4-10.5]* |
| callmon | 1.59 (170) | 0.34 (266) | 0.10 | 0.00 | 50% / 26% | 4.7 [0.5-10.8] |
| offer | 3.41 (365) | 1.24 (981) | 0.40 | 0.00 | 58% / 26% | 2.7 [0.4-6.6] |
| shop_enter | 3.24 (347) | 1.27 (997) | 0.17 | 0.21 | 58% / 56% | 2.6 [0.2-5.1] |
| engrave_dust | 8.47 (906) | 3.49 (2752) | 0.60 | 0.10 | 75% / 51% | 2.4 [0.1-5.8] |
| find_hidden | 6.75 (722) | 3.01 (2371) | 1.60 | 0.64 | 92% / 66% | 2.2 [0.6-4.2] |
| hungry_msg | 6.47 (692) | 3.38 (2663) | 0.95 | 1.44 | 92% / 88% | 1.9 [0.3-3.5] |
| swap | 7.00 (749) | 3.76 (2965) | 0.10 | 0.00 | 50% / 29% | 1.9 [0.2-5.1] |
| pickup_menu | 10.08 (1079) | 5.70 (4493) | 9.33 | 5.63 | 100% / 93% | 1.8 [1.4-2.1]* |
| overview | 0.26 (28) | 0.16 (130) | 0.27 | 0.00 | 58% / 29% | 1.6 [0.8-2.6] |
| annotate | 1.17 (125) | 0.79 (623) | 0.00 | 0.00 | 33% / 16% | 1.5 [0.0-4.4] |
| farlook | 10.84 (1160) | 7.54 (5942) | 4.60 | 0.88 | 83% / 64% | 1.4 [0.3-2.6] |
| sold | 6.49 (695) | 4.53 (3568) | 0.27 | 0.00 | 58% / 38% | 1.4 [0.2-3.1] |
| pray_begin | 1.49 (160) | 1.07 (843) | 0.20 | 0.28 | 67% / 59% | 1.4 [0.2-2.8] |
| weak_msg | 0.93 (100) | 0.74 (581) | 0.00 | 0.00 | 25% / 25% | 1.3 [0.0-2.4] |
| corpse_eat | 2.94 (315) | 2.36 (1858) | 0.93 | 0.97 | 100% / 79% | 1.2 [0.3-2.3] |
| altar_look | 1.37 (147) | 1.54 (1210) | 0.30 | 0.00 | 58% / 36% | 0.9 [0.2-2.0] |
| dig | 2.98 (319) | 3.74 (2949) | 0.37 | 0.00 | 58% / 41% | 0.8 [0.2-1.6] |
| izchak | 0.91 (97) | 1.96 (1546) | 0.00 | 0.00 | 42% / 26% | 0.5 [0.2-1.5] |
| count | 3.68 (394) | 7.98 (6290) | 2.31 | 1.74 | 67% / 67% | 0.5 [0.3-0.7]* |
| multishot | 1.00 (107) | 5.02 (3957) | 0.00 | 0.00 | 25% / 20% | 0.2 [0.0-0.7]* |
| autopickup_toggle | 0.02 (2) | 0.22 (173) | 0.00 | 0.00 | 8% / 12% | 0.1 [0.0-0.4]* |
| faint_msg | 0.01 (1) | 0.38 (296) | 0.00 | 0.00 | 8% / 23% | 0.0 [0.0-0.1]* |

## Rates per 1,000 observed turns, 10-15k (ascender n=10 accounts, ordinary n=44)

Pooled rate, per-account median, share of accounts using it, ratio of pooled rates with 90% interval. Sorted by ratio; * = interval excludes 1.

| Signal | Asc pooled (events) | Ord pooled (events) | Asc median | Ord median | Share asc / ord | Ratio [90%] |
|---|---|---|---|---|---|---|
| holy_altar | 1.15 (99) | 0.02 (4) | 0.20 | 0.00 | 60% / 5% | 50.1 [9.3-202.9]* |
| bought | 2.71 (234) | 0.15 (27) | 1.47 | 0.00 | 70% / 18% | 17.6 [7.2-41.0]* |
| fountain_dip | 11.08 (958) | 1.02 (178) | 0.40 | 0.00 | 50% / 18% | 10.9 [1.0-132.8] |
| marker_write | 0.19 (16) | 0.02 (3) | 0.00 | 0.00 | 40% / 2% | 10.8 [1.1-20.1]* |
| apply_prompt | 144.90 (12528) | 15.06 (2637) | 23.95 | 11.86 | 100% / 86% | 9.6 [1.9-19.2]* |
| travel | 134.46 (11626) | 14.27 (2499) | 10.57 | 0.00 | 80% / 41% | 9.4 [0.5-37.8] |
| engrave_dust | 6.82 (590) | 0.96 (169) | 0.47 | 0.00 | 70% / 30% | 7.1 [0.6-30.7] |
| temple | 5.89 (509) | 1.10 (192) | 0.60 | 0.00 | 80% / 32% | 5.4 [0.4-22.1] |
| hungry_msg | 6.28 (543) | 1.65 (289) | 1.30 | 1.05 | 100% / 66% | 3.8 [0.8-7.6] |
| shop_enter | 1.33 (115) | 0.38 (67) | 0.20 | 0.00 | 80% / 36% | 3.5 [0.4-11.8] |
| annotate | 1.33 (115) | 0.39 (69) | 0.00 | 0.00 | 40% / 20% | 3.4 [0.1-27.7] |
| weak_msg | 1.28 (111) | 0.40 (70) | 0.00 | 0.00 | 10% / 25% | 3.2 [0.0-9.3] |
| twoweap_on | 0.13 (11) | 0.04 (7) | 0.00 | 0.00 | 10% / 5% | 3.2 [0.0-16.1] |
| multishot | 6.58 (569) | 2.20 (385) | 0.00 | 0.00 | 40% / 23% | 3.0 [0.1-15.2] |
| autopickup_toggle | 0.30 (26) | 0.10 (18) | 0.00 | 0.00 | 40% / 7% | 2.9 [0.6-30.6] |
| dig | 4.42 (382) | 1.56 (274) | 0.53 | 0.00 | 70% / 36% | 2.8 [0.3-7.7] |
| pray_begin | 1.52 (131) | 0.54 (94) | 0.30 | 0.14 | 70% / 52% | 2.8 [0.7-6.3] |
| pickup_menu | 11.77 (1018) | 4.34 (760) | 8.95 | 4.16 | 100% / 86% | 2.7 [2.0-3.5]* |
| izchak | 1.01 (87) | 0.37 (65) | 0.00 | 0.00 | 30% / 16% | 2.7 [0.1-26.1] |
| callmon | 0.86 (74) | 0.32 (56) | 0.15 | 0.00 | 50% / 11% | 2.7 [0.7-25.3] |
| offer | 3.12 (270) | 1.17 (205) | 0.20 | 0.00 | 60% / 25% | 2.7 [0.4-11.8] |
| swap | 2.42 (209) | 0.91 (160) | 0.07 | 0.00 | 50% / 14% | 2.6 [0.4-61.9] |
| overview | 0.25 (22) | 0.13 (22) | 0.25 | 0.00 | 70% / 25% | 2.0 [0.9-4.2] |
| corpse_eat | 3.79 (328) | 2.08 (365) | 0.65 | 0.75 | 100% / 68% | 1.8 [0.4-5.2] |
| find_hidden | 6.11 (528) | 3.99 (699) | 1.50 | 0.38 | 90% / 52% | 1.5 [0.3-4.7] |
| farlook | 9.90 (856) | 10.70 (1874) | 1.70 | 0.33 | 80% / 57% | 0.9 [0.2-3.8] |
| altar_look | 1.69 (146) | 2.01 (352) | 0.20 | 0.00 | 60% / 34% | 0.8 [0.2-2.5] |
| sold | 1.86 (161) | 2.61 (457) | 0.50 | 0.00 | 60% / 11% | 0.7 [0.1-21.9] |
| count | 4.59 (397) | 11.84 (2074) | 3.00 | 1.68 | 80% / 64% | 0.4 [0.2-0.9]* |
| faint_msg | 0.00 (0) | 0.55 (97) | 0.00 | 0.00 | 0% / 18% | 0.0 [0.0-0.0]* |

## Rates per 1,000 observed turns, 0-15k (ascender n=16 accounts, ordinary n=224)

Pooled rate, per-account median, share of accounts using it, ratio of pooled rates with 90% interval. Sorted by ratio; * = interval excludes 1.

| Signal | Asc pooled (events) | Ord pooled (events) | Asc median | Ord median | Share asc / ord | Ratio [90%] |
|---|---|---|---|---|---|---|
| holy_altar | 0.73 (261) | 0.04 (125) | 0.06 | 0.00 | 56% / 13% | 18.6 [2.6-41.5]* |
| fountain_dip | 6.43 (2288) | 0.59 (1883) | 0.45 | 0.00 | 62% / 27% | 10.8 [1.8-22.1]* |
| apply_prompt | 137.02 (48747) | 15.76 (50069) | 9.33 | 2.92 | 100% / 88% | 8.7 [1.0-16.6]* |
| marker_write | 0.12 (44) | 0.02 (54) | 0.00 | 0.00 | 44% / 8% | 7.3 [3.1-17.4]* |
| travel | 104.09 (37033) | 16.38 (52032) | 5.55 | 0.42 | 81% / 54% | 6.4 [0.3-13.7] |
| temple | 8.04 (2859) | 1.28 (4077) | 0.58 | 0.00 | 88% / 50% | 6.3 [0.8-13.9] |
| petdeath | 0.25 (89) | 0.06 (185) | 0.00 | 0.00 | 19% / 15% | 4.3 [0.0-11.6] |
| twoweap_on | 0.06 (21) | 0.01 (45) | 0.00 | 0.00 | 12% / 6% | 4.2 [0.0-13.5] |
| offer | 1.98 (704) | 0.72 (2273) | 0.16 | 0.00 | 69% / 35% | 2.8 [0.5-5.8] |
| farlook | 17.39 (6186) | 6.82 (21674) | 4.43 | 0.75 | 94% / 73% | 2.5 [0.6-4.6] |
| shop_enter | 4.96 (1765) | 1.99 (6319) | 0.55 | 0.50 | 94% / 82% | 2.5 [0.7-4.5] |
| callmon | 0.99 (351) | 0.43 (1365) | 0.26 | 0.00 | 69% / 48% | 2.3 [0.5-4.7] |
| bought | 5.00 (1780) | 2.18 (6926) | 1.25 | 0.33 | 88% / 65% | 2.3 [0.9-4.3] |
| hw_dip | 0.04 (13) | 0.02 (54) | 0.00 | 0.00 | 38% / 4% | 2.1 [0.5-18.6] |
| engrave_dust | 8.20 (2917) | 3.83 (12166) | 0.60 | 0.41 | 75% / 63% | 2.1 [0.2-4.3] |
| pickup_menu | 10.01 (3562) | 4.91 (15581) | 10.49 | 4.46 | 100% / 99% | 2.0 [1.8-2.3]* |
| swap | 9.37 (3332) | 4.60 (14597) | 0.85 | 0.04 | 81% / 51% | 2.0 [0.3-5.4] |
| hungry_msg | 7.35 (2615) | 3.75 (11895) | 1.20 | 1.36 | 94% / 92% | 2.0 [0.5-3.5] |
| annotate | 2.16 (770) | 1.16 (3675) | 0.00 | 0.00 | 44% / 32% | 1.9 [0.1-5.3] |
| autopickup_toggle | 0.51 (180) | 0.28 (889) | 0.07 | 0.00 | 50% / 23% | 1.8 [0.4-3.6] |
| altar_look | 1.71 (609) | 1.02 (3247) | 0.29 | 0.10 | 81% / 56% | 1.7 [0.4-3.3] |
| find_hidden | 5.99 (2132) | 3.86 (12266) | 1.38 | 1.67 | 94% / 89% | 1.6 [0.5-2.8] |
| sold | 6.20 (2205) | 4.34 (13785) | 0.56 | 0.46 | 88% / 63% | 1.4 [0.4-2.5] |
| corpse_eat | 3.66 (1301) | 2.59 (8216) | 1.41 | 1.09 | 100% / 89% | 1.4 [0.5-2.5] |
| izchak | 1.78 (634) | 1.33 (4218) | 0.33 | 0.00 | 75% / 37% | 1.3 [0.4-3.7] |
| pray_begin | 1.19 (423) | 0.95 (3010) | 0.24 | 0.20 | 81% / 68% | 1.3 [0.3-2.2] |
| overview | 0.20 (72) | 0.17 (530) | 0.02 | 0.00 | 50% / 37% | 1.2 [0.7-1.9] |
| dig | 3.46 (1231) | 3.22 (10231) | 0.60 | 0.00 | 75% / 49% | 1.1 [0.2-2.1] |
| weak_msg | 0.63 (223) | 0.68 (2149) | 0.00 | 0.00 | 25% / 30% | 0.9 [0.0-2.1] |
| multishot | 2.40 (853) | 3.65 (11608) | 0.00 | 0.00 | 31% / 22% | 0.7 [0.2-1.6] |
| count | 4.30 (1531) | 7.03 (22314) | 3.55 | 1.76 | 88% / 71% | 0.6 [0.4-0.9]* |
| faint_msg | 0.01 (2) | 0.42 (1346) | 0.00 | 0.00 | 6% / 30% | 0.0 [0.0-0.1]* |

## By Dlvl band, 0 to 15,000 turns (ratio of pooled rates, ascender / ordinary)

- Dlvl 1-4: ascender n=16, ordinary n=208 accounts
- Dlvl 5-9: ascender n=15, ordinary n=183 accounts
- Dlvl 10-14: ascender n=10, ordinary n=47 accounts

Dlvl 1-4: travel 6.7; farlook 3.6; swap 3.5; overview 1.3; callmon 2.7; shop_enter 2.1; bought 2.5; engrave_dust 2.7; pray_begin 2.2; corpse_eat 1.4
Dlvl 5-9: travel 7.1; farlook 2.0; swap 1.0; overview 1.1; callmon 2.0; shop_enter 2.2; bought 2.2; engrave_dust 1.5; pray_begin 0.8; corpse_eat 1.4
Dlvl 10-14: travel 4.9; farlook 0.6; swap 2.0; overview 1.2; callmon 2.0; shop_enter 0.3; bought 1.1; engrave_dust 6.1; pray_begin 0.2; corpse_eat 0.8

## Prayer and food

| | Ascenders | Ordinary |
|---|---|---|
| First prayer turn (from-start pieces), median (quartiles), n | 2271 (1484-4266) n=23 | 2234 (1137-3782) n=320 |
| First prayer Dlvl, median | 4 | 3 |
| HP fraction at the first prayer, median | 0.54 | 0.79 |
| Prayers in the first 15,000 turns | 198 | 1496 |
| Prayers at low HP (under 1/7 or under 6) | 4% | 12% |
| Prayers within 1,500 turns after "beginning to feel weak" | 2% | 13% |

Ordinary players pray at low HP (12%) and when Weak (13%) three to eight times as often as ascenders (4% and 2%): the prayers that ascenders make are mostly not emergencies (the water-on-altar prayer is one of them); the "faint" message is 40 times less common for ascenders (0.01 against 0.42 per 1,000 turns, interval excludes 1 in every window).

Corpses eaten (top, both groups): ascended lichen 596, newt 90, rothe 84, gnome 78, floating eye 58, wolf 49, pony 44, cave spider 26; other lichen 3511, gnome 518, jackal 449, rothe 351, newt 287, shrieker 225, hill orc 202, gnome lord 189.

## Role mix

- Ascender accounts (role): Wiz 14, Tou 12, Val 10, Bar 6, Pri 6, Rog 5, Sam 5, Cav 5, Arc 4, Mon 3, Hea 2, Kni 2, Ran 1
  Race (games): Hum 26, Elf 6, Gno 3, Orc 1. Alignment (games): Neu 16, Cha 13, Law 7.
- Ordinary accounts (role): Wiz 68, Val 41, Bar 20, Tou 18, Arc 18, Rog 17, Pri 15, Ran 12, Sam 8, Hea 8, Mon 6, Kni 5, Cav 4
  Race (games): Hum 416, Elf 125, Dwa 84, Orc 32, Gno 29. Alignment (games): Cha 238, Neu 237, Law 211.

Ascender pieces here are Wizard and Tourist heavy (26 of 75 accounts), Valkyrie 10, no Dwarvish players. Ordinary accounts: Wizard 68, Valkyrie 41, and 84 dwarvish games. Role-matched contrasts (accounts with at least 8 per group, 300+ observed turns):

No role has 8 or more accounts in both groups.

## Early deaths (xlog, survivorship-biased)

- ascender accounts: 11506 games, 9749 under 5,000 turns. Top endings: quit 5420, killed by a dwarf 199, killed by a gnome 163, killed by a giant bat 147, killed by a gnome lord 138, killed by a small mimic 126, killed by a water moccasin 119, killed by a rothe 115, killed by a sewer rat 107, killed by a hobbit 102.
- ordinary accounts: 92259 games, 86754 under 5,000 turns. Top endings: quit 44037, escaped 21058, killed by a dwarf 945, killed by a small mimic 821, killed by a giant bat 799, killed by a rothe 764, killed by a gnome lord 723, killed by a gnome 643, killed by a sewer rat 497, killed by a jackal 494.

These are all games by the accounts (not the recorded pieces). Most early endings are quits and escapes; the killers are Mines dwellers (dwarf, gnome, gnome lord, rothe), small mimics, giant bats and sewer rats. The recorded ordinary group has no early deaths by construction.
