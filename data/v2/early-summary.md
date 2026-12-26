# The first 15,000 turns: ascenders against ordinary games

Ordinary = games of 5,000+ turns that ended above Dlvl 20 without entering Gehennom (240 accounts with pieces starting before turn 15,000). Ascenders: 75 accounts have a piece that starts before turn 15,000, but their pieces are mostly short late starts.

**The sample rule is not met.** Only 16 ascender accounts have 300 or more observed turns in the 0 to 5,000 window (17 at 200, 16 at 1,000); 12 in 5,000 to 10,000; 10 in 10,000 to 15,000. The rule asks for 30. Everything below is read at 300 observed turns and the ascender n is shown. Treat it as direction, not rates. Intervals are 5th to 95th percentile of account resamples and are wide.

Detectors infer commands from screens. Unreliable ones are left out of the rankings: `kick` (the "In what direction?" prompt is shared by many commands), `eat_done` (matches "You finish your prayer"), `pray_good` (matches "You feel much better"), `gray_see` and `gray_pick` (match inventory listings), `elb_read` (matches stepping on an engraving), `engrave_elb` (the typed text is often split by cursor moves, so Elbereth is undercounted; use `engrave_dust`, all engrave prompts), `fountain_quaff` (counts the prompt, answered or not), `shop_enter` (includes zoos and other "Welcome to" rooms).

## Accounts per window

| Window | Ascender accounts | Ordinary accounts |
|---|---|---|
| 0-2k | 67 | 196 |
| 0-5k | 67 | 203 |
| 5-10k | 40 | 145 |
| 10-15k | 26 | 44 |
| 0-15k | 67 | 222 |

At a threshold of 1,000 observed turns: 0-2k [62, 184]; 0-5k [62, 191]; 5-10k [38, 117]; 10-15k [26, 31]; 0-15k [62, 205].

## Survivorship

| | Ascenders | Ordinary |
|---|---|---|
| Games with a result row | 32 | 674 |
| Median game length (turns) | 50808 | 7881 |
| Share still alive at 2000 | 100% | 100% |
| Share still alive at 5000 | 100% | 100% |
| Share still alive at 10000 | 100% | 31% |
| Share still alive at 15000 | 100% | 10% |
| Pieces recorded from the start that cover turn 2000 | 110 | 466 |
| Pieces recorded from the start that cover turn 5000 | 77 | 306 |
| Pieces recorded from the start that cover turn 10000 | 39 | 51 |
| Pieces recorded from the start that cover turn 15000 | 23 | 15 |

The ordinary group is defined as 5,000+ turns, so 100% are alive at 5,000 by construction; only 31% reach 10,000 and 10% reach 15,000. Ordinary games compared at 10,000 and 15,000 are the survivors (the strongest 10 to 30% of the ordinary group), which makes the later windows a conservative contrast. The ascender games with a result row are 36 (97% alive; one ascender game is shorter than 15,000 turns).

## Pace at 2,000, 5,000, 10,000 and 15,000 turns (median, quartiles, n games observed at that turn)

| Turn | Group | XL | max HP | AC | max Dlvl (from-start pieces) |
|---|---|---|---|---|---|
| 2000 | ascender | 4 (3-5) n=113 | 35 (28-46) n=113 | 3 (0-6) n=113 | 5 (4-6) n=110 |
| 2000 | ordinary | 4 (3-5) n=467 | 35 (28-43) n=467 | 6 (3-8) n=467 | 5 (4-5) n=463 |
| 5000 | ascender | 7 (6-7) n=82 | 53.5 (47-69) n=82 | -1 (-5-1) n=82 | 7 (6-8) n=77 |
| 5000 | ordinary | 7 (6-7) n=323 | 53 (43-64) n=323 | 2 (-2-6) n=323 | 7 (6-8) n=301 |
| 10000 | ascender | 9 (8-9) n=47 | 75 (64-88) n=47 | -6 (-8--2) n=47 | 10 (9-11) n=39 |
| 10000 | ordinary | 8.5 (7-9) n=60 | 66.5 (56-81) n=60 | -0.5 (-5-5) n=60 | 8 (6-10) n=49 |
| 15000 | ascender | 10 (10-11) n=34 | 88.5 (77-108) n=34 | -6.5 (-11--4) n=34 | 11 (10-13) n=23 |
| 15000 | ordinary | 9 (8-10) n=16 | 66.5 (61-97) n=16 | 0.5 (-3-6) n=16 | 9 (5-12) n=13 |

