# Where the first digging tool comes from

Reading guide: the fixed-window section (games recorded unbroken from the start) has a denominator that does not depend on when the tool turned up, and is the headline. The first-tool tables over-weight wands of digging, which are timed when first named (a late bound, median turn 42,000) while a pick-up is timed exactly. Produced by `tools/digtool_scan.py` (minisforum) and `tools/digtool_analyze.py`. Strong = ascenders and near-ascenders (rawN recordings, status-line pieces only); ordinary = the 5,000+ turn ordinary cohort without capped accounts; games of 1,000+ turns. Recordings are partial: every first-seen turn is a late bound, and a pick-axe that was already in the pack when recording began shows as "carried" with no source. See the method block in the scripts. Intervals are 90% Wilson.

### strong (ascended + near): 463 recorded games
- first tool seen at all (any form): 84.0% [81-87] (389/463)
- source decided (start, shop, dwarf, floor, wand; pick-up or purchase seen): 65.4% [62-69] (303/463)
- carried when first seen (pick-axe in the pack, no pick-up in the recording): 18.6% [16-22] (86/463); none seen: 16.0% [13-19] (74/463)

Source shares among decided games (90% Wilson), and among the 126 games whose recording is unbroken from the start to the pick-up (exact first tool):

| source | all decided | exact (unbroken) |
|---|---|---|
| (a) starting inventory (Archeologist) | 8.6% [6-12] (26/303) | 20.6% [15-27] (26/126) |
| (b/d) taken at a dwarf kill | 17.5% [14-21] (53/303) | 38.9% [32-46] (49/126) |
| (c) floor, no dwarf kill seen | 12.2% [9-16] (37/303) | 18.3% [13-25] (23/126) |
| (c) bought | 0.0% [0-1] (0/303) | 0.0% [0-2] (0/126) |
| (e) wand of digging (first named) | 61.7% [57-66] (187/303) | 22.2% [17-29] (28/126) |

Where the dwarf pick was taken (n=53): Mines level 1 49.1% [38-60] (26/53); Mines level 2 22.6% [15-33] (12/53); main dungeon 13.2% [7-23] (7/53); Minetown 9.4% [5-18] (5/53); below Minetown 3.8% [1-11] (2/53); Mines level 3 or deeper, above or at Minetown (Minetown level not seen) 1.9% [0-8] (1/53)
Where a floor pick-up (no dwarf kill seen) happened (n=37): main dungeon 62.2% [49-74] (23/37); Mines level 1 18.9% [11-31] (7/37); Minetown 5.4% [2-15] (2/37); Mines level 2 5.4% [2-15] (2/37); below Minetown 2.7% [1-11] (1/37); Mines level 3 or deeper, above or at Minetown (Minetown level not seen) 2.7% [1-11] (1/37); unknown 2.7% [1-11] (1/37)
Mines share of decided games: dwarf pick in the Mines 15.2% [12-19] (46/303); any pick-up (dwarf or floor) in the Mines 19.5% [16-23] (59/303)
Mines level of the first pick-up in the Mines (n=59): Mines level 1 55.9% [45-66] (33/59); Mines level 2 23.7% [16-34] (14/59); Minetown 11.9% [7-21] (7/59); below Minetown 5.1% [2-12] (3/59); Mines level 3 or deeper, above or at Minetown (Minetown level not seen) 3.4% [1-10] (2/59)
Dlvl of that pick-up: 5 (4 to 5), n=59; turn: 2032 (1500 to 3498), n=59
Turn of the first digging tool by source (median, quartiles): dwarf 2478 (1503 to 3498), n=53; floor 3719 (1729 to 22663), n=37; shop n/a; wand 42359 (21638 to 57928), n=187
Pick-axe or mattock in hand (start, pick-up, purchase, or first seen in the pack): 51.6% [48-55] (239/463)
- 5000 turns after getting it, recording unbroken that far (167 games): dug a pit or hole 19.2% [15-25] (32/167); first dig down in the Mines 15.6% [8-29] (5/32) of those, in the main dungeon 84.4% [71-92] (27/32); dug down on a Mines level at least once 5.4% [3-9] (9/167) of the 167; turns to the first dig down (non-Archeologists) 410 (123 to 1923), n=31
- 20000 turns after getting it, recording unbroken that far (111 games): dug a pit or hole 24.3% [18-32] (27/111); first dig down in the Mines 7.4% [2-20] (2/27) of those, in the main dungeon 92.6% [80-98] (25/27); dug down on a Mines level at least once 3.6% [2-8] (4/111) of the 111; turns to the first dig down (non-Archeologists) 410 (123 to 4250), n=27
- vault heists (data/vaultheist-rows.json: ledger detector, a lower bound): 37 of the 239 games with a pick-axe or mattock have a first heist on record, 32 of them after the pick was in hand (13.4% [10-17] (32/239) of the pick holders); 16 of those 32 heists were entered by digging an opening in the wall seen in the recording

