# Enabler -> activity orderings

Per-game first events: exact turns from the dumplog Major events (strong players: ascenders and near-ascenders), late bounds from the message tables (recordings are partial). `tools/ordering_scan.py` (minisforum) and `tools/ordering_analyze.py`. Cohort: games of 1,000+ turns, capped accounts left out.

Games: ascended 332 (115 recorded from the start, 332 with a dumplog), near 450 (91 recorded from the start, 366 with a dumplog), strong 782 (206 recorded from the start, 698 with a dumplog), ordinary 291 (228 recorded from the start, 0 with a dumplog).

Caveats: (1) the protection routes use games whose first purchase falls inside the unbroken recording from the start, so late buyers are missing and the first-visit share is an upper bound; the full-population timing is in data/protbuy-summary.md (Kaplan-Meier first purchase turn 17,600, 87% of ascenders hold priest points at the end, and the first Minetown arrival is at turn 3,500). (2) vault heists are the ledger detector (a 2x2 box of gold pickups), a lower bound; the "no vault seen" routes may include unseen heists. (3) Only Archeologists start with a pick-axe (u_init.c); dwarvish characters of other roles do not. (4) Enablers are timed at first appearance in the pack under the identified name or first effect message, so a late bound. (5) Pairs where the enabler is seen in 75% or more of decided games are called WAITS, 25% or less DOES NOT WAIT.

Method: an order is decided only when the recording rules out an unseen earlier event; shares are of decided games, intervals are 90% Wilson. Gap = turns between the two first events, median (quartiles).

## 0. One line per pair (strong players; ordinary where data allow)

- Mines End luckstone -> first sacrifice at an altar: enabler already in hand at the first activity in 4.7% [2-9] (5/107) over 107 decided games, gap 1037 (1007 to 2135) turns: DOES NOT WAIT (enabler first in 25% or less)
- Mines End luckstone -> start of an altar camp (an altar with 4+ offerings): enabler already in hand at the first activity in 17.5% [10-29] (7/40) over 40 decided games, gap 4237 (3518 to 7889) turns: DOES NOT WAIT (enabler first in 25% or less)
- Mines End luckstone -> first artifact gift: enabler already in hand at the first activity in 41.3% [38-45] (250/606) over 606 decided games, gap 8186 (3068 to 14714) turns: MIXED
- Mines End luckstone -> first prayer: enabler already in hand at the first activity in 6.7% [3-12] (6/90) over 90 decided games, gap 1168 (1014 to 2782) turns: DOES NOT WAIT (enabler first in 25% or less)
- bag or sack -> first pet theft from a shop: enabler already in hand at the first activity in 30.4% [17-48] (7/23) over 23 decided games, gap 1157 (270 to 3480) turns: MIXED
- bag or sack -> first shop credit trick: enabler already in hand at the first activity in 80.0% [44-95] (4/5) over 5 decided games, gap 580 (160 to 1360) turns: too few decided games
- bag or sack -> first vault heist: enabler already in hand at the first activity in 54.2% [38-70] (13/24) over 24 decided games, gap 7924 (4924 to 16466) turns: MIXED
- bag or sack -> first protection purchase: enabler already in hand at the first activity in 72.1% [60-82] (31/43) over 43 decided games, gap 7455 (1994 to 10176) turns: MIXED
- pick-axe or mattock -> first vault heist: enabler already in hand at the first activity in 79.3% [65-89] (23/29) over 29 decided games, gap 5337 (2975 to 10450) turns: WAITS (enabler first in 75% or more)
- any digging tool (incl. wand) -> first vault heist: enabler already in hand at the first activity in 82.8% [69-91] (24/29) over 29 decided games, gap 5437 (3596 to 10585) turns: WAITS (enabler first in 75% or more)
- any digging tool -> Fort Ludios (Croesus killed): enabler already in hand at the first activity in 100.0% [65-100] (5/5) over 5 decided games, gap 35518 (22091 to 36433) turns: too few decided games
- pick-axe -> reaching Minetown: enabler already in hand at the first activity in 49.1% [41-57] (53/108) over 108 decided games, gap 1046 (449 to 1731) turns: MIXED
- vault gold -> first protection purchase: enabler already in hand at the first activity in 28.8% [20-40] (15/52) over 52 decided games, gap 3592 (1398 to 5363) turns: MIXED; ordinary 0.0% [0-20] (0/11) (NOT DIFFERENT)
- unicorn horn -> eating tainted meat (an accident): enabler already in hand at the first activity in 71.4% [49-86] (10/14) over 14 decided games, gap 32946 (26523 to 35097) turns: MIXED
- reflection -> killing Medusa: enabler already in hand at the first activity in 73.7% [55-87] (14/19) over 19 decided games, gap 17232 (8247 to 21688) turns: MIXED
- blindfold or towel -> killing Medusa: enabler already in hand at the first activity in 94.7% [80-99] (18/19) over 19 decided games, gap 25228 (20292 to 28354) turns: WAITS (enabler first in 75% or more)
- levitation item -> killing Medusa: enabler already in hand at the first activity in 89.5% [73-96] (17/19) over 19 decided games, gap 13491 (7948 to 24328) turns: WAITS (enabler first in 75% or more)
- any of reflection, blindfold, levitation -> killing Medusa: enabler already in hand at the first activity in 100.0% [88-100] (19/19) over 19 decided games, gap 25681 (20536 to 28233) turns: WAITS (enabler first in 75% or more)
- magic marker -> first scroll written: enabler already in hand at the first activity in 96.0% [84-99] (24/25) over 25 decided games, gap 3220 (376 to 5869) turns: WAITS (enabler first in 75% or more)
- blank scrolls -> first scroll written: enabler already in hand at the first activity in 80.0% [64-90] (20/25) over 25 decided games, gap 3432 (1043 to 12446) turns: WAITS (enabler first in 75% or more); ordinary 30.0% [13-56] (3/10) (DIFFERENT)
- magic marker -> killing Medusa: enabler already in hand at the first activity in 73.7% [55-87] (14/19) over 19 decided games, gap 25372 (16662 to 30054) turns: MIXED
- altar seen -> first drop-test on an altar: enabler already in hand at the first activity in 35.3% [29-42] (53/150) over 150 decided games, gap 1 (0 to 34) turns: MIXED; ordinary 39.2% [32-47] (47/120) (NOT DIFFERENT)
- altar seen -> first sacrifice: enabler already in hand at the first activity in 42.8% [36-50] (59/138) over 138 decided games, gap 912 (325 to 3561) turns: MIXED; ordinary 39.4% [33-47] (52/132) (NOT DIFFERENT)
- speed boots -> entering the Quest: enabler already in hand at the first activity in 40.9% [26-58] (9/22) over 22 decided games, gap 9673 (6667 to 15686) turns: MIXED
- levitation item -> entering the Quest: enabler already in hand at the first activity in 77.3% [60-88] (17/22) over 22 decided games, gap 13384 (8801 to 17386) turns: WAITS (enabler first in 75% or more)
- speed boots -> reaching the Castle: enabler already in hand at the first activity in 50.0% [25-75] (4/8) over 8 decided games, gap 4778 (3227 to 14328) turns: too few decided games
- levitation item -> reaching the Castle: enabler already in hand at the first activity in 87.5% [59-97] (7/8) over 8 decided games, gap 11023 (8122 to 24106) turns: too few decided games
- fire resistance gained -> entering Gehennom: enabler already in hand at the first activity in 78.6% [57-91] (11/14) over 14 decided games, gap 13383 (8828 to 18626) turns: WAITS (enabler first in 75% or more)
- telepathy gained -> first time blinding yourself: enabler already in hand at the first activity in 63.9% [54-73] (46/72) over 72 decided games, gap 1952 (561 to 4797) turns: MIXED; ordinary 69.7% [55-81] (23/33) (NOT DIFFERENT)
- priest protection -> first Dlvl 10: enabler already in hand at the first activity in 17.9% [12-26] (15/84) over 84 decided games, gap 2142 (992 to 4004) turns: DOES NOT WAIT (enabler first in 25% or less); ordinary 11.5% [5-26] (3/26) (NOT DIFFERENT)
- priest protection -> first Dlvl 14: enabler already in hand at the first activity in 55.9% [42-69] (19/34) over 34 decided games, gap 4093 (1698 to 9196) turns: MIXED
- priest protection -> killing Medusa: enabler already in hand at the first activity in 84.2% [66-94] (16/19) over 19 decided games, gap 14580 (10747 to 19744) turns: WAITS (enabler first in 75% or more)
- priest protection -> entering the Quest: enabler already in hand at the first activity in 68.2% [51-82] (15/22) over 22 decided games, gap 9014 (5612 to 13122) turns: MIXED
- priest protection -> entering Gehennom: enabler already in hand at the first activity in 85.7% [65-95] (12/14) over 14 decided games, gap 21299 (16403 to 24141) turns: WAITS (enabler first in 75% or more)

## 1. Protection money: what comes before the first purchase

**ascended**: 29 games where the first purchase is seen inside the unbroken recording from the start and the listed events are resolved.
- route: 51.7% (15) bought on a later visit, digging tool in hand, no vault seen
- route: 24.1% (7) bought on the first Minetown visit (within 1,000 turns of arriving)
- route: 20.7% (6) bought on a later visit, after robbing a vault
- route: 3.4% (1) bought on a later visit, no vault and no digging tool seen
- order: 17.2% (5) pick-axe > Minetown > PROTECTION
- order: 10.3% (3) pick-axe > Minetown > luckstone > PROTECTION
- order: 10.3% (3) Minetown > PROTECTION
- order: 6.9% (2) pick-axe > Minetown > luckstone > Sokoban > PROTECTION
- order: 6.9% (2) Minetown > pick-axe > luckstone > Sokoban > vault gold > PROTECTION
- order: 6.9% (2) Minetown > pick-axe > Sokoban > vault gold > luckstone > PROTECTION
- order: 3.4% (1) Minetown > Sokoban > pick-axe > luckstone > PROTECTION
- order: 3.4% (1) pick-axe > Sokoban > Minetown > PROTECTION
- already had before the first purchase: Mines 100.0% [91-100] (29/29), Minetown 100.0% [91-100] (29/29), Sokoban 51.7% [37-66] (15/29), pick-axe 75.9% [61-86] (22/29), luckstone 48.3% [34-63] (14/29), vault gold 31.0% [19-46] (9/29)
- first purchase (n=29): turn 12057 (7031 to 18167), XL 9 (7 to 11), Dlvl 6 (6 to 7), gold on the status line 2194 (1380 to 3714); Dlvl 10 already reached 62.1% [47-75] (18/29)
- first purchase minus first Minetown arrival (n=29): 9919 (1799 to 14818) turns
- where the first purchase was seen (any recording): {'Minetown': 30, 'main-dungeon temple': 4, 'other': 8}; all recorded purchases by XL: {'XL 9-11': 41, 'XL 15+': 109, 'XL 12-14': 30, 'XL 6-8': 18, 'XL 1-5': 29}; purchases per buyer on tape: 3 (2 to 8)