Ascenders are one level ahead at 2,000 turns (XL 5 against 4) and have 13 more max HP and 4 points better AC; at 5,000 the XL is the same (7) and the AC gap is 2.5; at 10,000 and 15,000 the XL is 9 and 10 against 9 and 9, max HP 80 and 88 against 62 and 61, AC -3 and -4 against -1 and +1, and max Dlvl 10.5 against 8 at 10,000. Ascender n at 10,000 and 15,000 is 17 to 18 games from 10 accounts.

## Milestones reached by the cutoff (games recorded from the start that cover the cutoff)

Share of games that show the event by that turn; "x/n (accounts)". Ascender n is 22, 11 and 6.

| Milestone | 5,000 asc | 5,000 ord | 10,000 asc | 10,000 ord | 15,000 asc | 15,000 ord |
|---|---|---|---|---|---|---|
| minetown_izchak | 27/77 (35%) | 70/306 (23%) | 19/39 (49%) | 28/51 (55%) | 16/23 (70%) | 8/15 (53%) |
| temple_entered | 47/77 (61%) | 101/306 (33%) | 35/39 (90%) | 30/51 (59%) | 22/23 (96%) | 8/15 (53%) |
| altar_use | 42/77 (55%) | 144/306 (47%) | 31/39 (79%) | 28/51 (55%) | 21/23 (91%) | 7/15 (47%) |
| holy_water | 14/77 (18%) | 25/306 (8%) | 19/39 (49%) | 10/51 (20%) | 16/23 (70%) | 5/15 (33%) |
| marker_write | 5/77 (6%) | 11/306 (4%) | 4/39 (10%) | 6/51 (12%) | 5/23 (22%) | 2/15 (13%) |
| gift | 4/77 (5%) | 4/306 (1%) | 1/39 (3%) | 0/51 (0%) | 2/23 (9%) | 0/15 (0%) |
| shop_entered | 71/77 (92%) | 237/306 (77%) | 38/39 (97%) | 38/51 (75%) | 23/23 (100%) | 8/15 (53%) |
| first_pray | 37/77 (48%) | 184/306 (60%) | 30/39 (77%) | 42/51 (82%) | 20/23 (87%) | 13/15 (87%) |
| gray_stone_picked | 30/77 (39%) | 84/306 (27%) | 26/39 (67%) | 23/51 (45%) | 18/23 (78%) | 9/15 (60%) |
| fountain_quaffed | 4/77 (5%) | 33/306 (11%) | 3/39 (8%) | 10/51 (20%) | 2/23 (9%) | 2/15 (13%) |
| elbereth | 33/77 (43%) | 76/306 (25%) | 22/39 (56%) | 21/51 (41%) | 19/23 (83%) | 9/15 (60%) |

The by-turn milestones Mines entry, Sokoban entry and prize are not visible on screen as messages. Share of games that ever reached them, among games lasting at least the cutoff (end-of-game achievement flags, so not by-cutoff):

| Games lasting at least | Group | n | Mines | Minetown | Sokoban | Soko prize | Mines luckstone | Temple |
|---|---|---|---|---|---|---|---|---|
| 5000 | ascender | 32 | 100% | 100% | 100% | 81% | 91% | 100% |
| 5000 | ordinary | 674 | 92% | 73% | 38% | 6% | 10% | 60% |
| 10000 | ascender | 32 | 100% | 100% | 100% | 81% | 91% | 100% |
| 10000 | ordinary | 210 | 94% | 87% | 66% | 17% | 22% | 76% |
| 15000 | ascender | 32 | 100% | 100% | 100% | 81% | 91% | 100% |
| 15000 | ordinary | 66 | 95% | 88% | 79% | 33% | 35% | 80% |

Among ordinary games that last 15,000 turns, 79% enter Sokoban and 33% finish it, against 100% and 83% for ascenders; Sokoban entry and prize are what separates them most.

## Rates per 1,000 observed turns, 0-5k (ascender n=67 accounts, ordinary n=203)

Pooled rate, per-account median, share of accounts using it, ratio of pooled rates with 90% interval. Sorted by ratio; * = interval excludes 1.

