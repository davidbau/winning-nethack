# Where the food comes from: strong players against ordinary players

Tools: `tools/foodsource_scan.py` (scan on minisforum, `nutrition` table from the NetHack 5.0 source) and `tools/foodsource_analyze.py`. Numbers: `data/foodsource-summary.json`, nutrition table `data/foodsource-nutrition.json`.

Cohorts: strong = ascended and near-ascended games of 1,000+ turns, accounts under the book caps (463 games, 200 accounts: 231 ascended, 232 near); ordinary = the ordinary cohort of `data/ordinary-summary.md`, same caps, capped accounts left out of the headline (279 games, 169 accounts; 656 games with the capped accounts kept, used only as a check). Strong games last a median 46,907 turns, ordinary games 7,885. The recordings are partial: 3,725,786 recorded turns of 23,395,118 strong game turns (16%) and 1,233,277 of 2,691,285 ordinary (46%). Every count from messages is a lower bound, so every rate is per 1,000 recorded turns, with the recorded turns of the same games as the denominator. Intervals are 5th to 95th percentiles of 1,000 account resamples. NOT DIFFERENT means the intervals overlap. "early" = game turns 0 to 15,000 only, the stretch where both groups have recordings and where the strong games are not yet in Gehennom or the Planes.

Starvation as a cause of death: strong 0 of 463 games, ordinary 0 of 279. Over every game of 1,000+ turns in the book cohort: 74 of 17558 games (0.42%), 0 of 335 ascensions.


## Findings (numbers are pooled rates per 1,000 recorded turns, strong against ordinary, 5th to 95th percentile of account resamples)

- 1. Stronger combat: SUPPORTED. Hero kills per 1,000 turns, game turns 0 to 15,000: 21.20 (19.82 to 22.73) against 16.14 (14.74 to 17.47), strong higher. Over every recorded turn: 29.79 (21.72 to 40.23) against 16.37 (15.09 to 17.60), strong higher. Edible corpses left by those kills (expected): 8.03 (7.50 to 8.63) against 5.73 (5.21 to 6.21) early, 11.51 (8.35 to 15.44) against 5.83 (5.32 to 6.33) over every turn, strong higher both times.
- 2. More corpses eaten per kill: NOT SUPPORTED. Corpse meals started per 1,000 turns: early 2.98 (2.60 to 3.33) against 2.73 (2.48 to 2.98), NOT DIFFERENT; every turn 1.98 (1.33 to 2.77) against 2.70 (2.42 to 2.94), NOT DIFFERENT. Per hero kill: early 0.14 against 0.17 (NOT DIFFERENT), every turn 0.066 against 0.165 (strong lower). Per expected edible corpse strong players eat a smaller share (early 0.37 against 0.48; every turn 0.17 against 0.46). The share eaten within 30 turns of the kill is the same (80% against 79%).
- 3. Pets eat less of the hero's food: NOT SUPPORTED as a source. Pets eating food the hero supplied per 1,000 turns: early 0.09 (0.06 to 0.11) against 0.10 (0.07 to 0.14) (NOT DIFFERENT), every turn 0.04 (0.02 to 0.06) against 0.10 (0.07 to 0.13) (strong lower); that is about one item in ten thousand turns, about 2% or less of the nutrition either group eats. Pets eating corpses: 0.36 (0.21 to 0.53) against 0.54 (0.40 to 0.70) (NOT DIFFERENT). Pet presence (swaps) early: 8.90 (7.99 to 10.06) against 9.65 (8.36 to 11.12) (NOT DIFFERENT).
- 4. Food found and picked up: DIFFERENT, the largest gap. Rations, lembas, cram, K- and C-rations picked up: early 2.46 (2.07 to 2.84) against 1.54 (1.37 to 1.73) (strong higher); every turn 3.27 (2.18 to 4.73) against 1.51 (1.33 to 1.71) (strong higher). All food items picked up early: 5.34 (4.62 to 5.94) against 3.19 (2.88 to 3.52) (strong higher). Food rations alone early: 1.85 (1.61 to 2.04) against 1.27 (1.13 to 1.43). Tins early: 0.30 (0.25 to 0.35) against 0.20 (0.16 to 0.23).
- 5. Shops, soldiers, wishes: shop food bought early 0.25 (0.14 to 0.41) against 0.20 (0.13 to 0.28) (NOT DIFFERENT); K- or C-ration picked up within 12 turns of a soldier kill, every turn: 0.21 (0.10 to 0.39) against 0.00 (0.00 to 0.01), in 16% of strong games against 0.7% of ordinary games; food picked up straight after a wish prompt is negligible.
- 6. Wasting less: NOT DIFFERENT on interrupted meals (0.24 against 0.22 per meal). What differs is the state: Hungry or worse 3.0% of tracked turns against 5.8%, Weak or worse 0.2% against 0.9%, Satiated 11.4% against 6.5% (every turn); prayers made while Weak, per prayer: 0.11 against 0.33.
- 7. Hunger drain: strong players pay MORE, not less, for conflict (23% (19 to 27) of games against 1% (0 to 3)) and regeneration (15% (11 to 19) against 1% (0 to 2)), and wear a ring of slow digestion more (18% (14 to 23) against 6% (4 to 9)). Casting (spell menus per 1,000 turns): NOT DIFFERENT.
- 8. Longer games: median 46,907 turns against 7,885, so a strong game eats about six times the food in total; per recorded turn the nutrition eaten is 855.41 (601.99 to 1141.68) against 874.14 (812.09 to 927.42) over every turn (NOT DIFFERENT) and 1025.52 (944.20 to 1099.65) against 878.87 (824.07 to 923.70) early (strong higher).
- 9. Special sources: wraith corpses eaten in 21% of strong games against 3% (a level, no nutrition); giants in 21% against 1%; lizard NOT DIFFERENT; tins opened early 0.18 (0.15 to 0.21) against 0.11 (0.09 to 0.13).
- Nutrition eaten by source, shares (strong against ordinary, every turn): corpses 43.9% / 41.2%; food rations 38.5% / 46.2%; lembas and cram 4.9% / 7.0%; K- and C-rations 6.4% / 0%; fruit and vegetables 4.4% / 3.9%; tins 1.6% / 1.0%; tripe, eggs, meat 0.2% / 0.8%. Game turns 0 to 15,000: corpses 44.4% / 40.7%; food rations 44.3% / 46.4%; lembas and cram 5.3% / 7.2%; K- and C-rations 0.4% / 0%; fruit and vegetables 3.8% / 4.0%; tins 1.4% / 1.0%; tripe, eggs, meat 0.3% / 0.8%.