**near**: 14 games where the first purchase is seen inside the unbroken recording from the start and the listed events are resolved.
- route: 35.7% (5) bought on a later visit, after robbing a vault
- route: 28.6% (4) bought on a later visit, digging tool in hand, no vault seen
- route: 28.6% (4) bought on the first Minetown visit (within 1,000 turns of arriving)
- route: 7.1% (1) bought on a later visit, no vault and no digging tool seen
- order: 28.6% (4) pick-axe > Minetown > PROTECTION
- order: 14.3% (2) pick-axe > vault gold > Minetown > PROTECTION
- order: 14.3% (2) Minetown > pick-axe > Sokoban > vault gold > PROTECTION
- order: 7.1% (1) Minetown > Sokoban > PROTECTION
- order: 7.1% (1) Sokoban > pick-axe > Minetown > luckstone > PROTECTION
- order: 7.1% (1) pick-axe > luckstone > Minetown > PROTECTION
- order: 7.1% (1) Sokoban > Minetown > pick-axe > luckstone > vault gold > PROTECTION
- order: 7.1% (1) pick-axe > Minetown > Sokoban > PROTECTION
- already had before the first purchase: Mines 100.0% [84-100] (14/14), pick-axe 92.9% [73-98] (13/14), Minetown 100.0% [84-100] (14/14), vault gold 35.7% [19-57] (5/14), Sokoban 50.0% [30-70] (7/14), luckstone 21.4% [9-43] (3/14)
- first purchase (n=14): turn 7410 (3802 to 13917), XL 8 (7 to 10), Dlvl 7 (6 to 9), gold on the status line 2076 (1212 to 4182); Dlvl 10 already reached 64.3% [43-81] (9/14)
- first purchase minus first Minetown arrival (n=14): 5279 (1017 to 8876) turns
- where the first purchase was seen (any recording): {'other': 2, 'Minetown': 12, 'main-dungeon temple': 6}; all recorded purchases by XL: {'XL 15+': 11, 'XL 6-8': 22, 'XL 1-5': 103, 'XL 9-11': 29, 'XL 12-14': 11}; purchases per buyer on tape: 2 (1 to 6)

**strong**: 43 games where the first purchase is seen inside the unbroken recording from the start and the listed events are resolved.
- route: 44.2% (19) bought on a later visit, digging tool in hand, no vault seen
- route: 25.6% (11) bought on a later visit, after robbing a vault
- route: 25.6% (11) bought on the first Minetown visit (within 1,000 turns of arriving)
- route: 4.7% (2) bought on a later visit, no vault and no digging tool seen
- order: 20.9% (9) pick-axe > Minetown > PROTECTION
- order: 7.0% (3) pick-axe > vault gold > Minetown > PROTECTION
- order: 7.0% (3) pick-axe > Minetown > luckstone > PROTECTION
- order: 7.0% (3) Minetown > PROTECTION
- order: 4.7% (2) Minetown > pick-axe > Sokoban > vault gold > PROTECTION
- order: 4.7% (2) pick-axe > Minetown > luckstone > Sokoban > PROTECTION
- order: 4.7% (2) Minetown > pick-axe > luckstone > Sokoban > vault gold > PROTECTION
- order: 4.7% (2) Minetown > pick-axe > Sokoban > vault gold > luckstone > PROTECTION
- already had before the first purchase: Mines 100.0% [94-100] (43/43), pick-axe 81.4% [70-89] (35/43), Minetown 100.0% [94-100] (43/43), vault gold 32.6% [22-45] (14/43), Sokoban 51.2% [39-63] (22/43), luckstone 39.5% [28-52] (17/43)
- first purchase (n=43): turn 10117 (5600 to 16211), XL 9 (7 to 11), Dlvl 6 (6 to 7), gold on the status line 2125 (1366 to 4070); Dlvl 10 already reached 62.8% [50-74] (27/43)
- first purchase minus first Minetown arrival (n=43): 6502 (1036 to 14206) turns
- where the first purchase was seen (any recording): {'other': 10, 'Minetown': 42, 'main-dungeon temple': 10}; all recorded purchases by XL: {'XL 15+': 120, 'XL 6-8': 40, 'XL 9-11': 70, 'XL 1-5': 132, 'XL 12-14': 41}; purchases per buyer on tape: 3 (1 to 7)

**ordinary**: 11 games where the first purchase is seen inside the unbroken recording from the start and the listed events are resolved.
- route: 72.7% (8) bought on a later visit, digging tool in hand, no vault seen
- route: 27.3% (3) bought on a later visit, no vault and no digging tool seen
- order: 72.7% (8) pick-axe > PROTECTION
- order: 27.3% (3) PROTECTION
- already had before the first purchase: pick-axe 72.7% [48-89] (8/11)
- first purchase (n=11): turn 3798 (3213 to 5342), XL 2 (1 to 6), Dlvl 6 (6 to 7), gold on the status line 636 (148 to 840); Dlvl 10 already reached 9.1% [2-32] (1/11)
- where the first purchase was seen (any recording): {}; all recorded purchases by XL: {'XL 6-8': 2, 'XL 1-5': 140, 'XL 9-11': 10, 'XL 12-14': 1}; purchases per buyer on tape: 2 (1 to 14)

## 2. Pairs

For each pair: (a) of decided games that did the activity, the share where the enabler was already in hand at the first activity, the gap, and the share that did the activity first; (b) of games that got the enabler, the share where the activity came before it, within 2,000 turns after, or later or never.

### Mines End luckstone -> first sacrifice at an altar
- ascended: (a) 79 decided games did it: enabler already 5.1% [2-11] (4/79) (lower bound over all games with a known activity turn: 5.1% [2-11] (4/79)), gap 1571 (878 to 2364); activity first 94.9% [89-98] (75/79) (enabler never seen in 11), activity-to-enabler gap 9795 (5107 to 15222). (b) 71 got the enabler: activity before 90.1% [83-95] (64/71), within 2,000 after 2.8% [1-8] (2/71), later or never 7.0% [3-14] (5/71); gap when soon 748 (618 to 878)
- near: (a) 28 decided games did it: enabler already 3.6% [1-15] (1/28) (lower bound over all games with a known activity turn: 1.7% [0-7] (1/59)), gap 1037 (1037 to 1037); activity first 96.4% [85-99] (27/28) (enabler never seen in 4), activity-to-enabler gap 9819 (6783 to 16082). (b) 25 got the enabler: activity before 92.0% [78-97] (23/25), within 2,000 after 4.0% [1-16] (1/25), later or never 4.0% [1-16] (1/25); gap when soon 1037 (1037 to 1037)
- strong: (a) 107 decided games did it: enabler already 4.7% [2-9] (5/107) (lower bound over all games with a known activity turn: 3.6% [2-7] (5/138)), gap 1037 (1007 to 2135); activity first 95.3% [91-98] (102/107) (enabler never seen in 15), activity-to-enabler gap 9819 (5714 to 15306). (b) 96 got the enabler: activity before 90.6% [85-94] (87/96), within 2,000 after 3.1% [1-8] (3/96), later or never 6.2% [3-12] (6/96); gap when soon 1007 (748 to 1022)

### Mines End luckstone -> start of an altar camp (an altar with 4+ offerings)
- ascended: (a) 31 decided games did it: enabler already 19.4% [10-33] (6/31) (lower bound over all games with a known activity turn: 19.4% [10-33] (6/31)), gap 5877 (3349 to 8075); activity first 80.6% [67-90] (25/31) (enabler never seen in 5), activity-to-enabler gap 9140 (5880 to 12407). (b) 39 got the enabler: activity before 51.3% [38-64] (20/39), within 2,000 after 0.0% [0-6] (0/39), later or never 48.7% [36-62] (19/39); gap when soon n/a
- near: (a) 9 decided games did it: enabler already 11.1% [3-38] (1/9) (lower bound over all games with a known activity turn: 5.3% [1-20] (1/19)), gap 3984 (3984 to 3984); activity first 88.9% [62-97] (8/9) (enabler never seen in 2), activity-to-enabler gap 9482 (5889 to 13612). (b) 11 got the enabler: activity before 54.5% [32-76] (6/11), within 2,000 after 0.0% [0-20] (0/11), later or never 45.5% [24-68] (5/11); gap when soon n/a
- strong: (a) 40 decided games did it: enabler already 17.5% [10-29] (7/40) (lower bound over all games with a known activity turn: 14.0% [8-24] (7/50)), gap 4237 (3518 to 7889); activity first 82.5% [71-90] (33/40) (enabler never seen in 7), activity-to-enabler gap 9140 (5639 to 13612). (b) 50 got the enabler: activity before 52.0% [41-63] (26/50), within 2,000 after 0.0% [0-5] (0/50), later or never 48.0% [37-59] (24/50); gap when soon n/a

### Mines End luckstone -> first artifact gift
- ascended: (a) 305 decided games did it: enabler already 47.2% [43-52] (144/305) (lower bound over all games with a known activity turn: 47.2% [43-52] (144/305)), gap 9930 (3012 to 20271); activity first 52.8% [48-57] (161/305) (enabler never seen in 34), activity-to-enabler gap 7833 (4168 to 13570). (b) 295 got the enabler: activity before 43.1% [38-48] (127/295), within 2,000 after 7.5% [5-10] (22/295), later or never 49.5% [45-54] (146/295); gap when soon 1135 (692 to 1565)
- near: (a) 301 decided games did it: enabler already 35.2% [31-40] (106/301) (lower bound over all games with a known activity turn: 35.2% [31-40] (106/301)), gap 6700 (3120 to 11952); activity first 64.8% [60-69] (195/301) (enabler never seen in 51), activity-to-enabler gap 7119 (3147 to 12374). (b) 301 got the enabler: activity before 47.8% [43-53] (144/301), within 2,000 after 6.6% [5-9] (20/301), later or never 45.5% [41-50] (137/301); gap when soon 1078 (543 to 1252)
- strong: (a) 606 decided games did it: enabler already 41.3% [38-45] (250/606) (lower bound over all games with a known activity turn: 41.3% [38-45] (250/606)), gap 8186 (3068 to 14714); activity first 58.7% [55-62] (356/606) (enabler never seen in 85), activity-to-enabler gap 7499 (3706 to 12928). (b) 596 got the enabler: activity before 45.5% [42-49] (271/596), within 2,000 after 7.0% [6-9] (42/596), later or never 47.5% [44-51] (283/596); gap when soon 1098 (641 to 1482)

