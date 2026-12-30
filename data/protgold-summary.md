# Where the gold comes from before the first protection purchase

Per-game gold ledger from turn 1 to the offer prompt of the first protection purchase (priest.c: "Thou hast been rewarded for thy devotion"), for games recorded unbroken from the start. `tools/protgold_scan.py` (minisforum) and `tools/protgold_analyze.py`. Cohort: games of 1,000+ turns, capped accounts left out, strong = ascenders + near-ascenders; ordinary = the ordinary recordings. Curses re-display is de-duplicated as in `tools/ordering_scan.py`. Gold gained is the rise of the status-line gold between two stable readings, shared among the pickup, sale and kill messages in the window (`tools/gold_ledger.py` rules); falls are labelled with the same rules.

## Games

| | Ascenders | Near-ascenders | Strong | Ordinary |
|---|---|---|---|---|
| first purchase inside the unbroken recording from the start | 29 | 22 | 51 | 8 |
| credit-loop games left out of the ledger | 2 | 7 | 9 | 3 |
| games in the ledger | 27 | 15 | 42 | 5 |
| accounts | 12 | 12 | 24 | 5 |

The recording is partial for most games, so only players who bought while the recording ran unbroken from the start are here: early buyers, and every running total below is a total of what was seen. Later buyers (the Kaplan-Meier median first purchase is turn 17,600, data/protbuy-summary.md) are mostly missing, so the ledger describes the first purchases that come early. Credit-loop games (shop credit trick, data/credclone-summary.md) are left out because the status line moves with credit they hold in the shop.

## Strong players (ascenders and near-ascenders): 42 games, 24 accounts

- first purchase: turn 8,962 (4,698 to 16,239), Dlvl 6 (6 to 7), XL 9 (7 to 11); offer 3,320 (2,736 to 4,394); price shown by the prompt 3,267 (2,724 to 4,394); gold on the status line at the prompt 5,028 (4,104 to 7,316); stash gold known at the prompt 100 (0 to 1,651)
- total gold gained before the purchase (starting gold + every source, stash moves netted out): median 8,051 (4,926 to 13,222)
- ledger check: opening + gains - spending (not counting stash moves) is within 20% of the gold on hand plus stash at the prompt in 36 of 42 games
- unobserved turns inside the pre-purchase recording (gold-status gaps over 300 turns): 0 (0 to 0)
- stash (a bag, sack or box) filled before the purchase in 34 games; stash gold known at the prompt in 22
- games where a vault heist was detected before the purchase: 14 of 42

### Where the gold comes from: grouped (pooled share, 90% interval from account resampling; per-game median; games where the group gave 10% or more; games where it was the largest)

| Source | Pooled share (90% interval) | Per-game median | Games with 10% or more | Largest source in |
|---|---|---|---|---|
| floor gold | 37% (24% to 45%) | 28% | 29 of 42 | 13 |
| monster drops | 22% (14% to 33%) | 8% | 18 of 42 | 5 |
| vault | 15% (7% to 29%) | 0% | 12 of 42 | 9 |
| selling | 13% (5% to 20%) | 7% | 19 of 42 | 9 |
| unseen (stash origin, no message) | 10% (6% to 17%) | 1% | 10 of 42 | 4 |
| starting gold | 2% (1% to 3%) | 0% | 5 of 42 | 2 |
| digging and chests | 1% (0% to 3%) | 0% | 1 of 42 | 0 |

Games with no vault gold (27 of 42): floor gold 46% (28% to 54%), selling 21% (11% to 29%), monster drops 16% (13% to 27%), unseen (stash origin, no message) 12% (5% to 24%), starting gold 3% (2% to 5%), digging and chests 1% (0% to 5%).

### By place

| Place | Pooled share (90% interval) |
|---|---|
| Dlvl 5 and deeper main dungeon (floor gold and monster drops) | 35% (19% to 47%) |
| vault | 15% (7% to 30%) |
| sold to shopkeepers | 13% (5% to 20%) |
| everything else | 13% (8% to 21%) |
| Dlvl 1-4 main dungeon (floor gold and monster drops) | 12% (9% to 17%) |
| Mines (floor gold and monster drops) | 12% (3% to 18%) |

Spending before the purchase (status-line falls other than moves into a stash), all games: unlabelled fall 76,834, dropped 44,187, shop purchase 20,207, theft (leprechaun/nymph) 16,424, priest donation 7,083; total 164,735 against 477,561 gained. Gold moved into and out of the hero's own stash, own dropped gold picked up again and gold recovered from a thief are not counted as gains: take-out of own container 275,461, own dropped gold re-picked 29,645, gold recovered from a thief 9,245.

### Fine-grained sources

| Source | Pooled share (90% interval) | Gold, all games | Games with any | Games with 10% or more | Per-game median |
|---|---|---|---|---|---|
| floor gold, Dlvl 5+ | 19% (11% to 22%) | 88,692 | 36 | 14 | 4% |
| monster drops, Dlvl 5+ | 16% (7% to 28%) | 76,895 | 28 | 11 | 3% |
| vault | 15% (7% to 29%) | 69,448 | 15 | 12 | 0% |
| floor gold, Mines | 10% (2% to 15%) | 47,872 | 22 | 10 | 0% |
| floor gold, Dlvl 1-4 | 8% (5% to 11%) | 40,486 | 42 | 11 | 3% |
| sold: gems | 8% (1% to 13%) | 38,810 | 12 | 11 | 0% |
| cause not found | 6% (2% to 12%) | 29,163 | 18 | 3 | 0% |
| sold: other items | 5% (3% to 10%) | 25,650 | 31 | 12 | 2% |
| taken from a stash whose filling was not seen | 4% (2% to 8%) | 20,114 | 18 | 7 | 0% |
| monster drops, Dlvl 1-4 | 4% (2% to 7%) | 18,659 | 31 | 6 | 0% |
| starting gold | 2% (1% to 3%) | 8,675 | 10 | 5 | 0% |
| monster drops, Mines | 2% (0% to 3%) | 8,622 | 12 | 2 | 0% |
| dug out of rock | 1% (0% to 3%) | 4,474 | 8 | 1 | 0% |
| sold: contents of a container | 0% (0% to 0%) | 1 | 1 | 0 | 0% |

### Gold at milestones (status-line gold; with the stash balance the ledger saw in brackets)

| Milestone | n | carried gold, median (quartiles) | carried + known stash |
|---|---|---|---|
| Dlvl 2 arrival | 42 | 12 (8 to 83) | 12 (8 to 83) |
| Mines entry | 42 | 52 (22 to 451) | 60 (25 to 451) |
| Minetown arrival | 36 | 96 (32 to 898) | 316 (63 to 1,891) |
| first purchase prompt | 42 | 5,028 (4,104 to 7,316) | 6,204 (4,240 to 10,390) |

