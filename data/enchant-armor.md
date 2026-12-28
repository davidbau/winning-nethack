# Enchant armor, erodeproofing and grease: ascenders against ordinary play

Built from message scans of NAO recordings (`tools/enchant_armor_*.py`), checked against NetHack 5.0 C (read.c seffect_enchant_armor, seffect_destroy_armor, do_wear.c some_armor, apply.c use_grease, mhitu.c u_slip_free, write.c, mkobj.c). Weighting is by account (mean over accounts of the account mean); pooled values are in data/enchant-armor.json. Intervals are 90% bootstrap over accounts.

## Sample

| group | games | accounts | covered turns | games with 80%+ of turns recorded | games recorded from the start |
|---|---|---|---|---|---|
| ascenders | 289 | 106 | 2,347,730 | 17 | 126 |
| near-ascenders | 265 | 155 | 973,064 | 9 | 98 |
| ordinary play | 3669 | 659 | 8,541,257 | 2070 | 3161 |

The recordings are fragments. Ascenders: on average 13% of each game is recorded, only 12 games have 80%+. So per-game counts (reads per game, order within a game) are not available for ascenders; rates are per 10,000 recorded turns. Ordinary play is 69% recorded. Dumplogs (end of game) exist for 318 ascender and 358 near-ascender games, none for ordinary games.

## What the C source says (5.0, differs from 3.4.3/3.6)

- Target: some_armor() takes the cloak, else body armor, else shirt; then helm, gloves, boots, shield each replace it with chance 1/4 if worn. All worn: cloak 32%, helm 11%, gloves 14%, boots 19%, shield 25% (no shield: cloak 42%). Shirt only if no cloak and no body armor.
- Gain: s = (4 - spe) / 2 (C truncation), +1 if the armor is not magic, +1 if elven, +1 if the scroll is blessed; s <= 0 gives 0 (or 1 with chance 1/spe when spe > 0), otherwise rnd(s). Message "for a moment" means gain 1 (or 0 with "violently"), "for a while" gain 2+. The "glows for a while = blessed" rule of older versions does not hold: an uncursed scroll gives 2 or 3 on plain armor at +0.
- Above +3 (+5 elven) the armor evaporates with chance (spe-1)/spe. Blessed scroll also blesses the armor.
- At +3 on magic armor an uncursed scroll gives 0 with chance 2/3; a blessed one always gives exactly 1. This is why +4 is the usual stop.
- Confused read of enchant armor: "covered by a shimmering golden shield" sets erodeproof (cursed: "mottled black glow" removes it). Confused destroy armor: "glows purple for a moment", erodeproofs only if the scroll is cursed. Both work on any armor, including dragon scale mail.
- Grease: "You cover your X with a thick layer of grease." Protects against hug and wrap attacks (u_slip_free: cloak, else body armor, else shirt; mind flayer tentacles use the helm), but not engulfing. Half the time the grease then wears off. Also blocks erosion (50% dissolves).
- Random generation: 1% of damageable armor is erodeproof, 0.1% greased. Written scrolls are blessed when marker + paper have a positive sum and none negative.

## 1. Blessed against not blessed

### How often scrolls are read (reads per 10,000 recorded turns, pooled / account-weighted)

| turn window | ascenders | near | ordinary |
|---|---|---|---|
| 0-3000 | 0.632 / 0.546 (126 games) | 0.507 / 0.509 (99 games) | 0.483 / 0.533 (3316 games) |
| 3000-10000 | 0.711 / 0.647 (81 games) | 1.516 / 3.011 (63 games) | 0.361 / 0.43 (1112 games) |
| 10000-30000 | 2.992 / 6.448 (52 games) | 4.304 / 6.615 (66 games) | 0.349 / 0.557 (183 games) |
| 30000-end | 6.697 / 6.569 (170 games) | 3.798 / 2.533 (118 games) | 0.498 / 0.446 (6 games) |
| 0-end | 3.804 / 4.908 (279 games) | 2.558 / 2.821 (257 games) | 0.438 / 0.509 (3572 games) |

