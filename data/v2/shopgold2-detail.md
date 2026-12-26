# Shops and gold without the credit loops (shopgold2)

Source: per-message records of the 708 recorded ascender and near-ascender games (277 and 431) with at least one native-size or curses piece, shop messages from `tools/shopgold2_extract.py`,
trick windows from `tools/shopgold2_windows.py`, gold ledger from `tools/shopgold2_gold.py` (a copy of the gold audit with the windows relabelled), tables from `tools/shopgold2_analyze.py`.
Rates are per 1,000 observed turns (turns where the recording shows the purse; coverage is partial, so counts are lower bounds). Intervals are 90% from resampling accounts.

## What was removed, and how

The loops are removed by window, not by account. A window is a burst of loop rounds at one Dlvl: first round minus 3 turns to last round plus 40 turns. Events inside a window are tagged "trick" and kept apart. The same account's ordinary shopping outside windows stays in.

- **clone**: the pet credit cloning loop from the credit detector: 11 games, 9 accounts (beginnerplayer 3 games, bobapplepie, Terpander, plus six small cases: Perugi, khawaga, Lemni, Brudee, vikingjs, iab). In the five strong games every burst counts; in the six weak ones only bursts with a detected clone round.
- **resale**: a second pattern found in this redo, with no pet needed. The same sale (same Dlvl, shop, item text and price) repeats 4 or more times, each within 60 turns of the last, over 3 or more distinct turns. The largest case is efot, who drops a sack holding 15,000 gold in a shop, sells the sack's other contents (131 gold), picks the sack up and pays the 352 asking price from the credit the gold in the sack created, and repeats every 4 turns: about 16 rounds in 120 turns at one lighting store in game 1791729823, and 172 such sales in 9 games. Same engine as the clone loop (gold in a dropped bag becomes credit; credit pays the buy-back), no pet involved. Smaller resale cases: SlipperyJim, Sathar, levoittiel, Brudee, choedev, and some rounds inside the clone games. Not frame-checked except efot (read the message log).

| trick | ascender games / accounts | near games / accounts | ascender sale gold in windows | near sale gold in windows | ascender buy-backs (buybag) | near |
|---|---|---|---:|---:|---:|---:|
| clone | 7 / 4 | 20 / 12 | 33449 | 109022 | 151 | 295 |
| resale | 15 / 9 | 25 / 20 | 92724 | 73374 | 0 | 0 |

Credit minted in clone windows (credit detector totals): ascenders 169674, near-ascenders 259623. Cash actually drained from shopkeepers in those windows: 26604 and 72910.

- ascenders: of 250929 sale gold in shops, 33449 (13%) falls in clone windows and 92724 (37%) in resale windows; of 1600 purchases, 329 (21%) are in windows (mostly bag buy-backs).
- near-ascenders: of 281313 sale gold in shops, 109022 (39%) falls in clone windows and 73374 (26%) in resale windows; of 3415 purchases, 1635 (48%) are in windows (mostly bag buy-backs).

## 1. Shop buying, selling and stealing by level (windows removed)

Buy and sell items are ordinary purchases and sales; "sell gold" adds sales of a whole bag's contents. Steal = pet thefts (with the hero shoplifting, 3 events in total). The observed turns have the window turns taken out. Dlvl 1 has no shops. Shops exist only on Dlvl 2 to Medusa.

### ascenders

| Dlvl band | observed turns | games observed | buy items | buy gold | buy items per 1k (90%) | sell items | sell gold (incl. bag sales) | sell items per 1k (90%) | pet thefts | games buy / sell / theft |
|---|---:|---:|---:|---:|---|---:|---:|---|---:|---|
| 1-4 | 608489 | 265 | 506 | 50109 | 0.83 (0.50-1.06) | 378 | 55049 | 0.62 (0.41-0.92) | 43 | 75 / 62 / 20 |
| 5-9 | 696569 | 228 | 657 | 57387 | 0.94 (0.69-1.13) | 546 | 58198 | 0.78 (0.57-1.22) | 11 | 82 / 65 / 13 |
| 10-14 | 203768 | 164 | 53 | 7302 | 0.26 (0.05-0.42) | 13 | 4848 | 0.06 (0.02-0.12) | 0 | 7 / 4 / 0 |
| 15+ | 687749 | 125 | 49 | 5132 | 0.07 (0.04-0.11) | 9 | 6661 | 0.01 (0.00-0.03) | 0 | 11 / 3 / 0 |
| all | 2196575 | 269 | 1265 | 119930 | 0.58 (0.38-0.74) | 946 | 124756 | 0.43 (0.32-0.61) | 54 | 106 / 96 / 31 |

