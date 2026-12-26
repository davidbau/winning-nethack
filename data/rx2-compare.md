# Native-size re-extraction: what changes

Method: 848 tty-layout pieces (tty 837, tty3 9, small 2) re-replayed at the terminal size recorded in each ttyrec (`~/nao/events/raw2`), then each top line split into its messages (`tools/rx2_messages.py`, split on two or more spaces, --More-- stripped). Curses (229) and no-status (115) pieces are excluded from every variant below, so "old-tty" and "new-tty" use the same pieces and differ only in the replay size. Scripts: `tools/rx2_*.py`, `tools/rx2_runall.sh`, `tools/rx2_runvault.sh`.

Verification, 20 random pieces: last turn identical in 20 of 20; 99.1% of old messages are found again in the new records at the same turn (the rest are lines that were wrapped differently); new records carry 0.9% more messages. Status fields agree on turn-matched records: AC 99.8%, Dlvl 99.4%, XL 99.9%, max HP 99.8%, HP 95.8% (HP differs by timing within a turn), gold 99.0%.

Observed turns kept when the analysis is limited to tty pieces (`data/rx2-coverage.json`): ascended 61.2% (193 of 319 games), near-ascended 84.1% (356 of 445). Ascender results from tty-only data therefore rest on the early and mid parts of games; late-game ascender material is mostly curses.

## Size effect alone (old-tty -> new-tty)

| Measure | published (all pieces) | old-tty | new-tty | move (old-tty -> new-tty) |
|---|---|---|---|---|
| Shop buys per 1,000 turns, asc Dlvl 1-4 | 0.557 | 0.616 | 0.695 | +13% |
| asc Dlvl 5-9 | 0.643 | 0.724 | 0.854 | +18% |
| asc Dlvl 10-14 | 0.114 | 0.102 | 0.145 | +42% |
| asc Dlvl 15+ | 0.031 | 0.039 | 0.057 | +46% |
| Shop sells per 1,000 turns, asc Dlvl 1-4 / 5-9 | 0.651 / 0.818 | 0.746 / 0.924 | 0.777 / 0.944 | +4% / +2% |
| near buys Dlvl 1-4 / 5-9 / 10-14 / 15+ | 0.483 / 0.706 / 0.273 / 0.083 | 0.491 / 0.743 / 0.241 / 0.087 | 0.560 / 0.832 / 0.305 / 0.089 | +14% / +12% / +27% / +2% |
| near sells Dlvl 1-4 / 5-9 | 1.03 / 1.15 | 1.08 / 1.23 | 1.09 / 1.23 | +0% |
| Pet thefts by shop band (asc 22/7/1/0, near 32/8/0/1) | same | same | same | none |
| Vault known and pursued (heist or opening), asc | 20.6% | 24.8% (35/141) | 33.6% (48/143) | +9 points |
| Vault pursued, near | 27.6% | 29.0% | 34.2% | +5 points |
| Vault heist only, asc / near | 14.7% / 19.4% | 21.3% / 20.7% | 21.0% / 20.6% | none |
| Vault pursued, asc Dlvl 5-9 | n/a | 9.7% | 28.1% | opening messages were being lost on wide lines |
| Altars with 4+ offers, asc / near (games) | 60 (49) / 101 (75) | 60 (49) / 100 (74) | 57 (48) / 98 (73) | none |
| Altar offers resolved, asc | 1,606 in 103 games | 1,562 in 88 | 1,545 in 88 | none |
| Cross-aligned conversion attempts, asc / near | 30 / 47 | 27 / 42 | 68 / 88 | x2.1 to 2.5 |
| Conversion success, asc / near | 15 of 30 (50%) / 29 of 47 (62%) | 15 of 27 / 27 of 42 | 37 of 68 (54%) / 56 of 88 (64%) | rate unchanged, count doubles |
| First holy water made, median turn, asc / near | 40,906 / 9,791 | 34,259 / 8,346 | 33,421 / 8,075 | -2% / -3% |
| First holy water, from-start pieces, asc (n) | 6,765 (27) | 6,116 (23) | 4,458 (25) | -27% |
| First marker write, from-start pieces, asc / near | 9,906 / 8,055 | 9,906 / 8,055 | 9,654 / 7,139 | -3% / -11% |
| First polypile, from-start pieces, asc / near | 16,129 / 10,627 | 16,129 / 9,865 | 15,529 / 4,664 | -4% / -53% (n 16) |
| First hard polypile evidence, from-start, asc | 22,356 (9) | 17,316 (7) | 17,316 (7) | none |
| Elbereth camp episodes, asc games with an episode | 32 of 214 | 29 of 156 | 30 of 156 | +1 game |
| Holy water batches, games with episode asc / near | 15 of 214 / 11 of 308 | 15 of 156 / 10 of 257 | 12 of 156 / 5 of 258 | ratio 3.4 -> 5.2 |
| Protection purchases episodes asc / near | 7 of 214 / 12 of 308 | 4 of 156 / 10 of 257 | 12 of 156 / 17 of 258 | 4 -> 12 asc, ratio 0.6 -> 1.2 |
| Marker writing, asc / near, ratio | 32 / 8, 7.2 | 29 / 8, 7.3 | 29 / 9, 6.8 | -7% |
| Dilute potions ratio | 1.66 | 1.65 | 1.69 | none |
| Blank scrolls and books ratio | 3.74 | 3.36 | 3.77 | none |
| Altar sacrifice ratio | 0.91 | 1.02 | 1.07 | none |
| Troll revival ratio | 1.19 | 1.25 | 1.12 | none |
| Wraith ratio | 1.01 | 0.72 | 0.67 | -7% |
| Pace, asc XL at 2k / 5k / 10k / 15k turns (from-start pieces) | 4 / 7 / 8 / 10 (n 86/55/26/14) | 4 / 7 / 8 / 10 (n 67/41/20/12) | 4 / 7 / 9 / 10 (n 68/40/19/12) | 10k: +1 XL |
| Pace, near XL | 5 / 7 / 9.5 / 11 | 5 / 7 / 10 / 11 | 5 / 7 / 10 / 11 | none |
| Pace, asc AC / Dlvl at 10k | n/a | n/a | AC -6, Dlvl 7 | |

