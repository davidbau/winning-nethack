# Do strong players seek out soldiers?

Tools: `tools/soldier_scan.py` (scan on minisforum) and `tools/soldier_analyze.py`. Numbers: `data/soldier-summary.json`.

Cohorts as in `data/foodsource-summary.md`: strong = ascended and near-ascended games of 1,000+ turns, accounts under the book caps (463 games, 200 accounts; 231 ascended); ordinary = the ordinary cohort of `data/ordinary-summary.md`, same caps, capped accounts left out (279 games, 169 accounts). Recorded turns: strong 3,725,786, ordinary 1,233,277. Recordings are partial, so every count is a lower bound and every rate is per 1,000 recorded turns of the same games. Intervals are 5th to 95th percentiles of 1,000 account resamples (300 for medians). NOT DIFFERENT means the intervals overlap. "early" = game turns 0 to 15,000. A soldier-class monster is a soldier, sergeant, lieutenant or captain; "soldier ant" is not one. Watchmen (watchman, watch captain) are counted apart.

## 1. Soldier-class kills, by where

### Kills per game and per 1,000 recorded turns

| row | strong: games with any | ordinary: games with any | strong: median per game among those | ordinary | strong per 1,000 turns | ordinary per 1,000 turns | verdict (share) | verdict (rate) |
|---|---|---|---|---|---|---|---|---|
| all soldier-class kills (all) | 39% (35 to 43) | 3% (1 to 5) | 4 (2 to 4) | 1 (1 to 3) | 0.75 (0.50 to 1.11) | 0.03 (0.00 to 0.06) | strong higher | strong higher |
| all soldier-class kills (early) | 17% (13 to 21) | 2% (1 to 4) | 2 (1 to 2) | 1 (1 to 3) | 0.21 (0.10 to 0.38) | 0.01 (0.00 to 0.02) | strong higher | strong higher |
| soldier-class kills in Fort Ludios | 4% (3 to 6) | 0% (0 to 0) | 43 (30 to 64) | n/a | 0.25 (0.13 to 0.42) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| soldier-class kills in the Castle | 6% (4 to 9) | 0% (0 to 0) | 16 (10 to 39) | n/a | 0.19 (0.10 to 0.30) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| soldier-class kills in a barracks level of the main dungeon (hero had entered the room) | 4% (2 to 6) | 0% (0 to 1) | 8 (4 to 18) | 18 (18 to 18) | 0.07 (0.03 to 0.13) | 0.01 (0.00 to 0.04) | strong higher | NOT DIFFERENT |
| soldier-class kills in Gehennom below the Castle | 20% (16 to 24) | 0% (0 to 0) | 3 (2 to 4) | n/a | 0.10 (0.07 to 0.14) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| soldier-class kills in elsewhere, Dlvl 1 to 10 | 12% (9 to 14) | 2% (1 to 4) | 2 (2 to 2) | 1 (1 to 3) | 0.04 (0.02 to 0.05) | 0.01 (0.00 to 0.02) | strong higher | strong higher |
| soldier-class kills in elsewhere, Dlvl 11 to 24 | 14% (11 to 17) | 0% (0 to 1) | 2 (1 to 2) | 1 (1 to 1) | 0.06 (0.04 to 0.09) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| soldier-class kills in elsewhere, Dlvl 25+ (Castle depth not known for that game) | 5% (3 to 6) | 0% (0 to 0) | 1 (1 to 2) | n/a | 0.03 (0.01 to 0.06) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| soldier-class kills in the Quest | 0% (0 to 1) | 0% (0 to 0) | 22 (19 to 25) | n/a | 0.01 (0.00 to 0.03) | 0.00 (0.00 to 0.00) | NOT DIFFERENT | NOT DIFFERENT |
| soldier-class kills in the Quest, the Astral Plane and unnamed levels | 4% (2 to 6) | 0% (0 to 0) | 1 (1 to 2) | n/a | 0.02 (0.01 to 0.03) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| Ludios or Castle (the two fixed garrisons) | 8% (6 to 11) | 0% (0 to 0) | 26 (13 to 51) | n/a | 0.44 (0.26 to 0.71) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| everything except Ludios and the Castle | 37% (34 to 41) | 3% (1 to 5) | 3 (2 to 4) | 1 (1 to 3) | 0.31 (0.21 to 0.44) | 0.03 (0.00 to 0.06) | strong higher | strong higher |
| everything except Ludios and the Castle (early) | 17% (13 to 21) | 2% (1 to 4) | 2 (1 to 2) | 1 (1 to 3) | 0.15 (0.07 to 0.28) | 0.01 (0.00 to 0.02) | strong higher | strong higher |
| random generation only (not Ludios, Castle, barracks, Quest, planes) | 35% (31 to 39) | 2% (1 to 4) | 3 (2 to 4) | 1 (1 to 3) | 0.22 (0.16 to 0.32) | 0.01 (0.00 to 0.02) | strong higher | strong higher |
| kills of soldiers | 20% (16 to 24) | 2% (1 to 4) | 4 (3 to 6) | 1 (1 to 5) | 0.47 (0.29 to 0.72) | 0.02 (0.00 to 0.05) | strong higher | strong higher |
| kills of sergeants | 21% (18 to 25) | 1% (0 to 2) | 3 (2 to 4) | 2 (1 to 3) | 0.14 (0.09 to 0.20) | 0.00 (0.00 to 0.01) | strong higher | strong higher |
| kills of lieutenants | 20% (16 to 22) | 0% (0 to 1) | 1 (1 to 2) | 1 (1 to 1) | 0.08 (0.05 to 0.11) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| kills of captains | 22% (18 to 25) | 0% (0 to 0) | 1 (1 to 2) | n/a | 0.07 (0.04 to 0.10) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| WATCH: kills of watchmans | 2% (1 to 2) | 1% (0 to 3) | 1 (1 to 4) | 2 (1 to 4) | 0.00 (0.00 to 0.01) | 0.01 (0.00 to 0.02) | NOT DIFFERENT | NOT DIFFERENT |
| WATCH: kills of watch captains | 0% (0 to 1) | 1% (0 to 2) | 1 (1 to 1) | 1 (1 to 1) | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | NOT DIFFERENT | NOT DIFFERENT |
| soldier-class monsters killed by a pet or other monster ("The soldier is killed!") | 11% (8 to 14) | 0% (0 to 0) | 1 (1 to 2) | n/a | 0.05 (0.03 to 0.08) | 0.00 (0.00 to 0.00) | strong higher | strong higher |