### First Minetown visit versus the purchase (36 games where the purchase level is Minetown and the first arrival is known)

- price used: the prompt's own S2 at the purchase scaled by the peak XL at each earlier moment (the suggested amount is the peak level times a per-game 150 to 250 per unit, doubled; protection needs an offer of S2 up to 1.5 times S2)
- bought on the first visit (before leaving the Minetown level): 10 of 36
- carried + stash gold covered the price already on arrival: 10 of 36; at some moment of the first visit: 7 of 36
- first visit enough gold but bought on a later visit: 1; first visit short of gold, bought later: 25
- gold over price on arrival (ratio): 0.17 (0.03 to 1.09); XL on arrival 6 (4 to 6); XL at purchase 9 (6 to 10); turns from arrival to the offer 5,052 (312 to 13,299)

### When the gold first covered the price (the start of the unbroken stretch ending at the prompt)

- XL when it did: 9 (6 to 10); XL at the purchase: 9 (7 to 11); turns between them: 717 (137 to 2,367); price per XL (S2 over peak XL): 405 (348 to 485)

- purchases recorded per buyer (partial recordings, a lower bound): 53 games, median 2.0, mean 2.9, max 10; games recorded for 80% or more of their turns (16): median 4.0

### Monster drops by the monster killed (gold, pickups)

leprechaun 49,120 (125); vampire lady 7,393 (3); ? 6,235 (6); hill orc 4,283 (46); gecko 3,733 (8); large cat 2,875 (1); wererat 2,680 (1); forest centaur 2,384 (2); gnome lord 2,295 (4); crocodile 2,286 (1); warg 2,196 (2); large mimic 2,064 (2)

### Per game (gold gained by source before the first purchase; shares of the game total)

| Game | Role | Turn | XL | Dlvl | Offer | Gold on hand | Gained | Minetown | Largest sources |
|---|---|---|---|---|---|---|---|---|---|
| Hamfist 1788067153 | Wiz | 3754 | 7 | 6 | 2,366 | 4,712 | 4,884 | yes | vault 46%, floor, Dlvl 1-4 24%, sold: other items 11% |
| Katti 1796582249 | Arc | 3945 | 7 | 6 | 3,066 | 4,747 | 8,193 | yes | cause not found 38%, drops, Mines 26%, drops, Dlvl 1-4 18% |
| KnightLite 1783995100 | Sam | 14913 | 10 | 6 | 3,400 | 6,719 | 8,020 | yes | sold: gems 35%, drops, Dlvl 5+ 33%, floor, Dlvl 5+ 24% |
| LemurUNC 1795635381 | Wiz | 2310 | 5 | 6 | 2,000 | 5,055 | 5,054 | yes | floor, Dlvl 1-4 59%, drops, Dlvl 1-4 41%, floor, Dlvl 5+ 0% |
| LemurUNC 1797976046 | Sam | 5915 | 8 | 10 | 3,200 | 3,288 | 13,036 | no | stash 54%, vault 42%, drops, Dlvl 5+ 2% |
| MalcolmMasher 1780142971 | Ran | 11904 | 9 | 7 | 2,737 | 4,090 | 4,666 | yes | floor, Dlvl 1-4 60%, drops, Dlvl 5+ 26%, sold: other items 8% |
| MrSnide 1784049158 | Tou | 5286 | 8 | 6 | 2,800 | 4,554 | 5,329 | yes | vault 83%, starting gold 12%, cause not found 2% |
| Prowler 1779122191 | Tou | 13244 | 9 | 6 | 3,240 | 9,306 | 10,987 | yes | drops, Mines 33%, floor, Mines 27%, drops, Dlvl 5+ 23% |
| Prowler 1779219028 | Arc | 2352 | 3 | 5 | 1,464 | 2,048 | 3,675 | yes | floor, Mines 56%, floor, Dlvl 1-4 30%, sold: gems 14% |
| Prowler 1779578229 | Bar | 8109 | 9 | 7 | 2,736 | 4,930 | 10,749 | yes | floor, Mines 46%, sold: gems 44%, floor, Dlvl 5+ 4% |
| Prowler 1779657795 | Hea | 18772 | 11 | 11 | 4,048 | 4,863 | 14,539 | no | floor, Dlvl 5+ 55%, floor, Dlvl 1-4 16%, drops, Dlvl 5+ 11% |
| Prowler 1779748768 | Sam | 12057 | 11 | 6 | 3,806 | 4,550 | 8,601 | yes | stash 29%, sold: gems 27%, floor, Dlvl 5+ 24% |
| Prowler 1780006637 | Val | 15626 | 9 | 5 | 4,446 | 6,798 | 21,785 | yes | sold: gems 34%, floor, Dlvl 1-4 23%, floor, Dlvl 5+ 22% |
| Prowler 1780155020 | Wiz | 19087 | 11 | 7 | 5,456 | 6,859 | 20,632 | yes | floor, Mines 33%, sold: gems 21%, stash 17% |
| Prowler 1780267208 | Rog | 20056 | 11 | 5 | 3,916 | 7,630 | 17,813 | yes | floor, Mines 43%, floor, Dlvl 1-4 23%, sold: gems 11% |
| Prowler 1783672302 | Kni | 6075 | 8 | 6 | 2,720 | 5,190 | 12,393 | yes | sold: gems 48%, floor, Mines 35%, floor, Dlvl 1-4 8% |
| Prowler 1784030302 | Wiz | 18179 | 11 | 6 | 4,554 | 8,942 | 18,723 | yes | floor, Dlvl 5+ 45%, drops, Dlvl 5+ 29%, drops, Dlvl 1-4 10% |
| Prowler 1784189499 | Tou | 25053 | 11 | 6 | 3,432 | 10,103 | 13,284 | yes | floor, Dlvl 5+ 84%, drops, Dlvl 5+ 7%, starting gold 6% |
| Prowler 1784742733 | Arc | 10117 | 8 | 6 | 3,216 | 376 | 10,038 | yes | cause not found 52%, sold: gems 20%, drops, Dlvl 5+ 12% |
| Prowler 1785153179 | Hea | 3578 | 1 | 7 | 760 | 1,355 | 1,413 | yes | starting gold 95%, floor, Dlvl 1-4 2%, drops, Mines 2% |
| Rohain 1788836085 | Hea | 2395 | 1 | 8 | 972 | 1,829 | 1,940 | yes | starting gold 96%, floor, Dlvl 1-4 3%, drops, Dlvl 1-4 1% |
| Rohain 1790636777 | Kni | 17842 | 11 | 7 | 7,524 | 11,811 | 31,565 | yes | cause not found 42%, drops, Dlvl 5+ 27%, floor, Dlvl 5+ 21% |
| SlipperyJim 1780167992 | Tou | 7615 | 6 | 6 | 2,820 | 5,081 | 6,003 | yes | sold: other items 82%, starting gold 13%, stash 2% |
| Supper 1784217834 | Cav | 7258 | 9 | 14 | 3,600 | 7,469 | 8,070 | no | vault 70%, stash 10%, floor, Dlvl 5+ 9% |
| Yurla 1783195263 | Wiz | 18167 | 15 | 13 | 6,120 | 7,500 | 16,321 | no | sold: gems 26%, sold: other items 17%, drops, Dlvl 5+ 16% |
| Yurla 1783871445 | Val | 17626 | 10 | 7 | 4,760 | 5,000 | 8,032 | yes | sold: gems 29%, drops, Dlvl 1-4 28%, floor, Dlvl 1-4 16% |
| ais523 1777932977 | Val | 2764 | 6 | 6 | 1,836 | 4,037 | 4,191 | yes | vault 91%, floor, Dlvl 1-4 5%, floor, Mines 4% |
| booboo90 1778529268 | Hea | 3818 | 2 | 7 | 1,656 | 3,703 | 4,034 | yes | sold: other items 61%, starting gold 36%, floor, Dlvl 1-4 2% |
| bwv 1783649348 | Wiz | 21329 | 12 | 7 | 5,016 | 9,286 | 12,086 | yes | vault 76%, floor, Dlvl 5+ 10%, drops, Dlvl 5+ 6% |
| eddiesitnik18 1791663235 | Val | 15517 | 10 | 7 | 4,200 | 6,226 | 6,496 | yes | floor, Dlvl 1-4 67%, sold: other items 10%, floor, Dlvl 5+ 6% |
| jdjenk 1795870228 | Kni | 7561 | 9 | 7 | 5,800 | 11,313 | 11,451 | yes | floor, Mines 98%, floor, Dlvl 5+ 2%, sold: other items 0% |
| jdjenk 1797990336 | Wiz | 15122 | 11 | 14 | 3,543 | 5,376 | 22,650 | no | vault 55%, floor, Dlvl 5+ 30%, floor, Dlvl 1-4 13% |
| mvanity 1784233452 | Val | 8335 | 10 | 6 | 4,240 | 6,365 | 6,768 | yes | drops, Dlvl 1-4 61%, floor, Dlvl 5+ 16%, sold: other items 15% |
| nnnet 1785161421 | Wiz | 1695 | 1 | 7 | 384 | 494 | 780 | yes | sold: other items 79%, floor, Mines 12%, cause not found 5% |
| racquetabuse 1788197512 | Mon | 1097 | 6 | 5 | 2,952 | 3,429 | 3,424 | yes | stash 45%, floor, Mines 37%, sold: other items 18% |
| relapseVIII 1779642880 | Arc | 7214 | 7 | 6 | 2,800 | 4,330 | 5,871 | yes | vault 55%, floor, Dlvl 5+ 38%, floor, Dlvl 1-4 3% |
| rschaff 1783832013 | Val | 12972 | 10 | 5 | 4,620 | 6,181 | 6,281 | yes | floor, Mines 56%, stash 25%, drops, Dlvl 5+ 9% |
| rschaff 1797057246 | Wiz | 9589 | 9 | 5 | 3,114 | 4,672 | 6,599 | yes | drops, Dlvl 1-4 48%, vault 27%, dug out of rock 16% |
| rschaff 1797944713 | Val | 16443 | 12 | 6 | 5,952 | 15,368 | 16,280 | yes | vault 50%, floor, Dlvl 5+ 19%, drops, Dlvl 5+ 13% |
| vikingjs 1784403180 | Arc | 4697 | 2 | 7 | 892 | 988 | 1,676 | yes | sold: other items 82%, stash 11%, floor, Dlvl 1-4 3% |
| yvm 1798118450 | Wiz | 4703 | 8 | 6 | 3,904 | 4,145 | 4,212 | yes | vault 72%, sold: other items 13%, drops, Mines 8% |
| zwarf 1797909298 | Mon | 43752 | 18 | 27 | 6,840 | 9,282 | 79,017 | no | drops, Dlvl 5+ 50%, floor, Dlvl 5+ 28%, vault 8% |

