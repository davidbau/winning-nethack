# Late-game catalog: Quest, Medusa, Castle

Cohort: ascenders and near-ascenders (killed Medusa, entered Gehennom or reached Dlvl 20, not ascended). Livelog ("Major events" in the dumplog) covers 383 ascender and 570 near-ascender games from start to end; the ttyrec message tables cover 708 games but only partial stretches. Every ttyrec count is a lower bound. Intervals are 90% account-resampled; "n" is games.

## 1. Stage timing (dumplog livelog, whole games)

| Stage | Group | Reached | Turn (median, 90% interval) | Turn quartiles | XL at least (rank level) |
|---|---|---|---|---|---|
| enter Quest (Home 1) | ascended | 100% (99% to 100%; n=383) | 24054 (22731 to 25831; n=382) | 17775 / 24053 / 32232 | 10 (10 to 10; n=382) |
| enter Quest (Home 1) | near | 90% (87% to 92%; n=570) | 20240 (18882 to 21480; n=513) | 14647 / 20240 / 27416 | 10 (10 to 10; n=513) |
| leader grants access | ascended | 100% (99% to 100%; n=383) | 32440 (30674 to 34182; n=381) | 26836 / 32440 / 40015 | 14 (14 to 14; n=381) |
| leader grants access | near | 72% (68% to 76%; n=570) | 29241 (27979 to 31436; n=410) | 23958 / 29241 / 36677 | 14 (14 to 14; n=410) |
| find quest artifact | ascended | 100% (99% to 100%; n=383) | 34314 (32556 to 36348; n=382) | 28386 / 34313 / 42498 | 14 (14 to 14; n=382) |
| find quest artifact | near | 67% (63% to 71%; n=570) | 31312 (29402 to 33436; n=380) | 25154 / 31312 / 39069 | 14 (14 to 14; n=380) |
| Quest done (Bell of Opening) | ascended | 100% (99% to 100%; n=383) | 34448 (32601 to 36595; n=382) | 28517 / 34448 / 42807 | 14 (14 to 14; n=382) |
| Quest done (Bell of Opening) | near | 65% (61% to 68%; n=570) | 31624 (29423 to 33648; n=368) | 25194 / 31624 / 39161 | 14 (14 to 14; n=368) |
| kill Medusa | ascended | 99% (98% to 100%; n=383) | 31825 (30080 to 33878; n=379) | 26001 / 31825 / 40165 | 14 (14 to 14; n=379) |
| kill Medusa | near | 96% (92% to 99%; n=570) | 29278 (27555 to 30220; n=548) | 22654 / 29277 / 35922 | 10 (10 to 10; n=548) |
| enter Gehennom (Valley) | ascended | 100% (99% to 100%; n=383) | 37284 (34667 to 39181; n=382) | 30689 / 37284 / 46967 | 14 (14 to 14; n=382) |
| enter Gehennom (Valley) | near | 66% (62% to 70%; n=570) | 34454 (32937 to 35990; n=377) | 26439 / 34454 / 41859 | 14 (14 to 14; n=377) |
| destroy Vlad | ascended | 99% (98% to 100%; n=383) | 46569 (43602 to 50290; n=378) | 37881 / 46569 / 58808 | 18 (18 to 18; n=378) |
| destroy Vlad | near | 32% (28% to 35%; n=570) | 45022 (42345 to 48755; n=180) | 36320 / 45021 / 54199 | 18 (18 to 18; n=180) |
| kill the Wizard | ascended | 100% (99% to 100%; n=383) | 52702 (48999 to 56526; n=381) | 42385 / 52702 / 65832 | 22 (18 to 22; n=381) |
| kill the Wizard | near | 25% (21% to 28%; n=570) | 48519 (44695 to 53295; n=140) | 39748 / 48519 / 60542 | 18 (18 to 18; n=140) |
| enter Astral Plane | ascended | 100% (100% to 100%; n=383) | 56152 (52277 to 60092; n=383) | 45196 / 56152 / 68656 | 22 (22 to 22; n=383) |
| enter Astral Plane | near | 14% (11% to 16%; n=570) | 50551 (45877 to 55021; n=77) | 42750 / 50551 / 61974 | 18 (18 to 22; n=77) |