### Share of all recorded soldier-class kills, by place (pooled, account-resampled)

| place | strong kills | share of strong kills | strong games with a kill there | ordinary kills |
|---|---|---|---|---|
| Fort Ludios | 941 | 33.7 (23.5 to 41.2)% | 21 | 0 |
| the Castle | 709 | 25.4 (18.7 to 30.8)% | 30 | 0 |
| a barracks level of the main dungeon (hero had entered the room) | 248 | 8.9 (4.7 to 14.1)% | 18 | 18 |
| Gehennom below the Castle | 370 | 13.2 (10.5 to 16.9)% | 93 | 0 |
| elsewhere, Dlvl 1 to 10 | 129 | 4.6 (3.3 to 6.5)% | 54 | 12 |
| elsewhere, Dlvl 11 to 24 | 221 | 7.9 (5.6 to 11.3)% | 64 | 1 |
| elsewhere, Dlvl 25+ (Castle depth not known for that game) | 112 | 4.0 (1.6 to 7.3)% | 22 | 0 |
| the Quest | 44 | 1.6 (0.0 to 3.4)% | 2 | 0 |
| the Astral Plane | 22 | 0.8 (0.3 to 1.5)% | 17 | 0 |
| other planes / no level name | 0 | 0.0 (0.0 to 0.0)% | 0 | 0 |

Total: strong 2796 soldier-class kills, in 182 of 463 games; ordinary 31, in 8 of 279 games.

Of the 182 strong games with a soldier-class kill, 9 killed only in Ludios or the Castle; 167 killed at least one soldier somewhere that is neither (a barracks level, Gehennom, or random generation on a main-dungeon level).

### Soldier kills and attacks per 1,000 recorded turns spent in that kind of place (removes the difference in how deep each group gets)