### Verbatim examples (the message the gold rise was matched to; the median-sized case of each source)

- floor gold: Prowler 1779657795, turn 17468, Dlvl 8, +64: `$ - 64 gold pieces (148 in total).`
- monster drop: relapseVIII 1779642880, turn 6302, Dlvl 5, +91 (killed: leprechaun): `$ - 91 gold pieces.  You hear some noises in the distance.`
- vault: ais523 1777932977, turn 1463, Dlvl 5, +571: `$ - 571 gold pieces (2038 in total).`
- dug out: Prowler 1784030302, turn 10039, Dlvl 11, +137: `$ - 137 gold pieces (290 in total).`
- sale: gems: Prowler 1779578229, turn 7972, Dlvl 3, +750: `You sold an uncursed aquamarine stone for 750 gold pieces.`
- sale: other items: KnightLite 1783995100, turn 2161, Dlvl 6, +100: `You sold an uncursed scroll called 200 KO BATE for 100 gold pieces.`
- take-out of own container: Yurla 1783871445, turn 4300, Dlvl 3, +690: `$ - 753 gold pieces.`

## Ascenders: 27 games, 12 accounts

- first purchase: turn 12,972 (7,414 to 18,173), Dlvl 6 (6 to 7), XL 9 (8 to 11); offer 3,400 (2,768 to 4,587); price shown by the prompt 3,360 (2,736 to 4,587); gold on the status line at the prompt 5,081 (4,440 to 7,565); stash gold known at the prompt 951 (0 to 3,544)
- total gold gained before the purchase (starting gold + every source, stash moves netted out): median 10,038 (5,937 to 15,410)
- ledger check: opening + gains - spending (not counting stash moves) is within 20% of the gold on hand plus stash at the prompt in 22 of 27 games
- unobserved turns inside the pre-purchase recording (gold-status gaps over 300 turns): 0 (0 to 0)
- stash (a bag, sack or box) filled before the purchase in 24 games; stash gold known at the prompt in 18
- games where a vault heist was detected before the purchase: 9 of 27

### Where the gold comes from: grouped (pooled share, 90% interval from account resampling; per-game median; games where the group gave 10% or more; games where it was the largest)

| Source | Pooled share (90% interval) | Per-game median | Games with 10% or more | Largest source in |
|---|---|---|---|---|
| floor gold | 39% (22% to 47%) | 33% | 20 of 27 | 10 |
| monster drops | 24% (14% to 38%) | 9% | 13 of 27 | 3 |
| selling | 17% (7% to 26%) | 8% | 13 of 27 | 7 |
| vault | 11% (5% to 33%) | 0% | 6 of 27 | 5 |
| unseen (stash origin, no message) | 6% (3% to 7%) | 0% | 4 of 27 | 1 |
| starting gold | 2% (1% to 4%) | 0% | 4 of 27 | 1 |
| digging and chests | 0% (0% to 1%) | 0% | 1 of 27 | 0 |