| Dlvl | observed turns | games observed | buy items | buy gold | sell items | sell gold (incl. bag sales) | pet thefts | buys per 1k | sells per 1k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 129958 | 264 | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.00 |
| 2 | 129630 | 254 | 233 | 22083 | 149 | 27059 | 21 | 1.80 | 1.15 |
| 3 | 165969 | 243 | 147 | 16127 | 166 | 16121 | 14 | 0.89 | 1.00 |
| 4 | 182932 | 236 | 126 | 11899 | 63 | 11869 | 8 | 0.69 | 0.34 |
| 5 | 214586 | 225 | 139 | 13266 | 125 | 10407 | 3 | 0.65 | 0.58 |
| 6 | 173835 | 217 | 234 | 24581 | 178 | 32058 | 4 | 1.35 | 1.02 |
| 7 | 128749 | 197 | 207 | 12430 | 220 | 14712 | 4 | 1.61 | 1.71 |
| 8 | 104493 | 183 | 55 | 3985 | 22 | 1016 | 0 | 0.53 | 0.21 |
| 9 | 74906 | 173 | 22 | 3125 | 1 | 5 | 0 | 0.29 | 0.01 |
| 10 | 62504 | 163 | 23 | 3966 | 13 | 4848 | 0 | 0.37 | 0.21 |
| 11 | 49877 | 152 | 0 | 0 | 0 | 0 | 0 | 0.00 | 0.00 |
| 12 | 47183 | 143 | 2 | 83 | 0 | 0 | 0 | 0.04 | 0.00 |
| 13 | 21796 | 130 | 13 | 1366 | 0 | 0 | 0 | 0.60 | 0.00 |
| 14 | 22408 | 126 | 15 | 1887 | 0 | 0 | 0 | 0.67 | 0.00 |

### near-ascenders

| Dlvl band | observed turns | games observed | buy items | buy gold | buy items per 1k (90%) | sell items | sell gold (incl. bag sales) | sell items per 1k (90%) | pet thefts | games buy / sell / theft |
|---|---:|---:|---:|---:|---|---:|---:|---|---:|---|
| 1-4 | 604066 | 258 | 534 | 36948 | 0.88 (0.55-1.43) | 642 | 33962 | 1.06 (0.72-1.45) | 51 | 100 / 92 / 40 |
| 5-9 | 750674 | 254 | 932 | 74857 | 1.24 (0.90-1.72) | 881 | 64503 | 1.17 (0.79-1.72) | 17 | 108 / 88 / 16 |
| 10-14 | 228585 | 179 | 197 | 15510 | 0.86 (0.32-1.69) | 10 | 366 | 0.04 (0.01-0.08) | 1 | 22 / 6 / 1 |
| 15+ | 530871 | 239 | 104 | 9980 | 0.20 (0.09-0.32) | 2 | 86 | 0.00 (0.00-0.01) | 1 | 14 / 2 / 1 |
| all | 2114196 | 425 | 1767 | 137295 | 0.84 (0.62-1.14) | 1535 | 98917 | 0.73 (0.53-0.96) | 70 | 160 / 140 / 52 |