### Mines End luckstone -> first prayer
- ascended: (a) 64 decided games did it: enabler already 7.8% [4-15] (5/64) (lower bound over all games with a known activity turn: 7.8% [4-15] (5/64)), gap 1298 (1007 to 3276); activity first 92.2% [85-96] (59/64) (enabler never seen in 8), activity-to-enabler gap 9854 (4676 to 13622). (b) 60 got the enabler: activity before 85.0% [76-91] (51/60), within 2,000 after 5.0% [2-12] (3/60), later or never 10.0% [5-18] (6/60); gap when soon 1007 (831 to 1152)
- near: (a) 26 decided games did it: enabler already 3.8% [1-16] (1/26) (lower bound over all games with a known activity turn: 2.0% [0-8] (1/50)), gap 1037 (1037 to 1037); activity first 96.2% [84-99] (25/26) (enabler never seen in 3), activity-to-enabler gap 9565 (5979 to 16451). (b) 24 got the enabler: activity before 91.7% [78-97] (22/24), within 2,000 after 4.2% [1-17] (1/24), later or never 4.2% [1-17] (1/24); gap when soon 1037 (1037 to 1037)
- strong: (a) 90 decided games did it: enabler already 6.7% [3-12] (6/90) (lower bound over all games with a known activity turn: 5.3% [3-10] (6/114)), gap 1168 (1014 to 2782); activity first 93.3% [88-97] (84/90) (enabler never seen in 11), activity-to-enabler gap 9819 (5141 to 14263). (b) 84 got the enabler: activity before 86.9% [80-92] (73/84), within 2,000 after 4.8% [2-10] (4/84), later or never 8.3% [5-15] (7/84); gap when soon 1022 (919 to 1102)

### bag or sack -> first pet theft from a shop
- ascended: (a) 14 decided games did it: enabler already 28.6% [14-51] (4/14) (lower bound over all games with a known activity turn: 28.6% [14-51] (4/14)), gap 2367 (289 to 4433); activity first 71.4% [49-86] (10/14) (enabler never seen in 1), activity-to-enabler gap 1793 (623 to 8006). (b) 57 got the enabler: activity before 12.3% [7-21] (7/57), within 2,000 after 3.5% [1-10] (2/57), later or never 84.2% [75-91] (48/57); gap when soon 270 (250 to 289)
- near: (a) 9 decided games did it: enabler already 33.3% [14-60] (3/9) (lower bound over all games with a known activity turn: 28.6% [14-51] (4/14)), gap 1157 (687 to 1845); activity first 66.7% [40-86] (6/9) (enabler never seen in 1), activity-to-enabler gap 3516 (949 to 4725). (b) 19 got the enabler: activity before 15.8% [6-34] (3/19), within 2,000 after 10.5% [4-27] (2/19), later or never 73.7% [55-87] (14/19); gap when soon 687 (452 to 922)
- strong: (a) 23 decided games did it: enabler already 30.4% [17-48] (7/23) (lower bound over all games with a known activity turn: 28.6% [17-44] (8/28)), gap 1157 (270 to 3480); activity first 69.6% [52-83] (16/23) (enabler never seen in 2), activity-to-enabler gap 2654 (704 to 7694). (b) 76 got the enabler: activity before 13.2% [8-21] (10/76), within 2,000 after 5.3% [2-11] (4/76), later or never 81.6% [73-88] (62/76); gap when soon 270 (228 to 520)

### bag or sack -> first shop credit trick
- ascended: (a) 3 decided games did it: enabler already 100.0% [53-100] (3/3) (lower bound over all games with a known activity turn: 100.0% [53-100] (3/3)), gap 203 (116 to 580); activity first 0.0% [0-47] (0/3) (enabler never seen in 0), activity-to-enabler gap n/a. (b) 53 got the enabler: activity before 0.0% [0-5] (0/53), within 2,000 after 5.7% [2-13] (3/53), later or never 94.3% [87-98] (50/53); gap when soon 203 (116 to 580)
- near: (a) 2 decided games did it: enabler already 50.0% [12-88] (1/2) (lower bound over all games with a known activity turn: 42.9% [19-71] (3/7)), gap 2569 (2569 to 2569); activity first 50.0% [12-88] (1/2) (enabler never seen in 0), activity-to-enabler gap 1168 (1168 to 1168). (b) 19 got the enabler: activity before 5.3% [1-20] (1/19), within 2,000 after 0.0% [0-12] (0/19), later or never 94.7% [80-99] (18/19); gap when soon n/a
- strong: (a) 5 decided games did it: enabler already 80.0% [44-95] (4/5) (lower bound over all games with a known activity turn: 60.0% [35-81] (6/10)), gap 580 (160 to 1360); activity first 20.0% [5-56] (1/5) (enabler never seen in 0), activity-to-enabler gap 1168 (1168 to 1168). (b) 72 got the enabler: activity before 1.4% [0-6] (1/72), within 2,000 after 4.2% [2-10] (3/72), later or never 94.4% [88-97] (68/72); gap when soon 203 (116 to 580)

### bag or sack -> first vault heist
- ascended: (a) 18 decided games did it: enabler already 55.6% [37-73] (10/18) (lower bound over all games with a known activity turn: 55.6% [37-73] (10/18)), gap 9666 (6470 to 21478); activity first 44.4% [27-63] (8/18) (enabler never seen in 1), activity-to-enabler gap 3701 (1474 to 6296). (b) 53 got the enabler: activity before 13.2% [7-23] (7/53), within 2,000 after 1.9% [0-8] (1/53), later or never 84.9% [75-91] (45/53); gap when soon 1962 (1962 to 1962)
- near: (a) 6 decided games did it: enabler already 50.0% [22-78] (3/6) (lower bound over all games with a known activity turn: 54.5% [32-76] (6/11)), gap 4924 (4499 to 9366); activity first 50.0% [22-78] (3/6) (enabler never seen in 1), activity-to-enabler gap 2948 (2655 to 3240). (b) 18 got the enabler: activity before 11.1% [4-29] (2/18), within 2,000 after 0.0% [0-13] (0/18), later or never 88.9% [71-96] (16/18); gap when soon n/a
- strong: (a) 24 decided games did it: enabler already 54.2% [38-70] (13/24) (lower bound over all games with a known activity turn: 55.2% [40-69] (16/29)), gap 7924 (4924 to 16466); activity first 45.8% [30-62] (11/24) (enabler never seen in 2), activity-to-enabler gap 3532 (1516 to 4805). (b) 71 got the enabler: activity before 12.7% [8-21] (9/71), within 2,000 after 1.4% [0-6] (1/71), later or never 85.9% [78-91] (61/71); gap when soon 1962 (1962 to 1962)

### bag or sack -> first protection purchase
- ascended: (a) 29 decided games did it: enabler already 72.4% [57-84] (21/29) (lower bound over all games with a known activity turn: 72.4% [57-84] (21/29)), gap 7864 (2386 to 10580); activity first 27.6% [16-43] (8/29) (enabler never seen in 0), activity-to-enabler gap 3552 (534 to 9168). (b) 52 got the enabler: activity before 15.4% [9-25] (8/52), within 2,000 after 7.7% [3-16] (4/52), later or never 76.9% [66-85] (40/52); gap when soon 1264 (1031 to 1560)
- near: (a) 14 decided games did it: enabler already 71.4% [49-86] (10/14) (lower bound over all games with a known activity turn: 65.2% [48-79] (15/23)), gap 6127 (1094 to 8078); activity first 28.6% [14-51] (4/14) (enabler never seen in 1), activity-to-enabler gap 12884 (8164 to 17869). (b) 20 got the enabler: activity before 5.0% [1-20] (1/20), within 2,000 after 20.0% [9-38] (4/20), later or never 75.0% [57-87] (15/20); gap when soon 632 (223 to 1094)
- strong: (a) 43 decided games did it: enabler already 72.1% [60-82] (31/43) (lower bound over all games with a known activity turn: 69.2% [58-79] (36/52)), gap 7455 (1994 to 10176); activity first 27.9% [18-40] (12/43) (enabler never seen in 1), activity-to-enabler gap 5877 (928 to 13876). (b) 72 got the enabler: activity before 12.5% [7-20] (9/72), within 2,000 after 11.1% [6-19] (8/72), later or never 76.4% [67-84] (55/72); gap when soon 1020 (809 to 1434)
- ordinary: (a) 0 decided games did it: enabler already n/a (lower bound over all games with a known activity turn: 63.6% [39-82] (7/11)), gap n/a; activity first n/a (enabler never seen in 0), activity-to-enabler gap n/a. (b) 0 got the enabler: activity before n/a, within 2,000 after n/a, later or never n/a; gap when soon n/a

### pick-axe or mattock -> first vault heist
- ascended: (a) 18 decided games did it: enabler already 72.2% [53-86] (13/18) (lower bound over all games with a known activity turn: 72.2% [53-86] (13/18)), gap 8147 (3556 to 12927); activity first 27.8% [14-47] (5/18) (enabler never seen in 2), activity-to-enabler gap 1535 (1032 to 4353). (b) 61 got the enabler: activity before 4.9% [2-12] (3/61), within 2,000 after 0.0% [0-4] (0/61), later or never 95.1% [88-98] (58/61); gap when soon n/a
- near: (a) 11 decided games did it: enabler already 90.9% [68-98] (10/11) (lower bound over all games with a known activity turn: 90.9% [68-98] (10/11)), gap 4150 (1500 to 9078); activity first 9.1% [2-32] (1/11) (enabler never seen in 0), activity-to-enabler gap 13104 (13104 to 13104). (b) 36 got the enabler: activity before 2.8% [1-12] (1/36), within 2,000 after 8.3% [3-19] (3/36), later or never 88.9% [77-95] (32/36); gap when soon 353 (282 to 648)
- strong: (a) 29 decided games did it: enabler already 79.3% [65-89] (23/29) (lower bound over all games with a known activity turn: 79.3% [65-89] (23/29)), gap 5337 (2975 to 10450); activity first 20.7% [11-35] (6/29) (enabler never seen in 2), activity-to-enabler gap 4353 (1284 to 8654). (b) 97 got the enabler: activity before 4.1% [2-9] (4/97), within 2,000 after 3.1% [1-7] (3/97), later or never 92.8% [87-96] (90/97); gap when soon 353 (282 to 648)