## 1. Stronger combat


### Kills by the hero and by allies (every recorded turn)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Hero kills ("You kill/destroy ...") | 98% (97 to 99) | 97% (95 to 99) | 32.46 (29.98 to 36.52) | 16.74 (15.25 to 17.93) | 29.79 (21.72 to 40.23) | 16.37 (15.09 to 17.60) | strong higher |
| Kills by pets and allies ("The X is killed!") | 81% (77 to 85) | 86% (83 to 90) | 2.97 (2.36 to 3.54) | 2.73 (2.07 to 3.07) | 3.18 (2.27 to 4.45) | 3.05 (2.57 to 3.58) | NOT DIFFERENT |

### Kills by the hero and by allies (game turns 0 to 15,000)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Hero kills ("You kill/destroy ...") | 98% (96 to 100) | 97% (95 to 99) | 19.34 (18.05 to 21.67) | 16.49 (15.27 to 17.86) | 21.20 (19.82 to 22.73) | 16.14 (14.74 to 17.47) | strong higher |
| Kills by pets and allies ("The X is killed!") | 94% (91 to 97) | 88% (84 to 91) | 2.16 (1.88 to 2.76) | 2.75 (2.11 to 3.06) | 3.27 (2.58 to 3.87) | 3.13 (2.65 to 3.68) | NOT DIFFERENT |

Share of kills that leave a corpse one could eat (expected, from the species of each kill and `corpse_chance` in mon.c: big monsters always, small ones one in two to one in four; `safe` leaves out poisonous, acidic, undead, were, human, domestic, petrifying; `edible` = safe plus poisonous and acidic ones that a resistant player can eat). Species found in the monster table: strong 94.9% of kills, ordinary 96.5%.

| Window | Measure | Strong | Ordinary | Verdict |
|---|---|---|---|---|
| all | Corpses left per kill (any) | 0.45 (0.44 to 0.45) | 0.39 (0.38 to 0.39) | strong higher |
| all | Edible corpses left per kill | 0.39 (0.38 to 0.39) | 0.36 (0.35 to 0.36) | strong higher |
| all | Safe-staple corpses left per kill | 0.31 (0.30 to 0.32) | 0.32 (0.32 to 0.33) | NOT DIFFERENT |
| early | Corpses left per kill (any) | 0.42 (0.41 to 0.42) | 0.38 (0.38 to 0.39) | strong higher |
| early | Edible corpses left per kill | 0.38 (0.38 to 0.38) | 0.35 (0.35 to 0.36) | strong higher |
| early | Safe-staple corpses left per kill | 0.34 (0.33 to 0.34) | 0.32 (0.32 to 0.33) | strong higher |

### Expected edible corpses left (per 1,000 turns) (every recorded turn)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Corpses left, any | 96% (94 to 98) | 95% (93 to 98) | 14.69 (13.21 to 17.35) | 6.28 (5.55 to 6.67) | 13.30 (9.64 to 17.89) | 6.32 (5.76 to 6.85) | strong higher |
| Edible corpses left | 96% (94 to 97) | 95% (92 to 97) | 12.85 (11.68 to 15.09) | 5.58 (5.17 to 6.11) | 11.51 (8.35 to 15.44) | 5.83 (5.32 to 6.33) | strong higher |
| Safe-staple corpses left | 96% (93 to 97) | 95% (92 to 97) | 10.91 (10.01 to 12.05) | 5.13 (4.70 to 5.43) | 9.33 (6.78 to 12.40) | 5.25 (4.79 to 5.67) | strong higher |

### Expected edible corpses left (per 1,000 turns) (game turns 0 to 15,000)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Corpses left, any | 95% (93 to 98) | 95% (92 to 98) | 7.79 (7.14 to 8.62) | 6.15 (5.52 to 6.67) | 8.84 (8.24 to 9.53) | 6.20 (5.63 to 6.73) | strong higher |
| Edible corpses left | 95% (93 to 98) | 95% (92 to 97) | 7.07 (6.59 to 7.83) | 5.57 (5.16 to 6.10) | 8.03 (7.50 to 8.63) | 5.73 (5.21 to 6.21) | strong higher |
| Safe-staple corpses left | 95% (93 to 98) | 94% (92 to 97) | 6.44 (5.99 to 7.20) | 5.06 (4.69 to 5.42) | 7.15 (6.66 to 7.68) | 5.17 (4.70 to 5.60) | strong higher |

## 2. Corpses eaten per kill


### Corpse meals (every recorded turn)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Corpse meals started | 82% (79 to 85) | 90% (87 to 93) | 2.68 (2.43 to 2.94) | 2.71 (2.43 to 2.99) | 1.98 (1.33 to 2.77) | 2.70 (2.42 to 2.94) | NOT DIFFERENT |
| Corpse meals finished | 77% (73 to 81) | 89% (86 to 92) | 2.16 (1.89 to 2.41) | 2.43 (2.24 to 2.73) | 1.64 (1.09 to 2.30) | 2.45 (2.21 to 2.69) | NOT DIFFERENT |
| Eaten within 30 turns of own kill | 79% (76 to 83) | 86% (81 to 90) | 2.20 (1.98 to 2.43) | 2.10 (1.95 to 2.42) | 1.59 (1.06 to 2.20) | 2.13 (1.88 to 2.37) | NOT DIFFERENT |
| Started: safe staples | 80% (77 to 84) | 88% (85 to 92) | 2.52 (2.23 to 2.79) | 2.56 (2.33 to 2.82) | 1.81 (1.20 to 2.54) | 2.56 (2.30 to 2.79) | NOT DIFFERENT |
| Started: poisonous or acidic | 31% (26 to 35) | 27% (22 to 32) | 0.28 (0.24 to 0.34) | 0.26 (0.24 to 0.29) | 0.13 (0.09 to 0.18) | 0.11 (0.08 to 0.14) | NOT DIFFERENT |
| Started: never-eat class (undead, human, were ...) | 13% (8 to 18) | 8% (5 to 10) | 0.13 (0.11 to 0.24) | 0.18 (0.14 to 0.21) | 0.03 (0.02 to 0.05) | 0.03 (0.02 to 0.04) | NOT DIFFERENT |
| Started: species not in table | 3% (2 to 5) | 1% (0 to 2) | 0.11 (0.09 to 0.16) | 0.18 (0.08 to 0.34) | 0.01 (0.00 to 0.01) | 0.00 (0.00 to 0.01) | NOT DIFFERENT |
| Corpses picked up (carried) | 71% (66 to 75) | 67% (62 to 72) | 1.21 (1.03 to 1.34) | 0.80 (0.70 to 0.96) | 1.10 (0.75 to 1.49) | 0.83 (0.72 to 0.96) | NOT DIFFERENT |

