# Shops and gold without the credit loops: summary

Status: finished, uncommitted. Nothing was pushed. Detail tables follow the summary (sections 1 to 3). Scripts: `tools/shopgold2_extract.py` (quadro), `shopgold2_windows.py`, `shopgold2_gold.py` (quadro), `shopgold2_analyze.py`, `shopgold2_report.py`. Data: `data/shopgold2-{windows,tables,gold,protection-rows}.json`.

## What changed, in short

1. **Two loops, not one.** Besides the pet credit cloning loop (11 games, 9 accounts, 3 ascender games from 2 accounts) there is a second sell and buy-back loop that needs no pet: efot (ascender, 9 games, 5 of them ascensions) drops a sack with 15,000 gold in a shop, sells the contents (131 gold), picks it up and pays the 352 price from the credit that the gold in the sack created, then repeats every 4 turns. The log of game 1791729823 turns 4,910 to 4,935 shows it. It looks like the same engine as the clone loop: gold inside a dropped bag counts as credit, and credit pays for the buy-back. Smaller repeats of the same sale (SlipperyJim, Sathar, levoittiel, Brudee, choedev) are caught by the same rule but are not frame-checked, so treat those as candidates.
2. **Removed by window, not by account.** Of all shop sale gold, the clone windows hold 20% (ascenders) and 20% (near-ascenders), the resale windows 18% and 13%. Of all purchases, 23% and 23% fall in windows (mostly bag buy-backs, 132 of 180 for ascenders).
3. **Purchases counted correctly.** The earlier purchase tables merged two different purchases at the same price on the same turn (141 such pairs). They now count separately (ascenders 583 ordinary purchases outside windows, near-ascenders 854), so some counts rise even with loops out.

## Old against new

| quantity | before | now (loops out) |
|---|---|---|
| tools, share of ordinary purchases (ascenders / near) | 21% / 30% (first claim 35% was the loop) | 20% (16-23) / 23% (20-26) |
| tools, share of purchase gold | 10% / 13% | 9% (6-13) / 13% (9-17) |
| potions, share of purchase gold (ascenders) | 27% | 30% (20-36) |
| armor, share of purchases | 8% / 11% | 9% (6-13) / 12% (9-14) |
| shop sales as share of all new gold (ascenders / near) | 5.7% / 5.7% | 3.3% / 3.8% ordinary; trick gold is 2.6% and 3.6% on top |
| shop sales as share of protection money, all purchases | 8% / 11% | 4% / 6% ordinary; trick 4% / 5% |
| shop sales as share of protection money, games recorded from turn 1 | 39% / 20% | 15% / 12% ordinary; trick 25% / 9% |
| buy items per 1k turns, Dlvl 1-4 / 5-9 / 10-14 / 15+ (ascenders; earlier rates as published) | 0.52 / 0.61 / 0.13 / 0.03 | 0.56 / 0.64 / 0.11 / 0.03 |
| sell items per 1k turns, same bands (ascenders) | 0.76 / 0.79 / 0.07 / 0.00 | 0.65 / 0.82 / 0.07 / 0.00 |
| buy items per 1k turns (near; earlier counts over the new turns) | 0.52 / 0.79 / 0.27 / 0.08 | 0.48 / 0.71 / 0.27 / 0.08 |
| sell items per 1k turns (near; earlier counts over the new turns) | 1.13 / 1.38 / 0.08 / 0.00 | 1.03 / 1.15 / 0.09 / 0.00 |
| pet thefts (ascenders / near) | 30 / 41 | 30 / 41 (unchanged; they are not in windows) |

The shape of the story survives: shopping is a Dlvl 2 to 8 activity, ascenders buy and sell about 0.6 to 0.8 items per 1,000 turns there and almost nothing below Dlvl 10, and pet theft sits on Dlvl 2 and 3. What shrinks is shop sales as a gold source: the early-money figure of 39% was mostly loop gold. Honest early sales are 15% of early protection money for ascenders and 12% for near-ascenders (29 purchases in 10 games and 74 in 21 games: small).

## How much of the trick accounts' protection money came from the trick