| Dlvl | observed turns | games observed | buy items | buy gold | sell items | sell gold (incl. bag sales) | pet thefts | buys per 1k | sells per 1k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 108657 | 228 | 4 | 134 | 0 | 0 | 0 | 0.04 | 0.00 |
| 2 | 132272 | 225 | 118 | 6189 | 307 | 13551 | 26 | 0.89 | 2.32 |
| 3 | 176614 | 234 | 188 | 14180 | 236 | 12682 | 14 | 1.06 | 1.34 |
| 4 | 186523 | 234 | 224 | 16445 | 99 | 7729 | 11 | 1.20 | 0.53 |
| 5 | 181875 | 231 | 255 | 13710 | 171 | 9731 | 5 | 1.40 | 0.94 |
| 6 | 202695 | 219 | 270 | 24843 | 284 | 18169 | 5 | 1.33 | 1.40 |
| 7 | 183268 | 207 | 246 | 22564 | 285 | 21999 | 7 | 1.34 | 1.55 |
| 8 | 110218 | 184 | 141 | 10780 | 139 | 12599 | 0 | 1.28 | 1.26 |
| 9 | 72618 | 170 | 20 | 2960 | 2 | 2005 | 0 | 0.28 | 0.03 |
| 10 | 58234 | 159 | 88 | 7569 | 1 | 15 | 0 | 1.51 | 0.02 |
| 11 | 53287 | 143 | 63 | 3091 | 0 | 0 | 1 | 1.18 | 0.00 |
| 12 | 45067 | 133 | 13 | 1143 | 0 | 0 | 0 | 0.29 | 0.00 |
| 13 | 42726 | 122 | 22 | 2284 | 6 | 162 | 0 | 0.52 | 0.14 |
| 14 | 29271 | 113 | 11 | 1423 | 3 | 189 | 0 | 0.38 | 0.10 |
| 15 | 23381 | 116 | 6 | 285 | 0 | 0 | 1 | 0.26 | 0.00 |

Read: shopping is a Dlvl 2 to 8 activity. Ascenders buy about 0.6 items and sell about 0.7 to 0.8 per 1,000 turns in Dlvl 1-9, drop to 0.1 at Dlvl 10-14 and 0.03 beyond. Pet theft sits on Dlvl 2 for ascenders (18 of 30) and Dlvl 2-3 for near-ascenders (26 of 41).

## 2. What is bought and sold (windows removed, buy-backs of the hero's own bag removed)

### ascenders: 1265 purchases (119930 gold, 51 accounts, median price 67), 946 sales (121365 gold, 50 accounts, median 25.0)

Per visit (items within 120 turns at one shop and level, 727 visits): median 1.0 items bought, 2 sold. Bag purchases: {'buybacks_removed': 1, 'baskets_expanded': 0, 'baskets_not_expanded': 5}.

| class | buys | share (90%) | gold | gold share (90%) | sells | share (90%) | gold | gold share (90%) |
|---|---:|---|---:|---|---:|---|---:|---|
| tool | 233 | 18% (16-23) | 9542 | 7% (6-12) | 58 | 6% (4-8) | 907 | 0% (0-2) |
| potion | 268 | 21% (17-25) | 35743 | 29% (24-34) | 34 | 3% (1-6) | 2721 | 2% (0-7) |
| scroll | 231 | 18% (15-21) | 24248 | 20% (14-24) | 46 | 4% (2-7) | 2734 | 2% (0-6) |
| food | 141 | 11% (8-16) | 6673 | 5% (3-7) | 24 | 2% (1-4) | 341 | 0% (0-0) |
| armor | 189 | 14% (7-19) | 8564 | 7% (4-10) | 209 | 22% (15-28) | 4347 | 3% (1-10) |
| spellbook | 51 | 4% (2-6) | 11670 | 9% (6-13) | 152 | 16% (10-21) | 19019 | 15% (10-32) |
| wand | 51 | 4% (2-4) | 10175 | 8% (4-10) | 36 | 3% (2-5) | 2608 | 2% (0-5) |
| ring | 46 | 3% (1-4) | 8521 | 7% (4-10) | 38 | 4% (2-5) | 2970 | 2% (1-6) |
| amulet | 11 | 0% (0-1) | 1576 | 1% (0-1) | 1 | 0% (0-0) | 38 | 0% (0-0) |
| weapon | 13 | 1% (0-2) | 490 | 0% (0-0) | 204 | 21% (14-27) | 2127 | 1% (0-4) |
| gem | 4 | 0% (0-0) | 1260 | 1% (0-3) | 116 | 12% (5-21) | 79773 | 65% (28-76) |
| other | 27 | 2% (1-2) | 1468 | 1% (0-1) | 28 | 2% (2-3) | 3780 | 3% (0-4) |

