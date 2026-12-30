# Theft: nymphs, monkeys, leprechauns and foocubi, strong against ordinary players

Tool: `tools/theft_scan.py` (scan on minisforum, `analyze` here; analysis in `tools/theft_analysis.py`). Cohorts, de-duplication and message reading as `tools/luckevents_scan.py`: strong = ascended and near-ascended games of 1,000+ turns, ordinary = the ordinary cohort, accounts over the book caps left out, curses re-displays within 30 turns dropped. Recordings are partial, so every count is a lower bound; a message window may show a line a few turns late. Intervals are 5th to 95th percentile of account resamples; NOT DIFFERENT where they overlap.

- strong: 463 games, 200 accounts, 3725786 recorded turns of 23395118, median game 46907 turns
- ordinary: 279 games, 169 accounts, 1233277 recorded turns of 2691285, median game 7885 turns

Excluded while building the cohort: {'capped account': 318, 'legacy or failed status piece': 128, 'under 1000 turns': 1, 'no xlog row': 181}.

Definitions. Theft line: "X stole Y." or "X steals Y!" (nymph, monkey, ape; "She stole" resolved to the nymph named just before), "Your purse feels lighter." (leprechaun). Incident: theft lines by one thief type on one level within 10 turns of each other. Aftermath window: 300 turns from the first theft line, same level for kills. Thief killed: "You kill/destroy the <thief>" (hero) or "The <thief> is killed" (a pet or another monster). Recovered: after her death an item with the same name is picked up (a "x - item" line outside an inventory menu) within 50 turns. Gave up: left the level within 100 turns with no kill. Fights on: hero attack message on her within 2 turns after the theft line.

## 1. Theft per game, by thief

| thief | strong: games with a theft incident | ordinary | verdict | strong median incidents among games with any (theft lines) | ordinary median | per 10,000 recorded turns strong [point, lo, hi] | ordinary | verdict |
|---|---|---|---|---|---|---|---|---|
| nymph | 18.6% (14.2 to 22.9); 86 of 463 games | 26.5% (22.1 to 30.4); 74 of 279 games | NOT DIFFERENT | 1.0 (2.0) | 1.0 (1.0) | [0.5, 0.33, 0.7] | [1.27, 1.0, 1.64] | strong lower |
| monkey or ape | 11.0% (8.1 to 13.9); 51 of 463 games | 14.0% (11.0 to 17.3); 39 of 279 games | NOT DIFFERENT | 1 (1) | 1 (1) | [0.21, 0.14, 0.32] | [0.42, 0.31, 0.55] | NOT DIFFERENT |
| leprechaun gold | 17.9% (14.0 to 22.0); 83 of 463 games | 22.9% (18.2 to 27.3); 64 of 279 games | NOT DIFFERENT | 1 (1) | 1.0 (1.0) | [0.5, 0.34, 0.72] | [0.88, 0.69, 1.1] | NOT DIFFERENT |
| unseen thief | 1.5% (0.7 to 2.4); 7 of 463 games | 1.1% (0.0 to 2.2); 3 of 279 games | NOT DIFFERENT | 1 (1) | 1 (1) | [0.02, 0.01, 0.04] | [0.03, 0.0, 0.07] | NOT DIFFERENT |
| any of the three | 30.7% (24.9 to 36.4); 142 of 463 games | 45.2% (39.7 to 49.8); 126 of 279 games | strong lower | | | | | |

Incidents and theft lines: strong nymph: 186 incidents, 231 lines; ordinary nymph: 157 incidents, 214 lines; strong monkey: 78 incidents, 80 lines; ordinary monkey: 52 incidents, 59 lines; strong leprechaun: 185 incidents, 192 lines; ordinary leprechaun: 109 incidents, 115 lines.

### What is taken (nymph, monkey and unseen thief theft lines)

| | strong | ordinary |
|---|---|---|
| items stolen | 319 | 277 |
| armor | 89 (27.9%) | 65 (23.5%) |
| tool | 46 (14.4%) | 27 (9.7%) |
| weapon | 37 (11.6%) | 34 (12.3%) |
| other | 34 (10.7%) | 21 (7.6%) |
| scroll | 24 (7.5%) | 37 (13.4%) |
| wand | 23 (7.2%) | 22 (7.9%) |
| food | 16 (5.0%) | 16 (5.8%) |
| potion | 15 (4.7%) | 20 (7.2%) |
| ring | 15 (4.7%) | 14 (5.1%) |
| amulet | 11 (3.4%) | 6 (2.2%) |
| gem | 7 (2.2%) | 12 (4.3%) |
| spellbook | 2 (0.6%) | 3 (1.1%) |
| armor: body armor | 1 | 0 |
| armor: boots | 15 | 7 |
| armor: cloak | 32 | 25 |
| armor: gloves | 1 | 5 |
| armor: helmet | 25 | 19 |
| armor: shield | 15 | 9 |
| name shows a curse or blessing status | 189 | 129 |
| named cursed | 5 | 8 |
| valuable by name (life saving, reflection, magic resistance, holding, speed, free action, attack wands, artifacts...) | 66 | 31 |

By thief and category (strong): {'nymph': {'armor': 69, 'tool': 34, 'weapon': 26, 'wand': 18, 'other': 17, 'food': 14, 'potion': 14, 'scroll': 12, 'amulet': 11, 'ring': 10, 'gem': 4, 'spellbook': 2}, 'monkey': {'armor': 18, 'other': 15, 'tool': 12, 'weapon': 10, 'scroll': 10, 'wand': 5, 'ring': 4, 'gem': 3, 'food': 2, 'potion': 1}, 'unknown': {'armor': 2, 'other': 2, 'scroll': 2, 'weapon': 1, 'ring': 1}}. Ordinary: {'monkey': {'armor': 10, 'tool': 9, 'weapon': 7, 'other': 7, 'scroll': 6, 'potion': 5, 'wand': 4, 'food': 3, 'gem': 3, 'ring': 3, 'amulet': 2}, 'nymph': {'armor': 55, 'scroll': 30, 'weapon': 27, 'wand': 18, 'tool': 16, 'potion': 15, 'other': 14, 'food': 13, 'ring': 10, 'gem': 9, 'amulet': 4, 'spellbook': 3}, 'unknown': {'tool': 2, 'ring': 1, 'scroll': 1}}.

Valuable examples (strong): an uncursed +2 cloak of displacement; a cursed -1 cloak of displacement; an uncursed burnt +2 cloak of displacement; a wand of digging; an uncursed bag called holding containing 36 items; an uncursed wand of digging; a wand of create monster; an uncursed amulet of guarding; a +0 shield of reflection; an uncursed +1 pair of speed boots; a +0 cloak of protection; the blessed rustproof +0 Mjollnir; an uncursed wand of create monster; an uncursed ring of teleport control; a blessed bag called Holding containing 55 items

Most common stolen items (strong): zorkmid worth of merchandise 12; small shield 9; cloak of displacement 8; dwarvish iron helm 7; hooded cloak 6; dagger 6; broad short sword 5; cloak of protection 5; magic whistle 5; unicorn horn 5; elven leather helm 5; candle 4; iron skull cap 4; speed boot 4; key 4

Armor taken by seduction (the removal line before the theft): strong: 39 removal lines, slots {'cloak': 10, 'boots': 7, 'helm': 5, 'hat': 5, 'shoes': 5, 'shield': 2, 'wrapping': 2, 'silver shield': 1, 'apron': 1, 'robe': 1}; ordinary: 31 removal lines, slots {'cloak': 9, 'helm': 6, 'boots': 6, 'hat': 2, 'suit': 2, 'shoes': 2, 'gloves': 1, 'silver shield': 1, 'dragon': 1, 'robe': 1}

Foocubi (very attracted lines; their armor removal is voluntary and they steal only a ring or gold): strong: 8.6% (6.0 to 11.3); 40 of 463 games, time stands still 180, gold taken 8, ring taken 0; ordinary: 2.2% (0.8 to 3.7); 6 of 279 games, time stands still 6, gold taken 1, ring taken 0

## 2. Aftermath

