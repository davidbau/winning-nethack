# Pet shoplifting in the recordings

Detector: tools/petshop_replay.py (pyte replay, full map at each shop message), tools/petshop_analyze.py
(shop footprint from the map at the greeting; pet cell from the pet highlight; pick up in shop, drop on the
door or outside, hero picks the same item up outside with no "unpaid"), tools/petshop_report.py,
tools/petshop_containers.py, tools/petshop_spot.py (screen crops for checking). 290 recording pieces with a shop
greeting (2,892 visits), 794 games. Games recorded without verbose are not excluded by name here, but
pets pick up silently without verbose, so those games contribute no detections.

| | Ascenders | Near-ascenders |
|---|---|---|
| Games | 334 | 460 |
| Games with a shop visit in the recordings | 99 | 173 |
| Games where the pet was seen inside a shop | 57 | 89 |
| Games with a pet theft of shop goods | 16 | 27 |
| Share of pet-in-shop games (90% interval, accounts resampled) | 28% (20-37) | 30% (22-39) |
| Thefts (distinct items) | 30 | 41 |
| of which the pet's drop message was seen | 22 | 27 |
| Thefts with the hero at the door or outside when the pet picked up | 23 | 25 |
| Thefts per pet-in-shop visit, Dlvl 1-4 / 5-9 | 7.6% / 4.5% | 10.3% / 3.6% |
| Dlvl 1-4 / 5-9 / 10-14+ | 22 / 7 / 1 | 32 / 8 / 1 |
| Median XL at the theft | 2 | 3 |

Items (counts): ascenders scrolls 11, armor 6, spellbooks 3, tools 2, food 2, one each wand, gem, amulet, weapon;
near-ascenders scrolls 8, armor 7, potions 7, food 6, rings 4, weapons 2. Shop types: general store, second-hand
bookstore, used armor dealership first. Prices are known for 5 of 71 items (price quote shown only after the hero
looked), so the loot is described by item, not by value. A few games repeat the trick (max 9 in one game).

Containers: 26 pet-carried containers in 13 games, all the hero's own (contents count in the name, BUC known, or a
drop earlier); none were shop stock. 44 episodes of the hero putting unpaid goods into own container (19 games);
31 were paid, 13 show no payment message (not proven theft). 0 credit-cloning episodes found: the 38 "picks up gold
in a shop" lines are leprechauns and orcs, one is a pet picking up a single gold piece.


## Correction (credit cloning)

The earlier statement that no credit cloning was found was wrong. The detector never parsed credit messages and discarded the pet carrying the hero's own bag as harmless. See `credclone-summary.md`: 11 games in 9 accounts show a pet carrying a gold-filled bag out of a shop so the credit is minted again on re-entry.
