# Ranged attacks in the early game: summary

Made by `tools/ranged_scan.py` (quadro; reads the rawN and ordinary raw message pieces and the combat scan's tty pieces) and
`tools/ranged_analyze.py` (this file and `data/ranged-summary.json`). Early game = XL under 9 and Dlvl under 10. Strong = ascenders
and near-ascenders, ordinary = the ordinary cohort, games of 1,000+ turns, capped accounts left out. Cells are pooled values with
90% intervals from resampling accounts; "not different" means the intervals overlap. Counts are lower bounds (partial recordings).

## Findings

- Strong players do not throw or fire more than ordinary players: 4.0 actions per 1,000 early turns against 3.9 (intervals 3.1 to 5.2
  and 3.3 to 4.6), 85% of games with any against 81%, 15% of attack actions in both. Missiles make 7% of early kills in both groups.
  The ranged habit belongs to the role: Ranger 14.5 per 1,000 turns, Rogue 9.9, Tourist 6.0, Caveman 4.8, Valkyrie 2.9, Wizard 1.6,
  and strong and ordinary players of the same role match.
- Primary early missile by role (section 4): Ranger arrows from a bow (80% of strong games use them 10+ times), Rogue daggers (71%),
  Tourist darts (63%), Samurai ya (40%), Caveman flint and rocks from the sling (44%), Valkyrie daggers (32%, 78% throw one),
  Wizard daggers (26% throw one, 6% heavily), Archeologist darts. Every multishot arrow line in the strong games (698) is a "You shoot" line:
  none is a "You throw", so no strong player volleyed arrows by hand.
- No missile is a strong-player signature. Daggers (41% of strong games, 42% of ordinary), darts (24% and 29%) and arrows (11% and 9%)
  are used alike. The one missile at 10% or more of strong games that is more common among them is the aklys (11% against 4%, 4%
  after matching the role mix), and the intervals overlap. Within one role the only clear gaps rest on 4 to 7 ordinary games:
  Caveman aklys, Monk darts, Knight daggers and darts.
- Strong players use missiles on monsters that are dangerous to hit: floating eyes are the most common missile kill after gnomes
  (133 early kills), and 19% of strong missile kills are floating eyes, jellies, cockatrices, gas spores or molds (18% for ordinary).
  Strong players kill one of these with a missile in 46% of games against 38% (intervals overlap).
- The aklys is rare and found, never issued: the 5.0 Caveman kit is club, sling, flint and rocks. 13% of strong games show an aklys
  (7 of 16 Caveman games, 13 of 96 Valkyrie), 6% wield it tethered ("tethered to right hand"), 7% throw it, and 6% see "The aklys
  returns to your hand!" 767 times plain and 207 times with a player-given name. It fails to return 10 times in about 980 returns and failures. Throws kill 140
  monsters in 18 strong accounts (floating eye 23, cockatrice 8, blue jelly 6, dwarf 6), against 7 in 4 ordinary accounts.
  Daggers are far commoner: 50% of strong games have a dagger line, 32% throw one, 15% throw 10+; darts 20%, 14%, 8%.
- Daggers: 95% of strong Valkyries and 86% of Rogues hold one in the early game and 78% and 86% throw one; the first throw comes at
  turn 307 (XL 1) for Rogues and turn 1,782 (XL 4) for Valkyries. A Valkyrie throws the dagger with another weapon in hand
  (30 of 32 throwers) and keeps 2 stacks (median); a Rogue keeps 5 stacks, the largest 11 daggers. Wizards find daggers
  (87% show a line) and throw them in 26% of games.
- The ranged habit does not predict getting through the early game. Within role, strong players with 3+ throws per 1,000 early turns
  reach XL 9 in the recording 3 points more often than the rest (interval -11 to +22), ordinary players 1 point (-10 to +10).
  The habit is selection by role (Ranger, Rogue, Tourist 74% to 90%; Healer, Knight, Wizard 8% to 16% in strong games).
- A polearm or grappling hook is applied in 4% of strong early games, 0% of ordinary (6 strong accounts); not different after
  matching the role mix. No hero throws a boulder (only a giant can); cream pies and potions are never thrown by strong players.

## 1. How often: early game (XL under 9 and Dlvl under 10), all roles

Games with 300+ recorded early turns: strong 210 (114 accounts, 1042206 early turns), ordinary 243 (150 accounts, 1053095 early turns).  Cells: pooled value (90% interval by account resampling).

| | strong | ordinary |
|---|---|---|
| throw or fire actions per 1,000 early turns | 4.0 (3.1 to 5.2) | 3.9 (3.3 to 4.6) |
|   by the throw command (t) | 1.4 (1.0 to 2.1) | 1.3 (0.8 to 1.7) |
|   by fire (f, quiver) | 2.6 (1.9 to 3.4) | 2.6 (2.1 to 3.3) |
| hero melee lines per 1,000 early turns | 22.2 (20.3 to 24.9) | 21.7 (19.4 to 23.7) |
| polearm applications per 1,000 early turns | 0.12 (0.02 to 0.26) | 0.00 (0.00 to 0.00) |
| share of games with 1+ throw or fire in the early game | 85% (81% to 88%) | 81% (76% to 85%) |
| share of games with 10+ | 46% (39% to 52%) | 42% (36% to 48%) |
| share of games with 50+ | 10% (6% to 14%) | 10% (7% to 14%) |
| ranged share of attack actions (throw+fire over throw+fire+melee lines) | 15% (13% to 18%) | 15% (13% to 18%) |
| ranged share of combat decisions (a monster adjacent; combat_lib) | 1% (1% to 2%) | 1% (1% to 1%) |
| share of hero kills by missile (combat_lib episodes) | 7% (5% to 10%) | 6% (4% to 9%) |
| share of "You kill" lines by missile (this scan: nearest attack signal) | 7% (5% to 9%) | 7% (5% to 9%) |

## 2. By role: early throws and fires

| role | n strong / ordinary | actions per 1,000 early turns, strong | ordinary | share of games with 10+ actions, strong | ordinary | share of kills by missile, strong | ordinary |
|---|---|---|---|---|---|---|---|
| Archeologist | 11 / 19 | 2.4 (1.2 to 3.7) | 4.1 (2.5 to 5.5) | 55% (20% to 79%) | 37% (17% to 64%) | 2% (0% to 4%) | 3% (2% to 3%) |
| Barbarian | 19 / 18 | 2.0 (0.9 to 3.7) | 1.1 (0.6 to 1.6) | 26% (13% to 40%) | 6% (0% to 14%) | 2% (0% to 5%) | 1% (0% to 1%) |
| Caveman | 9 / 4 | 4.8 (3.1 to 7.0) | - | 78% (50% to 100%) | - | 9% (5% to 15%) | - |
| Healer | 10 / 9 | 1.1 (0.5 to 1.8) | 3.5 (0.3 to 5.5) | 40% (11% to 67%) | 44% (0% to 75%) | 2% (0% to 3%) | 1% (0% to 2%) |
| Knight | 13 / 5 | 1.6 (1.0 to 2.1) | 3.6 (1.0 to 6.8) | 23% (7% to 42%) | 40% (0% to 80%) | 1% (0% to 2%) | 2% (0% to 4%) |
| Monk | 8 / 7 | 2.5 (1.4 to 3.5) | 1.3 (0.7 to 4.1) | 50% (12% to 75%) | 29% (0% to 67%) | 2% (1% to 3%) | 1% (0% to 2%) |
| Priest | 10 / 14 | 8.4 (1.0 to 20.6) | 2.1 (1.1 to 4.0) | 20% (0% to 33%) | 43% (21% to 67%) | 4% (1% to 9%) | 1% (1% to 3%) |
| Ranger | 10 / 11 | 14.5 (9.3 to 18.7) | 14.1 (9.6 to 18.0) | 90% (73% to 100%) | 91% (73% to 100%) | 36% (28% to 47%) | 36% (21% to 51%) |
| Rogue | 14 / 16 | 9.9 (7.3 to 13.8) | 7.8 (5.8 to 10.8) | 71% (50% to 92%) | 88% (71% to 100%) | 28% (22% to 36%) | 25% (20% to 34%) |
| Samurai | 15 / 6 | 3.8 (2.1 to 5.5) | 2.8 (1.6 to 3.5) | 47% (21% to 67%) | 50% (17% to 83%) | 4% (2% to 7%) | 5% (4% to 5%) |
| Tourist | 19 / 21 | 6.0 (3.8 to 9.1) | 5.6 (3.6 to 8.8) | 63% (44% to 78%) | 62% (43% to 78%) | 12% (7% to 20%) | 16% (10% to 25%) |
| Valkyrie | 41 / 45 | 2.9 (2.2 to 3.6) | 3.9 (2.2 to 5.3) | 51% (37% to 65%) | 51% (31% to 68%) | 3% (2% to 4%) | 4% (2% to 6%) |
| Wizard | 31 / 68 | 1.6 (0.8 to 2.5) | 2.1 (1.3 to 3.2) | 19% (9% to 30%) | 24% (15% to 32%) | 2% (1% to 4%) | 2% (1% to 3%) |

## 3. Which missiles (early game; object named in the game text, else the next pickup or the last missile named: see caveats)

Share of games with 1+ early action in the family, and actions per 100 games.  "Ordinary, strong role mix" = ordinary share direct-standardized to the strong role mix (so a role-driven difference does not count).  SURPRISING = strong share at least 10% and the standardized ordinary interval entirely below the strong interval.  "Polearm/grapple applied" counts the prompt "Where do you want to hit?", not a throw.

| missile | strong share of games | ordinary share | ordinary, strong role mix | strong accounts using | strong actions per 100 games | ordinary per 100 | named share of strong actions | flag |
|---|---|---|---|---|---|---|---|---|
| dagger | 41% (35% to 48%) | 42% (35% to 47%) | 38% (33% to 44%) | 59 | 702.4 (497.2 to 942.5) | 691.8 (475.9 to 922.7) | 80% | not different |
| dart | 24% (18% to 30%) | 29% (23% to 34%) | 28% (23% to 34%) | 36 | 464.3 (292.0 to 674.4) | 493.0 (318.0 to 684.1) | 84% | not different |
| arrow | 11% (7% to 14%) | 9% (6% to 12%) | 13% (9% to 17%) | 16 | 408.1 (200.5 to 685.1) | 281.1 (110.5 to 462.9) | 97% | not different |
| spear | 6% (3% to 9%) | 8% (4% to 12%) | 8% (4% to 11%) | 11 | 23.3 (9.4 to 43.1) | 28.0 (11.3 to 46.6) | 41% |  |
| knife | 1% (0% to 3%) | 1% (0% to 2%) | 1% (0% to 3%) | 3 | 2.9 (0.4 to 6.9) | 2.1 (0.4 to 4.2) | 33% |  |
| shuriken | 2% (1% to 4%) | 5% (2% to 7%) | 6% (3% to 9%) | 4 | 10.5 (3.2 to 20.6) | 22.2 (9.1 to 39.3) | 55% |  |
| boomerang | 0% (0% to 0%) | 1% (0% to 3%) | 1% (0% to 2%) | 0 | 0.0 (0.0 to 0.0) | 1.2 (0.0 to 2.5) | - |  |
| aklys | 11% (5% to 18%) | 4% (2% to 6%) | 4% (2% to 7%) | 13 | 147.6 (44.7 to 258.3) | 35.4 (3.4 to 94.6) | 84% | not different |
| flint/rock | 4% (2% to 6%) | 3% (1% to 5%) | 3% (1% to 5%) | 7 | 56.7 (17.4 to 116.1) | 33.7 (6.6 to 68.6) | 85% |  |
| bolt | 2% (1% to 4%) | 2% (0% to 3%) | 2% (0% to 3%) | 5 | 65.2 (12.4 to 133.1) | 9.9 (0.8 to 20.6) | 85% |  |
| axe | 0% (0% to 2%) | 1% (0% to 2%) | 1% (0% to 2%) | 1 | 0.5 (0.0 to 1.5) | 5.3 (0.4 to 11.2) | 100% |  |
| cream pie | 0% (0% to 0%) | 0% (0% to 1%) | 0% (0% to 1%) | 0 | 0.0 (0.0 to 0.0) | 0.4 (0.0 to 1.3) | - |  |
| potion | 0% (0% to 0%) | 1% (0% to 2%) | 1% (0% to 3%) | 0 | 0.0 (0.0 to 0.0) | 1.2 (0.0 to 2.5) | - |  |
| club/mace | 1% (0% to 3%) | 0% (0% to 1%) | 0% (0% to 1%) | 3 | 8.6 (0.4 to 21.8) | 1.2 (0.0 to 3.7) | 83% |  |
| polearm | 0% (0% to 1%) | 0% (0% to 0%) | 0% (0% to 0%) | 1 | 1.4 (0.0 to 4.1) | 0.0 (0.0 to 0.0) | 100% |  |
| sword | 3% (1% to 5%) | 1% (0% to 2%) | 1% (0% to 2%) | 5 | 7.1 (2.0 to 13.7) | 0.8 (0.0 to 2.0) | 67% |  |
| launcher | 2% (0% to 4%) | 0% (0% to 1%) | 0% (0% to 1%) | 4 | 2.9 (0.6 to 5.7) | 1.2 (0.0 to 3.7) | 67% |  |
| other | 1% (0% to 3%) | 2% (0% to 3%) | 1% (0% to 2%) | 3 | 2.4 (0.4 to 5.8) | 3.3 (0.4 to 7.0) | 60% |  |
| polearm/grapple applied | 4% (1% to 6%) | 0% (0% to 1%) | 1% (0% to 4%) | 6 | 57.1 (7.3 to 132.2) | 0.4 (0.0 to 1.2) | - |  |

### Within a role: missiles that 10%+ of strong games use early, strong against ordinary of the same role

| role | missile | strong n | strong share | ordinary n | ordinary share | different |
|---|---|---|---|---|---|---|
| Archeologist | dagger | 11 | 18% (0% to 40%) | 19 | 47% (33% to 67%) | not different |
| Archeologist | dart | 11 | 27% (8% to 50%) | 19 | 47% (27% to 73%) | not different |
| Archeologist | aklys | 11 | 27% (0% to 54%) | 19 | 21% (5% to 39%) | not different |
| Archeologist | other | 11 | 18% (0% to 40%) | 19 | 0% (0% to 0%) | not different |
| Barbarian | dagger | 19 | 21% (6% to 33%) | 18 | 17% (0% to 35%) | not different |
| Barbarian | dart | 19 | 16% (4% to 35%) | 18 | 11% (0% to 20%) | not different |
| Barbarian | aklys | 19 | 11% (0% to 25%) | 18 | 6% (0% to 16%) | not different |
| Caveman | dagger | 9 | 22% (0% to 55%) | 4 | 25% (0% to 50%) | not different |
| Caveman | spear | 9 | 11% (0% to 27%) | 4 | 0% (0% to 0%) | not different |
| Caveman | aklys | 9 | 56% (25% to 82%) | 4 | 0% (0% to 0%) | YES, strong higher |
| Caveman | flint/rock | 9 | 67% (44% to 89%) | 4 | 25% (0% to 50%) | not different |
| Caveman | club/mace | 9 | 11% (0% to 27%) | 4 | 0% (0% to 0%) | not different |
| Healer | dagger | 10 | 30% (11% to 50%) | 9 | 33% (0% to 60%) | not different |
| Healer | dart | 10 | 10% (0% to 27%) | 9 | 44% (14% to 70%) | not different |
| Healer | knife | 10 | 10% (0% to 27%) | 9 | 0% (0% to 0%) | not different |
| Healer | aklys | 10 | 30% (0% to 58%) | 9 | 11% (0% to 38%) | not different |
| Knight | dagger | 13 | 38% (17% to 64%) | 5 | 0% (0% to 0%) | YES, strong higher |
| Knight | dart | 13 | 23% (7% to 45%) | 5 | 0% (0% to 0%) | YES, strong higher |
| Knight | aklys | 13 | 15% (0% to 38%) | 5 | 0% (0% to 0%) | not different |
| Knight | polearm/grapple applied | 13 | 31% (8% to 53%) | 5 | 0% (0% to 0%) | YES, strong higher |
| Monk | dagger | 8 | 62% (38% to 88%) | 7 | 29% (0% to 67%) | not different |
| Monk | dart | 8 | 62% (38% to 88%) | 7 | 0% (0% to 0%) | YES, strong higher |
| Monk | arrow | 8 | 25% (0% to 50%) | 7 | 14% (0% to 38%) | not different |
| Monk | spear | 8 | 12% (0% to 25%) | 7 | 43% (0% to 75%) | not different |
| Monk | shuriken | 8 | 12% (0% to 38%) | 7 | 0% (0% to 0%) | not different |
| Monk | aklys | 8 | 12% (0% to 38%) | 7 | 0% (0% to 0%) | not different |
| Monk | bolt | 8 | 12% (0% to 38%) | 7 | 0% (0% to 0%) | not different |
| Monk | launcher | 8 | 25% (0% to 50%) | 7 | 0% (0% to 0%) | not different |
| Priest | dagger | 10 | 40% (11% to 73%) | 14 | 29% (12% to 50%) | not different |
| Priest | dart | 10 | 40% (17% to 67%) | 14 | 43% (23% to 67%) | not different |
| Priest | arrow | 10 | 10% (0% to 20%) | 14 | 7% (0% to 21%) | not different |
| Priest | aklys | 10 | 20% (0% to 33%) | 14 | 0% (0% to 0%) | not different |
| Priest | bolt | 10 | 10% (0% to 20%) | 14 | 0% (0% to 0%) | not different |
| Ranger | dagger | 10 | 30% (0% to 58%) | 11 | 27% (10% to 45%) | not different |
| Ranger | dart | 10 | 10% (0% to 33%) | 11 | 9% (0% to 25%) | not different |
| Ranger | arrow | 10 | 80% (60% to 100%) | 11 | 82% (56% to 100%) | not different |
| Ranger | spear | 10 | 10% (0% to 20%) | 11 | 0% (0% to 0%) | not different |
| Ranger | knife | 10 | 10% (0% to 25%) | 11 | 9% (0% to 30%) | not different |
| Ranger | bolt | 10 | 10% (0% to 21%) | 11 | 18% (0% to 36%) | not different |
| Ranger | sword | 10 | 10% (0% to 27%) | 11 | 0% (0% to 0%) | not different |
| Rogue | dagger | 14 | 86% (71% to 100%) | 16 | 94% (82% to 100%) | not different |
| Samurai | dagger | 15 | 20% (6% to 36%) | 6 | 17% (0% to 33%) | not different |
| Samurai | dart | 15 | 20% (6% to 40%) | 6 | 17% (0% to 50%) | not different |
| Samurai | arrow | 15 | 67% (43% to 87%) | 6 | 67% (33% to 100%) | not different |
| Samurai | polearm/grapple applied | 15 | 20% (6% to 36%) | 6 | 17% (0% to 50%) | not different |
| Tourist | dagger | 19 | 16% (6% to 27%) | 21 | 29% (13% to 47%) | not different |
| Tourist | dart | 19 | 89% (75% to 100%) | 21 | 86% (70% to 96%) | not different |
| Valkyrie | dagger | 41 | 78% (67% to 87%) | 45 | 60% (44% to 72%) | not different |
| Valkyrie | dart | 41 | 17% (8% to 28%) | 45 | 38% (20% to 52%) | not different |
| Valkyrie | spear | 41 | 17% (6% to 28%) | 45 | 24% (11% to 36%) | not different |
| Wizard | dagger | 31 | 26% (14% to 40%) | 68 | 40% (30% to 51%) | not different |

### Strong players: actions per game by role and missile (early game; roles with 5+ games)

| role | n | dagger | dart | arrow | spear | aklys | flint/rock | bolt | sword |
|---|---|---|---|---|---|---|---|---|---|
| Archeologist | 11 | 1.8 | 9.0 | 0.0 | 0.0 | 5.6 | 0.0 | 0.0 | 0.0 |
| Barbarian | 19 | 3.2 | 0.7 | 0.0 | 0.0 | 1.7 | 0.0 | 0.0 | 0.2 |
| Caveman | 9 | 0.3 | 0.0 | 0.0 | 0.1 | 5.0 | 12.1 | 0.0 | 0.0 |
| Healer | 10 | 1.5 | 0.2 | 0.0 | 0.0 | 5.9 | 0.0 | 0.0 | 0.0 |
| Knight | 13 | 0.8 | 1.7 | 0.3 | 0.0 | 1.8 | 0.7 | 0.0 | 0.0 |
| Monk | 8 | 3.4 | 5.6 | 0.4 | 0.1 | 0.2 | 0.0 | 0.2 | 0.0 |
| Priest | 10 | 19.5 | 2.8 | 0.1 | 0.0 | 2.5 | 0.0 | 1.8 | 0.0 |
| Ranger | 10 | 1.5 | 0.2 | 71.0 | 0.1 | 0.0 | 0.0 | 8.0 | 0.1 |
| Rogue | 14 | 42.5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Samurai | 15 | 0.7 | 4.1 | 9.2 | 0.0 | 0.0 | 0.1 | 0.0 | 0.3 |
| Tourist | 19 | 1.6 | 29.3 | 0.0 | 0.1 | 0.2 | 0.0 | 0.0 | 0.0 |
| Valkyrie | 41 | 10.1 | 2.2 | 0.0 | 1.1 | 0.4 | 0.0 | 0.9 | 0.1 |
| Wizard | 31 | 2.5 | 1.8 | 0.0 | 0.0 | 1.3 | 0.0 | 0.0 | 0.0 |

### What the missile kills are (early game)

Passive-danger species = floating eye, blue jelly, spotted jelly, cockatrice, chickatrice, gas spore, acid blob, brown, yellow, green and red mold (melee against them hurts or kills the hero).

| | strong | ordinary |
|---|---|---|
| share of missile kills that are passive-danger species | 19% (16% to 23%) | 18% (14% to 22%) |
| share of games with a missile kill of one | 46% (40% to 52%) | 38% (32% to 45%) |
| missile kills of passive-danger species per 100 games | 119.5 (96.3 to 143.2) | 82.7 (62.9 to 106.9) |

Most common missile kills (early game), strong: gnome 139, floating eye 133, dwarf 84, gnome lord 64, it 59, jackal 40, wood nymph 29, leprechaun 28, rothe 24, hill orc 24, hobbit 23, gecko 21

Ordinary: gnome 157, floating eye 111, it 60, dwarf 57, jackal 39, gnome lord 32, hill orc 29, hobbit 24, goblin 21, killer bee 21, gas spore 19, rothe 19

## 4. Primary early ranged weapon by role

Primary = the missile family with most early actions among the role's strong games.  "Uses" = 1+ early action, "heavy" = 10+, in the game.

| role | n strong | starting kit (u_init.c) | primary missile | strong uses | strong heavy | ordinary uses (n) | ordinary heavy | 2nd missile (strong uses) |
|---|---|---|---|---|---|---|---|---|
| Archeologist | 11 | none | dart | 27% | 27% | 47% (19) | 16% | aklys (27%) |
| Barbarian | 19 | none | dagger | 21% | 11% | 17% (18) | 0% | aklys (11%) |
| Caveman | 9 | club, sling, flint, rocks | flint/rock | 67% | 44% | 25% (4) | 0% | aklys (56%) |
| Healer | 10 | none | aklys | 30% | 30% | 11% (9) | 0% | dagger (30%) |
| Knight | 13 | none | aklys | 15% | 8% | 0% (5) | 0% | dart (23%) |
| Monk | 8 | none | dart | 62% | 25% | 0% (7) | 0% | dagger (62%) |
| Priest | 10 | none | dagger | 40% | 10% | 29% (14) | 0% | dart (40%) |
| Ranger | 10 | dagger, bow, arrows | arrow | 80% | 80% | 82% (11) | 82% | bolt (10%) |
| Rogue | 14 | daggers (6-15) | dagger | 86% | 71% | 94% (16) | 88% | - |
| Samurai | 15 | katana, short sword, yumi, ya | arrow | 67% | 40% | 67% (6) | 17% | dart (20%) |
| Tourist | 19 | darts (21-40) | dart | 89% | 63% | 86% (21) | 57% | dagger (16%) |
| Valkyrie | 41 | spear, dagger | dagger | 78% | 32% | 60% (45) | 20% | dart (17%) |
| Wizard | 31 | none | dagger | 26% | 6% | 40% (68) | 15% | dart (10%) |

## 5. Ammunition with and without a launcher (multishot lines only: "You shoot N arrows." means a matching launcher is wielded, "You throw N arrows." means not)

The game prints that line only when more than one missile leaves the hand, so single shots are not in this table.

| ammunition | strong shoot lines | strong throw lines | strong games shooting | ordinary shoot lines | ordinary throw lines | ordinary games shooting |
|---|---|---|---|---|---|---|
| arrows (incl. ya) | 698 | 0 | 17 (8%) | 539 | 0 | 13 (5%) |
| darts | 0 | 103 | 0 (0%) | 0 | 79 | 0 (0%) |
| daggers | 0 | 452 | 0 (0%) | 0 | 576 | 0 (0%) |
| flint and rocks (sling) | 50 | 0 | 6 (3%) | 5 | 0 | 1 (0%) |
| gems and gray stones | 0 | 0 | 0 (0%) | 0 | 0 | 0 (0%) |
| spears | 0 | 0 | 0 (0%) | 0 | 0 | 0 (0%) |
| javelins | 0 | 0 | 0 (0%) | 0 | 0 | 0 (0%) |
| shuriken | 0 | 3 | 0 (0%) | 0 | 0 | 0 (0%) |
| crossbow bolts | 55 | 0 | 1 (0%) | 5 | 0 | 1 (0%) |

## 6. The aklys (thonged club), all of each game (not only the early game)

Caveman starting kit in 5.0 has no aklys (club, sling, flint, rocks; u_init.c Cave_man), so every aklys is found.

| | strong | ordinary |
|---|---|---|
| games with an aklys line (pickup, wield or quiver) | 61 (13% of 463) | 47 (17% of 279) |
| games wielding one (inventory line shows "tethered to right hand") | 29 (6% of 463) | 11 (4% of 279) |
| games throwing one | 33 (7% of 463) | 14 (5% of 279) |
| games with "returns to your hand" | 27 (6% of 463) | 10 (4% of 279) |
| games with an aklys line before XL 9 and Dlvl 10 | 47 (10% of 463) | 43 (15% of 279) |
| games throwing one before XL 9 and Dlvl 10 | 24 (5% of 463) | 9 (3% of 279) |
| games that wielded (tethered) and threw one | 27 (6% of 463) | 11 (4% of 279) |
| throw actions with an aklys | 519 | 121 |
| kills by thrown aklys (named or inferred) | 140 | 7 |
| accounts with an aklys line | 37 | 35 |
| accounts throwing one | 21 | 11 |
| accounts with a thrown-aklys kill | 18 | 4 |

Species killed by a thrown aklys (strong): floating eye 23, it 8, cockatrice 8, dwarf 6, blue jelly 6, hill orc 5, mountain nymph 5, hobbit 3, gnome 3, gray ooze 3

Aklys messages seen (strong + ordinary):

- 767 x "The aklys returns to your hand!"
- 149 x "The aklys named +3 returns to your hand!"
- 35 x "The aklys named >= +3 returns to your hand!"
- 16 x "The aklys named uncursed returns to your hand!"
- 10 x "The aklys fails to return!"
- 7 x "The aklys named +4-6 returns to your hand!"
- 3 x "The aklys returns back to you, landing at your feet."
- 2 x "The aklys flies back toward you, hitting your arm!"

Strong games with an aklys line, by role: Archeologist 4/26, Barbarian 8/38, Caveman 7/16, Healer 5/21, Knight 4/26, Monk 2/24, Priest 5/22, Ranger 1/21, Rogue 1/31, Samurai 2/33, Tourist 3/40, Valkyrie 13/96, Wizard 6/69

| comparison (strong, all roles, whole game) | games with a line | wielded | thrown 1+ | thrown 10+ |
|---|---|---|---|---|
| aklys | 13% | 6% | 7% | 4% |
| dagger | 50% | 20% | 32% | 15% |
| dart | 20% | 0% | 14% | 8% |
| spear | 22% | 10% | 6% | 0% |
| javelin | 1% | 0% | 0% | 0% |

## 7. Daggers, by role (strong games; early game; games with 300+ early turns)

Pickup = any dagger inventory line ("x - 3 daggers") before XL 9 and Dlvl 10; for Valkyrie, Rogue and Ranger (daggers in the starting kit) the lines include picking thrown daggers back up.  Stacks = distinct inventory letters carrying a dagger line.  Wielded = a dagger line ending "(weapon in right hand)".  First throw = turn and XL of the first early dagger action.

| role | n | any dagger line | wielded a dagger | threw 1+ | threw 10+ | stacks, median (max seen) | largest stack seen, median | first dagger throw, median turn | median XL | dagger kills share of missile kills | some other weapon (or none) in hand at the first dagger throw |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Archeologist | 11 | 55% | 27% | 18% | 9% | 3 (5) | 1 | 4418 | 6 | 8% | 2 of 2 |
| Barbarian | 19 | 68% | 5% | 21% | 11% | 1 (4) | 1 | 1286 | 4 | 45% | 4 of 4 |
| Caveman | 9 | 67% | 56% | 22% | 0% | 4 (5) | 1 | 2248 | 2 | 2% | 2 of 2 |
| Healer | 10 | 90% | 40% | 30% | 10% | 4 (11) | 1 | 3059 | 4 | 14% | 2 of 3 |
| Knight | 13 | 62% | 31% | 38% | 0% | 2 (6) | 2 | 2450 | 5 | 25% | 5 of 5 |
| Monk | 8 | 75% | 25% | 62% | 12% | 4 (6) | 2 | 1974 | 6 | 50% | 2 of 5 |
| Priest | 10 | 80% | 30% | 40% | 10% | 1 (4) | 1 | 782 | 2 | 48% | 4 of 4 |
| Ranger | 10 | 90% | 90% | 30% | 10% | 2 (20) | 1 | 2105 | 4 | 1% | 1 of 3 |
| Rogue | 14 | 86% | 71% | 86% | 71% | 5 (8) | 11 | 307 | 1 | 100% | 10 of 12 |
| Samurai | 15 | 47% | 20% | 20% | 0% | 3 (5) | 1 | 893 | 4 | 5% | 2 of 3 |
| Tourist | 19 | 58% | 26% | 16% | 5% | 3 (11) | 1 | 5746 | 7 | 1% | 1 of 3 |
| Valkyrie | 41 | 95% | 56% | 78% | 32% | 2 (16) | 2 | 1782 | 4 | 74% | 30 of 32 |
| Wizard | 31 | 87% | 52% | 26% | 6% | 2 (15) | 1 | 2074 | 5 | 72% | 6 of 8 |

## 8. Applied and odd throwables (early game, strong and ordinary)

| | strong, per 100 games | ordinary, per 100 games |
|---|---|---|
| polearm applications ("Where do you want to hit?") | 57.1 (8.3 to 128.3) | 0.4 (0.0 to 1.2) |
| throws of a potion (flask) | 0.0 (0.0 to 0.0) | 1.2 (0.0 to 2.6) |
| boulders thrown | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) |