Games with no vault gold (18 of 27): floor gold 48% (20% to 51%), selling 27% (23% to 50%), monster drops 14% (12% to 26%), unseen (stash origin, no message) 8% (1% to 10%), starting gold 3% (2% to 10%), digging and chests 0% (0% to 0%).

### By place

| Place | Pooled share (90% interval) |
|---|---|
| Dlvl 5 and deeper main dungeon (floor gold and monster drops) | 40% (21% to 59%) |
| sold to shopkeepers | 17% (6% to 26%) |
| Mines (floor gold and monster drops) | 12% (1% to 18%) |
| vault | 11% (4% to 33%) |
| Dlvl 1-4 main dungeon (floor gold and monster drops) | 11% (6% to 15%) |
| everything else | 9% (6% to 11%) |

Spending before the purchase (status-line falls other than moves into a stash), all games: unlabelled fall 49,134, dropped 41,433, shop purchase 17,492, theft (leprechaun/nymph) 10,895, priest donation 3,881; total 122,835 against 347,362 gained. Gold moved into and out of the hero's own stash, own dropped gold picked up again and gold recovered from a thief are not counted as gains: take-out of own container 224,730, own dropped gold re-picked 27,079, gold recovered from a thief 9,181.

### Fine-grained sources

| Source | Pooled share (90% interval) | Gold, all games | Games with any | Games with 10% or more | Per-game median |
|---|---|---|---|---|---|
| floor gold, Dlvl 5+ | 21% (11% to 24%) | 72,535 | 25 | 11 | 7% |
| monster drops, Dlvl 5+ | 19% (9% to 37%) | 66,561 | 20 | 10 | 6% |
| vault | 11% (4% to 32%) | 39,301 | 9 | 6 | 0% |
| sold: gems | 11% (2% to 17%) | 38,810 | 12 | 11 | 0% |
| floor gold, Mines | 10% (0% to 15%) | 34,679 | 16 | 7 | 0% |
| floor gold, Dlvl 1-4 | 8% (4% to 11%) | 28,496 | 27 | 7 | 3% |
| sold: other items | 6% (3% to 14%) | 20,196 | 20 | 6 | 2% |
| cause not found | 4% (0% to 5%) | 12,394 | 10 | 1 | 0% |
| monster drops, Dlvl 1-4 | 3% (1% to 6%) | 10,073 | 20 | 3 | 0% |
| taken from a stash whose filling was not seen | 3% (1% to 5%) | 10,027 | 9 | 3 | 0% |
| starting gold | 2% (1% to 4%) | 6,812 | 9 | 4 | 0% |
| monster drops, Mines | 2% (0% to 3%) | 6,131 | 9 | 1 | 0% |
| dug out of rock | 0% (0% to 1%) | 1,347 | 5 | 1 | 0% |

### Gold at milestones (status-line gold; with the stash balance the ledger saw in brackets)

| Milestone | n | carried gold, median (quartiles) | carried + known stash |
|---|---|---|---|
| Dlvl 2 arrival | 27 | 12 (8 to 298) | 12 (8 to 298) |
| Mines entry | 27 | 31 (20 to 348) | 34 (22 to 349) |
| Minetown arrival | 24 | 76 (24 to 360) | 246 (56 to 1,213) |
| first purchase prompt | 27 | 5,081 (4,440 to 7,565) | 7,789 (4,552 to 10,607) |

### First Minetown visit versus the purchase (24 games where the purchase level is Minetown and the first arrival is known)

- price used: the prompt's own S2 at the purchase scaled by the peak XL at each earlier moment (the suggested amount is the peak level times a per-game 150 to 250 per unit, doubled; protection needs an offer of S2 up to 1.5 times S2)
- bought on the first visit (before leaving the Minetown level): 5 of 24
- carried + stash gold covered the price already on arrival: 6 of 24; at some moment of the first visit: 3 of 24
- first visit enough gold but bought on a later visit: 0; first visit short of gold, bought later: 19
- gold over price on arrival (ratio): 0.08 (0.03 to 0.94); XL on arrival 6 (5 to 6); XL at purchase 9 (8 to 11); turns from arrival to the offer 8,391 (295 to 14,635)

### When the gold first covered the price (the start of the unbroken stretch ending at the prompt)

- XL when it did: 9 (7 to 10); XL at the purchase: 9 (8 to 11); turns between them: 1,022 (312 to 3,754); price per XL (S2 over peak XL): 388 (344 to 473)

- purchases recorded per buyer (partial recordings, a lower bound): 29 games, median 2.0, mean 3.0, max 7; games recorded for 80% or more of their turns (11): median 4.0

### Monster drops by the monster killed (gold, pickups)

leprechaun 48,378 (120); ? 6,235 (6); gecko 3,645 (4); hill orc 3,205 (38); large cat 2,875 (1); wererat 2,680 (1); forest centaur 2,384 (2); crocodile 2,286 (1); gold golem 1,667 (10); dingo 1,638 (1); mountain centaur 1,529 (1); dwarf 1,199 (38)

### Per game (gold gained by source before the first purchase; shares of the game total)