| Signal | Asc pooled (events) | Ord pooled (events) | Asc median | Ord median | Share asc / ord | Ratio [90%] |
|---|---|---|---|---|---|---|
| marker_write | 0.05 (25) | 0.01 (26) | 0.00 | 0.00 | 7% / 5% | 3.9 [0.8-11.4] |
| autopickup_toggle | 0.81 (436) | 0.21 (455) | 0.00 | 0.00 | 31% / 24% | 3.9 [0.4-11.4] |
| twoweap_on | 0.01 (8) | 0.01 (20) | 0.00 | 0.00 | 4% / 3% | 1.6 [0.2-6.7] |
| temple | 0.88 (474) | 0.55 (1212) | 0.00 | 0.00 | 49% / 39% | 1.6 [0.7-3.0] |
| holy_altar | 0.03 (17) | 0.02 (46) | 0.00 | 0.00 | 15% / 11% | 1.5 [0.7-3.3] |
| apply_prompt | 10.58 (5718) | 7.18 (15920) | 3.20 | 2.00 | 85% / 84% | 1.5 [0.7-2.5] |
| farlook | 3.56 (1923) | 2.73 (6047) | 1.28 | 0.54 | 75% / 68% | 1.3 [0.6-2.2] |
| pickup_menu | 4.42 (2389) | 3.48 (7709) | 4.20 | 3.30 | 72% / 81% | 1.3 [0.8-1.9] |
| altar_look | 0.55 (297) | 0.45 (994) | 0.20 | 0.07 | 58% / 52% | 1.2 [0.6-2.4] |
| petdeath | 0.03 (16) | 0.02 (54) | 0.00 | 0.00 | 18% / 8% | 1.2 [0.6-2.7] |
| izchak | 0.62 (334) | 0.55 (1215) | 0.00 | 0.00 | 30% / 26% | 1.1 [0.4-3.9] |
| callmon | 0.92 (495) | 0.87 (1920) | 0.00 | 0.00 | 43% / 44% | 1.1 [0.5-2.3] |
| annotate | 0.78 (424) | 0.75 (1663) | 0.00 | 0.00 | 33% / 29% | 1.0 [0.3-2.4] |
| shop_enter | 1.16 (625) | 1.11 (2470) | 0.66 | 0.47 | 84% / 81% | 1.0 [0.6-1.6] |
| swap | 1.95 (1052) | 1.97 (4379) | 0.33 | 0.10 | 63% / 53% | 1.0 [0.4-2.0] |
| travel | 7.11 (3843) | 7.26 (16100) | 2.77 | 0.40 | 69% / 55% | 1.0 [0.4-1.8] |
| overview | 0.09 (48) | 0.10 (230) | 0.00 | 0.00 | 27% / 24% | 0.9 [0.5-1.7] |
| count | 3.63 (1959) | 4.28 (9485) | 2.67 | 1.25 | 69% / 68% | 0.8 [0.6-1.1] |
| dig | 1.68 (910) | 2.06 (4565) | 0.00 | 0.00 | 40% / 42% | 0.8 [0.4-1.5] |
| multishot | 1.47 (792) | 1.94 (4297) | 0.00 | 0.00 | 27% / 20% | 0.8 [0.4-1.6] |
| offer | 0.24 (127) | 0.31 (698) | 0.00 | 0.00 | 31% / 29% | 0.7 [0.4-1.3] |
| engrave_dust | 1.35 (728) | 1.81 (4014) | 0.40 | 0.40 | 64% / 62% | 0.7 [0.3-1.3] |
| fountain_dip | 0.18 (97) | 0.24 (535) | 0.00 | 0.00 | 19% / 21% | 0.7 [0.3-1.4] |
| bought | 1.41 (762) | 1.96 (4349) | 0.42 | 0.30 | 69% / 64% | 0.7 [0.4-1.4] |
| sold | 1.93 (1042) | 2.77 (6141) | 0.56 | 0.40 | 69% / 64% | 0.7 [0.4-1.3] |
| hungry_msg | 1.81 (980) | 2.65 (5871) | 1.19 | 1.26 | 93% / 90% | 0.7 [0.4-0.9]* |
| corpse_eat | 1.55 (837) | 2.29 (5068) | 1.02 | 1.05 | 88% / 90% | 0.7 [0.4-1.0]* |
| find_hidden | 1.85 (1000) | 3.30 (7312) | 1.35 | 1.69 | 87% / 91% | 0.6 [0.4-0.8]* |
| pray_begin | 0.21 (111) | 0.46 (1022) | 0.00 | 0.17 | 49% / 62% | 0.4 [0.3-0.7]* |
| weak_msg | 0.19 (105) | 0.45 (1005) | 0.00 | 0.00 | 27% / 31% | 0.4 [0.2-0.8]* |
| faint_msg | 0.03 (14) | 0.29 (642) | 0.00 | 0.00 | 12% / 28% | 0.1 [0.0-0.3]* |