Order of the big three. Quest entry before Medusa: ascenders 79% (74% to 84%; n=379), near-ascenders 83% (80% to 86%; n=496). Quest finished before entering Gehennom: ascenders 69% (63% to 75%; n=382), near-ascenders 74% (70% to 78%; n=328). Medusa-to-Gehennom gap (turns): ascenders {'n': 379, 'q1': 1654.5, 'med': 3843.0, 'q3': 8231.5}, near-ascenders {'n': 355, 'q1': 1648.5, 'med': 3734.0, 'q3': 7966.0}.

## 2. Quest

- ascended: 382 entered the Quest. Entry to leader access (turns) {'n': 381, 'q1': 349.0, 'med': 7312.0, 'q3': 13410.0}. Access to Bell {'n': 381, 'q1': 889.0, 'med': 1324.0, 'q3': 2476.0}. Access granted: 100% (99% to 100%; n=382); finished: 100% (100% to 100%; n=382). Deepest quest level reached: {5: 197, 6: 185}. Artifact found on the floor in 260 games, carried by a monster in 122. Nemesis killed: [('the Dark One', 51), ('Lord Surtur', 39), ('the Master of Thieves', 36), ('Thoth Amon', 24), ('the Master Assassin', 20), ('Ixoth', 19), ('Ashikaga Takauji', 18), ('the Minion of Huhetotl', 15)].
- near: 513 entered the Quest. Entry to leader access (turns) {'n': 410, 'q1': 255.25, 'med': 6217.5, 'q3': 13485.25}. Access to Bell {'n': 367, 'q1': 877.0, 'med': 1307.0, 'q3': 2182.0}. Access granted: 80% (76% to 83%; n=513); finished: 72% (68% to 75%; n=513). Deepest quest level reached: {1: 103, 2: 3, 3: 6, 4: 3, 5: 204, 6: 194}. Artifact found on the floor in 255 games, carried by a monster in 125. Nemesis killed: [('the Dark One', 75), ('Lord Surtur', 53), ('Thoth Amon', 29), ('Ashikaga Takauji', 22), ('the Master Assassin', 19), ('Master Kaen', 15), ('the Master of Thieves', 13), ('Ixoth', 11)].

Arrival at Home 1 (ttyrec, first observed arrival through the portal): 

| Group | Games | Turn | XL | HP | Max HP | HP/MaxHP | AC | HP < half | Pet adjacent |
|---|---|---|---|---|---|---|---|---|---|
| ascended | 31 | 26761 (23419 to 38094; n=31) | 14 (12 to 15; n=31) | 139 (120 to 148; n=31) | 139 (117 to 148; n=31) | 1 (1 to 1; n=31) | -18 (-21 to -17; n=31) | 3% (0% to 10%; n=31) | 10% (3% to 17%; n=31) |
| near | 51 | 22311 (17466 to 24653; n=51) | 13 (11 to 13; n=51) | 108 (101 to 124; n=51) | 116 (107 to 126; n=51) | 1 (1 to 1; n=51) | -10 (-13 to -6; n=51) | 0% (0% to 0%; n=51) | 2% (0% to 6%; n=51) |

Portal level (Dlvl): {'ascended': {13: 4, 12: 4, 14: 10, 15: 7, 11: 3, 16: 2, 8: 1}, 'near': {14: 6, 13: 10, 15: 11, 12: 13, 11: 4, 7: 1, 16: 6}}. XL at entry: {'ascended': {10: 1, 11: 8, 12: 3, 13: 2, 14: 5, 15: 4, 16: 1, 17: 3, 19: 1, 21: 1, 26: 1, 30: 1}, 'near': {9: 2, 10: 8, 11: 11, 12: 4, 13: 7, 14: 9, 15: 3, 16: 3, 17: 2, 23: 1, 24: 1}}.

Quest text events seen on screen (games / events):

