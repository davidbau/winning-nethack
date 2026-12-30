# Passive attackers: what strong players do about monsters that hurt you for hitting them

Tool: `tools/passive_scan.py` (scan on quadro, `analyze` here; analysis in `tools/passive_analysis.py`). Cohorts, de-duplication and message reading as `tools/theft_scan.py`: strong = ascended and near-ascended games of 1,000+ turns, ordinary = the ordinary cohort, accounts over the book caps left out, curses re-displays within 30 turns dropped. Recordings are partial, so every count is a lower bound. Intervals are 5th to 95th percentile of account resamples; NOT DIFFERENT where they overlap.

- strong: 463 games, 200 accounts, 3725786 recorded turns of 23395118, median game 46907 turns (558 tty pieces, 187 curses pieces)
- ordinary: 279 games, 169 accounts, 1233277 recorded turns of 2691285, median game 7885 turns (229 tty pieces, 50 curses pieces)

Excluded while building the cohort: {'capped account': 318, 'legacy or failed status piece': 128, 'under 1000 turns': 1, 'no xlog row': 181}.

## Findings

1. Strong players melee most passive monsters. Share of encounters with a melee attack, strong against ordinary: lichen 86% against 87%, violet fungus 90% against 80%, cockatrice 68% against 57%, ochre jelly 59% against 53%, yellow mold 60% against 64%, red mold 54% against 45%, blue jelly 49% against 31%, floating eye 39% against 27%, acid blob 33% against 33%, gas spore 34% against 41%. They meet the deep species far more often (cockatrice in 50% of strong games against 13%).
2. No passive species is always handled at range. Ranged-only shares of encounters among strong players: floating eye 24% (ordinary 36%), yellow mold 16%, red mold 17%, gas spore 22%; most green mold (74%), acid blob (60%), chickatrice (64%), spotted jelly (57%), brown mold (52%) and floating eye (37%) encounters end with the monster left alone. The one ranged habit that separates the groups is the floating eye: strong players kill 41% of the eyes they kill at range, ordinary players 67%.
3. Floating eye: strong players land a hit that leaves the eye alive in 15% of encounters (ordinary 14%) and were frozen 33 times in 463 games; ordinary players 51 times in 279 games. When they swing at an eye they can see, 28% are frozen (ordinary 63%): reflection turns away 36% of the gazes and free action 10%. 32% of their exposed fights are fought blind (32 of 55 with a blindfold or towel put on in the 150 turns before), which is safe: 0 of 55 blind exposures froze them. 62% of their melee fights with an eye end with the first blow, which never paralyzes. Frozen runs lasted a median of 94 turns (strong) and 118.5 (ordinary), longest 235, against a C expectation of d(3,70) (mean 106).
4. A frozen floating eye fight rarely costs a strong game: no strong paralysis (33) was followed by a death within 50 turns after it ended, and 5 of 51 ordinary paralyses were (each killed by another monster while helpless or just after).
5. Cold (blue jelly, brown mold): strong players melee the jelly in 49% of encounters (ordinary 31%). 116 of 141 cold passives were resisted ("You feel a mild chill") in strong games, 31 of 83 in ordinary games, and 97% of strong games end with cold resistance. No strong game died of the cold passive; 3 ordinary games ended "killed by a blue jelly", and across all 17558 NAO games of 1,000+ turns 64 ended killed by a blue jelly and 59 by a brown mold.
6. Acid (acid blob, green mold, spotted jelly, ochre jelly) is accepted, not avoided: a blow splashes in about 58% of cases (C: 1/2), median HP lost per splash 3.0 (blob), 4.0 (green mold), 14 (ochre jelly), 30.0 (spotted jelly, maximum 99); strong players melee ochre jellies in 59% of encounters and only 1% of strong games end with acid resistance. Two strong games died within 50 turns of a splash, both to other monsters; no ordinary game did.
7. Gas spore: strong players kill 41% of the spores they kill at range (ordinary 41%: NOT DIFFERENT), so they do not reliably shoot them. A melee kill puts the hero in the explosion in 81% of strong cases (ordinary 95%); median HP lost 8.0. 108 NAO games of 17558 (0.6%) ended in a gas spore explosion.
8. Cockatrice and chickatrice are the passive attackers that still end games. 4.5% of strong games end petrified by a cockatrice or chickatrice (live monster 2.8%, corpse 1.7%), ordinary 3.6%: NOT DIFFERENT; across all NAO games 213 of 17558 (1.2%). Strong players melee the cockatrice in 68% of encounters; the last wield message before the fight shows a weapon in 57% of strong melee fights and an empty hand in 26%; 93% of strong games end wearing gloves. 17 strong games had a delayed-stoning start ("You are slowing down").
9. Lichens and violet fungi have no passive attack (their touch only sticks); strong players melee them in 86% and 90% of encounters.
10. Protection at the end of strong games (dumplogs, 373 games): free action 63%, reflection 82%, cold resistance 97%, poison resistance 96%, telepathy 95%. These are final states, not the state at each encounter.

## Candidate book sentences

- A strong player who hits a floating eye while seeing it is frozen 28% of the time, an ordinary player 63%: reflection turns away 36% of the gazes, free action 10%, and 32% of the exposed fights are fought blind, where the gaze cannot fire.
- Strong players kill 41% of their floating eyes with missiles, wands and spells, ordinary players 67%; the rest mostly die to a single melee blow, which never paralyzes.
- Gas spores are not a ranged-only monster even for strong players: 41% of the ones they kill die at range, 59% in melee, and a melee kill puts the hero in the blast 81% of the time.
- The cockatrice is the passive monster that still ends games: 4.5% of strong games and 3.6% of ordinary games end petrified by one.

## 1. Who meets what, and how early

An encounter is a stretch of play with one species on one level (a gap of 50 turns or a level change ends it) in which the hero saw it: its map letter in the right colour next to the hero (curses and tty) or within 7 squares (tty), or a hero action on it, or its passive effect. Encounters known only from a name in a message are left out. First seen = the first recorded encounter, taken only in games whose recording starts at turn 10 or earlier (strong 202 of 463 games, ordinary 220 of 279), and only among those games that met the species.