Ascenders read about 0.6 per 10k turns early (like ordinary play) and about 7 per 10k after turn 30,000: ten times the ordinary rate.

### Gain per read, against what uncursed and blessed scrolls would give on the same pieces

Reads whose enchantment before is confirmed by the next inventory text. Expected values use each piece's magic flag and the 5.0 formula.

| enchantment before | group | reads (accounts) | observed mean gain | all uncursed | all blessed |
|---|---|---|---|---|---|
| 0 | ascenders | 84 (23) | 2.18 | 1.68 | 2.18 |
| 1-2 | ascenders | 111 (26) | 1.53 | 1.14 | 1.64 |
| 3 | ascenders | 94 (25) | 1.07 | 0.46 | 1.1 |
| 0 | near-ascenders | 7 (6) | 1.71 | 1.64 | 2.14 |
| <=-1 | ordinary play | 8 (8) | 2 | 1.94 | 2.44 |
| 0 | ordinary play | 145 (91) | 1.9 | 1.82 | 2.32 |
| 1-2 | ordinary play | 80 (53) | 1.29 | 1.29 | 1.79 |
| 3 | ordinary play | 25 (17) | 0.84 | 0.84 | 1.38 |

### Share of reads that were blessed

| group | reads | certain (gain beyond what uncursed can give) | any evidence (certain, holy-water dip, inventory row, altar flash) | maximum-likelihood share blessed (n confirmed reads) | same, enchantment +0 to +2 |
|---|---|---|---|---|---|
| ascenders | 888 | 13% | 87% | 95% (92% to 100%) (295) | 88% (195) |
| near-ascenders | 246 | 6% | 62% | 100% (32% to 100%) (13) | 90% (10) |
| ordinary play | 355 | 5% | 12% | 20% (13% to 27%) (258) | 23% (225) |

Near-ascender numbers rest on 13 confirmed reads: too few. At +3, 93 of 95 ascender reads gained 1 or more (a blessed scroll always does on magic armor); ordinary play 20 of 25.

### Blessing the scrolls first

| group | holy-water dips of enchant armor scrolls per 10k turns | games with one (all games) | games with one, 10k+ recorded turns | marker write prompts for enchant armor per 10k |
|---|---|---|---|---|
| ascenders | 0.662 (1.917 scrolls) | 14.6% | 54% | 1.883 |
| near-ascenders | 0.416 (1.133 scrolls) | 5.4% | 16% | 1.227 |
| ordinary play | 0.014 (0.026 scrolls) | 0.5% | 3% | 0.001 |

Ascenders also dip blank paper (0.384 per 10k turns) before writing. No amber (unholy) dips of these scrolls were seen. Many ascender scrolls are written with a magic marker, and a dip of the blank paper blesses what is written.

### Safe or risky

| group | reads with enchantment known | at +0..+3 | at +4 or more (strict: not chained, not elven) | evaporations seen |
|---|---|---|---|---|
| ascenders | 531 | 431 | 45 (1 evaporated) | 5 |
| near-ascenders | 79 | 68 | 6 (0 evaporated) | 3 |
| ordinary play | 337 | 316 | 10 (4 evaporated) | 5 |

Most reads are on pieces at +0 to +3. Ascender reads recorded as starting at +4 or more (35, mostly a cloak of magic resistance) cannot be reconciled with the evaporation rule (75% loss at +4); the logs show repeated take-off and put-on cycles around them, so I treat those pre-read values as unreliable.

### Confused reads for erodeproofing

| group | golden-shield reads (enchant armor) | purple glows (confused destroy armor) | share of all armor-scroll reads | games with either | median turn / Dlvl / XL of golden reads |
|---|---|---|---|---|---|
| ascenders | 91 | 159 | 22% | 60 | 40319 / 10 / 15 |
| near-ascenders | 45 | 31 | 23% | 9 | 24259 / 28.0 / 15 |
| ordinary play | 8 | 2 | 3% | 8 | 4265.0 / 5.5 / 6.5 |