| row | strong (numerator/denominator) | ordinary (numerator/denominator) | verdict |
|---|---|---|---|
| kills per 1,000 recorded turns spent in elsewhere, Dlvl 1 to 10 | 0.07 (0.06 to 0.09) per 1,000 (129/1733792) | 0.01 (0.00 to 0.02) per 1,000 (12/1159302) | strong higher |
| soldier attack messages per 1,000 recorded turns spent in elsewhere, Dlvl 1 to 10 | 0.30 (0.21 to 0.44) per 1,000 (520/1733792) | 0.04 (0.02 to 0.07) per 1,000 (48/1159302) | strong higher |
| kills per 1,000 recorded turns spent in elsewhere, Dlvl 11 to 24 | 0.44 (0.32 to 0.58) per 1,000 (221/504675) | 0.03 (0.00 to 0.09) per 1,000 (1/32080) | strong higher |
| soldier attack messages per 1,000 recorded turns spent in elsewhere, Dlvl 11 to 24 | 1.51 (1.12 to 1.94) per 1,000 (761/504675) | 0.59 (0.11 to 1.34) per 1,000 (19/32080) | NOT DIFFERENT |
| kills per 1,000 recorded turns spent in elsewhere, Dlvl 25+ (Castle depth not known for that game) | 2.28 (1.02 to 3.90) per 1,000 (112/49198) | n/a per 1,000 (0/0) | no data |
| soldier attack messages per 1,000 recorded turns spent in elsewhere, Dlvl 25+ (Castle depth not known for that game) | 5.63 (2.66 to 9.70) per 1,000 (277/49198) | n/a per 1,000 (0/0) | no data |
| kills per 1,000 recorded turns spent in Gehennom below the Castle | 0.72 (0.65 to 0.79) per 1,000 (370/516297) | n/a per 1,000 (0/0) | no data |
| soldier attack messages per 1,000 recorded turns spent in Gehennom below the Castle | 2.87 (2.37 to 3.53) per 1,000 (1484/516297) | n/a per 1,000 (0/0) | no data |
| kills per 1,000 recorded turns spent in Fort Ludios | 47.44 (38.53 to 62.60) per 1,000 (941/19836) | n/a per 1,000 (0/0) | no data |
| soldier attack messages per 1,000 recorded turns spent in Fort Ludios | 123.82 (82.06 to 184.95) per 1,000 (2456/19836) | n/a per 1,000 (0/0) | no data |
| kills per 1,000 recorded turns spent in the Castle | 16.00 (11.09 to 21.19) per 1,000 (709/44299) | n/a per 1,000 (0/0) | no data |
| soldier attack messages per 1,000 recorded turns spent in the Castle | 57.27 (39.54 to 74.17) per 1,000 (2537/44299) | n/a per 1,000 (0/0) | no data |
| kills per 1,000 recorded turns at Dlvl 1 to 10 (early window) | 0.03 (0.02 to 0.04) per 1,000 (41/1335683) | 0.01 (0.00 to 0.02) per 1,000 (12/1131087) | NOT DIFFERENT |
| kills per 1,000 recorded turns at Dlvl 11 to 24 (early window) | 0.52 (0.22 to 0.93) per 1,000 (61/116883) | 0.00 (0.00 to 0.00) per 1,000 (0/16829) | strong higher |

Recorded turns spent (measured between consecutive messages 200 turns or less apart): strong: other_1_10 1,733,792, other_11_24 504,675, other_25up 49,198, gehennom 516,297, ludios 19,836, castle 44,299, barracks 12,055; ordinary: other_1_10 1,159,302, other_11_24 32,080, other_25up 0, gehennom 0, ludios 0, castle 0, barracks 54

Of the strong games with recorded messages in Fort Ludios (32), 21 killed a soldier-class monster there and 16 got the barracks entry message. Of those with recorded messages on the Castle level (139), 30 killed one and 22 got the Castle barracks entry message.

## 2. Barracks visits

### Entry message counts per game and per 1,000 recorded turns

| row | strong: games with any | ordinary: games with any | strong: median per game among those | ordinary | strong per 1,000 turns | ordinary per 1,000 turns | verdict (share) | verdict (rate) |
|---|---|---|---|---|---|---|---|---|
| entered "a military barracks" on a main-dungeon level (entries, every walk-in counts) | 4% (3 to 6) | 0% (0 to 1) | 1 (1 to 1) | 1 (1 to 1) | 0.01 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| entered the Castle barracks (entries) | 5% (2 to 7) | 0% (0 to 0) | 2 (2 to 2) | n/a | 0.01 (0.01 to 0.02) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| entered the Ludios barracks (entries) | 4% (2 to 5) | 0% (0 to 0) | 1 (1 to 1) | n/a | 0.00 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| entered an abandoned barracks (no soldiers) | 0% (0 to 1) | 0% (0 to 0) | 2 (1 to 2) | n/a | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | NOT DIFFERENT | NOT DIFFERENT |
| killed a soldier on a main-dungeon barracks level after entering | 4% (2 to 6) | 0% (0 to 1) | 8 (4 to 18) | 18 (18 to 18) | 0.07 (0.03 to 0.13) | 0.01 (0.00 to 0.04) | strong higher | NOT DIFFERENT |

### Main-dungeon barracks levels (distinct levels per game; entry message on that level)

| | strong | ordinary |
|---|---|---|
| games that entered a military barracks (recorded) | 20 | 1 |
| barracks levels entered | 25 | 1 |
| entry messages in total | 25 | 1 |
| levels where the hero then killed at least one soldier-class monster | 23 | 1 |
| soldier-class kills on those levels | 248 | 18 |
| levels first entered with no soldier attack in the 30 turns before (not chased in) | 19 | 1 |
| levels where the hero had dug (message) in the 80 turns before entering | 0 | 0 |
| median Dlvl of the first barracks entry | 18 (17 to 20, n=20) | 15 (15 to 15, n=1) |
| median game turn of the first barracks entry | 18334 (15679 to 21368, n=20) | 24691 (24691 to 24691, n=1) |
| median turns on the level before the first entry message | 105 (64 to 142, n=25) | 207 (207 to 207, n=1) |

Strong players killed 248 soldier-class monsters on 25 barracks levels: 9.9 per barracks level entered, 10.8 per level where they fought at all.