| species | strong: games that meet it | ordinary | verdict | strong encounters per 10,000 recorded turns [point, lo, hi] | ordinary | verdict | strong first seen Dlvl median (quartiles), XL median | ordinary |
|---|---|---|---|---|---|---|---|---|
| floating eye | 58.7% (54.5 to 62.9); 272 of 463 | 60.2% (54.8 to 65.1); 168 of 279 | NOT DIFFERENT | [3.0, 2.13, 3.99] | [4.53, 4.0, 5.05] | strong lower | 4 (4.0-5.0), XL 4 | 4.0 (3.0-5.0), XL 4.0 |
| blue jelly | 30.7% (24.8 to 36.2); 142 of 463 | 19.0% (14.7 to 23.0); 53 of 279 | strong higher | [1.06, 0.7, 1.5] | [0.8, 0.54, 1.14] | NOT DIFFERENT | 7 (5.0-8.0), XL 7 | 6.0 (5.0-7.0), XL 6.0 |
| brown mold | 28.9% (24.5 to 33.3); 134 of 463 | 40.9% (35.7 to 46.0); 114 of 279 | strong lower | [0.81, 0.56, 1.18] | [1.87, 1.54, 2.2] | strong lower | 4.0 (3.0-6.0), XL 5.0 | 3.0 (2.0-4.0), XL 3.0 |
| yellow mold | 29.8% (25.1 to 35.0); 138 of 463 | 44.8% (39.6 to 49.6); 125 of 279 | strong lower | [0.83, 0.57, 1.14] | [1.77, 1.52, 2.01] | strong lower | 3.0 (3.0-5.0), XL 4.0 | 3.0 (3.0-4.8), XL 3.0 |
| green mold | 34.8% (30.8 to 39.3); 161 of 463 | 43.4% (37.7 to 48.9); 121 of 279 | NOT DIFFERENT | [1.26, 0.86, 1.89] | [2.85, 2.22, 3.56] | strong lower | 2.0 (1.0-4.0), XL 2.0 | 2 (1.0-3.5), XL 2 |
| red mold | 25.5% (20.7 to 30.3); 118 of 463 | 34.4% (29.6 to 38.8); 96 of 279 | NOT DIFFERENT | [0.6, 0.42, 0.83] | [1.33, 1.14, 1.51] | strong lower | 4.0 (3.0-6.0), XL 5.0 | 3 (2.0-5.0), XL 3 |
| acid blob | 48.4% (42.6 to 54.1); 224 of 463 | 57.3% (51.8 to 62.0); 160 of 279 | NOT DIFFERENT | [1.67, 1.19, 2.32] | [2.85, 2.54, 3.16] | strong lower | 4 (3.0-5.0), XL 4 | 3 (2.0-4.0), XL 3 |
| spotted jelly | 20.7% (16.7 to 24.8); 96 of 463 | 9.3% (6.2 to 12.1); 26 of 279 | strong higher | [0.57, 0.38, 0.81] | [0.28, 0.18, 0.38] | NOT DIFFERENT | 7 (5.0-9.0), XL 9.0 | 7 (6.0-7.5), XL 7 |
| ochre jelly | 38.4% (33.8 to 42.5); 178 of 463 | 5.0% (2.7 to 7.3); 14 of 279 | strong higher | [1.52, 1.07, 2.06] | [0.12, 0.07, 0.19] | strong higher | 9 (7.0-11.5), XL 9.0 | 7.5 (5.5-9.5), XL 8.5 |
| gas spore | 25.1% (20.9 to 28.9); 116 of 463 | 36.2% (31.1 to 40.8); 101 of 279 | strong lower | [0.81, 0.55, 1.17] | [1.34, 1.16, 1.55] | NOT DIFFERENT | 4 (3.0-6.0), XL 5 | 4 (3.0-5.0), XL 4 |
| cockatrice | 50.1% (46.0 to 53.7); 232 of 463 | 13.3% (9.7 to 16.6); 37 of 279 | strong higher | [2.94, 2.08, 4.05] | [0.61, 0.4, 0.86] | strong higher | 8 (5.0-9.5), XL 9.0 | 7 (3.0-8.5), XL 8 |
| chickatrice | 33.3% (29.3 to 37.7); 154 of 463 | 7.2% (4.6 to 9.7); 20 of 279 | strong higher | [1.55, 1.04, 2.33] | [0.43, 0.16, 0.8] | strong higher | 8 (7.0-11.0), XL 9 | 8 (4.5-8.5), XL 7 |
| lichen | 50.5% (44.9 to 56.3); 234 of 463 | 80.3% (76.1 to 84.1); 224 of 279 | strong lower | [2.49, 1.71, 3.36] | [6.51, 6.1, 6.99] | strong lower | 1.0 (1.0-2.0), XL 1.0 | 1.0 (1.0-2.0), XL 1.0 |
| violet fungus | 27.9% (22.9 to 32.8); 129 of 463 | 20.4% (16.5 to 24.2); 57 of 279 | NOT DIFFERENT | [0.8, 0.55, 1.05] | [0.61, 0.48, 0.74] | NOT DIFFERENT | 6 (5.0-8.0), XL 7 | 6.0 (5.0-7.0), XL 6.5 |

Encounters: floating eye strong 1118, ordinary 559; blue jelly strong 395, ordinary 99; brown mold strong 303, ordinary 231; yellow mold strong 311, ordinary 218; green mold strong 471, ordinary 351; red mold strong 224, ordinary 164; acid blob strong 623, ordinary 352; spotted jelly strong 214, ordinary 34; ochre jelly strong 566, ordinary 15; gas spore strong 301, ordinary 165; cockatrice strong 1096, ordinary 75; chickatrice strong 576, ordinary 53; lichen strong 928, ordinary 803; violet fungus strong 297, ordinary 75.

## 2. What the hero did, per encounter

melee = any "You hit/miss/kill" on it; exposed = a melee hit that leaves the passive a chance (alive hit; for acid, stoning and the gas spore also the killing blow); ranged = thrown, fired, zapped or cast (a missile line with a throw, fire, zap or spell prompt in the same or previous turn); left alone = seen, no hero attack, no passive effect (a pet kill is counted here too: see the pet row).

### attacked in melee

| species | strong | ordinary | verdict |
|---|---|---|---|
| floating eye | 39.2% (31.0 to 47.3); 438 of 1118 | 27.0% (22.8 to 31.8); 151 of 559 | NOT DIFFERENT |
| blue jelly | 48.6% (37.3 to 60.0); 192 of 395 | 31.3% (20.6 to 45.8); 31 of 99 | NOT DIFFERENT |
| brown mold | 35.6% (27.5 to 43.6); 108 of 303 | 32.5% (26.4 to 39.7); 75 of 231 | NOT DIFFERENT |
| yellow mold | 60.5% (51.2 to 68.2); 188 of 311 | 63.8% (57.4 to 70.9); 139 of 218 | NOT DIFFERENT |
| green mold | 22.7% (17.2 to 28.9); 107 of 471 | 20.8% (15.0 to 28.0); 73 of 351 | NOT DIFFERENT |
| red mold | 53.6% (46.1 to 61.8); 120 of 224 | 45.1% (36.8 to 53.2); 74 of 164 | NOT DIFFERENT |
| acid blob | 32.9% (26.7 to 39.0); 205 of 623 | 32.7% (27.8 to 38.2); 115 of 352 | NOT DIFFERENT |
| spotted jelly | 32.2% (25.9 to 39.5); 69 of 214 | 26.5% (15.2 to 38.5); 9 of 34 | NOT DIFFERENT |
| ochre jelly | 59.0% (52.9 to 63.9); 334 of 566 | 53.3% (30.8 to 73.3); 8 of 15 | NOT DIFFERENT |
| gas spore | 34.2% (25.5 to 45.3); 103 of 301 | 40.6% (32.9 to 47.9); 67 of 165 | NOT DIFFERENT |
| cockatrice | 67.6% (62.3 to 72.2); 741 of 1096 | 57.3% (44.3 to 71.0); 43 of 75 | NOT DIFFERENT |
| chickatrice | 29.5% (24.1 to 37.2); 170 of 576 | 11.3% (4.0 to 33.3); 6 of 53 | NOT DIFFERENT |
| lichen | 86.0% (81.8 to 89.0); 798 of 928 | 87.4% (84.1 to 90.4); 702 of 803 | NOT DIFFERENT |
| violet fungus | 89.6% (86.7 to 92.2); 266 of 297 | 80.0% (71.8 to 87.3); 60 of 75 | NOT DIFFERENT |

### melee hit that exposes the hero to the passive