| Game | Role | Turn | XL | Dlvl | Offer | Gold on hand | Gained | Minetown | Largest sources |
|---|---|---|---|---|---|---|---|---|---|
| KnightLite 1783995100 | Sam | 14913 | 10 | 6 | 3,400 | 6,719 | 8,020 | yes | sold: gems 35%, drops, Dlvl 5+ 33%, floor, Dlvl 5+ 24% |
| MalcolmMasher 1780142971 | Ran | 11904 | 9 | 7 | 2,737 | 4,090 | 4,666 | yes | floor, Dlvl 1-4 60%, drops, Dlvl 5+ 26%, sold: other items 8% |
| MrSnide 1784049158 | Tou | 5286 | 8 | 6 | 2,800 | 4,554 | 5,329 | yes | vault 83%, starting gold 12%, cause not found 2% |
| Prowler 1779122191 | Tou | 13244 | 9 | 6 | 3,240 | 9,306 | 10,987 | yes | drops, Mines 33%, floor, Mines 27%, drops, Dlvl 5+ 23% |
| Prowler 1779219028 | Arc | 2352 | 3 | 5 | 1,464 | 2,048 | 3,675 | yes | floor, Mines 56%, floor, Dlvl 1-4 30%, sold: gems 14% |
| Prowler 1779578229 | Bar | 8109 | 9 | 7 | 2,736 | 4,930 | 10,749 | yes | floor, Mines 46%, sold: gems 44%, floor, Dlvl 5+ 4% |
| Prowler 1779657795 | Hea | 18772 | 11 | 11 | 4,048 | 4,863 | 14,539 | no | floor, Dlvl 5+ 55%, floor, Dlvl 1-4 16%, drops, Dlvl 5+ 11% |
| Prowler 1779748768 | Sam | 12057 | 11 | 6 | 3,806 | 4,550 | 8,601 | yes | stash 29%, sold: gems 27%, floor, Dlvl 5+ 24% |
| Prowler 1780006637 | Val | 15626 | 9 | 5 | 4,446 | 6,798 | 21,785 | yes | sold: gems 34%, floor, Dlvl 1-4 23%, floor, Dlvl 5+ 22% |
| Prowler 1780155020 | Wiz | 19087 | 11 | 7 | 5,456 | 6,859 | 20,632 | yes | floor, Mines 33%, sold: gems 21%, stash 17% |
| Prowler 1780267208 | Rog | 20056 | 11 | 5 | 3,916 | 7,630 | 17,813 | yes | floor, Mines 43%, floor, Dlvl 1-4 23%, sold: gems 11% |
| Prowler 1783672302 | Kni | 6075 | 8 | 6 | 2,720 | 5,190 | 12,393 | yes | sold: gems 48%, floor, Mines 35%, floor, Dlvl 1-4 8% |
| Prowler 1784030302 | Wiz | 18179 | 11 | 6 | 4,554 | 8,942 | 18,723 | yes | floor, Dlvl 5+ 45%, drops, Dlvl 5+ 29%, drops, Dlvl 1-4 10% |
| Prowler 1784189499 | Tou | 25053 | 11 | 6 | 3,432 | 10,103 | 13,284 | yes | floor, Dlvl 5+ 84%, drops, Dlvl 5+ 7%, starting gold 6% |
| Prowler 1784742733 | Arc | 10117 | 8 | 6 | 3,216 | 376 | 10,038 | yes | cause not found 52%, sold: gems 20%, drops, Dlvl 5+ 12% |
| Prowler 1785153179 | Hea | 3578 | 1 | 7 | 760 | 1,355 | 1,413 | yes | starting gold 95%, floor, Dlvl 1-4 2%, drops, Mines 2% |
| SlipperyJim 1780167992 | Tou | 7615 | 6 | 6 | 2,820 | 5,081 | 6,003 | yes | sold: other items 82%, starting gold 13%, stash 2% |
| Yurla 1783195263 | Wiz | 18167 | 15 | 13 | 6,120 | 7,500 | 16,321 | no | sold: gems 26%, sold: other items 17%, drops, Dlvl 5+ 16% |
| Yurla 1783871445 | Val | 17626 | 10 | 7 | 4,760 | 5,000 | 8,032 | yes | sold: gems 29%, drops, Dlvl 1-4 28%, floor, Dlvl 1-4 16% |
| ais523 1777932977 | Val | 2764 | 6 | 6 | 1,836 | 4,037 | 4,191 | yes | vault 91%, floor, Dlvl 1-4 5%, floor, Mines 4% |
| booboo90 1778529268 | Hea | 3818 | 2 | 7 | 1,656 | 3,703 | 4,034 | yes | sold: other items 61%, starting gold 36%, floor, Dlvl 1-4 2% |
| bwv 1783649348 | Wiz | 21329 | 12 | 7 | 5,016 | 9,286 | 12,086 | yes | vault 76%, floor, Dlvl 5+ 10%, drops, Dlvl 5+ 6% |
| relapseVIII 1779642880 | Arc | 7214 | 7 | 6 | 2,800 | 4,330 | 5,871 | yes | vault 55%, floor, Dlvl 5+ 38%, floor, Dlvl 1-4 3% |
| rschaff 1783832013 | Val | 12972 | 10 | 5 | 4,620 | 6,181 | 6,281 | yes | floor, Mines 56%, stash 25%, drops, Dlvl 5+ 9% |
| rschaff 1797057246 | Wiz | 9589 | 9 | 5 | 3,114 | 4,672 | 6,599 | yes | drops, Dlvl 1-4 48%, vault 27%, dug out of rock 16% |
| rschaff 1797944713 | Val | 16443 | 12 | 6 | 5,952 | 15,368 | 16,280 | yes | vault 50%, floor, Dlvl 5+ 19%, drops, Dlvl 5+ 13% |
| zwarf 1797909298 | Mon | 43752 | 18 | 27 | 6,840 | 9,282 | 79,017 | no | drops, Dlvl 5+ 50%, floor, Dlvl 5+ 28%, vault 8% |

### Verbatim examples (the message the gold rise was matched to; the median-sized case of each source)

- floor gold: MalcolmMasher 1780142971, turn 11086, Dlvl 2, +66: `$ - 66 gold pieces (2677 in total).`
- monster drop: Prowler 1779748768, turn 8021, Dlvl 6, +104 (killed: leprechaun): `$ - 104 gold pieces.`
- vault: relapseVIII 1779642880, turn 2335, Dlvl 4, +481: `$ - 481 gold pieces (681 in total).`
- dug out: Prowler 1784030302, turn 10039, Dlvl 11, +137: `$ - 137 gold pieces (290 in total).`
- sale: gems: Prowler 1779578229, turn 7972, Dlvl 3, +750: `You sold an uncursed aquamarine stone for 750 gold pieces.`
- sale: other items: KnightLite 1783995100, turn 2161, Dlvl 6, +100: `You sold an uncursed scroll called 200 KO BATE for 100 gold pieces.`
- take-out of own container: Yurla 1783195263, turn 12481, Dlvl 3, +852: `$ - 1645 gold pieces.`

## Near-ascenders: 15 games, 12 accounts

- first purchase: turn 4,703 (3,074 to 7,948), Dlvl 7 (6 to 8), XL 8 (6 to 10); offer 3,200 (2,183 to 4,052); price shown by the prompt 3,200 (2,163 to 4,052); gold on the status line at the prompt 4,747 (3,358 to 6,296); stash gold known at the prompt 0 (0 to 5)
- total gold gained before the purchase (starting gold + every source, stash moves netted out): median 6,496 (3,818 to 9,822)
- ledger check: opening + gains - spending (not counting stash moves) is within 20% of the gold on hand plus stash at the prompt in 14 of 15 games
- unobserved turns inside the pre-purchase recording (gold-status gaps over 300 turns): 0 (0 to 0)
- stash (a bag, sack or box) filled before the purchase in 10 games; stash gold known at the prompt in 4
- games where a vault heist was detected before the purchase: 5 of 15

### Where the gold comes from: grouped (pooled share, 90% interval from account resampling; per-game median; games where the group gave 10% or more; games where it was the largest)