Recorded main-dungeon levels at Dlvl 15 to 28 (Castle excluded when its depth is known): strong 1987 levels seen, 823 with 10+ messages over 100+ turns; barracks entered on 25 of them (3.0% of the 823). Ordinary: 14 levels seen, 1 barracks. A level at that depth gets a barracks about 5% of the time (mklev.c: Dlvl 15+, 1 in 4 after the shop, court, leprechaun hall, zoo, temple, beehive, morgue and ant hole chances fail; some rooms cannot be made), so a hero who walked every level would enter one in about 5%.

Strong games with any "military barracks" entry message (main dungeon, Castle or Ludios): 30 of 463 (6.5%).

## 3. Fight or flee: encounters with soldier-class monsters

An encounter is a run of contact messages (a soldier attacks you, you attack a soldier, you kill a soldier) with gaps of 40 turns or less. "Soldier first" = the first contact message is a soldier attack; "hero first" = you struck first (a sleeping soldier, a barracks raid, a soldier met and attacked). Outcomes: killed (at least one kill in the encounter), fought (you struck, no kill), no reply (soldier attacks only: you never struck back), fled (level changed within 20 turns of the last message with no kill).

### Encounters per game and per 1,000 recorded turns

| row | strong: games with any | ordinary: games with any | strong: median per game among those | ordinary | strong per 1,000 turns | ordinary per 1,000 turns | verdict (share) | verdict (rate) |
|---|---|---|---|---|---|---|---|---|
| all places: encounters | 47% (43 to 50) | 4% (2 to 6) | 2 (2 to 3) | 1 (1 to 1) | 0.27 (0.19 to 0.36) | 0.01 (0.01 to 0.02) | strong higher | strong higher |
| all places: encounters begun by a soldier attack | 38% (34 to 42) | 3% (2 to 5) | 2 (1 to 2) | 1 (1 to 2) | 0.15 (0.10 to 0.20) | 0.01 (0.00 to 0.02) | strong higher | strong higher |
| all places: encounters begun by the hero | 32% (28 to 36) | 1% (0 to 3) | 2 (1 to 2) | 1 (1 to 1) | 0.12 (0.09 to 0.17) | 0.00 (0.00 to 0.01) | strong higher | strong higher |
| Fort Ludios and the Castle: encounters | 10% (7 to 12) | 0% (0 to 0) | 2 (1 to 4) | n/a | 0.04 (0.03 to 0.06) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| Fort Ludios and the Castle: encounters begun by a soldier attack | 8% (6 to 10) | 0% (0 to 0) | 2 (1 to 2) | n/a | 0.02 (0.01 to 0.03) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| Fort Ludios and the Castle: encounters begun by the hero | 6% (4 to 9) | 0% (0 to 0) | 2 (1 to 2) | n/a | 0.02 (0.01 to 0.03) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| a barracks level: encounters | 3% (2 to 5) | 0% (0 to 1) | 1 (1 to 2) | 1 (1 to 1) | 0.01 (0.00 to 0.02) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| a barracks level: encounters begun by a soldier attack | 2% (1 to 2) | 0% (0 to 0) | 2 (1 to 2) | n/a | 0.00 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| a barracks level: encounters begun by the hero | 2% (1 to 3) | 0% (0 to 1) | 1 (1 to 2) | 1 (1 to 1) | 0.01 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | NOT DIFFERENT | NOT DIFFERENT |
| random generation (Gehennom, other levels): encounters | 40% (36 to 44) | 4% (2 to 6) | 2 (2 to 3) | 1 (1 to 1) | 0.20 (0.14 to 0.27) | 0.01 (0.01 to 0.02) | strong higher | strong higher |
| random generation (Gehennom, other levels): encounters begun by a soldier attack | 32% (28 to 36) | 3% (2 to 5) | 2 (1 to 2) | 1 (1 to 2) | 0.11 (0.08 to 0.15) | 0.01 (0.00 to 0.02) | strong higher | strong higher |
| random generation (Gehennom, other levels): encounters begun by the hero | 29% (25 to 32) | 1% (0 to 2) | 1 (1 to 2) | 1 (1 to 1) | 0.09 (0.07 to 0.13) | 0.00 (0.00 to 0.01) | strong higher | strong higher |

### What happens in an encounter (percent of encounters, pooled over games)