| species | strong | ordinary | verdict |
|---|---|---|---|
| floating eye | 15.2% (10.4 to 19.7); 170 of 1118 | 14.0% (11.4 to 16.7); 78 of 559 | NOT DIFFERENT |
| blue jelly | 28.4% (22.2 to 35.5); 112 of 395 | 27.3% (15.7 to 42.5); 27 of 99 | NOT DIFFERENT |
| brown mold | 4.6% (2.4 to 7.3); 14 of 303 | 10.4% (6.6 to 14.2); 24 of 231 | NOT DIFFERENT |
| yellow mold | 10.0% (6.5 to 14.3); 31 of 311 | 16.1% (11.5 to 21.2); 35 of 218 | NOT DIFFERENT |
| green mold | 21.0% (15.3 to 27.4); 99 of 471 | 19.4% (14.0 to 26.3); 68 of 351 | NOT DIFFERENT |
| red mold | 6.2% (3.3 to 8.7); 14 of 224 | 11.6% (7.8 to 15.6); 19 of 164 | NOT DIFFERENT |
| acid blob | 32.3% (26.2 to 38.2); 201 of 623 | 31.2% (26.5 to 36.5); 110 of 352 | NOT DIFFERENT |
| spotted jelly | 32.2% (25.9 to 39.5); 69 of 214 | 26.5% (15.2 to 38.5); 9 of 34 | NOT DIFFERENT |
| ochre jelly | 59.0% (52.9 to 63.9); 334 of 566 | 53.3% (30.8 to 73.3); 8 of 15 | NOT DIFFERENT |
| gas spore | 32.6% (23.9 to 43.4); 98 of 301 | 37.0% (29.1 to 44.2); 61 of 165 | NOT DIFFERENT |
| cockatrice | 67.6% (62.3 to 72.2); 741 of 1096 | 57.3% (44.3 to 71.0); 43 of 75 | NOT DIFFERENT |
| chickatrice | 29.5% (24.1 to 37.2); 170 of 576 | 11.3% (4.0 to 33.3); 6 of 53 | NOT DIFFERENT |
| lichen | 9.1% (7.2 to 11.4); 84 of 928 | 17.7% (14.1 to 21.6); 142 of 803 | strong lower |
| violet fungus | 52.5% (45.3 to 58.2); 156 of 297 | 68.0% (57.7 to 77.6); 51 of 75 | NOT DIFFERENT |

### attacked at range (thrown, fired, zapped, cast)

| species | strong | ordinary | verdict |
|---|---|---|---|
| floating eye | 27.5% (24.4 to 31.2); 308 of 1118 | 41.0% (34.9 to 47.3); 229 of 559 | strong lower |
| blue jelly | 14.9% (10.0 to 20.1); 59 of 395 | 17.2% (10.2 to 27.2); 17 of 99 | NOT DIFFERENT |
| brown mold | 13.9% (9.4 to 18.6); 42 of 303 | 16.5% (11.2 to 22.5); 38 of 231 | NOT DIFFERENT |
| yellow mold | 17.7% (13.1 to 23.6); 55 of 311 | 12.4% (8.6 to 17.0); 27 of 218 | NOT DIFFERENT |
| green mold | 3.2% (1.9 to 4.6); 15 of 471 | 2.8% (1.5 to 4.4); 10 of 351 | NOT DIFFERENT |
| red mold | 20.1% (14.0 to 26.4); 45 of 224 | 25.6% (18.6 to 32.9); 42 of 164 | NOT DIFFERENT |
| acid blob | 7.2% (5.5 to 9.3); 45 of 623 | 15.3% (10.7 to 20.3); 54 of 352 | strong lower |
| spotted jelly | 13.6% (8.1 to 19.5); 29 of 214 | 26.5% (11.1 to 41.9); 9 of 34 | NOT DIFFERENT |
| ochre jelly | 9.9% (6.9 to 12.7); 56 of 566 | 20.0% (5.9 to 38.5); 3 of 15 | NOT DIFFERENT |
| gas spore | 23.6% (17.7 to 29.4); 71 of 301 | 26.7% (19.9 to 34.1); 44 of 165 | NOT DIFFERENT |
| cockatrice | 21.1% (16.3 to 26.1); 231 of 1096 | 21.3% (12.4 to 33.8); 16 of 75 | NOT DIFFERENT |
| chickatrice | 8.0% (5.5 to 10.8); 46 of 576 | 9.4% (2.2 to 27.3); 5 of 53 | NOT DIFFERENT |
| lichen | 4.4% (3.0 to 6.0); 41 of 928 | 4.0% (2.4 to 5.9); 32 of 803 | NOT DIFFERENT |
| violet fungus | 6.4% (4.2 to 8.5); 19 of 297 | 6.7% (2.5 to 12.0); 5 of 75 | NOT DIFFERENT |

### attacked at range and never in melee

| species | strong | ordinary | verdict |
|---|---|---|---|
| floating eye | 23.9% (20.5 to 28.0); 267 of 1118 | 35.6% (29.8 to 41.6); 199 of 559 | strong lower |
| blue jelly | 10.1% (6.4 to 13.9); 40 of 395 | 12.1% (6.5 to 20.3); 12 of 99 | NOT DIFFERENT |
| brown mold | 12.5% (8.3 to 16.9); 38 of 303 | 13.4% (8.8 to 18.7); 31 of 231 | NOT DIFFERENT |
| yellow mold | 16.1% (11.6 to 21.9); 50 of 311 | 9.2% (6.2 to 12.7); 20 of 218 | NOT DIFFERENT |
| green mold | 2.8% (1.6 to 4.1); 13 of 471 | 2.6% (1.3 to 4.0); 9 of 351 | NOT DIFFERENT |
| red mold | 17.4% (12.0 to 22.9); 39 of 224 | 23.8% (17.0 to 31.0); 39 of 164 | NOT DIFFERENT |
| acid blob | 6.9% (5.2 to 9.0); 43 of 623 | 12.8% (8.6 to 17.1); 45 of 352 | NOT DIFFERENT |
| spotted jelly | 9.8% (4.7 to 15.5); 21 of 214 | 14.7% (3.8 to 25.0); 5 of 34 | NOT DIFFERENT |
| ochre jelly | 7.4% (4.8 to 10.1); 42 of 566 | 20.0% (5.9 to 38.5); 3 of 15 | NOT DIFFERENT |
| gas spore | 22.3% (16.3 to 27.8); 67 of 301 | 26.1% (19.4 to 33.3); 43 of 165 | NOT DIFFERENT |
| cockatrice | 16.5% (12.2 to 21.1); 181 of 1096 | 18.7% (10.8 to 30.3); 14 of 75 | NOT DIFFERENT |
| chickatrice | 6.4% (4.5 to 8.8); 37 of 576 | 7.5% (1.1 to 23.1); 4 of 53 | NOT DIFFERENT |
| lichen | 4.2% (3.0 to 5.8); 39 of 928 | 3.7% (2.2 to 5.6); 30 of 803 | NOT DIFFERENT |
| violet fungus | 5.4% (3.2 to 8.0); 16 of 297 | 6.7% (2.5 to 12.0); 5 of 75 | NOT DIFFERENT |

### seen and left alone

| species | strong | ordinary | verdict |
|---|---|---|---|
| floating eye | 36.9% (30.8 to 43.7); 413 of 1118 | 37.4% (30.8 to 43.2); 209 of 559 | NOT DIFFERENT |
| blue jelly | 41.3% (28.0 to 54.8); 163 of 395 | 56.6% (39.7 to 70.8); 56 of 99 | NOT DIFFERENT |
| brown mold | 51.8% (41.5 to 61.5); 157 of 303 | 54.1% (45.3 to 61.8); 125 of 231 | NOT DIFFERENT |
| yellow mold | 23.5% (17.1 to 31.2); 73 of 311 | 27.1% (19.6 to 33.9); 59 of 218 | NOT DIFFERENT |
| green mold | 74.5% (68.1 to 80.5); 351 of 471 | 76.6% (69.0 to 82.8); 269 of 351 | NOT DIFFERENT |
| red mold | 29.0% (20.2 to 37.6); 65 of 224 | 31.1% (23.7 to 38.9); 51 of 164 | NOT DIFFERENT |
| acid blob | 60.2% (53.4 to 66.7); 375 of 623 | 54.5% (48.6 to 60.5); 192 of 352 | NOT DIFFERENT |
| spotted jelly | 57.0% (48.4 to 64.5); 122 of 214 | 58.8% (43.8 to 74.2); 20 of 34 | NOT DIFFERENT |
| ochre jelly | 32.9% (27.7 to 39.3); 186 of 566 | 26.7% (7.1 to 50.0); 4 of 15 | NOT DIFFERENT |
| gas spore | 41.9% (28.8 to 53.1); 126 of 301 | 32.1% (26.1 to 38.9); 53 of 165 | NOT DIFFERENT |
| cockatrice | 15.8% (12.1 to 19.3); 173 of 1096 | 21.3% (7.1 to 35.6); 16 of 75 | NOT DIFFERENT |
| chickatrice | 64.1% (55.5 to 70.2); 369 of 576 | 81.1% (51.5 to 91.9); 43 of 53 | NOT DIFFERENT |
| lichen | 9.8% (6.9 to 13.9); 91 of 928 | 8.8% (6.3 to 11.5); 71 of 803 | NOT DIFFERENT |
| violet fungus | 5.1% (3.3 to 6.9); 15 of 297 | 13.3% (7.1 to 20.7); 10 of 75 | strong lower |

