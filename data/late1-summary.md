# Late-game catalog: Quest, Medusa, Castle

Cohort: ascenders and near-ascenders (killed Medusa, entered Gehennom or reached Dlvl 20, not ascended). Livelog ("Major events" in the dumplog) covers 383 ascender and 570 near-ascender games from start to end; the ttyrec message tables cover 794 games but only partial stretches. Every ttyrec count is a lower bound. Intervals are 90% account-resampled; "n" is games.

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
| ascended | 22 | 35498 (25090 to 42196; n=22) | 15 (14 to 16; n=22) | 146 (138 to 169; n=22) | 146 (139 to 206; n=22) | 1 (1 to 1; n=22) | -22 (-31 to -17; n=22) | 4% (0% to 14%; n=22) | 14% (4% to 28%; n=22) |
| near | 49 | 22379 (15854 to 25884; n=49) | 13 (11 to 14; n=49) | 109 (102 to 124; n=49) | 116 (107 to 126; n=49) | 1 (1 to 1; n=49) | -10 (-12 to -6; n=49) | 0% (0% to 0%; n=49) | 2% (0% to 6%; n=49) |

Portal level (Dlvl): {'ascended': {13: 4, 12: 3, 40: 1, 14: 7, 15: 4, 16: 1, 8: 1, 11: 1}, 'near': {14: 6, 13: 9, 15: 10, 12: 13, 11: 4, 7: 1, 16: 5, 17: 1}}. XL at entry: {'ascended': {10: 1, 11: 4, 13: 1, 14: 4, 15: 4, 16: 1, 17: 3, 21: 2, 26: 1, 30: 1}, 'near': {9: 2, 10: 7, 11: 11, 12: 4, 13: 6, 14: 10, 15: 3, 16: 2, 17: 2, 23: 1, 24: 1}}.

Quest text events seen on screen (games / events):

| Event | ascended games | near games | XL (asc) | XL (near) |
|---|---|---|---|---|
| assignquest | 13 / 13 | 16 / 16 | 15.0 | 14.0 |
| badlevel | 2 / 2 | 5 / 5 | 12.0 | 12.0 |
| firsttime | 12 / 12 | 30 / 30 | 14.0 | 11.0 |
| goal_first | 13 / 13 | 19 / 20 | 16.0 | 14.0 |
| goal_next | 7 / 11 | 7 / 9 | 16.0 | 16.0 |
| gotit | 13 / 13 | 11 / 11 | 16.0 | 14.0 |
| killed_nemesis | 11 / 11 | 10 / 10 | 17.0 | 14.0 |
| leader_first | 13 / 13 | 18 / 18 | 15.0 | 14.0 |
| leader_last | 0 / 0 | 1 / 1 | None | 13.0 |
| leader_next | 2 / 2 | 2 / 2 | 15.0 | 14.0 |
| locate_first | 12 / 12 | 15 / 15 | 15.0 | 14.0 |
| locate_next | 5 / 9 | 4 / 5 | 16.0 | 17.0 |
| nemesis_first | 3 / 3 | 11 / 11 | 14.0 | 14.0 |
| nemesis_next | 2 / 2 | 9 / 13 | 15.0 | 14.0 |
| nemesis_other | 2 / 3 | 4 / 6 | 16.0 | 14.5 |
| nemesis_wantsit | 0 / 0 | 1 / 7 | None | 14.0 |
| nexttime | 10 / 20 | 16 / 24 | 14.0 | 13.5 |
| offeredit | 9 / 9 | 9 / 9 | 17.0 | 15.0 |
| posthanks | 8 / 14 | 6 / 49 | 17.0 | 14.0 |
| quest_portal | 15 / 37 | 33 / 98 | 11.0 | 10.5 |
| quest_portal_again | 34 / 130 | 64 / 175 | 14.0 | 12.0 |
| quest_portal_demand | 5 / 8 | 3 / 19 | 25.5 | 12.0 |

Observed time and danger per quest level (turns observed; min HP as share of max):