### Corpse meals (game turns 0 to 15,000)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Corpse meals started | 94% (91 to 97) | 90% (87 to 93) | 2.91 (2.52 to 3.30) | 2.73 (2.47 to 3.08) | 2.98 (2.60 to 3.33) | 2.73 (2.48 to 2.98) | NOT DIFFERENT |
| Corpse meals finished | 94% (91 to 97) | 89% (86 to 92) | 2.68 (2.36 to 2.95) | 2.52 (2.29 to 2.81) | 2.66 (2.32 to 2.96) | 2.49 (2.25 to 2.72) | NOT DIFFERENT |
| Eaten within 30 turns of own kill | 89% (85 to 93) | 85% (81 to 89) | 2.49 (2.13 to 2.90) | 2.23 (1.96 to 2.53) | 2.33 (2.02 to 2.60) | 2.16 (1.91 to 2.41) | NOT DIFFERENT |
| Started: safe staples | 93% (90 to 96) | 89% (86 to 92) | 2.85 (2.45 to 3.12) | 2.62 (2.42 to 2.84) | 2.80 (2.43 to 3.14) | 2.59 (2.35 to 2.83) | NOT DIFFERENT |
| Started: poisonous or acidic | 35% (29 to 40) | 26% (21 to 31) | 0.20 (0.15 to 0.27) | 0.27 (0.25 to 0.29) | 0.14 (0.11 to 0.17) | 0.11 (0.09 to 0.14) | NOT DIFFERENT |
| Started: never-eat class (undead, human, were ...) | 15% (9 to 20) | 8% (5 to 11) | 0.13 (0.12 to 0.17) | 0.18 (0.14 to 0.21) | 0.04 (0.02 to 0.05) | 0.03 (0.02 to 0.04) | NOT DIFFERENT |
| Started: species not in table | 5% (2 to 7) | 1% (0 to 2) | 0.11 (0.08 to 0.17) | 0.18 (0.08 to 0.34) | 0.01 (0.00 to 0.01) | 0.00 (0.00 to 0.01) | NOT DIFFERENT |
| Corpses picked up (carried) | 87% (82 to 91) | 67% (62 to 72) | 1.21 (1.03 to 1.37) | 0.82 (0.71 to 0.96) | 1.36 (1.14 to 1.55) | 0.83 (0.72 to 0.95) | strong higher |

Ratios (pooled, intervals from account resamples):

| Window | Ratio | Strong | Ordinary | Verdict |
|---|---|---|---|---|
| all | Corpse meals per hero kill | 0.07 (0.05 to 0.08) | 0.17 (0.15 to 0.18) | strong lower |
| all | Corpse meals per expected edible corpse | 0.17 (0.13 to 0.21) | 0.46 (0.41 to 0.51) | strong lower |
| all | Kills eaten within 30 turns, per kill | 0.05 (0.04 to 0.07) | 0.13 (0.12 to 0.14) | strong lower |
| all | Share of corpse meals eaten within 30 turns of own kill | 0.80 (0.78 to 0.83) | 0.79 (0.76 to 0.82) | NOT DIFFERENT |
| early | Corpse meals per hero kill | 0.14 (0.12 to 0.16) | 0.17 (0.15 to 0.18) | NOT DIFFERENT |
| early | Corpse meals per expected edible corpse | 0.37 (0.32 to 0.43) | 0.48 (0.43 to 0.53) | strong lower |
| early | Kills eaten within 30 turns, per kill | 0.11 (0.09 to 0.12) | 0.13 (0.12 to 0.15) | NOT DIFFERENT |
| early | Share of corpse meals eaten within 30 turns of own kill | 0.78 (0.75 to 0.82) | 0.79 (0.76 to 0.82) | NOT DIFFERENT |

### Particular corpses (every recorded turn)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Wraith | 21% (17 to 24) | 3% (1 to 4) | 0.24 (0.16 to 0.34) | 0.11 (0.07 to 0.16) | 0.05 (0.04 to 0.07) | 0.01 (0.00 to 0.01) | strong higher |
| Lichen | 29% (24 to 35) | 52% (46 to 58) | 0.26 (0.21 to 0.35) | 0.40 (0.35 to 0.47) | 0.09 (0.07 to 0.13) | 0.26 (0.23 to 0.30) | strong lower |
| Lizard | 10% (8 to 13) | 9% (6 to 12) | 0.20 (0.12 to 0.34) | 0.17 (0.16 to 0.22) | 0.02 (0.02 to 0.04) | 0.03 (0.02 to 0.04) | NOT DIFFERENT |
| Floating eye | 25% (19 to 30) | 29% (24 to 34) | 0.15 (0.12 to 0.21) | 0.20 (0.18 to 0.22) | 0.05 (0.03 to 0.07) | 0.10 (0.08 to 0.12) | strong lower |
| Stone, hill, fire, frost or storm giant | 21% (17 to 24) | 1% (0 to 2) | 0.27 (0.17 to 0.35) | 1.22 (0.14 to 1.40) | 0.06 (0.04 to 0.08) | 0.00 (0.00 to 0.01) | strong higher |
| Newt | 25% (20 to 30) | 44% (38 to 50) | 0.23 (0.18 to 0.30) | 0.28 (0.25 to 0.32) | 0.06 (0.04 to 0.08) | 0.17 (0.15 to 0.19) | strong lower |
| Jackal | 26% (21 to 31) | 46% (40 to 52) | 0.34 (0.20 to 0.40) | 0.40 (0.38 to 0.49) | 0.07 (0.05 to 0.11) | 0.23 (0.19 to 0.26) | strong lower |

## 3. Pets


### Pet meals and presence (every recorded turn)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Pet eats a corpse | 21% (16 to 26) | 29% (24 to 36) | 1.80 (1.55 to 2.23) | 1.91 (1.67 to 2.06) | 0.36 (0.21 to 0.53) | 0.54 (0.40 to 0.70) | NOT DIFFERENT |
| Pet eats food the hero supplied | 12% (8 to 16) | 18% (14 to 23) | 0.30 (0.21 to 0.41) | 0.46 (0.39 to 0.55) | 0.04 (0.02 to 0.06) | 0.10 (0.07 to 0.13) | strong lower |
| ... of which rations or lembas | 1% (0 to 2) | 1% (0 to 3) | 0.10 (0.03 to 0.14) | 0.33 (0.19 to 0.61) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.01) | NOT DIFFERENT |
| ... of which tripe | 9% (6 to 12) | 12% (9 to 17) | 0.18 (0.15 to 0.24) | 0.39 (0.26 to 0.52) | 0.02 (0.01 to 0.03) | 0.05 (0.04 to 0.07) | strong lower |
| Swaps places with a pet (presence proxy) | 88% (84 to 91) | 88% (85 to 92) | 6.39 (5.64 to 7.34) | 9.98 (8.90 to 11.48) | 4.88 (3.55 to 6.75) | 9.48 (8.22 to 10.96) | strong lower |