| thief | measure | strong | ordinary | verdict |
|---|---|---|---|---|
| nymph | thief killed within 300 turns (hero, pet or other) | 65.6% (59.7 to 71.5); 122 of 186 | 35.7% (26.2 to 47.2); 56 of 157 | strong higher |
| nymph | killed by the hero | 61.8% (55.5 to 68.1); 115 of 186 | 27.4% (20.2 to 36.4); 43 of 157 | strong higher |
| nymph | killed by a pet or another monster | 3.8% (1.6 to 6.7); 7 of 186 | 8.3% (2.2 to 15.9); 13 of 157 | NOT DIFFERENT |
| nymph | no kill seen | 34.4% (28.5 to 40.3); 64 of 186 | 64.3% (52.9 to 73.9); 101 of 157 | strong lower |
| nymph | gave up: left the level within 100 turns, no kill | 14.0% (10.1 to 18.9); 26 of 186 | 19.7% (13.1 to 26.7); 31 of 157 | NOT DIFFERENT |
| nymph | hero attacks her within 2 turns after the theft | 7.0% (4.3 to 9.9); 13 of 186 | 3.8% (1.2 to 6.6); 6 of 157 | NOT DIFFERENT |
| nymph | item (or gold) recovered, of all incidents | 50.5% (45.0 to 56.3); 94 of 186 | 26.1% (17.9 to 35.6); 41 of 157 | strong higher |
| nymph | item recovered, of incidents where she died | 77.0% (70.6 to 83.8); 94 of 122 | 73.2% (62.3 to 82.6); 41 of 56 | NOT DIFFERENT |
| nymph | thief could not teleport (no-teleport level) | 16.1% (11.0 to 21.8); 30 of 186 | 7.0% (3.6 to 11.4); 11 of 157 | NOT DIFFERENT |
| nymph | thief zaps a wand afterwards | 4.3% (1.7 to 7.4); 8 of 186 | 6.4% (2.1 to 12.0); 10 of 157 | NOT DIFFERENT |
| nymph | median turns from theft to her death | 35.0 | 72.0 | |
| nymph | she died <=3 turns after the theft | 14.5% (10.1 to 18.7); 27 of 186 | 3.2% (1.2 to 5.7); 5 of 157 | strong higher |
| nymph | she died 4-30 turns after the theft | 16.7% (11.8 to 21.1); 31 of 186 | 7.6% (4.0 to 11.8); 12 of 157 | NOT DIFFERENT |
| nymph | she died 31-100 turns after the theft | 18.8% (14.7 to 23.8); 35 of 186 | 10.8% (7.1 to 15.5); 17 of 157 | NOT DIFFERENT |
| nymph | she died 101-300 turns after the theft | 15.6% (10.8 to 20.6); 29 of 186 | 14.0% (8.9 to 20.0); 22 of 157 | NOT DIFFERENT |
| nymph | a further theft by the same kind on the same level within 300 turns | 20.4% (14.7 to 25.1); 38 of 186 | 34.4% (24.7 to 43.3); 54 of 157 | NOT DIFFERENT |
| nymph | "vanishes" / "appears close by" line within 3 turns | 73.7% (66.3 to 79.6); 137 of 186 | 80.9% (73.9 to 87.9); 127 of 157 | NOT DIFFERENT |
| nymph | how the hero killed her | {'melee': 86, 'ranged': 29, 'other': 7} | {'melee': 31, 'other': 13, 'ranged': 12} | |
| monkey | thief killed within 300 turns (hero, pet or other) | 79.5% (66.2 to 91.0); 62 of 78 | 76.9% (65.9 to 88.1); 40 of 52 | NOT DIFFERENT |
| monkey | killed by the hero | 73.1% (60.7 to 84.2); 57 of 78 | 61.5% (46.4 to 77.5); 32 of 52 | NOT DIFFERENT |
| monkey | killed by a pet or another monster | 6.4% (2.6 to 10.4); 5 of 78 | 15.4% (6.5 to 24.1); 8 of 52 | NOT DIFFERENT |
| monkey | no kill seen | 20.5% (9.0 to 33.8); 16 of 78 | 23.1% (11.9 to 34.1); 12 of 52 | NOT DIFFERENT |
| monkey | gave up: left the level within 100 turns, no kill | 16.7% (5.7 to 30.1); 13 of 78 | 9.6% (2.0 to 18.6); 5 of 52 | NOT DIFFERENT |
| monkey | hero attacks her within 2 turns after the theft | 35.9% (25.0 to 45.8); 28 of 78 | 30.8% (21.7 to 42.9); 16 of 52 | NOT DIFFERENT |
| monkey | item (or gold) recovered, of all incidents | 60.3% (47.1 to 72.5); 47 of 78 | 51.9% (41.7 to 63.3); 27 of 52 | NOT DIFFERENT |
| monkey | item recovered, of incidents where she died | 75.8% (64.2 to 85.5); 47 of 62 | 67.5% (56.8 to 79.1); 27 of 40 | NOT DIFFERENT |
| monkey | thief could not teleport (no-teleport level) | 0.0% (0.0 to 0.0); 0 of 78 | 0.0% (0.0 to 0.0); 0 of 52 | NOT DIFFERENT |
| monkey | thief zaps a wand afterwards | 0.0% (0.0 to 0.0); 0 of 78 | 0.0% (0.0 to 0.0); 0 of 52 | NOT DIFFERENT |
| monkey | median turns from theft to her death | 2.0 | 6.0 | |
| monkey | she died <=3 turns after the theft | 48.7% (40.0 to 57.0); 38 of 78 | 30.8% (20.7 to 42.2); 16 of 52 | NOT DIFFERENT |
| monkey | she died 4-30 turns after the theft | 23.1% (15.6 to 29.3); 18 of 78 | 34.6% (24.2 to 45.7); 18 of 52 | NOT DIFFERENT |
| monkey | she died 31-100 turns after the theft | 6.4% (1.7 to 11.8); 5 of 78 | 9.6% (3.8 to 16.7); 5 of 52 | NOT DIFFERENT |
| monkey | she died 101-300 turns after the theft | 1.3% (0.0 to 3.8); 1 of 78 | 1.9% (0.0 to 5.6); 1 of 52 | NOT DIFFERENT |
| monkey | a further theft by the same kind on the same level within 300 turns | 20.5% (9.2 to 31.2); 16 of 78 | 19.2% (7.0 to 29.7); 10 of 52 | NOT DIFFERENT |
| monkey | "vanishes" / "appears close by" line within 3 turns | 0.0% (0.0 to 0.0); 0 of 78 | 3.8% (0.0 to 8.7); 2 of 52 | NOT DIFFERENT |
| monkey | how the hero killed her | {'melee': 50, 'other': 5, 'ranged': 7} | {'melee': 20, 'other': 8, 'ranged': 12} | |
| leprechaun | thief killed within 300 turns (hero, pet or other) | 50.8% (40.7 to 60.1); 94 of 185 | 38.5% (26.4 to 51.0); 42 of 109 | NOT DIFFERENT |
| leprechaun | killed by the hero | 46.5% (36.6 to 55.7); 86 of 185 | 33.9% (22.3 to 45.7); 37 of 109 | NOT DIFFERENT |
| leprechaun | killed by a pet or another monster | 4.3% (1.2 to 7.6); 8 of 185 | 4.6% (1.0 to 9.0); 5 of 109 | NOT DIFFERENT |
| leprechaun | no kill seen | 49.2% (39.9 to 59.4); 91 of 185 | 61.5% (49.0 to 73.6); 67 of 109 | NOT DIFFERENT |
| leprechaun | gave up: left the level within 100 turns, no kill | 25.9% (19.4 to 34.2); 48 of 185 | 18.3% (11.6 to 25.5); 20 of 109 | NOT DIFFERENT |
| leprechaun | hero attacks her within 2 turns after the theft | 6.5% (2.8 to 11.3); 12 of 185 | 4.6% (1.0 to 8.7); 5 of 109 | NOT DIFFERENT |
| leprechaun | item (or gold) recovered, of all incidents | 36.2% (28.0 to 44.7); 67 of 185 | 28.4% (19.3 to 37.8); 31 of 109 | NOT DIFFERENT |
| leprechaun | item recovered, of incidents where she died | 71.3% (63.6 to 79.1); 67 of 94 | 73.8% (65.9 to 82.8); 31 of 42 | NOT DIFFERENT |
| leprechaun | thief could not teleport (no-teleport level) | 9.2% (4.4 to 14.4); 17 of 185 | 11.0% (5.0 to 17.2); 12 of 109 | NOT DIFFERENT |
| leprechaun | thief zaps a wand afterwards | 1.6% (0.0 to 3.5); 3 of 185 | 2.8% (0.0 to 7.8); 3 of 109 | NOT DIFFERENT |
| leprechaun | median turns from theft to her death | 46.5 | 105.0 | |
| leprechaun | she died <=3 turns after the theft | 10.3% (6.6 to 13.9); 19 of 185 | 2.8% (0.8 to 5.9); 3 of 109 | strong higher |
| leprechaun | she died 4-30 turns after the theft | 13.0% (8.9 to 17.3); 24 of 185 | 9.2% (3.9 to 14.7); 10 of 109 | NOT DIFFERENT |
| leprechaun | she died 31-100 turns after the theft | 17.8% (12.4 to 23.2); 33 of 185 | 7.3% (3.6 to 11.3); 8 of 109 | strong higher |
| leprechaun | she died 101-300 turns after the theft | 9.7% (6.6 to 13.2); 18 of 185 | 19.3% (12.5 to 26.3); 21 of 109 | NOT DIFFERENT |
| leprechaun | a further theft by the same kind on the same level within 300 turns | 18.9% (14.1 to 24.1); 35 of 185 | 20.2% (13.3 to 26.5); 22 of 109 | NOT DIFFERENT |
| leprechaun | "vanishes" / "appears close by" line within 3 turns | 74.6% (66.2 to 82.8); 138 of 185 | 74.3% (65.0 to 82.7); 81 of 109 | NOT DIFFERENT |
| leprechaun | how the hero killed her | {'melee': 77, 'other': 8, 'ranged': 9} | {'melee': 21, 'ranged': 16, 'other': 5} | |

Nymph death by whether she could teleport: strong no-teleport killed 90.0% (81.8 to 97.0); 27 of 30, teleporting killed 60.9% (53.6 to 67.9); 95 of 156; recovered 63.3% (50.0 to 77.3); 19 of 30 against 48.1% (41.3 to 55.4); 75 of 156; ordinary no-teleport killed 90.9% (72.7 to 100.0); 10 of 11, teleporting killed 31.5% (21.9 to 42.7); 46 of 146; recovered 63.6% (40.0 to 85.7); 7 of 11 against 23.3% (15.1 to 32.7); 34 of 146

## 3. Techniques in the 300 turns after a theft (before the thief died, or the whole window if she lived)

### nymph

| technique | strong: share of incidents | ordinary | recovered when used (strong) | recovered when not used (strong) | share of strong recoveries that used it |
|---|---|---|---|---|---|
| put on a blindfold or towel | 22.6% (14.6 to 29.9); 42 of 186 | 10.8% (5.8 to 15.7); 17 of 157 | 52.4% (40.9 to 68.8); 22 of 42 | 50.0% (43.1 to 56.3); 72 of 144 | 23.4% (15.2 to 31.2); 22 of 94 |
| blind at any point (Blind status, not blind when she stole) | 30.6% (24.2 to 36.8); 57 of 186 | 20.4% (14.6 to 26.7); 32 of 157 | 40.4% (29.3 to 52.1); 23 of 57 | 55.0% (48.3 to 61.5); 71 of 129 | 24.5% (15.7 to 32.4); 23 of 94 |
| monster detection ("You sense the presence of monsters") | 0.0% (0.0 to 0.0); 0 of 186 | 2.5% (0.6 to 5.5); 4 of 157 | n/a (0) | 50.5% (45.0 to 56.3); 94 of 186 | 0.0% (0.0 to 0.0); 0 of 94 |
| object detection ("You detect the presence of objects") | 0.5% (0.0 to 1.6); 1 of 186 | 0.6% (0.0 to 1.8); 1 of 157 | 0.0% (0.0 to 0.0); 0 of 1 | 50.8% (45.2 to 56.7); 94 of 185 | 0.0% (0.0 to 0.0); 0 of 94 |
| threw or fired something that hit or missed her | 10.2% (5.1 to 15.5); 19 of 186 | 3.2% (0.6 to 7.5); 5 of 157 | 57.9% (33.3 to 87.5); 11 of 19 | 49.7% (43.6 to 55.1); 83 of 167 | 11.7% (5.1 to 20.5); 11 of 94 |
| ray or bolt hit or missed her | 10.8% (6.1 to 15.4); 20 of 186 | 7.0% (3.7 to 10.9); 11 of 157 | 75.0% (47.4 to 95.8); 15 of 20 | 47.6% (42.0 to 54.2); 79 of 166 | 16.0% (7.7 to 22.7); 15 of 94 |
| a pet or other monster attacked her ("The kitten bites the nymph") | 9.1% (5.6 to 13.9); 17 of 186 | 14.0% (7.1 to 22.0); 22 of 157 | 64.7% (50.0 to 81.2); 11 of 17 | 49.1% (42.5 to 55.3); 83 of 169 | 11.7% (6.5 to 18.8); 11 of 94 |
| opened the spell menu | 7.5% (3.4 to 13.1); 14 of 186 | 21.0% (12.4 to 31.2); 33 of 157 | 35.7% (9.1 to 57.1); 5 of 14 | 51.7% (46.1 to 58.2); 89 of 172 | 5.3% (0.8 to 12.0); 5 of 94 |
| zap prompt | 27.4% (20.1 to 33.7); 51 of 186 | 15.3% (8.8 to 23.1); 24 of 157 | 39.2% (18.4 to 56.8); 20 of 51 | 54.8% (46.7 to 64.1); 74 of 135 | 21.3% (9.5 to 30.8); 20 of 94 |
| read prompt | 8.1% (4.1 to 13.0); 15 of 186 | 9.6% (4.9 to 14.9); 15 of 157 | 40.0% (18.8 to 64.3); 6 of 15 | 51.5% (45.4 to 58.3); 88 of 171 | 6.4% (2.1 to 12.5); 6 of 94 |
| engraved Elbereth | 14.5% (7.8 to 22.1); 27 of 186 | 6.4% (2.6 to 11.3); 10 of 157 | 33.3% (13.8 to 54.2); 9 of 27 | 53.5% (46.6 to 61.5); 85 of 159 | 9.6% (2.4 to 16.0); 9 of 94 |
| dug | 5.4% (1.4 to 9.0); 10 of 186 | 2.5% (0.0 to 5.6); 4 of 157 | 60.0% (33.3 to 84.6); 6 of 10 | 50.0% (43.8 to 56.0); 88 of 176 | 6.4% (1.1 to 12.0); 6 of 94 |
| left the level within 100 turns | 33.3% (26.7 to 40.0); 62 of 186 | 22.9% (16.1 to 30.5); 36 of 157 | 45.2% (32.1 to 55.7); 28 of 62 | 53.2% (45.7 to 62.4); 66 of 124 | 29.8% (19.2 to 37.6); 28 of 94 |