### ascended: 231 recorded games
- first tool seen at all (any form): 90.0% [86-93] (208/231)
- source decided (start, shop, dwarf, floor, wand; pick-up or purchase seen): 71.4% [66-76] (165/231)
- carried when first seen (pick-axe in the pack, no pick-up in the recording): 18.6% [15-23] (43/231); none seen: 10.0% [7-14] (23/231)

Source shares among decided games (90% Wilson), and among the 68 games whose recording is unbroken from the start to the pick-up (exact first tool):

| source | all decided | exact (unbroken) |
|---|---|---|
| (a) starting inventory (Archeologist) | 9.7% [7-14] (16/165) | 23.5% [16-33] (16/68) |
| (b/d) taken at a dwarf kill | 15.8% [12-21] (26/165) | 35.3% [26-45] (24/68) |
| (c) floor, no dwarf kill seen | 10.3% [7-15] (17/165) | 16.2% [10-25] (11/68) |
| (c) bought | 0.0% [0-2] (0/165) | 0.0% [0-4] (0/68) |
| (e) wand of digging (first named) | 64.2% [58-70] (106/165) | 25.0% [17-34] (17/68) |

Where the dwarf pick was taken (n=26): Mines level 1 53.8% [38-69] (14/26); Mines level 2 26.9% [15-43] (7/26); main dungeon 7.7% [3-21] (2/26); Minetown 7.7% [3-21] (2/26); below Minetown 3.8% [1-16] (1/26)
Where a floor pick-up (no dwarf kill seen) happened (n=17): main dungeon 64.7% [45-81] (11/17); Mines level 1 23.5% [11-43] (4/17); Minetown 5.9% [1-23] (1/17); Mines level 2 5.9% [1-23] (1/17)
Mines share of decided games: dwarf pick in the Mines 14.5% [11-20] (24/165); any pick-up (dwarf or floor) in the Mines 18.2% [14-24] (30/165)
Mines level of the first pick-up in the Mines (n=30): Mines level 1 60.0% [45-73] (18/30); Mines level 2 26.7% [16-41] (8/30); Minetown 10.0% [4-23] (3/30); below Minetown 3.3% [1-14] (1/30)
Dlvl of that pick-up: 4 (4 to 5), n=30; turn: 2347 (1500 to 3600), n=30
Turn of the first digging tool by source (median, quartiles): dwarf 2482 (1559 to 3555), n=26; floor 4118 (1983 to 15208), n=17; shop n/a; wand 49768 (28401 to 62088), n=106
Pick-axe or mattock in hand (start, pick-up, purchase, or first seen in the pack): 59.7% [54-65] (138/231)
- 5000 turns after getting it, recording unbroken that far (97 games): dug a pit or hole 15.5% [10-22] (15/97); first dig down in the Mines 13.3% [5-33] (2/15) of those, in the main dungeon 86.7% [67-95] (13/15); dug down on a Mines level at least once 4.1% [2-9] (4/97) of the 97; turns to the first dig down (non-Archeologists) 288 (171 to 2415), n=15
- 20000 turns after getting it, recording unbroken that far (64 games): dug a pit or hole 23.4% [16-33] (15/64); first dig down in the Mines 6.7% [2-25] (1/15) of those, in the main dungeon 93.3% [75-98] (14/15); dug down on a Mines level at least once 4.7% [2-11] (3/64) of the 64; turns to the first dig down (non-Archeologists) 633 (171 to 11434), n=15
- vault heists (data/vaultheist-rows.json: ledger detector, a lower bound): 19 of the 138 games with a pick-axe or mattock have a first heist on record, 15 of them after the pick was in hand (10.9% [7-16] (15/138) of the pick holders); 7 of those 15 heists were entered by digging an opening in the wall seen in the recording