| row | strong (numerator/denominator) | ordinary (numerator/denominator) | verdict |
|---|---|---|---|
| all places: soldier attacked first, you killed one | 70.5 (65.1 to 75.2)% (383/543) | 58.3 (25.0 to 81.8)% (7/12) | NOT DIFFERENT |
| all places: soldier attacked first, you struck but killed none | 4.2 (2.6 to 6.4)% (23/543) | 25.0 (5.9 to 57.1)% (3/12) | NOT DIFFERENT |
| all places: soldier attacked first, you never struck back | 25.2 (21.3 to 30.3)% (137/543) | 16.7 (0.0 to 37.5)% (2/12) | NOT DIFFERENT |
| all places: soldier attacked first, level changed within 20 turns (fled) | 7.7 (5.6 to 10.4)% (42/543) | 0.0 (0.0 to 0.0)% (0/12) | strong higher |
| all places: hero struck first, share of all encounters | 45.8 (41.9 to 49.1)% (459/1002) | 25.0 (10.0 to 42.9)% (4/16) | NOT DIFFERENT |
| Fort Ludios and the Castle: soldier attacked first, you killed one | 83.0 (76.9 to 88.5)% (73/88) | n/a% (0/0) | no data |
| Fort Ludios and the Castle: soldier attacked first, you struck but killed none | 2.3 (0.0 to 6.0)% (2/88) | n/a% (0/0) | no data |
| Fort Ludios and the Castle: soldier attacked first, you never struck back | 14.8 (9.3 to 20.0)% (13/88) | n/a% (0/0) | no data |
| Fort Ludios and the Castle: soldier attacked first, level changed within 20 turns (fled) | 8.0 (1.5 to 13.2)% (7/88) | n/a% (0/0) | no data |
| Fort Ludios and the Castle: hero struck first, share of all encounters | 44.7 (35.9 to 54.3)% (71/159) | n/a% (0/0) | no data |
| a barracks level: soldier attacked first, you killed one | 76.9 (47.4 to 100.0)% (10/13) | n/a% (0/0) | no data |
| a barracks level: soldier attacked first, you struck but killed none | 0.0 (0.0 to 0.0)% (0/13) | n/a% (0/0) | no data |
| a barracks level: soldier attacked first, you never struck back | 23.1 (0.0 to 52.6)% (3/13) | n/a% (0/0) | no data |
| a barracks level: soldier attacked first, level changed within 20 turns (fled) | 0.0 (0.0 to 0.0)% (0/13) | n/a% (0/0) | no data |
| a barracks level: hero struck first, share of all encounters | 56.7 (33.3 to 71.4)% (17/30) | 100.0 (100.0 to 100.0)% (1/1) | strong lower |
| random generation (Gehennom, other levels): soldier attacked first, you killed one | 70.1 (64.8 to 74.5)% (279/398) | 58.3 (25.0 to 81.8)% (7/12) | NOT DIFFERENT |
| random generation (Gehennom, other levels): soldier attacked first, you struck but killed none | 4.8 (2.9 to 7.1)% (19/398) | 25.0 (5.9 to 57.1)% (3/12) | NOT DIFFERENT |
| random generation (Gehennom, other levels): soldier attacked first, you never struck back | 25.1 (21.3 to 30.0)% (100/398) | 16.7 (0.0 to 37.5)% (2/12) | NOT DIFFERENT |
| random generation (Gehennom, other levels): soldier attacked first, level changed within 20 turns (fled) | 8.8 (6.0 to 12.2)% (35/398) | 0.0 (0.0 to 0.0)% (0/12) | strong higher |
| random generation (Gehennom, other levels): hero struck first, share of all encounters | 46.4 (42.3 to 49.7)% (344/742) | 20.0 (5.9 to 37.5)% (3/15) | strong higher |

### Kills per soldier attack message (exposure)

| row | strong (numerator/denominator) | ordinary (numerator/denominator) | verdict |
|---|---|---|---|
| all places: soldier-class kills per 100 soldier attack messages | 31.7 (26.6 to 38.2) per 100 (2796/8833) | 30.7 (9.2 to 44.7) per 100 (31/101) | NOT DIFFERENT |
| Fort Ludios and the Castle: soldier-class kills per 100 soldier attack messages | 33.0 (26.6 to 43.2) per 100 (1650/4993) | n/a per 100 (0/0) | no data |
| a barracks level: soldier-class kills per 100 soldier attack messages | 48.2 (28.8 to 79.0) per 100 (248/515) | 52.9 (52.9 to 52.9) per 100 (18/34) | NOT DIFFERENT |
| random generation (Gehennom, other levels): soldier-class kills per 100 soldier attack messages | 27.4 (23.3 to 31.9) per 100 (832/3042) | 19.4 (7.8 to 36.0) per 100 (13/67) | NOT DIFFERENT |

## 4. Rations from soldiers

K-ration and C-ration have generation probability 0 in the object table, so they exist only on soldier-class monsters (makemon.c: soldier-class monsters get a K-ration 1 time in 3 and a C-ration 1 time in 2), in wishes and in bones. Pickups that are not within 12 turns of a kill include re-pickups of dropped or stashed stacks, so "any pickup" overstates new rations.

### Ration pickups per game and per 1,000 recorded turns (rations counted as items)