### any digging tool (incl. wand) -> first vault heist
- ascended: (a) 18 decided games did it: enabler already 77.8% [59-90] (14/18) (lower bound over all games with a known activity turn: 77.8% [59-90] (14/18)), gap 8247 (4329 to 12374); activity first 22.2% [10-41] (4/18) (enabler never seen in 0), activity-to-enabler gap 859 (423 to 1197). (b) 65 got the enabler: activity before 6.2% [3-13] (4/65), within 2,000 after 0.0% [0-4] (0/65), later or never 93.8% [87-97] (61/65); gap when soon n/a
- near: (a) 11 decided games did it: enabler already 90.9% [68-98] (10/11) (lower bound over all games with a known activity turn: 90.9% [68-98] (10/11)), gap 4842 (1610 to 9078); activity first 9.1% [2-32] (1/11) (enabler never seen in 0), activity-to-enabler gap 934 (934 to 934). (b) 41 got the enabler: activity before 2.4% [1-10] (1/41), within 2,000 after 7.3% [3-17] (3/41), later or never 90.2% [80-96] (37/41); gap when soon 353 (282 to 648)
- strong: (a) 29 decided games did it: enabler already 82.8% [69-91] (24/29) (lower bound over all games with a known activity turn: 82.8% [69-91] (24/29)), gap 5437 (3596 to 10585); activity first 17.2% [9-31] (5/29) (enabler never seen in 0), activity-to-enabler gap 934 (530 to 1188). (b) 106 got the enabler: activity before 4.7% [2-9] (5/106), within 2,000 after 2.8% [1-7] (3/106), later or never 92.5% [87-96] (98/106); gap when soon 353 (282 to 648)

### any digging tool -> Fort Ludios (Croesus killed)
- ascended: (a) 5 decided games did it: enabler already 100.0% [65-100] (5/5) (lower bound over all games with a known activity turn: 25.2% [20-32] (35/139)), gap 35518 (22091 to 36433); activity first 0.0% [0-35] (0/5) (enabler never seen in 0), activity-to-enabler gap n/a. (b) 80 got the enabler: activity before 0.0% [0-3] (0/80), within 2,000 after 0.0% [0-3] (0/80), later or never 100.0% [97-100] (80/80); gap when soon n/a
- near: (a) 0 decided games did it: enabler already n/a (lower bound over all games with a known activity turn: 15.2% [10-22] (14/92)), gap n/a; activity first n/a (enabler never seen in 0), activity-to-enabler gap n/a. (b) 30 got the enabler: activity before 0.0% [0-8] (0/30), within 2,000 after 0.0% [0-8] (0/30), later or never 100.0% [92-100] (30/30); gap when soon n/a
- strong: (a) 5 decided games did it: enabler already 100.0% [65-100] (5/5) (lower bound over all games with a known activity turn: 21.2% [17-26] (49/231)), gap 35518 (22091 to 36433); activity first 0.0% [0-35] (0/5) (enabler never seen in 0), activity-to-enabler gap n/a. (b) 110 got the enabler: activity before 0.0% [0-2] (0/110), within 2,000 after 0.0% [0-2] (0/110), later or never 100.0% [98-100] (110/110); gap when soon n/a

### pick-axe -> reaching Minetown
- ascended: (a) 78 decided games did it: enabler already 51.3% [42-60] (40/78) (lower bound over all games with a known activity turn: 18.1% [15-22] (60/332)), gap 1091 (407 to 1745); activity first 48.7% [40-58] (38/78) (enabler never seen in 16), activity-to-enabler gap 2441 (742 to 7360). (b) 71 got the enabler: activity before 31.0% [23-41] (22/71), within 2,000 after 47.9% [38-58] (34/71), later or never 21.1% [14-30] (15/71); gap when soon 838 (350 to 1341)
- near: (a) 30 decided games did it: enabler already 43.3% [30-58] (13/30) (lower bound over all games with a known activity turn: 9.6% [7-12] (35/363)), gap 695 (493 to 1529); activity first 56.7% [42-70] (17/30) (enabler never seen in 7), activity-to-enabler gap 1178 (148 to 2079). (b) 26 got the enabler: activity before 38.5% [25-55] (10/26), within 2,000 after 42.3% [28-58] (11/26), later or never 19.2% [10-35] (5/26); gap when soon 649 (488 to 990)
- strong: (a) 108 decided games did it: enabler already 49.1% [41-57] (53/108) (lower bound over all games with a known activity turn: 13.7% [12-16] (95/695)), gap 1046 (449 to 1731); activity first 50.9% [43-59] (55/108) (enabler never seen in 23), activity-to-enabler gap 1454 (460 to 6352). (b) 97 got the enabler: activity before 33.0% [26-41] (32/97), within 2,000 after 46.4% [38-55] (45/97), later or never 20.6% [15-28] (20/97); gap when soon 779 (390 to 1249)

### vault gold -> first protection purchase
- ascended: (a) 29 decided games did it: enabler already 31.0% [19-46] (9/29) (lower bound over all games with a known activity turn: 31.0% [19-46] (9/29)), gap 3800 (1697 to 5847); activity first 69.0% [54-81] (20/29) (enabler never seen in 15), activity-to-enabler gap 5538 (3954 to 6812). (b) 17 got the enabler: activity before 29.4% [15-49] (5/17), within 2,000 after 17.6% [7-37] (3/17), later or never 52.9% [34-71] (9/17); gap when soon 1303 (910 to 1500)
- near: (a) 23 decided games did it: enabler already 26.1% [14-43] (6/23) (lower bound over all games with a known activity turn: 26.1% [14-43] (6/23)), gap 2526 (1368 to 3989); activity first 73.9% [57-86] (17/23) (enabler never seen in 14), activity-to-enabler gap 8098 (4370 to 8802). (b) 10 got the enabler: activity before 30.0% [13-56] (3/10), within 2,000 after 30.0% [13-56] (3/10), later or never 40.0% [19-65] (4/10); gap when soon 1338 (736 to 1398)
- strong: (a) 52 decided games did it: enabler already 28.8% [20-40] (15/52) (lower bound over all games with a known activity turn: 28.8% [20-40] (15/52)), gap 3592 (1398 to 5363); activity first 71.2% [60-80] (37/52) (enabler never seen in 29), activity-to-enabler gap 6175 (3126 to 8450). (b) 27 got the enabler: activity before 29.6% [18-45] (8/27), within 2,000 after 22.2% [12-38] (6/27), later or never 48.1% [33-63] (13/27); gap when soon 1320 (714 to 1429)
- ordinary: (a) 11 decided games did it: enabler already 0.0% [0-20] (0/11) (lower bound over all games with a known activity turn: 0.0% [0-20] (0/11)), gap n/a; activity first 100.0% [80-100] (11/11) (enabler never seen in 11), activity-to-enabler gap n/a. (b) 0 got the enabler: activity before n/a, within 2,000 after n/a, later or never n/a; gap when soon n/a

### unicorn horn -> eating tainted meat (an accident)
- ascended: (a) 10 decided games did it: enabler already 90.0% [65-98] (9/10) (lower bound over all games with a known activity turn: 90.0% [65-98] (9/10)), gap 34591 (26818 to 35137); activity first 10.0% [2-35] (1/10) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 42 got the enabler: activity before 0.0% [0-6] (0/42), within 2,000 after 0.0% [0-6] (0/42), later or never 100.0% [94-100] (42/42); gap when soon n/a
- near: (a) 4 decided games did it: enabler already 25.0% [6-64] (1/4) (lower bound over all games with a known activity turn: 25.0% [6-64] (1/4)), gap 3678 (3678 to 3678); activity first 75.0% [36-94] (3/4) (enabler never seen in 1), activity-to-enabler gap 6276 (5141 to 7410). (b) 21 got the enabler: activity before 9.5% [3-25] (2/21), within 2,000 after 0.0% [0-11] (0/21), later or never 90.5% [75-97] (19/21); gap when soon n/a
- strong: (a) 14 decided games did it: enabler already 71.4% [49-86] (10/14) (lower bound over all games with a known activity turn: 71.4% [49-86] (10/14)), gap 32946 (26523 to 35097); activity first 28.6% [14-51] (4/14) (enabler never seen in 2), activity-to-enabler gap 6276 (5141 to 7410). (b) 63 got the enabler: activity before 3.2% [1-9] (2/63), within 2,000 after 0.0% [0-4] (0/63), later or never 96.8% [91-99] (61/63); gap when soon n/a
- ordinary: (a) 9 decided games did it: enabler already 0.0% [0-23] (0/9) (lower bound over all games with a known activity turn: 0.0% [0-23] (0/9)), gap n/a; activity first 100.0% [77-100] (9/9) (enabler never seen in 9), activity-to-enabler gap n/a. (b) 10 got the enabler: activity before 0.0% [0-21] (0/10), within 2,000 after 0.0% [0-21] (0/10), later or never 100.0% [79-100] (10/10); gap when soon n/a

### reflection -> killing Medusa
- ascended: (a) 14 decided games did it: enabler already 71.4% [49-86] (10/14) (lower bound over all games with a known activity turn: 60.6% [56-65] (200/330)), gap 17232 (11310 to 19510); activity first 28.6% [14-51] (4/14) (enabler never seen in 2), activity-to-enabler gap 15462 (11714 to 19210). (b) 28 got the enabler: activity before 7.1% [2-19] (2/28), within 2,000 after 0.0% [0-9] (0/28), later or never 92.9% [81-98] (26/28); gap when soon n/a
- near: (a) 5 decided games did it: enabler already 80.0% [44-95] (4/5) (lower bound over all games with a known activity turn: 61.2% [57-65] (219/358)), gap 14940 (7143 to 23207); activity first 20.0% [5-56] (1/5) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 10 got the enabler: activity before 0.0% [0-21] (0/10), within 2,000 after 0.0% [0-21] (0/10), later or never 100.0% [79-100] (10/10); gap when soon n/a
- strong: (a) 19 decided games did it: enabler already 73.7% [55-87] (14/19) (lower bound over all games with a known activity turn: 60.9% [58-64] (419/688)), gap 17232 (8247 to 21688); activity first 26.3% [13-45] (5/19) (enabler never seen in 3), activity-to-enabler gap 15462 (11714 to 19210). (b) 38 got the enabler: activity before 5.3% [2-15] (2/38), within 2,000 after 0.0% [0-7] (0/38), later or never 94.7% [85-98] (36/38); gap when soon n/a