## 9. Does the ranged habit predict getting through the early game?

Games recorded from the start (first recorded turn 100 or earlier) with 500+ early turns.  Habit = 3 or more early throws or fires per 1,000 early turns (the cohort means are about 4), so a longer recording does not make the habit likelier.  XL 9 and Dlvl 10 = the recording shows them reached.  Both cohorts are games of 5,000+ turns (the ordinary cohort was drawn from such games; the strong games are ascensions and near-ascensions), so lasting 5,000 turns cannot be compared.  A recording that ends before XL 9 understates the outcome, equally for both habits.  Within-role = Mantel-Haenszel weighted difference over roles, interval by account resampling.

| cohort | habit | n | reached XL 9 | reached Dlvl 10 |
|---|---|---|---|---|
| strong | ranged (3+ per 1,000 turns) | 78 | 42% | 45% |
| strong | little or none | 127 | 37% | 42% |
| strong | within-role difference, ranged minus little | | +3 points (-11 to +22) | +2 points (-14 to +20) |
| ordinary | ranged (3+ per 1,000 turns) | 79 | 10% | 11% |
| ordinary | little or none | 129 | 12% | 13% |
| ordinary | within-role difference, ranged minus little | | +1 points (-10 to +10) | +10 points (-3 to +22) |

By role (share of games with the habit, share reaching XL 9, share reaching Dlvl 10):