## 2. Slot order

### Which slot gets the read (ascenders: all reads with a slot)

| slot | ascender reads | share of reads (account-weighted) | sessions (reads per session) | blessed-evidence reads | near reads | ordinary reads |
|---|---|---|---|---|---|---|
| cloak | 194 | 25% | 111 (1.75) | 162 of 194 | 47 | 146 |
| body | 86 | 9% | 51 (1.69) | 79 of 83 | 32 | 76 |
| shirt | 70 | 10% | 42 (1.67) | 60 of 70 | 31 | 8 |
| helm | 189 | 17% | 81 (2.33) | 155 of 189 | 46 | 38 |
| gloves | 150 | 18% | 88 (1.7) | 128 of 150 | 42 | 41 |
| boots | 145 | 18% | 84 (1.73) | 131 of 145 | 41 | 36 |
| shield | 57 | 4% | 18 (3.17) | 57 of 57 | 11 | 32 |

Only 41 ascender accounts contribute reads with a slot. A session is consecutive reads of one slot within 80 turns.

### First read, second read (games with any ascender read seen; from-start games in brackets)

- first read: all {"shield": 4, "cloak": 20, "boots": 13, "shirt": 7, "helm": 19, "gloves": 6, "body": 10} [from start {"shield": 1, "cloak": 12, "helm": 12, "boots": 5, "body": 3, "shirt": 4, "gloves": 1}]
- second read: all {"body": 6, "gloves": 11, "cloak": 14, "boots": 12, "helm": 18, "shirt": 7, "shield": 1} [from start {"body": 2, "cloak": 8, "boots": 5, "helm": 10, "shirt": 5, "gloves": 2}]
- first read with blessed evidence: all {"shield": 4, "cloak": 15, "boots": 11, "shirt": 6, "helm": 17, "gloves": 8, "body": 11} [from start {"shield": 1, "cloak": 7, "helm": 11, "boots": 4, "body": 3, "shirt": 3, "gloves": 2}]
- games: 79 (41 accounts); from start: 38 (21 accounts); ordinary first read: {"cloak": 104, "body": 62, "shield": 22, "boots": 23, "gloves": 30, "helm": 27, "shirt": 4}

### Enchantment of the worn piece by slot over time (ascenders; mean enchantment, share at +4 or more; games)

| window | cloak | body | shirt | helm | gloves | boots | shield |
|---|---|---|---|---|---|---|---|
| 0-10k | 0.19, 3% (68) | 0.47, 7% (74) | 0, 0% (15) | 0.22, 5% (64) | 0.43, 3% (33) | 0.19, 2% (66) | 0.92, 0% (37) |
| 10-30k | 1.3, 21% (34) | 1.85, 20% (35) | 2.39, 60% (10) | 2.25, 27% (33) | 1.06, 9% (32) | 1.25, 13% (39) | 1.35, 15% (27) |
| 30-50k | 2.93, 62% (50) | 3.62, 76% (46) | 4.09, 91% (34) | 4.0, 76% (42) | 3.14, 68% (50) | 2.81, 55% (49) | 3.21, 62% (16) |
| 50k+ | 3.54, 77% (74) | 3.76, 85% (72) | 4.29, 94% (66) | 4.43, 81% (68) | 3.65, 84% (73) | 3.46, 80% (75) | 3.52, 79% (28) |

This is the most robust evidence on order, because it needs inventory rows, not whole games: helm and shirt reach +4 first, then body armor and gloves, cloak and boots last. Pairwise first-read comparisons inside games (data/enchant-armor.json, order.pairwise_first_read) agree only loosely (helm before gloves 76%, boots before body 75%), from 5 to 25 games per pair.

### Do they strip to a single piece