### blindfold or towel -> killing Medusa
- ascended: (a) 14 decided games did it: enabler already 100.0% [84-100] (14/14) (lower bound over all games with a known activity turn: 20.0% [17-24] (66/330)), gap 25502 (20580 to 30078); activity first 0.0% [0-16] (0/14) (enabler never seen in 0), activity-to-enabler gap n/a. (b) 64 got the enabler: activity before 0.0% [0-4] (0/64), within 2,000 after 0.0% [0-4] (0/64), later or never 100.0% [96-100] (64/64); gap when soon n/a
- near: (a) 5 decided games did it: enabler already 80.0% [44-95] (4/5) (lower bound over all games with a known activity turn: 7.3% [5-10] (26/358)), gap 22786 (16613 to 25436); activity first 20.0% [5-56] (1/5) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 25 got the enabler: activity before 0.0% [0-10] (0/25), within 2,000 after 0.0% [0-10] (0/25), later or never 100.0% [90-100] (25/25); gap when soon n/a
- strong: (a) 19 decided games did it: enabler already 94.7% [80-99] (18/19) (lower bound over all games with a known activity turn: 13.4% [11-16] (92/688)), gap 25228 (20292 to 28354); activity first 5.3% [1-20] (1/19) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 89 got the enabler: activity before 0.0% [0-3] (0/89), within 2,000 after 0.0% [0-3] (0/89), later or never 100.0% [97-100] (89/89); gap when soon n/a

### levitation item -> killing Medusa
- ascended: (a) 14 decided games did it: enabler already 92.9% [73-98] (13/14) (lower bound over all games with a known activity turn: 10.0% [8-13] (33/330)), gap 17337 (13318 to 26746); activity first 7.1% [2-27] (1/14) (enabler never seen in 0), activity-to-enabler gap 4126 (4126 to 4126). (b) 30 got the enabler: activity before 3.3% [1-14] (1/30), within 2,000 after 0.0% [0-8] (0/30), later or never 96.7% [86-99] (29/30); gap when soon n/a
- near: (a) 5 decided games did it: enabler already 80.0% [44-95] (4/5) (lower bound over all games with a known activity turn: 3.9% [3-6] (14/358)), gap 6858 (5362 to 7562); activity first 20.0% [5-56] (1/5) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 8 got the enabler: activity before 0.0% [0-25] (0/8), within 2,000 after 0.0% [0-25] (0/8), later or never 100.0% [75-100] (8/8); gap when soon n/a
- strong: (a) 19 decided games did it: enabler already 89.5% [73-96] (17/19) (lower bound over all games with a known activity turn: 6.8% [5-9] (47/688)), gap 13491 (7948 to 24328); activity first 10.5% [4-27] (2/19) (enabler never seen in 1), activity-to-enabler gap 4126 (4126 to 4126). (b) 38 got the enabler: activity before 2.6% [1-11] (1/38), within 2,000 after 0.0% [0-7] (0/38), later or never 97.4% [89-99] (37/38); gap when soon n/a

### any of reflection, blindfold, levitation -> killing Medusa
- ascended: (a) 14 decided games did it: enabler already 100.0% [84-100] (14/14) (lower bound over all games with a known activity turn: 66.7% [62-71] (220/330)), gap 26214 (24529 to 32177); activity first 0.0% [0-16] (0/14) (enabler never seen in 0), activity-to-enabler gap n/a. (b) 69 got the enabler: activity before 0.0% [0-4] (0/69), within 2,000 after 0.0% [0-4] (0/69), later or never 100.0% [96-100] (69/69); gap when soon n/a
- near: (a) 5 decided games did it: enabler already 100.0% [65-100] (5/5) (lower bound over all games with a known activity turn: 64.5% [60-69] (231/358)), gap 20987 (7611 to 26017); activity first 0.0% [0-35] (0/5) (enabler never seen in 0), activity-to-enabler gap n/a. (b) 30 got the enabler: activity before 0.0% [0-8] (0/30), within 2,000 after 0.0% [0-8] (0/30), later or never 100.0% [92-100] (30/30); gap when soon n/a
- strong: (a) 19 decided games did it: enabler already 100.0% [88-100] (19/19) (lower bound over all games with a known activity turn: 65.6% [63-68] (451/688)), gap 25681 (20536 to 28233); activity first 0.0% [0-12] (0/19) (enabler never seen in 0), activity-to-enabler gap n/a. (b) 99 got the enabler: activity before 0.0% [0-3] (0/99), within 2,000 after 0.0% [0-3] (0/99), later or never 100.0% [97-100] (99/99); gap when soon n/a

### magic marker -> first scroll written
- ascended: (a) 20 decided games did it: enabler already 100.0% [88-100] (20/20) (lower bound over all games with a known activity turn: 100.0% [88-100] (20/20)), gap 3764 (399 to 5869); activity first 0.0% [0-12] (0/20) (enabler never seen in 0), activity-to-enabler gap n/a. (b) 31 got the enabler: activity before 3.2% [1-13] (1/31), within 2,000 after 22.6% [13-37] (7/31), later or never 74.2% [60-85] (23/31); gap when soon 359 (26 to 574)
- near: (a) 5 decided games did it: enabler already 80.0% [44-95] (4/5) (lower bound over all games with a known activity turn: 80.0% [44-95] (4/5)), gap 1116 (322 to 5887); activity first 20.0% [5-56] (1/5) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 10 got the enabler: activity before 0.0% [0-21] (0/10), within 2,000 after 30.0% [13-56] (3/10), later or never 70.0% [44-87] (7/10); gap when soon 381 (264 to 1116)
- strong: (a) 25 decided games did it: enabler already 96.0% [84-99] (24/25) (lower bound over all games with a known activity turn: 96.0% [84-99] (24/25)), gap 3220 (376 to 5869); activity first 4.0% [1-16] (1/25) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 41 got the enabler: activity before 2.4% [1-10] (1/41), within 2,000 after 24.4% [15-37] (10/41), later or never 73.2% [61-83] (30/41); gap when soon 370 (66 to 656)
- ordinary: (a) 0 decided games did it: enabler already n/a (lower bound over all games with a known activity turn: 60.0% [35-81] (6/10)), gap n/a; activity first n/a (enabler never seen in 0), activity-to-enabler gap n/a. (b) 0 got the enabler: activity before n/a, within 2,000 after n/a, later or never n/a; gap when soon n/a

### blank scrolls -> first scroll written
- ascended: (a) 20 decided games did it: enabler already 90.0% [74-97] (18/20) (lower bound over all games with a known activity turn: 90.0% [74-97] (18/20)), gap 3432 (1384 to 9752); activity first 10.0% [3-26] (2/20) (enabler never seen in 0), activity-to-enabler gap 1258 (632 to 1885). (b) 50 got the enabler: activity before 4.0% [1-11] (2/50), within 2,000 after 10.0% [5-19] (5/50), later or never 86.0% [76-92] (43/50); gap when soon 21 (19 to 1030)
- near: (a) 5 decided games did it: enabler already 40.0% [14-73] (2/5) (lower bound over all games with a known activity turn: 40.0% [14-73] (2/5)), gap 11310 (5655 to 16965); activity first 60.0% [27-86] (3/5) (enabler never seen in 1), activity-to-enabler gap 2864 (2804 to 2923). (b) 33 got the enabler: activity before 9.1% [4-21] (3/33), within 2,000 after 0.0% [0-8] (0/33), later or never 90.9% [79-96] (30/33); gap when soon n/a
- strong: (a) 25 decided games did it: enabler already 80.0% [64-90] (20/25) (lower bound over all games with a known activity turn: 80.0% [64-90] (20/25)), gap 3432 (1043 to 12446); activity first 20.0% [10-36] (5/25) (enabler never seen in 1), activity-to-enabler gap 2628 (1885 to 2804). (b) 83 got the enabler: activity before 6.0% [3-12] (5/83), within 2,000 after 6.0% [3-12] (5/83), later or never 88.0% [81-93] (73/83); gap when soon 21 (19 to 1030)
- ordinary: (a) 10 decided games did it: enabler already 30.0% [13-56] (3/10) (lower bound over all games with a known activity turn: 30.0% [13-56] (3/10)), gap 5528 (2764 to 6200); activity first 70.0% [44-87] (7/10) (enabler never seen in 4), activity-to-enabler gap 1350 (1228 to 1942). (b) 54 got the enabler: activity before 5.6% [2-13] (3/54), within 2,000 after 1.9% [0-8] (1/54), later or never 92.6% [84-97] (50/54); gap when soon 1 (1 to 1)

### magic marker -> killing Medusa
- ascended: (a) 14 decided games did it: enabler already 85.7% [65-95] (12/14) (lower bound over all games with a known activity turn: 17.0% [14-21] (56/330)), gap 26264 (17149 to 30854); activity first 14.3% [5-35] (2/14) (enabler never seen in 0), activity-to-enabler gap 1724 (1629 to 1818). (b) 37 got the enabler: activity before 5.4% [2-15] (2/37), within 2,000 after 0.0% [0-7] (0/37), later or never 94.6% [85-98] (35/37); gap when soon n/a
- near: (a) 5 decided games did it: enabler already 40.0% [14-73] (2/5) (lower bound over all games with a known activity turn: 9.5% [7-12] (34/358)), gap 19614 (16889 to 22338); activity first 60.0% [27-86] (3/5) (enabler never seen in 3), activity-to-enabler gap n/a. (b) 16 got the enabler: activity before 0.0% [0-14] (0/16), within 2,000 after 0.0% [0-14] (0/16), later or never 100.0% [86-100] (16/16); gap when soon n/a
- strong: (a) 19 decided games did it: enabler already 73.7% [55-87] (14/19) (lower bound over all games with a known activity turn: 13.1% [11-15] (90/688)), gap 25372 (16662 to 30054); activity first 26.3% [13-45] (5/19) (enabler never seen in 3), activity-to-enabler gap 1724 (1629 to 1818). (b) 53 got the enabler: activity before 3.8% [1-11] (2/53), within 2,000 after 0.0% [0-5] (0/53), later or never 96.2% [89-99] (51/53); gap when soon n/a