| Event | ascended games | near games | XL (asc) | XL (near) |
|---|---|---|---|---|
| assignquest | 7 / 7 | 5 / 5 | 16.0 | 14.0 |
| badlevel | 0 / 0 | 4 / 4 | None | 11.5 |
| firsttime | 6 / 6 | 14 / 14 | 12.5 | 11.0 |
| goal_alt | 6 / 6 | 4 / 4 | 14.0 | 14.5 |
| goal_first | 16 / 18 | 14 / 15 | 15.0 | 14.0 |
| goal_next | 9 / 14 | 6 / 8 | 15.0 | 16.0 |
| gotit | 13 / 13 | 9 / 9 | 16.0 | 14.0 |
| killed_nemesis | 9 / 9 | 10 / 10 | 17.0 | 14.0 |
| leader_first | 4 / 4 | 8 / 8 | 15.0 | 13.0 |
| leader_next | 3 / 3 | 1 / 1 | 14.0 | 14.0 |
| locate_first | 4 / 4 | 2 / 2 | 14.5 | 14.5 |
| locate_next | 8 / 20 | 5 / 5 | 15.0 | 14.0 |
| nemesis_first | 3 / 4 | 8 / 10 | 14.0 | 14.0 |
| nemesis_next | 3 / 3 | 4 / 6 | 14.0 | 15.0 |
| nemesis_other | 1 / 1 | 2 / 4 | 14.0 | 15.0 |
| nexttime | 16 / 31 | 19 / 25 | 14.0 | 13.0 |
| offeredit | 7 / 7 | 8 / 8 | 15.0 | 14.5 |
| posthanks | 4 / 8 | 5 / 20 | 15.0 | 13.0 |
| quest_portal | 24 / 96 | 38 / 159 | 11.0 | 11.0 |
| quest_portal_again | 38 / 192 | 67 / 196 | 13.0 | 12.0 |
| quest_portal_demand | 6 / 8 | 3 / 19 | 16.0 | 12.0 |

Observed time and danger per quest level (turns observed; min HP as share of max):

- ascended: Home 1: 31 games, 255.0 turns, min HP frac 0.92, 0 below 1/3; Home 2: 21 games, 194.0 turns, min HP frac 0.94, 0 below 1/3; Home 3: 22 games, 304.5 turns, min HP frac 0.88, 0 below 1/3; Home 4: 21 games, 246.0 turns, min HP frac 0.94, 0 below 1/3; Home 5: 21 games, 260.0 turns, min HP frac 0.91, 1 below 1/3; Home 6: 10 games, 287.5 turns, min HP frac 0.89, 0 below 1/3
- near: Home 1: 53 games, 130.0 turns, min HP frac 0.94, 2 below 1/3; Home 2: 26 games, 113.5 turns, min HP frac 0.98, 0 below 1/3; Home 3: 25 games, 370.0 turns, min HP frac 0.77, 5 below 1/3; Home 4: 23 games, 157.0 turns, min HP frac 0.9, 0 below 1/3; Home 5: 24 games, 337.5 turns, min HP frac 0.75, 4 below 1/3; Home 6: 9 games, 48.0 turns, min HP frac 0.0, 6 below 1/3

Quest-level kills (most common): ascenders [('fire ant', 226), ('giant spider', 210), ('vampire bat', 177), ('wolf', 111), ('fire giant', 101), ('human zombie', 99), ('wraith', 94), ('forest centaur', 88), ('ogre', 76), ('soldier', 69)]; near-ascenders [('wolf', 494), ('fire ant', 225), ('vampire bat', 183), ('invisible stalker', 129), ('ogre', 107), ('ninja', 101), ('fire giant', 90), ('it', 90), ('xorn', 75), ('earth elemental', 67)].

## 3. Medusa

Arrival (ttyrec, first observed arrival):

| Group | Games | Turn | XL | HP | HP/MaxHP | AC | Pet adjacent |
|---|---|---|---|---|---|---|---|
| ascended | 27 | 34228 (29884 to 55174; n=27) | 15 (13 to 21; n=27) | 160 (126 to 298; n=27) | 1 (0.99 to 1; n=27) | -23 (-35 to -17; n=27) | 0% (0% to 0%; n=27) |
| near | 48 | 32481 (25103 to 36696; n=48) | 14 (13 to 14; n=48) | 112 (103 to 121; n=48) | 1 (0.99 to 1; n=48) | -14 (-15 to -12; n=48) | 6% (2% to 13%; n=48) |

Crossing method (games whose Medusa level is resolved and has at least 30 recorded messages): {'ascended': {'levitation+flying': 4, 'no crossing evidence seen': 2, 'levitation': 14, 'flying': 2, 'dig down': 2}, 'near': {'dig down': 10, 'levitation': 22, 'no crossing evidence seen': 10, 'flying': 6}}.