| row | strong: games with any | ordinary: games with any | strong: median per game among those | ordinary | strong per 1,000 turns | ordinary per 1,000 turns | verdict (share) | verdict (rate) |
|---|---|---|---|---|---|---|---|---|
| K- or C-ration picked up within 12 turns of a kill of anything starting "soldier" (the first detector, includes soldier ants) (all) | 17% (13 to 20) | 1% (0 to 2) | 2 (2 to 3) | 2 (1 to 3) | 0.22 (0.10 to 0.40) | 0.00 (0.00 to 0.01) | strong higher | strong higher |
| K- or C-ration picked up within 12 turns of a soldier-class kill on the same level (all) | 16% (12 to 19) | 1% (0 to 2) | 3 (2 to 3) | 2 (1 to 3) | 0.21 (0.10 to 0.39) | 0.00 (0.00 to 0.01) | strong higher | strong higher |
| K- or C-ration picked up within 12 turns of a kill of anything starting "soldier" (the first detector, includes soldier ants) (early) | 10% (6 to 13) | 1% (0 to 2) | 2 (1 to 4) | 2 (1 to 3) | 0.05 (0.03 to 0.08) | 0.00 (0.00 to 0.01) | strong higher | strong higher |
| K- or C-ration picked up within 12 turns of a soldier-class kill on the same level (early) | 10% (6 to 13) | 1% (0 to 2) | 2 (1 to 4) | 2 (1 to 3) | 0.05 (0.03 to 0.08) | 0.00 (0.00 to 0.01) | strong higher | strong higher |
| same, counting pickup events rather than rations | 16% (12 to 19) | 1% (0 to 2) | 2 (2 to 2) | 2 (1 to 3) | 0.12 (0.06 to 0.20) | 0.00 (0.00 to 0.01) | strong higher | strong higher |
| any K- or C-ration pickup (not from a shop), kill or not | 34% (29 to 38) | 1% (0 to 2) | 8 (5 to 10) | 3 (3 to 3) | 1.51 (0.84 to 2.52) | 0.01 (0.00 to 0.01) | strong higher | strong higher |
| K-/C-rations picked up within 12 turns of a soldier-class kill, in Fort Ludios | 2% (1 to 3) | 0% (0 to 0) | 16 (2 to 30) | n/a | 0.05 (0.01 to 0.14) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| K-/C-rations picked up within 12 turns of a soldier-class kill, in the Castle | 3% (1 to 5) | 0% (0 to 0) | 9 (5 to 25) | n/a | 0.06 (0.02 to 0.10) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| K-/C-rations picked up within 12 turns of a soldier-class kill, in a barracks level of the main dungeon (hero had entered the room) | 2% (1 to 4) | 0% (0 to 0) | 4 (3 to 10) | n/a | 0.02 (0.01 to 0.03) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| K-/C-rations picked up within 12 turns of a soldier-class kill, in Gehennom below the Castle | 5% (3 to 8) | 0% (0 to 0) | 2 (1 to 2) | n/a | 0.02 (0.01 to 0.04) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| K-/C-rations picked up within 12 turns of a soldier-class kill, in elsewhere, Dlvl 1 to 10 | 5% (3 to 8) | 1% (0 to 2) | 2 (1 to 3) | 2 (1 to 3) | 0.02 (0.01 to 0.03) | 0.00 (0.00 to 0.01) | strong higher | NOT DIFFERENT |
| K-/C-rations picked up within 12 turns of a soldier-class kill, in elsewhere, Dlvl 11 to 24 | 6% (4 to 8) | 0% (0 to 0) | 2 (2 to 3) | n/a | 0.03 (0.02 to 0.06) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| K-/C-rations picked up within 12 turns of a soldier-class kill, in elsewhere, Dlvl 25+ (Castle depth not known for that game) | 2% (1 to 2) | 0% (0 to 0) | 1 (1 to 2) | n/a | 0.00 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| same, anywhere except Ludios and the Castle | 15% (12 to 18) | 1% (0 to 2) | 2 (2 to 3) | 2 (1 to 3) | 0.11 (0.06 to 0.17) | 0.00 (0.00 to 0.01) | strong higher | strong higher |

### Where strong players pick up K-/C-rations (items; every recorded turn)

| place | after a soldier-class kill (12 turns) | all pickups | ascenders only: after a kill |
|---|---|---|---|
| Fort Ludios | 194 | 746 | 172 |
| the Castle | 206 | 787 | 199 |
| a barracks level of the main dungeon (hero had entered the room) | 66 | 417 | 32 |
| Gehennom below the Castle | 88 | 689 | 81 |
| elsewhere, Dlvl 1 to 10 | 74 | 1027 | 68 |
| elsewhere, Dlvl 11 to 24 | 119 | 1704 | 44 |
| elsewhere, Dlvl 25+ (Castle depth not known for that game) | 16 | 87 | 13 |
| the Quest | 32 | 112 | 32 |
| the Astral Plane | 5 | 65 | 3 |
| other planes / no level name | 0 | 0 | 0 |
| total | 800 | 5634 | 644 |

### K- and C-rations in the end-of-game inventories (ascenders with a dumplog inventory)