### killed by the hero

| species | strong | ordinary | verdict |
|---|---|---|---|
| floating eye | 60.3% (53.6 to 66.5); 674 of 1118 | 56.4% (50.4 to 62.9); 315 of 559 | NOT DIFFERENT |
| blue jelly | 54.7% (41.8 to 67.9); 216 of 395 | 36.4% (24.6 to 52.5); 36 of 99 | NOT DIFFERENT |
| brown mold | 46.5% (37.1 to 56.7); 141 of 303 | 42.0% (34.8 to 51.3); 97 of 231 | NOT DIFFERENT |
| yellow mold | 70.1% (62.7 to 76.6); 218 of 311 | 63.3% (55.6 to 71.8); 138 of 218 | NOT DIFFERENT |
| green mold | 22.9% (17.4 to 29.7); 108 of 471 | 20.8% (15.3 to 28.2); 73 of 351 | NOT DIFFERENT |
| red mold | 67.9% (59.7 to 76.6); 152 of 224 | 62.8% (54.6 to 70.9); 103 of 164 | NOT DIFFERENT |
| acid blob | 38.8% (32.4 to 45.3); 242 of 623 | 40.6% (34.8 to 46.6); 143 of 352 | NOT DIFFERENT |
| spotted jelly | 40.2% (32.4 to 49.1); 86 of 214 | 32.4% (18.2 to 45.5); 11 of 34 | NOT DIFFERENT |
| ochre jelly | 62.4% (56.1 to 67.4); 353 of 566 | 60.0% (42.1 to 78.6); 9 of 15 | NOT DIFFERENT |
| gas spore | 54.8% (44.0 to 67.5); 165 of 301 | 63.0% (55.7 to 69.4); 104 of 165 | NOT DIFFERENT |
| cockatrice | 81.8% (78.4 to 85.5); 897 of 1096 | 66.7% (54.8 to 82.8); 50 of 75 | NOT DIFFERENT |
| chickatrice | 35.2% (29.1 to 43.4); 203 of 576 | 18.9% (8.1 to 50.0); 10 of 53 | NOT DIFFERENT |
| lichen | 88.3% (84.0 to 91.4); 819 of 928 | 86.4% (82.9 to 89.5); 694 of 803 | NOT DIFFERENT |
| violet fungus | 91.2% (87.7 to 94.2); 271 of 297 | 77.3% (66.7 to 86.6); 58 of 75 | strong higher |

### killed by a pet or another monster only

| species | strong | ordinary | verdict |
|---|---|---|---|
| floating eye | 1.8% (1.1 to 2.6); 20 of 1118 | 2.7% (1.4 to 4.3); 15 of 559 | NOT DIFFERENT |
| blue jelly | 1.0% (0.3 to 1.8); 4 of 395 | 2.0% (0.0 to 4.8); 2 of 99 | NOT DIFFERENT |
| brown mold | 2.6% (1.1 to 4.7); 8 of 303 | 6.5% (4.0 to 9.4); 15 of 231 | NOT DIFFERENT |
| yellow mold | 10.0% (6.9 to 13.3); 31 of 311 | 11.9% (8.1 to 16.4); 26 of 218 | NOT DIFFERENT |
| green mold | 4.0% (2.6 to 5.5); 19 of 471 | 4.6% (3.0 to 6.5); 16 of 351 | NOT DIFFERENT |
| red mold | 6.7% (3.0 to 10.5); 15 of 224 | 7.3% (4.0 to 11.2); 12 of 164 | NOT DIFFERENT |
| acid blob | 6.6% (4.7 to 8.9); 41 of 623 | 9.1% (6.1 to 12.6); 32 of 352 | NOT DIFFERENT |
| spotted jelly | 0.5% (0.0 to 1.4); 1 of 214 | 0.0% (0.0 to 0.0); 0 of 34 | NOT DIFFERENT |
| ochre jelly | 4.2% (2.8 to 6.0); 24 of 566 | 0.0% (0.0 to 0.0); 0 of 15 | strong higher |
| gas spore | 3.0% (1.5 to 4.8); 9 of 301 | 6.1% (3.4 to 9.1); 10 of 165 | NOT DIFFERENT |
| cockatrice | 0.6% (0.2 to 1.1); 7 of 1096 | 0.0% (0.0 to 0.0); 0 of 75 | strong higher |
| chickatrice | 0.2% (0.0 to 0.5); 1 of 576 | 0.0% (0.0 to 0.0); 0 of 53 | NOT DIFFERENT |
| lichen | 6.2% (4.2 to 9.3); 58 of 928 | 8.1% (5.8 to 10.8); 65 of 803 | NOT DIFFERENT |
| violet fungus | 4.7% (2.4 to 7.5); 14 of 297 | 9.3% (4.0 to 16.1); 7 of 75 | NOT DIFFERENT |

### hurt by the passive effect (paralysis, cold, acid, explosion, stun)

| species | strong | ordinary | verdict |
|---|---|---|---|
| floating eye | 2.9% (1.6 to 4.3); 32 of 1118 | 7.5% (5.8 to 9.4); 42 of 559 | strong lower |
| blue jelly | 3.5% (1.8 to 5.5); 14 of 395 | 10.1% (4.4 to 17.0); 10 of 99 | NOT DIFFERENT |
| brown mold | 2.3% (1.0 to 3.9); 7 of 303 | 9.5% (5.6 to 13.6); 22 of 231 | strong lower |
| yellow mold | 9.6% (6.6 to 13.0); 30 of 311 | 22.5% (17.9 to 27.5); 49 of 218 | strong lower |
| green mold | 11.9% (8.5 to 16.0); 56 of 471 | 13.4% (9.0 to 19.1); 47 of 351 | NOT DIFFERENT |
| red mold | 0.0% (0.0 to 0.0); 0 of 224 | 0.0% (0.0 to 0.0); 0 of 164 | NOT DIFFERENT |
| acid blob | 17.8% (14.3 to 20.9); 111 of 623 | 16.8% (12.9 to 20.3); 59 of 352 | NOT DIFFERENT |
| spotted jelly | 24.8% (18.8 to 31.9); 53 of 214 | 20.6% (10.3 to 32.3); 7 of 34 | NOT DIFFERENT |
| ochre jelly | 48.8% (43.4 to 53.8); 276 of 566 | 26.7% (6.7 to 50.0); 4 of 15 | NOT DIFFERENT |
| gas spore | 29.6% (22.3 to 39.5); 89 of 301 | 38.2% (30.7 to 45.8); 63 of 165 | NOT DIFFERENT |
| cockatrice | 0.0% (0.0 to 0.0); 0 of 1096 | 0.0% (0.0 to 0.0); 0 of 75 | NOT DIFFERENT |
| chickatrice | 0.0% (0.0 to 0.0); 0 of 576 | 0.0% (0.0 to 0.0); 0 of 53 | NOT DIFFERENT |
| lichen | 0.0% (0.0 to 0.0); 0 of 928 | 0.0% (0.0 to 0.0); 0 of 803 | NOT DIFFERENT |
| violet fungus | 0.0% (0.0 to 0.0); 0 of 297 | 0.0% (0.0 to 0.0); 0 of 75 | NOT DIFFERENT |

## 3. The cost of a passive hit