### Pet meals and presence (game turns 0 to 15,000)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Pet eats a corpse | 39% (30 to 47) | 30% (25 to 37) | 2.05 (1.78 to 2.52) | 1.90 (1.62 to 2.06) | 0.82 (0.55 to 1.04) | 0.56 (0.42 to 0.70) | NOT DIFFERENT |
| Pet eats food the hero supplied | 24% (17 to 30) | 19% (14 to 24) | 0.31 (0.27 to 0.41) | 0.45 (0.39 to 0.55) | 0.09 (0.06 to 0.11) | 0.10 (0.07 to 0.14) | NOT DIFFERENT |
| ... of which rations or lembas | 1% (0 to 3) | 2% (0 to 3) | 0.12 (0.07 to 0.13) | 0.33 (0.19 to 0.61) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.01) | NOT DIFFERENT |
| ... of which tripe | 18% (14 to 23) | 13% (9 to 17) | 0.23 (0.18 to 0.29) | 0.39 (0.26 to 0.52) | 0.04 (0.03 to 0.05) | 0.06 (0.04 to 0.08) | NOT DIFFERENT |
| Swaps places with a pet (presence proxy) | 96% (94 to 98) | 88% (85 to 92) | 10.52 (8.67 to 11.81) | 10.25 (8.91 to 11.73) | 8.90 (7.99 to 10.06) | 9.65 (8.36 to 11.12) | NOT DIFFERENT |

Food items pets ate (all games): strong {'tripe ration': 69, 'egg': 28, 'carrot': 21, 'apple': 15, 'meatball': 5, 'food ration': 4, 'fortune cookie': 2}; ordinary {'tripe ration': 65, 'egg': 31, 'apple': 9, 'carrot': 8, 'food ration': 4, 'enormous meatball': 1, 'meatball': 1, 'cram ration': 1}.


## 4. Food found and picked up


### Pickups (not in shops; "x - item." lines, so containers and re-pickups after a drop are included) (every recorded turn)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Food items picked up (all kinds) | 91% (88 to 93) | 92% (89 to 94) | 5.07 (4.44 to 5.55) | 3.02 (2.75 to 3.40) | 5.92 (4.12 to 8.22) | 3.14 (2.80 to 3.52) | strong higher |
| Rations, lembas, cram, K and C picked up | 83% (79 to 86) | 86% (82 to 90) | 2.42 (2.15 to 2.65) | 1.38 (1.26 to 1.57) | 3.27 (2.18 to 4.73) | 1.51 (1.33 to 1.71) | strong higher |
| Food rations | 68% (63 to 71) | 81% (76 to 85) | 1.68 (1.50 to 1.82) | 1.20 (1.09 to 1.29) | 1.46 (0.99 to 2.00) | 1.25 (1.10 to 1.41) | NOT DIFFERENT |
| Lembas | 35% (30 to 41) | 23% (19 to 28) | 0.45 (0.36 to 0.65) | 0.31 (0.24 to 0.38) | 0.20 (0.13 to 0.29) | 0.11 (0.09 to 0.14) | NOT DIFFERENT |
| K-rations | 27% (23 to 31) | 1% (0 to 2) | 1.40 (0.96 to 2.11) | 0.17 (0.07 to 0.56) | 0.77 (0.43 to 1.23) | 0.01 (0.00 to 0.01) | strong higher |
| C-rations | 22% (19 to 26) | 1% (0 to 2) | 0.99 (0.65 to 1.43) | 0.11 (0.08 to 0.14) | 0.74 (0.38 to 1.30) | 0.00 (0.00 to 0.01) | strong higher |
| Cram | 22% (17 to 27) | 26% (22 to 31) | 0.33 (0.24 to 0.42) | 0.36 (0.30 to 0.45) | 0.10 (0.06 to 0.16) | 0.14 (0.10 to 0.21) | NOT DIFFERENT |
| Tins | 43% (38 to 49) | 34% (29 to 39) | 0.55 (0.48 to 0.70) | 0.34 (0.27 to 0.39) | 0.49 (0.29 to 0.71) | 0.19 (0.15 to 0.23) | strong higher |
| Tripe | 36% (31 to 41) | 43% (38 to 48) | 0.50 (0.40 to 0.66) | 0.50 (0.43 to 0.58) | 0.30 (0.17 to 0.45) | 0.31 (0.27 to 0.37) | NOT DIFFERENT |
| Eggs | 27% (22 to 31) | 21% (17 to 25) | 0.51 (0.39 to 0.59) | 0.34 (0.31 to 0.42) | 0.18 (0.10 to 0.27) | 0.09 (0.07 to 0.12) | NOT DIFFERENT |
| Fruit, vegetables and the rest | 68% (63 to 72) | 75% (70 to 79) | 1.78 (1.53 to 2.01) | 1.06 (0.99 to 1.21) | 1.66 (1.15 to 2.27) | 1.03 (0.89 to 1.18) | NOT DIFFERENT |
| Food dropped | 42% (35 to 48) | 36% (31 to 42) | 0.96 (0.79 to 1.17) | 0.63 (0.58 to 0.81) | 0.85 (0.55 to 1.23) | 0.53 (0.36 to 0.72) | NOT DIFFERENT |
| Rations picked up minus rations dropped (floor at 0, per game) | 82% (78 to 85) | 82% (77 to 86) | 2.14 (1.96 to 2.47) | 1.28 (1.18 to 1.45) | 2.79 (1.85 to 4.05) | 1.31 (1.16 to 1.48) | strong higher |