| group | reads | take-off in 60 turns before | 4+ different slots taken off | put-on in 150 turns after | reads with only the target worn (of reads with a known worn set) |
|---|---|---|---|---|---|
| ascenders | 891 | 98% | 83% | 97% | 104 of 342 |
| near-ascenders | 250 | 88% | 73% | 85% | 10 of 26 |
| ordinary play | 377 | 28% | 5% | 25% | 145 of 356 |

Ascenders strip: 98% of reads follow a take-off, 72% follow take-offs of five or more slots, and 152 of 156 body or shirt reads follow a cloak take-off. Ordinary players mostly read dressed: 273 of 377 have no take-off, and the cloak gets 144 of 208 reads when worn (random expectation 158.7).

Reasons seen in the numbers: plain (non-magic) pieces gain more per scroll (shirt 2.22, plain helm 1.88, against magic helm 1.35, magic boots 1.53, magic gloves 1.35, DSM body 1.29 mean gain), so scrolls go first where they pay most; body armor and shirt need the cloak (and body armor) removed; the +3 to +4 step on magic pieces needs a blessed scroll.

## 3. Erodeproofing

### Worn pieces at the end (dumplogs)

| measure | ascenders | near-ascenders |
|---|---|---|
| proofed, all worn pieces | 63% (59% to 66%) | 35% (32% to 39%) |
| proofed, damageable pieces | 71% (68% to 74%) | 39% (35% to 43%) |
| proofed, non-damageable (DSM, mithril, silver) | 26% (20% to 31%) | 20% (16% to 25%) |
| eroded (rusty etc.), damageable | 6% (4% to 8%) | 24% (21% to 27%) |
| games with at least one proofed damageable piece | 98% (95% to 99%) | 61% (56% to 65%) |
| games with every damageable piece proofed | 24% (18% to 30%) | 12% (9% to 16%) |
| worn pieces blessed | 74% (71% to 78%) | 56% (53% to 60%) |

Ascenders: 341 games, 116 accounts, 2071 pieces; near-ascenders: 358 games, 196 accounts, 1845 pieces. From recordings (what is shown on screen, ordinary play included): ordinary proofed damageable pieces 7%, ascenders 48%, near 13%. Ordinary figures understate (the flag shows only once learned).

| slot | ascender proofed (damageable) | near proofed | ascender blessed | ascender mean enchantment |
|---|---|---|---|---|
| cloak | 85% (338) | 48% (314) | 77% | 3.72 |
| body | - (0) | 5% (10) | 74% | 3.82 |
| shirt | 27% (307) | 25% (149) | 72% | 4.3 |
| helm | 71% (302) | 37% (312) | 70% | 4.35 |
| gloves | 80% (334) | 42% (316) | 75% | 3.8 |
| boots | 87% (339) | 51% (308) | 78% | 3.71 |
| shield | 81% (61) | 19% (70) | 79% | 3.74 |

Final enchantment: ascenders' magic pieces end at +4 in 82% of cases (+5 or more 2%); plain pieces +4 in 47% and +5 or more in 45%. Near-ascenders: magic 40% at +4, plain 15% at +5 or more.

### How it was obtained (transformations seen: a piece shown unmarked, later marked, inside 3,000 turns)

- ascenders: {"proof/gained/confused_destroy_armor": 38, "proof/gained/confused_enchant_armor": 43, "proof/gained/unexplained": 20, "proof/lost/unexplained": 9}; median turn of the cause 43014
- near-ascenders: {"proof/gained/confused_destroy_armor": 5, "proof/gained/confused_enchant_armor": 5, "proof/lost/confused_enchant_armor": 2, "proof/lost/unexplained": 1}; median turn of the cause 24231.0
- ordinary play: {"proof/gained/confused_enchant_armor": 4, "proof/gained/unexplained": 2}; median turn of the cause 4115.0

Ascenders: proofing came from a confused enchant armor read (golden shield) and a confused destroy armor read (purple glow) in about equal parts, at median turn about 43,000, Dlvl 10, XL 17. Wishes were not seen as a source of proofing (arrivals of marked armor within 12 turns of a wish prompt: {"other/-/greased": 80, "other/proof/-": 192, "other/proof/greased": 21, "wish/-/greased": 44, "wish/proof/-": 2, "wish/proof/greased": 5}). Purple glows were never followed by a loss of proofing, so those scrolls were cursed.