## Rates per 1,000 observed turns, 5-10k (ascender n=40 accounts, ordinary n=145)

Pooled rate, per-account median, share of accounts using it, ratio of pooled rates with 90% interval. Sorted by ratio; * = interval excludes 1.

| Signal | Asc pooled (events) | Ord pooled (events) | Asc median | Ord median | Share asc / ord | Ratio [90%] |
|---|---|---|---|---|---|---|
| twoweap_on | 0.07 (21) | 0.01 (6) | 0.00 | 0.00 | 8% / 4% | 8.7 [0.2-40.6] |
| hw_dip | 0.02 (7) | 0.01 (5) | 0.00 | 0.00 | 10% / 3% | 3.5 [1.0-13.9] |
| autopickup_toggle | 0.54 (172) | 0.17 (138) | 0.00 | 0.00 | 25% / 12% | 3.1 [0.4-8.4] |
| callmon | 1.93 (615) | 0.65 (516) | 0.00 | 0.00 | 38% / 24% | 3.0 [0.5-6.4] |
| holy_altar | 0.12 (38) | 0.04 (32) | 0.00 | 0.00 | 30% / 9% | 3.0 [1.3-7.1]* |
| apply_prompt | 28.06 (8928) | 11.17 (8864) | 9.65 | 4.40 | 95% / 82% | 2.5 [1.0-4.0]* |
| marker_write | 0.14 (44) | 0.06 (45) | 0.00 | 0.00 | 15% / 6% | 2.4 [0.9-7.9] |
| travel | 17.68 (5624) | 8.56 (6793) | 5.32 | 0.71 | 65% / 53% | 2.1 [0.6-3.9] |
| bought | 1.35 (430) | 0.76 (601) | 0.32 | 0.00 | 65% / 46% | 1.8 [0.9-3.0] |
| temple | 1.38 (439) | 0.78 (621) | 0.47 | 0.00 | 68% / 41% | 1.8 [0.5-3.2] |
| fountain_dip | 0.90 (287) | 0.52 (409) | 0.17 | 0.00 | 52% / 15% | 1.7 [0.9-4.3] |
| annotate | 0.77 (245) | 0.52 (415) | 0.00 | 0.00 | 35% / 14% | 1.5 [0.3-4.0] |
| engrave_dust | 1.44 (459) | 1.13 (893) | 0.53 | 0.00 | 68% / 47% | 1.3 [0.5-2.0] |
| altar_look | 0.86 (273) | 0.83 (661) | 0.19 | 0.00 | 55% / 34% | 1.0 [0.4-2.7] |
| pickup_menu | 4.56 (1450) | 4.62 (3666) | 6.47 | 4.14 | 62% / 73% | 1.0 [0.6-1.7] |
| petdeath | 0.05 (17) | 0.06 (46) | 0.00 | 0.00 | 12% / 12% | 0.9 [0.2-2.1] |
| multishot | 1.95 (620) | 2.26 (1790) | 0.00 | 0.00 | 38% / 20% | 0.9 [0.4-1.9] |
| overview | 0.10 (31) | 0.12 (94) | 0.00 | 0.00 | 35% / 22% | 0.8 [0.4-1.8] |
| weak_msg | 0.38 (121) | 0.50 (400) | 0.00 | 0.00 | 32% / 24% | 0.8 [0.2-1.4] |
| farlook | 2.48 (788) | 3.34 (2651) | 2.04 | 0.76 | 82% / 65% | 0.7 [0.5-1.1] |
| corpse_eat | 1.48 (472) | 2.11 (1674) | 0.82 | 0.91 | 90% / 79% | 0.7 [0.4-1.0] |
| count | 3.10 (985) | 4.89 (3877) | 1.46 | 1.44 | 72% / 65% | 0.6 [0.4-0.9]* |
| hungry_msg | 1.60 (508) | 2.58 (2046) | 1.04 | 1.31 | 95% / 87% | 0.6 [0.3-0.9]* |
| swap | 1.27 (404) | 2.08 (1652) | 0.00 | 0.00 | 35% / 30% | 0.6 [0.2-1.6] |
| find_hidden | 1.34 (426) | 2.30 (1822) | 1.32 | 0.61 | 88% / 66% | 0.6 [0.4-0.9]* |
| shop_enter | 0.37 (118) | 0.66 (520) | 0.37 | 0.21 | 68% / 56% | 0.6 [0.4-0.9]* |
| offer | 0.56 (178) | 1.00 (794) | 0.06 | 0.00 | 50% / 26% | 0.6 [0.3-1.1] |
| sold | 1.24 (393) | 2.25 (1786) | 0.20 | 0.00 | 57% / 38% | 0.5 [0.3-1.0]* |
| pray_begin | 0.24 (75) | 0.63 (500) | 0.20 | 0.28 | 68% / 59% | 0.4 [0.2-0.6]* |
| dig | 1.08 (343) | 3.45 (2738) | 0.16 | 0.00 | 52% / 42% | 0.3 [0.2-0.7]* |
| izchak | 0.23 (74) | 0.90 (710) | 0.00 | 0.00 | 38% / 25% | 0.3 [0.1-1.2] |
| faint_msg | 0.03 (9) | 0.41 (323) | 0.00 | 0.00 | 10% / 23% | 0.1 [0.0-0.2]* |