| Source | Pooled share (90% interval) | Per-game median | Games with 10% or more | Largest source in |
|---|---|---|---|---|
| floor gold | 32% (16% to 47%) | 17% | 9 of 15 | 3 |
| vault | 23% (10% to 36%) | 0% | 6 of 15 | 4 |
| unseen (stash origin, no message) | 21% (7% to 33%) | 5% | 6 of 15 | 3 |
| monster drops | 16% (7% to 28%) | 8% | 5 of 15 | 2 |
| selling | 4% (2% to 10%) | 1% | 6 of 15 | 2 |
| digging and chests | 2% (0% to 5%) | 0% | 0 of 15 | 0 |
| starting gold | 1% (0% to 3%) | 0% | 1 of 15 | 1 |

Games with no vault gold (9 of 15): floor gold 42% (23% to 74%), monster drops 23% (10% to 35%), unseen (stash origin, no message) 22% (1% to 34%), selling 6% (2% to 18%), digging and chests 4% (0% to 7%), starting gold 3% (0% to 4%).

### By place

| Place | Pooled share (90% interval) |
|---|---|
| everything else | 24% (8% to 40%) |
| vault | 23% (11% to 36%) |
| Dlvl 5 and deeper main dungeon (floor gold and monster drops) | 20% (7% to 31%) |
| Dlvl 1-4 main dungeon (floor gold and monster drops) | 16% (8% to 29%) |
| Mines (floor gold and monster drops) | 12% (2% to 23%) |
| sold to shopkeepers | 4% (2% to 10%) |

Spending before the purchase (status-line falls other than moves into a stash), all games: unlabelled fall 27,700, theft (leprechaun/nymph) 5,529, priest donation 3,202, dropped 2,754, shop purchase 2,715; total 41,900 against 130,199 gained. Gold moved into and out of the hero's own stash, own dropped gold picked up again and gold recovered from a thief are not counted as gains: take-out of own container 50,731, own dropped gold re-picked 2,566, gold recovered from a thief 64.

### Fine-grained sources

| Source | Pooled share (90% interval) | Gold, all games | Games with any | Games with 10% or more | Per-game median |
|---|---|---|---|---|---|
| vault | 23% (10% to 37%) | 30,147 | 6 | 6 | 0% |
| cause not found | 13% (0% to 26%) | 16,769 | 8 | 2 | 0% |
| floor gold, Dlvl 5+ | 12% (4% to 17%) | 16,157 | 11 | 3 | 2% |
| floor gold, Mines | 10% (0% to 21%) | 13,193 | 6 | 3 | 0% |
| floor gold, Dlvl 1-4 | 9% (4% to 18%) | 11,990 | 15 | 4 | 1% |
| monster drops, Dlvl 5+ | 8% (1% to 16%) | 10,334 | 8 | 1 | 1% |
| taken from a stash whose filling was not seen | 8% (1% to 18%) | 10,087 | 9 | 4 | 0% |
| monster drops, Dlvl 1-4 | 7% (2% to 15%) | 8,586 | 11 | 3 | 1% |
| sold: other items | 4% (2% to 10%) | 5,454 | 11 | 6 | 1% |
| dug out of rock | 2% (0% to 5%) | 3,127 | 3 | 0 | 0% |
| monster drops, Mines | 2% (0% to 6%) | 2,491 | 3 | 1 | 0% |
| starting gold | 1% (0% to 3%) | 1,863 | 1 | 1 | 0% |
| sold: contents of a container | 0% (0% to 0%) | 1 | 1 | 0 | 0% |

### Gold at milestones (status-line gold; with the stash balance the ledger saw in brackets)

| Milestone | n | carried gold, median (quartiles) | carried + known stash |
|---|---|---|---|
| Dlvl 2 arrival | 15 | 12 (7 to 17) | 12 (7 to 17) |
| Mines entry | 15 | 95 (41 to 771) | 95 (41 to 771) |
| Minetown arrival | 12 | 502 (83 to 1,891) | 958 (140 to 2,094) |
| first purchase prompt | 15 | 4,747 (3,358 to 6,296) | 4,747 (3,358 to 6,917) |

### First Minetown visit versus the purchase (12 games where the purchase level is Minetown and the first arrival is known)

- price used: the prompt's own S2 at the purchase scaled by the peak XL at each earlier moment (the suggested amount is the peak level times a per-game 150 to 250 per unit, doubled; protection needs an offer of S2 up to 1.5 times S2)
- bought on the first visit (before leaving the Minetown level): 5 of 12
- carried + stash gold covered the price already on arrival: 4 of 12; at some moment of the first visit: 4 of 12
- first visit enough gold but bought on a later visit: 1; first visit short of gold, bought later: 6
- gold over price on arrival (ratio): 0.41 (0.08 to 1.09); XL on arrival 6 (3 to 6); XL at purchase 7 (4 to 9); turns from arrival to the offer 988 (433 to 3,437)

### When the gold first covered the price (the start of the unbroken stretch ending at the prompt)

- XL when it did: 8 (4 to 10); XL at the purchase: 8 (6 to 10); turns between them: 254 (56 to 1,300); price per XL (S2 over peak XL): 424 (388 to 490)

- purchases recorded per buyer (partial recordings, a lower bound): 24 games, median 1.0, mean 2.8, max 10; games recorded for 80% or more of their turns (5): median 1.0

### Monster drops by the monster killed (gold, pickups)

vampire lady 7,393 (3); gnome lord 2,157 (1); large mimic 2,050 (1); warg 1,928 (1); kobold zombie 1,464 (2); fog cloud 1,259 (3); hill orc 1,078 (8); leprechaun 742 (5); newt 403 (3); floating eye 378 (6); Gorogula of Gorairuk 286 (1); iguana 257 (3)

### Per game (gold gained by source before the first purchase; shares of the game total)