## What moved more than 10%, and what to revise in the chapters

1. **Shop buy rates (all bands), +12 to +46%.** Buys are logged as "x - item (unpaid)" and "You bought" lines; on a wide terminal several messages share one top line, and the 80-column replay lost the later ones. Sell rates and pet thefts did not move. Consequence: the buy/sell contrast tightens slightly (ascenders buy 0.70 and 0.85 per 1,000 turns on Dlvl 1-4 and 5-9, not 0.56 and 0.64), the statement that ascenders sell more than they buy on Dlvl 1-4 still holds (0.78 vs 0.70), and the shape (buying collapses below Dlvl 10) is unchanged. Chapter 03: replace the three buy figures; figure `03` lead plot needs regenerating from `shopA.json` of the new variant. All tty-only numbers carry less late-game ascender observation (the 15+ band had 587k observed turns, now 458k).
2. **Vault pursuit, ascenders 20.6% to 33.6%.** The "You make an opening in the wall" lines were being lost (openings 12 to 18 for ascenders, 26 to 42 for near). The heist-only rate (21%) is unchanged. Chapter 05: the vault-pursuit rate for ascenders is about one in three, not one in five, and ascenders and near-ascenders pursue known vaults at about the same rate (34% vs 34%), where the draft had a gap; any sentence that says ascenders go after known vaults less often has to go. The Dlvl 5-9 dip (10%) disappears (28%).
3. **Conversion attempts double** (30 to 68 asc, 47 to 88 near) because many altar offerings and conversions share long top lines. The success rates hold (54% asc, 64% near). Chapter 06: counts of attempts and "games with an attempt" (asc 18 to 35, near 27 to 52) change; the 11% / 20% conversion shares of games must be recomputed from the new denominators before they are reused. Altar classes (Main/Minetown/temple counts) are unchanged within 5%.
4. **Holy water, protection and pipeline episodes** (small counts, so large moves): holy water batches fall (asc 15 to 12 games, near 10 to 5), protection purchases rise (asc 4 to 12, near 10 to 17); ratio 0.6 to 1.2 for protection, so "ascenders buy protection less often" has to go if it appears in chapters 06 or 13. Marker writing ratio holds near 7. Dilute, blank, sacrifice, troll, Elbereth ratios hold.
5. **First-time medians.** Overall medians move 2 to 3% (holy water, marker, polypile). The from-start subsets move more for holy water in ascender games (6,765 to 4,458, n 27 to 25 after the re-extraction) and for the near-ascender polypile (10,627 to 4,664, n 16): both are small-n, from-start pieces. Chapter 08 "first holy water about 6,800" should read about 4,500 to 6,800: use 5,000 after the full 954-game rerun, or keep 6,800 stated as from the old extraction until the rerun is done. The marker figure (about 9,900) and polypile (16,100; hard evidence 22,400 in the draft, 17,300 in tty-only data) stand; ch14 "22,400" becomes "17,000 to 22,000" until the curses pieces are redone.
6. **Pace** is stable: asc XL 4/7/8-9/10 at 2k/5k/10k/15k, near 5/7/10/11.

## What does not move

Pet theft counts and the Dlvl 2 timing; altar offering counts and classes; sell rates; marker, dilute, blank-scroll, sacrifice, troll and Elbereth pipeline ratios; first marker and polypile medians (within 4% overall); early pace; role-group and prayer results were not rerun here.

## Not rerun

Role groups, prayer, pets and food, commands, Elbereth detector, kit and skills, nemesis scans use their own byte-regex readers on the original pieces; the size audit found the byte T unreliable on about 48% of curses pieces, so those need the curses reader or native-size re-extraction of the ordinary pieces before any claim is revised. The tty-only versions of these were not computed. The pet shoplifting detector (`petshop_replay.py`, pyte replay) was also not rerun; the pet theft counts in the table come from the shop-gold events, which are the same in all variants.

## Files

- `data/rx2-coverage.json`: observed turns by layout per group.
- `tools/rx2_select.py`, `rx2_run.py`, `rx2_setup.sh`, `rx2_messages.py`, `rx2_runall.sh`, `rx2_runvault.sh`, `rx2_verify.py`, `rx2_pace.py`, `rx2_coverage.py`.
- Quadro: raw2 (`~/nao/events/raw2`, native size), raw2m (split), raw_ttym (old split), fake homes `~/rx2/{old,oldm,new}`; scratch outputs `/tmp/rx2work/{old,oldm,new}`.