## Rates per 1,000 observed turns, 10-15k (ascender n=26 accounts, ordinary n=44)

Pooled rate, per-account median, share of accounts using it, ratio of pooled rates with 90% interval. Sorted by ratio; * = interval excludes 1.

| Signal | Asc pooled (events) | Ord pooled (events) | Asc median | Ord median | Share asc / ord | Ratio [90%] |
|---|---|---|---|---|---|---|
| autopickup_toggle | 0.73 (149) | 0.10 (18) | 0.00 | 0.00 | 38% / 7% | 7.1 [0.8-74.7] |
| bought | 1.17 (238) | 0.17 (30) | 0.00 | 0.00 | 35% / 20% | 6.8 [2.6-12.2]* |
| holy_altar | 0.13 (27) | 0.02 (4) | 0.00 | 0.00 | 38% / 5% | 5.8 [2.1-20.5]* |
| fountain_dip | 1.42 (289) | 0.51 (89) | 0.00 | 0.00 | 42% / 18% | 2.8 [0.8-13.9] |
| twoweap_on | 0.10 (21) | 0.04 (7) | 0.00 | 0.00 | 15% / 5% | 2.6 [0.2-10.3] |
| travel | 19.32 (3923) | 7.72 (1342) | 8.90 | 0.00 | 65% / 41% | 2.5 [0.6-6.4] |
| marker_write | 0.12 (24) | 0.05 (9) | 0.00 | 0.00 | 19% / 2% | 2.3 [0.3-4.4] |
| apply_prompt | 26.30 (5340) | 11.68 (2030) | 14.83 | 11.57 | 100% / 82% | 2.3 [1.3-3.3]* |
| temple | 0.96 (195) | 0.44 (76) | 0.25 | 0.00 | 62% / 32% | 2.2 [0.6-5.0] |
| multishot | 2.40 (487) | 1.22 (212) | 0.00 | 0.00 | 46% / 23% | 2.0 [0.7-9.4] |
| overview | 0.12 (25) | 0.06 (11) | 0.00 | 0.00 | 38% / 16% | 1.9 [1.0-4.5] |
| engrave_dust | 1.50 (305) | 0.79 (138) | 0.43 | 0.00 | 69% / 30% | 1.9 [0.7-4.6] |
| callmon | 1.44 (292) | 0.82 (142) | 0.00 | 0.00 | 46% / 14% | 1.8 [0.4-15.4] |
| annotate | 0.63 (128) | 0.39 (68) | 0.00 | 0.00 | 38% / 20% | 1.6 [0.4-4.8] |
| pickup_menu | 5.66 (1149) | 3.65 (635) | 6.70 | 2.97 | 69% / 68% | 1.5 [0.8-2.9] |
| izchak | 0.31 (62) | 0.24 (41) | 0.00 | 0.00 | 15% / 18% | 1.3 [0.1-7.3] |
| swap | 0.71 (145) | 0.58 (100) | 0.00 | 0.00 | 42% / 18% | 1.2 [0.5-8.0] |
| dig | 1.45 (295) | 1.51 (262) | 0.28 | 0.00 | 73% / 36% | 1.0 [0.4-2.6] |
| weak_msg | 0.32 (64) | 0.38 (66) | 0.00 | 0.00 | 8% / 25% | 0.8 [0.0-2.1] |
| shop_enter | 0.25 (51) | 0.32 (55) | 0.20 | 0.00 | 65% / 41% | 0.8 [0.3-1.5] |
| corpse_eat | 1.07 (217) | 1.76 (306) | 0.60 | 0.82 | 88% / 70% | 0.6 [0.3-1.1] |
| hungry_msg | 1.30 (264) | 2.23 (387) | 0.80 | 1.18 | 88% / 70% | 0.6 [0.3-0.9]* |
| sold | 0.58 (118) | 1.10 (192) | 0.00 | 0.00 | 35% / 14% | 0.5 [0.1-5.7] |
| pray_begin | 0.26 (53) | 0.53 (92) | 0.05 | 0.19 | 50% / 55% | 0.5 [0.2-0.9]* |
| find_hidden | 1.43 (290) | 3.29 (572) | 0.90 | 0.08 | 85% / 50% | 0.4 [0.2-1.1] |
| count | 3.10 (629) | 7.44 (1294) | 1.90 | 1.25 | 73% / 61% | 0.4 [0.3-0.7]* |
| farlook | 1.79 (364) | 4.39 (763) | 0.85 | 0.44 | 77% / 59% | 0.4 [0.2-1.1] |
| offer | 0.59 (120) | 1.78 (309) | 0.00 | 0.00 | 46% / 27% | 0.3 [0.1-1.4] |
| altar_look | 0.48 (98) | 2.04 (354) | 0.07 | 0.00 | 50% / 34% | 0.2 [0.1-0.8]* |
| faint_msg | 0.00 (1) | 0.09 (15) | 0.00 | 0.00 | 4% / 16% | 0.1 [0.0-0.3]* |