Harmful passive events (frozen by a floating eye, "suddenly very cold", acid splash, explosion, stun) among exposed encounters; HP loss is the status-line drop around the message (an upper bound when other monsters hit in the same turn). Death within 50 turns of a harmful passive event (for paralysis, 50 turns after the paralysis ends) is read from the "You die" line in the recording.

| species | cohort | exposed encounters | harmful events (by effect) | share of exposed encounters hurt | exposing blows (alive hits; for acid, stoning and gas spore also the killing blow) | harmful events per exposing blow | HP loss median, mean, max (n) | encounters followed by a death within the window |
|---|---|---|---|---|---|---|---|---|
| floating eye | strong | 170 | 33 {'frozen': 33} | 18.8% (10.8 to 33.9); 32 of 170 | 199 | 16.6% (9.9 to 29.8) | 0, 0.0, 0 (33) | 0 |
| floating eye | ordinary | 78 | 51 {'frozen': 51} | 53.8% (43.7 to 64.8); 42 of 78 | 99 | 51.5% (38.7 to 70.4) | 0, 0.1, 3 (51) | 5 |
| blue jelly | strong | 112 | 18 {'cold': 18} | 10.7% (5.7 to 18.5); 12 of 112 | 160 | 11.2% (5.1 to 19.6) | 14.5, 14.8, 56 (18) | 0 |
| blue jelly | ordinary | 27 | 25 {'cold': 25} | 33.3% (17.4 to 47.4); 9 of 27 | 62 | 40.3% (17.5 to 53.5) | 21, 19.7, 49 (25) | 2 |
| brown mold | strong | 14 | 7 {'cold': 7} | 42.9% (23.1 to 64.3); 6 of 14 | 16 | 43.8% (23.5 to 70.0) | 6, 6.0, 16 (7) | 0 |
| brown mold | ordinary | 24 | 27 {'cold': 27} | 75.0% (62.5 to 88.0); 18 of 24 | 30 | 90.0% (66.7 to 117.4) | 5, 4.9, 17 (27) | 0 |
| yellow mold | strong | 31 | 44 {'stun': 44} | 64.5% (47.8 to 80.6); 20 of 31 | 38 | 115.8% (77.3 to 155.0) | -, -, - (0) | 0 |
| yellow mold | ordinary | 35 | 80 {'stun': 80} | 85.7% (75.7 to 94.1); 30 of 35 | 56 | 142.9% (124.5 to 182.9) | -, -, - (0) | 0 |
| green mold | strong | 99 | 62 {'acid': 62} | 52.5% (42.2 to 63.4); 52 of 99 | 116 | 53.4% (44.3 to 63.1) | 4.0, 3.6, 10 (62) | 0 |
| green mold | ordinary | 68 | 52 {'acid': 52} | 67.6% (57.6 to 77.0); 46 of 68 | 95 | 54.7% (46.2 to 63.2) | 3.0, 3.4, 12 (52) | 0 |
| red mold | strong | 14 | 0 {} | 0.0% (0.0 to 0.0); 0 of 14 | 14 | 0.0% (0.0 to 0.0) | -, -, - (0) | 0 |
| red mold | ordinary | 19 | 0 {} | 0.0% (0.0 to 0.0); 0 of 19 | 20 | 0.0% (0.0 to 0.0) | -, -, - (0) | 0 |
| acid blob | strong | 201 | 130 {'acid': 130} | 52.7% (46.5 to 58.8); 106 of 201 | 226 | 57.5% (51.2 to 65.2) | 3.0, 3.2, 14 (130) | 0 |
| acid blob | ordinary | 110 | 66 {'acid': 66} | 52.7% (44.5 to 60.9); 58 of 110 | 148 | 44.6% (38.6 to 51.8) | 3.0, 3.3, 15 (66) | 0 |
| spotted jelly | strong | 69 | 70 {'acid': 70} | 69.6% (59.6 to 79.1); 48 of 69 | 123 | 56.9% (49.6 to 64.5) | 30.0, 34.2, 99 (70) | 0 |
| spotted jelly | ordinary | 9 | 8 {'acid': 8} | 77.8% (55.6 to 100.0); 7 of 9 | 13 | 61.5% (40.0 to 88.9) | 23.0, 17.8, 28 (8) | 0 |
| ochre jelly | strong | 334 | 403 {'acid': 403} | 80.5% (74.4 to 86.6); 269 of 334 | 716 | 56.3% (52.5 to 60.1) | 14, 15.7, 56 (403) | 2 |
| ochre jelly | ordinary | 8 | 5 {'acid': 5} | 50.0% (14.3 to 80.0); 4 of 8 | 17 | 29.4% (7.1 to 52.4) | 12, 12.6, 20 (5) | 0 |
| gas spore | strong | 98 | 90 {'explosion': 90} | 80.6% (67.4 to 94.7); 79 of 98 | 123 | 73.2% (61.9 to 85.8) | 8.0, 7.2, 24 (90) | 0 |
| gas spore | ordinary | 61 | 65 {'explosion': 65} | 95.1% (90.0 to 100.0); 58 of 61 | 82 | 79.3% (69.1 to 90.9) | 0, 6.1, 21 (65) | 0 |
| cockatrice | strong | 741 | 0 {} | 0.0% (0.0 to 0.0); 0 of 741 | 1571 | 0.0% (0.0 to 0.0) | -, -, - (0) | 0 |
| cockatrice | ordinary | 43 | 0 {} | 0.0% (0.0 to 0.0); 0 of 43 | 97 | 0.0% (0.0 to 0.0) | -, -, - (0) | 0 |
| chickatrice | strong | 170 | 0 {} | 0.0% (0.0 to 0.0); 0 of 170 | 351 | 0.0% (0.0 to 0.0) | -, -, - (0) | 0 |
| chickatrice | ordinary | 6 | 0 {} | 0.0% (0.0 to 0.0); 0 of 6 | 15 | 0.0% (0.0 to 0.0) | -, -, - (0) | 0 |
| lichen | strong | 84 | 0 {} | 0.0% (0.0 to 0.0); 0 of 84 | 93 | 0.0% (0.0 to 0.0) | -, -, - (0) | 0 |
| lichen | ordinary | 142 | 0 {} | 0.0% (0.0 to 0.0); 0 of 142 | 203 | 0.0% (0.0 to 0.0) | -, -, - (0) | 0 |
| violet fungus | strong | 156 | 0 {} | 0.0% (0.0 to 0.0); 0 of 156 | 241 | 0.0% (0.0 to 0.0) | -, -, - (0) | 0 |
| violet fungus | ordinary | 51 | 0 {} | 0.0% (0.0 to 0.0); 0 of 51 | 118 | 0.0% (0.0 to 0.0) | -, -, - (0) | 0 |

## 4. Floating eye

