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
| ring | 15 (4.7%) | 14 (5.1%) |
| potion | 15 (4.7%) | 20 (7.2%) |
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
| leprechaun | item (or gold) recovered, of all incidents | 28.1% (20.3 to 35.4); 52 of 185 | 26.6% (17.8 to 35.3); 29 of 109 | NOT DIFFERENT |
| leprechaun | item recovered, of incidents where she died | 55.3% (47.2 to 63.2); 52 of 94 | 69.0% (61.0 to 78.0); 29 of 42 | NOT DIFFERENT |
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
| put on a blindfold or towel | 17.8% (9.5 to 26.1); 33 of 185 | 11.0% (5.5 to 17.1); 12 of 109 | 24.2% (9.1 to 37.0); 8 of 33 | 28.9% (21.3 to 37.0); 44 of 152 | 15.4% (5.0 to 23.1); 8 of 52 |
| blind at any point (Blind status, not blind when she stole) | 22.2% (13.7 to 30.5); 41 of 185 | 18.3% (11.9 to 26.2); 20 of 109 | 17.1% (5.6 to 26.9); 7 of 41 | 31.2% (23.0 to 39.3); 45 of 144 | 13.5% (4.0 to 21.2); 7 of 52 |
| monster detection ("You sense the presence of monsters") | 1.1% (0.0 to 2.4); 2 of 185 | 0.9% (0.0 to 2.7); 1 of 109 | 0.0% (0.0 to 0.0); 0 of 2 | 28.4% (20.7 to 35.0); 52 of 183 | 0.0% (0.0 to 0.0); 0 of 52 |
| object detection ("You detect the presence of objects") | 0.5% (0.0 to 1.5); 1 of 185 | 0.0% (0.0 to 0.0); 0 of 109 | 0.0% (0.0 to 0.0); 0 of 1 | 28.3% (20.4 to 35.5); 52 of 184 | 0.0% (0.0 to 0.0); 0 of 52 |
| threw or fired something that hit or missed her | 4.9% (1.2 to 9.2); 9 of 185 | 6.4% (0.9 to 14.3); 7 of 109 | 66.7% (50.0 to 100.0); 6 of 9 | 26.1% (18.8 to 32.9); 46 of 176 | 11.5% (3.0 to 19.4); 6 of 52 |
| ray or bolt hit or missed her | 1.6% (0.4 to 3.2); 3 of 185 | 11.0% (5.2 to 18.2); 12 of 109 | 66.7% (33.3 to 100.0); 2 of 3 | 27.5% (20.1 to 33.8); 50 of 182 | 3.8% (0.0 to 7.5); 2 of 52 |
| a pet or other monster attacked her ("The kitten bites the nymph") | 8.1% (4.4 to 12.7); 15 of 185 | 10.1% (4.0 to 17.7); 11 of 109 | 26.7% (11.8 to 50.0); 4 of 15 | 28.2% (19.6 to 35.7); 48 of 170 | 7.7% (2.0 to 16.3); 4 of 52 |
| opened the spell menu | 9.7% (3.7 to 16.7); 18 of 185 | 22.9% (13.2 to 34.4); 25 of 109 | 0.0% (0.0 to 0.0); 0 of 18 | 31.1% (23.8 to 38.3); 52 of 167 | 0.0% (0.0 to 0.0); 0 of 52 |
| zap prompt | 18.4% (12.9 to 24.4); 34 of 185 | 8.3% (4.2 to 13.3); 9 of 109 | 17.6% (6.5 to 31.2); 6 of 34 | 30.5% (21.8 to 38.8); 46 of 151 | 11.5% (3.8 to 21.8); 6 of 52 |
| read prompt | 10.3% (6.2 to 14.6); 19 of 185 | 10.1% (4.9 to 16.4); 11 of 109 | 0.0% (0.0 to 0.0); 0 of 19 | 31.3% (22.8 to 39.0); 52 of 166 | 0.0% (0.0 to 0.0); 0 of 52 |
| engraved Elbereth | 3.2% (0.7 to 5.5); 6 of 185 | 5.5% (2.4 to 9.7); 6 of 109 | 0.0% (0.0 to 0.0); 0 of 6 | 29.1% (20.7 to 36.8); 52 of 179 | 0.0% (0.0 to 0.0); 0 of 52 |
| dug | 5.9% (2.5 to 10.8); 11 of 185 | 4.6% (1.7 to 8.0); 5 of 109 | 9.1% (0.0 to 27.3); 1 of 11 | 29.3% (21.2 to 37.0); 51 of 174 | 1.9% (0.0 to 5.9); 1 of 52 |
| left the level within 100 turns | 38.4% (32.2 to 46.6); 71 of 185 | 21.1% (13.7 to 29.4); 23 of 109 | 22.5% (12.8 to 34.2); 16 of 71 | 31.6% (22.9 to 40.4); 36 of 114 | 30.8% (19.3 to 44.4); 16 of 52 |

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