| role | strong n | habit | XL 9 | Dlvl 10 | ordinary n | habit | XL 9 | Dlvl 10 |
|---|---|---|---|---|---|---|---|---|
| Archeologist | 11 | 18% | 36% | 55% | 15 | 40% | 7% | 0% |
| Barbarian | 18 | 22% | 28% | 39% | 15 | 7% | 20% | 13% |
| Caveman | 9 | 67% | 22% | 44% | 3 | 0% | 0% | 33% |
| Healer | 10 | 10% | 30% | 20% | 8 | 38% | 0% | 0% |
| Knight | 13 | 8% | 23% | 31% | 5 | 40% | 40% | 20% |
| Monk | 8 | 38% | 62% | 75% | 6 | 0% | 33% | 50% |
| Priest | 9 | 22% | 0% | 0% | 12 | 17% | 8% | 17% |
| Ranger | 10 | 90% | 30% | 20% | 9 | 89% | 11% | 0% |
| Rogue | 13 | 77% | 38% | 54% | 14 | 86% | 7% | 0% |
| Samurai | 14 | 43% | 57% | 50% | 5 | 40% | 20% | 0% |
| Tourist | 19 | 74% | 47% | 42% | 18 | 72% | 0% | 6% |
| Valkyrie | 40 | 38% | 55% | 60% | 39 | 44% | 21% | 23% |
| Wizard | 31 | 16% | 35% | 35% | 59 | 22% | 7% | 12% |