Events on the Medusa level (events / games): {'ascended': {'inv_amulet_flying': (2, 2), 'inv_ring_lev': (148, 17), 'med_cockatrice': (1, 1), 'med_dig_pit_hole': (2, 2), 'med_eel_grab': (1, 1), 'med_fall_through': (2, 2), 'med_float_up': (94, 21), 'med_gaze_reflected': (12, 8), 'med_helper_kill': (36, 9), 'med_kill_msg': (15, 15), 'med_perseus': (9, 5), 'med_pickup': (7, 6), 'med_stoned_by_gaze': (5, 5), 'med_wear_blindfold': (95, 17), 'med_wear_reflection': (2, 2)}, 'near': {'inv_amulet_flying': (2, 2), 'inv_levboots': (1, 1), 'inv_ring_lev': (51, 17), 'med_cockatrice': (3, 2), 'med_dig_pit_hole': (12, 10), 'med_eel_drown': (1, 1), 'med_eel_grab': (3, 3), 'med_fall_through': (6, 6), 'med_float_up': (41, 22), 'med_gaze_reflected': (14, 11), 'med_helper_kill': (65, 20), 'med_hero_meets_gaze': (2, 2), 'med_kill_msg': (26, 26), 'med_perseus': (26, 15), 'med_pickup': (22, 8), 'med_stoned_by_gaze': (8, 8), 'med_water_fall': (12, 3), 'med_wear_blindfold': (72, 25), 'med_wear_reflection': (4, 3)}}

Medusa level, observed: {'ascended': {'games': 24, 'observed_turns': {'n': 24, 'q1': 122.5, 'med': 193.5, 'q3': 360.25}, 'min_hp_frac': {'n': 24, 'q1': 0.57, 'med': 0.86, 'q3': 0.95}, 'below_third': 3}, 'near': {'games': 48, 'observed_turns': {'n': 48, 'q1': 68.75, 'med': 240.0, 'q3': 563.25}, 'min_hp_frac': {'n': 48, 'q1': 0.04, 'med': 0.58, 'q3': 0.9}, 'below_third': 20}}. Deaths of near-ascenders at the Medusa level: {'ascended': [], 'near': [('petrified by Medusa', 2), ('petrified by a cockatrice', 1), ('drowned in a pool of water by an electric eel', 1), ('killed by a water troll', 1), ('petrified by a soldier', 1), ('petrified by tasting cockatrice meat', 1), ('choked on a gargoyle corpse', 1), ('petrified by a chickatrice', 1), ('killed by a minotaur', 1)]}.

## 4. Castle

| Group | Games | Turn | XL | HP | HP/MaxHP | AC | Pet adjacent |
|---|---|---|---|---|---|---|---|
| ascended | 98 | 55334 (45485 to 59520; n=98) | 20 (19 to 22; n=98) | 268 (227 to 306; n=98) | 1 (1 to 1; n=98) | -36 (-37 to -34; n=98) | 2% (0% to 5%; n=98) |
| near | 60 | 40780 (38454 to 45378; n=60) | 16 (15 to 17; n=60) | 142 (129 to 157; n=60) | 1 (0.99 to 1; n=60) | -20 (-27 to -16; n=60) | 10% (4% to 17%; n=60) |