### altar seen -> first drop-test on an altar
- ascended: (a) 89 decided games did it: enabler already 40.4% [32-49] (36/89) (lower bound over all games with a known activity turn: 40.4% [32-49] (36/89)), gap 0 (0 to 26); activity first 59.6% [51-68] (53/89) (enabler never seen in 19), activity-to-enabler gap 2734 (278 to 5390). (b) 72 got the enabler: activity before 72.2% [63-80] (52/72), within 2,000 after 23.6% [16-33] (17/72), later or never 4.2% [2-10] (3/72); gap when soon 23 (5 to 285)
- near: (a) 61 decided games did it: enabler already 27.9% [20-38] (17/61) (lower bound over all games with a known activity turn: 27.9% [20-38] (17/61)), gap 2 (0 to 99); activity first 72.1% [62-80] (44/61) (enabler never seen in 15), activity-to-enabler gap 1296 (215 to 4150). (b) 46 got the enabler: activity before 71.7% [60-81] (33/46), within 2,000 after 26.1% [17-38] (12/46), later or never 2.2% [0-9] (1/46); gap when soon 10 (2 to 198)
- strong: (a) 150 decided games did it: enabler already 35.3% [29-42] (53/150) (lower bound over all games with a known activity turn: 35.3% [29-42] (53/150)), gap 1 (0 to 34); activity first 64.7% [58-71] (97/150) (enabler never seen in 34), activity-to-enabler gap 1905 (244 to 4746). (b) 118 got the enabler: activity before 72.0% [65-78] (85/118), within 2,000 after 24.6% [19-32] (29/118), later or never 3.4% [2-7] (4/118); gap when soon 15 (3 to 285)
- ordinary: (a) 120 decided games did it: enabler already 39.2% [32-47] (47/120) (lower bound over all games with a known activity turn: 39.2% [32-47] (47/120)), gap 3 (0 to 184); activity first 60.8% [53-68] (73/120) (enabler never seen in 38), activity-to-enabler gap 267 (6 to 918). (b) 89 got the enabler: activity before 61.8% [53-70] (55/89), within 2,000 after 29.2% [22-38] (26/89), later or never 9.0% [5-15] (8/89); gap when soon 30 (4 to 607)

### altar seen -> first sacrifice
- ascended: (a) 79 decided games did it: enabler already 49.4% [40-58] (39/79) (lower bound over all games with a known activity turn: 49.4% [40-58] (39/79)), gap 856 (219 to 2861); activity first 50.6% [42-60] (40/79) (enabler never seen in 20), activity-to-enabler gap 2599 (1908 to 6736). (b) 64 got the enabler: activity before 34.4% [25-45] (22/64), within 2,000 after 35.9% [27-46] (23/64), later or never 29.7% [21-40] (19/64); gap when soon 466 (87 to 844)
- near: (a) 59 decided games did it: enabler already 33.9% [25-45] (20/59) (lower bound over all games with a known activity turn: 33.9% [25-45] (20/59)), gap 1420 (364 to 5178); activity first 66.1% [55-75] (39/59) (enabler never seen in 18), activity-to-enabler gap 2169 (886 to 4953). (b) 42 got the enabler: activity before 47.6% [35-60] (20/42), within 2,000 after 26.2% [17-39] (11/42), later or never 26.2% [17-39] (11/42); gap when soon 376 (222 to 730)
- strong: (a) 138 decided games did it: enabler already 42.8% [36-50] (59/138) (lower bound over all games with a known activity turn: 42.8% [36-50] (59/138)), gap 912 (325 to 3561); activity first 57.2% [50-64] (79/138) (enabler never seen in 38), activity-to-enabler gap 2555 (1131 to 5845). (b) 106 got the enabler: activity before 39.6% [32-48] (42/106), within 2,000 after 32.1% [25-40] (34/106), later or never 28.3% [22-36] (30/106); gap when soon 454 (108 to 850)
- ordinary: (a) 132 decided games did it: enabler already 39.4% [33-47] (52/132) (lower bound over all games with a known activity turn: 39.4% [33-47] (52/132)), gap 754 (164 to 1587); activity first 60.6% [53-67] (80/132) (enabler never seen in 58), activity-to-enabler gap 1745 (668 to 4779). (b) 80 got the enabler: activity before 27.5% [20-36] (22/80), within 2,000 after 51.2% [42-60] (41/80), later or never 21.2% [15-30] (17/80); gap when soon 486 (130 to 1036)

### speed boots -> entering the Quest
- ascended: (a) 18 decided games did it: enabler already 44.4% [27-63] (8/18) (lower bound over all games with a known activity turn: 3.9% [3-6] (13/332)), gap 9387 (6534 to 16312); activity first 55.6% [37-73] (10/18) (enabler never seen in 5), activity-to-enabler gap 9847 (5971 to 16492). (b) 18 got the enabler: activity before 27.8% [14-47] (5/18), within 2,000 after 5.6% [1-21] (1/18), later or never 66.7% [47-82] (12/18); gap when soon 368 (368 to 368)
- near: (a) 4 decided games did it: enabler already 25.0% [6-64] (1/4) (lower bound over all games with a known activity turn: 1.5% [1-3] (5/326)), gap 12038 (12038 to 12038); activity first 75.0% [36-94] (3/4) (enabler never seen in 3), activity-to-enabler gap n/a. (b) 6 got the enabler: activity before 0.0% [0-31] (0/6), within 2,000 after 16.7% [4-50] (1/6), later or never 83.3% [50-96] (5/6); gap when soon 1702 (1702 to 1702)
- strong: (a) 22 decided games did it: enabler already 40.9% [26-58] (9/22) (lower bound over all games with a known activity turn: 2.7% [2-4] (18/658)), gap 9673 (6667 to 15686); activity first 59.1% [42-74] (13/22) (enabler never seen in 8), activity-to-enabler gap 9847 (5971 to 16492). (b) 24 got the enabler: activity before 20.8% [11-37] (5/24), within 2,000 after 8.3% [3-22] (2/24), later or never 70.8% [54-83] (17/24); gap when soon 1035 (702 to 1368)

### levitation item -> entering the Quest
- ascended: (a) 18 decided games did it: enabler already 88.9% [71-96] (16/18) (lower bound over all games with a known activity turn: 9.0% [7-12] (30/332)), gap 13774 (9026 to 17462); activity first 11.1% [4-29] (2/18) (enabler never seen in 0), activity-to-enabler gap 9738 (9684 to 9793). (b) 30 got the enabler: activity before 6.7% [2-18] (2/30), within 2,000 after 3.3% [1-14] (1/30), later or never 90.0% [77-96] (27/30); gap when soon 1528 (1528 to 1528)
- near: (a) 4 decided games did it: enabler already 25.0% [6-64] (1/4) (lower bound over all games with a known activity turn: 1.5% [1-3] (5/326)), gap 4594 (4594 to 4594); activity first 75.0% [36-94] (3/4) (enabler never seen in 1), activity-to-enabler gap 9168 (6929 to 11406). (b) 8 got the enabler: activity before 25.0% [9-54] (2/8), within 2,000 after 0.0% [0-25] (0/8), later or never 75.0% [46-91] (6/8); gap when soon n/a
- strong: (a) 22 decided games did it: enabler already 77.3% [60-88] (17/22) (lower bound over all games with a known activity turn: 5.3% [4-7] (35/658)), gap 13384 (8801 to 17386); activity first 22.7% [12-40] (5/22) (enabler never seen in 1), activity-to-enabler gap 9738 (8395 to 10796). (b) 38 got the enabler: activity before 10.5% [5-21] (4/38), within 2,000 after 2.6% [1-11] (1/38), later or never 86.8% [75-93] (33/38); gap when soon 1528 (1528 to 1528)

### speed boots -> reaching the Castle
- ascended: (a) 7 decided games did it: enabler already 57.1% [29-81] (4/7) (lower bound over all games with a known activity turn: 57.1% [29-81] (4/7)), gap 4778 (3227 to 14328); activity first 42.9% [19-71] (3/7) (enabler never seen in 1), activity-to-enabler gap 5936 (3756 to 8115). (b) 12 got the enabler: activity before 16.7% [6-40] (2/12), within 2,000 after 0.0% [0-18] (0/12), later or never 83.3% [60-94] (10/12); gap when soon n/a
- near: (a) 1 decided games did it: enabler already 0.0% [0-73] (0/1) (lower bound over all games with a known activity turn: 0.0% [0-73] (0/1)), gap n/a; activity first 100.0% [27-100] (1/1) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 1 got the enabler: activity before 0.0% [0-73] (0/1), within 2,000 after 0.0% [0-73] (0/1), later or never 100.0% [27-100] (1/1); gap when soon n/a
- strong: (a) 8 decided games did it: enabler already 50.0% [25-75] (4/8) (lower bound over all games with a known activity turn: 50.0% [25-75] (4/8)), gap 4778 (3227 to 14328); activity first 50.0% [25-75] (4/8) (enabler never seen in 2), activity-to-enabler gap 5936 (3756 to 8115). (b) 13 got the enabler: activity before 15.4% [5-37] (2/13), within 2,000 after 0.0% [0-17] (0/13), later or never 84.6% [63-95] (11/13); gap when soon n/a

### levitation item -> reaching the Castle
- ascended: (a) 7 decided games did it: enabler already 85.7% [55-97] (6/7) (lower bound over all games with a known activity turn: 85.7% [55-97] (6/7)), gap 12824 (8880 to 28847); activity first 14.3% [3-45] (1/7) (enabler never seen in 0), activity-to-enabler gap 3433 (3433 to 3433). (b) 16 got the enabler: activity before 6.2% [1-24] (1/16), within 2,000 after 0.0% [0-14] (0/16), later or never 93.8% [76-99] (15/16); gap when soon n/a
- near: (a) 1 decided games did it: enabler already 100.0% [27-100] (1/1) (lower bound over all games with a known activity turn: 100.0% [27-100] (1/1)), gap 8077 (8077 to 8077); activity first 0.0% [0-73] (0/1) (enabler never seen in 0), activity-to-enabler gap n/a. (b) 2 got the enabler: activity before 0.0% [0-58] (0/2), within 2,000 after 0.0% [0-58] (0/2), later or never 100.0% [42-100] (2/2); gap when soon n/a
- strong: (a) 8 decided games did it: enabler already 87.5% [59-97] (7/8) (lower bound over all games with a known activity turn: 87.5% [59-97] (7/8)), gap 11023 (8122 to 24106); activity first 12.5% [3-41] (1/8) (enabler never seen in 0), activity-to-enabler gap 3433 (3433 to 3433). (b) 18 got the enabler: activity before 5.6% [1-21] (1/18), within 2,000 after 0.0% [0-13] (0/18), later or never 94.4% [79-99] (17/18); gap when soon n/a