### monkey

| technique | strong: share of incidents | ordinary | recovered when used (strong) | recovered when not used (strong) | share of strong recoveries that used it |
|---|---|---|---|---|---|
| put on a blindfold or towel | 0.0% (0.0 to 0.0); 0 of 78 | 1.9% (0.0 to 6.0); 1 of 52 | n/a (0) | 60.3% (47.1 to 72.5); 47 of 78 | 0.0% (0.0 to 0.0); 0 of 47 |
| blind at any point (Blind status, not blind when she stole) | 3.8% (0.9 to 8.0); 3 of 78 | 3.8% (0.0 to 8.3); 2 of 52 | 0.0% (0.0 to 0.0); 0 of 3 | 62.7% (50.0 to 75.0); 47 of 75 | 0.0% (0.0 to 0.0); 0 of 47 |
| monster detection ("You sense the presence of monsters") | 0.0% (0.0 to 0.0); 0 of 78 | 0.0% (0.0 to 0.0); 0 of 52 | n/a (0) | 60.3% (47.1 to 72.5); 47 of 78 | 0.0% (0.0 to 0.0); 0 of 47 |
| object detection ("You detect the presence of objects") | 0.0% (0.0 to 0.0); 0 of 78 | 0.0% (0.0 to 0.0); 0 of 52 | n/a (0) | 60.3% (47.1 to 72.5); 47 of 78 | 0.0% (0.0 to 0.0); 0 of 47 |
| threw or fired something that hit or missed her | 3.8% (1.1 to 7.4); 3 of 78 | 9.6% (0.0 to 22.6); 5 of 52 | 66.7% (33.3 to 100.0); 2 of 3 | 60.0% (46.2 to 72.7); 45 of 75 | 4.3% (0.0 to 10.0); 2 of 47 |
| ray or bolt hit or missed her | 6.4% (0.0 to 13.0); 5 of 78 | 13.5% (4.5 to 23.9); 7 of 52 | 20.0% (0.0 to 50.0); 1 of 5 | 63.0% (50.0 to 74.5); 46 of 73 | 2.1% (0.0 to 6.5); 1 of 47 |
| a pet or other monster attacked her ("The kitten bites the nymph") | 9.0% (3.9 to 14.9); 7 of 78 | 19.2% (8.8 to 29.5); 10 of 52 | 57.1% (16.7 to 87.5); 4 of 7 | 60.6% (47.6 to 72.3); 43 of 71 | 8.5% (1.9 to 17.0); 4 of 47 |
| opened the spell menu | 10.3% (2.9 to 19.2); 8 of 78 | 13.5% (5.0 to 23.1); 7 of 52 | 12.5% (0.0 to 30.0); 1 of 8 | 65.7% (52.6 to 78.2); 46 of 70 | 2.1% (0.0 to 6.5); 1 of 47 |
| zap prompt | 14.1% (3.8 to 26.5); 11 of 78 | 5.8% (0.0 to 13.5); 3 of 52 | 9.1% (0.0 to 33.3); 1 of 11 | 68.7% (57.4 to 79.7); 46 of 67 | 2.1% (0.0 to 6.5); 1 of 47 |
| read prompt | 6.4% (0.0 to 14.8); 5 of 78 | 5.8% (1.4 to 11.9); 3 of 52 | 0.0% (0.0 to 0.0); 0 of 5 | 64.4% (51.9 to 75.9); 47 of 73 | 0.0% (0.0 to 0.0); 0 of 47 |
| engraved Elbereth | 2.6% (0.0 to 6.2); 2 of 78 | 5.8% (0.0 to 11.5); 3 of 52 | 0.0% (0.0 to 0.0); 0 of 2 | 61.8% (49.3 to 73.2); 47 of 76 | 0.0% (0.0 to 0.0); 0 of 47 |
| dug | 0.0% (0.0 to 0.0); 0 of 78 | 3.8% (0.0 to 8.3); 2 of 52 | n/a (0) | 60.3% (47.1 to 72.5); 47 of 78 | 0.0% (0.0 to 0.0); 0 of 47 |
| left the level within 100 turns | 35.9% (24.5 to 49.4); 28 of 78 | 23.1% (11.8 to 35.3); 12 of 52 | 50.0% (32.1 to 75.0); 14 of 28 | 66.0% (50.0 to 79.6); 33 of 50 | 29.8% (17.8 to 43.9); 14 of 47 |

### leprechaun

| technique | strong: share of incidents | ordinary | recovered when used (strong) | recovered when not used (strong) | share of strong recoveries that used it |
|---|---|---|---|---|---|
| put on a blindfold or towel | 17.8% (9.5 to 26.1); 33 of 185 | 11.0% (5.5 to 17.1); 12 of 109 | 36.4% (19.2 to 57.1); 12 of 33 | 36.2% (27.6 to 45.1); 55 of 152 | 17.9% (8.9 to 25.4); 12 of 67 |
| blind at any point (Blind status, not blind when she stole) | 22.2% (13.7 to 30.5); 41 of 185 | 18.3% (11.9 to 26.2); 20 of 109 | 26.8% (14.7 to 40.7); 11 of 41 | 38.9% (29.6 to 47.7); 56 of 144 | 16.4% (8.0 to 23.5); 11 of 67 |
| monster detection ("You sense the presence of monsters") | 1.1% (0.0 to 2.4); 2 of 185 | 0.9% (0.0 to 2.7); 1 of 109 | 0.0% (0.0 to 0.0); 0 of 2 | 36.6% (28.0 to 44.2); 67 of 183 | 0.0% (0.0 to 0.0); 0 of 67 |
| object detection ("You detect the presence of objects") | 0.5% (0.0 to 1.5); 1 of 185 | 0.0% (0.0 to 0.0); 0 of 109 | 0.0% (0.0 to 0.0); 0 of 1 | 36.4% (28.2 to 44.9); 67 of 184 | 0.0% (0.0 to 0.0); 0 of 67 |
| threw or fired something that hit or missed her | 4.9% (1.2 to 9.2); 9 of 185 | 6.4% (0.9 to 14.3); 7 of 109 | 66.7% (50.0 to 100.0); 6 of 9 | 34.7% (26.4 to 42.7); 61 of 176 | 9.0% (3.0 to 15.3); 6 of 67 |
| ray or bolt hit or missed her | 1.6% (0.4 to 3.2); 3 of 185 | 11.0% (5.2 to 18.2); 12 of 109 | 100.0% (100.0 to 100.0); 3 of 3 | 35.2% (26.9 to 42.6); 64 of 182 | 4.5% (0.0 to 8.8); 3 of 67 |
| a pet or other monster attacked her ("The kitten bites the nymph") | 8.1% (4.4 to 12.7); 15 of 185 | 10.1% (4.0 to 17.7); 11 of 109 | 26.7% (11.8 to 50.0); 4 of 15 | 37.1% (27.8 to 45.6); 63 of 170 | 6.0% (1.5 to 12.1); 4 of 67 |
| opened the spell menu | 9.7% (3.7 to 16.7); 18 of 185 | 22.9% (13.2 to 34.4); 25 of 109 | 16.7% (5.0 to 33.3); 3 of 18 | 38.3% (30.4 to 46.0); 64 of 167 | 4.5% (1.1 to 9.7); 3 of 67 |
| zap prompt | 18.4% (12.9 to 24.4); 34 of 185 | 8.3% (4.2 to 13.3); 9 of 109 | 17.6% (6.5 to 31.2); 6 of 34 | 40.4% (30.4 to 49.0); 61 of 151 | 9.0% (3.0 to 16.7); 6 of 67 |
| read prompt | 10.3% (6.2 to 14.6); 19 of 185 | 10.1% (4.9 to 16.4); 11 of 109 | 0.0% (0.0 to 0.0); 0 of 19 | 40.4% (31.8 to 48.8); 67 of 166 | 0.0% (0.0 to 0.0); 0 of 67 |
| engraved Elbereth | 3.2% (0.7 to 5.5); 6 of 185 | 5.5% (2.4 to 9.7); 6 of 109 | 0.0% (0.0 to 0.0); 0 of 6 | 37.4% (28.8 to 46.3); 67 of 179 | 0.0% (0.0 to 0.0); 0 of 67 |
| dug | 5.9% (2.5 to 10.8); 11 of 185 | 4.6% (1.7 to 8.0); 5 of 109 | 9.1% (0.0 to 27.3); 1 of 11 | 37.9% (28.6 to 46.3); 66 of 174 | 1.5% (0.0 to 4.6); 1 of 67 |
| left the level within 100 turns | 38.4% (32.2 to 46.6); 71 of 185 | 21.1% (13.7 to 29.4); 23 of 109 | 26.8% (16.5 to 38.9); 19 of 71 | 42.1% (32.3 to 51.5); 48 of 114 | 28.4% (18.9 to 40.3); 19 of 67 |

Control: share of ordinary 300-turn stretches (aligned bins with 40 or more recorded messages) in the same games that hold the technique, for comparison with the incident shares above (the throw row counts any throw or shot, the zap, read and spell rows the prompt):