### near-ascended: 232 recorded games
- first tool seen at all (any form): 78.0% [73-82] (181/232)
- source decided (start, shop, dwarf, floor, wand; pick-up or purchase seen): 59.5% [54-65] (138/232)
- carried when first seen (pick-axe in the pack, no pick-up in the recording): 18.5% [15-23] (43/232); none seen: 22.0% [18-27] (51/232)

Source shares among decided games (90% Wilson), and among the 58 games whose recording is unbroken from the start to the pick-up (exact first tool):

| source | all decided | exact (unbroken) |
|---|---|---|
| (a) starting inventory (Archeologist) | 7.2% [4-12] (10/138) | 17.2% [11-27] (10/58) |
| (b/d) taken at a dwarf kill | 19.6% [15-26] (27/138) | 43.1% [33-54] (25/58) |
| (c) floor, no dwarf kill seen | 14.5% [10-20] (20/138) | 20.7% [13-31] (12/58) |
| (c) bought | 0.0% [0-2] (0/138) | 0.0% [0-4] (0/58) |
| (e) wand of digging (first named) | 58.7% [52-65] (81/138) | 19.0% [12-29] (11/58) |

Where the dwarf pick was taken (n=27): Mines level 1 44.4% [30-60] (12/27); main dungeon 18.5% [9-33] (5/27); Mines level 2 18.5% [9-33] (5/27); Minetown 11.1% [5-25] (3/27); below Minetown 3.7% [1-15] (1/27); Mines level 3 or deeper, above or at Minetown (Minetown level not seen) 3.7% [1-15] (1/27)
Where a floor pick-up (no dwarf kill seen) happened (n=20): main dungeon 60.0% [42-76] (12/20); Mines level 1 15.0% [6-32] (3/20); Minetown 5.0% [1-20] (1/20); below Minetown 5.0% [1-20] (1/20); Mines level 2 5.0% [1-20] (1/20); Mines level 3 or deeper, above or at Minetown (Minetown level not seen) 5.0% [1-20] (1/20); unknown 5.0% [1-20] (1/20)
Mines share of decided games: dwarf pick in the Mines 15.9% [11-22] (22/138); any pick-up (dwarf or floor) in the Mines 21.0% [16-27] (29/138)
Mines level of the first pick-up in the Mines (n=29): Mines level 1 51.7% [37-66] (15/29); Mines level 2 20.7% [11-35] (6/29); Minetown 13.8% [6-27] (4/29); below Minetown 6.9% [2-19] (2/29); Mines level 3 or deeper, above or at Minetown (Minetown level not seen) 6.9% [2-19] (2/29)
Dlvl of that pick-up: 5 (4 to 6), n=29; turn: 1983 (1418 to 3305), n=29
Turn of the first digging tool by source (median, quartiles): dwarf 2462 (1503 to 3498), n=27; floor 3612 (1729 to 25948), n=20; shop n/a; wand 38195 (19880 to 49370), n=81
Pick-axe or mattock in hand (start, pick-up, purchase, or first seen in the pack): 43.5% [38-49] (101/232)
- 5000 turns after getting it, recording unbroken that far (70 games): dug a pit or hole 24.3% [17-34] (17/70); first dig down in the Mines 17.6% [7-37] (3/17) of those, in the main dungeon 82.4% [63-93] (14/17); dug down on a Mines level at least once 7.1% [4-14] (5/70) of the 70; turns to the first dig down (non-Archeologists) 432 (6 to 908), n=16
- 20000 turns after getting it, recording unbroken that far (47 games): dug a pit or hole 25.5% [17-37] (12/47); first dig down in the Mines 8.3% [2-30] (1/12) of those, in the main dungeon 91.7% [70-98] (11/12); dug down on a Mines level at least once 2.1% [0-9] (1/47) of the 47; turns to the first dig down (non-Archeologists) 334 (4 to 908), n=12
- vault heists (data/vaultheist-rows.json: ledger detector, a lower bound): 18 of the 101 games with a pick-axe or mattock have a first heist on record, 17 of them after the pick was in hand (16.8% [12-24] (17/101) of the pick holders); 9 of those 17 heists were entered by digging an opening in the wall seen in the recording