231 ascended games have an end inventory; 131 (57%, 43 to 71) carry at least one K- or C-ration (including those in containers). Median 9 items among carriers; 1065 K-rations and 249 C-rations in total; 62 games carry 10 or more. In 56 of the 131 carrying games a soldier-class kill is also in the recorded part of the game (the recording is partial, so the others are not evidence against a soldier source).

## 5. Armor, wands and bugles from soldiers

Armor matched by name or unidentified appearance among what soldiers are given (ring mail, studded leather armor, leather armor, helmet or dented pot, small or large shield, low or high boots, leather gloves, leather cloak); wands are any wand picked up in the window, so they may be floor items. Window: 5 turns after a kill, same level, any place.

### Pickups per game and per 1,000 recorded turns

| row | strong: games with any | ordinary: games with any | strong: median per game among those | ordinary | strong per 1,000 turns | ordinary per 1,000 turns | verdict (share) | verdict (rate) |
|---|---|---|---|---|---|---|---|---|
| picked up a wand within 5 turns of a soldier-class kill (same level) | 15% (12 to 18) | 0% (0 to 0) | 2 (2 to 2) | n/a | 0.06 (0.04 to 0.09) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| picked up a bugle within 5 turns of a soldier-class kill (same level) | 2% (1 to 3) | 0% (0 to 0) | 1 (1 to 2) | n/a | 0.00 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| picked up a whistle within 5 turns of a soldier-class kill (same level) | 1% (0 to 2) | 0% (0 to 0) | 1 (1 to 1) | n/a | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | strong higher | NOT DIFFERENT |
| picked up body armor within 5 turns of a soldier-class kill | 2% (1 to 3) | 0% (0 to 0) | 1 (1 to 2) | n/a | 0.00 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| picked up helmet armor within 5 turns of a soldier-class kill | 3% (1 to 4) | 0% (0 to 0) | 1 (1 to 2) | n/a | 0.01 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| picked up shield armor within 5 turns of a soldier-class kill | 3% (1 to 4) | 0% (0 to 0) | 1 (1 to 2) | n/a | 0.01 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| picked up boots armor within 5 turns of a soldier-class kill | 3% (1 to 4) | 0% (0 to 0) | 1 (1 to 2) | n/a | 0.01 (0.00 to 0.01) | 0.00 (0.00 to 0.00) | strong higher | strong higher |
| picked up gloves armor within 5 turns of a soldier-class kill | 4% (3 to 6) | 1% (0 to 2) | 1 (1 to 1) | 2 (1 to 2) | 0.01 (0.00 to 0.01) | 0.00 (0.00 to 0.01) | strong higher | NOT DIFFERENT |
| picked up cloak armor within 5 turns of a soldier-class kill | 0% (0 to 0) | 0% (0 to 0) | n/a | n/a | 0.00 (0.00 to 0.00) | 0.00 (0.00 to 0.00) | NOT DIFFERENT | NOT DIFFERENT |
| any of body armor, helmet, shield, boots, gloves, leather cloak | 6% (4 to 8) | 1% (0 to 2) | 2 (1 to 4) | 2 (1 to 2) | 0.03 (0.01 to 0.04) | 0.00 (0.00 to 0.01) | strong higher | strong higher |

### Gear per soldier kill

| row | strong (numerator/denominator) | ordinary (numerator/denominator) | verdict |
|---|---|---|---|
| armor pieces picked up within 5 turns, per 100 soldier-class kills | 3.6 (2.2 to 4.9) (101/2796) | 9.7 (0.0 to 50.0) (3/31) | NOT DIFFERENT |
| wands picked up within 5 turns, per 100 soldier-class kills | 8.5 (7.1 to 10.4) (237/2796) | 0.0 (0.0 to 0.0) (0/31) | strong higher |
| share of all soldier-style armor pickups that came within 5 turns of a soldier-class kill | 3.7 (2.2 to 6.0) (101/2741) | 0.4 (0.0 to 0.9) (3/801) | strong higher |

## Verbatim messages (strong games; the level name or Dlvl is the status line at that message)

