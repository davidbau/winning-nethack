# Ordinary-play comparison data

Strong players (ascenders and near-ascenders pooled, as tools/brief_pool.py does) against ordinary players, for the five behaviors of the lead figures on shops, fountains, vaults, altars and first holy water. Run order and commands: `tools/ordinary_run.sh` (steps on quadro), then `python3 tools/ordinary_collect.py WORKDIR`. Numbers: `data/ordinary-fountains.json`, `ordinary-shops.json`, `ordinary-vaults.json`, `ordinary-altars.json`, `ordinary-firsts.json`.

## Cohort and inputs

Ordinary = games of 5,000+ turns that ended above Dlvl 20 without entering Gehennom, not ascended, not near-ascended (the list `~/nao/events/v2/ord_pieces.json` that cmds-summary.md and early-summary.md use: 700 pieces from 244 accounts). Their native-size message tables are `v2/rawOrd` (tty) and `v2/rawOrdC` (curses), made by the same extractors as rawN.

`tools/ordinary_prep.py` applies what `v2_prep.py` applies to rawN for the headline variant "dd": curses pieces through `v2_dedupe`, then one record per message. A piece is kept when T parses on 95% of its message records with at most 5 backward steps (the rawN status test). Result: 656 pieces kept (515 tty, 141 curses), one per game, from 233 accounts; 44 dropped (12 with no status line, 32 failing the status test). They hold 3,357,923 observed turns out of 6,324,464 game turns (median game 7,959 turns). Roles: Wizard 170, Valkyrie 94, Archeologist 79, Tourist 63, Priest 60. 606 of the 656 games ended in a kill; 23 petrified, 11 choked, 10 poisoned.

Strong players are the 708 games of rawN (277 ascended, 431 near-ascended; tty and curses pieces, legacy 80x24 out) as in data/v2/.

All intervals are 5th to 95th percentiles of account resamples, as for the strong numbers. Where the book pools the two strong groups it combines their own intervals (brief_pool.pool_pct); the pooled strong fountain numbers below were also recomputed by resampling accounts over both groups at once; the point values equal the figure's pooled values (40.2, 13.6, 11.9, 1.6, 6.1) and the intervals are close.

## Checks that the code reproduces the strong-player numbers

| step | check | result |
|---|---|---|
| ordinary_prep.py transform | 6 tty and 6 curses rawN pieces transformed and compared byte for byte with v2/ev_dd/raw | 12 of 12 identical |
| fountain replay (FountainScan, native-size) | 8 tty and 8 curses strong pieces replayed with the same code path, compared with v2/fount | 16 of 16 identical |
| optional_fs.py units on all strong pieces | compared with data/v2/optional-fs-units.json | identical (5,604 units, same game table) |
| shop extractor (v2_shopgold2_extract.py, unmodified) | rerun on rawNs | events.json byte-identical to the committed run |
| ordinary_shops.py | pooled ascender and near rows per Dlvl 2 to 14: obs, items and zorkmids, from events.json and the committed windows | 0 differences in 65 cells |
| ordinary_vault.py | levels with a vault sound: same 1,225 levels, same first-sound turn, Dlvl and observed turns as data/v2/optional-vault-rows.json | all equal; outcomes agree on 1,211 of 1,225 (the other 14 are the raw heist detector against the gold ledger) |
| altar2_extract.py and altar2_analyze.py | rerun on v2/ev_dd/raw | altars and attempts lists identical; the only differences are the 5th to 95th percentile ends of the conversion shares (bootstrap draws, third digit) |
| firsts_scan.py and v2_firsts_analyze.py | rerun on v2/ev_dd/raw | scan json byte-identical; summary identical to data/v2/group1/firsts-summary.json |