## 10. When the first early throw comes (strong, games recorded from the start)

| role | n | share with an early throw | median turn of first | median XL |
|---|---|---|---|---|
| Archeologist | 11 | 73% | 2598 | 4 |
| Barbarian | 19 | 68% | 1205 | 3 |
| Caveman | 9 | 100% | 1201 | 2 |
| Healer | 10 | 80% | 2002 | 2 |
| Knight | 13 | 77% | 1166 | 3 |
| Monk | 8 | 88% | 1298 | 4 |
| Priest | 10 | 90% | 771 | 2 |
| Ranger | 10 | 90% | 694 | 1 |
| Rogue | 13 | 85% | 231 | 1 |
| Samurai | 15 | 87% | 1144 | 4 |
| Tourist | 19 | 100% | 209 | 1 |
| Valkyrie | 40 | 95% | 1424 | 3 |
| Wizard | 31 | 71% | 1574 | 4 |

## Caveats

- Coverage: of 463 strong games only 210 have 300+ recorded early turns (ascender recordings are weighted to late play); ordinary
  243 of 279. Per-role cells hold 8 to 41 strong games and 3 to 68 ordinary games, so role intervals are wide; Ranger n=10, Caveman n=9.
- The game prints "You throw N daggers." only for a multishot; a single throw at nothing prints nothing. Actions are counted from
  the prompts ("What do you want to throw?", "What do you want to fire?") and from a direction prompt followed by a missile line, so a
  quivered single shot that misses everything is not seen.