Most bought by count: scroll 73, food ration 60, potion 53, lamp 49, clear potion 36, potion of healing 27, scroll of identify 26, tin 23, key 22, wooden shield 20, scroll of enchant armor 20, opera cloak 19, brass lantern 17, magic marker 16, blindfold 16

Most bought by gold: potion 6661, scroll 5799, food ration 5066, potion of gain ability 3700, potion of gain level 2567, runed wand 2553, ring 2495, scroll of enchant armor 2446, scroll of magic mapping 1731, lamp 1622

Most sold by count: orcish helm 35, pair of iron shoes 32, dwarvish cloak 30, dart 26, dagger 22, arrow 15, whistle 15, ruby 14, crossbow bolts 14, wand 13, vellum spellbook 12, spellbook of healing 12, spellbook 12, scroll 11, diamond 11

Most sold by gold: ruby 23340, diamond 21300, emerald 10000, rubies 3500, chrysoberyl stone 3150, citrine stones 3000, spellbook 2755, black opals 2500, garnet stone 2450, amethyst stones 2100

Shop types, purchases (count, gold): general store 462/46884, used armor dealership 160/7549, hardware store 137/7308, liquor emporium 109/15478, delicatessen 98/8118, second-hand bookstore 90/12348, lighting store 80/5133, unknown 52/5671

Shop types, sales: general store 740/89259, unknown 59/16572, used armor dealership 55/936, rare books 25/2525, hardware store 25/819, lighting store 13/1878, second-hand bookstore 13/1315, jewelers 9/7850

### near-ascenders: 1771 purchases (137629 gold, 86 accounts, median price 50), 1535 sales (86120 gold, 76 accounts, median 25)

Per visit (items within 120 turns at one shop and level, 880 visits): median 2 items bought, 2 sold. Bag purchases: {'buybacks_removed': 2, 'baskets_expanded': 4, 'baskets_not_expanded': 7}.

| class | buys | share (90%) | gold | gold share (90%) | sells | share (90%) | gold | gold share (90%) |
|---|---:|---|---:|---|---:|---|---:|---|
| tool | 334 | 18% (14-23) | 14914 | 10% (8-13) | 143 | 9% (7-11) | 3558 | 4% (2-6) |
| potion | 312 | 17% (13-21) | 33778 | 24% (18-30) | 55 | 3% (1-5) | 3578 | 4% (2-6) |
| scroll | 305 | 17% (13-21) | 25590 | 18% (14-22) | 142 | 9% (5-12) | 9539 | 11% (6-16) |
| food | 242 | 13% (9-17) | 10189 | 7% (5-10) | 24 | 1% (1-2) | 329 | 0% (0-0) |
| armor | 363 | 20% (11-30) | 21932 | 15% (8-24) | 329 | 21% (17-25) | 9419 | 10% (8-14) |
| spellbook | 46 | 2% (1-3) | 8024 | 5% (3-8) | 224 | 14% (11-18) | 25760 | 29% (23-36) |
| wand | 35 | 1% (1-2) | 6683 | 4% (2-7) | 31 | 2% (1-2) | 2188 | 2% (1-3) |
| ring | 9 | 0% (0-0) | 1909 | 1% (0-2) | 55 | 3% (2-4) | 4122 | 4% (3-6) |
| amulet | 17 | 0% (0-1) | 3050 | 2% (1-3) | 6 | 0% (0-0) | 433 | 0% (0-0) |
| weapon | 32 | 1% (0-3) | 1427 | 1% (0-2) | 433 | 28% (23-32) | 7982 | 9% (5-13) |
| gem | 6 | 0% (0-0) | 4835 | 3% (0-8) | 43 | 2% (1-3) | 18579 | 21% (10-31) |
| other | 70 | 3% (2-5) | 5298 | 3% (2-5) | 50 | 3% (2-4) | 633 | 0% (0-1) |