| Game | Role | Turn | XL | Dlvl | Offer | Gold on hand | Gained | Minetown | Largest sources |
|---|---|---|---|---|---|---|---|---|---|
| Hamfist 1788067153 | Wiz | 3754 | 7 | 6 | 2,366 | 4,712 | 4,884 | yes | vault 46%, floor, Dlvl 1-4 24%, sold: other items 11% |
| Katti 1796582249 | Arc | 3945 | 7 | 6 | 3,066 | 4,747 | 8,193 | yes | cause not found 38%, drops, Mines 26%, drops, Dlvl 1-4 18% |
| LemurUNC 1795635381 | Wiz | 2310 | 5 | 6 | 2,000 | 5,055 | 5,054 | yes | floor, Dlvl 1-4 59%, drops, Dlvl 1-4 41%, floor, Dlvl 5+ 0% |
| LemurUNC 1797976046 | Sam | 5915 | 8 | 10 | 3,200 | 3,288 | 13,036 | no | stash 54%, vault 42%, drops, Dlvl 5+ 2% |
| Rohain 1788836085 | Hea | 2395 | 1 | 8 | 972 | 1,829 | 1,940 | yes | starting gold 96%, floor, Dlvl 1-4 3%, drops, Dlvl 1-4 1% |
| Rohain 1790636777 | Kni | 17842 | 11 | 7 | 7,524 | 11,811 | 31,565 | yes | cause not found 42%, drops, Dlvl 5+ 27%, floor, Dlvl 5+ 21% |
| Supper 1784217834 | Cav | 7258 | 9 | 14 | 3,600 | 7,469 | 8,070 | no | vault 70%, stash 10%, floor, Dlvl 5+ 9% |
| eddiesitnik18 1791663235 | Val | 15517 | 10 | 7 | 4,200 | 6,226 | 6,496 | yes | floor, Dlvl 1-4 67%, sold: other items 10%, floor, Dlvl 5+ 6% |
| jdjenk 1795870228 | Kni | 7561 | 9 | 7 | 5,800 | 11,313 | 11,451 | yes | floor, Mines 98%, floor, Dlvl 5+ 2%, sold: other items 0% |
| jdjenk 1797990336 | Wiz | 15122 | 11 | 14 | 3,543 | 5,376 | 22,650 | no | vault 55%, floor, Dlvl 5+ 30%, floor, Dlvl 1-4 13% |
| mvanity 1784233452 | Val | 8335 | 10 | 6 | 4,240 | 6,365 | 6,768 | yes | drops, Dlvl 1-4 61%, floor, Dlvl 5+ 16%, sold: other items 15% |
| nnnet 1785161421 | Wiz | 1695 | 1 | 7 | 384 | 494 | 780 | yes | sold: other items 79%, floor, Mines 12%, cause not found 5% |
| racquetabuse 1788197512 | Mon | 1097 | 6 | 5 | 2,952 | 3,429 | 3,424 | yes | stash 45%, floor, Mines 37%, sold: other items 18% |
| vikingjs 1784403180 | Arc | 4697 | 2 | 7 | 892 | 988 | 1,676 | yes | sold: other items 82%, stash 11%, floor, Dlvl 1-4 3% |
| yvm 1798118450 | Wiz | 4703 | 8 | 6 | 3,904 | 4,145 | 4,212 | yes | vault 72%, sold: other items 13%, drops, Mines 8% |

### Verbatim examples (the message the gold rise was matched to; the median-sized case of each source)

- floor gold: Rohain 1790636777, turn 9558, Dlvl 12, +61: `$ - 61 gold pieces (468 in total).`
- monster drop: eddiesitnik18 1791663235, turn 13562, Dlvl 4, +52 (killed: brown pudding): `$ - 52 gold pieces.  T - an elven dagger (at the ready).  B - 2 elven daggers.  C - a wand of secret`
- vault: yvm 1798118450, turn 3246, Dlvl 7, +811: `$ - 811 gold pieces (3508 in total).`
- dug out: Rohain 1790636777, turn 15603, Dlvl 18, +3,036: `You have a little trouble lifting $ - 3109 gold pieces (7798 in total).`
- sale: other items: yvm 1798118450, turn 546, Dlvl 2, +65: `You sold an uncursed potion of blindness for 75 gold pieces.`
- take-out of own container: eddiesitnik18 1791663235, turn 6332, Dlvl 7, +378: `You have a little trouble removing $ - 472 gold pieces (473 in total).`

## Ordinary players: 5 games, 5 accounts

- first purchase: turn 4,742 (3,216 to 5,942), Dlvl 7 (7 to 7), XL 5 (2 to 6); offer 2,400 (1,635 to 2,976); price shown by the prompt 2,400 (1,632 to 2,976); gold on the status line at the prompt 3,220 (2,524 to 3,940); stash gold known at the prompt 0 (0 to 0)
- total gold gained before the purchase (starting gold + every source, stash moves netted out): median 3,485 (2,941 to 3,971)
- ledger check: opening + gains - spending (not counting stash moves) is within 20% of the gold on hand plus stash at the prompt in 3 of 5 games
- unobserved turns inside the pre-purchase recording (gold-status gaps over 300 turns): 0 (0 to 0)
- stash (a bag, sack or box) filled before the purchase in 2 games; stash gold known at the prompt in 0
- games where a vault heist was detected before the purchase: 3 of 5

### Where the gold comes from: grouped (pooled share, 90% interval from account resampling; per-game median; games where the group gave 10% or more; games where it was the largest)

| Source | Pooled share (90% interval) | Per-game median | Games with 10% or more | Largest source in |
|---|---|---|---|---|
| vault | 52% (19% to 81%) | 76% | 3 of 5 | 3 |
| monster drops | 22% (1% to 50%) | 1% | 1 of 5 | 1 |
| starting gold | 13% (0% to 37%) | 0% | 2 of 5 | 1 |
| floor gold | 8% (2% to 14%) | 2% | 1 of 5 | 0 |
| unseen (stash origin, no message) | 3% (0% to 5%) | 0% | 0 of 5 | 0 |
| digging and chests | 2% (0% to 5%) | 0% | 0 of 5 | 0 |
| selling | 0% (0% to 0%) | 0% | 0 of 5 | 0 |

Games with no vault gold (2 of 5): monster drops 56% (0% to 76%), starting gold 26% (0% to 98%), floor gold 15% (2% to 19%), unseen (stash origin, no message) 3% (0% to 4%), selling 0% (0% to 0%), digging and chests 0% (0% to 0%).

### By place

| Place | Pooled share (90% interval) |
|---|---|
| vault | 52% (19% to 81%) |
| Dlvl 1-4 main dungeon (floor gold and monster drops) | 26% (1% to 62%) |
| everything else | 18% (5% to 40%) |
| Dlvl 5 and deeper main dungeon (floor gold and monster drops) | 4% (1% to 9%) |
| Mines (floor gold and monster drops) | 0% (0% to 1%) |
| sold to shopkeepers | 0% (0% to 0%) |

Spending before the purchase (status-line falls other than moves into a stash), all games: dropped 6,718, unlabelled fall 500, theft (leprechaun/nymph) 289, shop purchase 202; total 7,709 against 16,558 gained. Gold moved into and out of the hero's own stash, own dropped gold picked up again and gold recovered from a thief are not counted as gains: own dropped gold re-picked 6,453, take-out of own container 5,000, gold recovered from a thief 289.

### Fine-grained sources