### ordinary: 279 recorded games
- first tool seen at all (any form): 66.7% [62-71] (186/279)
- source decided (start, shop, dwarf, floor, wand; pick-up or purchase seen): 47.0% [42-52] (131/279)
- carried when first seen (pick-axe in the pack, no pick-up in the recording): 19.7% [16-24] (55/279); none seen: 33.3% [29-38] (93/279)

Source shares among decided games (90% Wilson), and among the 116 games whose recording is unbroken from the start to the pick-up (exact first tool):

| source | all decided | exact (unbroken) |
|---|---|---|
| (a) starting inventory (Archeologist) | 14.5% [10-20] (19/131) | 16.4% [12-23] (19/116) |
| (b/d) taken at a dwarf kill | 39.7% [33-47] (52/131) | 42.2% [35-50] (49/116) |
| (c) floor, no dwarf kill seen | 17.6% [13-24] (23/131) | 13.8% [9-20] (16/116) |
| (c) bought | 3.1% [1-7] (4/131) | 3.4% [2-7] (4/116) |
| (e) wand of digging (first named) | 25.2% [19-32] (33/131) | 24.1% [18-31] (28/116) |

Where the dwarf pick was taken (n=52): Mines level 2 25.0% [17-36] (13/52); Mines level 1 23.1% [15-34] (12/52); main dungeon 23.1% [15-34] (12/52); Mines level 3 or deeper, above or at Minetown (Minetown level not seen) 19.2% [12-30] (10/52); Minetown 5.8% [2-14] (3/52); below Minetown 3.8% [1-11] (2/52)
Where a floor pick-up (no dwarf kill seen) happened (n=23): main dungeon 43.5% [28-60] (10/23); Mines level 1 21.7% [11-38] (5/23); Mines level 2 17.4% [8-34] (4/23); Mines level 3 or deeper, above or at Minetown (Minetown level not seen) 13.0% [5-29] (3/23); Minetown 4.3% [1-17] (1/23)
Mines share of decided games: dwarf pick in the Mines 30.5% [24-37] (40/131); any pick-up (dwarf or floor) in the Mines 40.5% [34-48] (53/131)
Mines level of the first pick-up in the Mines (n=53): Mines level 2 32.1% [23-43] (17/53); Mines level 1 32.1% [23-43] (17/53); Mines level 3 or deeper, above or at Minetown (Minetown level not seen) 24.5% [16-35] (13/53); Minetown 7.5% [3-16] (4/53); below Minetown 3.8% [1-11] (2/53)
Dlvl of that pick-up: 5 (4 to 6), n=53; turn: 2883 (1882 to 4767), n=53
Turn of the first digging tool by source (median, quartiles): dwarf 2905 (2036 to 4675), n=52; floor 3520 (1877 to 7346), n=23; shop 3693 (3425 to 3962), n=4; wand 2909 (1432 to 5090), n=33
Pick-axe or mattock in hand (start, pick-up, purchase, or first seen in the pack): 42.7% [38-48] (119/279)
- 5000 turns after getting it, recording unbroken that far (70 games): dug a pit or hole 7.1% [4-14] (5/70); first dig down in the Mines 60.0% [27-86] (3/5) of those, in the main dungeon 40.0% [14-73] (2/5); dug down on a Mines level at least once 4.3% [2-10] (3/70) of the 70; turns to the first dig down (non-Archeologists) 3218 (189 to 4076), n=5
- 20000 turns after getting it, recording unbroken that far (59 games): dug a pit or hole 6.8% [3-14] (4/59); first dig down in the Mines 50.0% [18-82] (2/4) of those, in the main dungeon 50.0% [18-82] (2/4); dug down on a Mines level at least once 3.4% [1-10] (2/59) of the 59; turns to the first dig down (non-Archeologists) 1703 (189 to 3218), n=4
- vault heists: the vault scan covers the strong games only

## End-of-game inventory (dumplogs, all strong games with an inventory, recorded or not)
- ascended: digging tool in the final inventory or a container 78.8% [75-82] (264/335) (pick-axe or mattock 24.8% [21-29] (83/335); wand of digging 76.7% [73-80] (257/335))
- near: digging tool in the final inventory or a container 93.0% [90-95] (344/370) (pick-axe or mattock 59.5% [55-64] (220/370); wand of digging 87.3% [84-90] (323/370))