### Pickups (not in shops; "x - item." lines, so containers and re-pickups after a drop are included) (game turns 0 to 15,000)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Food items picked up (all kinds) | 99% (97 to 100) | 92% (89 to 95) | 4.21 (3.90 to 4.54) | 3.00 (2.74 to 3.38) | 5.34 (4.62 to 5.94) | 3.19 (2.88 to 3.52) | strong higher |
| Rations, lembas, cram, K and C picked up | 94% (91 to 96) | 87% (83 to 91) | 1.99 (1.85 to 2.11) | 1.39 (1.26 to 1.55) | 2.46 (2.07 to 2.84) | 1.54 (1.37 to 1.73) | strong higher |
| Food rations | 88% (84 to 91) | 81% (77 to 85) | 1.61 (1.44 to 1.78) | 1.20 (1.10 to 1.31) | 1.85 (1.61 to 2.04) | 1.27 (1.13 to 1.43) | strong higher |
| Lembas | 38% (32 to 44) | 23% (18 to 28) | 0.35 (0.27 to 0.40) | 0.31 (0.25 to 0.39) | 0.19 (0.15 to 0.23) | 0.11 (0.09 to 0.14) | strong higher |
| K-rations | 9% (6 to 13) | 1% (0 to 2) | 0.23 (0.20 to 0.43) | 0.17 (0.07 to 0.56) | 0.12 (0.04 to 0.24) | 0.01 (0.00 to 0.01) | strong higher |
| C-rations | 12% (7 to 15) | 1% (0 to 2) | 0.20 (0.15 to 0.20) | 0.11 (0.08 to 0.14) | 0.14 (0.04 to 0.31) | 0.00 (0.00 to 0.01) | strong higher |
| Cram | 36% (29 to 42) | 26% (22 to 31) | 0.35 (0.27 to 0.39) | 0.37 (0.31 to 0.47) | 0.15 (0.12 to 0.19) | 0.15 (0.10 to 0.21) | NOT DIFFERENT |
| Tins | 50% (42 to 57) | 35% (29 to 40) | 0.35 (0.30 to 0.47) | 0.35 (0.28 to 0.39) | 0.30 (0.25 to 0.35) | 0.20 (0.16 to 0.23) | strong higher |
| Tripe | 58% (52 to 63) | 44% (38 to 49) | 0.47 (0.40 to 0.56) | 0.51 (0.42 to 0.57) | 0.47 (0.38 to 0.54) | 0.32 (0.27 to 0.37) | strong higher |
| Eggs | 33% (26 to 38) | 21% (17 to 25) | 0.45 (0.27 to 0.52) | 0.34 (0.29 to 0.40) | 0.17 (0.12 to 0.21) | 0.09 (0.07 to 0.12) | strong higher |
| Fruit, vegetables and the rest | 86% (80 to 90) | 74% (69 to 79) | 1.68 (1.33 to 1.93) | 1.03 (0.94 to 1.18) | 1.90 (1.59 to 2.16) | 1.05 (0.92 to 1.19) | strong higher |
| Food dropped | 57% (48 to 64) | 37% (31 to 43) | 0.83 (0.62 to 1.13) | 0.63 (0.57 to 0.81) | 1.00 (0.71 to 1.29) | 0.52 (0.36 to 0.73) | NOT DIFFERENT |
| Rations picked up minus rations dropped (floor at 0, per game) | 92% (89 to 95) | 82% (78 to 86) | 1.77 (1.61 to 1.91) | 1.31 (1.19 to 1.45) | 2.07 (1.74 to 2.45) | 1.33 (1.19 to 1.49) | strong higher |

## 5. Shops, soldiers, wishes


### Purchases and special sources (every recorded turn)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Food bought | 18% (14 to 22) | 21% (17 to 26) | 0.33 (0.26 to 0.51) | 0.55 (0.41 to 0.66) | 0.10 (0.06 to 0.20) | 0.19 (0.13 to 0.26) | NOT DIFFERENT |
| Rations bought | 10% (7 to 14) | 14% (11 to 18) | 0.20 (0.18 to 0.27) | 0.40 (0.28 to 0.45) | 0.03 (0.02 to 0.06) | 0.10 (0.06 to 0.14) | strong lower |
| Food picked up in shops (unpaid) | 21% (16 to 24) | 28% (23 to 33) | 0.38 (0.29 to 0.55) | 0.61 (0.53 to 0.75) | 0.17 (0.10 to 0.30) | 0.36 (0.23 to 0.53) | NOT DIFFERENT |
| K- or C-ration picked up within 12 turns of a soldier kill | 16% (12 to 19) | 1% (0 to 2) | 0.40 (0.29 to 0.58) | 0.14 (0.08 to 0.20) | 0.21 (0.10 to 0.39) | 0.00 (0.00 to 0.01) | strong higher |
| Food picked up within 3 turns of a wish prompt | 3% (2 to 5) | 0% (0 to 0) | 0.33 (0.27 to 0.68) | - | 0.01 (0.00 to 0.03) | 0.00 (0.00 to 0.00) | strong higher |
| Wish prompts | 32% (28 to 36) | 5% (3 to 7) | 0.73 (0.60 to 1.01) | 0.61 (0.32 to 0.99) | 0.30 (0.20 to 0.47) | 0.07 (0.03 to 0.11) | strong higher |
| Food stolen from you | 3% (2 to 5) | 6% (4 to 8) | 0.12 (0.08 to 0.13) | 0.15 (0.13 to 0.28) | 0.00 (0.00 to 0.01) | 0.01 (0.01 to 0.02) | strong lower |

### Purchases and special sources (game turns 0 to 15,000)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Food bought | 35% (29 to 41) | 22% (17 to 26) | 0.39 (0.30 to 0.50) | 0.55 (0.42 to 0.66) | 0.25 (0.14 to 0.41) | 0.20 (0.13 to 0.28) | NOT DIFFERENT |
| Rations bought | 20% (14 to 24) | 15% (11 to 18) | 0.21 (0.18 to 0.29) | 0.42 (0.28 to 0.49) | 0.08 (0.05 to 0.11) | 0.10 (0.06 to 0.15) | NOT DIFFERENT |
| Food picked up in shops (unpaid) | 41% (34 to 47) | 28% (24 to 34) | 0.43 (0.33 to 0.60) | 0.61 (0.53 to 0.77) | 0.40 (0.24 to 0.63) | 0.37 (0.24 to 0.54) | NOT DIFFERENT |
| K- or C-ration picked up within 12 turns of a soldier kill | 9% (5 to 13) | 1% (0 to 2) | 0.13 (0.13 to 0.28) | 0.14 (0.08 to 0.20) | 0.05 (0.03 to 0.08) | 0.00 (0.00 to 0.01) | strong higher |
| Food picked up within 3 turns of a wish prompt | 0% (0 to 1) | 0% (0 to 0) | 0.14 (0.14 to 0.14) | - | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | NOT DIFFERENT |
| Wish prompts | 14% (10 to 18) | 5% (3 to 7) | 0.55 (0.36 to 0.69) | 0.61 (0.32 to 1.17) | 0.18 (0.09 to 0.29) | 0.07 (0.03 to 0.11) | NOT DIFFERENT |
| Food stolen from you | 6% (4 to 9) | 6% (4 to 8) | 0.12 (0.08 to 0.13) | 0.16 (0.14 to 0.28) | 0.01 (0.01 to 0.01) | 0.01 (0.01 to 0.02) | NOT DIFFERENT |

