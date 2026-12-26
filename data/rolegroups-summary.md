# Role groups: ascenders against the rest, by coarse role

Built from the same material as the other tables: the xlog cohort (turns of 1,000 or more, accounts with at most 100 such games: 17,558 games, 335 ascensions), 676 dumplogs inside that cohort (318 ascensions, 358 near-ascenders; the other dumplogs belong to heavy accounts the cohort drops), and the ttyrec scans (1,892 pieces: 637 ascender, 555 near-ascender, 700 ordinary). Ordinary means games of 5,000 or more turns that ended above Dlvl 20 without Gehennom. Intervals are 90% and resample accounts, not games. A cell with fewer than 10 accounts is marked thin and carries no interval. Recordings are mostly pieces of games, so every rate from them is per observed turn and a lower bound on use.

## 1. The groups

| Group | Roles | Why together |
|---|---|---|
| Fighters | Val, Sam, Bar, Kni, Cav, Mon | start with a real weapon, good HP and a strong melee skill track; the Monk is placed here because martial arts is its whole fighting kit and its spell is minor |
| Casters | Wiz, Pri | Wizard and Priest start with spells and carry the early game with them or with a pet; weak melee until the mid game |
| Skirmishers | Rog, Ran | Rogue and Ranger fight at range or with missiles and daggers, light armor, few HP |
| Weak starts | Tou, Arc, Hea | Tourist, Archeologist and Healer start with low HP and almost no damage; they live on gear, gold, tools and the pet |

Groups are fixed before looking at outcomes. Borderline roles are tested in section 9.

## 2. Counts and ascension rates (xlog, 17,558 games)

| Group | Games | Accounts (ascender / near / ordinary) | Ascensions | Near-ascenders | Ascensions per 100 games (90%) | Ascended or near-ascended per 100 games | Ascensions per 100 ascended-or-near games |
|---|---|---|---|---|---|---|---|
| Fighters | 7,117 | 62 / 175 / 929 | 149 | 359 | 2.09 (1.46-2.96) | 7.1 (6.2-8.3) | 29 |
| Casters | 5,773 | 56 / 81 / 645 | 78 | 127 | 1.35 (1.05-1.70) | 3.6 (3.0-4.1) | 38 |
| Skirmishers | 1,621 | 26 / 35 / 320 | 40 | 53 | 2.47 (1.61-3.50) | 5.7 (4.4-7.0) | 43 |
| Weak starts | 3,047 | 39 / 52 / 416 | 68 | 68 | 2.23 (1.56-3.08) | 4.5 (3.6-5.5) | 50 |

Per role (games, ascensions, near):

| Role | Games | Asc | Near |
|---|---|---|---|
| Wiz | 4,853 | 54 | 107 |
| Val | 3,199 | 43 | 147 |
| Tou | 995 | 37 | 23 |
| Bar | 1,165 | 30 | 66 |
| Rog | 1,041 | 25 | 39 |
| Sam | 792 | 24 | 36 |
| Pri | 920 | 24 | 20 |
| Kni | 900 | 19 | 38 |
| Arc | 1,434 | 18 | 27 |
| Mon | 744 | 17 | 58 |
| Cav | 317 | 16 | 14 |
| Ran | 580 | 15 | 14 |
| Hea | 618 | 13 | 18 |

Alignment and race of ascenders (games), against ordinary games:

| Group | Ascender alignment | Ordinary alignment | Ascender race | Ordinary race |
|---|---|---|---|---|
| Fighters | Law 60%, Neu 25%, Cha 15% | Law 69%, Neu 17%, Cha 14% | Hum 78%, Dwa 16%, Orc 4% | Hum 69%, Dwa 26%, Orc 5% |
| Casters | Neu 45%, Cha 42%, Law 13% | Cha 52%, Neu 44%, Law 4% | Hum 53%, Elf 32%, Gno 12% | Hum 46%, Elf 37%, Gno 13% |
| Skirmishers | Cha 88%, Neu 12% | Cha 86%, Neu 14% | Hum 50%, Orc 30%, Elf 12% | Hum 67%, Orc 15%, Elf 14% |
| Weak starts | Neu 85%, Law 15% | Neu 67%, Law 33% | Hum 81%, Gno 15%, Dwa 4% | Hum 75%, Dwa 14%, Gno 11% |

Recording coverage (ascender accounts with scanned pieces; whole-game rates need 2,000 observed turns each):

| Group | Ascender accounts | Near | Ordinary | Ascender games recorded |
|---|---|---|---|---|
| Fighters | 41 | 104 | 87 | 139 (well covered: 13) |
| Casters | 36 | 54 | 84 | 75 (well covered: 9) |
| Skirmishers | 16 | 20 | 29 | 38 (well covered: 5) |
| Weak starts | 31 | 35 | 44 | 82 (well covered: 6) |

## 3. Commands, whole game (per-account median rate per 1,000 observed turns)

Median over accounts with at least 2,000 observed turns. The ratio is the ascender median over the ordinary median; the interval resamples accounts in both groups and is shown only with 10 accounts each. "-" means the ordinary median is 0 (no ratio). Share is the share of those accounts that ever use the command.