## Rates per 1,000 observed turns, 0-15k (ascender n=67 accounts, ordinary n=222)

Pooled rate, per-account median, share of accounts using it, ratio of pooled rates with 90% interval. Sorted by ratio; * = interval excludes 1.

| Signal | Asc pooled (events) | Ord pooled (events) | Asc median | Ord median | Share asc / ord | Ratio [90%] |
|---|---|---|---|---|---|---|
| twoweap_on | 0.05 (50) | 0.01 (33) | 0.00 | 0.00 | 12% / 6% | 4.6 [1.0-14.0] |
| autopickup_toggle | 0.71 (757) | 0.19 (611) | 0.00 | 0.00 | 37% / 23% | 3.7 [0.5-12.6] |
| hw_dip | 0.01 (14) | 0.00 (12) | 0.00 | 0.00 | 12% / 3% | 3.5 [1.3-10.0]* |
| marker_write | 0.09 (93) | 0.03 (80) | 0.00 | 0.00 | 18% / 8% | 3.5 [1.4-8.3]* |
| holy_altar | 0.08 (82) | 0.03 (82) | 0.00 | 0.00 | 33% / 14% | 3.0 [1.8-5.1]* |
| apply_prompt | 18.82 (19986) | 8.42 (26853) | 4.60 | 2.44 | 87% / 86% | 2.2 [1.1-3.6]* |
| fountain_dip | 0.63 (673) | 0.33 (1046) | 0.00 | 0.00 | 40% / 26% | 1.9 [1.1-3.1]* |
| temple | 1.04 (1109) | 0.60 (1918) | 0.35 | 0.00 | 63% / 48% | 1.7 [0.7-3.0] |
| travel | 12.61 (13390) | 7.60 (24242) | 2.70 | 0.39 | 69% / 54% | 1.7 [0.5-3.1] |
| callmon | 1.32 (1402) | 0.81 (2584) | 0.00 | 0.00 | 48% / 46% | 1.6 [0.6-3.2] |
| pickup_menu | 4.70 (4991) | 3.77 (12026) | 5.25 | 3.65 | 72% / 80% | 1.2 [0.7-2.0] |
| petdeath | 0.04 (39) | 0.03 (103) | 0.00 | 0.00 | 28% / 14% | 1.1 [0.6-2.1] |
| annotate | 0.75 (797) | 0.67 (2146) | 0.00 | 0.00 | 37% / 29% | 1.1 [0.4-2.5] |
| altar_look | 0.63 (668) | 0.63 (2012) | 0.23 | 0.09 | 66% / 55% | 1.0 [0.6-1.8] |
| farlook | 2.90 (3075) | 2.98 (9494) | 1.53 | 0.64 | 79% / 73% | 1.0 [0.6-1.5] |
| overview | 0.10 (104) | 0.11 (336) | 0.00 | 0.00 | 33% / 29% | 0.9 [0.5-1.8] |
| multishot | 1.79 (1899) | 1.98 (6299) | 0.00 | 0.00 | 36% / 22% | 0.9 [0.4-1.9] |
| engrave_dust | 1.41 (1492) | 1.58 (5051) | 0.41 | 0.37 | 66% / 60% | 0.9 [0.4-1.5] |
| bought | 1.35 (1431) | 1.57 (4991) | 0.46 | 0.31 | 75% / 66% | 0.9 [0.4-1.5] |
| swap | 1.51 (1601) | 1.92 (6132) | 0.21 | 0.04 | 66% / 50% | 0.8 [0.3-1.7] |
| shop_enter | 0.75 (794) | 0.96 (3059) | 0.54 | 0.46 | 88% / 82% | 0.8 [0.5-1.1] |
| count | 3.36 (3573) | 4.60 (14673) | 2.37 | 1.47 | 72% / 68% | 0.7 [0.5-0.9]* |
| izchak | 0.44 (470) | 0.62 (1972) | 0.00 | 0.00 | 42% / 36% | 0.7 [0.3-2.1] |
| offer | 0.40 (426) | 0.56 (1801) | 0.06 | 0.00 | 51% / 35% | 0.7 [0.4-1.3] |
| corpse_eat | 1.44 (1526) | 2.21 (7050) | 0.99 | 1.03 | 88% / 88% | 0.7 [0.4-0.9]* |
| hungry_msg | 1.65 (1752) | 2.61 (8318) | 1.06 | 1.26 | 94% / 92% | 0.6 [0.4-0.9]* |
| dig | 1.46 (1548) | 2.37 (7566) | 0.09 | 0.00 | 52% / 49% | 0.6 [0.3-1.1] |
| weak_msg | 0.27 (290) | 0.46 (1471) | 0.00 | 0.00 | 33% / 31% | 0.6 [0.2-1.1] |
| sold | 1.46 (1555) | 2.55 (8119) | 0.47 | 0.38 | 75% / 63% | 0.6 [0.4-0.9]* |
| find_hidden | 1.62 (1716) | 3.04 (9707) | 1.43 | 1.46 | 90% / 89% | 0.5 [0.4-0.7]* |
| pray_begin | 0.23 (239) | 0.51 (1620) | 0.09 | 0.19 | 63% / 68% | 0.4 [0.3-0.6]* |
| faint_msg | 0.02 (24) | 0.31 (988) | 0.00 | 0.00 | 16% / 31% | 0.1 [0.0-0.2]* |