## 6. Waste, hunger time, prayers


### Interrupted and bad meals (every recorded turn)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| You stop eating | 66% (62 to 71) | 62% (57 to 67) | 0.98 (0.84 to 1.10) | 0.79 (0.67 to 1.00) | 0.68 (0.49 to 0.94) | 0.77 (0.66 to 0.88) | NOT DIFFERENT |
| You're having a hard time getting all of it down | 26% (22 to 30) | 10% (7 to 14) | 0.25 (0.22 to 0.32) | 0.36 (0.24 to 0.45) | 0.08 (0.06 to 0.11) | 0.05 (0.03 to 0.07) | NOT DIFFERENT |
| Choke | 2% (1 to 4) | 0% (0 to 1) | 0.93 (0.55 to 6.21) | 0.16 (0.16 to 0.16) | 0.00 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | NOT DIFFERENT |
| Vomit | 6% (4 to 8) | 9% (6 to 12) | 0.12 (0.07 to 0.18) | 0.20 (0.16 to 0.31) | 0.01 (0.01 to 0.01) | 0.02 (0.01 to 0.03) | NOT DIFFERENT |
| Rotten food | 68% (64 to 72) | 70% (65 to 75) | 0.67 (0.63 to 0.71) | 0.60 (0.53 to 0.65) | 0.44 (0.31 to 0.60) | 0.56 (0.50 to 0.61) | NOT DIFFERENT |
| Tins opened | 36% (30 to 42) | 27% (23 to 32) | 0.32 (0.27 to 0.42) | 0.28 (0.21 to 0.33) | 0.18 (0.12 to 0.24) | 0.11 (0.09 to 0.13) | NOT DIFFERENT |
| Hungry messages | 77% (73 to 82) | 82% (78 to 86) | 1.36 (1.25 to 1.52) | 1.23 (1.14 to 1.27) | 1.03 (0.73 to 1.37) | 1.18 (1.07 to 1.29) | NOT DIFFERENT |
| Weak messages | 29% (24 to 34) | 44% (38 to 50) | 0.39 (0.33 to 0.46) | 0.55 (0.46 to 0.66) | 0.13 (0.08 to 0.19) | 0.36 (0.27 to 0.46) | strong lower |
| Faint messages | 5% (3 to 7) | 15% (11 to 20) | 0.25 (0.17 to 0.42) | 0.38 (0.32 to 0.50) | 0.01 (0.01 to 0.03) | 0.14 (0.07 to 0.24) | strong lower |
| Prayers | 37% (31 to 42) | 50% (43 to 55) | 0.30 (0.19 to 0.37) | 0.36 (0.32 to 0.41) | 0.12 (0.08 to 0.18) | 0.23 (0.20 to 0.25) | strong lower |
| Prayers while Weak or Fainting | 6% (4 to 9) | 18% (13 to 22) | 0.19 (0.10 to 0.41) | 0.39 (0.32 to 0.46) | 0.01 (0.01 to 0.02) | 0.07 (0.05 to 0.09) | strong lower |

### Interrupted and bad meals (game turns 0 to 15,000)

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| You stop eating | 71% (66 to 77) | 62% (56 to 66) | 0.82 (0.67 to 0.93) | 0.80 (0.68 to 1.00) | 0.78 (0.70 to 0.89) | 0.76 (0.65 to 0.86) | NOT DIFFERENT |
| You're having a hard time getting all of it down | 18% (13 to 22) | 9% (6 to 13) | 0.13 (0.10 to 0.18) | 0.37 (0.27 to 0.45) | 0.04 (0.03 to 0.06) | 0.04 (0.02 to 0.07) | NOT DIFFERENT |
| Choke | 0% (0 to 0) | 0% (0 to 1) | - | 0.16 (0.16 to 0.16) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | NOT DIFFERENT |
| Vomit | 12% (8 to 15) | 9% (6 to 11) | 0.12 (0.07 to 0.17) | 0.19 (0.16 to 0.26) | 0.02 (0.01 to 0.03) | 0.02 (0.01 to 0.03) | NOT DIFFERENT |
| Rotten food | 81% (76 to 85) | 70% (65 to 75) | 0.63 (0.57 to 0.69) | 0.60 (0.53 to 0.65) | 0.60 (0.53 to 0.66) | 0.56 (0.50 to 0.62) | NOT DIFFERENT |
| Tins opened | 49% (40 to 57) | 28% (23 to 32) | 0.22 (0.20 to 0.33) | 0.28 (0.22 to 0.34) | 0.18 (0.15 to 0.21) | 0.11 (0.09 to 0.13) | strong higher |
| Hungry messages | 89% (85 to 93) | 83% (79 to 87) | 1.25 (1.16 to 1.33) | 1.22 (1.13 to 1.27) | 1.24 (1.12 to 1.33) | 1.20 (1.10 to 1.31) | NOT DIFFERENT |
| Weak messages | 38% (30 to 46) | 45% (38 to 51) | 0.40 (0.32 to 0.46) | 0.55 (0.46 to 0.64) | 0.20 (0.15 to 0.26) | 0.37 (0.28 to 0.47) | strong lower |
| Faint messages | 8% (5 to 12) | 16% (12 to 20) | 0.28 (0.21 to 0.43) | 0.38 (0.32 to 0.52) | 0.03 (0.01 to 0.05) | 0.14 (0.07 to 0.25) | strong lower |
| Prayers | 54% (47 to 60) | 51% (45 to 56) | 0.25 (0.20 to 0.35) | 0.37 (0.31 to 0.41) | 0.17 (0.14 to 0.21) | 0.23 (0.20 to 0.26) | NOT DIFFERENT |
| Prayers while Weak or Fainting | 13% (9 to 18) | 18% (14 to 23) | 0.20 (0.12 to 0.41) | 0.39 (0.34 to 0.46) | 0.03 (0.02 to 0.04) | 0.08 (0.05 to 0.10) | strong lower |

Time in each hunger state, as a share of tracked turns (status line):