Most bought by count: scroll of identify 96, food ration 75, potion 73, lamp 62, candle 51, tin 50, clear potion 48, key 44, scroll 40, pair of fencing gloves 34, tripe ration 33, pair of riding boots 33, polished silver shield 30, potion of healing 30, scroll of enchant weapon 25

Most bought by gold: food ration 6154, potion 5344, milky potion 4336, amber stone 3999, scroll 3540, lamp 3237, dwarvish mithril-coat 3120, scroll of identify 2808, scroll of create monster 2734, scroll of enchant armor 2683

Most sold by count: dagger 59, dwarvish cloak 59, arrow 53, orcish helm 48, pair of iron shoes 41, dart 40, bow 38, crossbow bolts 26, orcish dagger 26, whistle 26, crossbow 22, scroll 19, sling 15, spellbook of healing 14, ring mail 14

Most sold by gold: diamond 4818, diamonds 2560, turquoise stone 2528, arrow 2429, amber stone 1924, scroll of charging 1697, dwarvish cloak 1545, plate mail 1410, scroll 1285, cloth spellbook 1250

Shop types, purchases (count, gold): general store 644/61042, unknown 335/25711, hardware store 186/8739, used armor dealership 165/9454, delicatessen 97/4194, lighting store 90/5342, second-hand bookstore 74/7151, liquor emporium 74/7339

Shop types, sales: general store 1041/63027, used armor dealership 181/3997, hardware store 97/4221, unknown 66/4174, second-hand bookstore 49/4168, rare books 33/4272, antique weapons outlet 30/298, lighting store 19/282

## 3. Gold ledger source mix and protection traceback, loops taken out of the income

Same ledger as `data/gold-audit.md` (the run with no windows reproduces its totals exactly). Rises that fall in a window and are sales, credit refunds or unexplained become `trick` (clone) or `trick_resale`.

| source | ascenders as before | ascenders now (all new gold) | ascenders without trick gold | near-ascenders as before | near now | near without trick gold |
|---|---:|---:|---:|---:|---:|---:|
| floor_new | 9.2% | 9.2% (6.8-12.7) | 9.5% (7.0-13.2) | 9.8% | 9.8% (7.9-12.3) | 10.8% (8.8-13.0) |
| floor_pile_1000plus | 19.2% | 19.2% (9.2-33.8) | 19.7% (10.0-33.9) | 13.2% | 13.2% (9.0-17.6) | 14.5% (9.5-20.4) |
| monster_drop | 25.6% | 25.6% (18.8-32.5) | 26.2% (19.0-33.2) | 25.0% | 25.0% (18.5-31.0) | 27.6% (21.8-33.5) |
| vault | 7.6% | 7.6% (4.3-12.5) | 7.8% (4.3-12.3) | 18.6% | 18.6% (13.4-24.7) | 20.5% (15.3-27.1) |
| ludios | 13.1% | 13.1% (1.0-25.1) | 13.5% (1.0-25.4) | 6.9% | 6.9% (2.6-11.8) | 7.6% (2.7-12.9) |
| special_room | 5.3% | 5.3% (2.5-8.8) | 5.4% (2.9-8.8) | 5.0% | 5.0% (3.3-6.7) | 5.5% (3.7-7.3) |
| sale | 7.1% | 4.9% (2.2-8.7) | 5.1% (2.2-8.8) | 6.9% | 3.7% (2.4-5.6) | 4.1% (2.6-6.1) |
| credit | 0.0% | 0.0% (0.0-0.0) | 0.0% (0.0-0.0) | 4.4% | 0.8% (0.1-1.9) | 0.9% (0.1-2.2) |
| unexplained_menu | 1.3% | 1.3% (0.5-2.4) | 1.4% (0.6-2.5) | 1.5% | 1.2% (0.3-2.7) | 1.4% (0.3-3.0) |
| unexplained_plain | 6.9% | 6.8% (1.7-13.3) | 7.0% (1.8-13.2) | 6.7% | 4.2% (2.8-6.4) | 4.7% (2.8-7.0) |
| unattributed | 4.5% | 4.5% (2.7-6.4) | 4.6% (2.8-6.6) | 2.2% | 2.2% (1.4-3.2) | 2.4% (1.4-3.6) |
| trick | - | 1.3% (0.0-3.5) | - | - | 8.4% (1.9-17.2) | - |
| trick_resale | - | 1.0% (0.3-1.8) | - | - | 1.0% (0.4-1.8) | - |