### fire resistance gained -> entering Gehennom
- ascended: (a) 13 decided games did it: enabler already 84.6% [63-95] (11/13) (lower bound over all games with a known activity turn: 6.0% [4-9] (20/332)), gap 13383 (8828 to 18626); activity first 15.4% [5-37] (2/13) (enabler never seen in 2), activity-to-enabler gap n/a. (b) 19 got the enabler: activity before 0.0% [0-12] (0/19), within 2,000 after 0.0% [0-12] (0/19), later or never 100.0% [88-100] (19/19); gap when soon n/a
- near: (a) 1 decided games did it: enabler already 0.0% [0-73] (0/1) (lower bound over all games with a known activity turn: 1.7% [1-4] (4/235)), gap n/a; activity first 100.0% [27-100] (1/1) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 5 got the enabler: activity before 0.0% [0-35] (0/5), within 2,000 after 0.0% [0-35] (0/5), later or never 100.0% [65-100] (5/5); gap when soon n/a
- strong: (a) 14 decided games did it: enabler already 78.6% [57-91] (11/14) (lower bound over all games with a known activity turn: 4.2% [3-6] (24/567)), gap 13383 (8828 to 18626); activity first 21.4% [9-43] (3/14) (enabler never seen in 3), activity-to-enabler gap n/a. (b) 24 got the enabler: activity before 0.0% [0-10] (0/24), within 2,000 after 0.0% [0-10] (0/24), later or never 100.0% [90-100] (24/24); gap when soon n/a

### telepathy gained -> first time blinding yourself
- ascended: (a) 50 decided games did it: enabler already 66.0% [54-76] (33/50) (lower bound over all games with a known activity turn: 66.0% [54-76] (33/50)), gap 2387 (746 to 4956); activity first 34.0% [24-46] (17/50) (enabler never seen in 5), activity-to-enabler gap 814 (9 to 5780). (b) 54 got the enabler: activity before 22.2% [14-33] (12/54), within 2,000 after 25.9% [17-37] (14/54), later or never 51.9% [41-63] (28/54); gap when soon 429 (99 to 1070)
- near: (a) 22 decided games did it: enabler already 59.1% [42-74] (13/22) (lower bound over all games with a known activity turn: 59.1% [42-74] (13/22)), gap 1332 (230 to 3297); activity first 40.9% [26-58] (9/22) (enabler never seen in 9), activity-to-enabler gap n/a. (b) 32 got the enabler: activity before 3.1% [1-13] (1/32), within 2,000 after 25.0% [15-39] (8/32), later or never 71.9% [57-83] (23/32); gap when soon 868 (173 to 1392)
- strong: (a) 72 decided games did it: enabler already 63.9% [54-73] (46/72) (lower bound over all games with a known activity turn: 63.9% [54-73] (46/72)), gap 1952 (561 to 4797); activity first 36.1% [27-46] (26/72) (enabler never seen in 14), activity-to-enabler gap 814 (9 to 5780). (b) 86 got the enabler: activity before 15.1% [10-23] (13/86), within 2,000 after 25.6% [19-34] (22/86), later or never 59.3% [50-68] (51/86); gap when soon 568 (99 to 1295)
- ordinary: (a) 33 decided games did it: enabler already 69.7% [55-81] (23/33) (lower bound over all games with a known activity turn: 69.7% [55-81] (23/33)), gap 886 (265 to 1998); activity first 30.3% [19-45] (10/33) (enabler never seen in 6), activity-to-enabler gap 15 (12 to 70). (b) 65 got the enabler: activity before 6.2% [3-13] (4/65), within 2,000 after 26.2% [18-36] (17/65), later or never 67.7% [58-76] (44/65); gap when soon 400 (112 to 1046)

### priest protection -> first Dlvl 10
- ascended: (a) 48 decided games did it: enabler already 18.8% [11-30] (9/48) (lower bound over all games with a known activity turn: 18.8% [11-30] (9/48)), gap 3796 (2522 to 4809); activity first 81.2% [70-89] (39/48) (enabler never seen in 21), activity-to-enabler gap 6863 (5225 to 9921). (b) 28 got the enabler: activity before 64.3% [49-77] (18/28), within 2,000 after 3.6% [1-15] (1/28), later or never 32.1% [20-48] (9/28); gap when soon 364 (364 to 364)
- near: (a) 36 decided games did it: enabler already 16.7% [9-29] (6/36) (lower bound over all games with a known activity turn: 16.7% [9-29] (6/36)), gap 992 (728 to 1457); activity first 83.3% [71-91] (30/36) (enabler never seen in 20), activity-to-enabler gap 5314 (1341 to 7961). (b) 17 got the enabler: activity before 58.8% [39-76] (10/17), within 2,000 after 35.3% [19-55] (6/17), later or never 5.9% [1-23] (1/17); gap when soon 992 (728 to 1457)
- strong: (a) 84 decided games did it: enabler already 17.9% [12-26] (15/84) (lower bound over all games with a known activity turn: 17.9% [12-26] (15/84)), gap 2142 (992 to 4004); activity first 82.1% [74-88] (69/84) (enabler never seen in 41), activity-to-enabler gap 6468 (4238 to 9686). (b) 45 got the enabler: activity before 62.2% [50-73] (28/45), within 2,000 after 15.6% [9-26] (7/45), later or never 22.2% [14-34] (10/45); gap when soon 839 (674 to 1354)
- ordinary: (a) 26 decided games did it: enabler already 11.5% [5-26] (3/26) (lower bound over all games with a known activity turn: 11.5% [5-26] (3/26)), gap 687 (644 to 2967); activity first 88.5% [74-95] (23/26) (enabler never seen in 22), activity-to-enabler gap 3343 (3343 to 3343). (b) 8 got the enabler: activity before 12.5% [3-41] (1/8), within 2,000 after 25.0% [9-54] (2/8), later or never 62.5% [35-84] (5/8); gap when soon 644 (622 to 665)

### priest protection -> first Dlvl 14
- ascended: (a) 21 decided games did it: enabler already 76.2% [59-88] (16/21) (lower bound over all games with a known activity turn: 76.2% [59-88] (16/21)), gap 4300 (1781 to 11438); activity first 23.8% [12-41] (5/21) (enabler never seen in 3), activity-to-enabler gap 13427 (7313 to 19541). (b) 28 got the enabler: activity before 7.1% [2-19] (2/28), within 2,000 after 21.4% [12-36] (6/28), later or never 71.4% [56-83] (20/28); gap when soon 1461 (541 to 1781)
- near: (a) 13 decided games did it: enabler already 23.1% [10-46] (3/13) (lower bound over all games with a known activity turn: 23.1% [10-46] (3/13)), gap 4093 (2792 to 4893); activity first 76.9% [54-90] (10/13) (enabler never seen in 6), activity-to-enabler gap 1988 (189 to 3768). (b) 15 got the enabler: activity before 26.7% [13-48] (4/15), within 2,000 after 6.7% [2-25] (1/15), later or never 66.7% [46-83] (10/15); gap when soon 1492 (1492 to 1492)
- strong: (a) 34 decided games did it: enabler already 55.9% [42-69] (19/34) (lower bound over all games with a known activity turn: 55.9% [42-69] (19/34)), gap 4093 (1698 to 9196); activity first 44.1% [31-58] (15/34) (enabler never seen in 9), activity-to-enabler gap 2471 (474 to 3817). (b) 43 got the enabler: activity before 14.0% [7-25] (6/43), within 2,000 after 16.3% [9-27] (7/43), later or never 69.8% [57-80] (30/43); gap when soon 1492 (824 to 1698)
- ordinary: (a) 1 decided games did it: enabler already 0.0% [0-73] (0/1) (lower bound over all games with a known activity turn: 0.0% [0-73] (0/1)), gap n/a; activity first 100.0% [27-100] (1/1) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 8 got the enabler: activity before 0.0% [0-25] (0/8), within 2,000 after 0.0% [0-25] (0/8), later or never 100.0% [75-100] (8/8); gap when soon n/a

### priest protection -> killing Medusa
- ascended: (a) 14 decided games did it: enabler already 85.7% [65-95] (12/14) (lower bound over all games with a known activity turn: 9.4% [7-12] (31/330)), gap 14580 (12335 to 19938); activity first 14.3% [5-35] (2/14) (enabler never seen in 1), activity-to-enabler gap 7779 (7779 to 7779). (b) 29 got the enabler: activity before 3.4% [1-14] (1/29), within 2,000 after 0.0% [0-9] (0/29), later or never 96.6% [86-99] (28/29); gap when soon n/a
- near: (a) 5 decided games did it: enabler already 80.0% [44-95] (4/5) (lower bound over all games with a known activity turn: 3.9% [3-6] (14/358)), gap 10727 (4459 to 17130); activity first 20.0% [5-56] (1/5) (enabler never seen in 1), activity-to-enabler gap n/a. (b) 14 got the enabler: activity before 0.0% [0-16] (0/14), within 2,000 after 0.0% [0-16] (0/14), later or never 100.0% [84-100] (14/14); gap when soon n/a
- strong: (a) 19 decided games did it: enabler already 84.2% [66-94] (16/19) (lower bound over all games with a known activity turn: 6.5% [5-8] (45/688)), gap 14580 (10747 to 19744); activity first 15.8% [6-34] (3/19) (enabler never seen in 2), activity-to-enabler gap 7779 (7779 to 7779). (b) 43 got the enabler: activity before 2.3% [1-10] (1/43), within 2,000 after 0.0% [0-6] (0/43), later or never 97.7% [90-99] (42/43); gap when soon n/a