| Window | State | Strong | Ordinary | Verdict |
|---|---|---|---|---|
| all | Not hungry | 85.6 (83.5 to 87.6)% | 87.7 (86.0 to 89.4)% | NOT DIFFERENT |
| all | Satiated | 11.4 (9.6 to 13.6)% | 6.5 (4.6 to 8.3)% | strong higher |
| all | Hungry or worse | 3.0 (2.5 to 3.4)% | 5.8 (5.0 to 6.8)% | strong lower |
| all | Weak or worse | 0.2 (0.1 to 0.2)% | 0.9 (0.6 to 1.2)% | strong lower |
| early | Not hungry | 88.8 (87.3 to 90.1)% | 87.9 (86.0 to 89.7)% | NOT DIFFERENT |
| early | Satiated | 7.6 (6.2 to 9.2)% | 6.2 (4.4 to 8.3)% | NOT DIFFERENT |
| early | Hungry or worse | 3.6 (3.0 to 4.1)% | 5.9 (5.0 to 6.8)% | strong lower |
| early | Weak or worse | 0.3 (0.2 to 0.4)% | 0.9 (0.6 to 1.2)% | strong lower |

Per meal and per prayer:

| Window | Ratio | Strong | Ordinary | Verdict |
|---|---|---|---|---|
| all | Interrupted meals per meal | 0.24 (0.22 to 0.28) | 0.22 (0.20 to 0.24) | NOT DIFFERENT |
| all | Too-full warnings per meal | 0.03 (0.02 to 0.04) | 0.01 (0.01 to 0.02) | strong higher |
| all | Prayers made while Weak, per prayer | 0.11 (0.07 to 0.17) | 0.33 (0.25 to 0.40) | strong lower |
| early | Interrupted meals per meal | 0.20 (0.18 to 0.23) | 0.21 (0.19 to 0.24) | NOT DIFFERENT |
| early | Too-full warnings per meal | 0.01 (0.01 to 0.01) | 0.01 (0.01 to 0.02) | NOT DIFFERENT |
| early | Prayers made while Weak, per prayer | 0.18 (0.12 to 0.25) | 0.33 (0.25 to 0.42) | strong lower |

## 7. Hunger drain: rings, amulets and spells

Share of games in which a ring was seen put on or worn (message "x - a ring of NAME (on left hand)" or "You were wearing a ring of NAME", i.e. only identified rings; intervals from account resamples):

| Ring | Strong | Ordinary | Verdict | Strong, well-covered games | Ordinary, well-covered games | Verdict |
|---|---|---|---|---|---|---|
| slow digestion | 18% (14 to 23) | 6% (4 to 9) | strong higher | 35% (17 to 55) | 6% (2 to 11) | strong higher |
| regeneration | 15% (11 to 19) | 1% (0 to 2) | strong higher | 48% (29 to 67) | 1% (0 to 4) | strong higher |
| hunger | 0% (0 to 1) | 0% (0 to 0) | NOT DIFFERENT | 4% (0 to 14) | 0% (0 to 0) | NOT DIFFERENT |
| conflict | 23% (19 to 27) | 1% (0 to 3) | strong higher | 52% (33 to 68) | 4% (0 to 8) | strong higher |

End-of-game state of strong players from the final inventory screen (no such screens exist for the ordinary games):

| Measure | Ascended | Near-ascended |
|---|---|---|
| games | 231 | 142 |
| slow digestion worn pct | 18.2 | 14.8 |
| slower digestion final attr pct | 19.9 | 17.6 |
| regeneration worn pct | 20.8 | 16.9 |
| hunger ring worn pct | 0.0 | 0.0 |
| conflict worn pct | 37.2 | 13.4 |
| any food pct | 99.1 | 94.4 |
| pct with food ration | 39.8 | 54.2 |
| median food ration | 0 | 1.0 |
| median among with food ration | 4.0 | 5 |
| pct with lembas wafer | 52.8 | 32.4 |
| median lembas wafer | 1 | 0.0 |
| median among with lembas wafer | 3.0 | 2.0 |
| pct with cram ration | 6.9 | 11.3 |
| median cram ration | 0 | 0.0 |
| median among with cram ration | 2.0 | 1.5 |
| pct with K-ration | 51.1 | 41.5 |
| median K-ration | 1 | 0.0 |
| median among with K-ration | 9.0 | 4 |
| pct with C-ration | 17.7 | 35.2 |
| median C-ration | 0 | 0.0 |
| median among with C-ration | 5 | 3.0 |
| pct with tin | 28.6 | 23.2 |
| median tin | 0 | 0.0 |
| median among with tin | 2.0 | 2 |
| pct with tripe ration | 13.9 | 33.1 |
| median tripe ration | 0 | 0.0 |
| median among with tripe ration | 1.0 | 2 |
| median food weight listed | 110 | 100.0 |
| median food nutrition listed | 5600 | 4000.0 |
| median nutrition per weight | 41.4 | 40.0 |
| end hunger | {'Fly': 12, 'Not hungry': 176, 'Satiated': 24, 'Burdened': 6, 'Stressed': 1, 'Hungry': 4, 'Blind': 5, 'Lev': 2, 'TermIll': 1} | {'Fly': 10, 'Burdened': 9, 'Not hungry': 90, 'Stun': 4, 'Deaf': 2, 'Blind': 3, 'Stone': 3, 'Lev': 3, 'Satiated': 11, 'Hungry': 2, 'Conf': 1, 'TermIll': 3, 'Weak': 1} |
| vegetarian text pct | 11.7 | 16.2 |

Spell menus opened (cast attempts; casting costs 2 nutrition per point of Pw, none for a Wizard with Int 17 or more):

| Measure | Strong: games with any | Ordinary: games with any | Strong: median per 1,000 turns, games with any | Ordinary: same | Strong: pooled per 1,000 turns | Ordinary: pooled | Verdict (pooled) |
|---|---|---|---|---|---|---|---|
| Spell menus opened | 42% (35 to 48) | 39% (34 to 46) | 7.68 (5.57 to 11.04) | 8.36 (5.52 to 10.03) | 3.35 (2.03 to 5.64) | 3.88 (2.76 to 5.00) | NOT DIFFERENT |
| Failed casts | 27% (22 to 31) | 14% (11 to 18) | 0.68 (0.54 to 0.88) | 0.66 (0.47 to 1.09) | 0.28 (0.18 to 0.42) | 0.29 (0.13 to 0.50) | NOT DIFFERENT |

Spell menus per 1,000 recorded turns by role: Wizard: strong 6.99 (69 games), ordinary 11.09 (72 games); Priest or Healer: strong 3.77 (43 games), ordinary 3.99 (27 games); other roles: strong 1.35 (351 games), ordinary 0.17 (180 games)

Check on the kill detector: {'games': 373, 'vanquished_per_1000_game_turns_median': 45.53, 'vanquished_per_1000_game_turns_pooled': 46.6, 'message_kills_per_1000_recorded_pooled': 30.63, 'note': 'vanquished counts every kill of the game by anyone (pets included) except genocide; the message count sees only the hero kills in the recorded stretch'}