| | strong | ordinary | verdict |
|---|---|---|---|
| encounters | 1118 | 559 | |
| attacked in melee | 39.2% (31.0 to 47.3); 438 of 1118 | 27.0% (22.8 to 31.8); 151 of 559 | NOT DIFFERENT |
| exposed encounters (a melee hit that left the eye alive, or its gaze fired) | 170 | 78 | |
| exposed encounters where every melee blow came while Blind | 32.4% (14.8 to 43.6); 55 of 170 | 14.1% (6.7 to 23.2); 11 of 78 | NOT DIFFERENT |
| sighted exposed: frozen | 27.8% (17.6 to 42.9); 32 of 115 | 62.7% (52.1 to 74.6); 42 of 67 | strong lower |
| sighted exposed: "momentarily stiffen" (free action) | 9.6% (0.9 to 18.3); 11 of 115 | 9.0% (2.5 to 18.2); 6 of 67 | NOT DIFFERENT |
| sighted exposed: gaze reflected | 35.7% (25.4 to 46.5); 41 of 115 | 10.4% (1.6 to 20.3); 7 of 67 | strong higher |
| sighted exposed: nothing happened (the 1/3 miss of the 2/3 gate) | 27.0% (21.5 to 32.2); 31 of 115 | 17.9% (10.1 to 26.6); 12 of 67 | NOT DIFFERENT |
| blind exposed: frozen | 0.0% (0.0 to 0.0); 0 of 55 | 0.0% (0.0 to 0.0); 0 of 11 | NOT DIFFERENT |
| melee encounters ended by a one-blow kill (no alive hit) | 61.9% (56.9 to 69.7); 271 of 438 | 49.7% (40.2 to 58.8); 75 of 151 | NOT DIFFERENT |
| melee encounters with an alive hit | 36.5% (29.2 to 41.4); 160 of 438 | 43.7% (35.4 to 52.6); 66 of 151 | NOT DIFFERENT |
| blind exposed encounters where the eye was still named (telepathy) rather than "it" | 100.0% (100.0 to 100.0); 55 of 55 | 100.0% (100.0 to 100.0); 11 of 11 | NOT DIFFERENT |
| blind exposed encounters with a blindfold or towel put on within 150 turns before | 32 of 55 | 6 of 11 | |
| eyes the hero killed | 674 | 315 | |
| kill in melee, sighted | 45.3% (38.8 to 50.3); 305 of 674 | 27.3% (20.2 to 34.7); 86 of 315 | strong higher |
| kill in melee while Blind | 14.1% (7.2 to 19.3); 95 of 674 | 6.0% (3.0 to 9.6); 19 of 315 | NOT DIFFERENT |
| kill at range | 40.7% (32.8 to 50.3); 274 of 674 | 66.7% (59.2 to 73.9); 210 of 315 | strong lower |
| strong paralysis length in turns (frozen to "You can move again") | n 17, median 94, quartiles [55.5, 167.5], max 235, share over 100 turns 41.2% | | |
| ordinary paralysis length | n 16, median 118.5, quartiles [61.5, 139.75], max 229, share over 100 turns 56.2% | | |

Ranged kill modes: strong {'shoot': 52, 'throw': 74, 'zap': 32, 'fire': 82, 'cast': 34}; ordinary {'fire': 49, 'shoot': 29, 'cast': 81, 'throw': 44, 'zap': 7}. Alive melee hits on eyes: strong 199, ordinary 99; triggers (frozen, stiffen, reflected): strong 93, ordinary 74.

Deaths within 50 turns after a paralysis: strong []; ordinary [{'game': 'schoen', 'dt': 37, 'txt': 'You die...', 'xlog': 'killed by a scorpion'}, {'game': 'baika', 'dt': 30, 'txt': 'You die...', 'xlog': 'killed by a housecat'}, {'game': 'spunkinho', 'dt': 32, 'txt': 'You die...', 'xlog': 'killed by a rock troll'}, {'game': 'TTT5', 'dt': 5, 'txt': 'You die...', 'xlog': 'killed by a wolf'}, {'game': 'Oo007', 'dt': 38, 'txt': 'You die...', 'xlog': 'killed by a killer bee'}].

## 5. Cockatrice and chickatrice

| | strong | ordinary | verdict |
|---|---|---|---|
| encounters | 1672 | 128 | |
| attacked in melee | 54.5% (49.8 to 59.4); 911 of 1672 | 38.3% (30.7 to 48.7); 49 of 128 | strong higher |
| attacked at range only | 13.0% (9.6 to 16.4); 218 of 1672 | 14.1% (7.2 to 23.9); 18 of 128 | NOT DIFFERENT |
| seen and left alone | 32.4% (27.6 to 36.6); 542 of 1672 | 46.1% (28.7 to 57.6); 59 of 128 | NOT DIFFERENT |
| melee: a weapon was the last thing wielded | 57.2% (51.4 to 62.0); 521 of 911 | 55.1% (31.8 to 74.5); 27 of 49 | NOT DIFFERENT |
| melee: empty-handed was the last wield state | 26.0% (20.8 to 30.8); 237 of 911 | 24.5% (10.3 to 42.2); 12 of 49 | NOT DIFFERENT |
| melee: wield state not read | 16.8% (13.2 to 21.7); 153 of 911 | 20.4% (10.4 to 34.1); 10 of 49 | NOT DIFFERENT |
| melee: gloves last seen on | 23.7% (16.8 to 30.1); 216 of 911 | 4.1% (0.0 to 8.2); 2 of 49 | strong higher |
| melee: gloves last seen off | 27.1% (18.2 to 35.1); 247 of 911 | 0.0% (0.0 to 0.0); 0 of 49 | strong higher |
| melee: no glove message before | 49.2% (40.3 to 60.3); 448 of 911 | 95.9% (91.8 to 100.0); 47 of 49 | strong lower |
| melee: empty-handed and gloves not seen on | 18.9% (15.3 to 22.4); 172 of 911 | 22.4% (8.0 to 40.0); 11 of 49 | NOT DIFFERENT |
| melee: while Blind | 5.5% (4.0 to 7.6); 50 of 911 | 2.0% (0.0 to 6.0); 1 of 49 | NOT DIFFERENT |
| melee encounters with a hissing line | 5.9% (4.5 to 7.6); 54 of 911 | 22.4% (12.5 to 31.1); 11 of 49 | strong lower |
| games ending petrified by a live cockatrice or chickatrice (all games) | 2.8% (1.4 to 4.6); 13 of 463 | 1.4% (0.4 to 2.7); 4 of 279 | NOT DIFFERENT |
| games ending petrified by a corpse (touch, wield, taste) | 1.7% (0.8 to 2.8); 8 of 463 | 2.2% (1.0 to 3.6); 6 of 279 | NOT DIFFERENT |
| same, among games that met a cockatrice or chickatrice: live monster | 4.7% (2.4 to 7.5); 12 of 257 | 4.3% (0.0 to 10.0); 2 of 47 | NOT DIFFERENT |
| same: corpse | 1.9% (0.7 to 3.5); 5 of 257 | 2.1% (0.0 to 6.2); 1 of 47 | NOT DIFFERENT |
| games with a delayed-stoning start ("You are slowing down") | 3.7% (2.3 to 5.1); 17 of 463 | 1.4% (0.4 to 2.6); 4 of 279 | NOT DIFFERENT |

Stoning lines: strong {'hissing': 62, 'slowing_down': 21, 'limber': 9, 'turn_to_stone': 18}; ordinary {'hissing': 31, 'slowing_down': 4, 'limber': 3, 'turn_to_stone': 2}.

Hissing lines: strong 62 in 1080 swings, ordinary 31 in 77 swings. Kills by mode: strong {'melee': 859, 'cast': 82, 'throw': 26, 'zap': 26, 'shoot': 43, 'fire': 64}; ordinary {'melee': 41, 'shoot': 5, 'cast': 6, 'zap': 3, 'fire': 2, 'throw': 3}.

## 6. Gas spore

| | strong | ordinary | verdict |
|---|---|---|---|
| encounters | 301 | 165 | |
| killed by the hero | 165 | 104 | |
| hero kills it in melee | 59.4% (50.3 to 68.1); 98 of 165 | 58.7% (47.3 to 68.8); 61 of 104 | NOT DIFFERENT |
| hero kills it at range | 40.6% (31.9 to 49.7); 67 of 165 | 41.3% (31.2 to 52.7); 43 of 104 | NOT DIFFERENT |
| explosion hit the hero (per encounter) | 29.6% (22.3 to 39.5); 89 of 301 | 38.2% (30.7 to 45.8); 63 of 165 | NOT DIFFERENT |
| explosion hit the hero after the hero killed it in melee | 80.6% (67.4 to 94.7); 79 of 98 | 95.1% (90.0 to 100.0); 58 of 61 | NOT DIFFERENT |
| explosion hit the hero when someone else killed it | 3.7% (1.0 to 6.8); 5 of 136 | 3.3% (0.0 to 7.8); 2 of 61 | NOT DIFFERENT |