| Command | Group | Accounts (asc / ord) | Ascender median | Ordinary median | Ratio (90%) | Share using, asc / ord |
|---|---|---|---|---|---|---|
| Travel _ | Fighters | 17 / 60 | 20.20 | 1.68 | 12.0 (3.3-75.1) | 94% / 58% |
|  | Casters | 13 / 71 | 15.38 | 0.94 | 16.3 (2.8-67.4) | 77% / 62% |
|  | Skirmishers | 9 / 25 thin | 6.19 | 3.66 | 1.7 thin | 78% / 72% |
|  | Weak starts | 13 / 35 | 17.49 | 0.00 | - | 85% / 46% |
|  | All | 52 / 191 | 16.44 | 1.34 | 12.2 (5.3-52.3) | 85% / 59% |
| Farlook ; | Fighters | 17 / 60 | 13.08 | 0.95 | 13.7 (1.7-35.8) | 88% / 78% |
|  | Casters | 13 / 71 | 2.86 | 1.06 | 2.7 (0.8-6.3) | 85% / 76% |
|  | Skirmishers | 9 / 25 thin | 6.63 | 0.62 | 10.6 thin | 78% / 76% |
|  | Weak starts | 13 / 35 | 11.90 | 0.47 | 25.4 (0.6-67.9) | 85% / 80% |
|  | All | 52 / 191 | 5.14 | 0.84 | 6.1 (3.1-14.6) | 85% / 77% |
| Swap x | Fighters | 17 / 60 | 0.74 | 0.23 | 3.2 (0.6-8.8) | 71% / 65% |
|  | Casters | 13 / 71 | 0.04 | 0.00 | - | 54% / 38% |
|  | Skirmishers | 9 / 25 thin | 3.68 | 0.35 | 10.5 thin | 89% / 76% |
|  | Weak starts | 13 / 35 | 1.50 | 0.13 | 11.1 (0.4-31.0) | 85% / 57% |
|  | All | 52 / 191 | 0.80 | 0.10 | 8.0 (4.0-20.7) | 73% / 55% |
| Two-weapon begun | Fighters | 17 / 60 | 0.69 | 0.00 | - | 65% / 7% |
|  | Casters | 13 / 71 | 0.00 | 0.00 | - | 23% / 1% |
|  | Skirmishers | 9 / 25 thin | 3.22 | 0.00 | - | 67% / 16% |
|  | Weak starts | 13 / 35 | 0.72 | 0.00 | - | 69% / 11% |
|  | All | 52 / 191 | 0.47 | 0.00 | - | 56% / 7% |
| Pickup menu | Fighters | 17 / 60 | 8.60 | 4.24 | 2.0 (1.6-2.4) | 100% / 100% |
|  | Casters | 13 / 71 | 12.55 | 4.37 | 2.9 (2.2-3.5) | 100% / 100% |
|  | Skirmishers | 9 / 25 thin | 11.99 | 6.22 | 1.9 thin | 100% / 100% |
|  | Weak starts | 13 / 35 | 11.67 | 4.92 | 2.4 (1.8-2.9) | 100% / 100% |
|  | All | 52 / 191 | 10.35 | 4.63 | 2.2 (2.0-2.6) | 100% / 100% |
| #name / #call | Fighters | 17 / 60 | 0.45 | 0.00 | - | 88% / 42% |
|  | Casters | 13 / 71 | 0.16 | 0.07 | 2.2 (0.4-15.4) | 77% / 58% |
|  | Skirmishers | 9 / 25 thin | 1.48 | 0.04 | 37.3 thin | 89% / 56% |
|  | Weak starts | 13 / 35 | 0.62 | 0.02 | 28.4 (4.2-48.7) | 92% / 51% |
|  | All | 52 / 191 | 0.30 | 0.02 | 14.0 (4.4-39.9) | 87% / 51% |

Farlook targets (pooled rate per 1,000 observed turns, ascenders / ordinary; a few heavy accounts dominate these pooled figures, so read only the ordering):

| Group | Floor objects | Priests | Peacefuls | Altars | Traps |
|---|---|---|---|---|---|
| Fighters | 7.58 / 5.74 | 3.19 / 0.13 | 0.88 / 1.26 | 0.35 / 0.55 | 1.52 / 1.21 |
| Casters | 5.92 / 2.91 | 2.37 / 0.06 | 0.72 / 0.36 | 0.46 / 0.12 | 0.41 / 0.51 |
| Skirmishers | 27.68 / 4.76 | 10.48 / 0.04 | 3.38 / 0.53 | 0.71 / 0.25 | 8.72 / 0.64 |
| Weak starts | 13.77 / 3.63 | 2.44 / 0.10 | 1.53 / 0.45 | 1.05 / 0.27 | 3.22 / 0.73 |

## 4. The first 15,000 turns, ascenders against ordinary

Only 16 ascender accounts have 1,000 observed turns in the first 5,000 turns (11 in turns 5,000 to 15,000), and no single group reaches 10: every per-group early cell is thin and is not shown. The whole-cohort contrast follows. Rates are pooled per 1,000 observed turns (a few heavy accounts dominate the pooled travel figure).

| Behaviour | 0-5k asc / ord | 5-15k asc / ord | Share of accounts using in 0-15k, asc / ord |
|---|---|---|---|
| Shop purchases | 5.81 / 2.72 | 4.35 / 0.93 | 88% / 69% |
| Shop sales | 8.31 / 4.43 | 4.44 / 4.01 | 88% / 68% |
| Engrave prompts (Elbereth proxy) | 8.77 / 4.17 | 7.77 / 3.05 | 75% / 67% |
| Holy water dips | 0.01 / 0.02 | 0.04 / 0.01 | 38% / 4% |
| Marker writes | 0.05 / 0.01 | 0.19 / 0.03 | 44% / 8% |
| Sacrifices | 0.42 / 0.49 | 3.30 / 1.25 | 69% / 38% |
| Hungry status message | 8.52 / 4.06 | 6.41 / 3.05 | 94% / 97% |
| Weak status message | 0.07 / 0.68 | 1.10 / 0.69 | 25% / 33% |
| Fainting message | 0.01 / 0.43 | 0.01 / 0.34 | 6% / 33% |
| Prayers | 0.81 / 0.94 | 1.51 / 0.98 | 81% / 72% |

Accounts: 0-5k 16 / 193; 5-15k 11 / 123.

Prayer at low HP (below one seventh of max or under 6) and when Weak, share of prayers in the first 15,000 turns:

| Group | Ascender prayers (accounts) | Low HP | Weak | Ordinary prayers (accounts) | Low HP | Weak |
|---|---|---|---|---|---|---|
| Fighters | 123 (6) | thin | thin | 442 (50) | 8% | 6% |
| Casters | 19 (4) | thin | thin | 496 (59) | 12% | 2% |
| Skirmishers | 1 (1) | thin | thin | 187 (18) | 9% | 22% |
| Weak starts | 55 (2) | thin | thin | 371 (26) | 19% | 32% |
| All | 198 (13) | 4% | 2% | 1496 (153) | 12% | 13% |

