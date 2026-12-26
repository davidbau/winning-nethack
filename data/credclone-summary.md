# Pet credit cloning: corrected detector and prevalence

Status: first corrected pass. Nothing here is committed. Numbers are from replays of the pieces with credit lines (162 games, of which 39 have a parsed credit-add round) plus the 125 other shop-visit pieces with a container drop.

## What was wrong with the first analysis

1. It never parsed credit messages. The old "credit" family only looked for the hero dropping coins and for a pet picking up gold pieces. Neither happens in this trick: the gold is inside a bag.
2. It saw the pet carrying the hero's bag (`pet_carried_container`, 26 rows) and filed it as "none was shop stock", i.e. harmless. It was never linked to credit.
3. Container theft needed an identical item name. The name changes every round ("containing 30 items" becomes 31), so the same bag never matched.
4. The screen reader kept only row 0 and cut at 100 characters. Long messages wrap onto row 1, so "You have established 4241 zorkmids credit" was lost in 86 of 137 container drops in one game. The new reader joins rows 0 and 1, and the credit patterns ignore whitespace because a message wrapped at column 80 is cut mid-word.

## The detector (tools/credclone_detect.py)

A round starts when a dropped container or a put-gold produces a credit message ("N zorkmids added to your credit", or "You have established N zorkmids credit"). The round is a CLONE when there is no matching "Your credit is reduced by N", a pet picked up or dropped a container, and the container left the shop (pet drop outside, hero pick-up outside, or a "Welcome again" afterwards). Other outcomes: PET_INSIDE (credit reduced, so honest), NO_PET (credit reduced, no pet), CLONE_UNRESOLVED, CLONE_INFERRED (no pet message because the account is !verbose, but the hero re-entered), OPEN.

Credit that follows a sale ("sold the contents of your sack", shopkeeper has no cash) also prints "added to your credit". Those rounds have no bag-gold source and are NOT counted as clones in the strict figures below. They were 77 of 145 loose rounds, mostly efot, Lemni, choedev.

## Recall on the three loopwatch tapes (ground truth: the frame logs)

- Pet container pick/drop messages: 75 of 84 tape events fall inside a CLONE round; 2 are missed by the replay; 7 land in NO_PET rounds (pet events during a different round's window).
- Clone rounds defined by the credit base (total minus amount) rising by half the amount: 24 of 32 found as CLONE (bp1 9 of 12, bp2 9 of 13, bob 6 of 7). The misses are rounds where the amount was cut off or two rounds share a turn.
- Precision is only partly checked. The detector's CLONE count on the tapes is 26, 8 of them confirmed by a base rise visible in the replay itself. The base rise needs consecutive credit messages in the replay, which is often missing, so I treat the other 18 as likely, not proven.

## Prevalence (strict: credit from a dropped bag or put-gold, pet container event)

11 games, 9 accounts, out of 794 ascender/near-ascender games (162 had any credit line in the replayed pieces). 3 ascender games (2 accounts: beginnerplayer twice, iab) and 8 near-ascender games.

| game | kind | clone rounds | credit minted | first Dlvl / XL / turn |
|---|---|---|---|---|
| beginnerplayer 1787381954 | ascender | 13 | 49,819 | 5 / 5 / 3122 |
| bobapplepie 1786281139 | near | 13 | 50,629 | 5 / 6 / 5143 |
| beginnerplayer 1786740578 | ascender | 10 | 33,441 | 2 / 3 / 1907 |
| Terpander 1795878419 | near | 9 | 43,054 | 5 / 2 / 2606 |
| beginnerplayer 1785292177 | near | 8 | 17,569 | 5 / 6 / 3327 |
| Perugi 1796640244 | near | 5 | 4,632 | 4 / 2 / 2371 |
| vikingjs 1784403180 | near | 5 | 500 | 7 / 2 / 5013 |
| iab 1778195215 | ascender | 2 | 10 | 3 / 4 / 2084 |
| Brudee 1791843761 | near | 1 | 1,536 | 4 / 5 / 3572 |
| khawaga 1797159730 | near | 1 | 9,144 | 6 / 1 / 3734 |
| Lemni 1792524112 | near | 1 | 376 | 7 / 3 / 5613 |

Reading: the strong cases are beginnerplayer (three games, all in one account), bobapplepie and Terpander. Perugi, khawaga, Brudee, Lemni, vikingjs and iab have one to five rounds with small or ambiguous amounts (a 500-gold sack repeated by vikingjs with no pet message; Lemni's two rounds share one turn). Treat those as candidates, not confirmed. It happens at Dlvl 2-7, XL 1-6, turns 1,900-5,600, i.e. early to mid game, in general stores and hardware shops. In every strong game the pet was in the shop and the account carried a bag or sack.

So: it is rare as a population trait (9 accounts of the cohort, 3 with several games), but where it appears it is done in bursts of 5-13 rounds and mints 17,000-50,000 credit per game, far more than ordinary early gold. It is an account habit, not something most ascenders do. No clone rounds were followed by a protection purchase within the replayed pieces except the two beginnerplayer games found in the loopwatch (bp1 5,113 and bp2 12,513 spent on protection), and the strict table's protection_after fields are empty for the rest.

## What is not done

- Spot check of 15 detected and 10 rejected episodes against the screens: only the six reviewed above (iab, vikingjs, Brudee, khawaga, Perugi, Lemni) were read, and several look weak.
- Look-alikes (Bag of Holding put-ins, ordinary container sales, unpaid_put) are not separately measured.
- Redo of the shopbag purchase and sale tables, the gold ledger sale and credit rows, and the protection traceback with clone rounds removed.
- Large containers (chest, large box) in Perugi and khawaga: a pet may not be able to carry a chest; the pet message match there needs reading.
- Cash drained per burst is in `credclone-all-games.json` (`drained`); the largest are bobapplepie 17,879 and beginnerplayer 16,732.