## Strong players whose first digging tool was not taken in the Mines (recorded strong games: 463, of which 404 not Mines)
- first tool: wand 46.3% [42-50] (187/404)
- first tool: carried 21.3% [18-25] (86/404)
- first tool: none seen 18.3% [15-22] (74/404)
- first tool: start 6.4% [5-9] (26/404)
- first tool: floor outside the Mines 5.9% [4-8] (24/404)
- first tool: dwarf outside the Mines 1.7% [1-3] (7/404)
- pick-axe or mattock at some point (seen, or in the final inventory): 78.0% [74-81] (315/404)
- any digging tool at some point (adds wands): 92.8% [90-95] (375/404)
- no digging tool seen, none in the final inventory (dumplog games only): 1.5% [1-3] (6/404)
- no digging tool seen, no dumplog to check: 5.7% [4-8] (23/404)

## Verbatim examples (message, Dlvl; last lines before the pick-up)

dwarf, below Minetown (turn 3498, Dlvl 11):
    T3485 D11 $ - 104 gold pieces (315 in total).
    T3496 D11 You kill the hobbit!
    T3496 D11 You are beginning to feel hungry.
    T3497 D11 There are several objects here.
    T3497 D11 Pick up what?
    T3498 D11 m - a pick-axe.

floor, main dungeon Dlvl 2 (turn 143, Dlvl 2):
    T142 D2 You see here a pick-axe.
    T143 D2 n - a pick-axe.
    T143 D2 # adjust
    T143 D2 What do you want to adjust? [a-n or ?*]
    T143 D2 Adjust letter to what [n-zA-Z] (? see used letters)?
    T143 D2 Moving: z - a pick-axe.

floor, Minetown (turn 2601, Dlvl 7):
    T2597 D7 You stop.
    T2597 D7 Your dog is in the way!
    T2601 D7 You see here a pick-axe.
    T2601 D7 You have a little trouble lifting a pick-axe.
    T2601 D7 Continue? [ynq] (q)
    T2601 D7 You have a little trouble lifting M - a pick-axe.

dwarf, main dungeon Dlvl 4 (turn 2671, Dlvl 4):
    T2662 D4 There is a dwarf corpse here; eat it? [ynq] (n)
    T2663 D4 This dwarf corpse is fatty.
    T2663 D4 You finish eating the dwarf corpse.
    T2671 D4 Pick up what?
    T2671 D4 $ - 114 gold pieces (278 in total).
    T2671 D4 T - a broad pick.

floor, unknown (turn 35497, Dlvl None):
    T35496 DNone You have a little trouble lifting E - a food ration.
    T35496 DNone Your knapsack cannot accommodate any more items.
    T35497 DNone Amulets
    T35497 DNone ('"')
    T35497 DNone x - an uncursed ring called shock resistance?
    T35497 DNone q - a rustproof pick-axe

Gnome-cue check (two or more gnome-family mentions on the visit) against the dumplog-based Mines stretch, strong visits of 30+ turns on Dlvl 13 or shallower: finds 49.9% [48-52] (698/1399) of Mines visits, and 13.4% [13-14] (933/6959) of non-Mines visits are called Mines. The ordinary games rest on this cue, so their Mines shares are a rough lower bound.

## Fixed windows: games recorded unbroken from the start to turn T
Unlike the first-tool shares above, this denominator does not depend on when the tool turned up: every game here was watched from turn 5 or earlier to turn T without a gap.

By turn 3000:
- ascended (59 games): digging tool in hand by turn 3000 66.1% [55-75] (39/59); first tool by source: dwarf in the Mines 35.9% [25-49] (14/39); wand 20.5% [12-33] (8/39); carried 15.4% [8-27] (6/39); start 12.8% [6-24] (5/39); floor in the Mines 7.7% [3-18] (3/39); dwarf outside the Mines 5.1% [2-14] (2/39); floor outside the Mines 2.6% [1-11] (1/39)
- near-ascended (56 games): digging tool in hand by turn 3000 55.4% [44-66] (31/56); first tool by source: dwarf in the Mines 38.7% [26-53] (12/31); floor in the Mines 16.1% [8-30] (5/31); wand 12.9% [6-26] (4/31); carried 12.9% [6-26] (4/31); start 9.7% [4-22] (3/31); floor outside the Mines 6.5% [2-18] (2/31); dwarf outside the Mines 3.2% [1-13] (1/31)
- ordinary (140 games): digging tool in hand by turn 3000 49.3% [42-56] (69/140); first tool by source: dwarf in the Mines 26.1% [18-36] (18/69); carried 18.8% [12-28] (13/69); start 15.9% [10-24] (11/69); wand 15.9% [10-24] (11/69); dwarf outside the Mines 8.7% [5-16] (6/69); floor in the Mines 7.2% [4-14] (5/69); floor outside the Mines 5.8% [3-12] (4/69); shop 1.4% [0-6] (1/69)

