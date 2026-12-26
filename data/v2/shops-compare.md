# Old against new: shops, gold, pet theft, credit tricks, vaults, fountains and sinks, camps

Old = the published runs (data/*.json, tools on 80x24 raw/); new = the same scripts on rawN (data/v2/*.json): native-size tty pieces, curses pieces through the curses reader, one record per message, legacy-80x24 pieces left out.
Rows flagged `>10%` moved more than 10% relative; `changed` means a non-numeric or zero-base change.  Counts of games use the xlog cohort that has at least one rawN piece: 708 games (277 ascender, 431 near-ascender) against 794 (334, 460): 86 games (57 ascender, 29 near) have only pieces with no usable status line.

Summary: 992 numeric rows, 661 moved more than 10%, 19 ascender-versus-near comparisons, 6 of them change sign.

## Sign changes in ascender-versus-near (or against-1) comparisons

| chapter | comparison | old asc | old near | new asc | new near | flag |
|---|---|---:|---:|---:|---:|---|
| 03 | buy rate, Dlvl 1-4 | 0.557 | 0.483 | 0.832 | 0.884 | SIGN |
| 03 | sell rate, Dlvl 1-4 | 0.651 | 1.03 | 0.621 | 1.06 |  |
| 03 | buy rate, Dlvl 5-9 | 0.643 | 0.706 | 0.943 | 1.24 |  |
| 03 | sell rate, Dlvl 5-9 | 0.818 | 1.15 | 0.784 | 1.17 |  |
| 03 | ascender sells vs buys per 1k, Dlvl 1-4 (asc only) | 0.651 | 0.557 | 0.621 | 0.832 | SIGN |
| 03 | ascender sells vs buys per 1k, Dlvl 5-9 (asc only) | 0.818 | 0.643 | 0.784 | 0.943 | SIGN |
| 05 | vault share of protection money (all purchases) | 0.149 | 0.229 | 0.092 | 0.128 |  |
| 03 | sale share of protection money (all purchases) | 0.042 | 0.064 | 0.064 | 0.044 | SIGN |
| 05 | vault share of all new gold | 0.095 | 0.19 | 0.076 | 0.186 |  |
| 03 | theft share of pet-in-shop games | 0.281 | 0.303 | 0.284 | 0.359 |  |
| 13 | altar_sacrifice: ratio asc/near against 1 | 0.915 | 1 | 0.775 | 1 |  |
| 13 | elbereth_camp: ratio asc/near against 1 | 0.478 | 1 | 0.651 | 1 |  |
| 13 | marker_writing: ratio asc/near against 1 | 7.15 | 1 | 5.63 | 1 |  |
| 13 | dilute_potions: ratio asc/near against 1 | 1.66 | 1 | 1.64 | 1 |  |
| 13 | blank_scrolls: ratio asc/near against 1 | 3.74 | 1 | 3.15 | 1 |  |
| 13 | holy_water_batches: ratio asc/near against 1 | 2.78 | 1 | 1.91 | 1 |  |
| 13 | protection_buys: ratio asc/near against 1 | 0.793 | 1 | 0.999 | 1 |  |
| 13 | wraith_xp: ratio asc/near against 1 | 1.01 | 1 | 0.967 | 1 | SIGN |
| 13 | troll_farm: ratio asc/near against 1 | 1.19 | 1 | 0.88 | 1 | SIGN |

## Headline numbers

| chapter | number | group | old | new | change | group n old / new | flag |
|---|---|---|---:|---:|---:|---|---|
| 03 | shop buys per 1,000 observed turns, Dlvl 1-4 | asc | 0.557 | 0.832 | +49% | 254 / 265 | >10% |
| 03 | shop sells per 1,000 observed turns, Dlvl 1-4 | asc | 0.651 | 0.621 | -5% | 254 / 265 |  |
| 03 | pet thefts, Dlvl 1-4 | asc | 22 | 43 | +95% |  /  | >10% |
| 03 | shop buys per 1,000 observed turns, Dlvl 5-9 | asc | 0.643 | 0.943 | +47% | 218 / 228 | >10% |
| 03 | shop sells per 1,000 observed turns, Dlvl 5-9 | asc | 0.818 | 0.784 | -4% | 218 / 228 |  |
| 03 | pet thefts, Dlvl 5-9 | asc | 7 | 11 | +57% |  /  | >10% |
| 03 | shop buys per 1,000 observed turns, Dlvl 10-14 | asc | 0.114 | 0.26 | +129% | 145 / 164 | >10% |
| 03 | shop sells per 1,000 observed turns, Dlvl 10-14 | asc | 0.0695 | 0.0638 | -8% | 145 / 164 |  |
| 03 | pet thefts, Dlvl 10-14 | asc | 1 | 0 | -100% |  /  | >10% |
| 03 | shop buys per 1,000 observed turns, Dlvl 15+ | asc | 0.0306 | 0.0712 | +133% | 118 / 125 | >10% |
| 03 | shop sells per 1,000 observed turns, Dlvl 15+ | asc | 0.0034 | 0.0131 | +284% | 118 / 125 | >10% |
| 03 | pet thefts, Dlvl 15+ | asc | 0 | 0 |  |  /  |  |
| 03 | shop buys per 1,000 turns, Dlvl 2-9 pooled | asc | 0.685 | 0.99 | +44% |  /  | >10% |
| 03 | shop sells per 1,000 turns, Dlvl 2-9 pooled | asc | 0.839 | 0.786 | -6% |  /  |  |
| 03 | games with shop turns observed (all bands) | asc | 262 | 269 | +3% |  /  |  |
| 03 | ordinary purchases | asc | 583 | 1265 | +117% |  /  | >10% |
| 03 | ordinary sales | asc | 683 | 946 | +39% |  /  | >10% |
| 03 | accounts purchasing | asc | 40 | 51 | +28% |  /  | >10% |
| 03 | accounts selling | asc | 44 | 50 | +14% |  /  | >10% |
| 03 | median purchase price | asc | 67 | 67 | +0% |  /  |  |
| 03 | median sale price | asc | 23 | 25 | +9% |  /  |  |
| 03 | share of purchases that are potion | asc | 0.233 | 0.212 | -9% | 583 / 1265 |  |
| 03 | share of purchases that are tool | asc | 0.197 | 0.184 | -7% | 583 / 1265 |  |
| 03 | share of purchases that are scroll | asc | 0.196 | 0.183 | -7% | 583 / 1265 |  |
| 03 | share of purchases that are food | asc | 0.132 | 0.111 | -16% | 583 / 1265 | >10% |
| 03 | share of purchases that are armor | asc | 0.0909 | 0.149 | +64% | 583 / 1265 | >10% |
| 03 | share of purchases that are spellbook | asc | 0.048 | 0.0403 | -16% | 583 / 1265 | >10% |
| 03 | share of purchase gold that is potion | asc | 0.302 | 0.298 | -1% |  /  |  |
| 03 | share of purchase gold that is scroll | asc | 0.208 | 0.202 | -3% |  /  |  |
| 03 | share of sales that are weapon | asc | 0.231 | 0.216 | -7% |  /  |  |
| 03 | share of sales that are armor | asc | 0.198 | 0.221 | +12% |  /  | >10% |
| 03 | share of sales that are spellbook | asc | 0.126 | 0.161 | +28% |  /  | >10% |
| 03 | share of sales that are gem | asc | 0.107 | 0.123 | +15% |  /  | >10% |
| 03 | share of sale gold that is gems | asc | 0.61 | 0.657 | +8% |  /  |  |
| 03 | shop buys per 1,000 observed turns, Dlvl 1-4 | near | 0.483 | 0.884 | +83% | 249 / 258 | >10% |
| 03 | shop sells per 1,000 observed turns, Dlvl 1-4 | near | 1.03 | 1.06 | +3% | 249 / 258 |  |
| 03 | pet thefts, Dlvl 1-4 | near | 32 | 51 | +59% |  /  | >10% |
| 03 | shop buys per 1,000 observed turns, Dlvl 5-9 | near | 0.706 | 1.24 | +76% | 239 / 254 | >10% |
| 03 | shop sells per 1,000 observed turns, Dlvl 5-9 | near | 1.15 | 1.17 | +2% | 239 / 254 |  |
| 03 | pet thefts, Dlvl 5-9 | near | 8 | 17 | +112% |  /  | >10% |
| 03 | shop buys per 1,000 observed turns, Dlvl 10-14 | near | 0.273 | 0.862 | +216% | 169 / 179 | >10% |
| 03 | shop sells per 1,000 observed turns, Dlvl 10-14 | near | 0.0941 | 0.0437 | -53% | 169 / 179 | >10% |
| 03 | pet thefts, Dlvl 10-14 | near | 0 | 1 |  |  /  | changed |
| 03 | shop buys per 1,000 observed turns, Dlvl 15+ | near | 0.083 | 0.196 | +136% | 230 / 239 | >10% |
| 03 | shop sells per 1,000 observed turns, Dlvl 15+ | near | 0.00415 | 0.00377 | -9% | 230 / 239 |  |
| 03 | pet thefts, Dlvl 15+ | near | 1 | 1 | +0% |  /  |  |
| 03 | shop buys per 1,000 turns, Dlvl 2-9 pooled | near | 0.659 | 1.17 | +78% |  /  | >10% |
| 03 | shop sells per 1,000 turns, Dlvl 2-9 pooled | near | 1.19 | 1.22 | +3% |  /  |  |
| 03 | games with shop turns observed (all bands) | near | 410 | 425 | +4% |  /  |  |
| 03 | ordinary purchases | near | 857 | 1771 | +107% |  /  | >10% |
| 03 | ordinary sales | near | 1388 | 1535 | +11% |  /  | >10% |
| 03 | accounts purchasing | near | 75 | 86 | +15% |  /  | >10% |
| 03 | accounts selling | near | 72 | 76 | +6% |  /  |  |
| 03 | median purchase price | near | 60 | 50 | -17% |  /  | >10% |
| 03 | median sale price | near | 25 | 25 | +0% |  /  |  |
| 03 | share of purchases that are potion | near | 0.161 | 0.176 | +9% | 857 / 1771 |  |
| 03 | share of purchases that are tool | near | 0.226 | 0.189 | -17% | 857 / 1771 | >10% |
| 03 | share of purchases that are scroll | near | 0.179 | 0.172 | -4% | 857 / 1771 |  |
| 03 | share of purchases that are food | near | 0.182 | 0.137 | -25% | 857 / 1771 | >10% |
| 03 | share of purchases that are armor | near | 0.119 | 0.205 | +72% | 857 / 1771 | >10% |
| 03 | share of purchases that are spellbook | near | 0.0338 | 0.026 | -23% | 857 / 1771 | >10% |
| 03 | share of purchase gold that is potion | near | 0.216 | 0.245 | +14% |  /  | >10% |
| 03 | share of purchase gold that is scroll | near | 0.183 | 0.186 | +1% |  /  |  |
| 03 | share of sales that are weapon | near | 0.272 | 0.282 | +4% |  /  |  |
| 03 | share of sales that are armor | near | 0.195 | 0.214 | +10% |  /  | >10% |
| 03 | share of sales that are spellbook | near | 0.16 | 0.146 | -9% |  /  |  |
| 03 | share of sales that are gem | near | 0.0317 | 0.028 | -12% |  /  | >10% |
| 03 | share of sale gold that is gems | near | 0.183 | 0.216 | +18% |  /  | >10% |
| 03 | credit trick (clone windows): games | asc | 3 | 7 | +133% |  /  | >10% |
| 03 | credit trick (clone windows): accounts | asc | 2 | 4 | +100% |  /  | >10% |
| 03 | credit trick (clone windows): sale gold in windows | asc | 23794 | 33449 | +41% |  /  | >10% |
| 03 | credit trick (resale windows): games | asc | 10 | 15 | +50% |  /  | >10% |
| 03 | credit trick (resale windows): accounts | asc | 7 | 9 | +29% |  /  | >10% |
| 03 | credit trick (resale windows): sale gold in windows | asc | 21428 | 92724 | +333% |  /  | >10% |
| 03 | credit trick (clone windows): games | near | 8 | 20 | +150% |  /  | >10% |
| 03 | credit trick (clone windows): accounts | near | 8 | 12 | +50% |  /  | >10% |
| 03 | credit trick (clone windows): sale gold in windows | near | 30173 | 109022 | +261% |  /  | >10% |
| 03 | credit trick (resale windows): games | near | 9 | 25 | +178% |  /  | >10% |
| 03 | credit trick (resale windows): accounts | near | 7 | 20 | +186% |  /  | >10% |
| 03 | credit trick (resale windows): sale gold in windows | near | 18698 | 73374 | +292% |  /  | >10% |
| 03/05 | sales as share of all new gold (loops out) | asc | 0.033 | 0.049 | +48% | 124 / 112 | >10% |
| 05 | vault share of all new gold | asc | 0.095 | 0.076 | -20% | 124 / 112 | >10% |
| 05 | vault visits | asc | 49 | 60 | +22% | 16 / 20 | >10% |
| 05 | vault gold | asc | 183619 | 206866 | +13% |  /  | >10% |
| 05 | vault visits with an opening message | asc | 14 | 25 | +79% |  /  | >10% |
| 05 | vault visits with a guard message | asc | 2 | 2 | +0% |  /  |  |
| 03/05 | protection money from ordinary sale, all purchases | asc | 0.042 | 0.064 | +52% | 108 / 207 | >10% |
| 03/05 | protection money from vault, all purchases | asc | 0.149 | 0.092 | -38% | 108 / 207 | >10% |
| 03/05 | protection money from ordinary sale, games recorded from turn 1 | asc | 0.148 | 0.117 | -21% | 29 / 46 | >10% |
| 03/05 | protection money from vault, games recorded from turn 1 | asc | 0.164 | 0.142 | -13% | 29 / 46 | >10% |
| 03/05 | sales as share of all new gold (loops out) | near | 0.038 | 0.037 | -3% | 213 / 202 |  |
| 05 | vault share of all new gold | near | 0.19 | 0.186 | -2% | 213 / 202 |  |
| 05 | vault visits | near | 94 | 105 | +12% | 33 / 41 | >10% |
| 05 | vault gold | near | 433250 | 502784 | +16% |  /  | >10% |
| 05 | vault visits with an opening message | near | 34 | 65 | +91% |  /  | >10% |
| 05 | vault visits with a guard message | near | 4 | 4 | +0% |  /  |  |
| 03/05 | protection money from ordinary sale, all purchases | near | 0.064 | 0.044 | -31% | 107 / 211 | >10% |
| 03/05 | protection money from vault, all purchases | near | 0.229 | 0.128 | -44% | 107 / 211 | >10% |
| 03/05 | protection money from ordinary sale, games recorded from turn 1 | near | 0.123 | 0.075 | -39% | 74 / 161 | >10% |
| 03/05 | protection money from vault, games recorded from turn 1 | near | 0.134 | 0.081 | -40% | 74 / 161 | >10% |
| 03 | games in cohort | asc | 334 | 277 | -17% | 57 / 95 | >10% |
| 03 | games with a shop visit seen | asc | 99 | 132 | +33% | 57 / 95 | >10% |
| 03 | games with the pet seen in a shop | asc | 57 | 95 | +67% | 57 / 95 | >10% |
| 03 | games with a pet theft of shop goods | asc | 16 | 27 | +69% | 57 / 95 | >10% |
| 03 | games with a door-standing theft | asc | 13 | 19 | +46% | 57 / 95 | >10% |
| 03 | theft share of pet-in-shop games | asc | 0.281 | 0.284 | +1% | 57 / 95 |  |
| 03 | pet thefts (distinct items) | asc | 30 | 54 | +80% |  /  | >10% |
| 03 | thefts with the hero at the door or outside | asc | 23 | 36 | +57% |  /  | >10% |
| 03 | median XL at the theft | asc | 2 | 2.5 | +25% |  /  | >10% |
| 03 | thefts in Dlvl 1-4 | asc | 22 | 43 | +95% |  /  | >10% |
| 03 | thefts in Dlvl 5-9 | asc | 7 | 11 | +57% |  /  | >10% |
| 03 | thefts of scroll | asc | 11 | 14 | +27% |  /  | >10% |
| 03 | thefts of armor | asc | 6 | 13 | +117% |  /  | >10% |
| 03 | thefts of spellbook | asc | 3 | 3 | +0% |  /  |  |
| 03 | thefts of potion | asc | 0 | 6 |  |  /  | changed |
| 03 | thefts of food | asc | 2 | 7 | +250% |  /  | >10% |
| 03 | thefts of ring | asc | 0 | 2 |  |  /  | changed |
| 03 | games in cohort | near | 460 | 431 | -6% | 89 / 131 |  |
| 03 | games with a shop visit seen | near | 173 | 213 | +23% | 89 / 131 | >10% |
| 03 | games with the pet seen in a shop | near | 89 | 131 | +47% | 89 / 131 | >10% |
| 03 | games with a pet theft of shop goods | near | 27 | 47 | +74% | 89 / 131 | >10% |
| 03 | games with a door-standing theft | near | 19 | 33 | +74% | 89 / 131 | >10% |
| 03 | theft share of pet-in-shop games | near | 0.303 | 0.359 | +18% | 89 / 131 | >10% |
| 03 | pet thefts (distinct items) | near | 41 | 70 | +71% |  /  | >10% |
| 03 | thefts with the hero at the door or outside | near | 25 | 44 | +76% |  /  | >10% |
| 03 | median XL at the theft | near | 3 | 3 | +0% |  /  |  |
| 03 | thefts in Dlvl 1-4 | near | 32 | 51 | +59% |  /  | >10% |
| 03 | thefts in Dlvl 5-9 | near | 8 | 17 | +112% |  /  | >10% |
| 03 | thefts of scroll | near | 8 | 10 | +25% |  /  | >10% |
| 03 | thefts of armor | near | 7 | 11 | +57% |  /  | >10% |
| 03 | thefts of spellbook | near | 1 | 6 | +500% |  /  | >10% |
| 03 | thefts of potion | near | 7 | 10 | +43% |  /  | >10% |
| 03 | thefts of food | near | 6 | 8 | +33% |  /  | >10% |
| 03 | thefts of ring | near | 4 | 4 | +0% |  /  |  |
| 03 | thefts per visit with the pet inside, Dlvl 1-4 | asc | 0.0756 | 0.0663 | -12% | 291 / 649 | >10% |
| 03 | thefts per visit with the pet inside, Dlvl 5-9 | asc | 0.0446 | 0.0241 | -46% | 157 / 456 | >10% |
| 03 | thefts per visit with the pet inside, Dlvl 1-4 | near | 0.103 | 0.0765 | -26% | 311 / 667 | >10% |
| 03 | thefts per visit with the pet inside, Dlvl 5-9 | near | 0.0356 | 0.027 | -24% | 225 / 630 | >10% |
| 03 | credit cloning (pet) strict games | asc | 3 | 7 | +133% |  /  | >10% |
| 03 | credit cloning strict games, accounts | asc | 2 | 4 | +100% |  /  | >10% |
| 03 | credit minted in strict clone rounds | asc | 83270 | 117859 | +42% |  /  | >10% |
| 03 | credit cloning (pet) strict games | near | 8 | 20 | +150% |  /  | >10% |
| 03 | credit cloning strict games, accounts | near | 8 | 12 | +50% |  /  | >10% |
| 03 | credit minted in strict clone rounds | near | 127440 | 339107 | +166% |  /  | >10% |
| 03 | credit cloning strict games, all | both | 11 | 27 | +145% |  /  | >10% |
| 03 | credit cloning strict games, accounts | both | 9 | 14 | +56% |  /  | >10% |
| 03 | first strict round: earliest turn | both | 1907 | 562 | -71% |  /  | >10% |
| 03 | first strict round: latest turn | both | 5613 | 5627 | +0% |  /  |  |
| 03 | rounds per strict game: max | both | 13 | 25 | +92% |  /  | >10% |
| 03 | credit minted per strict game: max | both | 50629 | 76802 | +52% |  /  | >10% |
| 03 | credit cloning strong games (8 or more strict rounds) | both | 5 | 10 | +100% |  /  | >10% |
| 03 | credit cloning strong games, accounts | both | 3 | 6 | +100% |  /  | >10% |
| 03 | strict rounds, total | both | 68 | 168 | +147% |  /  | >10% |
| 05 | all (heist+opening) | asc | 20.6 | 26.4 | +28% | 204 / 284 | >10% |
| 05 | by Dlvl 1-4 | asc | 22.4 | 22.4 | +0% | 85 / 134 |  |
| 05 | by Dlvl 10-14 | asc | 21.2 | 29.4 | +39% | 33 / 34 | >10% |
| 05 | by Dlvl 15-19 | asc | 41.7 | 26.3 | -37% | 12 / 19 | >10% |
| 05 | by Dlvl 20+ | asc | 22.2 | 23.5 | +6% | 18 / 17 |  |
| 05 | by Dlvl 5-9 | asc | 12.7 | 32.5 | +156% | 55 / 80 | >10% |
| 05 | by XL 1-7 | asc | 20.2 | 26.3 | +30% | 94 / 152 | >10% |
| 05 | by XL 13-17 | asc | 9.5 | 15.4 | +62% | 21 / 26 | >10% |
| 05 | by XL 18+ | asc | 15.8 | 21.1 | +34% | 19 / 19 | >10% |
| 05 | by XL 8-12 | asc | 25.7 | 31 | +21% | 70 / 87 | >10% |
| 05 | by digging tool in final inventory none | asc | 22.6 | 31.2 | +38% | 31 / 32 | >10% |
| 05 | by digging tool in final inventory tool | asc | 18.8 | 24.8 | +32% | 154 / 234 | >10% |
| 05 | by heard counting | asc | 21.1 | 24 | +14% | 147 / 229 | >10% |
| 05 | by heard footsteps/search | asc | 19.3 | 36.4 | +89% | 57 / 55 | >10% |
| 05 | by role (>=15 known levels) Arc | asc | 68.4 | 76.2 | +11% | 19 / 21 | >10% |
| 05 | by role (>=15 known levels) Bar | asc | 22.2 | 23.1 | +4% | 9 / 13 |  |
| 05 | by role (>=15 known levels) Cav | asc | 14.3 | 22.2 | +55% | 7 / 9 | >10% |
| 05 | by role (>=15 known levels) Hea | asc | 9.1 | 16.7 | +84% | 11 / 18 | >10% |
| 05 | by role (>=15 known levels) Kni | asc | 0 | 33.3 |  | 12 / 15 | changed |
| 05 | by role (>=15 known levels) Pri | asc | 9.1 | 11.8 | +30% | 11 / 17 | >10% |
| 05 | by role (>=15 known levels) Ran | asc | 0 | 5.3 |  | 14 / 19 | changed |
| 05 | by role (>=15 known levels) Rog | asc | 11.1 | 6.2 | -44% | 9 / 16 | >10% |
| 05 | by role (>=15 known levels) Sam | asc | 7.7 | 14.3 | +86% | 13 / 21 | >10% |
| 05 | by role (>=15 known levels) Tou | asc | 0 | 10.8 |  | 23 / 37 | changed |
| 05 | by role (>=15 known levels) Val | asc | 33.3 | 44.2 | +33% | 36 / 52 | >10% |
| 05 | by role (>=15 known levels) Wiz | asc | 17.6 | 22.2 | +26% | 34 / 36 | >10% |
| 05 | by time observed after 1000-2999 | asc | 16.4 | 30.7 | +87% | 61 / 75 | >10% |
| 05 | by time observed after 300-999 | asc | 22.9 | 24.2 | +6% | 118 / 186 |  |
| 05 | by time observed after 3000+ | asc | 20 | 30.4 | +52% | 25 / 23 | >10% |
| 05 | heist only | asc | 14.7 | 12 | -18% | 204 / 284 | >10% |
| 05 | heist+opening+dig msgs | asc | 36.3 | 36.6 | +1% | 204 / 284 |  |
| 05 | known vault levels | asc | 387 | 513 | +33% | 387 / 513 | >10% |
| 05 | no dumplog | asc | 31.6 | 38.9 | +23% | 19 / 18 | >10% |
| 05 | all (heist+opening) | near | 27.6 | 33.1 | +20% | 319 / 396 | >10% |
| 05 | by Dlvl 1-4 | near | 17.7 | 23.1 | +31% | 141 / 173 | >10% |
| 05 | by Dlvl 10-14 | near | 44.4 | 46.3 | +4% | 36 / 41 |  |
| 05 | by Dlvl 15-19 | near | 28.9 | 32.6 | +13% | 38 / 46 | >10% |
| 05 | by Dlvl 20+ | near | 42.3 | 47.4 | +12% | 26 / 38 | >10% |
| 05 | by Dlvl 5-9 | near | 32.5 | 39.8 | +22% | 77 / 98 | >10% |
| 05 | by XL 1-7 | near | 20 | 24.8 | +24% | 185 / 226 | >10% |
| 05 | by XL 13-17 | near | 48.7 | 56.9 | +17% | 39 / 51 | >10% |
| 05 | by XL 18+ | near | 25 | 75 | +200% | 4 / 4 | >10% |
| 05 | by XL 8-12 | near | 34.1 | 37.4 | +10% | 91 / 115 |  |
| 05 | by digging tool in final inventory none | near | 0 | 0 |  | 7 / 7 |  |
| 05 | by digging tool in final inventory tool | near | 34.1 | 39.3 | +15% | 138 / 173 | >10% |
| 05 | by heard counting | near | 25.1 | 29.4 | +17% | 243 / 313 | >10% |
| 05 | by heard footsteps/search | near | 35.5 | 47 | +32% | 76 / 83 | >10% |
| 05 | by role (>=15 known levels) Arc | near | 68.4 | 80.9 | +18% | 38 / 47 | >10% |
| 05 | by role (>=15 known levels) Cav | near | 40 | 33.3 | -17% | 10 / 12 | >10% |
| 05 | by role (>=15 known levels) Hea | near | 18.2 | 23.1 | +27% | 11 / 13 | >10% |
| 05 | by role (>=15 known levels) Kni | near | 30.8 | 18.2 | -41% | 13 / 22 | >10% |
| 05 | by role (>=15 known levels) Mon | near | 44.4 | 54.5 | +23% | 9 / 11 | >10% |
| 05 | by role (>=15 known levels) Pri | near | 50 | 55.6 | +11% | 18 / 18 | >10% |
| 05 | by role (>=15 known levels) Ran | near | 0 | 25 |  | 11 / 16 | changed |
| 05 | by role (>=15 known levels) Rog | near | 21.4 | 21.4 | +0% | 14 / 14 |  |
| 05 | by role (>=15 known levels) Sam | near | 40 | 35.9 | -10% | 30 / 39 | >10% |
| 05 | by role (>=15 known levels) Tou | near | 9.1 | 19 | +109% | 11 / 21 | >10% |
| 05 | by role (>=15 known levels) Val | near | 7 | 13.8 | +97% | 71 / 87 | >10% |
| 05 | by role (>=15 known levels) Wiz | near | 22.5 | 32.6 | +45% | 80 / 89 | >10% |
| 05 | by time observed after 1000-2999 | near | 26.7 | 29.7 | +11% | 45 / 64 | >10% |
| 05 | by time observed after 300-999 | near | 27.1 | 32.9 | +21% | 258 / 319 | >10% |
| 05 | by time observed after 3000+ | near | 37.5 | 53.8 | +43% | 16 / 13 | >10% |
| 05 | heist only | near | 19.4 | 18.2 | -6% | 319 / 396 |  |
| 05 | heist+opening+dig msgs | near | 37.6 | 39.6 | +5% | 319 / 396 |  |
| 05 | known vault levels | near | 564 | 688 | +22% | 564 / 688 | >10% |
| 05 | no dumplog | near | 23.6 | 29.2 | +24% | 174 / 216 | >10% |
| 04 | fountains: by Dlvl 1-4 | asc | 24.3 | 25.6 | +5% | 136 / 172 |  |
| 04 | fountains: by Dlvl 10-14 | asc | 15.6 | 23.1 | +48% | 96 / 117 | >10% |
| 04 | fountains: by Dlvl 15-19 | asc | 10.8 | 10.6 | -2% | 65 / 85 |  |
| 04 | fountains: by Dlvl 20+ | asc | 10.9 | 10 | -8% | 174 / 261 |  |
| 04 | fountains: by Dlvl 5-9 | asc | 20.6 | 23.7 | +15% | 141 / 198 | >10% |
| 04 | fountains: by XL when first seen 1-7 | asc | 26.9 | 28.3 | +5% | 167 / 237 |  |
| 04 | fountains: by XL when first seen 13-17 | asc | 21.1 | 15.3 | -27% | 95 / 157 | >10% |
| 04 | fountains: by XL when first seen 18+ | asc | 3 | 3.3 | +10% | 337 / 429 |  |
| 04 | fountains: by XL when first seen 8-12 | asc | 32.5 | 43.7 | +34% | 114 / 151 | >10% |
| 04 | fountains: by game turn when first seen 20k+ | asc | 9.6 | 10 | +4% | 429 / 578 |  |
| 04 | fountains: by game turn when first seen 5k-20k | asc | 28.1 | 35.8 | +27% | 96 / 137 | >10% |
| 04 | fountains: by game turn when first seen <5k | asc | 28.8 | 28.8 | +0% | 160 / 226 |  |
| 04 | fountains: cell interacted | asc | 12.1 | 14.2 | +17% | 1524 / 2022 | >10% |
| 04 | fountains: cell walked onto | asc | 33.5 | 39.1 | +17% | 1524 / 2022 | >10% |
| 04 | fountains: cells seen | asc | 1524 | 2022 | +33% | 1524 / 2022 | >10% |
| 04 | fountains: games with an interaction | asc | 30.7 | 34.7 | +13% | 75 / 95 | >10% |
| 04 | fountains: interacted: dip | asc | 11.5 | 13.7 | +19% | 1524 / 2022 | >10% |
| 04 | fountains: interacted: other result | asc | 8.7 | 11 | +26% | 1524 / 2022 | >10% |
| 04 | fountains: interacted: quaff | asc | 0.6 | 0.7 | +17% | 1524 / 2022 | >10% |
| 04 | fountains: levels seen | asc | 612 | 833 | +36% | 612 / 833 | >10% |
| 04 | sinks: by Dlvl 1-4 | asc | 5.9 | 8 | +36% | 51 / 75 | >10% |
| 04 | sinks: by Dlvl 10-14 | asc | 3.7 | 2.6 | -30% | 27 / 38 | >10% |
| 04 | sinks: by Dlvl 15-19 | asc | 5.9 | 7.7 | +31% | 17 / 26 | >10% |
| 04 | sinks: by Dlvl 20+ | asc | 3 | 2.4 | -20% | 33 / 41 | >10% |
| 04 | sinks: by Dlvl 5-9 | asc | 2.6 | 6.2 | +138% | 38 / 48 | >10% |
| 04 | sinks: by XL when first seen 1-7 | asc | 7 | 12.1 | +73% | 43 / 66 | >10% |
| 04 | sinks: by XL when first seen 13-17 | asc | 0 | 0 |  | 25 / 37 |  |
| 04 | sinks: by XL when first seen 18+ | asc | 1.1 | 0.9 | -18% | 87 / 106 | >10% |
| 04 | sinks: by XL when first seen 8-12 | asc | 11.1 | 9.8 | -12% | 27 / 41 | >10% |
| 04 | sinks: by game turn when first seen 20k+ | asc | 2.6 | 2 | -23% | 115 / 152 | >10% |
| 04 | sinks: by game turn when first seen 5k-20k | asc | 4.5 | 5.7 | +27% | 22 / 35 | >10% |
| 04 | sinks: by game turn when first seen <5k | asc | 7.3 | 12.7 | +74% | 41 / 63 | >10% |
| 04 | sinks: cell interacted | asc | 3.4 | 4.7 | +38% | 233 / 295 | >10% |
| 04 | sinks: cell walked onto | asc | 21 | 33.2 | +58% | 233 / 295 | >10% |
| 04 | sinks: cells seen | asc | 233 | 295 | +27% | 233 / 295 | >10% |
| 04 | sinks: games with an interaction | asc | 8.62 | 12.9 | +49% | 58 / 70 | >10% |
| 04 | sinks: interacted: dip | asc | 0.4 | 1 | +150% | 233 / 295 | >10% |
| 04 | sinks: interacted: other result | asc | 3.4 | 4.7 | +38% | 233 / 295 | >10% |
| 04 | sinks: interacted: quaff | asc | 0 | 0 |  | 233 / 295 |  |
| 04 | sinks: levels seen | asc | 166 | 228 | +37% | 166 / 228 | >10% |
| 04 | fountains: by Dlvl 1-4 | near | 18.9 | 18.9 | +0% | 217 / 259 |  |
| 04 | fountains: by Dlvl 10-14 | near | 19.2 | 17.5 | -9% | 125 / 166 |  |
| 04 | fountains: by Dlvl 15-19 | near | 11 | 8.8 | -20% | 91 / 125 | >10% |
| 04 | fountains: by Dlvl 20+ | near | 9 | 8.2 | -9% | 178 / 245 |  |
| 04 | fountains: by Dlvl 5-9 | near | 24.2 | 22.2 | -8% | 215 / 279 |  |
| 04 | fountains: by XL when first seen 1-7 | near | 20.5 | 19.6 | -4% | 356 / 429 |  |
| 04 | fountains: by XL when first seen 13-17 | near | 9.1 | 8.4 | -8% | 208 / 287 |  |
| 04 | fountains: by XL when first seen 18+ | near | 4.5 | 4 | -11% | 88 / 126 | >10% |
| 04 | fountains: by XL when first seen 8-12 | near | 21.6 | 19.9 | -8% | 301 / 372 |  |
| 04 | fountains: by game turn when first seen 20k+ | near | 10.1 | 8.8 | -13% | 345 / 488 | >10% |
| 04 | fountains: by game turn when first seen 5k-20k | near | 22.3 | 22 | -1% | 242 / 282 |  |
| 04 | fountains: by game turn when first seen <5k | near | 20.2 | 19.5 | -3% | 352 / 425 |  |
| 04 | fountains: cell interacted | near | 12.3 | 13 | +6% | 2165 / 2336 |  |
| 04 | fountains: cell walked onto | near | 37.8 | 41.1 | +9% | 2165 / 2336 |  |
| 04 | fountains: cells seen | near | 2165 | 2336 | +8% | 2165 / 2336 |  |
| 04 | fountains: games with an interaction | near | 31.1 | 36.4 | +17% | 135 / 162 | >10% |
| 04 | fountains: interacted: dip | near | 10.1 | 10.4 | +3% | 2165 / 2336 |  |
| 04 | fountains: interacted: other result | near | 8.3 | 9.4 | +13% | 2165 / 2336 | >10% |
| 04 | fountains: interacted: quaff | near | 2.5 | 2.4 | -4% | 2165 / 2336 |  |
| 04 | fountains: levels seen | near | 826 | 1074 | +30% | 826 / 1074 | >10% |
| 04 | sinks: by Dlvl 1-4 | near | 6.2 | 6.5 | +5% | 65 / 77 |  |
| 04 | sinks: by Dlvl 10-14 | near | 7.7 | 8.7 | +13% | 39 / 46 | >10% |
| 04 | sinks: by Dlvl 15-19 | near | 16.7 | 13.8 | -17% | 24 / 29 | >10% |
| 04 | sinks: by Dlvl 20+ | near | 7.4 | 5.6 | -24% | 27 / 36 | >10% |
| 04 | sinks: by Dlvl 5-9 | near | 8.1 | 8.8 | +9% | 62 / 68 |  |
| 04 | sinks: by XL when first seen 1-7 | near | 7.3 | 7.5 | +3% | 82 / 93 |  |
| 04 | sinks: by XL when first seen 13-17 | near | 4.3 | 4.9 | +14% | 46 / 61 | >10% |
| 04 | sinks: by XL when first seen 18+ | near | 0 | 0 |  | 16 / 24 |  |
| 04 | sinks: by XL when first seen 8-12 | near | 12 | 13.4 | +12% | 83 / 82 | >10% |
| 04 | sinks: by game turn when first seen 20k+ | near | 6.4 | 5.6 | -13% | 78 / 108 | >10% |
| 04 | sinks: by game turn when first seen 5k-20k | near | 9.9 | 11.3 | +14% | 71 / 62 | >10% |
| 04 | sinks: by game turn when first seen <5k | near | 8 | 9 | +12% | 75 / 89 | >10% |
| 04 | sinks: cell interacted | near | 6.3 | 7.5 | +19% | 302 / 293 | >10% |
| 04 | sinks: cell walked onto | near | 32.5 | 41.6 | +28% | 302 / 293 | >10% |
| 04 | sinks: cells seen | near | 302 | 293 | -3% | 302 / 293 |  |
| 04 | sinks: games with an interaction | near | 11.4 | 11.7 | +2% | 79 / 103 |  |
| 04 | sinks: interacted: dip | near | 0.7 | 0.7 | +0% | 302 / 293 |  |
| 04 | sinks: interacted: other result | near | 5.6 | 6.5 | +16% | 302 / 293 | >10% |
| 04 | sinks: interacted: quaff | near | 2 | 2 | +0% | 302 / 293 |  |
| 04 | sinks: levels seen | near | 217 | 256 | +18% | 217 / 256 | >10% |
| 04 | distinct dip prompts per fountain cell | asc | 383 | 597 | +56% |  /  | >10% |
| 04 | share of dip prompts that are potion | asc | 0.708 | 0.745 | +5% | 383 / 597 |  |
| 04 | share of dip prompts that are long sword | asc | 0.094 | 0.062 | -34% | 383 / 597 | >10% |
| 04 | share of dip prompts that are scroll | asc | 0.0888 | 0.116 | +30% | 383 / 597 | >10% |
| 04 | share of potion dips already diluted | asc | 0.432 | 0.422 | -2% | 271 / 445 |  |
| 04 | distinct dip prompts per fountain cell | near | 459 | 501 | +9% |  /  |  |
| 04 | share of dip prompts that are potion | near | 0.695 | 0.713 | +3% | 459 / 501 |  |
| 04 | share of dip prompts that are long sword | near | 0.148 | 0.136 | -8% | 459 / 501 |  |
| 04 | share of dip prompts that are scroll | near | 0.085 | 0.0838 | -1% | 459 / 501 |  |
| 04 | share of potion dips already diluted | near | 0.42 | 0.42 | +0% | 319 / 357 |  |
| 04 | Excalibur: games with a long-sword dip or Lady message | asc | 10 | 12 | +20% | 334 / 277 | >10% |
| 04 | Excalibur: blessed | asc | 7 | 9 | +29% |  /  | >10% |
| 04 | Excalibur: median XL | asc | 12 | 11 | -8% |  /  |  |
| 04 | Excalibur: games with a long-sword dip or Lady message | near | 15 | 16 | +7% | 460 / 431 |  |
| 04 | Excalibur: blessed | near | 9 | 10 | +11% |  /  | >10% |
| 04 | Excalibur: median XL | near | 9 | 9 | +0% |  /  |  |
| 13 | games in cohort | asc | 334 | 277 | -17% |  /  | >10% |
| 13 | games with 1,000+ observed turns | asc | 214 | 231 | +8% |  /  |  |
| 13 | observed turns | asc | 1812674 | 2278884 | +26% |  /  | >10% |
| 13 | camps (2,500+ turns on a level in one piece) | asc | 62 | 81 | +31% |  /  | >10% |
| 13 | camps unexplained share | asc | 0.08 | 0 | -100% |  /  | >10% |
| 13 | camps labelled "Sokoban puzzle work" | asc | 21 | 41 | +95% | 62 / 81 | >10% |
| 13 | share of camps labelled "Sokoban puzzle work" | asc | 0.339 | 0.506 | +49% | 62 / 81 | >10% |
| 13 | camps labelled "altar or temple work" | asc | 18 | 25 | +39% | 62 / 81 | >10% |
| 13 | share of camps labelled "altar or temple work" | asc | 0.29 | 0.309 | +6% | 62 / 81 |  |
| 13 | camps labelled "heavy fighting" | asc | 7 | 2 | -71% | 62 / 81 | >10% |
| 13 | share of camps labelled "heavy fighting" | asc | 0.113 | 0.0247 | -78% | 62 / 81 | >10% |
| 13 | camps labelled "buying protection" | asc | 4 | 1 | -75% | 62 / 81 | >10% |
| 13 | share of camps labelled "buying protection" | asc | 0.0645 | 0.0123 | -81% | 62 / 81 | >10% |
| 13 | camps labelled "shop trading" | asc | 2 | 8 | +300% | 62 / 81 | >10% |
| 13 | share of camps labelled "shop trading" | asc | 0.0323 | 0.0988 | +206% | 62 / 81 | >10% |
| 13 | camps labelled "Elbereth rest" | asc | 1 | 2 | +100% | 62 / 81 | >10% |
| 13 | share of camps labelled "Elbereth rest" | asc | 0.0161 | 0.0247 | +53% | 62 / 81 | >10% |
| 13 | camps labelled "dilute / blank pipeline" | asc | 1 | 0 | -100% | 62 / 81 | >10% |
| 13 | share of camps labelled "dilute / blank pipeline" | asc | 0.0161 | 0 | -100% | 62 / 81 | >10% |
| 13 | camps labelled "unexplained" | asc | 5 | 0 | -100% | 62 / 81 | >10% |
| 13 | share of camps labelled "unexplained" | asc | 0.0806 | 0 | -100% | 62 / 81 | >10% |
| 13 | camps in Sokoban (boulders) | asc | 20 | 40 | +100% | 62 / 81 | >10% |
| 13 | share of camps in Sokoban (boulders) | asc | 0.323 | 0.494 | +53% | 62 / 81 | >10% |
| 13 | camps in Gnomish Mines (gnomes/dwarves) | asc | 20 | 29 | +45% | 62 / 81 | >10% |
| 13 | share of camps in Gnomish Mines (gnomes/dwarves) | asc | 0.323 | 0.358 | +11% | 62 / 81 | >10% |
| 13 | camps in main dungeon or unlabelled (Dlvl 1-9) | asc | 8 | 8 | +0% | 62 / 81 |  |
| 13 | share of camps in main dungeon or unlabelled (Dlvl 1-9) | asc | 0.129 | 0.0988 | -23% | 62 / 81 | >10% |
| 13 | camps in main dungeon or unlabelled (Dlvl 10-25) | asc | 5 | 2 | -60% | 62 / 81 | >10% |
| 13 | share of camps in main dungeon or unlabelled (Dlvl 10-25) | asc | 0.0806 | 0.0247 | -69% | 62 / 81 | >10% |
| 13 | camps in Castle / Valley zone (26-29) | asc | 5 | 1 | -80% | 62 / 81 | >10% |
| 13 | share of camps in Castle / Valley zone (26-29) | asc | 0.0806 | 0.0123 | -85% | 62 / 81 | >10% |
| 13 | camps in Gehennom (Dlvl 30+) | asc | 3 | 1 | -67% | 62 / 81 | >10% |
| 13 | share of camps in Gehennom (Dlvl 30+) | asc | 0.0484 | 0.0123 | -74% | 62 / 81 | >10% |
| 13 | games in cohort | near | 460 | 431 | -6% |  /  |  |
| 13 | games with 1,000+ observed turns | near | 308 | 323 | +5% |  /  |  |
| 13 | observed turns | near | 2016323 | 2186766 | +8% |  /  |  |
| 13 | camps (2,500+ turns on a level in one piece) | near | 55 | 59 | +7% |  /  |  |
| 13 | camps unexplained share | near | 0.02 | 0.02 | +0% |  /  |  |
| 13 | camps labelled "Sokoban puzzle work" | near | 14 | 14 | +0% | 55 / 59 |  |
| 13 | share of camps labelled "Sokoban puzzle work" | near | 0.255 | 0.237 | -7% | 55 / 59 |  |
| 13 | camps labelled "altar or temple work" | near | 28 | 31 | +11% | 55 / 59 | >10% |
| 13 | share of camps labelled "altar or temple work" | near | 0.509 | 0.525 | +3% | 55 / 59 |  |
| 13 | camps labelled "heavy fighting" | near | 6 | 5 | -17% | 55 / 59 | >10% |
| 13 | share of camps labelled "heavy fighting" | near | 0.109 | 0.0847 | -22% | 55 / 59 | >10% |
| 13 | camps labelled "buying protection" | near | 1 | 1 | +0% | 55 / 59 |  |
| 13 | share of camps labelled "buying protection" | near | 0.0182 | 0.0169 | -7% | 55 / 59 |  |
| 13 | camps labelled "shop trading" | near | 2 | 2 | +0% | 55 / 59 |  |
| 13 | share of camps labelled "shop trading" | near | 0.0364 | 0.0339 | -7% | 55 / 59 |  |
| 13 | camps labelled "Elbereth rest" | near | 0 | 0 |  | 55 / 59 |  |
| 13 | share of camps labelled "Elbereth rest" | near | 0 | 0 |  | 55 / 59 |  |
| 13 | camps labelled "dilute / blank pipeline" | near | 3 | 4 | +33% | 55 / 59 | >10% |
| 13 | share of camps labelled "dilute / blank pipeline" | near | 0.0545 | 0.0678 | +24% | 55 / 59 | >10% |
| 13 | camps labelled "unexplained" | near | 1 | 1 | +0% | 55 / 59 |  |
| 13 | share of camps labelled "unexplained" | near | 0.0182 | 0.0169 | -7% | 55 / 59 |  |
| 13 | camps in Sokoban (boulders) | near | 14 | 14 | +0% | 55 / 59 |  |
| 13 | share of camps in Sokoban (boulders) | near | 0.255 | 0.237 | -7% | 55 / 59 |  |
| 13 | camps in Gnomish Mines (gnomes/dwarves) | near | 28 | 34 | +21% | 55 / 59 | >10% |
| 13 | share of camps in Gnomish Mines (gnomes/dwarves) | near | 0.509 | 0.576 | +13% | 55 / 59 | >10% |
| 13 | camps in main dungeon or unlabelled (Dlvl 1-9) | near | 7 | 6 | -14% | 55 / 59 | >10% |
| 13 | share of camps in main dungeon or unlabelled (Dlvl 1-9) | near | 0.127 | 0.102 | -20% | 55 / 59 | >10% |
| 13 | camps in main dungeon or unlabelled (Dlvl 10-25) | near | 4 | 4 | +0% | 55 / 59 |  |
| 13 | share of camps in main dungeon or unlabelled (Dlvl 10-25) | near | 0.0727 | 0.0678 | -7% | 55 / 59 |  |
| 13 | camps in Castle / Valley zone (26-29) | near | 1 | 1 | +0% | 55 / 59 |  |
| 13 | share of camps in Castle / Valley zone (26-29) | near | 0.0182 | 0.0169 | -7% | 55 / 59 |  |
| 13 | camps in Gehennom (Dlvl 30+) | near | 0 | 0 |  | 55 / 59 |  |
| 13 | share of camps in Gehennom (Dlvl 30+) | near | 0 | 0 |  | 55 / 59 |  |
| 13 | altar_sacrifice: games with an episode | asc | 42 | 52 | +24% | 214 / 231 | >10% |
| 13 | altar_sacrifice: games with an episode | near | 55 | 63 | +15% | 308 / 323 | >10% |
| 13 | altar_sacrifice: Mantel-Haenszel ratio asc/near | both | 0.915 | 0.775 | -15% |  /  | >10% |
| 13 | altar_sacrifice: ratio interval low | both | 0.345 | 0.339 | -2% |  /  |  |
| 13 | altar_sacrifice: ratio interval high | both | 2.93 | 2.09 | -29% |  /  | >10% |
| 13 | altar_sacrifice: episode median turn | asc | 33130 | 24531 | -26% |  /  | >10% |
| 13 | altar_sacrifice: episode median turn | near | 9062 | 9651 | +6% |  /  |  |
| 13 | elbereth_camp: games with an episode | asc | 32 | 58 | +81% | 214 / 231 | >10% |
| 13 | elbereth_camp: games with an episode | near | 62 | 85 | +37% | 308 / 323 | >10% |
| 13 | elbereth_camp: Mantel-Haenszel ratio asc/near | both | 0.478 | 0.651 | +36% |  /  | >10% |
| 13 | elbereth_camp: ratio interval low | both | 0.274 | 0.27 | -1% |  /  |  |
| 13 | elbereth_camp: ratio interval high | both | 0.855 | 1.23 | +44% |  /  | >10% |
| 13 | elbereth_camp: episode median turn | asc | 4321 | 4021 | -7% |  /  |  |
| 13 | elbereth_camp: episode median turn | near | 3066 | 2550 | -17% |  /  | >10% |
| 13 | marker_writing: games with an episode | asc | 32 | 44 | +38% | 214 / 231 | >10% |
| 13 | marker_writing: games with an episode | near | 8 | 13 | +62% | 308 / 323 | >10% |
| 13 | marker_writing: Mantel-Haenszel ratio asc/near | both | 7.15 | 5.63 | -21% |  /  | >10% |
| 13 | marker_writing: ratio interval low | both | 2.85 | 3.1 | +9% |  /  |  |
| 13 | marker_writing: ratio interval high | both | 19.4 | 10.5 | -46% |  /  | >10% |
| 13 | marker_writing: episode median turn | asc | 51611 | 50286 | -3% |  /  |  |
| 13 | marker_writing: episode median turn | near | 24300 | 30160 | +24% |  /  | >10% |
| 13 | dilute_potions: games with an episode | asc | 57 | 79 | +39% | 214 / 231 | >10% |
| 13 | dilute_potions: games with an episode | near | 60 | 77 | +28% | 308 / 323 | >10% |
| 13 | dilute_potions: Mantel-Haenszel ratio asc/near | both | 1.66 | 1.64 | -1% |  /  |  |
| 13 | dilute_potions: ratio interval low | both | 0.896 | 1.03 | +15% |  /  | >10% |
| 13 | dilute_potions: ratio interval high | both | 3.1 | 2.57 | -17% |  /  | >10% |
| 13 | dilute_potions: episode median turn | asc | 36189 | 26055 | -28% |  /  | >10% |
| 13 | dilute_potions: episode median turn | near | 8551 | 9983 | +17% |  /  | >10% |
| 13 | blank_scrolls: games with an episode | asc | 17 | 24 | +41% | 214 / 231 | >10% |
| 13 | blank_scrolls: games with an episode | near | 6 | 10 | +67% | 308 / 323 | >10% |
| 13 | blank_scrolls: Mantel-Haenszel ratio asc/near | both | 3.74 | 3.15 | -16% |  /  | >10% |
| 13 | blank_scrolls: ratio interval low | both | 1.05 | 1.42 | +36% |  /  | >10% |
| 13 | blank_scrolls: ratio interval high | both | 21.6 | 9.93 | -54% |  /  | >10% |
| 13 | blank_scrolls: episode median turn | asc | 34797 | 40964 | +18% |  /  | >10% |
| 13 | blank_scrolls: episode median turn | near | 23460 | 27040 | +15% |  /  | >10% |
| 13 | holy_water_batches: games with an episode | asc | 15 | 18 | +20% | 214 / 231 | >10% |
| 13 | holy_water_batches: games with an episode | near | 11 | 11 | +0% | 308 / 323 |  |
| 13 | holy_water_batches: Mantel-Haenszel ratio asc/near | both | 2.78 | 1.91 | -31% |  /  | >10% |
| 13 | holy_water_batches: ratio interval low | both | 0.257 | 0.605 | +135% |  /  | >10% |
| 13 | holy_water_batches: ratio interval high | both | 8.91 | 4.57 | -49% |  /  | >10% |
| 13 | holy_water_batches: episode median turn | asc | 22158 | 11626 | -48% |  /  | >10% |
| 13 | holy_water_batches: episode median turn | near | 2844 | 3111 | +9% |  /  |  |
| 13 | protection_buys: games with an episode | asc | 7 | 26 | +271% | 214 / 231 | >10% |
| 13 | protection_buys: games with an episode | near | 12 | 29 | +142% | 308 / 323 | >10% |
| 13 | protection_buys: Mantel-Haenszel ratio asc/near | both | 0.793 | 0.999 | +26% |  /  | >10% |
| 13 | protection_buys: ratio interval low | both | 0.101 | 0.494 | +389% |  /  | >10% |
| 13 | protection_buys: ratio interval high | both | 2.85 | 1.82 | -36% |  /  | >10% |
| 13 | protection_buys: episode median turn | asc | 39981 | 17347 | -57% |  /  | >10% |
| 13 | protection_buys: episode median turn | near | 7082 | 7076 | -0% |  /  |  |
| 13 | wraith_xp: games with an episode | asc | 13 | 24 | +85% | 214 / 231 | >10% |
| 13 | wraith_xp: games with an episode | near | 8 | 13 | +62% | 308 / 323 | >10% |
| 13 | wraith_xp: Mantel-Haenszel ratio asc/near | both | 1.01 | 0.967 | -4% |  /  |  |
| 13 | wraith_xp: ratio interval low | both | 0.318 | 0.458 | +44% |  /  | >10% |
| 13 | wraith_xp: ratio interval high | both | 4.21 | 2.54 | -40% |  /  | >10% |
| 13 | wraith_xp: episode median turn | asc | 46243 | 45280 | -2% |  /  |  |
| 13 | wraith_xp: episode median turn | near | 15669 | 18268 | +17% |  /  | >10% |
| 13 | troll_farm: games with an episode | asc | 14 | 26 | +86% | 214 / 231 | >10% |
| 13 | troll_farm: games with an episode | near | 11 | 29 | +164% | 308 / 323 | >10% |
| 13 | troll_farm: Mantel-Haenszel ratio asc/near | both | 1.19 | 0.88 | -26% |  /  | >10% |
| 13 | troll_farm: ratio interval low | both | 0.252 | 0.499 | +98% |  /  | >10% |
| 13 | troll_farm: ratio interval high | both | 4.06 | 1.62 | -60% |  /  | >10% |
| 13 | troll_farm: episode median turn | asc | 36745 | 49967 | +36% |  /  | >10% |
| 13 | troll_farm: episode median turn | near | 28340 | 26410 | -7% |  /  |  |
| 03/11 | armor pieces by route "buy" | asc | 53 | 183 | +245% |  /  | >10% |
| 03/11 | armor "buy": games | asc | 34 | 51 | +50% |  /  | >10% |
| 03/11 | armor pieces by route "theft" | asc | 6 | 13 | +117% |  /  | >10% |
| 03/11 | armor "theft": games | asc | 5 | 9 | +80% |  /  | >10% |
| 03/11 | armor pieces by route "sell" | asc | 169 | 268 | +59% |  /  | >10% |
| 03/11 | armor "sell": games | asc | 40 | 50 | +25% |  /  | >10% |
| 03/11 | armor pieces by route "buy" | near | 123 | 426 | +246% |  /  | >10% |
| 03/11 | armor "buy": games | near | 66 | 81 | +23% |  /  | >10% |
| 03/11 | armor pieces by route "theft" | near | 9 | 14 | +56% |  /  | >10% |
| 03/11 | armor "theft": games | near | 9 | 13 | +44% |  /  | >10% |
| 03/11 | armor pieces by route "sell" | near | 357 | 551 | +54% |  /  | >10% |
| 03/11 | armor "sell": games | near | 67 | 75 | +12% |  /  | >10% |
| 11 | armor summary: ledger_summary/coverage/asc/games | asc | 334 | 277 | -17% |  /  | >10% |
| 11 | armor summary: ledger_summary/coverage/asc/with_snapshots | asc | 272 | 261 | -4% |  /  |  |
| 11 | armor summary: ledger_summary/coverage/asc/start_le_300 | asc | 73 | 97 | +33% |  /  | >10% |
| 11 | armor summary: ledger_summary/coverage/asc/start_le_3000 | asc | 109 | 126 | +16% |  /  | >10% |
| 11 | armor summary: ledger_summary/coverage/asc/ends_in_last_10pct | asc | 156 | 138 | -12% |  /  | >10% |
| 11 | armor summary: ledger_summary/coverage/asc/median_snapshots | asc | 30 | 64 | +113% |  /  | >10% |
| 11 | armor summary: ledger_summary/coverage/asc/median_span | asc | 2224 | 3118 | +40% |  /  | >10% |
| 11 | armor summary: ledger_summary/coverage/near/games | near | 460 | 431 | -6% |  /  |  |
| 11 | armor summary: ledger_summary/coverage/near/with_snapshots | near | 382 | 408 | +7% |  /  |  |
| 11 | armor summary: ledger_summary/coverage/near/start_le_300 | near | 79 | 127 | +61% |  /  | >10% |
| 11 | armor summary: ledger_summary/coverage/near/start_le_3000 | near | 160 | 193 | +21% |  /  | >10% |
| 11 | armor summary: ledger_summary/coverage/near/ends_in_last_10pct | near | 227 | 227 | +0% |  /  |  |
| 11 | armor summary: ledger_summary/coverage/near/median_snapshots | near | 20 | 28 | +40% |  /  | >10% |
| 11 | armor summary: ledger_summary/coverage/near/median_span | near | 1978 | 2116 | +7% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/body/asc/kept | asc | 128 | 137 | +7% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/body/asc/tryon | asc | 56 | 108 | +93% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/body/asc/unknown | asc | 42 | 36 | -14% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/body/near/kept | near | 176 | 210 | +19% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/body/near/tryon | near | 65 | 107 | +65% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/body/near/unknown | near | 35 | 30 | -14% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/cloak/asc/kept | asc | 144 | 166 | +15% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/cloak/asc/tryon | asc | 99 | 171 | +73% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/cloak/asc/unknown | asc | 48 | 57 | +19% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/cloak/near/kept | near | 197 | 236 | +20% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/cloak/near/tryon | near | 105 | 169 | +61% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/cloak/near/unknown | near | 46 | 44 | -4% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shirt/asc/kept | asc | 33 | 29 | -12% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shirt/asc/tryon | asc | 5 | 20 | +300% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shirt/asc/unknown | asc | 11 | 15 | +36% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shirt/near/kept | near | 14 | 14 | +0% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shirt/near/tryon | near | 3 | 0 | -100% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shirt/near/unknown | near | 8 | 7 | -12% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/helm/asc/kept | asc | 144 | 150 | +4% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/helm/asc/tryon | asc | 82 | 115 | +40% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/helm/asc/unknown | asc | 54 | 47 | -13% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/helm/near/kept | near | 179 | 208 | +16% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/helm/near/tryon | near | 71 | 100 | +41% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/helm/near/unknown | near | 32 | 33 | +3% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/gloves/asc/kept | asc | 92 | 91 | -1% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/gloves/asc/tryon | asc | 41 | 85 | +107% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/gloves/asc/unknown | asc | 33 | 33 | +0% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/gloves/near/kept | near | 103 | 126 | +22% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/gloves/near/tryon | near | 41 | 59 | +44% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/gloves/near/unknown | near | 23 | 23 | +0% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/boots/asc/kept | asc | 216 | 235 | +9% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/boots/asc/tryon | asc | 154 | 225 | +46% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/boots/asc/unknown | asc | 56 | 61 | +9% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/boots/near/kept | near | 224 | 256 | +14% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/boots/near/tryon | near | 117 | 147 | +26% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/boots/near/unknown | near | 46 | 47 | +2% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shield/asc/kept | asc | 68 | 70 | +3% |  /  |  |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shield/asc/tryon | asc | 32 | 78 | +144% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shield/asc/unknown | asc | 24 | 37 | +54% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shield/near/kept | near | 65 | 74 | +14% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shield/near/tryon | near | 47 | 56 | +19% |  /  | >10% |
| 11 | armor summary: ledger_summary/keep_vs_tryon/shield/near/unknown | near | 23 | 18 | -22% |  /  | >10% |
| 11 | armor summary: ledger_summary/n_games/asc | asc | 272 | 261 | -4% |  /  |  |
| 11 | armor summary: ledger_summary/n_games/near | near | 382 | 408 | +7% |  /  |  |
| 11 | armor summary: enchant/games/asc | asc | 272 | 261 | -4% |  /  |  |
| 11 | armor summary: enchant/games/near | near | 382 | 408 | +7% |  /  |  |
| 11 | armor summary: enchant/asc/games_with_any_enchant_armor_read | asc | 31 | 78 | +152% |  /  | >10% |
| 11 | armor summary: enchant/asc/games | asc | 272 | 261 | -4% |  /  |  |
| 11 | armor summary: enchant/asc/arm_reads_total | asc | 116 | 721 | +522% |  /  | >10% |
| 11 | armor summary: enchant/asc/wep_reads_total | asc | 173 | 474 | +174% |  /  | >10% |
| 11 | armor summary: enchant/asc/arm_reads_per_game_median_among_readers | asc | 2 | 5.5 | +175% |  /  | >10% |
| 11 | armor summary: enchant/asc/confused_reads_total | asc | 54 | 132 | +144% |  /  | >10% |
| 11 | armor summary: enchant/asc/games_with_confused_read | asc | 22 | 36 | +64% |  /  | >10% |
| 11 | armor summary: enchant/asc/cursed_black_total | asc | 1 | 5 | +400% |  /  | >10% |
| 11 | armor summary: enchant/asc/arm_read_T_median | asc | 43762 | 46126 | +5% |  /  |  |
| 11 | armor summary: enchant/asc/arm_read_D_median | asc | 11 | 10 | -9% |  /  |  |
| 11 | armor summary: enchant/asc/arm_read_XL_median | asc | 18 | 18 | +0% |  /  |  |
| 11 | armor summary: enchant/asc/wep_read_T_median | asc | 42588 | 45457 | +7% |  /  |  |
| 11 | armor summary: enchant/asc/wep_read_D_median | asc | 10 | 10 | +0% |  /  |  |
| 11 | armor summary: enchant/asc/wep_read_XL_median | asc | 18 | 17 | -6% |  /  |  |
| 11 | armor summary: enchant/asc/while_vs_moment/moment | asc | 71 | 398 | +461% |  /  | >10% |
| 11 | armor summary: enchant/asc/while_vs_moment/while | asc | 45 | 323 | +618% |  /  | >10% |
| 11 | armor summary: enchant/asc/armor_bursts | asc | 34 | 119 | +250% |  /  | >10% |
| 11 | armor summary: enchant/asc/weapon_bursts | asc | 22 | 31 | +41% |  /  | >10% |
| 11 | armor summary: enchant/asc/cloak_on_at_read/true | asc | 37 | 177 | +378% |  /  | >10% |
| 11 | armor summary: enchant/asc/cloak_on_at_read/false | asc | 79 | 512 | +548% |  /  | >10% |
| 11 | armor summary: enchant/asc/scroll_stack_buc/blessed | asc | 48 | 189 | +294% |  /  | >10% |
| 11 | armor summary: enchant/asc/scroll_stack_buc/uncursed | asc | 3 | 21 | +600% |  /  | >10% |
| 11 | armor summary: enchant/asc/dip_bless_T_median | asc | 43544 | 49410 | +13% |  /  | >10% |
| 11 | armor summary: enchant/asc/games_with_dip_bless | asc | 133 | 163 | +23% |  /  | >10% |
| 11 | armor summary: enchant/asc/dip_bless_total | asc | 1374 | 3400 | +147% |  /  | >10% |
| 11 | armor summary: enchant/near/games_with_any_enchant_armor_read | near | 40 | 91 | +127% |  /  | >10% |
| 11 | armor summary: enchant/near/games | near | 382 | 408 | +7% |  /  |  |
| 11 | armor summary: enchant/near/arm_reads_total | near | 105 | 403 | +284% |  /  | >10% |
| 11 | armor summary: enchant/near/wep_reads_total | near | 118 | 242 | +105% |  /  | >10% |
| 11 | armor summary: enchant/near/arm_reads_per_game_median_among_readers | near | 1.5 | 3 | +100% |  /  | >10% |
| 11 | armor summary: enchant/near/confused_reads_total | near | 11 | 73 | +564% |  /  | >10% |
| 11 | armor summary: enchant/near/games_with_confused_read | near | 9 | 17 | +89% |  /  | >10% |
| 11 | armor summary: enchant/near/cursed_black_total | near | 6 | 8 | +33% |  /  | >10% |
| 11 | armor summary: enchant/near/arm_read_T_median | near | 23416 | 21547 | -8% |  /  |  |
| 11 | armor summary: enchant/near/arm_read_D_median | near | 8 | 10.5 | +31% |  /  | >10% |
| 11 | armor summary: enchant/near/arm_read_XL_median | near | 12 | 13 | +8% |  /  |  |
| 11 | armor summary: enchant/near/wep_read_T_median | near | 10742 | 18493 | +72% |  /  | >10% |
| 11 | armor summary: enchant/near/wep_read_D_median | near | 6.5 | 7 | +8% |  /  |  |
| 11 | armor summary: enchant/near/wep_read_XL_median | near | 10 | 12 | +20% |  /  | >10% |
| 11 | armor summary: enchant/near/while_vs_moment/moment | near | 53 | 162 | +206% |  /  | >10% |
| 11 | armor summary: enchant/near/while_vs_moment/while | near | 52 | 241 | +363% |  /  | >10% |
| 11 | armor summary: enchant/near/armor_bursts | near | 38 | 100 | +163% |  /  | >10% |
| 11 | armor summary: enchant/near/weapon_bursts | near | 13 | 25 | +92% |  /  | >10% |
| 11 | armor summary: enchant/near/cloak_on_at_read/true | near | 39 | 103 | +164% |  /  | >10% |
| 11 | armor summary: enchant/near/cloak_on_at_read/false | near | 65 | 247 | +280% |  /  | >10% |
| 11 | armor summary: enchant/near/scroll_stack_buc/blessed | near | 34 | 68 | +100% |  /  | >10% |
| 11 | armor summary: enchant/near/scroll_stack_buc/uncursed | near | 8 | 24 | +200% |  /  | >10% |
| 11 | armor summary: enchant/near/scroll_stack_buc/unknown | near | 1 | 9 | +800% |  /  | >10% |
| 11 | armor summary: enchant/near/dip_bless_T_median | near | 14350 | 19939 | +39% |  /  | >10% |
| 11 | armor summary: enchant/near/games_with_dip_bless | near | 128 | 151 | +18% |  /  | >10% |
| 11 | armor summary: enchant/near/dip_bless_total | near | 624 | 1176 | +88% |  /  | >10% |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/games | both | 383 | 383 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/body/worn_pct | both | 96 | 96 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/body/n | both | 367 | 367 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/body/mean | both | 3.83 | 3.83 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/body/pct_le2 | both | 4 | 4 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/body/pct_3 | both | 8 | 8 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/body/pct_4 | both | 88 | 88 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/body/pct_ge5 | both | 1 | 1 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/cloak/worn_pct | both | 99 | 99 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/cloak/n | both | 380 | 380 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/cloak/mean | both | 3.68 | 3.68 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/cloak/pct_le2 | both | 8 | 8 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/cloak/pct_3 | both | 12 | 12 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/cloak/pct_4 | both | 78 | 78 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/cloak/pct_ge5 | both | 2 | 2 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shirt/worn_pct | both | 90 | 90 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shirt/n | both | 345 | 345 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shirt/mean | both | 4.3 | 4.3 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shirt/pct_le2 | both | 2 | 2 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shirt/pct_3 | both | 3 | 3 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shirt/pct_4 | both | 57 | 57 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shirt/pct_ge5 | both | 37 | 37 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/helm/worn_pct | both | 90 | 90 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/helm/n | both | 346 | 346 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/helm/mean | both | 4.39 | 4.39 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/helm/pct_le2 | both | 10 | 10 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/helm/pct_3 | both | 7 | 7 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/helm/pct_4 | both | 50 | 50 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/helm/pct_ge5 | both | 33 | 33 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/gloves/worn_pct | both | 98 | 98 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/gloves/n | both | 375 | 375 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/gloves/mean | both | 3.78 | 3.78 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/gloves/pct_le2 | both | 7 | 7 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/gloves/pct_3 | both | 9 | 9 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/gloves/pct_4 | both | 80 | 80 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/gloves/pct_ge5 | both | 5 | 5 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/boots/worn_pct | both | 99 | 99 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/boots/n | both | 379 | 379 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/boots/mean | both | 3.7 | 3.7 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/boots/pct_le2 | both | 7 | 7 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/boots/pct_3 | both | 11 | 11 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/boots/pct_4 | both | 81 | 81 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/boots/pct_ge5 | both | 1 | 1 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shield/worn_pct | both | 32 | 32 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shield/n | both | 123 | 123 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shield/mean | both | 3.65 | 3.65 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shield/pct_le2 | both | 10 | 10 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shield/pct_3 | both | 15 | 15 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shield/pct_4 | both | 69 | 69 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/shield/pct_ge5 | both | 7 | 7 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/pieces_mean | both | 3.92 | 3.92 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/pieces_ge4_pct | both | 85 | 85 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/proofed_pct | both | 59 | 59 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/greased_pct | both | 21 | 21 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/total_median | both | 24 | 24 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/weapon_n | both | 337 | 337 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/weapon_mean | both | 6.23 | 6.23 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/weapon_pct/le2 | both | 3 | 3 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/weapon_pct/3-4 | both | 2 | 2 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/weapon_pct/5-6 | both | 52 | 52 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/asc/weapon_pct/ge7 | both | 43 | 43 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/games | both | 571 | 571 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/body/worn_pct | both | 82 | 82 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/body/n | both | 466 | 466 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/body/mean | both | 2.54 | 2.54 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/body/pct_le2 | both | 44 | 44 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/body/pct_3 | both | 15 | 15 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/body/pct_4 | both | 39 | 39 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/body/pct_ge5 | both | 2 | 2 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/cloak/worn_pct | both | 88 | 88 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/cloak/n | both | 502 | 502 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/cloak/mean | both | 2.17 | 2.17 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/cloak/pct_le2 | both | 50 | 50 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/cloak/pct_3 | both | 16 | 16 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/cloak/pct_4 | both | 34 | 34 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/cloak/pct_ge5 | both | 1 | 1 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shirt/worn_pct | both | 43 | 43 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shirt/n | both | 244 | 244 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shirt/mean | both | 3.69 | 3.69 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shirt/pct_le2 | both | 14 | 14 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shirt/pct_3 | both | 10 | 10 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shirt/pct_4 | both | 52 | 52 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shirt/pct_ge5 | both | 25 | 25 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/helm/worn_pct | both | 85 | 85 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/helm/n | both | 488 | 488 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/helm/mean | both | 2.52 | 2.52 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/helm/pct_le2 | both | 47 | 47 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/helm/pct_3 | both | 12 | 12 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/helm/pct_4 | both | 27 | 27 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/helm/pct_ge5 | both | 14 | 14 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/gloves/worn_pct | both | 87 | 87 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/gloves/n | both | 499 | 499 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/gloves/mean | both | 2.3 | 2.3 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/gloves/pct_le2 | both | 49 | 49 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/gloves/pct_3 | both | 15 | 15 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/gloves/pct_4 | both | 34 | 34 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/gloves/pct_ge5 | both | 2 | 2 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/boots/worn_pct | both | 85 | 85 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/boots/n | both | 486 | 486 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/boots/mean | both | 1.99 | 1.99 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/boots/pct_le2 | both | 55 | 55 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/boots/pct_3 | both | 13 | 13 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/boots/pct_4 | both | 31 | 31 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/boots/pct_ge5 | both | 1 | 1 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shield/worn_pct | both | 38 | 38 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shield/n | both | 218 | 218 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shield/mean | both | 1.89 | 1.89 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shield/pct_le2 | both | 55 | 55 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shield/pct_3 | both | 22 | 22 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shield/pct_4 | both | 20 | 20 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/shield/pct_ge5 | both | 3 | 3 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/pieces_mean | both | 2.39 | 2.39 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/pieces_ge4_pct | both | 39 | 39 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/proofed_pct | both | 34 | 34 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/greased_pct | both | 12 | 12 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/total_median | both | 13 | 13 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/weapon_n | both | 475 | 475 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/weapon_mean | both | 4.48 | 4.48 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/weapon_pct/le2 | both | 22 | 22 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/weapon_pct/3-4 | both | 18 | 18 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/weapon_pct/5-6 | both | 39 | 39 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near/weapon_pct/ge7 | both | 20 | 20 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near_maxlvl_ge40/games | both | 212 | 212 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near_maxlvl_ge40/pieces_mean | both | 3.32 | 3.32 | +0% |  /  |  |
| 11 | armor end state (dumplogs, re-run): end_state_dumplogs/near_maxlvl_ge40/pieces_ge4_pct | both | 63 | 63 | +0% |  /  |  |
| 03/11 | armorbuy buc: theft_arrangement/ascended/pet_took_it_unprompted | asc | 30 | 57 | +90% |  /  | >10% |
| 03/11 | armorbuy buc: theft_arrangement/ascended/pet_took_it_unprompted / hero_in | asc | 7 | 20 | +186% |  /  | >10% |
| 03/11 | armorbuy buc: theft_arrangement/ascended/other_pet_took_it_unprompted | asc | 24 | 44 | +83% |  /  | >10% |
| 03/11 | armorbuy buc: theft_arrangement/ascended/pet_took_it_unprompted / hero_out | asc | 23 | 37 | +61% |  /  | >10% |
| 03/11 | armorbuy buc: theft_arrangement/ascended/armor_pet_took_it_unprompted | asc | 6 | 13 | +117% |  /  | >10% |
| 03/11 | armorbuy buc: theft_arrangement/ascended/no_pick_event | asc | 1 | 12 | +1100% |  /  | >10% |
| 03/11 | armorbuy buc: theft_arrangement/near/pet_took_it_unprompted | near | 41 | 70 | +71% |  /  | >10% |
| 03/11 | armorbuy buc: theft_arrangement/near/pet_took_it_unprompted / hero_out | near | 25 | 44 | +76% |  /  | >10% |
| 03/11 | armorbuy buc: theft_arrangement/near/armor_pet_took_it_unprompted | near | 9 | 14 | +56% |  /  | >10% |
| 03/11 | armorbuy buc: theft_arrangement/near/pet_took_it_unprompted / hero_in | near | 16 | 26 | +62% |  /  | >10% |
| 03/11 | armorbuy buc: theft_arrangement/near/other_pet_took_it_unprompted | near | 32 | 56 | +75% |  /  | >10% |
| 03/11 | armorbuy buc: visits_per_shop_level/theft/n | both | 95 | 190 | +100% |  /  | >10% |
| 03/11 | armorbuy buc: visits_per_shop_level/theft/games | both | 43 | 74 | +72% |  /  | >10% |
| 03/11 | armorbuy buc: visits_per_shop_level/theft/median | both | 3 | 4 | +33% |  /  | >10% |
| 03/11 | armorbuy buc: visits_per_shop_level/theft/share_ge3 | both | 0.726 | 0.737 | +2% |  /  |  |
| 03/11 | armorbuy buc: visits_per_shop_level/theft/share_ge5 | both | 0.347 | 0.474 | +37% |  /  | >10% |
| 03/11 | armorbuy buc: visits_per_shop_level/no_theft/n | both | 169 | 295 | +75% |  /  | >10% |
| 03/11 | armorbuy buc: visits_per_shop_level/no_theft/games | both | 101 | 150 | +49% |  /  | >10% |
| 03/11 | armorbuy buc: visits_per_shop_level/no_theft/median | both | 2 | 3 | +50% |  /  | >10% |
| 03/11 | armorbuy buc: visits_per_shop_level/no_theft/share_ge3 | both | 0.485 | 0.58 | +20% |  /  | >10% |
| 03/11 | armorbuy buc: visits_per_shop_level/no_theft/share_ge5 | both | 0.296 | 0.346 | +17% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | acquisition not recorded/n | asc | 960 | 1075 | +12% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | no recorded test/uncursed | asc | 142 | 174 | +23% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | no recorded test/n | asc | 395 | 506 | +28% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | no recorded test/kept | asc | 236 | 271 | +15% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | no recorded test/unknown | asc | 154 | 192 | +25% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | no recorded test/cursed | asc | 11 | 11 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | no recorded test/tryon | asc | 129 | 184 | +43% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | no recorded test/blessed | asc | 88 | 129 | +47% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | no recorded test/unclear | asc | 30 | 51 | +70% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked/unknown | asc | 29 | 44 | +52% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked/n | asc | 37 | 53 | +43% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked/kept | asc | 24 | 33 | +38% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked/uncursed | asc | 6 | 6 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked/tryon | asc | 8 | 15 | +88% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked/unclear | asc | 5 | 5 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked/blessed | asc | 2 | 3 | +50% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar/uncursed | asc | 78 | 184 | +136% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar/n | asc | 117 | 254 | +117% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar/tryon | asc | 22 | 59 | +168% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar/blessed | asc | 37 | 67 | +81% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar/kept | asc | 85 | 155 | +82% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar/cursed | asc | 1 | 2 | +100% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar/unclear | asc | 10 | 40 | +300% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar/unknown | asc | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_picked/uncursed | asc | 5 | 18 | +260% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_picked/n | asc | 11 | 24 | +118% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_picked/kept | asc | 9 | 12 | +33% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_picked/blessed | asc | 6 | 6 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_picked/tryon | asc | 1 | 6 | +500% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_picked/unclear | asc | 1 | 6 | +500% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | acquisition not recorded/n | near | 950 | 952 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/near | no recorded test/uncursed | near | 113 | 127 | +12% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | no recorded test/n | near | 382 | 509 | +33% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | no recorded test/tryon | near | 76 | 103 | +36% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | no recorded test/unknown | near | 204 | 310 | +52% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | no recorded test/kept | near | 266 | 353 | +33% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | no recorded test/blessed | near | 53 | 56 | +6% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/near | no recorded test/unclear | near | 40 | 53 | +32% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | no recorded test/cursed | near | 12 | 16 | +33% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar/uncursed | near | 135 | 207 | +53% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar/n | near | 174 | 265 | +52% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar/tryon | near | 36 | 47 | +31% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar/blessed | near | 35 | 48 | +37% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar/kept | near | 131 | 200 | +53% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar/unclear | near | 7 | 18 | +157% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar/unknown | near | 1 | 3 | +200% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar/cursed | near | 3 | 7 | +133% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | shop_try_on/unknown | near | 26 | 63 | +142% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | shop_try_on/n | near | 28 | 85 | +204% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | shop_try_on/tryon | near | 8 | 33 | +312% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | shop_try_on/kept | near | 19 | 48 | +153% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | shop_try_on/uncursed | near | 1 | 7 | +600% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | shop_try_on/cursed | near | 1 | 6 | +500% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | shop_try_on/unclear | near | 1 | 4 | +300% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked+pet_reluctant_near/uncursed | near | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked+pet_reluctant_near/n | near | 9 | 14 | +56% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked+pet_reluctant_near/kept | near | 7 | 11 | +57% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked+pet_reluctant_near/unknown | near | 8 | 13 | +62% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked+pet_reluctant_near/tryon | near | 2 | 3 | +50% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar+pet_picked/uncursed | near | 6 | 12 | +100% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar+pet_picked/n | near | 7 | 15 | +114% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar+pet_picked/unclear | near | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/near | altar+pet_picked/kept | near | 4 | 9 | +125% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar+pet_picked/tryon | near | 2 | 5 | +150% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar+pet_picked/blessed | near | 1 | 3 | +200% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | shop_try_on/uncursed | asc | 3 | 5 | +67% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | shop_try_on/n | asc | 19 | 22 | +16% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | shop_try_on/tryon | asc | 7 | 9 | +29% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | shop_try_on/kept | asc | 9 | 10 | +11% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | shop_try_on/blessed | asc | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | shop_try_on/unknown | asc | 15 | 16 | +7% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | shop_try_on/unclear | asc | 3 | 3 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked/unknown | near | 44 | 76 | +73% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked/n | near | 48 | 84 | +75% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked/kept | near | 39 | 67 | +72% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked/cursed | near | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked/unclear | near | 3 | 4 | +33% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked/tryon | near | 6 | 13 | +117% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked/uncursed | near | 3 | 6 | +100% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar+shop_try_on/uncursed | near | 2 | 1 | -50% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar+shop_try_on/n | near | 2 | 1 | -50% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | altar+shop_try_on/kept | near | 2 | 1 | -50% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked+shop_try_on/unknown | near | 4 | 11 | +175% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked+shop_try_on/n | near | 4 | 11 | +175% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked+shop_try_on/unclear | near | 1 | 2 | +100% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_picked+shop_try_on/kept | near | 3 | 5 | +67% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_reluctant_near/uncursed | near | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/near | pet_reluctant_near/n | near | 2 | 7 | +250% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_reluctant_near/tryon | near | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/near | pet_reluctant_near/unknown | near | 1 | 6 | +500% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_reluctant_near/kept | near | 1 | 6 | +500% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_reluctant_near+shop_try_on/unknown | near | 1 | 2 | +100% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_reluctant_near+shop_try_on/n | near | 1 | 2 | +100% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/near | pet_reluctant_near+shop_try_on/kept | near | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near/uncursed | asc | 2 | 1 | -50% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near/n | asc | 9 | 10 | +11% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near/tryon | asc | 2 | 1 | -50% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near/unknown | asc | 6 | 7 | +17% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near/kept | asc | 3 | 7 | +133% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near/unclear | asc | 4 | 2 | -50% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked+pet_reluctant_near/unknown | asc | 1 | 4 | +300% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked+pet_reluctant_near/n | asc | 1 | 4 | +300% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked+pet_reluctant_near/kept | asc | 1 | 4 | +300% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked+shop_try_on/unknown | asc | 2 | 5 | +150% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked+shop_try_on/n | asc | 2 | 5 | +150% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked+shop_try_on/tryon | asc | 1 | 3 | +200% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked+shop_try_on/kept | asc | 1 | 2 | +100% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked+pet_reluctant_near+shop_try_on/unknown | asc | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked+pet_reluctant_near+shop_try_on/n | asc | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_picked+pet_reluctant_near+shop_try_on/tryon | asc | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near+shop_try_on/unknown | asc | 3 | 5 | +67% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near+shop_try_on/n | asc | 3 | 5 | +67% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near+shop_try_on/kept | asc | 1 | 3 | +200% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near+shop_try_on/tryon | asc | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | pet_reluctant_near+shop_try_on/unclear | asc | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_reluctant_near/n | asc | 3 | 7 | +133% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_reluctant_near/tryon | asc | 1 | 2 | +100% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_reluctant_near/uncursed | asc | 1 | 6 | +500% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_reluctant_near/unclear | asc | 1 | 2 | +100% |  /  | >10% |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_reluctant_near/cursed | asc | 1 | 1 | +0% |  /  |  |
| 03/11 | armorbuy buc: buc_by_test/ascended | altar+pet_reluctant_near/kept | asc | 1 | 3 | +200% |  /  | >10% |
| 03/11 | armorbuy buc: stuck/ascended/games_with_cursed_stuck_message | asc | 24 | 34 | +42% |  /  | >10% |
| 03/11 | armorbuy buc: stuck/ascended/games_with_wear_message | asc | 218 | 210 | -4% |  /  |  |
| 03/11 | armorbuy buc: stuck/ascended/stuck_events | asc | 36 | 55 | +53% |  /  | >10% |
| 03/11 | armorbuy buc: stuck/near/games_with_cursed_stuck_message | near | 42 | 45 | +7% |  /  |  |
| 03/11 | armorbuy buc: stuck/near/games_with_wear_message | near | 305 | 318 | +4% |  /  |  |
| 03/11 | armorbuy buc: stuck/near/stuck_events | near | 69 | 83 | +20% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/hero_dropped_own_item | asc | 81 | 134 | +65% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/hero_in | asc | 328 | 957 | +192% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/hero_dropped_own_item/hero_in | asc | 47 | 85 | +81% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/hero_dropped_own_item | asc | 73 | 124 | +70% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/hero_in | asc | 250 | 722 | +189% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/hero_dropped_own_item/hero_in | asc | 46 | 79 | +72% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/no_hero_drop | asc | 436 | 1040 | +139% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/no_hero_drop/hero_in | asc | 267 | 757 | +184% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/no_hero_drop | asc | 318 | 766 | +141% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/no_hero_drop/hero_in | asc | 195 | 547 | +181% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/hero_out | asc | 222 | 446 | +101% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/no_hero_drop/hero_out | asc | 169 | 283 | +67% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/hero_out | asc | 166 | 362 | +118% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/no_hero_drop/hero_out | asc | 123 | 219 | +78% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/no_hero_drop | asc | 118 | 274 | +132% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/hero_in | asc | 78 | 235 | +201% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/no_hero_drop/hero_in | asc | 72 | 210 | +192% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/hero_out | asc | 56 | 84 | +50% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/no_hero_drop/hero_out | asc | 46 | 64 | +39% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/hero_dropped_own_item | asc | 8 | 10 | +25% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/hero_dropped_own_item/hero_in | asc | 1 | 6 | +500% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/hero_dropped_shop_item | asc | 33 | 229 | +594% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/hero_dropped_shop_item/hero_in | asc | 14 | 115 | +721% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/hero_dropped_shop_item | asc | 8 | 35 | +338% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/hero_dropped_shop_item/hero_in | asc | 5 | 19 | +280% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/hero_dropped_own_item/hero_out | asc | 34 | 49 | +44% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/hero_dropped_own_item/hero_out | asc | 7 | 4 | -43% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/hero_dropped_own_item/hero_out | asc | 27 | 45 | +67% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/hero_dropped_shop_item | asc | 25 | 194 | +676% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/hero_dropped_shop_item/hero_in | asc | 9 | 96 | +967% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/all/hero_dropped_shop_item/hero_out | asc | 19 | 114 | +500% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/nonarmor/hero_dropped_shop_item/hero_out | asc | 16 | 98 | +512% |  /  | >10% |
| 03/11 | armorbuy pet: A/ascended/armor/hero_dropped_shop_item/hero_out | asc | 3 | 16 | +433% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/hero_dropped_own_item | near | 134 | 370 | +176% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/hero_in | near | 460 | 1841 | +300% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/hero_dropped_own_item/hero_in | near | 64 | 225 | +252% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/hero_dropped_own_item | near | 115 | 290 | +152% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/hero_in | near | 394 | 1478 | +275% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/hero_dropped_own_item/hero_in | near | 55 | 165 | +200% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/no_hero_drop | near | 818 | 2352 | +188% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/no_hero_drop/hero_in | near | 385 | 1508 | +292% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/no_hero_drop | near | 710 | 2006 | +183% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/no_hero_drop/hero_in | near | 330 | 1251 | +279% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/hero_out | near | 530 | 1085 | +105% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/no_hero_drop/hero_out | near | 433 | 844 | +95% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/hero_out | near | 466 | 967 | +108% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/no_hero_drop/hero_out | near | 380 | 755 | +99% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/no_hero_drop | near | 108 | 346 | +220% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/hero_in | near | 66 | 363 | +450% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/no_hero_drop/hero_in | near | 55 | 257 | +367% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/hero_out | near | 64 | 118 | +84% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/no_hero_drop/hero_out | near | 53 | 89 | +68% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/hero_dropped_own_item/hero_out | near | 70 | 145 | +107% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/hero_dropped_own_item | near | 19 | 80 | +321% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/hero_dropped_own_item/hero_out | near | 10 | 20 | +100% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/hero_dropped_own_item/hero_out | near | 60 | 125 | +108% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/hero_dropped_shop_item | near | 38 | 204 | +437% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/hero_dropped_shop_item/hero_out | near | 27 | 96 | +256% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/hero_dropped_shop_item | near | 35 | 149 | +326% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/hero_dropped_shop_item/hero_out | near | 26 | 87 | +235% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/hero_dropped_shop_item | near | 3 | 55 | +1733% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/hero_dropped_shop_item/hero_out | near | 1 | 9 | +800% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/hero_dropped_own_item/hero_in | near | 9 | 60 | +567% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/all/hero_dropped_shop_item/hero_in | near | 11 | 108 | +882% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/armor/hero_dropped_shop_item/hero_in | near | 2 | 46 | +2200% |  /  | >10% |
| 03/11 | armorbuy pet: A/near/nonarmor/hero_dropped_shop_item/hero_in | near | 9 | 62 | +589% |  /  | >10% |
| 03/11 | armorbuy pet: B/theft/n | both | 234 | 432 | +85% |  /  | >10% |
| 03/11 | armorbuy pet: B/theft/median_visits_per_shop | both | 3 | 4 | +33% |  /  | >10% |
| 03/11 | armorbuy pet: B/theft/share_ge3 | both | 0.603 | 0.655 | +9% |  /  |  |
| 03/11 | armorbuy pet: B/theft/share_ge5 | both | 0.342 | 0.407 | +19% |  /  | >10% |
| 03/11 | armorbuy pet: B/nothing/n | both | 30 | 53 | +77% |  /  | >10% |
| 03/11 | armorbuy pet: B/nothing/median_visits_per_shop | both | 2 | 3 | +50% |  /  | >10% |
| 03/11 | armorbuy pet: B/nothing/share_ge3 | both | 0.333 | 0.528 | +58% |  /  | >10% |
| 03/11 | armorbuy pet: B/nothing/share_ge5 | both | 0.1 | 0.302 | +202% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/armor_drop | asc | 1135 | 2178 | +92% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/armor_drop_adj | asc | 53 | 280 | +428% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/armor_drop_near3 | asc | 53 | 280 | +428% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/altar_uncursed | asc | 676 | 840 | +24% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/altar_amber | asc | 103 | 128 | +24% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/altar_black | asc | 159 | 220 | +38% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/petpick_armor | asc | 203 | 588 | +190% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/petpick_armor_after_hero_drop | asc | 25 | 88 | +252% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/petpick_armor_then_hero_picked | asc | 21 | 93 | +343% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/reluct_any | asc | 101 | 322 | +219% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/reluct_armor | asc | 22 | 70 | +218% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/reluct_armor_then_picked | asc | 3 | 9 | +200% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/reluct_armor_then_worn | asc | 0 | 2 |  |  /  | changed |
| 03/11 | armorbuy pet: E/ascended/shop/armor_drop | asc | 129 | 591 | +358% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/armor_drop_adj | asc | 18 | 96 | +433% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/armor_drop_near3 | asc | 18 | 96 | +433% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/reluct_any | asc | 30 | 117 | +290% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/dungeon/armor_drop_near3_then_pet_interacts | asc | 10 | 43 | +330% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/altar_uncursed | asc | 13 | 138 | +962% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/petpick_armor | asc | 39 | 229 | +487% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/petpick_armor_after_hero_drop | asc | 9 | 40 | +344% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/petpick_armor_then_hero_picked | asc | 34 | 94 | +176% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/altar_black | asc | 3 | 39 | +1200% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/reluct_armor | asc | 6 | 51 | +750% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/reluct_armor_then_picked | asc | 1 | 10 | +900% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/reluct_armor_then_worn | asc | 0 | 0 |  |  /  |  |
| 03/11 | armorbuy pet: E/ascended/shop/altar_amber | asc | 1 | 39 | +3800% |  /  | >10% |
| 03/11 | armorbuy pet: E/ascended/shop/armor_drop_near3_then_pet_interacts | asc | 2 | 34 | +1600% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/altar_uncursed | near | 455 | 809 | +78% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/armor_drop | near | 949 | 1805 | +90% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/armor_drop_adj | near | 121 | 399 | +230% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/armor_drop_near3 | near | 121 | 399 | +230% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/altar_black | near | 126 | 186 | +48% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/altar_amber | near | 59 | 122 | +107% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/reluct_any | near | 251 | 553 | +120% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/reluct_armor | near | 73 | 182 | +149% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/reluct_armor_then_picked | near | 10 | 13 | +30% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/reluct_armor_then_worn | near | 0 | 0 |  |  /  |  |
| 03/11 | armorbuy pet: E/near/dungeon/armor_drop_near3_then_pet_interacts | near | 20 | 94 | +370% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/petpick_armor | near | 145 | 347 | +139% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/petpick_armor_after_hero_drop | near | 24 | 54 | +125% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/dungeon/petpick_armor_then_hero_picked | near | 28 | 79 | +182% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/petpick_armor | near | 50 | 119 | +138% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/petpick_armor_after_hero_drop | near | 3 | 21 | +600% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/petpick_armor_then_hero_picked | near | 32 | 60 | +88% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/armor_drop | near | 229 | 859 | +275% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/armor_drop_adj | near | 45 | 235 | +422% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/armor_drop_near3 | near | 45 | 235 | +422% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/altar_uncursed | near | 74 | 143 | +93% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/altar_black | near | 11 | 28 | +155% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/reluct_any | near | 43 | 116 | +170% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/reluct_armor | near | 10 | 32 | +220% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/reluct_armor_then_picked | near | 0 | 8 |  |  /  | changed |
| 03/11 | armorbuy pet: E/near/shop/reluct_armor_then_worn | near | 0 | 0 |  |  /  |  |
| 03/11 | armorbuy pet: E/near/shop/altar_amber | near | 6 | 27 | +350% |  /  | >10% |
| 03/11 | armorbuy pet: E/near/shop/armor_drop_near3_then_pet_interacts | near | 4 | 52 | +1200% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/ascended/messages | asc | 1212652 | 1653031 | +36% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/ascended/pet_adj | asc | 21708 | 98768 | +355% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/ascended/pet_near3 | asc | 21708 | 98768 | +355% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/ascended/drops_any | asc | 9520 | 16823 | +77% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/ascended/drops_adj | asc | 250 | 1191 | +376% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/ascended/drops_near3 | asc | 250 | 1191 | +376% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/ascended/games | asc | 71 | 56 | -21% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/near/messages | near | 790438 | 1237554 | +57% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/near/pet_adj | near | 58905 | 146472 | +149% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/near/pet_near3 | near | 58905 | 146472 | +149% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/near/drops_any | near | 8235 | 14236 | +73% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/near/drops_adj | near | 853 | 2835 | +232% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/near/drops_near3 | near | 853 | 2835 | +232% |  /  | >10% |
| 03/11 | armorbuy pet: E_base/near/games | near | 125 | 112 | -10% |  /  | >10% |
| 03/11 | armorbuy pet: E_games/ascended/games_with_reluct | asc | 23 | 35 | +52% |  /  | >10% |
| 03/11 | armorbuy pet: E_games/ascended/games_with_armor_drop | asc | 51 | 46 | -10% |  /  |  |
| 03/11 | armorbuy pet: E_games/ascended/games_with_armor_petpick | asc | 24 | 22 | -8% |  /  |  |
| 03/11 | armorbuy pet: E_games/ascended/games_with_altar_test | asc | 44 | 40 | -9% |  /  |  |
| 03/11 | armorbuy pet: E_games/near/games_with_reluct | near | 43 | 57 | +33% |  /  | >10% |
| 03/11 | armorbuy pet: E_games/near/games_with_armor_drop | near | 89 | 87 | -2% |  /  |  |
| 03/11 | armorbuy pet: E_games/near/games_with_armor_petpick | near | 36 | 32 | -11% |  /  | >10% |
| 03/11 | armorbuy pet: E_games/near/games_with_altar_test | near | 63 | 63 | +0% |  /  |  |

## Chapter sentences to revise

Chapter file, quoted sentence or fragment, and what the rawN rerun says.  Lines marked "no change" are listed because the number was checked.

- `03-shops.md`: "Cohort: 334 ascender and 460 near-ascender recorded games" -> now 277 ascender and 431 near-ascender games (708 with a native-size tty or curses piece); 86 games with only 80x24 legacy pieces are out.
- `03-shops.md`: "The median purchase costs 67 zorkmids, the median sale pays 23." -> ascenders: purchase 67 (unchanged), sale 25; near-ascender purchase median falls 60 to 50.
- `03-shops.md`: "Potions, tools and scrolls are each about a fifth of what players buy, then food and armor." -> ascender purchases: potion 21%, tool 18%, scroll 18%, armor 15%, food 11%. Armor now ranks ahead of food (armor share 9% before, +64%).
- `03-shops.md`: "which are a tenth of the sales and well over half of the sale gold" -> ascender gems: 12% of sales and 66% of sale gold (was 11% and 61%).
- `03-shops.md`: "Honest sales are about 3% of the new gold a strong player picks up, and 4% of what ends up with a temple priest." -> now 4.9% (90% 2.2 to 8.7) of new gold and 6.4% (2.7 to 9.0) of protection money for ascenders.
- `03-shops.md`: "of 2,301 armor pieces worn at the end, 8 were bought and 2 were pet thefts, against 185 wished for" -> armorbuy-routes on rawN: 23 bought, 3 pet-stolen, 185 wished (ascender pieces); the 8 and 2 are now 23 and 3.
- `03-shops.md`: "Strong players bought about fifty armor pieces in all, at median Dlvl 4 and a median price of 67." -> 183 armor purchases in 51 ascender games (was 53 in 34); 22 kept (was 14). Most of the rise is bag buy-back and shop-trading games (Lemni, Katti, Prowler), not typical play: say "about two hundred, a third of them from three players" or keep the old figure with the loops out.
- `03-shops.md`: "One player pulled it off nine times in one game." -> the maximum is now 10 thefts in one game (LJY0408).
- `03-shops.md`: "About one game in four where the pet goes into a shop ends with it carrying something out." -> ascenders 28% (27 of 95 games), unchanged; near-ascenders 36% (was 30%).
- `03-shops.md`: "Any one visit pays off only 4 to 8% of the time" -> per visit with the pet inside, ascenders: 6.6% on Dlvl 1-4 and 2.4% on 5-9 (was 7.6% and 4.5%): say "2 to 7%".
- `03-shops.md`: "Players who do this run 5 to 13 rounds early in the game, around Dlvl 2 to 7, and mint 17,000 to 50,000 credit." -> strong games (8 or more rounds): 10 games, 6 accounts (was 5, 3); 8 to 25 rounds (Lemni 25), Dlvl 2 to 7, 6,000 to 77,000 credit minted.
- `03-shops.md`: "In one game the credit read 8,613 after a drop, when the earlier credit was 4,372 and the bag held 4,241 gold." -> reproduced on the native-size replay (beginnerplayer|1787381954, T3603: 8,613, earlier 4,372, bag 4,241); no change.
- `03-shops.md`: "It is rare among winners" -> strict clone games are 27 (11 before), 7 of them ascenders (3 before), 4 accounts (2 before); still rare, but the old "two accounts among ascenders" is now four.
- `04-fountains.md`: "Strong players use about one fountain in eight" -> fountain cells interacted with: ascenders 14.2% (12.1% before), still about one in seven or eight; quaffed 0.7% (about one in 140; the chapter says about once in 170).
- `04-fountains.md`: "levels on Dlvl 1 to 9 get used a fifth to a quarter of the time, deep ones about a tenth" -> ascenders: Dlvl 1-4 25.6%, 5-9 23.7%, 10-14 23.1% (was 15.6%), 15-19 10.6%, 20+ 10.0%. The "about a tenth" starts at Dlvl 15, not Dlvl 10.
- `04-fountains.md`: "Seven in ten dip prompts are potions." -> ascender dip prompts: 597 (was 383), 74.5% potions (70.8%), 6.2% long swords (9.4%), 11.6% scrolls (8.9%); diluted potions 42% (43%).
- `04-fountains.md`: "Over two in five of the potion dips are potions already diluted" -> ascenders 42%, near-ascenders 42%: unchanged.
- `04-fountains.md`: "ascender and near-ascender Excalibur counts and median XL (data note)" -> ascenders 12 of 277 games (was 10 of 334), blessed 9, median XL 11; near-ascenders 16 of 431 (was 15 of 460), blessed 10, median XL 9. The "seven who got it" TODO is now nine.
- `04-fountains.md`: "Sinks look the same and are almost never used." -> sink cells interacted: ascenders 4.7% (was 3.4%), 9 of 70 games (12.9%); near-ascenders 7.5% (6.3%), 12 of 103 games.
- `05-vaults.md`: "Strong players' vault visits run around 3,700 to 4,600 gold each." -> vault gold per visit: ascenders 206,866 / 60 = 3,448 (was 183,619 / 49 = 3,747); near-ascenders 502,784 / 105 = 4,789 (was 4,610): say "3,400 to 4,800".
- `05-vaults.md`: "vault 16% ascenders, 24% near (protection shares)" -> vault share of protection money, all purchases: ascenders 9% (was 15%), near-ascenders 13% (was 23%); games recorded from turn 1: ascenders 14%, near 8% (was 16% and 13%). The near-ascender vault share of protection roughly halves, still above sales (4% and 6%).
- `05-vaults.md`: "vault share of all new gold (9.5% ascenders, 19% near)" -> ascenders 7.6% (4.3 to 12.5), near-ascenders 18.6% (13.5 to 25.5).
- `05-vaults.md`: "about 20.6% of decidable ascender vault levels pursued, 14.7% heist only" -> now 26.4% (21 to 34) of 284 decidable levels pursued, heist only 12.0%; near-ascenders 33.1% (was 27.6%). The ascender-versus-near order is unchanged (asc below near).
- `05-vaults.md`: "130 of 142 heist levels with a sound heard (92%)" -> heist levels in the data: 164 (was 142), 148 with a sound heard (90%).
- `11-armor-and-enchantment.md`: "screen snapshots of 272 ascender and 382 near-ascender recordings" -> now 261 ascender and 408 near-ascender games with snapshots, median 64 snapshots per game (was 30).
- `11-armor-and-enchantment.md`: "enchant armor reads: 116 in 31 games (ascenders)" -> 721 reads in 78 games (median 5.5 per reading game; was 2); near-ascenders 403 in 91 games. Prowler alone has 195 and antsy 97 of the ascender reads: more than half the reads come from four accounts.
- `11-armor-and-enchantment.md`: "confused reads: 54 in 22 games (ascenders) against 11 in 9" -> ascenders 132 in 36 games; near-ascenders 73 in 17 games (was 11 in 9): the ascender-versus-near gap shrinks from 5x to 1.8x in count and to 2.1x in games.
- `11-armor-and-enchantment.md`: "53 bought pieces in 34 ascender games, 14 kept; 169 pieces sold" -> 183 bought in 51 games, 22 kept; 268 sold (near-ascenders 426 bought, 61 kept, 551 sold).
- `11-armor-and-enchantment.md`: ""steps reluctantly onto" armor: 28 episodes, 0 worn afterward" -> dungeon armor episodes 70 (22 before); 2 worn afterward in the ascender data; shop episodes 51. The statement "none of those pieces was worn afterward" is no longer true: 2 were.
- `11-armor-and-enchantment.md`: "no recorded test 11/395 (ascender), 12/382 (near); altar 1/117, 3/174; pet-picked 0/48, 1/57" -> cursed among worn pieces with a recorded pickup: no recorded test 11/506 (ascender), 16/509 (near); altar 2/254, 7/265; pet-picked 0/53, 1/84. "About 3% ... against about 1%" becomes 2% against 1% (ascenders) and 3% against 3% (near): the altar advantage is not visible among near-ascenders now.
- `13-camps.md`: "There are 62 for ascenders (21 accounts) and 55 for near-ascenders (26 accounts)" -> 81 for ascenders (24 accounts) and 59 for near-ascenders (27 accounts); labelled 100% (ascender) and 98% (near).
- `13-camps.md`: "The first is the ascenders' (34% against 25%), the second the near-ascenders' (51% against 29%)" -> Sokoban work: ascenders 51% (41 of 81), near-ascenders 24% (14 of 59); altar work: ascenders 31% (25), near-ascenders 53% (31). 15 of the 41 ascender Sokoban camps are Prowler's; without Prowler 26 of 52 (50%).
- `13-camps.md`: "Sokoban and the Mines are 32% each of the ascender camps." -> Sokoban 49% (40 of 81), Mines 36% (29), early main dungeon 10%, Dlvl 10 to 25 2%, Castle/Valley 1, Gehennom 1.
- `13-camps.md`: "Five ascender camps are at the Castle or in the Valley and three in Gehennom, against one near-ascender camp." -> now one at the Castle/Valley and one in Gehennom for ascenders; one near-ascender camp at the Castle/Valley. The deep-camp sentence should go.
- `13-camps.md`: "One near-ascender account supplies 16 of the 117 camps and four of the six longest, and one ascender account supplies about 12 of the 62." -> the busiest account is now an ascender: Prowler 29 of 140 camps (29 of the 81 ascender camps); choedev 16 near-ascender camps; the six longest camps are still Mines camps (choedev x4, rschaff, pugman).
- `13-camps.md`: "Ascenders use Elbereth clusters half as often per turn as near-ascenders (ratio 0.5, interval 0.3 to 0.9)." -> ratio 0.65, interval 0.27 to 1.23: the interval now contains 1, so the claim "half as often" is no longer firm; 58 of 231 ascender games against 85 of 323 have an episode.
- `13-camps.md`: "Runs of five or more in a short span are about equally common in both groups (42 of 214 ascender games, 55 of 308)." -> 52 of 231 ascender games, 63 of 323 near-ascender games; ratio 0.78 (0.34 to 2.09): still about equal.
- `13-camps.md`: "Only 4 of the 62 ascender camps were resting or searching" -> in the new run no ascender camp is labelled quiet or searching (0 of 81; Elbereth rest 2): the sentence should say 2 of 81 were resting.

## Not computed (missing input)

- 03 thefts in Dlvl 10-14 (asc)
- 03 thefts in Dlvl 10-14 (near)