| Source | Pooled share (90% interval) | Gold, all games | Games with any | Games with 10% or more | Per-game median |
|---|---|---|---|---|---|
| vault | 52% (17% to 81%) | 8,597 | 3 | 3 | 76% |
| monster drops, Dlvl 1-4 | 21% (0% to 49%) | 3,457 | 3 | 1 | 0% |
| starting gold | 13% (0% to 37%) | 2,130 | 2 | 2 | 0% |
| floor gold, Dlvl 1-4 | 6% (1% to 12%) | 923 | 5 | 1 | 1% |
| taken from a stash whose filling was not seen | 3% (0% to 5%) | 456 | 2 | 0 | 0% |
| floor gold, Dlvl 5+ | 2% (0% to 5%) | 409 | 3 | 0 | 1% |
| dug out of rock | 2% (0% to 5%) | 318 | 1 | 0 | 0% |
| monster drops, Dlvl 5+ | 1% (0% to 3%) | 215 | 2 | 0 | 0% |
| monster drops, Mines | 0% (0% to 1%) | 32 | 1 | 0 | 0% |
| floor gold, Mines | 0% (0% to 0%) | 17 | 1 | 0 | 0% |
| cause not found | 0% (0% to 0%) | 4 | 1 | 0 | 0% |

### Gold at milestones (status-line gold; with the stash balance the ledger saw in brackets)

| Milestone | n | carried gold, median (quartiles) | carried + known stash |
|---|---|---|---|
| Dlvl 2 arrival | 5 | 197 (3 to 550) | 197 (3 to 550) |
| Mines entry | 5 | 2,475 (1,364 to 3,220) | 3,220 (2,475 to 3,940) |
| Minetown arrival | 5 | 2,486 (1,364 to 3,220) | 3,220 (2,486 to 3,940) |
| first purchase prompt | 5 | 3,220 (2,524 to 3,940) | 3,220 (2,524 to 3,940) |

### First Minetown visit versus the purchase (5 games where the purchase level is Minetown and the first arrival is known)

- price used: the prompt's own S2 at the purchase scaled by the peak XL at each earlier moment (the suggested amount is the peak level times a per-game 150 to 250 per unit, doubled; protection needs an offer of S2 up to 1.5 times S2)
- bought on the first visit (before leaving the Minetown level): 3 of 5
- carried + stash gold covered the price already on arrival: 5 of 5; at some moment of the first visit: 1 of 5
- first visit enough gold but bought on a later visit: 1; first visit short of gold, bought later: 1
- gold over price on arrival (ratio): 1.32 (1.29 to 1.97); XL on arrival 6 (4 to 6); XL at purchase 6 (5 to 6); turns from arrival to the offer 285 (267 to 357)

### When the gold first covered the price (the start of the unbroken stretch ending at the prompt)

- XL when it did: 5 (3 to 6); XL at the purchase: 6 (5 to 6); turns between them: 1,641 (1,559 to 1,820); price per XL (S2 over peak XL): 480 (430 to 496)

- purchases recorded per buyer (partial recordings, a lower bound): 11 games, median 1.0, mean 3.5, max 11; games recorded for 80% or more of their turns (6): median 1.0

### Monster drops by the monster killed (gold, pickups)

dwarf queen 2,456 (1); leprechaun 912 (2); dwarf king 449 (1); hill orc 58 (2); red mold 39 (1); ogre 29 (1); Mordor orc 23 (1); gecko 16 (3); iguana 11 (1)

### Per game (gold gained by source before the first purchase; shares of the game total)

| Game | Role | Turn | XL | Dlvl | Offer | Gold on hand | Gained | Minetown | Largest sources |
|---|---|---|---|---|---|---|---|---|---|
| badday 1784057369 | Tou | 4742 | 6 | 5 | 2,976 | 3,940 | 3,971 | yes | vault 78%, starting gold 14%, stash 7% |
| ChoHag 1785444342 | Mon | 5942 | 2 | 7 | 1,635 | 3,220 | 3,485 | yes | vault 76%, dug out of rock 9%, floor, Dlvl 5+ 9% |
| Quietust 1796258430 | Pri | 9846 | 9 | 7 | 3,870 | 4,544 | 4,544 | yes | drops, Dlvl 1-4 76%, floor, Dlvl 1-4 18%, stash 4% |
| Gabzu 1789227003 | Arc | 2895 | 5 | 7 | 2,400 | 2,524 | 2,941 | yes | vault 97%, drops, Mines 1%, floor, Dlvl 1-4 1% |
| DrabEmordnilap 1791915213 | Hea | 3216 | 1 | 8 | 648 | 1,364 | 1,617 | yes | starting gold 98%, floor, Dlvl 1-4 2% |

### Verbatim examples (the message the gold rise was matched to; the median-sized case of each source)

- floor gold: ChoHag 1785444342, turn 1420, Dlvl 6, +33: `$ - 33 gold pieces (70 in total).  The homunculus bites!`
- monster drop: Quietust 1796258430, turn 9439, Dlvl 3, +39 (killed: red mold): `$ - 39 gold pieces (1018 in total).`
- vault: badday 1784057369, turn 2918, Dlvl 6, +490: `$ - 490 gold pieces (1350 in total).`
- dug out: ChoHag 1785444342, turn 4227, Dlvl 9, +318: `$ - 318 gold pieces (510 in total).  T - a wand of digging.`
- take-out of own container: badday 1784057369, turn 911, Dlvl 3, +264: `$ - 264 gold pieces (839 in total).  D - a banana.  E - a curved wand.`

## What the data cannot show

- Recordings are partial. Only games recorded unbroken from the start up to the first purchase are here, so late first purchases are missing and the ledger describes early buyers. The shares are shares of gold seen, with the remainder shown as "cause not found" (a rise of the status line with no pickup, sale or kill message in the window) and "taken from a stash whose filling was not seen".
- Stable-reading rule: a status value must persist over three readings, so a pickup immediately spent or lost is dropped, and two pickups within one window share one set of messages. Monster drops are pickups within 3 turns of a kill message, so a pet kill or a pickup next to a corpse can be miscounted either way. Vaults are the heist detector (three or more pickups of 51+ gold within 15 turns on one level in one 2x2 block), a lower bound.
- Gold inside bags is invisible to the status line. The stash balance is the sum of puts and take-outs the ledger saw; contents screens were not read. A hero who put gold into a bag in an unrecorded stretch shows up as "taken from a stash whose filling was not seen".
- Mines gold is the gold gained between the last descent from the branch level to the Minetown level and the purchase, plus (for games with a dumplog) the first Mines visit; Mines levels 3 and 4 share Dlvl numbers with main levels, so the split uses turns, not level numbers. For ordinary games, which have no dumplog, the branch level is inferred from the Minetown level (3 or 4 below the branch), so their Mines split is approximate.
- The price comparison uses carried gold plus the stash the ledger saw. A hero who had enough gold but had not entered the temple, or who spent the gold on the way, is not distinguished from one who was short.