### priest protection -> entering the Quest
- ascended: (a) 18 decided games did it: enabler already 77.8% [59-90] (14/18) (lower bound over all games with a known activity turn: 9.0% [7-12] (30/332)), gap 8642 (5522 to 12661); activity first 22.2% [10-41] (4/18) (enabler never seen in 2), activity-to-enabler gap 2960 (1612 to 4309). (b) 29 got the enabler: activity before 6.9% [2-19] (2/29), within 2,000 after 6.9% [2-19] (2/29), later or never 86.2% [73-94] (25/29); gap when soon 756 (636 to 876)
- near: (a) 4 decided games did it: enabler already 25.0% [6-64] (1/4) (lower bound over all games with a known activity turn: 3.1% [2-5] (10/326)), gap 13514 (13514 to 13514); activity first 75.0% [36-94] (3/4) (enabler never seen in 1), activity-to-enabler gap 2356 (2184 to 2529). (b) 14 got the enabler: activity before 14.3% [5-35] (2/14), within 2,000 after 0.0% [0-16] (0/14), later or never 85.7% [65-95] (12/14); gap when soon n/a
- strong: (a) 22 decided games did it: enabler already 68.2% [51-82] (15/22) (lower bound over all games with a known activity turn: 6.1% [5-8] (40/658)), gap 9014 (5612 to 13122); activity first 31.8% [18-49] (7/22) (enabler never seen in 3), activity-to-enabler gap 2356 (1575 to 3440). (b) 43 got the enabler: activity before 9.3% [4-19] (4/43), within 2,000 after 4.7% [2-13] (2/43), later or never 86.0% [75-93] (37/43); gap when soon 756 (636 to 876)

### priest protection -> entering Gehennom
- ascended: (a) 13 decided games did it: enabler already 84.6% [63-95] (11/13) (lower bound over all games with a known activity turn: 9.3% [7-12] (31/332)), gap 21637 (16904 to 24566); activity first 15.4% [5-37] (2/13) (enabler never seen in 1), activity-to-enabler gap 2636 (2636 to 2636). (b) 29 got the enabler: activity before 3.4% [1-14] (1/29), within 2,000 after 0.0% [0-9] (0/29), later or never 96.6% [86-99] (28/29); gap when soon n/a
- near: (a) 1 decided games did it: enabler already 100.0% [27-100] (1/1) (lower bound over all games with a known activity turn: 3.4% [2-6] (8/235)), gap 17469 (17469 to 17469); activity first 0.0% [0-73] (0/1) (enabler never seen in 0), activity-to-enabler gap n/a. (b) 14 got the enabler: activity before 0.0% [0-16] (0/14), within 2,000 after 0.0% [0-16] (0/14), later or never 100.0% [84-100] (14/14); gap when soon n/a
- strong: (a) 14 decided games did it: enabler already 85.7% [65-95] (12/14) (lower bound over all games with a known activity turn: 6.9% [5-9] (39/567)), gap 21299 (16403 to 24141); activity first 14.3% [5-35] (2/14) (enabler never seen in 1), activity-to-enabler gap 2636 (2636 to 2636). (b) 43 got the enabler: activity before 2.3% [1-10] (1/43), within 2,000 after 0.0% [0-6] (0/43), later or never 97.7% [90-99] (42/43); gap when soon n/a

## 3. When the enablers and activities first happen (true firsts only: exact, or seen inside the unbroken recording)

- ascended: pickaxe n=71 median 2478; dig n=80 median 2461; bag n=71 median 2983; marker n=37 median 4589; refl n=28 median 12310; uhorn n=49 median 6722; heist n=18 median 10642; prot n=29 median 12057; theft n=14 median 887; sacr n=79 median 2108; gift n=305 median 13654; E n=295 median 13990; P n=295 median 14552; Excalibur n=45 median 13071; Med n=330 median 31942; Q n=332 median 24462; M n=332 median 1128; T n=332 median 3420; S n=330 median 9202
- near: pickaxe n=49 median 2321; dig n=54 median 2176; bag n=46 median 2318; marker n=26 median 3372; refl n=16 median 7698; uhorn n=30 median 6051; heist n=11 median 5780; prot n=23 median 4703; theft n=14 median 1013; sacr n=59 median 2095; gift n=301 median 10082; E n=301 median 12252; P n=310 median 13470; Excalibur n=66 median 10602; Med n=358 median 29120; Q n=326 median 21214; M n=364 median 1259; T n=363 median 3578; S n=358 median 7772
- ordinary: pickaxe n=96 median 2372; dig n=112 median 2298; bag n=84 median 1612; marker n=53 median 2803; refl n=6 median 4264; uhorn n=22 median 6296; prot n=11 median 3798; sacr n=132 median 1689

## 3b. Exact events (dumplog)

```
{
 "games": 698,
 "excalibur": {
  "games": 111,
  "roles": {
   "Val": 37,
   "Sam": 23,
   "Kni": 43,
   "Mon": 3,
   "Pri": 3,
   "Rog": 1,
   "Arc": 1
  },
  "turn": [
   4270,
   11799,
   23970
  ],
  "Minetown": {
   "before": {
    "k": 23,
    "n": 111,
    "pct": 20.7,
    "ci90": [
     15,
     28
    ]
   },
   "gap_to": [
    -20908,
    -7900,
    -986
   ]
  },
  "Sokoban entry": {
   "before": {
    "k": 48,
    "n": 111,
    "pct": 43.2,
    "ci90": [
     36,
     51
    ]
   },
   "gap_to": [
    -15945,
    -3526,
    1814
   ]
  },
  "Sokoban prize": {
   "before": {
    "k": 49,
    "n": 93,
    "pct": 52.7,
    "ci90": [
     44,
     61
    ]
   },
   "gap_to": [
    -7810,
    1947,
    6478
   ]
  },
  "luckstone": {
   "before": {
    "k": 48,
    "n": 95,
    "pct": 50.5,
    "ci90": [
     42,
     59
    ]
   },
   "gap_to": [
    -10948,
    1327,
    6348
   ]
  },
  "Medusa": {
   "before": {
    "k": 90,
    "n": 110,
    "pct": 81.8,
    "ci90": [
     75,
     87
    ]
   },
   "gap_to": [
    4782,
    14378,
    21707
   ]
  },
  "Quest entry": {
   "before": {
    "k": 74,
    "n": 106,
    "pct": 69.8,
    "ci90": [
     62,
     77
    ]
   },
   "gap_to": [
    -2161,
    7864,
    13236
   ]
  }
 },
 "wishes": {
  "games_with_a_wish": 576,
  "first_wish_turn": [
   9247,
   21862,
   34281
  ],
  "marker_wished": {
   "k": 319,
   "n": 576,
   "pct": 55.4,
   "ci90": [
    52,
    59
   ]
  },
  "first_marker_wish_turn": [
   28689,
   37814,
   49469
  ],
  "first_wish_is_marker": {
   "k": 38,
   "n": 576,
   "pct": 6.6,
   "ci90": [
    5,
    9
   ]
  },
  "marker_wish_before_medusa": {
   "k": 41,
   "n": 316,
   "pct": 13.0,
   "ci90": [
    10,
    16
   ]
  },
  "first_wish_before_medusa": {
   "k": 366,
   "n": 570,
   "pct": 64.2,
   "ci90": [
    61,
    67
   ]
  }
 },
 "sokoban_prize": {
  "games": 605,
  "bag": {
   "k": 280,
   "n": 605,
   "pct": 46.3,
   "ci90": [
    43,
    50
   ]
  },
  "bag_turn": [
   10248,
   14063,
   18665
  ],
  "bag_before_minetown": {
   "k": 8,
   "n": 280,
   "pct": 2.9,
   "ci90": [
    2,
    5
   ]
  },
  "amulet_turn": [
   10383,
   13873,
   18886
  ],
  "amulet_before_minetown": {
   "k": 17,
   "n": 325,
   "pct": 5.2,
   "ci90": [
    4,
    8
   ]
  }
 }
}
```

## 4. Digging tool before the first vault heist, Archeologists against the rest (strong)

```
{
 "Arc": {
  "table_activity": {
   "decided_games_with_activity": 4,
   "enabler_already": {
    "k": 4,
    "n": 4,
    "pct": 100.0,
    "ci90": [
     60,
     100
    ]
   },
   "gap_enabler_to_activity": [
    318,
    1344,
    5302
   ],
   "activity_without_enabler_yet": {
    "k": 0,
    "n": 4,
    "pct": 0.0,
    "ci90": [
     0,
     40
    ]
   },
   "of_which_enabler_never_seen": 0,
   "gap_activity_to_enabler": null,
   "lower_bound_enabler_seen_before": {
    "k": 4,
    "n": 4,
    "pct": 100.0,
    "ci90": [
     60,
     100
    ]
   }
  },
  "table_enabler": {
   "games_with_enabler": 11,
   "activity_before": {
    "k": 0,
    "n": 11,
    "pct": 0.0,
    "ci90": [
     0,
     20
    ]
   },
   "within_2000_after": {
    "k": 2,
    "n": 11,
    "pct": 18.2,
    "ci90": [
     6,
     43
    ]
   },
   "later_or_never": {
    "k": 9,
    "n": 11,
    "pct": 81.8,
    "ci90": [
     57,
     94
    ]
   },
   "gap_when_within": [
    246,
    282,
    318
   ]
  }
 },
 "other roles": {
  "table_activity": {
   "decided_games_with_activity": 25,
   "enabler_already": {
    "k": 20,
    "n": 25,
    "pct": 80.0,
    "ci90": [
     64,
     90
    ]
   },
   "gap_enabler_to_activity": [
    4518,
    6842,
    10585
   ],
   "activity_without_enabler_yet": {
    "k": 5,
    "n": 25,
    "pct": 20.0,
    "ci90": [
     10,
     36
    ]
   },
   "of_which_enabler_never_seen": 0,
   "gap_activity_to_enabler": [
    530,
    934,
    1188
   ],
   "lower_bound_enabler_seen_before": {
    "k": 20,
    "n": 25,
    "pct": 80.0,
    "ci90": [
     64,
     90
    ]
   }
  },
  "table_enabler": {
   "games_with_enabler": 95,
   "activity_before": {
    "k": 5,
    "n": 95,
    "pct": 5.3,
    "ci90": [
     3,
     10
    ]
   },
   "within_2000_after": {
    "k": 1,
    "n": 95,
    "pct": 1.1,
    "ci90": [
     0,
     5
    ]
   },
   "later_or_never": {
    "k": 89,
    "n": 95,
    "pct": 93.7,
    "ci90": [
     88,
     97
    ]
   },
   "gap_when_within": [
    943,
    943,
    943
   ]
  }
 }
}
```