## By Dlvl band, 0 to 15,000 turns (ratio of pooled rates, ascender / ordinary)

- Dlvl 1-4: ascender n=67, ordinary n=207 accounts
- Dlvl 5-9: ascender n=49, ordinary n=181 accounts
- Dlvl 10-14: ascender n=22, ordinary n=46 accounts

Dlvl 1-4: travel 1.5; farlook 1.2; swap 0.9; overview 1.0; callmon 1.7; shop_enter 0.7; bought 0.9; engrave_dust 0.8; pray_begin 0.6; corpse_eat 0.6
Dlvl 5-9: travel 2.2; farlook 0.8; swap 0.7; overview 0.8; callmon 1.7; shop_enter 0.7; bought 0.8; engrave_dust 0.9; pray_begin 0.4; corpse_eat 0.7
Dlvl 10-14: travel 1.2; farlook 0.3; swap 0.9; overview 0.7; callmon 0.7; shop_enter 0.5; bought 0.4; engrave_dust 1.0; pray_begin 0.1; corpse_eat 0.5

## Prayer and food

| | Ascenders | Ordinary |
|---|---|---|
| First prayer turn (from-start pieces), median (quartiles), n | 2443 (1484-5404) n=78 | 2242 (1144-3787) n=318 |
| First prayer Dlvl, median | 4 | 3 |
| HP fraction at the first prayer, median | 1.00 | 0.75 |
| Prayers in the first 15,000 turns | 215 | 1260 |
| Prayers at low HP (under 1/7 or under 6) | 16% | 25% |
| Prayers within 1,500 turns after "beginning to feel weak" | 15% | 15% |