- ascended: Home 1: 22 games, 210.0 turns, min HP frac 0.97, 0 below 1/3; Home 2: 18 games, 191.5 turns, min HP frac 0.91, 0 below 1/3; Home 3: 16 games, 333.0 turns, min HP frac 0.88, 0 below 1/3; Home 4: 16 games, 294.0 turns, min HP frac 0.94, 0 below 1/3; Home 5: 16 games, 343.0 turns, min HP frac 0.92, 1 below 1/3; Home 6: 10 games, 376.5 turns, min HP frac 0.9, 0 below 1/3
- near: Home 1: 52 games, 122.5 turns, min HP frac 0.95, 2 below 1/3; Home 2: 25 games, 93.0 turns, min HP frac 0.98, 0 below 1/3; Home 3: 27 games, 261.0 turns, min HP frac 0.83, 5 below 1/3; Home 4: 28 games, 151.0 turns, min HP frac 0.93, 1 below 1/3; Home 5: 31 games, 288.0 turns, min HP frac 0.69, 10 below 1/3; Home 6: 11 games, 72.0 turns, min HP frac 0.0, 9 below 1/3

Quest-level kills (most common): ascenders [('fire ant', 164), ('vampire bat', 138), ('wolf', 112), ('ogre', 112), ('human zombie', 102), ('wraith', 99), ('fire giant', 88), ('invisible stalker', 65), ('leprechaun', 54), ('forest centaur', 51)]; near-ascenders [('wolf', 562), ('vampire bat', 181), ('invisible stalker', 112), ('ninja', 108), ('it', 107), ('earth elemental', 78), ('fire ant', 72), ('xorn', 67), ('snake', 62), ('garter snake', 54)].

## 3. Medusa

Arrival (ttyrec, first observed arrival):

| Group | Games | Turn | XL | HP | HP/MaxHP | AC | Pet adjacent |
|---|---|---|---|---|---|---|---|
| ascended | 26 | 49898 (30036 to 57807; n=26) | 16 (14 to 22; n=26) | 173 (147 to 318; n=26) | 1 (1 to 1; n=26) | -26 (-37 to -20; n=26) | 0% (0% to 0%; n=26) |
| near | 45 | 32276 (25103 to 36695; n=45) | 13 (12 to 14; n=45) | 111 (102 to 122; n=45) | 1 (0.99 to 1; n=45) | -15 (-16 to -13; n=45) | 4% (0% to 10%; n=45) |

Crossing method (games whose Medusa level is resolved and has at least 30 recorded messages): {'ascended': {'flying': 4, 'levitation': 13, 'levitation+flying': 2, 'no crossing evidence seen': 2, 'dig down': 2}, 'near': {'dig down': 9, 'levitation': 17, 'no crossing evidence seen': 10, 'flying': 8}}.

Events on the Medusa level (events / games): {'ascended': {'inv_amulet_flying': (13, 5), 'inv_ring_lev': (92, 16), 'inv_waterwalk': (2, 1), 'med_cockatrice': (1, 1), 'med_dig_pit_hole': (2, 2), 'med_eel_grab': (1, 1), 'med_fall_through': (2, 2), 'med_float_up': (77, 17), 'med_gaze_reflected': (5, 4), 'med_helper_kill': (20, 6), 'med_kill_msg': (6, 6), 'med_perseus': (1, 1), 'med_pickup': (5, 4), 'med_stoned_by_gaze': (3, 3), 'med_wear_blindfold': (72, 16), 'med_wear_reflection': (13, 3)}, 'near': {'inv_amulet_flying': (4, 4), 'inv_levboots': (1, 1), 'inv_ring_lev': (44, 14), 'inv_waterwalk': (1, 1), 'med_cockatrice': (2, 1), 'med_dig_pit_hole': (11, 9), 'med_eel_grab': (1, 1), 'med_fall_through': (6, 6), 'med_float_up': (39, 19), 'med_gaze_reflected': (12, 10), 'med_helper_kill': (51, 16), 'med_hero_meets_gaze': (2, 2), 'med_kill_msg': (16, 16), 'med_perseus': (19, 12), 'med_pickup': (22, 9), 'med_stoned_by_gaze': (7, 7), 'med_water_fall': (12, 3), 'med_wear_blindfold': (63, 23), 'med_wear_reflection': (4, 3)}}