## 4. Grease

| measure | ascenders | near-ascenders |
|---|---|---|
| greased, all worn pieces (dumplog) | 21% (18% to 26%) | 16% (13% to 18%) |
| games with at least one greased piece | 59% (52% to 66%) | 44% (39% to 49%) |
| games with greased cloak (of those wearing one) | 24% (20% to 31%) | 18% (14% to 23%) |
| greased pieces seen on screen (ordinary 0.7%) | 17% | 8% |

| slot | ascender greased | near greased |
|---|---|---|
| cloak | 24% | 18% |
| body | 28% | 27% |
| shirt | 10% | 6% |
| helm | 38% | 25% |
| gloves | 14% | 8% |
| boots | 18% | 9% |
| shield | 17% | 10% |

### Applying grease and whether it works (recorded turns)

| group | grease applications on armor | games | by slot | median turn / Dlvl / XL | "slips off / cannot hold onto" messages | games | grease wears off |
|---|---|---|---|---|---|---|---|
| ascenders | 270 | 52 | {"cloak": 102, "gloves": 17, "helm": 93, "shield": 9, "boots": 25, "body": 13, "shirt": 7, "amulet": 4} | 50305.0 / 11.0 / 16 | 167 | 48 | 176 |
| near-ascenders | 99 | 18 | {"helm": 38, "cloak": 51, "boots": 4, "shield": 3, "gloves": 2, "body": 1} | 42642 / 23 / 15 | 50 | 18 | 62 |
| ordinary play | 90 | 38 | {"cloak": 34, "helm": 24, "boots": 11, "gloves": 10, "body": 8, "shield": 3} | 3609.5 / 5.0 / 7.0 | 16 | 11 | 15 |

Helm and cloak are the pieces greased most (the cloak against hugs and wraps, the helm against mind flayers); the protection fired 167 times in 48 ascender games. Grease comes from applying a can of grease (270 ascender applications), wishes (44 armor arrivals within 12 turns of a wish prompt) or found/other.

## Caveats

- Survivorship: ascenders are survivors and strong players; a gap to ordinary play mixes skill, resources (marker, holy water, wishes) and time.
- Fragments: ascenders have 13% of their turns recorded, concentrated late in the game for many. Rates per recorded turn, not per game. Order inside a game is partial.
- BUC is inferred: gain statistics (maximum likelihood), holy-water dips, inventory rows and altar flashes. The shares are estimates, not counts.
- Enchantment before a read comes from the last inventory text of the same piece in the same recorded stretch; swaps and spare copies break it (see risky reads).
- Ordinary proofing and grease come from on-screen rows; proofing shows only once known to the player.
- Two readers (ttyrec text, rawN tables) agree on counts (230 and 223 glow events in overlapping stretches); duplicates are merged within 3 turns across readers.
- Dumplog classes: near = not ascended and Medusa defeated, Gehennom entered or depth 20+.

## Rerun

```
python3 tools/enchant_armor_table.py nethack-c/upstream/include/objects.h data/enchant-armor-table.json
python3 tools/enchant_armor_plan.py XLOG RAWN_DIR AC_PLAN2.json PLAN.json
python3 tools/enchant_armor_scan.py OUT.jsonl PLAN.json SHARD 28   # once per shard, resumable
python3 tools/enchant_armor_end.py DUMPLOGS XLOG data/enchant-scan/end.json
python3 tools/enchant_armor_analyze.py SCAN.jsonl data/enchant-scan/end.json data/enchant-armor.json
python3 tools/enchant_armor_report.py data/enchant-armor.json data/enchant-armor.md
```
Scratch files are under data/enchant-scan/ (git-ignored). Also tools/enchant_armor_lib.py and enchant_armor_reads.py.
