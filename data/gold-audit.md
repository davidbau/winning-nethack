# Gold audit: vault, own drops, big piles, other sources

Built by `tools/gold_audit_extract.py` (per-game pickup, drop, put, signal and rise lists from the raw logs) and
`tools/gold_audit_analyze.py` (re-labelling, mix table, protection traceback). Numbers: `data/gold-audit.json`.
334 ascender and 460 near-ascender games; gold seen in the observed stretches only, so every number is a floor.

## 1. Does "floor gold" include vault gold?

Yes, most of it. The ledger's vault test needed a closed 2x2 room drawn with box-drawing or ascii walls. Pieces that show walls as
cp437 letters never pass, and a vault with a dug opening never passes. Re-tested with: a 2x2 floor block with at most one
opening in its wall ring; or 3 or more pickups on one level within 15 turns whose hero positions all sit in one 2x2 block.

| | ascenders | near-ascenders |
|---|---|---|
| vault visits | 49 in 16 games | 94 in 33 games |
| vault gold | 183,619 | 433,250 |
| ledger label "vault" | 23,872 | 110,256 |
| visits passing the strict closed-2x2 test | 7 | 23 |
| visits with a guard message within 400 turns | 2 | 4 |
| visits with "You make an opening in the wall" within 400 turns | 14 | 34 |
| depth of visit (1-9 / 10-19 / 20+) | 25 / 18 / 6 | 45 / 35 / 14 |

Of the ledger's floor-gold rises that contain vault pickups, 97% (ascenders) and 95% (near) of the gold is vault gold.
About 96% of visits end with no guard message: heists. Piles run about 130 gold per Dlvl, roughly twice the
51..(50+100*Dlvl) range that sp_lev.c gives for each square; I did not resolve why.

## 2. The big piles

No generator makes a floor pile above about 600 outside a vault, Fort Ludios or a special room (mkgold, mkroom, makemon:
leprechauns carry d(level,30)). Of the pickups of 1,000 or more by gold (share of the size class):

| size | take-out of a container | vault | recorded own drop | Ludios | kill within 3 turns | other floor pile |
|---|---|---|---|---|---|---|
| 1,000-4,999, ascenders | 41% | 14% | 9% | 4% | 12% | 16% |
| 1,000-4,999, near | 27% | 30% | 6% | 2% | 12% | 17% |
| 5,000+, ascenders | 78% | 0 | 4% | 5% | 6% | 7% |
| 5,000+, near | 81% | 0 | 5% | 1% | 6% | 7% |
| 500-999, ascenders | 12% | 8% | 32% | 28% | 7% | 10% |

So big piles are mostly bag and box take-outs. Gold dropped by the hero and picked up again is 14% of all new-income gold for
ascenders (290k, 74 games drop gold; 315 drops, median 570; 73% of dropped gold is picked up again) and 7% for near-ascenders
(152k). One player (rschaff) is 39% of the regained gold and 72% of Ludios gold; efot is 42% of unmatched 1,000+ floor piles.
Unmatched floor piles of 1,000+ hold 430k (ascenders) and 307k (near): 59% of that gold sits in games where no drop was ever
recorded, so they are probably the hero's own stash from an unobserved stretch, but I cannot verify that. Drops have no
visible reason in 271 of 315 cases; 100 gold weighs 1, so 20,000+ gold is a burden, which would explain stashing and bagging.

## 3. Other sources

Share of gold gained, excluding container take-outs and regained gold (all rises, then explained rises only):

| source | ascenders all / explained | near all / explained |
|---|---|---|
| dungeon gold in ordinary piles (under 1,000) | 7.7% / 10.5% | 8.7% / 12.0% |
| ordinary piles within 3 turns of a kill | 18.5% / 25.4% | 17.7% / 24.2% |
| floor piles of 1,000+ not matched to a drop | 18.5% / 25.4% | 10.2% / 14.0% |
| vault | 9.5% / 13.1% | 19.0% / 26.0% |
| Fort Ludios treasury (status location) | 9.3% / 12.8% | 6.4% / 8.8% |
| special rooms (zoo, leprechaun hall, court, anthole) | 3.4% / 4.7% | 3.9% / 5.4% |
| sales (all kinds) | 5.7% / 7.9% | 5.7% / 7.8% |
| shop credit and refunds | 0.1% / 0.2% | 1.4% / 1.9% |
| unexplained (menu overlay hides the messages) | 8.8% | 12.7% |
| unexplained (no gold message) | 13.5% | 8.7% |
| unattributed remainder of a rise | 4.9% | 5.5% |

Intervals resample accounts and are in `gold-audit.json` (for example ascender vault 5.0 to 14.7%, near 13.4 to 25.7%).
Kill-drop gold by monster: leprechauns 84k (ascenders) and 89k (near), then dragons, mummies, zombies, golems. Treasure zoos give
64k and 49k, leprechaun halls 12k and 37k. Fountain coins (15 and 12 messages), throne kicks, graves and gold golems add little.
Of 40 sampled unexplained rises: about 15 were menu screens with no message, about 10 were pickups whose line was merged with other text
(re-labelled by the audit), and the rest were multi-item shop sales (now counted as sales), status glitches and small pickups.

## 4. Where protection money comes from

Share of new income (regained gold and take-outs excluded) accumulated before each purchase, weighted by price paid.

| source | ascenders (108 purchases, 22 games) | near (107, 31 games) |
|---|---|---|
| ordinary dungeon gold + kill drops + special rooms | 29% | 27% |
| floor piles of 1,000+ (stash-like) | 13% | 11% |
| vault | 15% | 23% |
| Fort Ludios | 14% | 9% |
| sales | 8% | 11% |
| unexplained or unattributed | 21% | 19% |

In pieces that start at turn 1 (ascenders 29 purchases in 10 games, near 74 in 21): sales are 39% and 20%, vault 16% and 13%,
Ludios 0, and kill and floor gold 26% and 24%. The first purchase is bought with the early shop sales; later ones with deep gold.