Changes to existing tools were switches that leave strong-player runs as before: `optional_fs.py` (kind `ordinary`), `altar2_extract.py` (env `ALTAR2_ORDINARY`), `altar2_analyze.py` (env `ALTAR2_KINDS`, replaces the literal pair of groups), `firsts_scan.py` (env `FIRSTS_ORDINARY`), `v2_firsts_analyze.py` (env `FIRSTS_KINDS`).

## 1. Fountains and sinks

Same unit as the figure: a fountain or sink cell whose glyph stayed on the map for 8 distinct turns. Strong: 4,358 fountain cells (219 accounts), 588 sink cells. Ordinary: 2,805 fountain cells (199 accounts), 358 sink cells.

| row | strong | ordinary |
|---|---|---|
| fountain cell walked onto | 40.2% (36.3 to 43.8) | 46.4% (43.9 to 48.8) |
| fountain cell used at all | 13.6% (10.4 to 16.5) | 9.5% (7.2 to 12.0) |
| dipped into | 11.9% (8.9 to 14.8) | 7.1% (5.2 to 9.0) |
| quaffed from | 1.6% (1.0 to 2.4) | 2.4% (1.3 to 3.8) |
| sink cell used | 6.1% (3.7 to 8.8) | 5.9% (3.5 to 8.7) |
| games that saw a fountain and used one | 169 of 550 (31%) | 119 of 527 (23%) |

Strong players meet more of their fountains deep (Dlvl 10 and below: 1,669 of 4,358 cells), where fewer are walked onto or used, so the depth-matched comparison is the fair one:

| Dlvl | cells strong / ordinary | walked onto | used | dipped |
|---|---|---|---|---|
| 1-4 | 984 / 1,255 | 46.5 / 45.7 | 17.0 (12.8 to 21.8) / 10.9 (8.2 to 14.2) | 14.0 (9.6 to 18.7) / 7.1 (5.2 to 9.4) |
| 5-9 | 1,705 / 1,449 | 45.9 / 47.3 | 15.6 (11.7 to 19.5) / 8.3 (5.9 to 10.8) | 14.1 (10.4 to 17.5) / 7.2 (4.8 to 9.8) |
| 10+ | 1,669 / 101 | 30.7 / 42.6 | 9.5 / 8.9 (4.8 to 12.9) | 8.4 / 4.0 (1.3 to 7.2) |

At the same depth both groups step on a fountain about as often (45 to 47%), and strong players use about twice as many of them, nearly all by dipping. Quaffing is rare in both. What gets dipped (distinct dip prompts per cell): strong 802 of 1,098 potions (73%), 105 long swords, 111 scrolls; ordinary 275 of 394 potions (70%), 34 long swords, 23 scrolls, 26 armor. No difference in the mix.

Ascender and near-ascender rows separately (walked / used / dipped): ascended 39.1 / 14.2 / 13.7, near 41.1 / 13.0 / 10.4 (data/v2/optional-summary.md); ordinary is below both on dipping.

## 2. Shops

Same extractor, same observed-turn rule (gold records at most 300 turns apart), same loop windows for the strong players (the committed shopgold2-windows.json); for ordinary games the resale window rule of shopgold2_windows.py was applied (11 games get windows). Items per 1,000 observed turns, Dlvl 2 to 14 (shop levels), account-resampled:

| band | observed turns strong / ordinary | items bought | items sold | zorkmids spent | zorkmids earned |
|---|---|---|---|---|---|
| 2-4 | 974k / 1,505k | 1.06 (0.76 to 1.39) / 0.68 (0.55 to 0.82) | 1.05 (0.76 to 1.41) / 1.16 (0.92 to 1.41) | 89 / 50 | 83 / 50 |
| 5-9 | 1,447k / 1,188k | 1.10 (0.89 to 1.32) / 0.64 (0.55 to 0.74) | 0.99 (0.75 to 1.33) / 1.16 (0.83 to 1.55) | 91 / 45 | 79 / 44 |
| 10-14 | 432k / 148k | 0.58 (0.27 to 1.00) / 0.16 (0.06 to 0.29) | 0.05 / 0.06 | 53 / 14 | 12 / 2 |
| 2-14 | 2,854k / 2,841k | 1.01 (0.81 to 1.22) / 0.64 (0.54 to 0.74) | 0.87 (0.66 to 1.13) / 1.10 (0.85 to 1.39) | 85 (67 to 104) / 46 (38 to 54) | 70 (48 to 91) / 45 (35 to 56) |