Ordinary players pray at low HP (12%) and when Weak (13%) three to eight times as often as ascenders (4% and 2%): the prayers that ascenders make are mostly not emergencies (the water-on-altar prayer is one of them); the "faint" message is 40 times less common for ascenders (0.01 against 0.42 per 1,000 turns, interval excludes 1 in every window).

Corpses eaten (top, both groups): ascended lichen 352, gnome 129, newt 90, rothe 87, dwarf 72, shrieker 50, jackal 48, floating eye 44; other lichen 1899, gnome 574, jackal 492, newt 361, rothe 297, dwarf 249, red mold 220, gnome lord 211.

## Role mix

- Ascender accounts (role): Wiz 14, Val 10, Sam 7, Tou 7, Pri 7, Bar 5, Cav 5, Rog 4, Arc 4, Kni 3, Mon 3, Hea 3, Ran 2
  Race (games): Hum 22, Elf 6, Gno 3, Orc 1. Alignment (games): Neu 13, Cha 12, Law 7.
- Ordinary accounts (role): Wiz 64, Val 39, Bar 21, Arc 20, Rog 17, Pri 17, Tou 17, Mon 10, Ran 10, Hea 7, Kni 6, Sam 6, Cav 4
  Race (games): Hum 410, Elf 122, Dwa 81, Orc 32, Gno 29. Alignment (games): Cha 235, Neu 232, Law 207.

Ascender pieces here are Wizard and Tourist heavy (26 of 75 accounts), Valkyrie 10, no Dwarvish players. Ordinary accounts: Wizard 68, Valkyrie 41, and 84 dwarvish games. Role-matched contrasts (accounts with at least 8 per group, 300+ observed turns):

- Wiz 0-5k (n=12 asc, 58 ord): travel 3.7 vs 3.4; farlook 1.4 vs 1.5; swap 0.7 vs 0.3; pray_begin 0.1 vs 0.2; engrave_dust 0.5 vs 0.9; kill 21.4 vs 21.0
- Wiz 0-15k (n=12 asc, 63 ord): travel 5.1 vs 3.5; farlook 1.5 vs 1.7; swap 0.8 vs 0.3; pray_begin 0.1 vs 0.3; engrave_dust 0.4 vs 0.8; kill 25.4 vs 20.7
- Val 0-5k (n=10 asc, 33 ord): travel 6.6 vs 5.9; farlook 1.0 vs 2.7; swap 1.6 vs 1.9; pray_begin 0.2 vs 0.4; engrave_dust 0.7 vs 0.4; kill 32.2 vs 44.1
- Val 0-15k (n=10 asc, 36 ord): travel 8.2 vs 7.6; farlook 0.9 vs 3.3; swap 1.1 vs 1.5; pray_begin 0.3 vs 0.5; engrave_dust 0.7 vs 0.4; kill 30.1 vs 51.9

## Early deaths (xlog, survivorship-biased)

- ascender accounts: 10627 games, 8862 under 5,000 turns. Top endings: quit 4547, killed by a dwarf 196, killed by a gnome 162, killed by a giant bat 147, killed by a gnome lord 138, killed by a small mimic 126, killed by a water moccasin 119, killed by a rothe 115, killed by a sewer rat 107, killed by a hobbit 101.
- ordinary accounts: 91967 games, 86508 under 5,000 turns. Top endings: quit 44000, escaped 21057, killed by a dwarf 936, killed by a small mimic 807, killed by a giant bat 796, killed by a rothe 759, killed by a gnome lord 716, killed by a gnome 637, killed by a sewer rat 491, killed by a jackal 483.

These are all games by the accounts (not the recorded pieces). Most early endings are quits and escapes; the killers are Mines dwellers (dwarf, gnome, gnome lord, rothe), small mimics, giant bats and sewer rats. The recorded ordinary group has no early deaths by construction.