Pace (median at turn; from pieces observed there; thin = fewer than 10 accounts):

| Group | Class | Turn 2,000 XL / HP / AC | 5,000 | 10,000 | 15,000 |
|---|---|---|---|---|---|
| Fighters | asc | 5 / 57 / 2 thin (n=6) | 7 / 76 / -1 thin (n=5) | 9 / 93 / -4 thin (n=5) | 10 / 112 / -5 thin (n=5) |
| Fighters | ordinary | 4 / 45 / 3 (n=52) | 7 / 71 / -1 (n=44) | 10 / 98 / -4 thin (n=9) | 10 / 97 / -1 thin (n=2) |
| Casters | asc | 5 / 38 / 6 thin (n=5) | 7 / 55 / 5 thin (n=5) | 9 / 72 / 5 thin (n=2) | 10 / 82 / 4 thin (n=2) |
| Casters | ordinary | 4 / 28 / 7 (n=62) | 7 / 45 / 5 (n=45) | 9 / 59 / 3 (n=15) | 9 / 60 / 1 thin (n=6) |
| Skirmishers | asc | 6 / 55 / 0 thin (n=2) | 8 / 48 / -1 thin (n=1) | 9 / 55 / -2 thin (n=1) | 11 / 69 / -6 thin (n=1) |
| Skirmishers | ordinary | 4 / 34 / 5 (n=18) | 7 / 53 / 3 (n=18) | 9 / 56 / -1 thin (n=6) | 10 / None / -10 thin (n=1) |
| Weak starts | asc | 3 / 36 / 6 thin (n=2) | 7 / 48 / 3 thin (n=2) | 8 / 75 / -2 thin (n=2) | 10 / 88 / -2 thin (n=2) |
| Weak starts | ordinary | 3 / 32 / 7 (n=31) | 6 / 48 / 2 (n=29) | 6 / 61 / 1 thin (n=8) | 8 / 61 / 1 thin (n=3) |
| All | asc | 5 / 49 / 2 (n=15) | 7 / 60 / 0 (n=13) | 9 / 86 / -2 (n=10) | 10 / 88 / -4 (n=10) |
| All | ordinary | 4 / 32 / 6 (n=163) | 7 / 50 / 2 (n=136) | 9 / 62 / -1 (n=38) | 9 / 61 / 1 (n=12) |

## 5. Altars, holy water, marker, polypile, pet theft (ascenders and near-ascenders, recorded games)

Shares are of "well-covered" games (at least half the game recorded), account-resampled. Altar share is the share of those games with a recorded offering.

| Group | Class | Well-covered games (accounts) | Altar offering | First offering, median turn (all pieces) | Holy water made | Marker scroll written | Polypile, hard evidence | Pet shop thefts (games with one) |
|---|---|---|---|---|---|---|---|---|
| Fighters | asc | 13 (10) | 54% (20-77) | 7988 | 69% (42-92) | 77% (55-93) | 46% (18-69) | 14 (9 of 139 recorded) |
| Fighters | near | 35 (29) | 69% (55-82) | 3711 | 37% (23-49) | 17% (7-29) | 6% (0-12) | 12 (9 of 238 recorded) |
| Casters | asc | 9 (9) thin | 56% | 9029 | 56% | 56% | 44% | 11 (3 of 75 recorded) |
| Casters | near | 14 (11) | 71% (45-93) | 2904 | 50% (29-71) | 57% (27-80) | 14% (0-36) | 10 (5 of 111 recorded) |
| Skirmishers | asc | 5 (5) thin | 40% | 41397 | 40% | 60% | 20% | 0 (0 of 38 recorded) |
| Skirmishers | near | 4 (4) thin | 75% | 18618 | 25% | 0% | 50% | 1 (1 of 39 recorded) |
| Weak starts | asc | 6 (4) thin | 50% | 6719 | 67% | 17% | 33% | 4 (3 of 82 recorded) |
| Weak starts | near | 10 (8) thin | 80% | 22237 | 40% | 20% | 10% | 0 (0 of 72 recorded) |
| All | asc | 33 (19) | 52% (27-68) | 8208 | 61% (43-77) | 58% (41-74) | 39% (20-59) | 30 (16 of 334 recorded) |
| All | near | 63 (44) | 71% (58-82) | 5957 | 40% (28-50) | 25% (15-37) | 11% (5-18) | 41 (27 of 460 recorded) |

Elbereth: engravings per 1,000 observed turns (per-account median; pooled rate in brackets), whole game, provisional (event list from the Elbereth re-detection as it stood):

| Group | Ascender | Near | Ordinary |
|---|---|---|---|
| Fighters | 0.00 [0.35], 41% use, n=17 | 0.00 [4.05], 45% use, n=67 | 0.00 [3.26], 45% use, n=60 |
| Casters | 0.00 [0.07], 15% use, n=13 | 0.00 [0.67], 47% use, n=30 | 0.33 [2.00], 65% use, n=71 |
| Skirmishers | 0.00 [0.69], 33% use, n=9 thin | 0.19 [0.84], 50% use, n=10 | 0.87 [5.96], 68% use, n=25 |
| Weak starts | 0.00 [8.14], 38% use, n=13 | 0.00 [3.39], 43% use, n=23 | 0.17 [0.90], 54% use, n=35 |
| All | 0.00 [3.16], 33% use, n=52 | 0.00 [3.02], 45% use, n=130 | 0.17 [2.50], 57% use, n=191 |

## 6. End-state kit (dumplogs; share of games, 90% interval over accounts)

Ascenders:

| Feature | Fighters (n=142) | Casters (n=74) | Skirmishers (n=35) | Weak starts (n=67) | All |
|---|---|---|---|---|---|
| Speed boots worn | 76% (64-88) | 77% (66-86) | 66% (48-83) | 75% (58-92) | 75% (64-87) |
| Magic resistance | 100% (100-100) | 99% (96-100) | 97% (93-100) | 99% (96-100) | 99% (98-100) |
| Reflection | 84% (72-94) | 89% (82-96) | 83% (66-97) | 75% (60-88) | 83% (72-92) |
| Dragon scale mail worn | 92% (88-95) | 97% (94-100) | 100% (100-100) | 97% (94-100) | 95% (93-97) |
| Free action | 82% (72-90) | 72% (60-84) | 83% (69-94) | 75% (59-89) | 78% (68-85) |
| See invisible | 87% (80-92) | 84% (75-92) | 94% (86-100) | 78% (68-88) | 85% (80-89) |
| Very fast | 99% (98-100) | 97% (94-100) | 100% (100-100) | 99% (96-100) | 99% (98-100) |
| Two-weapon active | 46% (37-53) | 0% (0-0) | 46% (33-61) | 63% (53-71) | 39% (33-44) |
| Bag of holding | 99% (98-100) | 100% (100-100) | 100% (100-100) | 100% (100-100) | 100% (99-100) |
| Wand of polymorph carried | 44% (31-61) | 46% (36-57) | 60% (40-80) | 55% (42-69) | 49% (38-59) |
| Magic marker carried | 80% (73-87) | 88% (81-93) | 91% (83-97) | 78% (66-87) | 82% (77-87) |
| Holy water carried | 99% (97-100) | 99% (96-100) | 97% (91-100) | 100% (100-100) | 99% (98-100) |
| Luckstone carried | 85% (78-90) | 99% (96-100) | 100% (100-100) | 100% (100-100) | 93% (90-95) |
| AC (q1 / median / q3) | -40/-37/-31 | -42/-37/-32 | -43/-39/-36 | -39/-37/-32 | -41/-37/-32 |
| XL | 19/23/27 | 23/30/30 | 19/23/29 | 19/26/30 | 19/24/30 |
| Max HP | 242/299/361 | 190/253/341 | 274/306/357 | 233/307/381 | 233/287/365 |

Near-ascenders:

| Feature | Fighters (n=212) | Casters (n=81) | Skirmishers (n=25) | Weak starts (n=40) | All |
|---|---|---|---|---|---|
| Speed boots worn | 50% (44-56) | 58% (49-68) | 56% (42-68) | 42% (29-56) | 51% (47-57) |
| Magic resistance | 67% (62-72) | 88% (82-93) | 76% (58-92) | 72% (62-84) | 73% (68-77) |
| Reflection | 82% (78-87) | 91% (87-96) | 72% (57-87) | 70% (54-85) | 82% (79-86) |
| Dragon scale mail worn | 53% (47-59) | 80% (74-88) | 72% (54-87) | 65% (51-77) | 62% (58-67) |
| Free action | 36% (29-43) | 41% (33-50) | 28% (12-46) | 50% (37-64) | 38% (33-43) |
| See invisible | 60% (53-65) | 51% (41-61) | 60% (38-78) | 60% (45-72) | 58% (53-63) |
| Very fast | 56% (50-62) | 65% (58-74) | 64% (48-77) | 60% (49-71) | 59% (55-64) |
| Two-weapon active | 25% (19-30) | 0% (0-0) | 24% (9-38) | 28% (16-38) | 19% (15-24) |
| Bag of holding | 81% (76-86) | 84% (77-92) | 72% (54-88) | 80% (70-90) | 81% (77-85) |
| Wand of polymorph carried | 47% (41-52) | 51% (41-62) | 32% (18-46) | 38% (24-51) | 46% (40-50) |
| Magic marker carried | 54% (48-61) | 73% (63-82) | 44% (28-62) | 57% (43-73) | 58% (53-63) |
| Holy water carried | 70% (64-75) | 77% (67-86) | 64% (46-80) | 75% (64-87) | 72% (67-76) |
| Luckstone carried | 83% (78-87) | 90% (84-96) | 84% (68-96) | 90% (82-97) | 85% (81-90) |
| AC (q1 / median / q3) | -25/-16/-8 | -32/-23/-13 | -23/-16/-4 | -34/-24/-13 | -28/-18/-10 |
| XL | 14/15/20 | 14/17/21 | 13/15/20 | 14/17/22 | 14/16/20 |
| Max HP | 121/151/199 | 100/127/179 | 104/163/238 | 104/156/243 | 112/147/202 |

Wielded weapon at the end (most common, then mean enchantment where shown):

| Group | Ascenders | Near-ascenders |
|---|---|---|
| Fighters | 31 Excalibur, 18 Mjollnir, 15 silver saber, 14 Grayswandir; mean +6.2 (n=124) | 43 Mjollnir, 42 Excalibur, 21 Cleaver, 9 silver saber; mean +4.3 (n=169) |
| Casters | 33 Magicbane, 9 Demonbane, 5 Stormbringer, 4 cockatrice corpse; mean +5.8 (n=63) | 36 Magicbane, 8 Demonbane, 6 cockatrice corpse, 5 Stormbringer; mean +4.5 (n=66) |
| Skirmishers | 5 Stormbringer, 4 cockatrice corpse, 4 silver saber, 4 Grayswandir; mean +6.4 (n=31) | 4 silver saber, 3 Frost Brand, 2 Fire Brand, 2 Vorpal Blade; mean +3.9 (n=20) |
| Weak starts | 19 Grayswandir, 10 silver saber, 9 Staff of Aesculapius, 6 Fire Brand; mean +6.4 (n=64) | 5 Grayswandir, 3 Vorpal Blade, 3 Staff of Aesculapius, 3 Magicbane; mean +4.9 (n=32) |

## 7. Milestone turns (dumplog "Major events"; median, interquartile range, accounts; interval on the median where 10+ accounts)

Ascenders:

| Milestone | Fighters | Casters | Skirmishers | Weak starts | All |
|---|---|---|---|---|---|
| Mines | 1,082 (725-1,468), 61 [987-1,162] | 1,267 (727-1,821), 55 [984-1,447] | 1,365 (809-1,846), 22 [1,194-1,492] | 1,168 (562-2,332), 38 [902-1,750] | 1,140 (720-1,751), 109 [1,051-1,256] |
| Minetown | 2,820 (2,080-4,724), 61 [2,558-3,346] | 4,298 (2,895-5,779), 55 [3,780-4,873] | 4,081 (2,946-5,838), 22 [3,174-5,156] | 3,616 (2,771-5,352), 38 [3,315-4,538] | 3,480 (2,389-5,227), 109 [3,000-3,986] |
| Sokoban in | 8,184 (6,064-11,134), 61 [7,444-8,804] | 10,154 (6,710-15,034), 54 [9,021-11,704] | 10,012 (5,808-15,530), 22 [7,638-13,335] | 11,214 (7,821-16,112), 37 [9,846-12,806] | 9,242 (6,333-13,335), 107 [8,084-10,088] |
| Sokoban prize | 13,386 (10,719-18,302), 55 [12,072-14,528] | 14,715 (10,748-22,410), 51 [13,378-17,707] | 19,495 (12,450-23,415), 19 [13,064-22,726] | 17,295 (12,945-22,548), 32 [16,124-20,488] | 14,574 (11,174-21,411), 98 [13,604-16,252] |
| Mines luckstone | 12,718 (9,043-18,267), 56 [10,582-15,500] | 13,882 (10,100-19,502), 50 [12,420-15,636] | 16,326 (9,780-22,528), 20 [13,760-19,269] | 15,794 (11,381-21,539), 33 [12,450-18,583] | 13,990 (9,601-19,989), 102 [12,466-15,794] |
| Quest | 23,350 (16,877-29,731), 61 [20,171-24,919] | 24,644 (19,488-31,418), 55 [22,628-26,449] | 21,434 (17,223-37,635), 22 [18,638-32,086] | 26,022 (23,185-35,621), 38 [24,524-29,214] | 24,438 (18,325-32,732), 109 [23,281-26,221] |
| Medusa killed | 30,079 (24,721-36,207), 61 [28,260-31,968] | 32,744 (28,136-42,731), 53 [30,145-38,036] | 37,260 (26,009-43,111), 22 [29,005-42,129] | 35,743 (28,628-46,179), 38 [31,512-39,706] | 31,942 (26,009-40,722), 107 [30,253-34,533] |
| Gehennom | 36,532 (30,499-44,429), 61 [33,861-38,642] | 38,004 (30,964-48,996), 55 [33,733-43,453] | 40,115 (32,200-52,605), 22 [34,097-50,944] | 40,769 (32,257-51,410), 38 [34,970-46,559] | 37,820 (30,832-47,824), 109 [35,069-40,769] |
| Invocation | 52,144 (43,338-64,686), 61 [48,228-56,449] | 55,636 (42,412-66,050), 55 [52,018-60,730] | 56,262 (46,862-68,733), 22 [48,904-64,062] | 55,462 (42,395-70,080), 38 [48,980-61,794] | 54,610 (43,338-66,273), 109 [50,095-57,946] |
| Game ends (ascension turn for ascenders) | 54,769 (46,053-67,200), 61 [50,744-59,708] | 58,665 (44,585-73,395), 55 [55,406-64,374] | 58,704 (48,599-75,783), 22 [51,351-67,362] | 59,030 (45,276-74,086), 38 [52,865-64,542] | 56,999 (45,926-69,138), 109 [52,865-61,432] |

Near-ascenders:

| Milestone | Fighters | Casters | Skirmishers | Weak starts | All |
|---|---|---|---|---|---|
| Mines | 1,206 (719-1,742), 121 [1,060-1,348] | 1,263 (709-2,192), 57 [1,023-1,607] | 1,448 (842-2,186), 21 [1,146-1,727] | 1,331 (863-2,318), 32 [936-1,608] | 1,262 (719-1,952), 195 [1,111-1,382] |
| Minetown | 3,006 (2,035-4,988), 121 [2,746-3,447] | 4,149 (2,763-5,626), 57 [3,510-4,737] | 4,878 (3,824-8,719), 21 [3,987-6,612] | 3,836 (3,120-6,854), 32 [3,493-4,785] | 3,540 (2,294-5,365), 195 [3,259-3,784] |
| Sokoban in | 7,363 (5,097-10,249), 119 [6,968-7,920] | 7,890 (5,176-11,719), 57 [7,079-8,629] | 5,462 (4,399-13,952), 20 [4,733-9,247] | 11,514 (8,093-13,647), 31 [9,742-12,625] | 7,796 (5,165-11,451), 192 [7,186-8,372] |
| Sokoban prize | 12,266 (8,954-16,463), 111 [11,244-13,510] | 14,303 (10,747-16,604), 49 [13,493-14,612] | 12,032 (8,272-16,355), 18 [8,612-16,218] | 16,412 (12,820-22,426), 26 [13,987-21,516] | 13,470 (9,644-17,213), 175 [12,180-14,131] |
| Mines luckstone | 11,420 (7,672-16,295), 104 [10,467-12,409] | 14,415 (10,180-19,118), 50 [11,914-16,414] | 12,768 (9,026-18,236), 17 [9,911-13,800] | 15,838 (8,517-23,678), 28 [12,742-20,293] | 12,313 (8,528-18,236), 169 [11,395-13,532] |
| Quest | 18,698 (14,111-25,853), 120 [17,201-20,896] | 23,125 (17,112-29,172), 55 [21,189-25,432] | 21,029 (15,250-34,304), 16 [17,635-30,468] | 28,062 (19,903-36,977), 32 [23,487-32,967] | 21,319 (15,119-28,289), 189 [19,808-22,227] |
| Medusa killed | 27,185 (21,606-33,025), 121 [25,109-29,027] | 30,964 (24,611-37,265), 56 [28,304-32,680] | 31,775 (27,023-36,701), 21 [28,017-33,556] | 36,460 (27,053-45,461), 32 [30,986-39,388] | 29,402 (22,840-35,167), 194 [27,568-30,259] |
| Gehennom | 33,829 (27,155-39,542), 88 [32,158-35,593] | 33,398 (25,069-40,730), 44 [29,806-36,327] | 39,630 (34,369-44,273), 17 [35,118-43,491] | 41,620 (35,349-49,583), 24 [37,016-48,521] | 34,986 (27,975-41,768), 150 [33,704-36,380] |
| Invocation | 49,006 (38,201-60,028), 42 [41,572-56,152] | 53,358 (42,374-60,664), 17 [46,262-58,384] | 52,719 (46,044-64,479), 6 thin | 61,617 (48,130-77,773), 9 thin | 52,177 (40,594-62,575), 68 [46,680-56,152] |
| Game ends (ascension turn for ascenders) | 36,966 (27,311-50,689), 122 [33,393-40,129] | 41,950 (31,680-56,005), 57 [38,522-45,840] | 44,476 (28,603-57,161), 21 [30,680-49,646] | 50,360 (38,893-70,563), 32 [45,938-60,021] | 40,129 (29,091-54,569), 196 [37,803-42,333] |