| technique | strong | ordinary |
|---|---|---|
| blindfold_on | 21.6% (15.9 to 27.2); 2175 of 10075 | 6.3% (4.2 to 8.6); 246 of 3933 |
| blind_status | 36.1% (31.4 to 40.6); 3639 of 10075 | 16.2% (14.2 to 18.4); 638 of 3933 |
| elbereth | 9.0% (6.7 to 10.9); 908 of 10075 | 11.6% (9.3 to 13.9); 456 of 3933 |
| throw_hit | 10.5% (8.1 to 13.3); 1060 of 10075 | 9.0% (6.0 to 12.6); 353 of 3933 |
| zap_prompt | 28.1% (23.8 to 32.5); 2835 of 10075 | 10.0% (8.4 to 11.6); 395 of 3933 |
| read_prompt | 23.9% (20.7 to 27.2); 2405 of 10075 | 13.9% (12.0 to 15.9); 548 of 3933 |
| spell_menu | 19.0% (13.3 to 25.3); 1916 of 10075 | 27.5% (21.1 to 33.8); 1081 of 3933 |
| detect_mon | 1.8% (1.0 to 2.8); 182 of 10075 | 1.8% (1.0 to 2.8); 69 of 3933 |
| detect_obj | 3.1% (2.0 to 4.3); 310 of 10075 | 0.7% (0.4 to 1.0); 27 of 3933 |
| dig | 10.7% (8.5 to 14.0); 1082 of 10075 | 8.0% (5.9 to 10.4); 314 of 3933 |

Recovery by how she died (nymph and monkey incidents where she died): strong {'melee': '78.7% (72.4 to 84.5); 107 of 136', 'ranged': '66.7% (52.4 to 80.6); 24 of 36', 'other': '83.3% (66.7 to 100.0); 10 of 12'}; ordinary {'melee': '74.5% (63.6 to 84.1); 38 of 51', 'ranged': '66.7% (53.8 to 82.1); 16 of 24', 'other': '66.7% (52.6 to 80.0); 14 of 21'}

### Techniques ranked by recovery (strong and ordinary pooled; techniques seen before she died; a quick melee kill leaves no time for any technique, so "not used" is flattered)

nymph: 343 incidents, 135 recoveries; recoveries by kill method {'melee': 89, 'ranged': 30, 'other': 16}; recoveries with none of the listed techniques (plain melee) 61.

| technique | incidents using it | recovered when used | recovered when not used | share of all recoveries that used it |
|---|---|---|---|---|
| ray or bolt hit or missed her | 31 | 71.0% (22 of 31) | 36.2% (113 of 312) | 16.3% |
| a pet or other monster attacked her ("The kitten bites the nymph") | 39 | 59.0% (23 of 39) | 36.8% (112 of 304) | 17.0% |
| dug | 14 | 57.1% (8 of 14) | 38.6% (127 of 329) | 5.9% |
| threw or fired something that hit or missed her | 24 | 54.2% (13 of 24) | 38.2% (122 of 319) | 9.6% |
| put on a blindfold or towel | 59 | 50.8% (30 of 59) | 37.0% (105 of 284) | 22.2% |
| blind at any point (Blind status, not blind when she stole) | 89 | 36.0% (32 of 89) | 40.6% (103 of 254) | 23.7% |
| zap prompt | 75 | 36.0% (27 of 75) | 40.3% (108 of 268) | 20.0% |
| opened the spell menu | 47 | 31.9% (15 of 47) | 40.5% (120 of 296) | 11.1% |
| left the level within 100 turns | 98 | 30.6% (30 of 98) | 42.9% (105 of 245) | 22.2% |
| engraved Elbereth | 37 | 29.7% (11 of 37) | 40.5% (124 of 306) | 8.1% |
| read prompt | 30 | 26.7% (8 of 30) | 40.6% (127 of 313) | 5.9% |
| monster detection ("You sense the presence of monsters") | 4 | 25.0% (1 of 4) | 39.5% (134 of 339) | 0.7% |
| object detection ("You detect the presence of objects") | 2 | 0.0% (0 of 2) | 39.6% (135 of 341) | 0.0% |

monkey: 130 incidents, 74 recoveries; recoveries by kill method {'melee': 56, 'other': 8, 'ranged': 10}; recoveries with none of the listed techniques (plain melee) 60.

| technique | incidents using it | recovered when used | recovered when not used | share of all recoveries that used it |
|---|---|---|---|---|
| threw or fired something that hit or missed her | 8 | 62.5% (5 of 8) | 56.6% (69 of 122) | 6.8% |
| ray or bolt hit or missed her | 12 | 50.0% (6 of 12) | 57.6% (68 of 118) | 8.1% |
| dug | 2 | 50.0% (1 of 2) | 57.0% (73 of 128) | 1.4% |
| left the level within 100 turns | 40 | 47.5% (19 of 40) | 61.1% (55 of 90) | 25.7% |
| a pet or other monster attacked her ("The kitten bites the nymph") | 17 | 47.1% (8 of 17) | 58.4% (66 of 113) | 10.8% |
| opened the spell menu | 15 | 40.0% (6 of 15) | 59.1% (68 of 115) | 8.1% |
| zap prompt | 14 | 14.3% (2 of 14) | 62.1% (72 of 116) | 2.7% |
| put on a blindfold or towel | 1 | 0.0% (0 of 1) | 57.4% (74 of 129) | 0.0% |
| blind at any point (Blind status, not blind when she stole) | 5 | 0.0% (0 of 5) | 59.2% (74 of 125) | 0.0% |
| monster detection ("You sense the presence of monsters") | 0 | None% (0 of 0) | 56.9% (74 of 130) | 0.0% |
| object detection ("You detect the presence of objects") | 0 | None% (0 of 0) | 56.9% (74 of 130) | 0.0% |
| read prompt | 8 | 0.0% (0 of 8) | 60.7% (74 of 122) | 0.0% |
| engraved Elbereth | 5 | 0.0% (0 of 5) | 59.2% (74 of 125) | 0.0% |

both: 473 incidents, 209 recoveries; recoveries by kill method {'melee': 145, 'ranged': 40, 'other': 24}; recoveries with none of the listed techniques (plain melee) 121.

| technique | incidents using it | recovered when used | recovered when not used | share of all recoveries that used it |
|---|---|---|---|---|
| ray or bolt hit or missed her | 43 | 65.1% (28 of 43) | 42.1% (181 of 430) | 13.4% |
| threw or fired something that hit or missed her | 32 | 56.2% (18 of 32) | 43.3% (191 of 441) | 8.6% |
| dug | 16 | 56.2% (9 of 16) | 43.8% (200 of 457) | 4.3% |
| a pet or other monster attacked her ("The kitten bites the nymph") | 56 | 55.4% (31 of 56) | 42.7% (178 of 417) | 14.8% |
| put on a blindfold or towel | 60 | 50.0% (30 of 60) | 43.3% (179 of 413) | 14.4% |
| left the level within 100 turns | 138 | 35.5% (49 of 138) | 47.8% (160 of 335) | 23.4% |
| blind at any point (Blind status, not blind when she stole) | 94 | 34.0% (32 of 94) | 46.7% (177 of 379) | 15.3% |
| opened the spell menu | 62 | 33.9% (21 of 62) | 45.7% (188 of 411) | 10.0% |
| zap prompt | 89 | 32.6% (29 of 89) | 46.9% (180 of 384) | 13.9% |
| engraved Elbereth | 42 | 26.2% (11 of 42) | 45.9% (198 of 431) | 5.3% |
| monster detection ("You sense the presence of monsters") | 4 | 25.0% (1 of 4) | 44.3% (208 of 469) | 0.5% |
| read prompt | 38 | 21.1% (8 of 38) | 46.2% (201 of 435) | 3.8% |
| object detection ("You detect the presence of objects") | 2 | 0.0% (0 of 2) | 44.4% (209 of 471) | 0.0% |

## 4. Prevention

Nymph encounters = runs of nymph lines on a level with no more than 100 turns between lines (statues, corpses, shop stock left out).

| outcome of the encounter | strong | ordinary | verdict |
|---|---|---|---|
| any theft | 10.7% (8.7 to 13.4); 98 of 914 | 28.7% (23.5 to 33.9); 83 of 289 | strong lower |
| theft, then she died | 5.7% (4.2 to 7.5); 52 of 914 | 9.7% (6.8 to 12.7); 28 of 289 | NOT DIFFERENT |
| theft, no kill seen | 4.2% (3.2 to 5.4); 38 of 914 | 18.7% (13.4 to 24.5); 54 of 289 | strong lower |
| hero killed her, no theft first | 63.9% (59.9 to 67.4); 584 of 914 | 37.7% (31.4 to 44.2); 109 of 289 | strong higher |
| pet or other killed her, no theft | 5.9% (4.0 to 8.1); 54 of 914 | 5.5% (2.8 to 8.8); 16 of 289 | NOT DIFFERENT |
| no theft, no kill (avoided or left) | 19.5% (16.4 to 22.7); 178 of 914 | 28.0% (23.4 to 32.9); 81 of 289 | strong lower |
| of hero kills before any theft: a missile or ray line first | 40.2% (32.5 to 45.5); 235 of 584 | 58.7% (49.0 to 69.0); 64 of 109 | strong lower |
| of hero kills before any theft: no "wakes up" line | 71.1% (68.0 to 74.7); 415 of 584 | 66.1% (56.3 to 75.4); 72 of 109 | NOT DIFFERENT |
| of hero kills before any theft: two lines or fewer in the encounter | 32.4% (28.6 to 37.1); 189 of 584 | 30.3% (22.4 to 38.5); 33 of 109 | NOT DIFFERENT |

Encounters: {'strong': (914, {'no_theft_no_kill': 178, 'killed_then_theft': 8, 'theft_not_killed': 38, 'killed_no_theft_hero': 584, 'theft_then_killed': 52, 'killed_no_theft_other': 54}), 'ordinary': (289, {'killed_no_theft_other': 16, 'killed_no_theft_hero': 109, 'theft_then_killed': 28, 'theft_not_killed': 54, 'no_theft_no_kill': 81, 'killed_then_theft': 1})}.

Leprechaun hits and the purse line: strong: 450 hits in 105 games, 192 followed by the purse line, 258 with none (no loose gold to take): 57.3% (48.3 to 64.5); 258 of 450; ordinary: 221 hits in 77 games, 104 followed by the purse line, 117 with none (no loose gold to take): 52.9% (41.3 to 62.6); 117 of 221

First theft (median, quartiles): 