By turn 5000:
- ascended (49 games): digging tool in hand by turn 5000 83.7% [73-91] (41/49); first tool by source: dwarf in the Mines 31.7% [21-44] (13/41); wand 22.0% [13-34] (9/41); carried 14.6% [8-26] (6/41); start 12.2% [6-23] (5/41); floor in the Mines 9.8% [4-20] (4/41); dwarf outside the Mines 4.9% [2-14] (2/41); floor outside the Mines 4.9% [2-14] (2/41)
- near-ascended (45 games): digging tool in hand by turn 5000 80.0% [69-88] (36/45); first tool by source: dwarf in the Mines 36.1% [24-50] (13/36); wand 22.2% [13-35] (8/36); floor in the Mines 13.9% [7-26] (5/36); floor outside the Mines 11.1% [5-23] (4/36); start 8.3% [3-19] (3/36); dwarf outside the Mines 5.6% [2-15] (2/36); carried 2.8% [1-12] (1/36)
- ordinary (108 games): digging tool in hand by turn 5000 75.9% [69-82] (82/108); first tool by source: dwarf in the Mines 29.3% [22-38] (24/82); carried 19.5% [13-28] (16/82); wand 14.6% [9-22] (12/82); dwarf outside the Mines 9.8% [6-16] (8/82); start 7.3% [4-14] (6/82); floor in the Mines 7.3% [4-14] (6/82); floor outside the Mines 7.3% [4-14] (6/82); shop 4.9% [2-10] (4/82)

By turn 10000:
- ascended (29 games): digging tool in hand by turn 10000 86.2% [73-94] (25/29); first tool by source: dwarf in the Mines 32.0% [19-48] (8/25); wand 28.0% [16-44] (7/25); carried 12.0% [5-27] (3/25); floor in the Mines 12.0% [5-27] (3/25); start 12.0% [5-27] (3/25); floor outside the Mines 4.0% [1-16] (1/25)
- near-ascended (18 games): digging tool in hand by turn 10000 94.4% [79-99] (17/18); first tool by source: dwarf in the Mines 41.2% [24-61] (7/17); wand 23.5% [11-43] (4/17); start 11.8% [4-30] (2/17); floor in the Mines 11.8% [4-30] (2/17); floor outside the Mines 5.9% [1-23] (1/17); dwarf outside the Mines 5.9% [1-23] (1/17)
- ordinary (13 games): digging tool in hand by turn 10000 84.6% [63-95] (11/13); first tool by source: wand 45.5% [24-68] (5/11); dwarf in the Mines 27.3% [11-52] (3/11); floor in the Mines 18.2% [6-43] (2/11); carried 9.1% [2-32] (1/11)

Pooled strong (ascended + near-ascended) from the fixed windows:
- by turn 3000 (115 games watched from the start): digging tool in hand 60.9% [53-68] (70/115); of those, picked up in the Mines 48.6% [39-58] (34/70), Archeologist start 11.4% [7-19] (8/70)
- by turn 5000 (94 games watched from the start): digging tool in hand 81.9% [75-88] (77/94); of those, picked up in the Mines 45.5% [36-55] (35/77), Archeologist start 10.4% [6-18] (8/77)
- by turn 10000 (47 games watched from the start): digging tool in hand 89.4% [80-95] (42/47); of those, picked up in the Mines 47.6% [35-60] (20/42), Archeologist start 11.9% [6-23] (5/42)

What the data cannot answer: recordings are partial (games whose pick-up falls outside the recorded stretch show only as carried); the Mines test is a gnome-mention cue plus the dumplog branch level, so a Mines level visited twice or a main-dungeon level with several gnomes can be misread; a wand of digging is timed when first named, not when found; bought and taken items are told apart only by the message; pet kills and hero kills are not separated; digging tools stolen, dropped or lost are not tracked; the unrecorded half of each game is silent.