## 8. First wish and wish count (dumplogs)

| Group | Class | Games / with a wish | Mean wishes | First wish turn | First wish: top | Second wish: top |
|---|---|---|---|---|---|---|
| Fighters | asc | 142 / 132 | 5.3 | 23,491 | dragon scale mail 60, other 28, cloak of magic resistance 10 | other 23, magic marker 23, wand 15 |
| Fighters | near | 212 / 148 | 2.3 | 21,234 | dragon scale mail 66, scrolls 18, boots 13 | magic marker 21, other 13, dragon scale mail 13 |
| Casters | asc | 74 / 69 | 7.6 | 24,682 | dragon scale mail 36, other 15, scrolls 6 | other 23, magic marker 10, bag 8 |
| Casters | near | 81 / 73 | 3.3 | 12,995 | dragon scale mail 45, other 14, magic marker 5 | other 22, magic marker 9, boots 7 |
| Skirmishers | asc | 35 / 32 | 4.5 | 28,210 | dragon scale mail 13, magic marker 5, boots 3 | dragon scale mail 6, magic marker 5, cloak of magic resistance 4 |
| Skirmishers | near | 25 / 13 | 1.8 | 13,480 | dragon scale mail 6, other 4, magic marker 2 | dragon scale mail 2, scrolls 2, other 1 |
| Weak starts | asc | 67 / 63 | 5.0 | 26,025 | dragon scale mail 20, other 15, wand 12 | magic marker 14, other 13, wand 13 |
| Weak starts | near | 40 / 29 | 2.5 | 22,557 | dragon scale mail 10, other 6, scrolls 5 | wand 4, other 4, magic marker 4 |
| All | asc | 318 / 296 | 5.7 | 25,273 | dragon scale mail 129, other 61, scrolls 23 | other 60, magic marker 52, wand 34 |
| All | near | 358 / 263 | 2.5 | 18,819 | dragon scale mail 127, other 34, scrolls 27 | other 40, magic marker 35, dragon scale mail 23 |

## 9. Sensitivity to borderline roles

Each variant moves one role; the table gives the group values that change. Monk is the main question: base places it with Fighters.


**monk_casters** (Fighters: Val,Sam,Bar,Kni,Cav; Casters: Wiz,Pri,Mon; Skirmishers: Rog,Ran; Weak starts: Tou,Arc,Hea)

| Group | Ascensions per 100 games | Ascensions per 100 deep games | Speed boots, asc % | Dragon scale mail, asc % | Two-weapon active, asc % | Marker carried, asc % | Ascension turn, median | Travel median ratio asc/ord | Farlook median ratio asc/ord | Swap median ratio asc/ord |
|---|---|---|---|---|---|---|---|---|---|---|
| Fighters | 2.07 | 30 | 75 | 98 | 52 | 79 | 54,880 | 21.0 | 3.6 | 2.3 |
| Casters | 1.46 | 34 | 78 | 88 | 0 | 87 | 57,458 | 15.2 | 2.8 | - |
| Skirmishers | 2.47 | 43 | 66 | 100 | 46 | 91 | 58,704 | 1.7 | 10.6 | 10.5 |
| Weak starts | 2.23 | 50 | 75 | 97 | 63 | 78 | 59,030 | - | 25.4 | 11.1 |

**monk_alone** (Fighters: Val,Sam,Bar,Kni,Cav; Casters: Wiz,Pri; Skirmishers: Rog,Ran; Weak starts: Tou,Arc,Hea; Monk: Mon)

| Group | Ascensions per 100 games | Ascensions per 100 deep games | Speed boots, asc % | Dragon scale mail, asc % | Two-weapon active, asc % | Marker carried, asc % | Ascension turn, median | Travel median ratio asc/ord | Farlook median ratio asc/ord | Swap median ratio asc/ord |
|---|---|---|---|---|---|---|---|---|---|---|
| Fighters | 2.07 | 30 | 75 | 98 | 52 | 79 | 54,880 | 21.0 | 3.6 | 2.3 |
| Casters | 1.35 | 38 | 77 | 97 | 0 | 88 | 58,665 | 16.3 | 2.7 | - |
| Skirmishers | 2.47 | 43 | 66 | 100 | 46 | 91 | 58,704 | 1.7 | 10.6 | 10.5 |
| Weak starts | 2.23 | 50 | 75 | 97 | 63 | 78 | 59,030 | - | 25.4 | 11.1 |
| Monk | 2.28 | 23 | 81 | 44 | 0 | 81 | 51,943 | 2.8 | 4.9 | - |

**priest_fighters** (Fighters: Val,Sam,Bar,Kni,Cav,Mon,Pri; Casters: Wiz; Skirmishers: Rog,Ran; Weak starts: Tou,Arc,Hea)