| thief | cohort | games | Dlvl | XL | turn |
|---|---|---|---|---|---|
| any | strong | 142 | 6.0 [5, 7] | 7.0 [5, 10] | 4540.0 [2464, 13639] |
| any | ordinary | 126 | 5.0 [4, 6] | 6.0 [5, 7] | 4220.0 [2688, 5577] |
| nymph | strong | 86 | 6.0 [5, 8] | 8.0 [6, 10] | 6760.5 [3872, 12025] |
| nymph | ordinary | 74 | 6.0 [4, 7] | 7.0 [5, 8] | 4976.5 [3270, 6062] |
| monkey | strong | 51 | 6 [5, 7] | 6 [5, 8] | 4179 [2155, 8241] |
| monkey | ordinary | 39 | 5 [4, 6] | 6 [4, 7] | 3896 [2400, 5162] |
| leprechaun | strong | 83 | 6 [5, 9] | 8 [5, 11] | 6624 [3555, 15827] |
| leprechaun | ordinary | 64 | 5.0 [4, 6] | 6.0 [5, 7] | 5051.5 [3193, 6555] |

## 5. Does recovering matter? Final inventory of ascenders

Ascender games with a final inventory: 231; stolen armor, weapons, tools, rings, amulets, wands and spellbooks with a specific name: 132. Generic names (an unidentified "wand", "ring") cannot be matched and are left out; items can also be sold, used up or replaced, so this is a rough guide.

- recovered after the thief died: 74 items, 17 of them in the final inventory
- not recovered: 58 items, 12 of them in the final inventory (found again, bought or the same name)
- valuable by name, recovered: 7 of 19 in the final inventory; not recovered: 7 of 16
- by category: {'amulet': {'items': 4, 'recovered': 4, 'in_final_recovered': 0, 'in_final_not_recovered': 0}, 'armor': {'items': 51, 'recovered': 26, 'in_final_recovered': 5, 'in_final_not_recovered': 4}, 'ring': {'items': 6, 'recovered': 4, 'in_final_recovered': 0, 'in_final_not_recovered': 0}, 'tool': {'items': 32, 'recovered': 23, 'in_final_recovered': 7, 'in_final_not_recovered': 1}, 'wand': {'items': 19, 'recovered': 10, 'in_final_recovered': 4, 'in_final_not_recovered': 3}, 'weapon': {'items': 20, 'recovered': 7, 'in_final_recovered': 1, 'in_final_not_recovered': 4}}
- stolen, not recovered, yet in the final inventory (same name): ['a wand of digging', 'an uncursed elven dagger', 'an uncursed +1 pair of speed boots', 'a wand of teleportation (0:3)', 'an uncursed +0 pair of speed boots', 'an uncursed wand of digging named -1', 'an uncursed unicorn horn', 'a +0 cloak of protection', 'a +6 dagger named mh', 'a +6 dagger named oh', 'a blessed rustproof +6 dagger named mh', 'a blessed +6 elven leather helm']
- valuable stolen and never seen again: ['an uncursed burnt +2 cloak of displacement', 'a +0 shield of reflection', 'a blessed +2 ring of protection', 'a blessed +2 shield of reflection', 'a wand of digging named 1', 'an uncursed +0 cloak of displacement', 'a wand of lightning', 'a +0 cloak of displacement', 'a +0 cloak of displacement']

## 6. Combinations after a nymph or monkey theft

Technique cells use what is seen before she died (or in the 300 turns if she lived): blind = Blind status or blindfold put on after the theft; ranged = a thrown or fired item or a ray hit or missed her; pet = a pet or other monster attacked her. Safely = no further theft (a later nymph or monkey incident, same or another thief, not the same incident repeated) before she dies, you leave the level, or 300 turns pass. Cells with fewer than 20 chases cannot be read. A technique needs time and a thief in sight, and a ranged hit is itself a step toward her death, so a high death share in the ranged and pet cells is partly built in. HP lost is the drop from the theft-line HP to the lowest HP in the window. A quick kill leaves no time for a technique, so the first table keeps only chases where the hero did not attack her within 3 turns.

### not hit in melee within 3 turns: pooled

| technique cell | chases | recovered | she died | any further theft | further thefts per chase | median HP lost (share of max) |
|---|---|---|---|---|---|---|
| none | 227 | 38.3% (30.1 to 46.3); 87 of 227 | 47.1% (38.6 to 55.9); 107 of 227 | 19.4% (12.0 to 26.2); 44 of 227 | 0.4 | 0.152 |
| blind | 66 | 24.2% (16.7 to 31.5); 16 of 66 | 31.8% (23.9 to 40.7); 21 of 66 | 16.7% (10.3 to 22.2); 11 of 66 | 0.27 | 0.21 |
| ranged | 26 | 57.7% (40.9 to 78.3); 15 of 26 | 88.5% (80.0 to 96.4); 23 of 26 | 15.4% (4.0 to 27.3); 4 of 26 | 0.38 | 0.1005 |
| pet | 35 | 60.0% (47.4 to 71.9); 21 of 35 | 85.7% (74.2 to 96.3); 30 of 35 | 28.6% (16.7 to 40.0); 10 of 35 | 0.4 | 0.143 |
| blind + ranged | 19 (too few) | 68.4% (50.0 to 83.3); 13 of 19 | 84.2% (70.0 to 95.5); 16 of 19 | 15.8% (4.5 to 33.3); 3 of 19 | 0.21 | 0.096 |
| pet + ranged | 0 (too few) | n/a (0) | n/a (0) | n/a (0) | None | None |
| blind + pet | 6 (too few) | 16.7% (0.0 to 42.9); 1 of 6 | 33.3% (0.0 to 80.0); 2 of 6 | 33.3% (0.0 to 60.0); 2 of 6 | 0.5 | 0.1745 |
| blind + ranged + pet | 1 (too few) | 100.0% (100.0 to 100.0); 1 of 1 | 100.0% (100.0 to 100.0); 1 of 1 | 100.0% (100.0 to 100.0); 1 of 1 | 1.0 | 0.298 |
| any single technique | 127 | 40.9% (33.6 to 48.8); 52 of 127 | 58.3% (50.4 to 65.9); 74 of 127 | 19.7% (14.4 to 25.0); 25 of 127 | 0.33 | 0.153 |
| any two or three | 29 | 62.1% (48.0 to 75.0); 18 of 29 | 75.9% (60.9 to 88.5); 22 of 29 | 20.7% (11.5 to 30.8); 6 of 29 | 0.28 | 0.109 |
| all incidents | 383 | 41.0% (35.0 to 46.8); 157 of 383 | 53.0% (46.5 to 59.8); 203 of 383 | 19.6% (15.0 to 24.1); 75 of 383 | 0.37 | 0.152 |

### not hit in melee within 3 turns: strong

| technique cell | chases | recovered | she died | any further theft | further thefts per chase | median HP lost (share of max) |
|---|---|---|---|---|---|---|
| none | 120 | 52.5% (42.7 to 61.0); 63 of 120 | 64.2% (53.5 to 73.6); 77 of 120 | 11.7% (6.6 to 16.3); 14 of 120 | 0.18 | 0.125 |
| blind | 39 | 28.2% (18.8 to 38.1); 11 of 39 | 38.5% (27.5 to 52.9); 15 of 39 | 17.9% (9.1 to 25.0); 7 of 39 | 0.33 | 0.128 |
| ranged | 16 (too few) | 62.5% (39.3 to 91.7); 10 of 16 | 93.8% (87.5 to 100.0); 15 of 16 | 6.2% (0.0 to 15.4); 1 of 16 | 0.31 | 0.0905 |
| pet | 13 (too few) | 61.5% (41.7 to 83.3); 8 of 13 | 76.9% (60.0 to 100.0); 10 of 13 | 30.8% (16.7 to 44.4); 4 of 13 | 0.31 | 0.083 |
| blind + ranged | 15 (too few) | 73.3% (53.8 to 88.2); 11 of 15 | 86.7% (72.7 to 100.0); 13 of 15 | 13.3% (0.0 to 33.3); 2 of 15 | 0.2 | 0.085 |
| pet + ranged | 0 (too few) | n/a (0) | n/a (0) | n/a (0) | None | None |
| blind + pet | 2 (too few) | 0.0% (0.0 to 0.0); 0 of 2 | 50.0% (0.0 to 100.0); 1 of 2 | 50.0% (0.0 to 100.0); 1 of 2 | 1.0 | 0.20299999999999999 |
| blind + ranged + pet | 1 (too few) | 100.0% (100.0 to 100.0); 1 of 1 | 100.0% (100.0 to 100.0); 1 of 1 | 100.0% (100.0 to 100.0); 1 of 1 | 1.0 | 0.298 |
| any single technique | 68 | 42.6% (33.9 to 53.7); 29 of 68 | 58.8% (50.0 to 68.4); 40 of 68 | 17.6% (9.7 to 23.7); 12 of 68 | 0.32 | 0.106 |
| any two or three | 21 | 71.4% (59.1 to 85.7); 15 of 21 | 85.7% (75.0 to 94.7); 18 of 21 | 19.0% (10.0 to 30.0); 4 of 21 | 0.29 | 0.096 |
| all incidents | 209 | 51.2% (44.1 to 57.7); 107 of 209 | 64.6% (57.5 to 71.0); 135 of 209 | 14.4% (10.8 to 17.4); 30 of 209 | 0.24 | 0.109 |

### not hit in melee within 3 turns: ordinary

| technique cell | chases | recovered | she died | any further theft | further thefts per chase | median HP lost (share of max) |
|---|---|---|---|---|---|---|
| none | 107 | 22.4% (14.6 to 32.4); 24 of 107 | 28.0% (19.0 to 38.6); 30 of 107 | 28.0% (14.6 to 39.3); 30 of 107 | 0.64 | 0.226 |
| blind | 27 | 18.5% (7.4 to 30.4); 5 of 27 | 22.2% (10.7 to 35.7); 6 of 27 | 14.8% (4.5 to 23.3); 4 of 27 | 0.19 | 0.4 |
| ranged | 10 (too few) | 50.0% (22.2 to 75.0); 5 of 10 | 80.0% (55.6 to 100.0); 8 of 10 | 30.0% (10.0 to 50.0); 3 of 10 | 0.5 | 0.1885 |
| pet | 22 | 59.1% (42.1 to 73.9); 13 of 22 | 90.9% (76.9 to 100.0); 20 of 22 | 27.3% (9.1 to 42.9); 6 of 22 | 0.45 | 0.395 |
| blind + ranged | 4 (too few) | 50.0% (25.0 to 75.0); 2 of 4 | 75.0% (33.3 to 100.0); 3 of 4 | 25.0% (0.0 to 40.0); 1 of 4 | 0.25 | 0.47250000000000003 |
| pet + ranged | 0 (too few) | n/a (0) | n/a (0) | n/a (0) | None | None |
| blind + pet | 4 (too few) | 25.0% (0.0 to 66.7); 1 of 4 | 25.0% (0.0 to 66.7); 1 of 4 | 25.0% (0.0 to 40.0); 1 of 4 | 0.25 | 0.125 |
| blind + ranged + pet | 0 (too few) | n/a (0) | n/a (0) | n/a (0) | None | None |
| any single technique | 59 | 39.0% (26.3 to 49.2); 23 of 59 | 57.6% (43.4 to 69.8); 34 of 59 | 22.0% (12.7 to 30.9); 13 of 59 | 0.34 | 0.39 |
| any two or three | 8 (too few) | 37.5% (12.5 to 71.4); 3 of 8 | 50.0% (12.5 to 85.7); 4 of 8 | 25.0% (0.0 to 40.0); 2 of 8 | 0.25 | 0.27 |
| all incidents | 174 | 28.7% (21.3 to 37.0); 50 of 174 | 39.1% (30.4 to 49.7); 68 of 174 | 25.9% (17.1 to 34.6); 45 of 174 | 0.52 | 0.2425 |

