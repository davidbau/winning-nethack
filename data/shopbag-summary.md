# Shop purchases with bag contents

Source: per-message records of the ascender and near-ascender recordings (events/raw), deduplicated by turn and text.
Detector and classifier: `tools/shopbag_ledger.py` (messages checked against shk.c `buy_container`, pickup.c `in_container`,
objnam.c price suffix), tables: `tools/shopbag_analyze.py`, screen check: `tools/shopbag_screens.py`.

## What a bag purchase is

The message "You bought the contents of your bag for N" (hero-owned container, shk.c `buy_container`) or "You bought a box
and its contents for N" is printed when the hero pays for unpaid goods inside a container. The price counts only what is
unpaid: goods the hero put in with a price tag `(unpaid, N zorkmids)`, plus the container if it is unpaid. The hero's own
items in the same container add nothing.

162 such purchases in the recordings (ascenders 135, near-ascenders 27). By what the screens show:

| type | ascenders | near-ascenders |
|---|---:|---:|
| A. buy-back of the hero's own container just after selling it or taking credit for it | 131 | 16 |
| B. basket of shop goods, put-ins add up to the price | 0 | 3 |
| B2. basket partly identified (some put-ins seen, sum differs from price) | 3 | 2 |
| C. the container only (price equals the container's list price; contents are the hero's own goods) | 0 | 4 |
| D. contents not identified | 1 | 2 |

131 of the 135 ascender rows are one account (beginnerplayer, Dlvl 5 to 7, turns 3,600 to 8,000): drop the bag with 34 items in
the shop (credit added, 4,070 zm), sell it ("offers 266"), pick it up (credit reduced by 4,070), pay 762 from credit, and repeat.
Eleven near-ascender rows are one account (bobapplepie) doing the same with a sack. These are not shopping.

Identified: 147 of 162 (91%) are buy-backs of the hero's own goods; 12 are baskets (8) or container-only purchases (4) with
contents seen at least in part; 3 stay unidentified. Baskets of shop goods bought through a bag: 8 at most.
Screens checked: 18 baskets across 10 accounts replayed with pyte; 15 showed the same purchase text, price and the
sell/put-in evidence on the top rows; 3 (Lemni twice, PawnOfGerald) were covered by a menu overlay, so those were not confirmed (Brudee 3038 and 5464, Arakanox 2735, 13134 and 5024, DrabEmordnilap 9472, MayrWil 20645, ShayB3gorr4h 2999,
bobapplepie 5253, 5300 and 5529, beginnerplayer 6332, 6457 and 6463, and others).

## Corrected purchase tables

Ordinary purchases only (the bag rows removed; they were 135 of the ascenders' 696 and 27 of the near-ascenders' 1,036). The earlier
"tools 35% of purchases, 55% of gold" was these bag rows.

## ascended: 562 ordinary purchases in 85 games (40 accounts), median price 67
by Dlvl band: 1-4 228, 5-9 301, 10-14 18, 15+ 15
| class | purchases | share (90% CI, resampling accounts) | gold | gold share (90% CI) |
|---|---:|---|---:|---|
| tool | 120 | 21% (19-25) | 5579 | 10% (7-14) |
| potion | 117 | 21% (16-25) | 15682 | 27% (19-33) |
| scroll | 107 | 19% (15-23) | 11317 | 20% (14-24) |
| food | 83 | 15% (11-20) | 3576 | 6% (4-9) |
| armor | 45 | 8% (6-12) | 2887 | 5% (3-10) |
| spellbook | 25 | 4% (2-6) | 7004 | 12% (7-17) |
| wand | 22 | 4% (3-5) | 3941 | 7% (4-11) |
| ring | 13 | 2% (1-4) | 2923 | 5% (2-9) |
| amulet | 6 | 1% (0-2) | 1034 | 2% (0-3) |
| weapon | 11 | 2% (1-3) | 532 | 1% (0-2) |
| gem | 4 | 1% (0-2) | 2113 | 4% (0-10) |
| other | 9 | 2% (1-2) | 612 | 1% (0-2) |
bag purchases: 135, types {'A buy-back of own container after selling it': 131, 'D contents unknown': 1, 'B2 basket partly identified': 3}, top accounts {'beginnerplayer': 133, 'efot': 2}
visits (120-turn groups) 314, median 1.0 items and 89.0 zm per visit; lighting-store purchases 36; Dlvl 5-8 purchases 290

## near: 1023 ordinary purchases in 145 games (76 accounts), median price 54
by Dlvl band: 1-4 296, 5-9 630, 10-14 58, 15+ 39
| class | purchases | share (90% CI, resampling accounts) | gold | gold share (90% CI) |
|---|---:|---|---:|---|
| tool | 309 | 30% (22-38) | 16202 | 18% (12-26) |
| potion | 139 | 14% (10-18) | 17561 | 19% (14-26) |
| scroll | 158 | 15% (11-20) | 15213 | 17% (12-21) |
| food | 176 | 17% (14-20) | 7085 | 8% (5-11) |
| armor | 109 | 11% (8-13) | 6935 | 8% (5-11) |
| spellbook | 35 | 3% (2-5) | 8778 | 10% (6-14) |
| wand | 26 | 3% (1-4) | 5155 | 6% (3-8) |
| ring | 12 | 1% (0-2) | 1752 | 2% (1-3) |
| amulet | 10 | 1% (1-1) | 1875 | 2% (1-3) |
| weapon | 18 | 2% (1-2) | 1308 | 1% (0-3) |
| gem | 10 | 1% (0-2) | 7315 | 8% (0-18) |
| other | 21 | 2% (1-3) | 1541 | 2% (1-3) |
bag purchases: 27, types {'C container only (price = container price)': 4, 'B basket identified (put-ins sum to price)': 3, 'B2 basket partly identified': 2, 'A buy-back of own container after selling it': 16, 'D contents unknown': 2}, top accounts {'bobapplepie': 11, 'Arakanox': 3, 'Brudee': 2, 'Lemni': 2, 'choedev': 2, 'efot': 2}
visits (120-turn groups) 485, median 1 items and 83 zm per visit; lighting-store purchases 102; Dlvl 5-8 purchases 613

Without the single account that did the loop (beginnerplayer): ascenders 518 purchases, tool 21%, potion 21%, scroll 19%, food 15%,
armor 9%; gold share potion 28%, scroll 20%, spellbook 12%, tool 10%. Near-ascenders 941: tool 26%, food 18%, scroll 17%, potion 15%,
armor 11%; gold share potion 21%, scroll 18%, tool 14%, spellbook 10%, gems 9%.

Minetown: Izchak's lighting store purchases are 36 ascender and 102 near-ascender ordinary purchases; 290 and 613 happen at Dlvl 5 to 8
(Minetown depth). Per visit (purchases within 120 turns on one level) the median is 1 item and about 85 zm.

## Caveats

- Container contents are visible only through messages and menus on screen: items put in with a price tag are listed, items put in
  from a menu may collapse into one line, and the itemized "Pay for which items?" menu hides the container's contents behind one price.
- Shop name comes from the latest greeting on the level; zoo and temple greetings are excluded. It is unreliable for multi-shop levels.
- Purchases are lower bounds (recordings are partial). Intervals resample accounts (90%).