Games with observed shop levels: 553 strong (217 accounts), 628 ordinary (230 accounts) for Dlvl 2 to 14. Purchases are the "You bought" events (basket purchases and bag sales counted apart, as in the figure). Strong players buy about 1.6 times as many items and spend about twice the gold; sales per turn do not differ. The per-level strips are in data/ordinary-shops.json.

Not measured for ordinary games: pet thefts (need the pet-shop screen replay) and credit cloning windows (need the pet-shop replay). 38 ordinary games show a credit-added message, which is any gold dropped in a shop; the strong players' clone loops (11 strict games) were found with the replay, so ordinary games were not searched for clones. A clone loop would add purchases and sales inside windows; none were removed for ordinary games, so a few unnoticed loops would raise their rates slightly.

## 3. Vaults

Per vault level heard, the figure's definition: a level with a vault sound, "pursued" = gold taken or "You make an opening in the wall" within 6,000 turns of the first sound, "decidable" = pursued or at least 300 observed turns on that level after the sound, levels robbed before the first sound dropped. One difference from the earlier figure: the heist is found with the raw detector (three or more pickups of 51+ gold within 15 turns, hero positions in one 2x2 block) for both groups, because the gold ledger exists only for the strong players. On the 1,225 strong levels the raw detector changes 14 outcomes; strong all-levels is 30.2% with it against 30.3% from the ledger rows the figure used before.

| | strong (186 accounts with a known vault level) | ordinary (180) |
|---|---|---|
| all levels | 205 of 679 = 30.2% (25.5 to 35.4) | 167 of 676 = 24.7% (20.2 to 29.2) |
| Dlvl 1-4 | 69 of 306 = 22.5% (16.2 to 29.9) | 123 of 482 = 25.5% (20.5 to 30.3) |
| Dlvl 5-9 | 65 of 178 = 36.5% (29.1 to 43.0) | 40 of 176 = 22.7% (17.0 to 28.9) |
| Dlvl 10+ | 71 of 195 = 36.4% (28.5 to 45.3) | 4 of 18 = 22.2% (4.8 to 43.8) |
| gold taken only | 107 of 679 = 15.8% (10.8 to 21.3) | 71 of 676 = 10.5% (7.8 to 13.5) |
| wall opened only (no heist) | 98 of 679 = 14.4% | 96 of 676 = 14.2% |

Ascenders alone: 76 of 284 = 26.8% (21.8 to 34.1); near-ascenders alone: 129 of 395 = 32.7% (26.2 to 38.7). Ordinary games reach few levels below Dlvl 10 (18 vault levels, 11 accounts), so the deep row is not a comparison. At Dlvl 1 to 4 the groups are the same; at Dlvl 5 to 9 strong players go after the vault about one and a half times as often (the intervals, 29.1 to 43.0 and 17.0 to 28.9, do not overlap). The per-level raw heist rate in vaultheist-summary.md section 4 (ascenders 8.3%, ordinary 9.2%) counts only heists and does not require time on the level; with the openings and the on-level rule above the all-levels gap is 30.2% against 24.7%, intervals overlapping.

## 4. Heavy altars and conversion

Same extractor and analysis, no dumplogs (ordinary games have none), so the altar classes are not available: Minetown temples are recognised by Izchak's greeting only (23 of 121 heavy altars), the rest are unplaced. Dlvl comes from the status line and is available.