### all incidents: pooled

| technique cell | chases | recovered | she died | any further theft | further thefts per chase | median HP lost (share of max) |
|---|---|---|---|---|---|---|
| none | 281 | 43.4% (35.7 to 51.1); 122 of 281 | 54.4% (45.9 to 63.0); 153 of 281 | 17.1% (10.6 to 24.4); 48 of 281 | 0.35 | 0.152 |
| blind | 68 | 23.5% (16.7 to 31.0); 16 of 68 | 30.9% (23.8 to 40.0); 21 of 68 | 16.2% (9.7 to 21.5); 11 of 68 | 0.26 | 0.2475 |
| ranged | 47 | 57.4% (44.9 to 72.7); 27 of 47 | 93.6% (87.8 to 98.0); 44 of 47 | 10.6% (4.2 to 19.0); 5 of 47 | 0.23 | 0.134 |
| pet | 44 | 56.8% (46.7 to 67.6); 25 of 44 | 86.4% (77.1 to 95.2); 38 of 44 | 25.0% (15.6 to 34.0); 11 of 44 | 0.34 | 0.1375 |
| blind + ranged | 21 | 61.9% (40.0 to 82.6); 13 of 21 | 76.2% (55.0 to 95.5); 16 of 21 | 19.0% (4.5 to 36.0); 4 of 21 | 0.24 | 0.085 |
| pet + ranged | 0 (too few) | n/a (0) | n/a (0) | n/a (0) | None | None |
| blind + pet | 6 (too few) | 16.7% (0.0 to 42.9); 1 of 6 | 33.3% (0.0 to 80.0); 2 of 6 | 33.3% (0.0 to 60.0); 2 of 6 | 0.5 | 0.1745 |
| blind + ranged + pet | 2 (too few) | 100.0% (100.0 to 100.0); 2 of 2 | 100.0% (100.0 to 100.0); 2 of 2 | 50.0% (0.0 to 100.0); 1 of 2 | 0.5 | 0.159 |
| any single technique | 159 | 42.8% (36.4 to 49.7); 68 of 159 | 64.8% (58.0 to 71.6); 103 of 159 | 17.0% (12.2 to 21.5); 27 of 159 | 0.28 | 0.153 |
| any two or three | 33 | 57.6% (42.4 to 72.2); 19 of 33 | 72.7% (55.6 to 87.5); 24 of 33 | 21.2% (10.7 to 31.0); 7 of 33 | 0.27 | 0.096 |
| all incidents | 473 | 44.2% (38.3 to 49.5); 209 of 473 | 59.2% (52.5 to 65.4); 280 of 473 | 17.3% (13.2 to 22.1); 82 of 473 | 0.32 | 0.152 |

### all incidents: strong

| technique cell | chases | recovered | she died | any further theft | further thefts per chase | median HP lost (share of max) |
|---|---|---|---|---|---|---|
| none | 157 | 58.0% (48.9 to 64.6); 91 of 157 | 71.3% (62.6 to 78.9); 112 of 157 | 9.6% (5.9 to 13.5); 15 of 157 | 0.15 | 0.138 |
| blind | 41 | 26.8% (18.0 to 36.6); 11 of 41 | 36.6% (26.0 to 50.0); 15 of 41 | 17.1% (8.8 to 23.9); 7 of 41 | 0.32 | 0.131 |
| ranged | 25 | 52.0% (34.5 to 77.8); 13 of 25 | 96.0% (91.2 to 100.0); 24 of 25 | 4.0% (0.0 to 13.0); 1 of 25 | 0.2 | 0.083 |
| pet | 18 (too few) | 61.1% (42.9 to 78.6); 11 of 18 | 83.3% (66.7 to 100.0); 15 of 18 | 22.2% (11.1 to 33.3); 4 of 18 | 0.22 | 0.0995 |
| blind + ranged | 17 (too few) | 64.7% (36.8 to 87.5); 11 of 17 | 76.5% (50.0 to 100.0); 13 of 17 | 17.6% (0.0 to 36.8); 3 of 17 | 0.24 | 0.085 |
| pet + ranged | 0 (too few) | n/a (0) | n/a (0) | n/a (0) | None | None |
| blind + pet | 2 (too few) | 0.0% (0.0 to 0.0); 0 of 2 | 50.0% (0.0 to 100.0); 1 of 2 | 50.0% (0.0 to 100.0); 1 of 2 | 1.0 | 0.20299999999999999 |
| blind + ranged + pet | 1 (too few) | 100.0% (100.0 to 100.0); 1 of 1 | 100.0% (100.0 to 100.0); 1 of 1 | 100.0% (100.0 to 100.0); 1 of 1 | 1.0 | 0.298 |
| any single technique | 84 | 41.7% (33.3 to 51.6); 35 of 84 | 64.3% (55.9 to 74.1); 54 of 84 | 14.3% (7.7 to 19.7); 12 of 84 | 0.26 | 0.109 |
| any two or three | 23 | 65.2% (47.8 to 83.3); 15 of 23 | 78.3% (58.3 to 94.7); 18 of 23 | 21.7% (10.5 to 33.3); 5 of 23 | 0.3 | 0.085 |
| all incidents | 264 | 53.4% (47.1 to 59.2); 141 of 264 | 69.7% (63.3 to 75.4); 184 of 264 | 12.1% (9.0 to 15.0); 32 of 264 | 0.2 | 0.125 |

### all incidents: ordinary

| technique cell | chases | recovered | she died | any further theft | further thefts per chase | median HP lost (share of max) |
|---|---|---|---|---|---|---|
| none | 124 | 25.0% (17.6 to 34.7); 31 of 124 | 33.1% (24.5 to 44.7); 41 of 124 | 26.6% (12.7 to 39.0); 33 of 124 | 0.61 | 0.222 |
| blind | 27 | 18.5% (7.4 to 30.4); 5 of 27 | 22.2% (10.7 to 35.7); 6 of 27 | 14.8% (4.5 to 23.3); 4 of 27 | 0.19 | 0.4 |
| ranged | 22 | 63.6% (48.5 to 78.9); 14 of 22 | 90.9% (77.8 to 100.0); 20 of 22 | 18.2% (5.9 to 33.3); 4 of 22 | 0.27 | 0.30200000000000005 |
| pet | 26 | 53.8% (40.0 to 66.7); 14 of 26 | 88.5% (77.3 to 97.1); 23 of 26 | 26.9% (13.0 to 40.0); 7 of 26 | 0.42 | 0.395 |
| blind + ranged | 4 (too few) | 50.0% (25.0 to 75.0); 2 of 4 | 75.0% (33.3 to 100.0); 3 of 4 | 25.0% (0.0 to 40.0); 1 of 4 | 0.25 | 0.47250000000000003 |
| pet + ranged | 0 (too few) | n/a (0) | n/a (0) | n/a (0) | None | None |
| blind + pet | 4 (too few) | 25.0% (0.0 to 66.7); 1 of 4 | 25.0% (0.0 to 66.7); 1 of 4 | 25.0% (0.0 to 40.0); 1 of 4 | 0.25 | 0.125 |
| blind + ranged + pet | 1 (too few) | 100.0% (100.0 to 100.0); 1 of 1 | 100.0% (100.0 to 100.0); 1 of 1 | 0.0% (0.0 to 0.0); 0 of 1 | 0.0 | 0.02 |
| any single technique | 75 | 44.0% (35.4 to 52.8); 33 of 75 | 65.3% (54.2 to 76.1); 49 of 75 | 20.0% (12.5 to 27.9); 15 of 75 | 0.29 | 0.39 |
| any two or three | 10 (too few) | 40.0% (18.2 to 66.7); 4 of 10 | 60.0% (30.0 to 90.0); 6 of 10 | 20.0% (0.0 to 33.3); 2 of 10 | 0.2 | 0.27 |
| all incidents | 209 | 32.5% (25.1 to 40.7); 68 of 209 | 45.9% (36.9 to 55.6); 96 of 209 | 23.9% (15.9 to 31.9); 50 of 209 | 0.48 | 0.246 |

## 7. Leprechaun gold by amount stolen

Amount = status-line gold before the first purse line minus the lowest value within 3 turns of the last purse line of the incident. Pursued = an attack or ranged hit on her within 20 turns. Gold back = the rise in status-line gold within 50 turns after she died, capped at the amount stolen.

| cohort | band | thefts | pursued | she died | gold picked up again | share of gold in the band recovered |
|---|---|---|---|---|---|---|
| strong | under 100 | 41 | 24.4% (14.3 to 35.9); 10 of 41 | 51.2% (38.5 to 63.2); 21 of 41 | 34.1% (21.9 to 47.1); 14 of 41 | 36.0% (633 of 1759 gold) |
| strong | 100 to 499 | 56 | 25.0% (15.5 to 37.5); 14 of 56 | 60.7% (47.1 to 74.3); 34 of 56 | 50.0% (38.1 to 63.3); 28 of 56 | 38.8% (5206 of 13406 gold) |
| strong | 500 to 1,999 | 30 | 20.0% (10.0 to 30.8); 6 of 30 | 60.0% (42.3 to 75.0); 18 of 30 | 46.7% (31.8 to 58.7); 14 of 30 | 38.2% (11556 of 30282 gold) |
| strong | 2,000 and up | 11 | 9.1% (0.0 to 27.3); 1 of 11 | 72.7% (44.4 to 91.7); 8 of 11 | 36.4% (9.1 to 63.6); 4 of 11 | 22.2% (14886 of 66983 gold) |
| strong | all readable | 138 of 185 | | | | 28.7% (32281 of 112430 gold); median stolen 233.0 |
| ordinary | under 100 | 33 | 3.0% (0.0 to 9.4); 1 of 33 | 24.2% (11.1 to 38.5); 8 of 33 | 24.2% (11.1 to 38.5); 8 of 33 | 20.0% (304 of 1518 gold) |
| ordinary | 100 to 499 | 39 | 30.8% (16.7 to 45.8); 12 of 39 | 56.4% (37.5 to 71.7); 22 of 39 | 43.6% (27.8 to 57.1); 17 of 39 | 34.5% (3128 of 9054 gold) |
| ordinary | 500 to 1,999 | 7 | 14.3% (0.0 to 42.9); 1 of 7 | 71.4% (42.9 to 100.0); 5 of 7 | 28.6% (0.0 to 57.1); 2 of 7 | 23.3% (1686 of 7232 gold) |
| ordinary | 2,000 and up | 3 | 0.0% (0.0 to 0.0); 0 of 3 | 33.3% (0.0 to 66.7); 1 of 3 | 0.0% (0.0 to 0.0); 0 of 3 | 0.3% (25 of 8015 gold) |
| ordinary | all readable | 82 of 109 | | | | 19.9% (5143 of 25819 gold); median stolen 138.5 |