beginnerplayer's ascender games: 61% of the 38,352 gold they put into protection came from the cloning loop (about 23,400 gold). efot's ascender games: 44% of 16,758 (about 7,300), from the sack loop. bobapplepie: 62% of 9,450. Across all protection purchases the trick gold is about 3.7% of the gold ascenders offered (35,800 of 955,000) and 4.6% of near-ascenders' (20,100 of 442,000). The loops matter a lot to three or four accounts and little to the cohort.

## Remaining contamination (not removed)

- efot, choedev, nnnet, Brudee, Lemni still have 5 to 50 bag sales or credit lines outside the windows (credit that appears when a shopkeeper lacks cash is honest; efot's leftovers look like single sack sales around the loop). Their ordinary sales stay in the tables.
- Resale windows other than efot are candidates. If only efot is a loop, the resale windows shrink to 13,757 (ascender) and 8,545 (near) gold of sale. The sale share of new gold would then rise by about 0.4 points.
- Repeats on a single turn are not counted as loops (a stack sold at once), nor are loops whose item text changes every round (a bag counted by contents "17 items", "16 items" is matched by the first 40 characters, which covers it).
- Clone detector precision is still only partly validated (see `credclone-summary.md`).


Source: per-message records of the 794 recorded ascender and near-ascender games (334 and 460), shop messages from `tools/shopgold2_extract.py`,
trick windows from `tools/shopgold2_windows.py`, gold ledger from `tools/shopgold2_gold.py` (a copy of the gold audit with the windows relabelled), tables from `tools/shopgold2_analyze.py`.
Rates are per 1,000 observed turns (turns where the recording shows the purse; coverage is partial, so counts are lower bounds). Intervals are 90% from resampling accounts.

## What was removed, and how

The loops are removed by window, not by account. A window is a burst of loop rounds at one Dlvl: first round minus 3 turns to last round plus 40 turns. Events inside a window are tagged "trick" and kept apart. The same account's ordinary shopping outside windows stays in.

- **clone**: the pet credit cloning loop from the credit detector: 11 games, 9 accounts (beginnerplayer 3 games, bobapplepie, Terpander, plus six small cases: Perugi, khawaga, Lemni, Brudee, vikingjs, iab). In the five strong games every burst counts; in the six weak ones only bursts with a detected clone round.
- **resale**: a second pattern found in this redo, with no pet needed. The same sale (same Dlvl, shop, item text and price) repeats 4 or more times, each within 60 turns of the last, over 3 or more distinct turns. The largest case is efot, who drops a sack holding 15,000 gold in a shop, sells the sack's other contents (131 gold), picks the sack up and pays the 352 asking price from the credit the gold in the sack created, and repeats every 4 turns: about 16 rounds in 120 turns at one lighting store in game 1791729823, and 172 such sales in 9 games. Same engine as the clone loop (gold in a dropped bag becomes credit; credit pays the buy-back), no pet involved. Smaller resale cases: SlipperyJim, Sathar, levoittiel, Brudee, choedev, and some rounds inside the clone games. Not frame-checked except efot (read the message log).

| trick | ascender games / accounts | near games / accounts | ascender sale gold in windows | near sale gold in windows | ascender buy-backs (buybag) | near |
|---|---|---|---:|---:|---:|---:|
| clone | 3 / 2 | 8 / 8 | 23794 | 30173 | 132 | 15 |
| resale | 10 / 7 | 9 / 7 | 21428 | 18698 | 0 | 0 |

Credit minted in clone windows (credit detector totals): ascenders 87459, near-ascenders 155517. Cash actually drained from shopkeepers in those windows: 28897 and 25132.

- ascenders: of 121495 sale gold in shops, 23794 (20%) falls in clone windows and 21428 (18%) in resale windows; of 766 purchases, 180 (23%) are in windows (mostly bag buy-backs).
- near-ascenders: of 148408 sale gold in shops, 30173 (20%) falls in clone windows and 18698 (13%) in resale windows; of 1137 purchases, 267 (23%) are in windows (mostly bag buy-backs).

## 1. Shop buying, selling and stealing by level (windows removed)

Buy and sell items are ordinary purchases and sales; "sell gold" adds sales of a whole bag's contents. Steal = pet thefts (with the hero shoplifting, 3 events in total). The observed turns have the window turns taken out. Dlvl 1 has no shops. Shops exist only on Dlvl 2 to Medusa.

### ascenders

| Dlvl band | observed turns | games observed | buy items | buy gold | buy items per 1k (90%) | sell items | sell gold (incl. bag sales) | sell items per 1k (90%) | pet thefts | games buy / sell / theft |
|---|---:|---:|---:|---:|---|---:|---:|---|---:|---|
| 1-4 | 448594 | 254 | 250 | 26743 | 0.56 (0.39-0.75) | 292 | 34914 | 0.65 (0.44-0.94) | 22 | 63 / 51 / 10 |
| 5-9 | 461999 | 218 | 297 | 28743 | 0.64 (0.49-0.84) | 378 | 36810 | 0.82 (0.57-1.17) | 7 | 55 / 45 / 7 |
| 10-14 | 158321 | 145 | 18 | 3866 | 0.11 (0.03-0.18) | 11 | 2798 | 0.07 (0.00-0.14) | 1 | 8 / 3 / 1 |
| 15+ | 587492 | 118 | 18 | 1553 | 0.03 (0.01-0.05) | 2 | 1751 | 0.00 (0.00-0.01) | 0 | 6 / 1 / 0 |
| all | 1656406 | 262 | 583 | 60905 | 0.35 (0.28-0.45) | 683 | 76273 | 0.41 (0.29-0.59) | 30 | 85 / 78 / 17 |

| Dlvl | observed turns | games observed | buy items | buy gold | sell items | sell gold (incl. bag sales) | pet thefts | buys per 1k | sells per 1k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 111957 | 222 | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.00 |
| 2 | 89007 | 220 | 101 | 11576 | 100 | 18017 | 18 | 1.14 | 1.12 |
| 3 | 115482 | 215 | 76 | 7935 | 143 | 13153 | 3 | 0.66 | 1.24 |
| 4 | 132148 | 212 | 73 | 7232 | 49 | 3744 | 1 | 0.55 | 0.37 |
| 5 | 156684 | 205 | 78 | 7736 | 98 | 5026 | 1 | 0.50 | 0.62 |
| 6 | 105333 | 189 | 106 | 11420 | 116 | 16808 | 3 | 1.01 | 1.10 |
| 7 | 75639 | 164 | 69 | 5337 | 156 | 11424 | 3 | 0.91 | 2.06 |
| 8 | 72762 | 157 | 29 | 2273 | 7 | 3547 | 0 | 0.40 | 0.10 |
| 9 | 51581 | 142 | 15 | 1977 | 1 | 5 | 0 | 0.29 | 0.02 |
| 10 | 48115 | 137 | 12 | 2953 | 11 | 2798 | 1 | 0.25 | 0.23 |
| 11 | 36896 | 129 | 2 | 213 | 0 | 0 | 0 | 0.05 | 0.00 |
| 12 | 34414 | 123 | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.00 |
| 14 | 21720 | 111 | 4 | 700 | 0 | 0 | 0 | 0.18 | 0.00 |

### near-ascenders

| Dlvl band | observed turns | games observed | buy items | buy gold | buy items per 1k (90%) | sell items | sell gold (incl. bag sales) | sell items per 1k (90%) | pet thefts | games buy / sell / theft |
|---|---:|---:|---:|---:|---|---:|---:|---|---:|---|
| 1-4 | 559272 | 249 | 270 | 20638 | 0.48 (0.38-0.60) | 576 | 34333 | 1.03 (0.68-1.44) | 32 | 87 / 93 / 23 |
| 5-9 | 687955 | 239 | 486 | 47361 | 0.71 (0.54-0.94) | 790 | 63360 | 1.15 (0.74-1.72) | 8 | 97 / 80 / 8 |
| 10-14 | 212618 | 169 | 58 | 6305 | 0.27 (0.17-0.41) | 20 | 1758 | 0.09 (0.02-0.21) | 0 | 20 / 6 / 0 |
| 15+ | 481790 | 230 | 40 | 3810 | 0.08 (0.04-0.13) | 2 | 86 | 0.00 (0.00-0.01) | 1 | 11 / 2 / 1 |
| all | 1941635 | 410 | 854 | 78114 | 0.44 (0.36-0.54) | 1388 | 99537 | 0.71 (0.50-0.99) | 41 | 145 / 136 / 29 |

| Dlvl | observed turns | games observed | buy items | buy gold | sell items | sell gold (incl. bag sales) | pet thefts | buys per 1k | sells per 1k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100554 | 216 | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.00 |
| 2 | 128270 | 214 | 93 | 5490 | 260 | 12788 | 15 | 0.72 | 2.03 |
| 3 | 163020 | 219 | 98 | 9866 | 216 | 13052 | 11 | 0.60 | 1.32 |
| 4 | 167428 | 216 | 79 | 5282 | 100 | 8493 | 6 | 0.47 | 0.60 |
| 5 | 162209 | 213 | 116 | 7512 | 161 | 9221 | 4 | 0.71 | 0.99 |
| 6 | 187980 | 204 | 139 | 17632 | 271 | 19089 | 1 | 0.74 | 1.44 |
| 7 | 170853 | 192 | 130 | 12937 | 249 | 23089 | 2 | 0.76 | 1.46 |
| 8 | 101994 | 171 | 84 | 6588 | 107 | 9956 | 0 | 0.82 | 1.05 |
| 9 | 64919 | 156 | 17 | 2692 | 2 | 2005 | 1 | 0.26 | 0.03 |
| 10 | 54724 | 149 | 16 | 2170 | 13 | 1415 | 0 | 0.29 | 0.24 |
| 11 | 46214 | 134 | 13 | 898 | 0 | 0 | 0 | 0.28 | 0.00 |
| 12 | 42573 | 125 | 7 | 760 | 0 | 0 | 0 | 0.16 | 0.00 |
| 13 | 40825 | 115 | 12 | 1081 | 4 | 154 | 0 | 0.29 | 0.10 |
| 14 | 28282 | 108 | 10 | 1396 | 3 | 189 | 0 | 0.35 | 0.11 |
| 15 | 21482 | 106 | 4 | 165 | 0 | 0 | 1 | 0.19 | 0.00 |

Read: shopping is a Dlvl 2 to 8 activity. Ascenders buy about 0.6 items and sell about 0.7 to 0.8 per 1,000 turns in Dlvl 1-9, drop to 0.1 at Dlvl 10-14 and 0.03 beyond. Pet theft sits on Dlvl 2 for ascenders (18 of 30) and Dlvl 2-3 for near-ascenders (26 of 41).

## 2. What is bought and sold (windows removed, buy-backs of the hero's own bag removed)

### ascenders: 583 purchases (60905 gold, 40 accounts, median price 67), 683 sales (67262 gold, 44 accounts, median 23)

Per visit (items within 120 turns at one shop and level, 474 visits): median 1 items bought, 2 sold. Bag purchases: {'buybacks_removed': 1, 'baskets_expanded': 0, 'baskets_not_expanded': 2}.

| class | buys | share (90%) | gold | gold share (90%) | sells | share (90%) | gold | gold share (90%) |
|---|---:|---|---:|---|---:|---|---:|---|
| tool | 115 | 19% (16-23) | 5380 | 8% (6-13) | 53 | 7% (4-11) | 888 | 1% (0-2) |
| potion | 136 | 23% (16-28) | 18384 | 30% (20-36) | 36 | 5% (1-9) | 2870 | 4% (1-9) |
| scroll | 114 | 19% (14-24) | 12662 | 20% (14-25) | 46 | 6% (3-10) | 2701 | 4% (2-8) |
| food | 77 | 13% (8-19) | 3324 | 5% (3-8) | 18 | 2% (1-4) | 308 | 0% (0-1) |
| armor | 53 | 9% (6-13) | 3338 | 5% (2-9) | 135 | 19% (12-28) | 3645 | 5% (2-11) |
| spellbook | 28 | 4% (2-6) | 6938 | 11% (6-15) | 86 | 12% (7-18) | 9659 | 14% (7-26) |
| wand | 22 | 3% (2-5) | 3941 | 6% (4-10) | 27 | 3% (2-6) | 2012 | 2% (1-5) |
| ring | 13 | 2% (1-3) | 2923 | 4% (2-8) | 29 | 4% (2-6) | 2338 | 3% (1-6) |
| amulet | 7 | 1% (0-2) | 1134 | 1% (0-3) | 1 | 0% (0-0) | 38 | 0% (0-0) |
| weapon | 6 | 1% (0-1) | 236 | 0% (0-0) | 158 | 23% (14-30) | 1584 | 2% (0-4) |
| gem | 4 | 0% (0-1) | 2113 | 3% (0-9) | 73 | 10% (5-17) | 41034 | 61% (32-74) |
| other | 8 | 1% (0-2) | 532 | 0% (0-1) | 21 | 3% (1-4) | 185 | 0% (0-0) |

Most bought by count: food ration 30, potion 29, lamp 20, scroll 17, clear potion 16, key 14, scroll of identify 14, tin 13, potion of healing 12, tripe ration 12, blindfold 10, magic marker 8, scroll of magic mapping 8, brass lantern 8, scroll of enchant armor 7

Most bought by gold: potion 4061, food ration 2368, scroll 2001, ring 1445, scroll of create monster 1201, scroll of magic mapping 1148, red gems 1050, potion of paralysis 1000, potion of gain level 1000, potion of gain ability 1000

Most sold by count: orcish helm 28, pair of iron shoes 26, dagger 19, dwarvish cloak 19, dart 17, arrow 12, whistle 11, scroll 11, crossbow bolts 11, wand 10, potion 9, scimitar 9, vellum spellbook 9, ruby 8, bow 8

Most sold by gold: ruby 12840, diamond 10000, black opals 2500, chrysoberyl stone 2283, amethyst stones 2100, garnet stone 1750, citrine stones 1500, sapphire 1500, topaz stone 1350, crystal plate mail 1260

Shop types, purchases (count, gold): general store 254/26439, hardware store 66/3924, second-hand bookstore 54/7990, unknown 49/4542, liquor emporium 46/6664, lighting store 35/2822, delicatessen 34/1470, used armor dealership 20/2040

Shop types, sales: general store 549/47535, unknown 39/13344, used armor dealership 26/518, rare books 20/2025, hardware store 18/272, lighting store 12/1843, second-hand bookstore 10/777, delicatessen 5/72

### near-ascenders: 857 purchases (78428 gold, 75 accounts, median price 60), 1388 sales (80819 gold, 72 accounts, median 25.0)

Per visit (items within 120 turns at one shop and level, 765 visits): median 1.0 items bought, 2 sold. Bag purchases: {'buybacks_removed': 3, 'baskets_expanded': 3, 'baskets_not_expanded': 10}.

| class | buys | share (90%) | gold | gold share (90%) | sells | share (90%) | gold | gold share (90%) |
|---|---:|---|---:|---|---:|---|---:|---|
| tool | 194 | 22% (19-25) | 10329 | 13% (9-17) | 127 | 9% (7-11) | 4110 | 5% (2-9) |
| potion | 138 | 16% (12-20) | 16946 | 21% (15-27) | 49 | 3% (1-5) | 3233 | 4% (2-6) |
| scroll | 153 | 17% (14-21) | 14378 | 18% (13-23) | 139 | 10% (6-13) | 9424 | 11% (7-17) |
| food | 156 | 18% (15-21) | 6554 | 8% (5-11) | 24 | 1% (1-2) | 289 | 0% (0-0) |
| armor | 102 | 11% (9-14) | 5889 | 7% (5-10) | 270 | 19% (15-22) | 8440 | 10% (7-14) |
| spellbook | 29 | 3% (2-4) | 6716 | 8% (5-12) | 222 | 15% (12-20) | 25945 | 32% (25-39) |
| wand | 19 | 2% (1-3) | 4157 | 5% (2-8) | 30 | 2% (1-3) | 2113 | 2% (1-3) |
| ring | 7 | 0% (0-1) | 1417 | 1% (0-3) | 51 | 3% (2-5) | 3917 | 4% (3-6) |
| amulet | 11 | 1% (0-1) | 2025 | 2% (1-3) | 7 | 0% (0-0) | 508 | 0% (0-1) |
| weapon | 16 | 1% (1-2) | 1231 | 1% (0-3) | 377 | 27% (21-32) | 7414 | 9% (5-13) |
| gem | 9 | 1% (0-2) | 7235 | 9% (0-19) | 44 | 3% (2-4) | 14799 | 18% (7-26) |
| other | 23 | 2% (1-3) | 1551 | 1% (1-2) | 48 | 3% (2-4) | 627 | 0% (0-1) |

Most bought by count: scroll of identify 51, lamp 49, food ration 47, tin 35, potion 30, tripe ration 24, key 23, candle 21, scroll 20, clear potion 18, potion of healing 16, empty bag 15, scroll of enchant armor 13, blindfold 12, magic marker 12

Most bought by gold: amber stone 3999, food ration 3945, potion 3552, lamp 2947, scroll of enchant armor 2096, scroll 2057, potion of gain ability 1850, jade stones 1600, empty bag 1408, scroll of identify 1344

Most sold by count: dagger 51, dwarvish cloak 50, arrow 44, dart 39, orcish helm 33, bow 32, pair of iron shoes 28, whistle 24, orcish dagger 23, crossbow bolts 22, crossbow 20, scroll 19, sling 14, spellbook of healing 12, aklys 12

Most sold by gold: diamond 4818, turquoise stone 2528, arrow 2344, amber stone 1924, scroll of charging 1697, some items inside the contents of an uncursed sack 1538, cloth spellbook 1450, plate mail 1410, dwarvish cloak 1305, scroll 1285

Shop types, purchases (count, gold): general store 345/40513, unknown 126/10487, hardware store 101/5856, delicatessen 81/3805, lighting store 52/3599, second-hand bookstore 45/3929, used armor dealership 43/2774, liquor emporium 34/4025

Shop types, sales: general store 938/56798, used armor dealership 131/3347, unknown 91/5972, hardware store 85/1588, second-hand bookstore 40/2988, rare books 34/5036, antique weapons outlet 29/296, lighting store 16/414

## 3. Gold ledger source mix and protection traceback, loops taken out of the income

Same ledger as `data/gold-audit.md` (the run with no windows reproduces its totals exactly). Rises that fall in a window and are sales, credit refunds or unexplained become `trick` (clone) or `trick_resale`.

| source | ascenders as before | ascenders now (all new gold) | ascenders without trick gold | near-ascenders as before | near now | near without trick gold |
|---|---:|---:|---:|---:|---:|---:|
| floor_new | 7.7% | 7.7% (5.3-11.8) | 7.9% (5.4-12.2) | 8.7% | 8.7% (6.8-11.2) | 9.1% (7.0-11.6) |
| floor_pile_1000plus | 18.5% | 18.5% (7.4-31.5) | 18.9% (7.6-32.7) | 10.2% | 10.2% (6.8-14.1) | 10.6% (7.1-15.1) |
| monster_drop | 18.5% | 18.5% (13.7-24.0) | 19.0% (14.0-25.0) | 17.7% | 17.7% (12.2-22.7) | 18.3% (13.2-23.7) |
| vault | 9.5% | 9.5% (5.0-14.7) | 9.8% (4.9-14.9) | 19.0% | 19.0% (13.4-25.5) | 19.7% (13.9-27.1) |
| ludios | 9.3% | 9.3% (1.8-17.9) | 9.6% (1.9-18.2) | 6.4% | 6.4% (2.0-11.2) | 6.6% (1.8-11.9) |
| special_room | 3.4% | 3.4% (1.7-6.2) | 3.5% (1.8-6.7) | 3.9% | 3.9% (2.2-5.7) | 4.1% (2.4-6.0) |
| sale | 5.7% | 3.3% (1.7-5.2) | 3.3% (1.7-5.8) | 5.7% | 3.8% (2.3-6.0) | 4.0% (2.4-6.1) |
| credit | 0.1% | 0.0% (0.0-0.0) | 0.0% (0.0-0.0) | 1.4% | 0.1% (0.0-0.1) | 0.1% (0.0-0.1) |
| unexplained_menu | 8.8% | 8.8% (1.3-18.6) | 9.0% (1.3-18.9) | 12.7% | 12.6% (4.1-22.8) | 13.1% (4.0-23.8) |
| unexplained_plain | 13.5% | 13.5% (4.2-25.2) | 13.9% (4.6-27.6) | 8.7% | 8.3% (4.9-12.8) | 8.6% (5.0-12.8) |
| unattributed | 4.9% | 4.9% (2.8-7.4) | 5.1% (2.9-7.6) | 5.5% | 5.5% (3.9-7.3) | 5.7% (4.0-7.5) |
| trick | - | 1.4% (0.0-4.4) | - | - | 2.7% (1.0-5.2) | - |
| trick_resale | - | 1.2% (0.2-2.3) | - | - | 0.9% (0.2-1.8) | - |

Trick gold in the ledger: ascenders 46099 of 1764743 new gold (25271 clone, 20828 resale), near-ascenders 78306 of 2126626 (58278 clone, 20028 resale).

### Protection money traceback (share of the price, each purchase weighted by its price)

**ascenders**

| subset | purchases | games | median offer | ordinary sale | trick (clone + resale) | share without trick: sale | vault | Ludios | monster drops | floor piles 1000+ | unexplained |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| all | 108 | 22 | 6132 | 4% | 4% | 4% | 16% | 14% | 18% | 14% | 21% |
| from_game_start | 29 | 10 | 4392 | 15% | 25% | 20% | 22% | 0% | 23% | 4% | 15% |
| income_seen_at_least_half_price | 97 | 18 | 6058 | 5% | 4% | 5% | 18% | 16% | 20% | 16% | 17% |
| confirmed_only | 36 | 7 | 7065 | 7% | 4% | 7% | 6% | 0% | 30% | 26% | 26% |

**near-ascenders**

| subset | purchases | games | median offer | ordinary sale | trick (clone + resale) | share without trick: sale | vault | Ludios | monster drops | floor piles 1000+ | unexplained |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| all | 107 | 31 | 3600 | 6% | 5% | 7% | 24% | 10% | 15% | 12% | 19% |
| from_game_start | 74 | 21 | 2669 | 12% | 9% | 14% | 15% | 0% | 17% | 12% | 26% |
| income_seen_at_least_half_price | 99 | 26 | 3600 | 6% | 5% | 6% | 26% | 10% | 14% | 12% | 20% |
| confirmed_only | 58 | 16 | 3564 | 5% | 3% | 6% | 14% | 15% | 15% | 13% | 22% |

Old figures for comparison: protection money from shop sales 8% (ascenders) and 11% (near); early money (games recorded from turn 1) 39% and 20% from sales. Now: all purchases sale 4% and 6% plus trick 4% and 5%; early money sale 15% and 12% plus trick 25% and 9%.

### How much of each trick account's protection money came from the trick

(trick gold in income before the purchase, as a share of the price; income is cumulative, so this assumes the trick gold was spent on protection pro rata)

| account | kind | purchases | offered | trick share of income before | est. trick gold in price |
|---|---|---:|---:|---:|---:|
| beginnerplayer | ascended | 6 | 38352 | 61% | 23386 |
| efot | ascended | 3 | 16758 | 44% | 7346 |
| bobapplepie | near | 3 | 9450 | 62% | 5881 |
| efot | near | 2 | 13900 | 36% | 5009 |
| SlipperyJim | ascended | 2 | 6582 | 49% | 3234 |
| beginnerplayer | near | 2 | 5112 | 56% | 2845 |
| choedev | near | 2 | 16902 | 16% | 2751 |
| Brudee | near | 1 | 2748 | 99% | 2707 |
| Brudee | ascended | 4 | 15844 | 12% | 1825 |
| Terpander | near | 1 | 804 | 64% | 515 |
| vikingjs | near | 3 | 2180 | 19% | 417 |

Across all protection purchases: trick gold is about 35792 of 955241 offered by ascenders (3.7%) and 20129 of 441528 by near-ascenders (4.6%).