| Group | Ascensions per 100 games | Ascensions per 100 deep games | Speed boots, asc % | Dragon scale mail, asc % | Two-weapon active, asc % | Marker carried, asc % | Ascension turn, median | Travel median ratio asc/ord | Farlook median ratio asc/ord | Swap median ratio asc/ord |
|---|---|---|---|---|---|---|---|---|---|---|
| Fighters | 2.15 | 31 | 76 | 93 | 40 | 80 | 54,769 | 10.6 | 9.6 | 4.0 |
| Casters | 1.11 | 34 | 79 | 96 | 0 | 88 | 59,866 | 16.4 | 2.1 | - |
| Skirmishers | 2.47 | 43 | 66 | 100 | 46 | 91 | 58,704 | 1.7 | 10.6 | 10.5 |
| Weak starts | 2.23 | 50 | 75 | 97 | 63 | 78 | 59,030 | - | 25.4 | 11.1 |

**healer_casters** (Fighters: Val,Sam,Bar,Kni,Cav,Mon; Casters: Wiz,Pri,Hea; Skirmishers: Rog,Ran; Weak starts: Tou,Arc)

| Group | Ascensions per 100 games | Ascensions per 100 deep games | Speed boots, asc % | Dragon scale mail, asc % | Two-weapon active, asc % | Marker carried, asc % | Ascension turn, median | Travel median ratio asc/ord | Farlook median ratio asc/ord | Swap median ratio asc/ord |
|---|---|---|---|---|---|---|---|---|---|---|
| Fighters | 2.09 | 29 | 76 | 92 | 46 | 80 | 54,769 | 12.0 | 13.7 | 3.2 |
| Casters | 1.42 | 39 | 77 | 98 | 0 | 86 | 59,030 | 28.4 | 4.6 | - |
| Skirmishers | 2.47 | 43 | 66 | 100 | 46 | 91 | 58,704 | 1.7 | 10.6 | 10.5 |
| Weak starts | 2.26 | 52 | 74 | 96 | 78 | 78 | 59,178 | 20.7 | 11.8 | 4.1 |

**arc_skirmishers** (Fighters: Val,Sam,Bar,Kni,Cav,Mon; Casters: Wiz,Pri; Skirmishers: Rog,Ran,Arc; Weak starts: Tou,Hea)

| Group | Ascensions per 100 games | Ascensions per 100 deep games | Speed boots, asc % | Dragon scale mail, asc % | Two-weapon active, asc % | Marker carried, asc % | Ascension turn, median | Travel median ratio asc/ord | Farlook median ratio asc/ord | Swap median ratio asc/ord |
|---|---|---|---|---|---|---|---|---|---|---|
| Fighters | 2.09 | 29 | 76 | 92 | 46 | 80 | 54,769 | 12.0 | 13.7 | 3.2 |
| Casters | 1.35 | 38 | 77 | 97 | 0 | 88 | 58,665 | 16.3 | 2.7 | - |
| Skirmishers | 1.90 | 42 | 66 | 98 | 55 | 81 | 58,728 | 1.9 | 5.8 | 4.7 |
| Weak starts | 3.10 | 55 | 78 | 98 | 59 | 84 | 59,030 | - | 99.7 | - |

**ranger_fighters** (Fighters: Val,Sam,Bar,Kni,Cav,Mon,Ran; Casters: Wiz,Pri; Skirmishers: Rog; Weak starts: Tou,Arc,Hea)

| Group | Ascensions per 100 games | Ascensions per 100 deep games | Speed boots, asc % | Dragon scale mail, asc % | Two-weapon active, asc % | Marker carried, asc % | Ascension turn, median | Travel median ratio asc/ord | Farlook median ratio asc/ord | Swap median ratio asc/ord |
|---|---|---|---|---|---|---|---|---|---|---|
| Fighters | 2.13 | 31 | 74 | 92 | 42 | 81 | 55,278 | 7.9 | 12.8 | 2.6 |
| Casters | 1.35 | 38 | 77 | 97 | 0 | 88 | 58,665 | 16.3 | 2.7 | - |
| Skirmishers | 2.40 | 39 | 76 | 100 | 76 | 90 | 54,184 | 4.0 | 3.2 | 13.4 |
| Weak starts | 2.23 | 50 | 75 | 97 | 63 | 78 | 59,030 | - | 25.4 | 11.1 |

Base for comparison:

| Group | Ascensions per 100 games | Ascensions per 100 deep games | Speed boots, asc % | Dragon scale mail, asc % | Two-weapon active, asc % | Marker carried, asc % | Ascension turn, median | Travel median ratio asc/ord | Farlook median ratio asc/ord | Swap median ratio asc/ord |
|---|---|---|---|---|---|---|---|---|---|---|
| Fighters | 2.09 | 29 | 76 | 92 | 46 | 80 | 54,769 | 12.0 | 13.7 | 3.2 |
| Casters | 1.35 | 38 | 77 | 97 | 0 | 88 | 58,665 | 16.3 | 2.7 | - |
| Skirmishers | 2.47 | 43 | 66 | 100 | 46 | 91 | 58,704 | 1.7 | 10.6 | 10.5 |
| Weak starts | 2.23 | 50 | 75 | 97 | 63 | 78 | 59,030 | - | 25.4 | 11.1 |

### What the variants change