## 8. Game length and nutrition supply

Median game: strong 46,907 turns, ordinary 7,885 turns (recorded turns, median per game: 2,742 and 3,666). A game 6 times longer has about 6 times the total food eaten; the rates per 1,000 turns below remove that.

Nutrition eaten per 1,000 recorded turns by source (completed meals only: corpse nutrition from monst.c, food from objects.h, a tin counted as 80, partly eaten and abandoned meals not counted; the hero burns 1,000 per 1,000 turns before rings, regeneration, encumbrance and spells):


### Nutrition per 1,000 recorded turns (every recorded turn)

| Source | Strong: pooled | Ordinary: pooled | Verdict | Strong share of nutrition | Ordinary share |
|---|---|---|---|---|---|
| total | 855 (602 to 1142) | 874 (812 to 927) | NOT DIFFERENT |  |  |
| corpses | 376 (241 to 532) | 360 (322 to 398) | NOT DIFFERENT | 43.9% | 41.2% |
| corpses_safe | 353 (226 to 502) | 346 (309 to 383) | NOT DIFFERENT |  |  |
| corpses_resist | 13.73 (9.64 to 19.36) | 7.18 (5.38 to 8.97) | strong higher |  |  |
| corpses_never | 8.39 (4.40 to 13.22) | 6.67 (3.78 to 9.92) | NOT DIFFERENT |  |  |
| food rations | 330 (230 to 445) | 403 (362 to 450) | NOT DIFFERENT | 38.5% | 46.2% |
| lembas and cram | 41.49 (28.80 to 57.99) | 60.81 (49.28 to 73.07) | NOT DIFFERENT | 4.9% | 7.0% |
| K- and C-rations | 54.81 (34.34 to 88.08) | 0.00 (0.00 to 0.00) | strong higher | 6.4% |  |
| fruit and vegetables | 38.02 (26.58 to 54.17) | 34.36 (28.65 to 40.68) | NOT DIFFERENT | 4.4% | 3.9% |
| tripe, eggs, meat | 1.89 (1.14 to 3.13) | 6.60 (4.44 to 9.12) | strong lower | 0.2% | 0.8% |
| tins | 14.06 (9.59 to 19.41) | 8.56 (6.83 to 10.37) | NOT DIFFERENT | 1.6% | 1.0% |

### Nutrition per 1,000 recorded turns (game turns 0 to 15,000)

| Source | Strong: pooled | Ordinary: pooled | Verdict | Strong share of nutrition | Ordinary share |
|---|---|---|---|---|---|
| total | 1026 (944 to 1100) | 879 (824 to 924) | strong higher |  |  |
| corpses | 456 (380 to 526) | 358 (324 to 392) | NOT DIFFERENT | 44.4% | 40.7% |
| corpses_safe | 434 (360 to 501) | 344 (310 to 375) | NOT DIFFERENT |  |  |
| corpses_resist | 12.55 (10.37 to 14.43) | 7.09 (5.37 to 8.87) | strong higher |  |  |
| corpses_never | 9.49 (5.25 to 13.21) | 6.98 (4.04 to 10.24) | NOT DIFFERENT |  |  |
| food rations | 454 (411 to 498) | 408 (367 to 447) | NOT DIFFERENT | 44.3% | 46.4% |
| lembas and cram | 54.14 (39.09 to 68.69) | 63.08 (51.00 to 75.72) | NOT DIFFERENT | 5.3% | 7.2% |
| K- and C-rations | 3.83 (1.45 to 6.01) | 0.00 (0.00 to 0.00) | strong higher | 0.4% |  |
| fruit and vegetables | 39.32 (33.91 to 45.00) | 34.84 (28.85 to 40.72) | NOT DIFFERENT | 3.8% | 4.0% |
| tripe, eggs, meat | 3.24 (2.04 to 4.73) | 6.72 (4.38 to 9.43) | NOT DIFFERENT | 0.3% | 0.8% |
| tins | 14.82 (12.43 to 17.13) | 8.82 (7.06 to 10.75) | strong higher | 1.4% | 1.0% |

### Late game, 30,000 turns and later (strong players; the ordinary cohort has 1 recorded accounts there)

| Measure per 1,000 recorded turns | Strong (225 games, 122 accounts) | Ordinary (1 games, 1 accounts) |
|---|---|---|
| kills | 36.51 (19.09 to 65.95) | 17.91 (17.91 to 17.91) |
| corpse meals started | 1.05 (0.54 to 2.13) | 2.56 (2.56 to 2.56) |
| pickup rations | 3.25 (1.56 to 7.10) | 3.07 (3.07 to 3.07) |
| soldier rations | 0.27 (0.08 to 0.73) | 0.00 (0.00 to 0.00) |
| nutrition total | 668 (348 to 1309) | 1530 (1530 to 1530) |
| nutrition corpses | 265 (136 to 551) | 563 (563 to 563) |
| nutrition KC | 102 (51 to 217) | 0.00 (0.00 to 0.00) |
| nutrition food rations | 218 (108 to 441) | 819 (819 to 819) |
| nutrition lembas cram | 36.66 (17.58 to 76.99) | 0.00 (0.00 to 0.00) |
| time hungry or worse | 0.02 (0.02 to 0.03) | 0.13 (0.13 to 0.13) |
| time satiated | 0.16 (0.12 to 0.20) | 0.00 (0.00 to 0.00) |

Nutrition eaten per 1,000 recorded turns with and without a ring of slow digestion seen on the hero (all turns):

| Cohort | Ring | Games | Accounts | Nutrition per 1,000 turns |
|---|---|---|---|---|
| strong | with slow digestion ring seen | 85 | 52 | 757 (637 to 923) |
| strong | without | 378 | 182 | 881 (569 to 1230) |
| ordinary | with slow digestion ring seen | 17 | 15 | 202 (110 to 351) |
| ordinary | without | 262 | 162 | 941 (911 to 970) |

Role mix: strong {'Wiz': 69, 'Mon': 24, 'Rog': 31, 'Ran': 21, 'Hea': 21, 'Bar': 38, 'Sam': 33, 'Arc': 26, 'Val': 96, 'Kni': 26, 'Tou': 40, 'Pri': 22, 'Cav': 16}; ordinary {'Wiz': 72, 'Tou': 21, 'Bar': 26, 'Arc': 19, 'Ran': 12, 'Val': 56, 'Pri': 17, 'Mon': 10, 'Rog': 19, 'Kni': 6, 'Sam': 7, 'Hea': 10, 'Cav': 4}.