| | strong | ordinary |
|---|---|---|
| games with an offering | 271 (117 + 154) | 212 of 656 |
| altars with 4+ offerings | 188 in 147 games (73 accounts) | 121 in 108 games (61 accounts) |
| share of all games with such an altar | 147 of 708 = 21% | 108 of 656 = 16% |
| median offerings at those altars | 9 (ascenders 11, near 7) | 7 |
| median Dlvl of those altars | 7 | 3 |
| those on Dlvl 1 | 10 | 36 (10 from one account) |
| games that met a cross-aligned altar | 379 (193 accounts) | 260 (131 accounts) |
| tried to convert it | 109 of 379 = 28.8% (24.3 to 32.8) | 104 of 260 = 40.0% (33.2 to 46.1) |
| converted one | 91 of 379 = 24.0% (19.9 to 27.9) | 84 of 260 = 32.3% (25.7 to 38.2) |
| tries that worked | 120 of 192 = 62.5% (expected from XL 58.7%) | 97 of 191 = 50.8% (expected 50.1%) |
| median XL at the try | 8 | 4 |

Ordinary players camp at shallower altars and for fewer offerings, try conversion more often and at a lower level, and win the contest about as often as the formula says. Not measured: which altar classes ordinary players use (no dumplog overview), and offerings per altar by class.

## 5. First holy water

Detector of tools/firsts_scan.py: the altar prayer glow or a dip into holy water ("hw_made"). Games recorded from the start (first piece starts by turn 300): 362 strong (161 accounts), 572 ordinary (200 accounts). Strong 107 games saw holy water made, ordinary 54 (32 accounts).

Medians among games that made some (the book's figure statistic): strong 5,669 (quartiles 2,908 and 9,752; median Dlvl 5, XL 7), ordinary 4,018 (2,699 and 6,346; median Dlvl 4, XL 6). A median among makers cannot compare these groups: ordinary games end at a median 7,959 turns, so late first water is cut off. The share of start-covered games with holy water by turn X, Kaplan-Meier (each game followed to the end of its recording), is the like-for-like read:

| by turn | strong (games still followed) | ordinary |
|---|---|---|
| 2,000 | 3.4% (1.3 to 5.8) (269) | 1.2% (0.4 to 2.2) (463) |
| 3,000 | 9.9% (5.9 to 14.2) (213) | 3.2% (1.8 to 5.2) (395) |
| 5,000 | 20.1% (13.2 to 27.5) (150) | 9.0% (5.7 to 13.0) (284) |
| 7,500 | 32.5% (25.1 to 39.6) (96) | 14.2% (9.7 to 19.2) (118) |
| 10,000 | 44.1% (35.9 to 51.6) (54) | 18.5% (12.4 to 25.7) (43) |

Share carrying holy water at the end: not available for ordinary games (the 98% and 74% in events-progression.md come from dumplogs; there is none for ordinary games, and their final inventory is not on screen for most games). Not computed.

## What was not possible

- Pet thefts and credit-clone windows for ordinary games (need the pet-shop screen replay, not run).
- Altar classes and branch for ordinary altars (no dumplogs); panel A of the altar figure therefore stays strong-only (ordinary summary numbers in the caption line).
- Share of games carrying holy water at the end for ordinary games.
- Ordinary vault rows deeper than Dlvl 10 (18 levels).

## Uncertain

- The raw heist detector stands in for the gold ledger for the strong players in the vault figure; differences are 14 of 1,225 levels.
- Ordinary games are a different mix of roles (Wizard and Valkyrie heavy) and much shorter; per-level and per-1,000-turn rates adjust for length, not for role. The depth bands adjust for depth.
- Ordinary recordings of 5,000+ turn games are mostly complete from the start, strong recordings are often late pieces; observed turns are used throughout, but lower-bound wording applies to both.
- Some accounts supply many rows (one ordinary account supplies 10 of the 36 heavy altars on Dlvl 1); intervals resample accounts but the 90% ends are rough with 11 to 20 accounts.