- **Monk.** Moving the Monk out of Fighters leaves the Fighters ascension rate (2.09 to 2.07 per 100 games), speed boots (76% to 75%), marker (80% to 79%) and ascension turn (54,769 to 54,880) alone. It changes two kit figures, because Monks do not wear body armor: dragon scale mail worn is 92% with the Monk in Fighters and 98% without; two-weapon is 46% against 52%. With the Monk in Casters, the Casters ascension rate moves 1.35 to 1.46 and dragon scale mail 97% to 88%. The Monk alone (17 ascenders, 14 accounts) is the one group of its own that clears 10 accounts: 44% dragon scale mail, 0% two-weapon, ascension turn 51,943 (the earliest of any group), 23 ascensions per 100 ascended-or-near games (the lowest). Conclusion: the Fighters kit numbers are robust except for dragon scale mail; the Monk is better read as its own case.
- **Command ratios swing.** The per-group travel, farlook and swap ratios move a lot between variants (travel in Fighters 12.0 / 21.0 / 10.6 / 7.9; farlook in Weak starts 25.4 / 11.8 / 99.7) because the ordinary median is near zero and the ascender cells hold 9 to 17 accounts. Treat per-group command ratios as direction only. What does not move: ascenders are well above ordinary players on travel and farlook in every group and every variant where both medians are nonzero, and on the pickup menu (1.9 to 2.9 times) everywhere.
- **Priest, Healer.** Priest with Fighters lowers the Casters ascension rate to 1.11 (Wizard alone) and lifts Fighters to 2.15; Wizards alone ascend latest (59,866). Healer with Casters changes nothing that reads differently (Casters 1.42; Weak starts 2.26).
- **Archeologist, Ranger.** Archeologist with Skirmishers flips the order of the two small groups on ascension rate (Skirmishers 2.47 and Weak starts 2.23 in base; 1.90 and 3.10 with the Archeologist moved), so that comparison is not stable. Ranger with Fighters leaves Fighters alone (2.13) and leaves the Rogue as Skirmishers (two-weapon 76%).
- **Stable across all seven groupings:** Casters have the lowest ascension rate per 100 games (1.11 to 1.46, against 1.9 to 3.1 for the others), and all four groups show the same end-state kit gap between ascenders and near-ascenders.

## 10. Lessons: shared and role-specific

**Shared by all four groups** (ascenders against near-ascenders in the same group, dumplogs; every group shows the gap):

- Dragon scale mail worn at the end: 92 to 100% of ascenders, 53 to 80% of near-ascenders.
- Magic resistance: 97 to 100% against 67 to 88%. Very fast: 97 to 100% against 56 to 65%. Free action: 72 to 83% against 28 to 50%. Speed boots: 66 to 77% against 42 to 58%.
- Carried at the end: bag of holding 99 to 100% against 72 to 84%; holy water 97 to 100% against 64 to 77%; magic marker 78 to 91% against 44 to 73%.
- Ascenders finish with AC about -37 (median in every group, -37 to -39) against -16 to -24 for near-ascenders, and XL 23 to 30 against 15 to 17.
- First wish: dragon scale mail is the most common first wish in every group (32 to 52% of ascenders with a wish).
- Commands: travel, farlook (especially on priests and floor objects) and the pickup menu are used more by ascenders in every group; see section 3 for the limits.
- Timeline: Mines at turn 1,100 to 1,400 and Minetown at 2,800 to 4,300 in every group; the ascension turn medians (54,769 to 59,030) have overlapping intervals, so the groups do not ascend at clearly different speeds.

**Specific to a group:**

- **Fighters have the most near-ascenders per ascender, and their near-ascenders run ahead of their ascenders.** 359 near-ascenders for 149 ascensions (2.4 to 1; Casters 1.6, Skirmishers 1.3, Weak starts 1.0). Near-ascender Fighters reach the Quest at turn 18,698 against 23,350 for ascender Fighters, kill Medusa at 27,185 against 30,079 and enter Gehennom at 33,829 against 36,532 (intervals touch at the Quest and separate at Medusa and Gehennom). The other groups show no such gap: Casters 23,125 against 24,644 at the Quest, Skirmishers 21,029 against 21,434, and Weak-start near-ascenders are slower than ascenders (28,062 against 26,022). Going too fast is a fighter problem.
- **Weak starts convert depth into ascensions best.** 50 ascensions per 100 ascended-or-near games, against 29 for Fighters, 38 for Casters, 43 for Skirmishers; they reach that depth least often (4.5 per 100 games against 7.1 for Fighters).
- **Two-weapon is a Fighter, Skirmisher and Weak-start habit.** Share of accounts that ever begin it: 65%, 67% and 69% of ascender accounts against 7%, 16% and 11% of ordinary. Active at the end in 46%, 46% and 63% of ascender games (25%, 24%, 28% of near-ascender games). Wizards and Priests cannot do it.
- **Casters carry more wishes and more of the kit.** Mean wishes 7.6 against 5.3 (Fighters), 4.5 (Skirmishers), 5.0 (Weak starts); luckstone carried 99% against 85% for Fighters. Casters end with Magicbane in 33 of 63 games with a counted weapon, then Demonbane 9 and Stormbringer 5.
- **Weapons.** Ascender Fighters end with Excalibur 31, Mjollnir 18, silver saber 15, Grayswandir 14 (n=124); near-ascender Fighters with Mjollnir 43, Excalibur 42, Cleaver 21 (n=169). Weak starts end with Grayswandir 19, silver saber 10, the Staff of Aesculapius 9 (Healers), Fire Brand 6. In every group the wielded weapon is +5.8 to +6.4 for ascenders and +3.9 to +4.9 for near-ascenders.
- **Monks do not look like Fighters** (44% dragon scale mail, no body armor, fastest ascension turn, worst conversion of depth into ascensions: 17 ascensions against 58 near-ascenders).
- **Skirmishers** have too few ascender recordings (16 accounts) for command contrasts; their kit is the same as the others except speed boots (66%).

## 11. Limits

- Per-group early-game and pace cells are thin: the ascender recordings mostly start late. Only the whole-cohort early contrast is readable.
- Command rates are per observed turn from partial recordings and are dominated by a few heavy accounts when pooled; the per-account median ratios are the safer figure. Ordinary medians of 0 make the ratio undefined.
- Dumplog kit is the final state; a group that dies deep carries what it had then. Near-ascenders and ascenders differ in how long they played.
- Elbereth by group uses the event list from the Elbereth re-detection as it stood when this was built (provisional). Per-account medians are 0 in most cells: most accounts never engrave it in their recorded turns.
- The 318 and 358 dumplogs are the ones from accounts inside the cohort rule (at most 100 games of 1,000+ turns); the other 65 ascensions and 213 near-ascender dumplogs belong to heavy accounts and are not used here.