- enter, level 28: "You enter a military barracks!"  (previous message: "What do you want to zap? [a-cfijloruvyzCEGMOTWXZ")
- enter, level 24: "You enter a military barracks!"  (previous message: "You try to move the boulder, but in vain.")
- enter, level 22: "You enter a military barracks!"  (previous message: "You have a little trouble lifting $ - 6 gold pieces (1543 in total).")
- abandoned, level Fort Ludios: "You enter an abandoned barracks."  (previous message: "H - a wand of make invisible.")
- abandoned, level 28: "You enter an abandoned barracks."  (previous message: "You kill the disenchanter!")
- abandoned, level Fort Ludios: "You enter an abandoned barracks."  (previous message: "You hear a sceptre pounded in judgment.")
- att, level 32: "The lieutenant swings her long sword."  (previous message: "The Staff of Aesculapius draws the life from the lieutenant!")
- att, level 12: "The soldier hits!"  (previous message: "You see here a dagger.")
- att, level 45: "The soldier throws a spear!"  (previous message: "You hit the jabberwock!")
- kill_barracks, level 24: "You kill the soldier!"  (previous message: "The fiery blade burns the soldier!")
- kill_barracks, level 22: "You kill the soldier!"  (previous message: "Lightning strikes the soldier!")
- kill_barracks, level 18: "You kill the soldier!"  (previous message: "The soldier wakes up.")
- kill_ludios, level Fort Ludios: "You kill the soldier!"  (previous message: "You hit the soldier!")
- kill_ludios, level Fort Ludios: "You kill the soldier!"  (previous message: "The soldier hits!")
- kill_ludios, level Fort Ludios: "You kill the sergeant!"  (previous message: "The fiery blade burns the sergeant!")
- kill_castle, level 29: "You kill the captain!"  (previous message: "You hit the captain!")
- kill_castle, level 28: "You kill the lieutenant!"  (previous message: "The soldier picks up an etched helmet.")
- kill_castle, level 28: "You kill the soldier!"  (previous message: "The soldier misses!")
- kill_other_1_10, level 5: "You kill the soldier!"  (previous message: "You smite the soldier!")
- kill_other_1_10, level 5: "You kill the sergeant!"  (previous message: "You hit the sergeant!")
- kill_other_1_10, level 7: "You kill the soldier!"  (previous message: "The sleep ray hits the large cat.")
- kill_other_11_24, level 12: "You kill the soldier!"  (previous message: "The 2nd arrow hits the soldier!")
- kill_other_11_24, level 12: "You kill the soldier!"  (previous message: "You hit the soldier.")
- kill_other_11_24, level 17: "You kill the soldier!"  (previous message: "The soldier hits!")
- kill_gehennom, level 32: "You kill the lieutenant!"  (previous message: "The Staff of Aesculapius draws the life from the lieutenant!")
- kill_gehennom, level 45: "You kill the soldier!"  (previous message: "The black blade draws the life from the soldier!")
- kill_gehennom, level 50: "You kill the lieutenant!"  (previous message: "Use 'm' prefix to force a no-op (to rest).")
- ration_after_kill, level 6: "U - a K-ration."  (previous message: "R - a plumed helmet.")
- ration_after_kill, level 12: "f - 3 C-rations."  (previous message: "('%')")
- ration_after_kill, level 44: "You have a little trouble lifting m - 2 C-rations."  (previous message: "Continue? [ynq] (q)")
- gear_body, level 8: "e - a cursed ring mail."  (previous message: "You have a little trouble lifting c - an uncursed small shield.")
- gear_body, level 3: "You have a little trouble lifting G - a crystal plate mail."  (previous message: "Continue? [ynq] (q)")
- gear_body, level 31: "h - a studded leather armor."  (previous message: "Y - a wooden shield.")
- gear_helmet, level 6: "You have a little trouble lifting N - a plumed helmet."  (previous message: "Continue? [ynq] (q)")
- gear_helmet, level 8: "W - an uncursed helmet."  (previous message: "There are several more objects here.")
- gear_helmet, level 3: "x - a dented pot."  (previous message: "o - a long sword.")
- gear_gloves, level 5: "V - a pair of old gloves."  (previous message: "Pick up what?")
- gear_gloves, level 11: "d - a pair of riding gloves."  (previous message: "You swap places with Slasher.")
- gear_gloves, level 8: "X - an uncursed pair of leather gloves."  (previous message: "W - an uncursed helmet.")
- gear_boots, level 6: "O - a pair of walking shoes."  (previous message: "You have a little trouble lifting N - a plumed helmet.")
- gear_boots, level 27: "i - a pair of high boots."  (previous message: "h - a silver saber.")
- gear_boots, level 24: "s - a pair of jackboots."  (previous message: "Pick up what?")
- gear_shield, level 6: "Q - a wooden shield."  (previous message: "O - a pair of walking shoes.")
- gear_shield, level 19: "r - a wooden shield."  (previous message: "Pick up what?")
- gear_shield, level 8: "You have a little trouble lifting c - an uncursed small shield."  (previous message: "You hit the soldierund you becomes less dense.")
- gear_bugle, level 6: "W - a bugle."  (previous message: "U - a K-ration.")
- gear_bugle, level Fort Ludios: "x - a bugle."  (previous message: "w - a wand of digging.")
- gear_bugle, level 10: "H - a bugle."  (previous message: "C - a wand called Maple VANISH {buy 200}.")
- gear_wand, level 6: "X - a pine wand."  (previous message: "U - a K-ration (2 in total).")
- gear_wand, level 8: "i - a wand of striking."  (previous message: "g - a C-ration.")
- gear_wand, level 47: "d - a wand of magic missile."  (previous message: "Pick up what?")

