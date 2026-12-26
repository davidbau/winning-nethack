# Pets and food, in the order they happen

Source: 1,892 recording pieces from 1,494 games (334 ascensions from 124 accounts, 460 near-ascenders from 213, 700 ordinary games from 244; the groups are those of `data/cmds-summary.md`). Everything is inferred from the screen text (messages and the status line); keystrokes are not recorded. Scripts: `tools/petsfood_{scan,analyze,spot}.py`; numbers in `data/petsfood-analysis.json`; dumplog counts in `data/petsfood-dumplog.json`; spot-check output in `data/petsfood-spotcheck.txt`.

"From start" means the game's first piece begins by turn 300 (ascenders 36 games, near-ascenders 210, ordinary 608): first times are exact there, subject to the game's other pieces being present. "Rate" is events per 1,000 observed turns, shown as the per-account median (pooled rate in brackets); intervals are account-resampled 90% intervals and one account can dominate a pooled rate, so read the median and the share of accounts. All counts are lower bounds. Stages are by turn: 0-2k, 2-5k, 5-15k, 15-30k, 30k+. Ascender cells before turn 15,000 hold only 11 to 16 accounts: direction only.

## Detectors and what was checked

Messages (strings verified in the 5.0 source: `dogmove.c` dog_eat, `mon.c` monkilled, `makemon.c` grow_up, `eat.c` newuhs/fprefx/rottenfood, `steed.c`):

| Detector | Pattern | Check |
|---|---|---|
| Pet (or ally) kills | "The X is killed!" (no "You", no "by the") | 22 contexts read: 20 show a pet or tame monster (kitten, dog, housecat, arch-lich, purple worm, an invisible dragon) attacking just before; 2 are a thrown-dagger series with no visible attacker. So most hits are kills by the hero's pets or tame monsters; kills under conflict would count too. |
| Pet eats | "Your <pet> / Name eats or devours <food>" | 30 read, all pets. Corpses are the pet's own meals. Non-corpse food is the sign the hero fed it. |
| Pet grows | "grows up into" | 10 read, all real. |
| Swap places | "You swap places with your <pet>" | 30 read; the noun names the pet species, so this also tracks late tame monsters. |
| Pet died out of sight | "You have a sad feeling for a moment" | 2 read. |
| Hungry, Weak, Faint | "You are beginning to feel hungry / weak", "<role> needs food, badly", "You faint from lack of food" | 30 + 26 read; the Weak line differs for Wizards and Valkyries (role message) and is included. |
| Corpse meal | "This X corpse tastes / is ..." | 30 read. |

Not usable: first-meal timing of non-corpse food (no start message), pickups (inventory redraws).

## 1. The first turns: swap places and the first kills

| First event (from-start games) | Ascenders | Near | Ordinary |
|---|---|---|---|
| Swap places with the pet | turn 15 (IQR 1-61), n=25 of 36 | 26, n=170 of 210 | 25, n=457 of 608 |
| Pet kills a monster in view | 174 (10-540), n=32 | 220 (58-697), n=185 | 262 (54-707), n=512 |
| Hero kills a monster | 26, n=35 | 27, n=201 | 25, n=584 |
| Pet eats a corpse (own kill) | 344 (146-842), n=29 | 292, n=158 | 322, n=445 |

The pet is part of the first 300 turns for everyone and the groups are alike. Who gets the kills:

| Share of kills seen by the pet | Ascenders | Near | Ordinary |
|---|---|---|---|
| XL 1-5, pooled (median account) | 32% (9.5%), 16 acc | 22% (11.8%), 97 acc | 20% (14.4%), 184 acc |
| XL 6-10 | 14% (2.6%) | 5% (2.7%) | 7% (7.3%) |
| XL 11+ | 11% (15.4%), 74 acc | 4.7% (1.7%) | 3% (0.9%), 10 acc |

At low level the pet takes about one kill in five or six seen in every group (the ascender pooled share is lifted by a few accounts). At XL 11 and up ascenders' allies still do more of the killing than anyone else's: that is the late-game section below, not the starting pet.

## 2. Hunger: the first Hungry and the first Weak

| From-start games | Ascenders | Near | Ordinary |
|---|---|---|---|
| First Hungry, median turn | 737 (IQR 728-1,051) | 820 (736-1,124) | 931 (739-1,240) |
| First Weak, median turn (of those who get Weak) | 5,870 (2,839-11,244), n=20 | 1,653 (1,082-2,857), n=114 | 1,658 (1,077-2,857), n=329 |
| First Faint | 2 games of 36 | 36 of 210, median 2,914 | 109 of 608, median 2,761 |

Hungry arrives at the same time for everyone: the starting nutrition runs out near turn 750 if nothing is eaten, and ascenders reach it a little earlier because fewer of them eat before it. What differs is whether Hungry becomes Weak.

Weak per Hungry message, and the share of accounts with at least one Weak (accounts observed in the stage):