Medusa level, observed: {'ascended': {'games': 21, 'observed_turns': {'n': 21, 'q1': 70.0, 'med': 194.0, 'q3': 631.0}, 'min_hp_frac': {'n': 21, 'q1': 0.71, 'med': 0.87, 'q3': 0.97}, 'below_third': 2}, 'near': {'games': 44, 'observed_turns': {'n': 44, 'q1': 68.75, 'med': 270.5, 'q3': 602.25}, 'min_hp_frac': {'n': 44, 'q1': 0.05, 'med': 0.62, 'q3': 0.92}, 'below_third': 16}}. Deaths of near-ascenders at the Medusa level: {'ascended': [], 'near': [('petrified by Medusa', 2), ('petrified by a cockatrice', 1), ('drowned in a pool of water by an electric eel', 1), ('killed by a water troll', 1), ('petrified by a soldier', 1), ('petrified by tasting cockatrice meat', 1), ('choked on a gargoyle corpse', 1), ('petrified by a chickatrice', 1)]}.

## 4. Castle

| Group | Games | Turn | XL | HP | HP/MaxHP | AC | Pet adjacent |
|---|---|---|---|---|---|---|---|
| ascended | 91 | 57625 (47461 to 61029; n=91) | 21 (19 to 23; n=91) | 273 (242 to 307; n=91) | 1 (1 to 1; n=91) | -36 (-37 to -35; n=91) | 3% (0% to 9%; n=91) |
| near | 57 | 40833 (39004 to 45974; n=57) | 15 (15 to 17; n=57) | 145 (129 to 161; n=57) | 1 (0.99 to 1; n=57) | -20 (-29 to -16; n=57) | 12% (6% to 20%; n=57) |

- ascended castle games with recording on the level: {'games': 79, 'observed_turns': {'n': 79, 'q1': 54.5, 'med': 85.0, 'q3': 251.5}, 'bridge_down_seen': {'n': 79, 'accounts': 47, 'est': 0.025, 'lo': 0.0, 'hi': 0.054, 'k': 2}, 'tune_hints': {'n': 79, 'accounts': 47, 'est': 0.0, 'lo': 0.0, 'hi': 0.0, 'k': 0}, 'instrument_played': {'n': 79, 'accounts': 47, 'est': 0.013, 'lo': 0.0, 'hi': 0.032, 'k': 1}, 'bridge_destroyed': {'n': 79, 'accounts': 47, 'est': 0.063, 'lo': 0.022, 'hi': 0.116, 'k': 5}, 'wand_of_wishing_seen': {'n': 79, 'accounts': 47, 'est': 0.076, 'lo': 0.031, 'hi': 0.133, 'k': 6}, 'wish_prompt_at_castle': {'n': 79, 'accounts': 47, 'est': 0.076, 'lo': 0.03, 'hi': 0.127, 'k': 6}, 'wish_prompts': {'n': 6, 'q1': 1.0, 'med': 2.0, 'q3': 6.0}, 'soldiers_killed': {'n': 16, 'q1': 1.0, 'med': 2.5, 'q3': 46.25}, 'gold': {'n': 10, 'q1': 205.25, 'med': 879.5, 'q3': 1803.5}, 'elbereth_read': {'n': 79, 'accounts': 47, 'est': 0.215, 'lo': 0.1, 'hi': 0.354, 'k': 17}, 'moat_fall': {'n': 79, 'accounts': 47, 'est': 0.0, 'lo': 0.0, 'hi': 0.0, 'k': 0}, 'min_hp_frac': {'n': 79, 'q1': 0.9, 'med': 0.99, 'q3': 1.0}}
- near castle games with recording on the level: {'games': 57, 'observed_turns': {'n': 57, 'q1': 68.0, 'med': 126.0, 'q3': 397.0}, 'bridge_down_seen': {'n': 57, 'accounts': 43, 'est': 0.123, 'lo': 0.053, 'hi': 0.2, 'k': 7}, 'tune_hints': {'n': 57, 'accounts': 43, 'est': 0.07, 'lo': 0.018, 'hi': 0.129, 'k': 4}, 'instrument_played': {'n': 57, 'accounts': 43, 'est': 0.14, 'lo': 0.059, 'hi': 0.232, 'k': 8}, 'bridge_destroyed': {'n': 57, 'accounts': 43, 'est': 0.035, 'lo': 0.0, 'hi': 0.078, 'k': 2}, 'wand_of_wishing_seen': {'n': 57, 'accounts': 43, 'est': 0.105, 'lo': 0.019, 'hi': 0.196, 'k': 6}, 'wish_prompt_at_castle': {'n': 57, 'accounts': 43, 'est': 0.088, 'lo': 0.017, 'hi': 0.169, 'k': 5}, 'wish_prompts': {'n': 5, 'q1': 1.0, 'med': 1.0, 'q3': 3.0}, 'soldiers_killed': {'n': 16, 'q1': 2.0, 'med': 10.5, 'q3': 46.75}, 'gold': {'n': 10, 'q1': 162.0, 'med': 492.0, 'q3': 832.0}, 'elbereth_read': {'n': 57, 'accounts': 43, 'est': 0.211, 'lo': 0.107, 'hi': 0.322, 'k': 12}, 'moat_fall': {'n': 57, 'accounts': 43, 'est': 0.018, 'lo': 0.0, 'hi': 0.053, 'k': 1}, 'min_hp_frac': {'n': 57, 'q1': 0.0, 'med': 0.62, 'q3': 0.97}}