Trick gold in the ledger: ascenders 57502 of 2486485 new gold (33460 clone, 24042 resale), near-ascenders 214356 of 2293903 (192321 clone, 22035 resale).

### Protection money traceback (share of the price, each purchase weighted by its price)

**ascenders**

| subset | purchases | games | median offer | ordinary sale | trick (clone + resale) | share without trick: sale | vault | Ludios | monster drops | floor piles 1000+ | unexplained |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| all | 207 | 23 | 5678 | 6% | 3% | 7% | 10% | 8% | 36% | 15% | 9% |
| from_game_start | 46 | 10 | 3216 | 12% | 31% | 17% | 20% | 0% | 29% | 8% | 8% |
| income_seen_at_least_half_price | 189 | 20 | 5808 | 7% | 3% | 7% | 10% | 8% | 37% | 15% | 8% |
| confirmed_only | 198 | 23 | 5678 | 7% | 3% | 7% | 10% | 8% | 35% | 15% | 9% |

**near-ascenders**

| subset | purchases | games | median offer | ordinary sale | trick (clone + resale) | share without trick: sale | vault | Ludios | monster drops | floor piles 1000+ | unexplained |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| all | 211 | 37 | 2410 | 4% | 14% | 5% | 15% | 8% | 33% | 13% | 6% |
| from_game_start | 161 | 25 | 1400 | 8% | 25% | 10% | 11% | 0% | 37% | 17% | 4% |
| income_seen_at_least_half_price | 188 | 31 | 2420 | 5% | 16% | 6% | 18% | 10% | 29% | 16% | 7% |
| confirmed_only | 209 | 37 | 2366 | 4% | 14% | 5% | 15% | 9% | 33% | 13% | 6% |

Old figures for comparison: protection money from shop sales 8% (ascenders) and 11% (near); early money (games recorded from turn 1) 39% and 20% from sales. Now: all purchases sale 6% and 4% plus trick 3% and 14%; early money sale 12% and 8% plus trick 31% and 25%.

### How much of each trick account's protection money came from the trick

(trick gold in income before the purchase, as a share of the price; income is cumulative, so this assumes the trick gold was spent on protection pro rata)

| account | kind | purchases | offered | trick share of income before | est. trick gold in price |
|---|---|---:|---:|---:|---:|
| Lemni | near | 28 | 38876 | 91% | 35571 |
| beginnerplayer | ascended | 6 | 38352 | 57% | 21990 |
| Prowler | ascended | 5 | 16080 | 81% | 13073 |
| khawaga | near | 38 | 14984 | 80% | 12019 |
| efot | near | 2 | 13900 | 79% | 10955 |
| Katti | near | 7 | 21462 | 50% | 10760 |
| efot | ascended | 3 | 16758 | 56% | 9406 |
| choedev | near | 10 | 21360 | 33% | 7113 |
| bobapplepie | near | 3 | 9450 | 62% | 5881 |
| beginnerplayer | near | 2 | 5112 | 67% | 3426 |
| SlipperyJim | ascended | 2 | 6582 | 49% | 3234 |
| Brudee | near | 1 | 2748 | 99% | 2707 |
| booboo90 | ascended | 3 | 3084 | 76% | 2334 |
| Brudee | ascended | 4 | 15844 | 11% | 1817 |
| Terpander | near | 1 | 804 | 97% | 783 |
| vikingjs | near | 3 | 2180 | 22% | 473 |
| Rohain | near | 23 | 82916 | 0% | 411 |
| PawnOfGerald | near | 5 | 25264 | 1% | 255 |

Across all protection purchases: trick gold is about 51857 of 1620913 offered by ascenders (3.2%) and 90360 of 670039 by near-ascenders (13.5%).