| Stage | Ascenders | Near | Ordinary |
|---|---|---|---|
| 0-2k | 9% of Hungry; 3 of 16 accounts | 26%; 51 of 102 | 27%; 97 of 197 |
| 2-5k | 14%; 5 of 15 | 27%; 40 of 76 | 36%; 106 of 163 |
| 5-15k | 12%; 5 of 12 | 24%; 30 of 63 | 39%; 79 of 141 |
| 15-30k | 7%; 7 of 13 | 29%; 15 of 56 | 42%; 8 of 21 |
| 30k+ | 15%; 37 of 64 | 23%; 34 of 89 | (3 accounts) |

Share of accounts that ever Faint in a stage: ascenders 0-9% (0 of 15 in 2-5k), near 9-21%, ordinary 16-28%. Ascenders let hunger run into Weak about half as often per Hungry spell as everyone else, up to turn 30,000. In the long late recordings (30k+) 37 of 64 ascender accounts show at least one Weak (a rate of 0.09 per 1,000 turns, median) and 12 Faint messages: late-game hunger is the one place ascenders are about as careless as near-ascenders. Part of this is Gehennom travel, long prompts and wishes; the data do not say why.

Prayer answers Weak for the groups that get there: ordinary players pray when Weak in 13% of prayers against 2% for ascenders (`data/early-summary.md`). See `data/prayer-analysis.json` for the prayer side.

## 3. What gets eaten

Meals per 1,000 turns (median account; pooled in brackets): corpse meals ascenders 2.8, 3.0, 2.1, 1.6, 1.4 across the stages, near 2.5, 2.7, 2.0, 2.1, 1.3, ordinary 2.4, 2.6, 2.6, 2.1. Meals finished (including rations): ascenders 3.9, 4.0, 3.8, 2.2, 2.0, near 3.2, 4.0, 3.3, 2.7, 1.7. Ascenders do not stop eating corpses: 91% of ascender accounts in the long 30k+ recordings still eat one.

First corpse eaten (from-start): ascenders newt 9 of 31, lichen 7, jackal 5; near lichen 50 of 193, jackal 41, newt 31, goblin 20; ordinary jackal 130, newt 128, lichen 114. Median first corpse turn 455 (ascenders), 380, 251 (ordinary).

Corpses in the long game (ascender meals, accounts, games that ate it): wraith 178 meals by 37 accounts in 58 games, flesh golem 49 meals 18 accounts, troll 69 by 24 accounts, giants (fire 34, storm 36, stone 37, hill 45, frost 15) by 8 to 15 accounts each, owlbear 40, yeti 37, leocrotta 34. Wraith corpses are eaten in 17% of ascender games observed (near 12%, ordinary 2%): this is deliberate. Giants and trolls are eaten for strength and for the troll revival risk (see `data/events-story.md`). Lizard corpses: 54 meals, 16 accounts; ascenders carry one at the end in 62% of dumplogs (237 of 383) against 55% of near (312 of 571).

Bad-meal messages (per 1,000 turns, median account, all groups): "Blecch! Rotten food" 0.5 to 0.7 in every stage for every group, with 73 to 91% of accounts hit at some stage. In the source every non-corpse food older than 30 turns (50 if blessed) has one chance in seven of being rotten when eaten, whoever you are; rotten food can confuse, blind, or make you pass out. Ascenders do not escape it. Tainted corpses and cannibalism: under 0.03 per 1,000 turns, 0 to 6% of accounts. Opening tins: 0.2 to 0.6 per 1,000 turns, 37 to 66% of accounts. "Deathly sick" at 30k+ (51% of ascender accounts) is not food: disease attacks in Gehennom produce it, so it is not counted.

### What ascenders carry at the end (dumplogs, 383 against 571)

| Food in the final inventory | Ascenders | Near |
|---|---|---|
| Any food | 88% | 78% |
| Lizard corpse | 62% | 55% |
| Lembas wafer | 26% | 7% |
| K-ration | 24% | 9% |
| Food ration | 17% | 24% |
| Tin | 11% | 12% |
| C-ration | 7% | 11% |
| Royal jelly | 3% | |
| "You weren't hungry" at the end | 84% | 71% |
| Hungry at the end | 11 games | 23 |
| Vegan or vegetarian conduct kept | 6 (1.6%) | 23 (4.0%) |
| Never had a pet | 6 (1.6%) | 22 (3.9%) |

Ascenders swap food rations for lembas and K-rations, which weigh little. Almost every ascender had a pet at some time (98%).

## 4. Feeding the pet