Castle descent (castle level to the Valley): {'ascended': {'trap door or hole': 21, 'stairs/other (no fall message seen)': 1}, 'near': {'trap door or hole': 26, 'stairs/other (no fall message seen)': 1}}. Kills at the Castle: asc [('soldier', 246), ('gremlin', 44), ('sergeant', 43), ('it', 28), ('troll', 27), ('giant eel', 25), ('hill orc', 23), ('shark', 20), ('rust monster', 19), ('killer bee', 19)]; near [('soldier', 293), ('troll', 56), ('sergeant', 45), ('xorn', 34), ('rust monster', 30), ('shark', 28), ('gremlin', 28), ('lieutenant', 25), ('rock troll', 24), ('it', 23)].

Items picked up at the Castle: asc [('wand of teleportation', 85), ('wand of digging', 78), ('wand of death', 35), ('ring of increase damage', 35), ('wand of striking', 34), ('wand of create monster', 33), ('pick-axe', 32), ('scroll of enchant armor', 30), ('ring of levitation', 28), ('scrolls of blank paper', 28), ('wand of polymorph', 26), ('wand of magic missile', 26), ('wand of cold', 26), ('wand of sleep', 25)]; near [('pick-axe', 24), ('ring of levitation', 23), ('wand of lightning', 17), ('wand of digging', 15), ('Staff of Aesculapius', 13), ('unicorn horn', 12), ('ring mail', 11), ('scroll of enchant weapon', 10), ('cockatrice corpse', 10), ('Grayswandir', 9), ('ring of regeneration', 8), ('wand of teleportation', 8), ('magic marker', 8), ('K-ration', 8)].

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

{'ascended': {'games': 334, 'with_dumplog': 323, 'quest_observed': 28, 'quest_entry_arrival_seen': 22, 'medusa_level_resolved': 29, 'medusa_level_observed>=30msgs': 23, 'castle_level_resolved': 322, 'castle_level_observed': 79, 'castle_level_observed>=300turns': 18}, 'near': {'games': 460, 'with_dumplog': 257, 'quest_observed': 59, 'quest_entry_arrival_seen': 51, 'medusa_level_resolved': 51, 'medusa_level_observed>=30msgs': 44, 'castle_level_resolved': 198, 'castle_level_observed': 57, 'castle_level_observed>=300turns': 19}}