Ranged kill modes: strong {'shoot': 12, 'fire': 28, 'cast': 14, 'zap': 3, 'throw': 10}; ordinary {'fire': 13, 'cast': 21, 'shoot': 4, 'throw': 5}. Explosions that hit the hero: strong 90 (HP loss [0, 16, 0, 14, 17, 14, 0, 0, 10, 15, 0, 0, 0, 0, 0, 0, 0, 1, 14, 17, 0, 0, 11, 0, 13, 15, 17, 12, 0, 0, 7, 0, 0, 10, 22, 0, 0, 16, 13, 0, 18, 0, 14, 0, 15, 14, 19, 0, 8, 8, 10, 8, 5, 18, 0, 0, 0, 12, 0, 8, 0, 0, 0, 12, 11, 9, 13, 9, 15, 0, 11, 24, 14, 0, 9, 0, 17, 0, 14, 20, 14, 13, 0, 14, 0, 7, 0, 0, 9, 0]), ordinary 65 (HP loss [0, 0, 0, 13, 0, 12, 15, 0, 3, 14, 0, 0, 0, 0, 21, 0, 10, 0, 0, 0, 10, 0, 16, 0, 0, 11, 0, 0, 10, 5, 14, 0, 0, 16, 7, 17, 11, 0, 15, 7, 16, 0, 14, 0, 0, 18, 0, 0, 16, 0, 0, 0, 19, 13, 11, 15, 0, 16, 0, 7, 12, 0, 0, 15, 0]).

## 7. Cold, acid and stun lines and resistance evidence

- strong: cold lines {'blue jelly:cold': 18, 'blue jelly:chill_resisted': 108, 'brown mold:chill_resisted': 8, 'brown mold:cold': 7}; game-wide effect lines {'stiffen_other': 387, 'eye_reflected': 47, 'mild_chill': 118, 'hissing': 62, 'slowing_down': 21, 'limber': 9, 'turn_to_stone': 18, 'stiffen_eye': 13}
- ordinary: cold lines {'blue jelly:chill_resisted': 26, 'blue jelly:cold': 25, 'brown mold:cold': 27, 'brown mold:chill_resisted': 5}; game-wide effect lines {'hissing': 31, 'mild_chill': 31, 'stiffen_other': 3, 'turn_to_stone': 2, 'eye_reflected': 8, 'slowing_down': 4, 'limber': 3, 'stiffen_eye': 15}

## 8. What strong players carry at the end of the game (dumplogs, strong only)

Final attributes and inventory, not the state at the encounter. Games with a dumplog and a final-attributes block: 373.

| | share of games |
|---|---|
| free_action | 62.7% (53.6 to 70.9); 234 of 373 |
| reflection | 81.8% (72.9 to 89.2); 305 of 373 |
| cold_res | 97.1% (95.4 to 98.6); 362 of 373 |
| poison_res | 96.2% (94.4 to 97.8); 359 of 373 |
| telepathy | 94.9% (92.8 to 97.0); 354 of 373 |
| acid_res | 0.8% (0.0 to 1.8); 3 of 373 |
| gloves_worn | 93.3% (90.8 to 95.3); 348 of 373 |
| among games that met a floating eye (n 228): free action 67.1% (55.8 to 76.3); 153 of 228; reflection 81.1% (70.7 to 90.7); 185 of 228; cold resistance 97.8% (95.9 to 99.5); 223 of 228; gloves worn 95.6% (92.9 to 97.7); 218 of 228 | |
| among games that met a blue jelly (n 128): free action 65.6% (51.1 to 77.2); 84 of 128; reflection 75.8% (61.7 to 89.3); 97 of 128; cold resistance 97.7% (95.3 to 99.4); 125 of 128; gloves worn 93.8% (90.2 to 96.6); 120 of 128 | |
| among games that met a cockatrice (n 205): free action 62.9% (52.8 to 71.0); 129 of 205; reflection 82.4% (73.7 to 90.4); 169 of 205; cold resistance 97.1% (94.5 to 99.1); 199 of 205; gloves worn 92.7% (89.7 to 95.2); 190 of 205 | |
| floating eye melee rate, games that ended with free_action: 44.9% (31.7 to 56.8); 289 of 644; without: 32.7% (26.2 to 40.8); 108 of 330 | |
| floating eye melee rate, games that ended with reflection: 35.4% (30.3 to 41.9); 257 of 726; without: 56.5% (31.5 to 67.3); 140 of 248 | |
| floating eye melee rate, games that ended with either: 40.7% (31.1 to 50.2); 388 of 954; without: 45.0% (26.7 to 57.1); 9 of 20 | |

## 9. Deaths

- strong: harmful passive hits 857 {'explosion': 90, 'stun': 44, 'cold': 25, 'acid': 665, 'frozen': 33}; games with one: 47.3% (41.0 to 53.2); 219 of 463; deaths within the window after one: 2 games. Recorded death causes naming a passive monster (xlog, 463 games): {'petrified by a cockatrice corpse': 5, 'petrified by a cockatrice': 9, 'petrified by a chickatrice': 4, 'petrified by touching a cockatrice corpse bare-handed': 2, 'petrified by tasting cockatrice meat': 1}; games ending petrified: 21.
    - {'game': 'Hareimo', 'sp': 'ochre jelly', 'eff': 'acid', 'dt': 7, 'xlog': 'killed by a winged gargoyle', 'role': 'Bar', 'dlvl': 1, 'xl': 30, 'hpf': 0.35}
    - {'game': 'Sathar', 'sp': 'ochre jelly', 'eff': 'acid', 'dt': 2, 'xlog': 'killed by invisible Orcus', 'role': 'Hea', 'dlvl': 40, 'xl': 21, 'hpf': 0.91}
- ordinary: harmful passive hits 379 {'stun': 80, 'acid': 131, 'explosion': 65, 'frozen': 51, 'cold': 52}; games with one: 53.4% (47.7 to 58.5); 149 of 279; deaths within the window after one: 7 games. Recorded death causes naming a passive monster (xlog, 279 games): {'killed by a blue jelly': 3, 'petrified by a cockatrice': 4, 'petrified by touching a cockatrice corpse bare-handed': 3, 'killed by a spotted jelly': 2, 'killed by an ochre jelly': 2, 'petrified by losing gloves while wielding a cockatrice corpse': 1, 'petrified by a cockatrice corpse': 1, 'petrified by a chickatrice corpse': 1}; games ending petrified: 10.
    - {'game': 'Squidlow', 'sp': 'blue jelly', 'eff': 'cold', 'dt': 4, 'xlog': 'killed by a blue jelly', 'role': 'Arc', 'dlvl': 4, 'xl': 7, 'hpf': 0.92}
    - {'game': 'schoen', 'sp': 'floating eye', 'eff': 'frozen', 'dt': 37, 'xlog': 'killed by a scorpion', 'role': 'Val', 'dlvl': 4, 'xl': 10, 'hpf': 0.98}
    - {'game': 'baika', 'sp': 'floating eye', 'eff': 'frozen', 'dt': 30, 'xlog': 'killed by a housecat', 'role': 'Val', 'dlvl': 6, 'xl': 7, 'hpf': 0.74}
    - {'game': 'emmmm', 'sp': 'blue jelly', 'eff': 'cold', 'dt': 0, 'xlog': 'killed by a blue jelly', 'role': 'Mon', 'dlvl': 14, 'xl': 10, 'hpf': 1.0}
    - {'game': 'spunkinho', 'sp': 'floating eye', 'eff': 'frozen', 'dt': 32, 'xlog': 'killed by a rock troll', 'role': 'Ran', 'dlvl': 10, 'xl': 8, 'hpf': 1.0}
    - {'game': 'TTT5', 'sp': 'floating eye', 'eff': 'frozen', 'dt': 5, 'xlog': 'killed by a wolf', 'role': 'Wiz', 'dlvl': 6, 'xl': 8, 'hpf': 0.19}
    - {'game': 'Oo007', 'sp': 'floating eye', 'eff': 'frozen', 'dt': 38, 'xlog': 'killed by a killer bee', 'role': 'Val', 'dlvl': 5, 'xl': 7, 'hpf': 0.85}