- ascended castle games with recording on the level: {'games': 102, 'observed_turns': {'n': 102, 'q1': 52.25, 'med': 76.0, 'q3': 243.75}, 'bridge_down_seen': {'n': 102, 'accounts': 55, 'est': 0.029, 'lo': 0.009, 'hi': 0.057, 'k': 3}, 'tune_hints': {'n': 102, 'accounts': 55, 'est': 0.01, 'lo': 0.0, 'hi': 0.029, 'k': 1}, 'instrument_played': {'n': 102, 'accounts': 55, 'est': 0.02, 'lo': 0.0, 'hi': 0.042, 'k': 2}, 'bridge_destroyed': {'n': 102, 'accounts': 55, 'est': 0.069, 'lo': 0.019, 'hi': 0.133, 'k': 7}, 'wand_of_wishing_seen': {'n': 102, 'accounts': 55, 'est': 0.078, 'lo': 0.034, 'hi': 0.13, 'k': 8}, 'wish_prompt_at_castle': {'n': 102, 'accounts': 55, 'est': 0.069, 'lo': 0.033, 'hi': 0.111, 'k': 7}, 'wish_prompts': {'n': 7, 'q1': 1.0, 'med': 1.0, 'q3': 5.0}, 'soldiers_killed': {'n': 21, 'q1': 2.0, 'med': 32.0, 'q3': 42.0}, 'gold': {'n': 20, 'q1': 291.0, 'med': 791.0, 'q3': 1941.75}, 'elbereth_read': {'n': 102, 'accounts': 55, 'est': 0.235, 'lo': 0.118, 'hi': 0.356, 'k': 24}, 'moat_fall': {'n': 102, 'accounts': 55, 'est': 0.01, 'lo': 0.0, 'hi': 0.03, 'k': 1}, 'min_hp_frac': {'n': 102, 'q1': 0.9, 'med': 0.99, 'q3': 1.0}}
- near castle games with recording on the level: {'games': 64, 'observed_turns': {'n': 64, 'q1': 61.5, 'med': 98.0, 'q3': 367.75}, 'bridge_down_seen': {'n': 64, 'accounts': 49, 'est': 0.156, 'lo': 0.079, 'hi': 0.23, 'k': 10}, 'tune_hints': {'n': 64, 'accounts': 49, 'est': 0.109, 'lo': 0.047, 'hi': 0.175, 'k': 7}, 'instrument_played': {'n': 64, 'accounts': 49, 'est': 0.141, 'lo': 0.066, 'hi': 0.224, 'k': 9}, 'bridge_destroyed': {'n': 64, 'accounts': 49, 'est': 0.047, 'lo': 0.0, 'hi': 0.091, 'k': 3}, 'wand_of_wishing_seen': {'n': 64, 'accounts': 49, 'est': 0.109, 'lo': 0.033, 'hi': 0.197, 'k': 7}, 'wish_prompt_at_castle': {'n': 64, 'accounts': 49, 'est': 0.078, 'lo': 0.015, 'hi': 0.155, 'k': 5}, 'wish_prompts': {'n': 5, 'q1': 1.0, 'med': 1.0, 'q3': 3.0}, 'soldiers_killed': {'n': 19, 'q1': 2.5, 'med': 11.0, 'q3': 44.0}, 'gold': {'n': 12, 'q1': 159.25, 'med': 307.0, 'q3': 661.0}, 'elbereth_read': {'n': 64, 'accounts': 49, 'est': 0.203, 'lo': 0.109, 'hi': 0.309, 'k': 13}, 'moat_fall': {'n': 64, 'accounts': 49, 'est': 0.031, 'lo': 0.0, 'hi': 0.069, 'k': 2}, 'min_hp_frac': {'n': 64, 'q1': 0.0, 'med': 0.64, 'q3': 0.95}}

Castle descent (castle level to the Valley): {'ascended': {'trap door or hole': 30}, 'near': {'trap door or hole': 29}}. Kills at the Castle: asc [('soldier', 429), ('sergeant', 66), ('gremlin', 47), ('it', 45), ('troll', 41), ('lieutenant', 38), ('xorn', 37), ('rust monster', 36), ('giant eel', 35), ('shark', 32)]; near [('soldier', 313), ('troll', 56), ('sergeant', 51), ('gremlin', 41), ('xorn', 40), ('shark', 36), ('giant eel', 32), ('rust monster', 32), ('lieutenant', 29), ('rock troll', 25)].

Items picked up at the Castle: asc [('wand of digging', 131), ('ring of levitation', 105), ('wand of teleportation', 99), ('K-ration', 78), ('wand of create monster', 63), ('wand of striking', 62), ('wand of cold', 46), ('wand of magic missile', 44), ('scroll of enchant armor', 44), ('food ration', 43), ('wand of death', 39), ('K-rations', 37), ('wand of sleep', 37), ('ring of increase damage', 37)]; near [('ring of levitation', 38), ('pick-axe', 35), ('wand of digging', 30), ('wand of lightning', 22), ('scroll of enchant weapon', 19), ('food ration', 18), ('wand of teleportation', 15), ('C-ration', 13), ('unicorn horn', 13), ('K-ration', 13), ('Staff of Aesculapius', 13), ('wand of magic missile', 12), ('wand of sleep', 12), ('ring mail', 12)].

