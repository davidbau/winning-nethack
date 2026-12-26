# Where the gold comes from

Gold-over-time ledger for 334 ascension games (124 accounts) and 460 near-ascender games (213 accounts), built from the recording pieces. Carried gold is the status-line `$`, kept only where a value persists over at least three readings and where a message states the amount. Container gold is tracked from put and take-out amounts, contents screens, and the final inventory in the dumplog.

## Coverage

| | Ascenders | Near-ascenders |
|---|---|---|
| Games with any gold readings | 234 of 334 | 347 of 460 |
| Turns with gold observed, share of all game turns | 7.3% | 11.2% |
| Games observed for at least half their turns | 9 | 43 |
| Games observed for at least 90% of their turns | 3 | 19 |

Most of a typical game is unobserved. Every share below is a share of the gold flow that was seen, not of the whole game.

## Where gold comes in

Share of observed gold gained from outside the hero's own pack and containers (moves between pack and container are excluded). Intervals resample whole accounts.

| Source | Ascenders | Near-ascenders |
|---|---|---|
| Floor gold | 71% (58 to 82) | 65% (55 to 74) |
| Monster drops (kill within 3 turns) | 5% (2 to 8) | 7% (4 to 9) |
| Vault | 1% | 5% (2 to 7) |
| Selling: all | 4% (2 to 6) | 4% (2 to 6) |
| Selling: gems only | 1% | 0.3% |
| Selling: bag contents | 2% | 2% |
| Shop credit refunds | 0.1% | 0.5% |
| Cause not found | 19% (8 to 34) | 20% (11 to 30) |

Gold gained per 1,000 observed turns rises with depth: 466 on Dlvl 1 to 4, 1,139 on 5 to 9, 1,841 on 10 to 14, 3,145 on 15 to 19, 4,519 on 20 to 24 (ascenders). Floor gold on Dlvl 10 and deeper, with vault gold and deep monster drops, is 40% of the gold gained (ascenders 30 to 51%, near-ascenders 33 to 48%).

## Where gold goes out

Ascenders, observed outflow outside containers: priest donations 48%, dropped 16%, theft by leprechauns and nymphs 2%, shop purchases 0.5%, cause not found 34%. Near-ascenders: priest 36%, dropped 20%, theft 6%, shop 2%, cause not found 37%. Heroes almost never spend gold in shops. Gold is mostly for the priest.

## Containers

- Moves into containers (2.5M ascenders, 1.8M near-ascenders) roughly match moves out (2.5M and 1.1M). Gold goes in and out of the bag often, so the carried amount at any moment tells little.
- 93 ascender games and 146 near-ascender games show gold put into a container. In 112 and 158 games the hero looks inside; only 19 and 20 games show a gold line on a contents screen, so a running balance can be anchored in few games.
- At the end, the xlog gold field equals carried gold plus container gold in all 179 ascension games where a container held gold. Median final gold: ascenders carry 0 and hold 171 in containers; near-ascenders carry 0 and hold 1,423 (median total 393 and 2,195). 42% of ascenders and 53% of near-ascenders end with at least 1,000 gold in a container.

## Protection purchases

Prices here are what the prompt showed, not a flat 400 per level. In this version the suggested amount is the peak level times a random 150 to 250 (plus 40 per refused donation) per unit; protection is an offer between twice and three times the unit.

| | Ascenders | Near-ascenders |
|---|---|---|
| Confirmed ("rewarded for thy devotion") | 36 | 58 |
| Confirmed or probable (offer in range, message not seen) | 108 in 37 games | 107 in 45 games |
| Offers in range with no gain ("selfless generosity") | 23 | 15 |
| Median offer | 6,133 (5,736 to 7,208) | 3,600 (2,510 to 4,401) |
| Median XL at purchase | 14 | 9 |
| Median turn, Dlvl | 27,831, 12 | 7,561, 7 |
| Offer per XL, median | 441 | 422 |
| Gold carried just before covers the offer | 70% | 92% |
| Container gold known at the time | none in 72% | none in 81% |
| Purchases per game, median (max) | 2 (11) | 2 (9) |
| Turns between purchases, median | 4,731 | 1,074 |

Where the carried gold came from, since the previous large spend: 83% of it for ascenders and 66% for near-ascenders was taken out of a container just before. So the gold paid to the priest is mostly stored gold. Its origin, from the cumulative inflow since the piece began (86 ascender and 76 near-ascender purchases matched): floor gold 80% and 73%, bag sales 4% and 7%, gem sales 3% and 0%, other sales 2% and 2%, monster drops 5% and 6%, vault 2% and 3%, cause not found 4% and 6%. In pieces that start at turn 1 (28 and 46 purchases): floor gold 71% and 58%, bag-content sales 10% and 13%, gem sales 6% and 0%.

## Largest single spends (500 gold or more)

Into containers, median about 2,100 (largest 104,904). Priest donations: ascenders median 5,832 in 137 cases, near-ascenders 3,992 in 110, largest 61,114. Dropped gold: 121 and 56 cases. Gold left in a bag cannot be told apart from gold spent, so the container figures are transfers.

## Caveats

- Gold gained that is not explained by a nearby message (19%) may be stolen gold recovered, gold from monsters killed by pets, or status misreads.
- Container balances before a piece begins are unknown: partial pieces miss earlier stashes, so "held at start" understates what the hero had.
- Selling gems is hard to see: a gem sale shows as plain gold gained after "You sold ... for N", and gems taken as shop credit leave no gold change. Credit is not on the status line.
- Gold gained within 3 turns of a kill is labelled a monster drop; a pickup next to a corpse could be floor gold.
- Few protection purchases fall in pieces that start at turn 1, so the origin mix for those rests on 28 and 46 purchases.