First time a pet eats a non-corpse food item (from-start games): ascenders median turn 1,294 (IQR 319-1,747), 20 of 36 games; near 1,403 (514-2,568), 109 of 210; ordinary 1,106 (501-2,289), 274 of 608. Because the pet does not pick up food, this is the hero's tripe, eggs, apples and carrots dropped or thrown: tripe ration is the most common item (ascenders 61 plus 6 uncursed, near 140, ordinary 344), then eggs, apples, carrots, meatballs. Feeding is an early habit in every group: 56% of ascender accounts in turns 0-2k (n=16), 33% in 2-5k, 72% in 5-15k, 13% at 30k+. The rate (per 1,000 turns, pooled) is 0.5, 0.3, 0.3, 0.1, 0.02 across the stages, and is not higher for ascenders than for ordinary players. After turn 15,000 almost nobody feeds a pet by hand.

Pets still grow: "grows up into" first appears at turn 2,484 (ascenders, 19 of 36 games), 2,409 (near, 68 of 210), 2,522 (ordinary, 178 of 608), at Dlvl 4 to 5 and XL 4 to 5, the same in every group. Growth species: housecat, large cat, dog, large dog, horse, warhorse. In late ascender games "queen bee" appears 22 times (killer bees fed royal jelly): a handful of accounts.

## 5. Losing the pet, keeping it, riding

"You have a sad feeling for a moment" (a pet dies out of sight): from-start games, median turn 13,335 for ascenders (7 of 36), 6,369 for near (18 of 210), 3,705 for ordinary (32 of 608). Ordinary players lose the pet earlier. The earlier events analysis (`data/events-progression.md`) found the pet kept with the hero on 95% of stair departures through Dlvl 14, equally in both groups. The pet is present in the later game too: games with a pet-swap or pet-eats line in each stage (games with 500 or more observed turns): ascenders 5-15k 11 of 22, 15-30k 7 of 22, 30k+ 53 of 131 (40%); near 57 of 108, 24 of 79, 36 of 129 (28%). Lower bounds, since a swap needs the pet to be adjacent and in the way.

Riding: "You mount" appears in 2 of 36 from-start ascender games, 11 of 210 near, 2 of 608 ordinary; among Knights 5 of 16 ascender games and 9 of 21 near-ascender games. Few players ride, and the one rider group (Knights) does it in under half of games.

## 6. The late game: tame monsters and the Astral army

In the 30k+ stage 48 of 131 ascender games (37%; 27 of 64 accounts) with 500 or more observed turns show the hero swapping places with a tame non-standard monster: first seen in the median game at turn 60,521, which is the Planes. The species by first sight: purple worm 20 games, soldier ant, black dragon, storm giant, ochre jelly and others twice each or less. Across all ascender swap lines the tame monsters are purple worms (404 swaps, 13 accounts, 41 games), minotaurs (318, 5 accounts), an arch-lich and a master lich (one account each), golden nagas, gargoyles, fire giants. Near-ascenders: 23 of 129 games (20 of 89 accounts), with first sightings at Dlvl 25 and median turn 44,358, mostly dragons, djinni and baluchitheria.

The source is the cursed scroll of genocide: the message "Sent in some purple worms" appears 152 times in 52 ascender games (16% of the games observed) against 8 times in 12 near-ascender games; the other species sent in are nurses (7), cockatrices (3), wraiths (3). The usual pattern in the transcripts is a reverse-genocide of purple worms on the Astral Plane or the Elemental planes followed by taming and swaps with "your purple worm". The taming step (scroll, spell or horn) was not identified from the screens; do not state it as known. It is a late-game ascender method, 16% of games, from a few dozen accounts, and it is where ascenders' monster kills by allies come from after turn 30,000 (pet kill lines at 30k+: median 6.6 per 1,000 turns for ascenders against 0.6 for near; the victims are giant ants, giant beetles, soldier ants, killer bees, fire ants, wraiths).

## What is surprising or against the common story

1. Pets are the same in every group for the first 15,000 turns. The ascender difference is late.
2. Feeding the pet is a habit of the first 5,000 turns in every group, and is not more common among ascenders. Ordinary players feed it at the same rate.
3. The early separator in food is Weak: ascenders reach Weak half as often per Hungry spell (9 to 14% against 26 to 42%) until turn 30,000, and rarely Faint. Late recordings show 58% of ascender accounts with a Weak message, so the habit fades.
4. Rotten food happens to everyone at the same rate (about one meal in seven for non-corpse food older than 30 turns).
5. Corpses: ascenders eat wraiths (17% of games), giants and trolls on purpose, and keep eating corpses past turn 30,000.
6. Ascenders end with lembas and K-rations and a lizard corpse more than near-ascenders, and carry fewer food rations.
7. The late pet is a different kind of pet: reverse-genocided purple worms and minotaurs for the Planes, in at least 16% of ascender games and more likely about a third of the games with late recording.

Caveats: ascender recordings before turn 15,000 come from 11 to 16 accounts; late recordings (30k+) are the bulk of the ascender data; the "monster is killed" detector counts allies' kills and cannot tell a pet from conflict; named pets are caught only when their name is a single capitalized word.