## 8. How strong players kill nymphs

Source: nymph lines with the two sentences before them, grouped into encounters (100 turns between lines, one level). Attack types come from the message form: "You hit/smite/slash the nymph" is melee (bare-handed when the last wield line says bare, gloved or empty hands, else a weapon or unknown, since the weapon is named only when the inventory or a wield line was shown); "You kick"; "The dagger hits the nymph" after "You throw/shoot" is thrown or fired (a monster's missile reads "X throws a dart at"); "The spell hits", "The wand hits" and "The sleep ray hits" are spell, wand and ray; "The kitten bites the nymph" is a pet or other monster. Artifact lines ("Lightning strikes", "The fiery blade burns") are counted as an artifact weapon, not as an extra hit. Hits are hit lines plus the killing blow of a melee kill (a ranged kill already shows its hit line); misses are counted separately. The weapon at a melee kill is the last wield line in the recording before the kill, so it can be stale or missing (unknown); it shows what was wielded, mostly a pick-axe, bare hands or a dagger, not a full weapon census. Two-weapon fighting and applying a polearm show no distinct line and are not separated.

C rules (5.0): a melee blow at a sleeping monster gets +2 to hit (find_roll_to_hit); a thrown object at a sleeping target gets +2 as well (dothrow.c). After a melee hit that does not kill, wakeup() clears the sleep and prints "wakes up!" (hmon_hitmon), so a nymph killed by the first hit never shows the line; a missed melee swing also wakes her, a missed throw only 1 time in 3. A kill in her sleep therefore needs a first strike that kills. A nymph has level 3 and about 3d8 hit points (13.5 on average); a long sword does d8 (d12 against large) plus bonuses, a dagger d4, so 1 to 3 hits.

### strong (1018 nymph encounters)

| group | encounters | attack lines by kind (share) | how she died | hits: median [q1-q3] | 1 / 2 / 3 / 4+ hits | one hit or one volley | chases with a miss (misses) | artifact line seen |
|---|---|---|---|---|---|---|---|---|
| asleep: killed by the hero, no wake or theft line first | 332 | melee with a weapon (or unknown) 39.4%, thrown 33.3%, bare-handed melee 21.8%, ray 1.9%, spell 1.7%, pet or other monster 1.5%, wand 0.4% | {'melee': 271, 'thrown': 51, 'spell': 7, 'wand': 1, None: 1, 'pet or other monster': 1} | 1.0 [1-2] | 212 / 81 / 28 / 10 | 74.4% | 21 (24) | 40 |
| woke: killed by the hero after a wake line, no theft first | 242 | thrown 44.6%, melee with a weapon (or unknown) 27.0%, bare-handed melee 16.1%, pet or other monster 7.0%, ray 4.6%, spell 0.7% | {'melee': 163, 'thrown': 69, 'ray': 6, 'pet or other monster': 2, 'spell': 2} | 2.0 [2-3] | 54 / 111 / 48 / 29 | 36.8% | 16 (24) | 35 |
| killed by the hero after she stole | 66 | melee with a weapon (or unknown) 39.0%, bare-handed melee 28.8%, thrown 18.6%, pet or other monster 6.8%, ray 6.8% | {None: 61, 'melee': 4, 'thrown': 1} | 1.0 [0-1] | 24 / 7 / 3 / 1 | 84.8% | 7 (8) | 3 |
| all nymph kills by the hero | 640 | thrown 38.2%, melee with a weapon (or unknown) 33.2%, bare-handed melee 19.3%, pet or other monster 4.5%, ray 3.5%, spell 1.1%, wand 0.2% | {'melee': 438, 'thrown': 121, None: 62, 'spell': 9, 'ray': 6, 'pet or other monster': 3, 'wand': 1} | 1.0 [1-2] | 290 / 199 / 79 / 40 | 61.2% | 44 (56) | 78 |

- asleep: killed by the hero, no wake or theft line first: melee kills hits {'n': 271, 'median': 1, 'one': 196, 'two': 55, 'three': 16, 'four_plus': 4}; ranged and other kills hits {'n': 60, 'median': 2.0, 'one': 16, 'two': 26, 'three': 12, 'four_plus': 6}; weapon at the melee kill {'bare hands': 96, 'unknown': 60, 'pick-axe': 55, 'cockatrice corpse': 8, 'yumi': 6, 'food ration': 5, 'lamp': 4, 'bag of holding': 3, 'dagger': 3, 'wand of slow monster': 2, 'longbow of diana': 2, 'magic lamp': 2, 'iron shoe': 2, 'magic lamp named magic': 2}
- woke: killed by the hero after a wake line, no theft first: melee kills hits {'n': 163, 'median': 2, 'one': 49, 'two': 68, 'three': 30, 'four_plus': 16}; ranged and other kills hits {'n': 79, 'median': 2, 'one': 5, 'two': 43, 'three': 18, 'four_plus': 13}; weapon at the melee kill {'bare hands': 64, 'pick-axe': 42, 'unknown': 23, 'lamp': 3, 'dagger': 3, 'food ration': 3, 'orcish bow': 2, 'magic lamp': 2, 'wand of slow monster': 1, 'merging: b - 32 shuriken': 1, 'tin opener': 1, 'brass lantern': 1, 'bag of holding': 1, 'potion of healing': 1}

Hits the hero had delivered when the encounter ended, by outcome (theft first = the nymph stole before dying; 0 hits = she stole before the hero struck):

| hits so far | killed, no theft first | she stole first | share that ended in theft |
|---|---|---|---|
| 0 | 1 | 62 | 98.4% |
| 1 | 266 | 40 | 13.1% |
| 2 | 192 | 13 | 6.3% |
| 3 | 76 | 4 | 5.0% |
| 4+ | 39 | 2 | 4.9% |

### ordinary (289 nymph encounters)

| group | encounters | attack lines by kind (share) | how she died | hits: median [q1-q3] | 1 / 2 / 3 / 4+ hits | one hit or one volley | chases with a miss (misses) | artifact line seen |
|---|---|---|---|---|---|---|---|---|
| asleep: killed by the hero, no wake or theft line first | 49 | melee with a weapon (or unknown) 38.0%, thrown 33.7%, spell 9.8%, ray 7.6%, bare-handed melee 4.3%, pet or other monster 4.3%, wand 2.2% | {'melee': 33, 'spell': 7, 'thrown': 7, 'ray': 1, 'wand': 1} | 1 [1-2] | 31 / 12 / 2 / 4 | 61.2% | 6 (10) | 2 |
| woke: killed by the hero after a wake line, no theft first | 53 | thrown 51.5%, melee with a weapon (or unknown) 17.6%, bare-handed melee 9.7%, spell 7.3%, ray 6.1%, pet or other monster 4.8%, wand 3.0% | {'melee': 29, 'thrown': 16, 'spell': 5, 'wand': 2, 'ray': 1} | 2 [2-3] | 7 / 23 / 12 / 11 | 28.3% | 9 (20) | 3 |
| killed by the hero after she stole | 30 | melee with a weapon (or unknown) 33.3%, bare-handed melee 24.2%, thrown 21.2%, pet or other monster 9.1%, spell 6.1%, ray 6.1% | {None: 29, 'thrown': 1} | 0.5 [0-1] | 8 / 4 / 1 / 2 | 80.0% | 1 (1) | 0 |
| all nymph kills by the hero | 132 | thrown 42.4%, melee with a weapon (or unknown) 25.9%, bare-handed melee 9.7%, spell 7.9%, ray 6.6%, pet or other monster 5.2%, wand 2.4% | {'melee': 62, None: 29, 'thrown': 24, 'spell': 12, 'wand': 3, 'ray': 2} | 2.0 [1-2] | 46 / 39 / 15 / 17 | 52.3% | 16 (31) | 5 |

- asleep: killed by the hero, no wake or theft line first: melee kills hits {'n': 33, 'median': 1, 'one': 22, 'two': 7, 'three': 1, 'four_plus': 3}; ranged and other kills hits {'n': 16, 'median': 1.0, 'one': 9, 'two': 5, 'three': 1, 'four_plus': 1}; weapon at the melee kill {'unknown': 13, 'bare hands': 4, 'lamp': 4, 'pick-axe': 4, 'blue gem': 2, 'cockatrice corpse': 2, 'pick-axe named picky': 1, 'pick-axe named pickachu': 1, 'pick-axe named not ?': 1, 'arrow': 1}
- woke: killed by the hero after a wake line, no theft first: melee kills hits {'n': 29, 'median': 2, 'one': 6, 'two': 14, 'three': 5, 'four_plus': 4}; ranged and other kills hits {'n': 24, 'median': 3.0, 'one': 1, 'two': 9, 'three': 7, 'four_plus': 7}; weapon at the melee kill {'unknown': 9, 'bare hands': 9, 'pick-axe': 4, 'cockatrice corpse': 1, 'brass ring': 1, 'dwarvish mithril-coat': 1, 'dagger': 1, 'lamp': 1, 'lamp called magic': 1, 'sling': 1}

Hits the hero had delivered when the encounter ended, by outcome (theft first = the nymph stole before dying; 0 hits = she stole before the hero struck):

| hits so far | killed, no theft first | she stole first | share that ended in theft |
|---|---|---|---|
| 0 | 0 | 63 | 100.0% |
| 1 | 38 | 33 | 46.5% |
| 2 | 35 | 9 | 20.5% |
| 3 | 14 | 4 | 22.2% |
| 4+ | 15 | 2 | 11.8% |

## 9. Nymph kills by experience level and depth

Strata use the XL and Dlvl on the status line at the first attack (hit, miss, throw or the killing blow). Kills = hero killed her with no theft first. Melee only, ranged only and mixed refer to the attack lines before the kill (ranged = thrown, fired, spell, wand, ray). First attack melee or ranged = the type of the first attack on her; "stole" = she stole before dying. Encounters where she stole before the first blow are left out of the first-attack comparison (counted in the stole_before_first_attack field of the JSON). Strata with fewer than 20 kills are marked and cannot be read.

C rule: a monster of level L has L d8 hit points (makemon.c); a nymph is level 3 but adj_lev() lowers it by one when the level difficulty is under 3 (Dlvl 1 and 2: level 2, mean 9 hit points) and raises it by one per five levels of difficulty over 3 (Dlvl 8 to 12: level 4, mean 18) and by (XL - 3)/4 when your level is over 3. Chance that one hit does at least her hit points, by damage per hit (weapon die plus Strength and enchantment):

| nymph | d4+1 | d6+1 | d8 | d8+2 | d8+4 | 2d6+2 |
|---|---|---|---|---|---|---|
| monster level 2 (2d8 hp, mean 9.0) | 7.8% | 14.6% | 16.4% | 31.6% | 50.0% | 54.7% |
| monster level 3 (3d8 hp, mean 13.5) | 0.7% | 2.3% | 3.1% | 8.1% | 17.0% | 20.1% |
| monster level 4 (4d8 hp, mean 18.0) | 0.0% | 0.2% | 0.4% | 1.4% | 3.9% | 5.1% |

A sleeping monster needs no extra damage, only the +2 to hit, so at XL 1 to 3 with a d6 or d8 weapon and a Strength bonus of 0 to 2 a one-hit kill is a minority outcome: about 1 in 6 to 1 in 3 on Dlvl 1 and 2 where she is level 2, and about 1 in 30 to 1 in 12 on Dlvl 3 to 7 where she is level 3.

### strong, experience level

| stratum | attacked | kills before theft | asleep | woke | hits median [q1-q3] | one hit | 1/2/3/4+ hits (%) | one volley | attack mix | hits: melee only / ranged only / mixed (median, n) | stole, first attack melee | stole, first attack ranged | woke and 2+ ranged: killed / stole (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XL 1-4 | 12 | 8 (too few) | 25.0% | 75.0% | 2.0 [2-3] | 12.5% | 12.5/50.0/12.5/25.0 | 12.5% | thrown 46.4%, pet or other monster 28.6%, melee with a weapon (or unknown) 17.9%, bare-handed melee 3.6%, spell 3.6% | 3.5 (2) / 2.0 (4) / 2.0 (2) | 60.0% of 5 | 14.3% of 7 | 66.7% / 0.0% (3) |
| XL 5-8 | 181 | 133 | 39.8% | 60.2% | 2 [2-3] | 24.8% | 24.8/38.3/24.1/12.8 | 30.8% | thrown 50.7%, melee with a weapon (or unknown) 23.9%, bare-handed melee 12.5%, pet or other monster 7.4%, spell 2.8%, ray 2.6% | 1 (47) / 2 (43) / 3 (43) | 35.7% of 70 | 4.5% of 111 | 73.6% / 5.7% (53) |
| XL 9-13 | 241 | 208 | 56.2% | 43.8% | 2.0 [1-2] | 42.3% | 42.3/36.1/14.9/6.7 | 54.8% | thrown 40.6%, melee with a weapon (or unknown) 31.8%, bare-handed melee 19.5%, ray 3.9%, pet or other monster 3.2%, wand 0.5%, spell 0.5% | 1.0 (120) / 2 (55) / 2 (31) | 8.8% of 136 | 4.8% of 105 | 82.6% / 6.5% (46) |
| XL 14+ | 233 | 224 | 71.0% | 29.0% | 1.0 [1-2] | 64.3% | 64.3/27.7/5.4/2.7 | 79.9% | melee with a weapon (or unknown) 45.0%, bare-handed melee 26.0%, thrown 24.8%, ray 3.6%, pet or other monster 0.6% | 1 (175) / 2 (31) / 2.0 (18) | 3.3% of 181 | 0.0% of 52 | 88.2% / 0.0% (17) |

### ordinary, experience level

| stratum | attacked | kills before theft | asleep | woke | hits median [q1-q3] | one hit | 1/2/3/4+ hits (%) | one volley | attack mix | hits: melee only / ranged only / mixed (median, n) | stole, first attack melee | stole, first attack ranged | woke and 2+ ranged: killed / stole (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XL 1-4 | 5 | 3 (too few) | 100.0% | 0.0% | 1 [1-1] | 66.7% | 66.7/33.3/0.0/0.0 | 66.7% | pet or other monster 50.0%, melee with a weapon (or unknown) 33.3%, bare-handed melee 16.7% | 1 (3) / None (0) / None (0) | 33.3% of 3 | 0.0% of 2 | 0.0% / 0.0% (1) |
| XL 5-8 | 118 | 75 | 49.3% | 50.7% | 2 [1-3] | 36.0% | 36.0/32.0/16.0/16.0 | 40.0% | thrown 48.2%, melee with a weapon (or unknown) 21.1%, spell 10.6%, bare-handed melee 6.5%, ray 6.0%, pet or other monster 4.0%, wand 3.5% | 1 (23) / 2.0 (34) / 2.0 (18) | 49.1% of 53 | 15.4% of 65 | 80.0% / 16.0% (25) |
| XL 9-13 | 39 | 24 | 37.5% | 62.5% | 2.0 [1-2] | 37.5% | 37.5/41.7/8.3/12.5 | 54.2% | thrown 38.5%, melee with a weapon (or unknown) 38.5%, bare-handed melee 11.5%, ray 9.6%, pet or other monster 1.9% | 1 (15) / 2.0 (6) / 4 (3) | 34.6% of 26 | 15.4% of 13 | 87.5% / 12.5% (8) |
| XL 14+ | 0 | 0 (too few) | None% | None% | None [None-None] | None% | None/None/None/None | None% |  | None (0) / None (0) / None (0) | None% of 0 | None% of 0 | None% / None% (0) |

### strong, depth

| stratum | attacked | kills before theft | asleep | woke | hits median [q1-q3] | one hit | 1/2/3/4+ hits (%) | one volley | attack mix | hits: melee only / ranged only / mixed (median, n) | stole, first attack melee | stole, first attack ranged | woke and 2+ ranged: killed / stole (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dlvl 1-4 | 102 | 86 | 46.5% | 53.5% | 2.0 [1-3] | 39.5% | 39.5/31.4/18.6/10.5 | 51.2% | thrown 39.2%, melee with a weapon (or unknown) 36.1%, bare-handed melee 12.9%, pet or other monster 7.7%, ray 2.6%, spell 1.5% | 1.0 (50) / 2 (23) / 3 (13) | 16.7% of 60 | 7.1% of 42 | 88.9% / 3.7% (27) |
| Dlvl 5-9 | 278 | 217 | 53.0% | 47.0% | 2 [1-3] | 31.8% | 31.8/39.2/18.4/10.6 | 43.8% | thrown 48.9%, melee with a weapon (or unknown) 24.6%, bare-handed melee 17.6%, pet or other monster 4.0%, ray 2.8%, spell 2.0% | 1.0 (100) / 2.0 (66) / 3 (51) | 22.1% of 131 | 5.4% of 147 | 73.5% / 7.4% (68) |
| Dlvl 10+ | 268 | 253 | 64.4% | 35.6% | 1 [1-2] | 62.5% | 62.5/27.7/7.5/2.4 | 73.9% | melee with a weapon (or unknown) 41.9%, thrown 26.1%, bare-handed melee 23.5%, ray 4.3%, pet or other monster 3.6%, wand 0.5% | 1 (185) / 2.0 (38) / 2.0 (28) | 3.6% of 192 | 0.0% of 76 | 82.6% / 0.0% (23) |

### ordinary, depth

| stratum | attacked | kills before theft | asleep | woke | hits median [q1-q3] | one hit | 1/2/3/4+ hits (%) | one volley | attack mix | hits: melee only / ranged only / mixed (median, n) | stole, first attack melee | stole, first attack ranged | woke and 2+ ranged: killed / stole (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dlvl 1-4 | 42 | 26 | 53.8% | 46.2% | 2.0 [1-2] | 38.5% | 38.5/42.3/3.8/15.4 | 46.2% | thrown 31.1%, melee with a weapon (or unknown) 24.6%, spell 19.7%, ray 14.8%, bare-handed melee 4.9%, pet or other monster 4.9% | 1.0 (8) / 2 (11) / 2 (7) | 57.9% of 19 | 13.0% of 23 | 88.9% / 11.1% (9) |
| Dlvl 5-9 | 111 | 70 | 47.1% | 52.9% | 2.0 [1-3] | 38.6% | 38.6/27.1/18.6/15.7 | 42.9% | thrown 51.4%, melee with a weapon (or unknown) 24.9%, bare-handed melee 7.0%, pet or other monster 4.9%, spell 4.9%, ray 4.3%, wand 2.7% | 1 (29) / 3 (27) / 2.5 (14) | 42.1% of 57 | 14.8% of 54 | 75.0% / 16.7% (24) |
| Dlvl 10+ | 9 | 6 (too few) | 33.3% | 66.7% | 2.0 [2-2] | 16.7% | 16.7/83.3/0.0/0.0 | 50.0% | bare-handed melee 36.4%, melee with a weapon (or unknown) 27.3%, wand 18.2%, thrown 18.2% | 2.0 (4) / 2.0 (2) / None (0) | 16.7% of 6 | 33.3% of 3 | 100.0% / 0.0% (1) |

## What the data cannot answer

- Intent. A kill after a theft may be the hero chasing her, the nymph returning to steal again, or an unrelated fight; the messages do not say which. "Killed within 300 turns" credits any nymph of the same kind on the same level, not necessarily the thief.
- Telepathy. Telepathy shows monsters on the map, not as a message; only the blindfold line and the Blind status are visible, and the data cannot show that a blinded hero saw her. Intrinsic telepathy while blind from other causes counts the same.
- Teleporting, scroll of teleportation, magic mapping, crystal ball and similar leave no recognizable message on success, so they are not counted. Spells show only the spell menu, not the spell chosen.
- Whether a hero removed armor or wore no cloak before the nymph arrived (a take-off line before the first nymph line is not kept), and whether a leprechaun found no gold because it was in a container: a hit with no purse line only shows that no loose gold was taken.
- Recordings are partial (strong games are recorded for about 16% of their turns, ordinary about 46%), so every count is a lower bound, and a recovery that happened out of sight is missed. A pick-up line after her death is matched to the stolen item by name within 50 turns; a different object of the same name can match.
- The final inventory (ascender dumplogs) comes thousands of turns after the theft and items are sold, used, dropped or replaced, so a missing item is weak evidence either way.

## Verbatim steal lines

- nymph: The wood nymph stole a scroll labeled VERR YED HORRE. | She stole a +1 crossbow. | The wood nymph steals an uncursed +2 cloak of displacement! | The wood nymph stole a yellowish brown gem. | The wood nymph stole a steel ring. | The wood nymph stole a fortune cookie.
- monkey: The monkey stole a +2 iron skull cap. | The monkey stole a broad short sword. | The monkey stole a burnt runed dagger. | The monkey stole a partly used candle. | The monkey stole a +0 short sword. | The monkey stole a tiger eye ring named ok.
- leprechaun: Your purse feels lighter. | The leprechaun quickly snatches some gold from between your feet!