- The object of a throw is named in the text for 80% of dagger actions, 84% of dart, 97% of arrow, 84% of aklys ("The dagger hits the
  jackal.", "You throw 2 daggers."). A kill by one missile prints only "You kill the X!", so the rest take the next weapon pickup line
  within 40 turns or the last missile named. The first Valkyrie dagger throws are mostly resolved this way.
- The ordinary cohort is games of 5,000+ turns, so ordinary players are already people who got through the early game: "lasting 5,000
  turns" cannot be compared, and the XL 9 and Dlvl 10 shares are limited by recordings that end early.
- "Ranged share of combat decisions" counts only screens with an episode monster adjacent (combat_lib), so shooting from range is
  not in it; use the share of attack actions (throws over throws plus melee lines) instead. The decision and combat_lib kill
  rows use tty pieces only (the combat scan's); every other row uses tty and curses pieces.
- One account makes a large share of some aklys rows ("Prowler": 46 of the 140 aklys kills); the interval resampling counts
  accounts, and accounts are listed next to the counts.
- Wielding is read from inventory lines ("(weapon in right hand)", "(tethered to right hand)") that the game prints when an item is
  picked up, wielded, or merged; the starting weapon is assumed (Ranger dagger; Tourist and Monk none; the rest not a dagger).
- "Where do you want to hit?" is printed for a polearm and for a grappling hook. Aklys lines also match monsters' aklys messages;
  only "returns to your hand" lines (hero's) and the inventory lines count in the aklys rows.
- The brief expected a Caveman to start with an aklys; in 5.0 the Caveman kit has none.

## Source checks (nethack-c/upstream)

| fact | file:line |
|---|---|
| "You shoot N arrows." / "You throw N daggers." printed only when multishot > 1 or a count was given; "shoot" iff ammo_and_launcher | src/dothrow.c:243-246 |
| an aklys returns only when wielded as primary (AutoReturn: W_WEP and AKLYS, Mjollnir for a Valkyrie, or a boomerang) | src/dothrow.c:30-35, 1564 |
| "The aklys returns to your hand!" (rn2(100) and, unimpaired, rn2(100) again: 98% of throws); lands at your feet or hits your arm when impaired or 1% of throws; "The aklys fails to return!" 1% | src/dothrow.c:1710-1748, 1770 |
| thrown at the ceiling: "The aklys hits the ceiling and returns to your hand!" | src/dothrow.c:1585 |
| a wielded aklys is shown "(tethered to right hand)", other weapons "(weapon in right hand)"; a quivered non-ammo weapon "(at the ready)", ammo "(in quiver)" | src/objnam.c:1590-1594, 1627-1645 |
| stack merge on pickup prints "(N in total)" | src/invent.c:2886 |
| aklys unidentified name is "thonged club" | include/objects.h:381-383 |
| Caveman kit: club, sling, flint, rocks, leather armor (no aklys) | src/u_init.c:68-75 |
| Valkyrie kit: +1 spear, dagger, small shield; Ranger: dagger, bow, arrows; Rogue: daggers 6-15; Samurai: ya and yumi; Tourist: darts | src/u_init.c:160-166, 124-130, 133, 142-146, 150-151 |
| the first weapon of a kit is wielded | src/u_init.c:1290-1291 |
| "Where do you want to hit?" for a polearm and a grappling hook | src/apply.c:3275, 3454, 3754 |
| a boulder can be thrown only by a creature that throws rocks | src/dothrow.c:128, 344 |
| a throw prompt: getobj("throw", ...) ; fire: doquiver_core("fire") | src/dothrow.c:371, 550 |

## Candidate book sentences

- Strong players do not throw more than ordinary players: 15% of their attacks are throws or shots, the same as everyone else's,
  and the number depends on the role (Rangers 14 per 1,000 turns, Wizards under 2).
- No missile marks a strong player: daggers, darts and arrows are used by strong and ordinary players alike, and the differences
  that remain are a few percent in games with an aklys.
- Missiles are for the monsters you cannot touch: floating eyes are the commonest missile kill after gnomes, and 19% of a strong
  player's missile kills are floating eyes, jellies, cockatrices, gas spores and molds.
- The aklys is never in the starting kit, 13% of strong games find one, and a wielded aklys comes back to the hand on 98 throws in 100.