Wishes by window (livelog): {'ascended': {'games_with_wish': 351, 'games': 383, 'wish_count': {'n': 351, 'q1': 4.0, 'med': 5.0, 'q3': 7.0}, 'first_wish_turn': {'n': 351, 'q1': 9159.5, 'med': 23736.0, 'q3': 36775.5}, 'first_where': {'before Medusa': 219, 'after Gehennom entry': 50, 'between Medusa and Gehennom': 79, 'unplaced': 3}, 'window_wishes': {'n': 348, 'q1': 0.0, 'med': 1.0, 'q3': 2.0}, 'before_medusa_wishes': {'n': 351, 'q1': 0.0, 'med': 1.0, 'q3': 2.0}, 'after_gehennom_wishes': {'n': 351, 'q1': 2.0, 'med': 3.0, 'q3': 4.0}, 'xlog_wish_cnt': {'n': 383, 'q1': 3.0, 'med': 5.0, 'q3': 7.0}}, 'near': {'games_with_wish': 429, 'games': 570, 'wish_count': {'n': 429, 'q1': 2.0, 'med': 3.0, 'q3': 5.0}, 'first_wish_turn': {'n': 429, 'q1': 5689.0, 'med': 13210.0, 'q3': 27644.0}, 'first_where': {'before Medusa': 305, 'between Medusa and Gehennom': 55, 'after Gehennom entry': 41, 'unplaced': 28}, 'window_wishes': {'n': 401, 'q1': 0.0, 'med': 0.0, 'q3': 2.0}, 'before_medusa_wishes': {'n': 429, 'q1': 0.0, 'med': 1.0, 'q3': 2.0}, 'after_gehennom_wishes': {'n': 429, 'q1': 0.0, 'med': 0.0, 'q3': 2.0}, 'xlog_wish_cnt': {'n': 570, 'q1': 1.0, 'med': 2.0, 'q3': 4.0}}}

## 5. Where near-ascenders died

{'other branch (Quest, Ludios, Mines, ...)': 33, 'Gehennom or another branch after entering Gehennom': 325, 'Dungeons of Doom (castle depth unknown)': 155, 'at the Castle': 37, 'between Medusa and the Castle': 1, 'Medusa-to-Castle band (Medusa level unresolved)': 4, 'before Medusa': 12, 'at Medusa': 3}
- other branch (Quest, Ludios, Mines, ...): [('killed by Master Kaen', 5), ('killed by rock troll', 3), ('dissolved in molten lava', 3), ('crushed to death by collapsing drawbridge', 2), ('petrified by soldier', 2), ('killed by Lord Surtur', 2), ('killed by Pelias', 2), ('burned by molten lava', 2)]
- Gehennom or another branch after entering Gehennom: [('quit', 15), ('petrified by cockatrice corpse', 14), ('killed by Death (with Amulet)', 12), ('killed by Pestilence (with Amulet)', 11), ('dissolved in molten lava', 11), ('killed by Famine (with Amulet)', 11), ('poisoned by Demogorgon', 10), ('killed by Yeenoghu', 9)]
- Dungeons of Doom (castle depth unknown): [('killed by minotaur', 28), ('crushed to death by collapsing drawbridge', 9), ('quit', 9), ('petrified by cockatrice', 7), ('drowned in pool of water by giant eel', 5), ('killed by Olog-hai', 5), ('killed by captain', 4), ('killed by brainlessness', 4)]
- at the Castle: [('killed by minotaur', 7), ('crushed to death by collapsing drawbridge', 3), ('drowned in moat by giant eel', 3), ('killed by lieutenant', 2), ('crushed to death by exploding drawbridge', 2), ('killed by baluchitherium', 1), ('killed by red dragon', 1), ('killed by displacer beast', 1)]
- between Medusa and the Castle: [('killed by Olog-hai', 1)]
- Medusa-to-Castle band (Medusa level unresolved): [('killed by minotaur', 1), ('killed by clay golem', 1), ('killed by priest of Lugh', 1), ('killed by stone golem', 1)]
- before Medusa: [('petrified by cockatrice', 2), ('petrified by cockatrice corpse', 2), ('petrified by captain (with Amulet)', 1), ('killed by sergeant', 1), ('killed by lizard', 1), ('killed by wrath of Set', 1), ('choked on floating eye corpse', 1), ('petrified by cockatrice (with Amulet)', 1)]
- at Medusa: [('petrified by cockatrice', 1), ('choked on gargoyle corpse', 1), ('drowned in pool of water by electric eel', 1)]

## Coverage

{'ascended': {'games': 277, 'with_dumplog': 266, 'quest_observed': 32, 'quest_entry_arrival_seen': 31, 'medusa_level_resolved': 29, 'medusa_level_observed>=30msgs': 24, 'castle_level_resolved': 266, 'castle_level_observed': 102, 'castle_level_observed>=300turns': 22}, 'near': {'games': 431, 'with_dumplog': 238, 'quest_observed': 53, 'quest_entry_arrival_seen': 52, 'medusa_level_resolved': 54, 'medusa_level_observed>=30msgs': 48, 'castle_level_resolved': 181, 'castle_level_observed': 64, 'castle_level_observed>=300turns': 20}}
