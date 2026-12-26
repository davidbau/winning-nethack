# Armor purchases, pet theft, arrangement and BUC testing

Cohort: 335 ascender games, 460 near-ascender games with ttyrec coverage; counts are lower bounds. Loop accounts excluded from buy/sell tables.

## Acquisition by shop or pet
| route | ascenders | near |
|---|---|---|
| bought (ordinary purchase) | 53 pieces, 34 games | 123 pieces, 66 games |
| stolen by pet | 6 pieces, 5 games | 9 pieces, 9 games |
| sold to shops | 169 pieces, 40 games (27 accounts) | 357 pieces, 67 games |

Bought pieces were worn at all 22/53 (ascender) and 39/123 (near); kept 14 and 35. Median Dlvl 4, XL 4-5, median price 67, so mostly cheap early boots/cloaks from general stores and armor dealerships. About half were unidentified appearances when bought. Wear-before-pay try-ons: 4 and 6 pieces.
Pet-stolen pieces: ascenders got gauntlets of power, speed boots, cloak of displacement; near got cloaks of protection x2, speed boots, elven boots, elven cloak.
Sold (ascenders): orcish helm 47, iron shoes 28, dwarvish cloak 24; the gold is in crystal plate mail, mithril-coats.

## Where final worn armor came from (dumplog inventories, 382 ascender games, 2,301 pieces)
wish 185 (163 of 367 body armors are wished dragon scale mail); recorded pickup 86; bought 8; pet-stolen 2; unobserved or worn when the recording began 2,018. Shops and pets are a very small recorded route; most pieces were found where recording is absent.

## Arrangement for pets
Pet picks of armor in shops: ascenders 134 (88% with no hero drop beforehand; 8 hero-dropped own item; 8 hero-dropped a shop item), near 130 (85% none). Non-armor items are hero-dropped more often (24%) than armor (12%). All 36 detected thefts (ascender plus near) were "pet took it unprompted" (no hero drop). Games with a theft visit the shop more: median 3 visits vs 2; 73% vs 49% with 3 or more.
Dungeon armor drops with pet within 3 squares: ascenders 53/1,135 (4.7%; baseline for all drops 2.6%), near 121/949 (12.7%; baseline 10.4%); a pet then interacts with the dropped armor in 19% and 17%. Mild at most.

## Cursed-armor signal
"steps reluctantly onto" armor: ascenders 28 episodes, near 83. Worn afterward: 0 of 28 and 0 of 83 (picked up by hero 4 and 10). 
Altar tests of armor: ascender 938 events (black flash 162, amber 104), near 719.
Worn pieces with a recorded pickup that were cursed (raw text): no recorded test 11/395 (ascender), 12/382 (near); altar 1/117, 3/174; pet-picked 0/48, 1/57. Unknown BUC text dominates pet-picked pieces so these shares are weak.

## Judgment
Intentional arrangement for pets: not supported, with no signs of door dancing or shelf-to-pet staging at scale; cannot tell for the 16 ascender hero-dropped cases. BUC testing is by altar mostly; the pet-reluctance message is used as a veto but pet theft as a BUC test is rare in the data.

## Spot checks
25 detections replayed (data/armorbuy-spot.txt): 3 of 3 reluct messages real (one item field read the wrong sentence of a merged message), pet pick 3/3, altar flash 2/2, pet pick after hero drop 4/4 real messages with hero-drop link not visible on screens, 5/5 monster picks correctly excluded from pets, shop try-ons 3/3.

Files: tools/armorbuy_*.py; data/armorbuy-{acq,routes,pet,buc}.json, armorbuy-spot.txt.