- Population, ordinary and strong recorded games above: xlog death lines. Population (all 17558 NAO games of 1,000+ turns from 1410 accounts in the book cohort): {'petrified: live cockatrice or chickatrice': 129, 'killed by gas spore explosion': 108, 'killed by blue jelly': 64, 'killed by brown mold': 59, 'petrified: corpse': 40, 'petrified: touched corpse bare-handed': 33, 'killed by ochre jelly': 29, 'killed by spotted jelly': 21, 'petrified: tasting': 9, 'killed by acid blob': 8, 'killed by green mold': 4, 'killed by red mold': 4, 'killed by violet fungus': 2, 'petrified: wielding corpse, gloves lost': 2}

## C facts (from NetHack 5.0 source)

- floating eye: passive paralysis is d(m_lev+1, 70) turns (damn 0, damd 70); it applies only when the eye is alive after the blow, with probability 2/3 (rn2(3)), when the hero can see the eye (canseemon: a blind hero is safe even with telepathy) and the eye can see (mcansee); reflection, free action and hallucination change the message; without free action the paralysis is -tmp turns, or -127 turns with probability 1/4 when Wis is 12 or less; no cap on tmp in this source (a level 2 eye rolls 3d70, 3 to 210) [nethack-c/upstream/src/uhitm.c:5884-5891 (tmp), 6019 (malive && !mcan && rn2(3)), 6021-6064 (floating eye branch: canseemon 6023, mcansee 6026, frozen and nomul 6040-6042); nethack-c/upstream/include/monsters.h:333-336 (LVL 2, AT_NONE AD_PLYS 0d70)]
- blue jelly: AT_NONE AD_COLD 0d6 so the passive does d(m_lev+1, 6) cold damage, level 4 base so 5d6 at level 4, only while the jelly lives and then with probability 2/3 (same rn2(3) gate); resisted by cold resistance ("You feel a mild chill."); the jelly heals half the damage and splits when its max HP exceeds (m_lev+1)*8 [nethack-c/upstream/src/uhitm.c:6019, 6066-6083; include/monsters.h:591-594]
- brown mold: AT_NONE AD_COLD 0d6, level 1: d(2, 6) cold damage, same alive-only 2/3 gate as the jelly [nethack-c/upstream/include/monsters.h:1623-1626; src/uhitm.c:6019, 6066-6083]
- yellow mold: AT_NONE AD_STUN 0d4: stuns for d(m_lev+1, 4) turns (does not hurt), alive-only 2/3 gate [nethack-c/upstream/include/monsters.h:1632-1635; src/uhitm.c:6085-6088]
- acid blob: AT_NONE AD_ACID 1d8; green mold 0d4 (d(2,4) at level 1); spotted jelly 0d6; ochre jelly 3d6 (also an engulfing acid attack): when the hero hits it (even killing it) there is a 1/2 chance of "You are splashed by the X acid!" damage, none with acid resistance, and a 1/30 chance to corrode armor; the passive also corrodes the weapon through passive_obj [nethack-c/upstream/src/uhitm.c:5906-5932 (AD_ACID case, runs before the alive-only gate at 6019); nethack-c/upstream/include/monsters.h:137-140, 1641-1644, 601-604, 611-614]
- red mold: AT_NONE AD_FIRE 0d4: "You are suddenly very hot!" d(m_lev+1, 4), alive-only 2/3 gate, fire resistance blocks it [nethack-c/upstream/src/uhitm.c:6089-6104; nethack-c/upstream/include/monsters.h:1651-1654]
- gas spore: AT_BOOM AD_PHYS 4d6: it explodes when it dies, from any cause (a pet, a missile, the hero), hurting everything in the 3x3 around it; hero in the blast: "You are caught in the gas spore's explosion!"; a kill at distance 2 or more cannot hurt the hero [nethack-c/upstream/src/mon.c:3199-3233; nethack-c/upstream/src/explode.c:602 ("You are caught in the %s!"), 1019-1062 (mon_explodes); nethack-c/upstream/include/monsters.h:325-328]
- cockatrice and chickatrice: AT_NONE AD_STON passive: hitting with bare hands (no weapon, no gloves) or kicking without boots is instant stoning when the hero lacks stoning resistance; a wielded weapon or gloves protects the hand; wielding any weapon or wearing gloves makes the blow safe (a bare-handed or gloveless blow is stoning); the active touch attack: "You hear the cockatrice's hissing!" with probability 1/3 per touch hit and then delayed stoning with probability 1/10 (always on a new moon) [nethack-c/upstream/src/uhitm.c:5934-5956 (AD_STON passive: needs no weapon, no gloves for AT_WEAP/AT_CLAW), 4226 (hissing), 4245 (rn2(10) or new moon); nethack-c/upstream/include/monsters.h:170-185]
- lichen and violet fungus: AT_TUCH AD_STCK touch attacks that stick to the hero; they have no passive attack (AT_NONE) so hitting them is safe; lichen LVL 0, violet fungus LVL 3 [nethack-c/upstream/include/monsters.h:1614-1617, 1668-1671]

## Caveats

- Recordings are partial and the strong pieces lean to late play, so counts are lower bounds, and per-recorded-turn rates for early monsters (lichen, molds, acid blob) are lower for strong players mostly because their recorded turns are later in the game. First seen depth and XL use only games whose recording starts at turn 10 or earlier.
- Species are recognised by map letter and colour next to the hero (curses and tty) or within 7 squares (tty only), and by the name in messages. A colourless terminal is read as gray: floating eyes there are missed, and a gray e (gas spore) is taken only from tty samples; letters of menus and prompts drawn next to the hero are filtered out of the adjacency sightings but not perfectly. Encounters with no hero action and no colour evidence are not counted, so "left alone" counts only monsters the scan could see. A magenta F is a violet fungus only where a message names one (a shrieker has the same colour).
- An encounter is one species on one level with no more than 50 turns between pieces of evidence: two jellies in one room, or one jelly revisited later, are one or two encounters depending on the gap.
- Melee, ranged and kill modes come from top-line messages and the prompts of the same or previous turn (throw, fire, zap, spell, and a bare direction prompt with no kick). A missile thrown by a monster in the same turn could be read as the hero's. "You hit it" while blind is mapped to the one passive species next to the hero, if exactly one.
- HP lost to a passive hit is the status-line drop around the message (it can include other damage in the same turn, and is 0 for paralysis). Deaths within 50 turns of a passive hit (for paralysis, 50 turns after it ends) are associations read from "You die", not causes; the killer in the xlog is shown for each.
- Protection (free action, reflection, resistances, gloves) is known at the end of the game from the dumplog for strong players only (373 games of 463) and says nothing about the state at the time of an encounter; the time-of-encounter evidence is the message ("momentarily stiffen", "gaze is reflected", "mild chill"). Wield and glove state come from the last wield or glove message in the recording and are unknown for part of the fights.
- The ordinary cohort is games of 5,000+ turns that ended above Dlvl 20 without entering Gehennom; it meets the early species earlier and the deep ones rarely (ochre jelly, cockatrice), so encounter-level comparisons for those species rest on few ordinary encounters (see the n in each cell).
- Death causes from the xlog (killed by a blue jelly, petrified by a cockatrice) are for the recorded cohort games; the population row uses every NAO game of 1,000+ turns in data/xlogfile.nh500 and mixes all skill levels. "Petrified by a cockatrice" covers the hissing touch, delayed stoning and a gloveless or weaponless blow; the xlog line alone does not separate them.
- Gelatinous cubes (passive paralysis) and other passive monsters are not in this scan.