# Armor ledger and enchantment strategy

Built from screen snapshots of ascender and near-ascender ttyrecs (`tools/armor_screens.py`, `armor_ledger.py`, `armor_analyze.py`, `armor_enchant_analyze.py`) and dumplogs (`armor_end.py`). Item names and enchantments are read from inventory lists on screen, so wear and take-off times resolve to a few turns. Messages checked against do_wear.c, read.c, wield.c.

## Coverage

| | ascenders | near-ascenders |
|---|---|---|
| games with a recording | 334 | 460 |
| with inventory snapshots | 272 | 382 |
| recording starts by turn 300 | 73 | 79 |
| recording starts by turn 3000 | 109 | 160 |
| recording reaches the last 10% of the game | 156 | 227 |
| median snapshots per game | 30 | 20 |
| median turns covered | 2224 | 1978 |

Times below come from games whose recording starts by turn 3000 unless marked otherwise; later-starting recordings give "first seen" times that run late.

Percentages of games in the tables count only the part of each game that was recorded, so they are lower bounds.

## Kept and tried

A piece is kept if it stays worn 300 turns or more (temporary removals do not end the stint). A try-on is a piece gone again within 300 turns. Stints seen once with no end in view are unknown.

| slot | kept (asc / near) | try-ons (asc / near) | unknown (asc / near) |
|---|---|---|---|
| body | 128 / 176 | 56 / 65 | 42 / 35 |
| cloak | 144 / 197 | 99 / 105 | 48 / 46 |
| shirt | 33 / 14 | 5 / 3 | 11 / 8 |
| helm | 144 / 179 | 82 / 71 | 54 / 32 |
| gloves | 92 / 103 | 41 / 41 | 33 / 23 |
| boots | 216 / 224 | 154 / 117 | 56 / 46 |
| shield | 68 / 65 | 32 / 47 | 24 / 23 |

Of 3182 put-ons, 918 were try-ons (29%). Reasons: tried, then the old piece came back 328; tried, then removed with no old piece back 314; situational (same item swapped in 3+ times) 238; cursed 23; negative enchantment 15.

Most-tried pieces that were not kept: water walking boots (55), speed boots (52), robe (40), helmet (37), mummy wrapping (35), mithril-coat (31), leather gloves (29), dwarvish cloak (28), cloak of protection (27), helm of brilliance (23).

## Special armor timing

Median turn a piece was first kept (games whose recording starts by turn 3000; n in brackets), with Dlvl and XL for all first-kept sightings.

| slot | piece | asc games (% of asc) | asc first kept T | asc Dlvl / XL | near games (%) | near first kept T | near Dlvl / XL |
|---|---|---|---|---|---|---|---|
| body | silver dragon scale mail | 74 (27%) | 22310 [12] | 10 / 17 | 61 (16%) | 5168 [12] | 9 / 12 |
| body | mithril-coat | 30 (11%) | 2424 [26] | 4 / 5 | 78 (20%) | 3097 [50] | 6 / 6 |
| body | gray dragon scale mail | 26 (10%) | 2832 [8] | 8 / 7 | 51 (13%) | 3670 [17] | 7 / 7 |
| body | leather armor | 9 (3%) | 825 [5] | 2 / 3 | 25 (7%) | 648 [10] | 2 / 2 |
| body | other dragon scale mail | 13 (5%) | 53399 [1] | 12 / 19 | 14 (4%) | 6457 [5] | 8 / 10 |
| body | ring mail | 8 (3%) | 548 [4] | 2 / 2 | 14 (4%) | 950 [7] | 3 / 3 |
| body | studded leather armor | 8 (3%) | 2168 [6] | 4 / 4 | 7 (2%) | 1459 [6] | 4 / 2 |
| body | splint mail | 5 (2%) | 1008 [2] | 2 / 4 | 9 (2%) | 1168 [4] | 4 / 4 |
| body | leather jacket | 5 (2%) | 801 [2] | 3 / 2 | 8 (2%) | - | None / None |
| body | banded mail | 3 (1%) | 5178 [3] | 2 / 4 | 9 (2%) | 2222 [6] | 5 / 6 |
| body | scale mail | 4 (1%) | 370 [3] | 2 / 1 | 6 (2%) | 2584 [3] | 4 / 7 |
| body | chain mail | 2 (1%) | 33 [1] | 1 / 1 | 6 (2%) | 1103 [5] | 3 / 3 |
| cloak | cloak of magic resistance | 68 (25%) | 15080 [10] | 12 / 18 | 87 (23%) | 5504 [14] | 9 / 13 |
| cloak | robe | 39 (14%) | 3784 [8] | 8 / 14 | 48 (13%) | 3194 [13] | 6 / 10 |
| cloak | cloak of protection | 23 (8%) | 2212 [8] | 6 / 10 | 40 (10%) | 2544 [9] | 8 / 10 |
| cloak | dwarvish cloak | 16 (6%) | 2300 [14] | 4 / 5 | 26 (7%) | 2919 [24] | 5 / 5 |
| cloak | cloak of displacement | 8 (3%) | 6130 [4] | 18 / 15 | 32 (8%) | 3373 [14] | 5 / 8 |
| cloak | elven cloak | 5 (2%) | 12307 [3] | 3 / 10 | 15 (4%) | 1422 [4] | 7 / 6 |
| cloak | mummy wrapping | 2 (1%) | 3926 [1] | 22 / 13 | 15 (4%) | 6486 [8] | 6 / 10 |
| cloak | cloak of invisibility | 5 (2%) | 6649 [4] | 9 / 7 | 10 (3%) | 6332 [6] | 4 / 8 |
| shirt | Hawaiian shirt | 75 (28%) | 46145 [9] | 6 / 19 | 47 (12%) | 20499 [5] | 11 / 12 |
| shirt | T-shirt | 31 (11%) | 41132 [4] | 12 / 20 | 8 (2%) | - | None / None |
| helm | dwarvish iron helm | 34 (12%) | 2193 [28] | 5 / 6 | 55 (14%) | 2429 [30] | 6 / 6 |
| helm | elven leather helm | 42 (15%) | 14787 [7] | 8 / 12 | 46 (12%) | 5119 [15] | 7 / 9 |
| helm | helm of brilliance | 46 (17%) | 35374 [4] | 12 / 25 | 37 (10%) | 26553 [6] | 6 / 17 |
| helm | orcish helm | 12 (4%) | 776 [10] | 3 / 2 | 35 (9%) | 1397 [16] | 3 / 4 |
| helm | iron skull cap | 16 (6%) | 538 [13] | 2 / 1 | 24 (6%) | 1032 [18] | 4 / 3 |
| helm | helmet | 11 (4%) | 1986 [7] | 5 / 4 | 25 (7%) | 1828 [15] | 5 / 5 |
| helm | helm of telepathy | 4 (1%) | 34033 [1] | 23 / 13 | 10 (3%) | 4147 [2] | 16 / 12 |
| helm | fedora | 7 (3%) | - | None / None | 6 (2%) | 2544 [1] | 4 / 4 |
| helm | leather hat | 1 (0%) | 9655 [1] | 6 / 7 | 10 (3%) | 6992 [6] | 8 / 10 |
| helm | helm of caution | 1 (0%) | - | 12 / 20 | 10 (3%) | 2074 [2] | 10 / 8 |
| helm | cornuthaum | 2 (1%) | 30292 [1] | 22 / 20 | 7 (2%) | 1274 [3] | 3 / 6 |
| gloves | gauntlets of power | 54 (20%) | 3169 [14] | 6 / 10 | 82 (21%) | 2535 [21] | 6 / 6 |
| gloves | leather gloves | 49 (18%) | 8050 [15] | 7 / 10 | 72 (19%) | 5012 [20] | 7 / 9 |
| gloves | gauntlets of dexterity | 34 (12%) | 35472 [2] | 23 / 24 | 36 (9%) | 7030 [12] | 7 / 10 |
| gloves | padded gloves | 4 (1%) | 6450 [4] | 7 / 8 | 4 (1%) | 1919 [2] | 4 / 6 |
| boots | speed boots | 101 (37%) | 5333 [18] | 12 / 17 | 101 (26%) | 2148 [28] | 6 / 7 |
| boots | iron shoes | 17 (6%) | 1786 [14] | 5 / 6 | 35 (9%) | 2438 [28] | 4 / 5 |
| boots | water walking boots | 15 (6%) | 24384 [4] | 13 / 15 | 27 (7%) | 10548 [3] | 25 / 14 |
| boots | hard shoes | 14 (5%) | 2191 [14] | 4 / 4 | 22 (6%) | 2065 [21] | 5 / 5 |
| boots | elven boots | 7 (3%) | 1646 [3] | 6 / 8 | 16 (4%) | 4872 [10] | 5 / 9 |
| boots | jumping boots | 7 (3%) | 984 [3] | 3 / 9 | 16 (4%) | 6934 [7] | 12 / 12 |
| boots | kicking boots | 2 (1%) | 14430 [2] | 6 / 11 | 12 (3%) | 9164 [6] | 6 / 10 |
| boots | high boots | 2 (1%) | 2238 [1] | 6 / 6 | 12 (3%) | 1332 [4] | 4 / 6 |
| shield | small shield | 27 (10%) | 10680 [11] | 5 / 10 | 75 (20%) | 2500 [10] | 5 / 8 |
| shield | shield of reflection | 21 (8%) | 18921 [3] | 25 / 18 | 24 (6%) | 3701 [6] | 7 / 8 |
| shield | wooden shield | 10 (4%) | 4267 [8] | 7 / 6 | 10 (3%) | 3016 [10] | 6 / 5 |
| shield | shield of drain resistance | 8 (3%) | - | 21 / 24 | 5 (1%) | 5802 [2] | 13 / 10 |
| shield | shield of shock resistance | 3 (1%) | 28754 [2] | 14 / 14 | 6 (2%) | 8184 [2] | 7 / 8 |

## Exchanges (kept piece replaced by kept piece)

**body**: mithril-coat to silver dragon scale mail (10, 5 asc); ring mail to mithril-coat (8, 5 asc); leather armor to mithril-coat (7, 0 asc); chain mail to mithril-coat (7, 2 asc); leather jacket to mithril-coat (5, 0 asc); mithril-coat to gray dragon scale mail (5, 1 asc); scale mail to mithril-coat (4, 1 asc); leather armor to silver dragon scale mail (4, 1 asc)

**cloak**: cloak of magic resistance to robe (8, 4 asc); cloak of protection to cloak of magic resistance (5, 4 asc); robe to cloak of magic resistance (4, 3 asc); cloak of magic resistance to cloak of protection (4, 1 asc); robe to cloak of displacement (4, 1 asc); dwarvish cloak to mummy wrapping (3, 0 asc); dwarvish cloak to cloak of displacement (3, 1 asc); mummy wrapping to cloak of magic resistance (3, 0 asc)

**shirt**: Hawaiian shirt to T-shirt (1, 1 asc)

**helm**: iron skull cap to dwarvish iron helm (8, 3 asc); orcish helm to dwarvish iron helm (6, 3 asc); helmet to dwarvish iron helm (5, 3 asc); dwarvish iron helm to elven leather helm (4, 2 asc); dwarvish iron helm to leather hat (4, 1 asc); helmet to elven leather helm (4, 2 asc); dwarvish iron helm to helm of brilliance (4, 2 asc); orcish helm to elven leather helm (4, 2 asc)

**gloves**: leather gloves to gauntlets of power (7, 4 asc); leather gloves to gauntlets of dexterity (7, 2 asc); fencing gloves to gauntlets of power (3, 0 asc); gauntlets of power to gauntlets of dexterity (2, 2 asc); padded gloves to leather gloves (2, 1 asc); gauntlets of power to fencing gloves (1, 1 asc); gloves called leather to gloves called dex? (1, 0 asc); gauntlets of power to leather gloves (1, 0 asc)

**boots**: water walking boots to speed boots (14, 11 asc); speed boots to water walking boots (11, 7 asc); iron shoes to speed boots (6, 3 asc); hard shoes to speed boots (5, 1 asc); iron shoes to elven boots (5, 0 asc); iron shoes to water walking boots (4, 4 asc); elven boots to speed boots (3, 2 asc); elven boots to water walking boots (3, 2 asc)

**shield**: small shield to shield of reflection (8, 5 asc); wooden shield to elven shield (3, 1 asc); small shield to wooden shield (3, 0 asc); small shield to shield of shock resistance (2, 2 asc); shield of reflection to small shield (2, 2 asc); wooden shield to small shield (2, 1 asc); shield called shock/drain to polished silver shield (1, 1 asc); polished silver shield to shield called drain (1, 1 asc)

Direction of the commonest pairs (forward count / reverse count):

- boots: water walking boots to speed boots 14 / 11
- cloak: robe to cloak of magic resistance 4 / 8
- body: mithril-coat to silver dragon scale mail 10 / 0
- shield: small shield to shield of reflection 8 / 2
- cloak: cloak of protection to cloak of magic resistance 5 / 4
- body: ring mail to mithril-coat 8 / 0
- helm: dwarvish iron helm to helmet 3 / 5
- helm: iron skull cap to dwarvish iron helm 8 / 0
- gloves: leather gloves to gauntlets of power 7 / 1
- body: leather armor to mithril-coat 7 / 0
- body: chain mail to mithril-coat 7 / 0
- helm: orcish helm to dwarvish iron helm 6 / 1
- gloves: leather gloves to gauntlets of dexterity 7 / 0
- cloak: robe to cloak of displacement 4 / 2
- cloak: mummy wrapping to cloak of magic resistance 3 / 3
- boots: iron shoes to speed boots 6 / 0

## What is worn by stage (ascenders)

**body**: T 0-1000: (none seen worn) 45, leather armor 8, ring mail 7 (of 89) | T 1000-3000: (none seen worn) 29, mithril-coat 14, leather armor 8 (of 88) | T 3000-8000: (none seen worn) 32, mithril-coat 20, gray dragon scale mail 6 (of 79) | T 8000-20000: (none seen worn) 14, mithril-coat 11, gray dragon scale mail 5 (of 46) | T 20000-40000: silver dragon scale mail 20, (none seen worn) 13, gray dragon scale mail 11 (of 56) | T 40000-400000: silver dragon scale mail 73, (none seen worn) 28, gray dragon scale mail 19 (of 137)

**cloak**: T 0-1000: (none seen worn) 64, cloak of magic resistance 12, robe 8 (of 89) | T 1000-3000: (none seen worn) 39, cloak of magic resistance 15, dwarvish cloak 15 (of 88) | T 3000-8000: (none seen worn) 31, cloak of magic resistance 12, dwarvish cloak 9 (of 79) | T 8000-20000: (none seen worn) 16, cloak of magic resistance 9, cloak of protection 6 (of 46) | T 20000-40000: (none seen worn) 16, cloak of magic resistance 15, cloak of protection 12 (of 56) | T 40000-400000: cloak of magic resistance 62, robe 29, (none seen worn) 27 (of 137)

**boots**: T 0-1000: (none seen worn) 77, hiking boots 2, speed boots 2 (of 89) | T 1000-3000: (none seen worn) 35, iron shoes 12, hard shoes 11 (of 88) | T 3000-8000: (none seen worn) 28, iron shoes 13, speed boots 11 (of 79) | T 8000-20000: (none seen worn) 13, speed boots 10, iron shoes 6 (of 46) | T 20000-40000: speed boots 27, (none seen worn) 13, jumping boots 5 (of 56) | T 40000-400000: speed boots 94, (none seen worn) 24, water walking boots 9 (of 137)

**gloves**: T 0-1000: (none seen worn) 75, leather gloves 10, gauntlets of power 2 (of 89) | T 1000-3000: (none seen worn) 60, leather gloves 14, gauntlets of power 8 (of 88) | T 3000-8000: (none seen worn) 48, leather gloves 12, gauntlets of power 10 (of 79) | T 8000-20000: (none seen worn) 20, leather gloves 15, gauntlets of power 6 (of 46) | T 20000-40000: leather gloves 16, gauntlets of power 14, (none seen worn) 14 (of 56) | T 40000-400000: gauntlets of power 46, gauntlets of dexterity 40, (none seen worn) 28 (of 137)

**helm**: T 0-1000: (none seen worn) 54, iron skull cap 13, orcish helm 6 (of 89) | T 1000-3000: (none seen worn) 38, dwarvish iron helm 19, iron skull cap 10 (of 88) | T 3000-8000: (none seen worn) 35, dwarvish iron helm 21, iron skull cap 7 (of 79) | T 8000-20000: (none seen worn) 15, dwarvish iron helm 10, orcish helm 5 (of 46) | T 20000-40000: (none seen worn) 19, elven leather helm 16, helm of brilliance 10 (of 56) | T 40000-400000: helm of brilliance 53, elven leather helm 37, (none seen worn) 33 (of 137)

**shield**: T 0-1000: (none seen worn) 72, small shield 16, wooden shield {buy 67} 1 (of 89) | T 1000-3000: (none seen worn) 68, small shield 13, wooden shield 2 (of 88) | T 3000-8000: (none seen worn) 52, small shield 14, wooden shield 6 (of 79) | T 8000-20000: (none seen worn) 22, small shield 11, shield of reflection 3 (of 46) | T 20000-40000: (none seen worn) 33, shield of reflection 11, small shield 6 (of 56) | T 40000-400000: (none seen worn) 98, shield of reflection 14, small shield 7 (of 137)

## Weapons

Exchanges of kept weapons: quarterstaff to Magicbane (19, 6 asc); spear to Mjollnir (7, 1 asc); daggers to dagger (5, 4 asc); dagger to daggers (5, 4 asc); katana to Snickersnee (5, 2 asc); Stormbringer to silver saber (5, 5 asc); silver saber to Stormbringer (5, 5 asc); long sword to Excalibur (4, 2 asc); dwarvish spear to Mjollnir (4, 0 asc); Fire Brand to Stormbringer (3, 3 asc); bullwhip to curved sword (3, 1 asc); mace to Demonbane (3, 2 asc).

Weapons kept by ascenders: silver saber 29, Magicbane 29, quarterstaff 17, katana 13, Mjollnir 12, Vorpal Blade 11, Excalibur 10, Stormbringer 10, Staff of Aesculapius 10, long sword 9, Demonbane 8, battle-axe 7.

## Enchantment strategy

End of game (dumplogs), worn pieces by slot, share of pieces at each level:

| slot | asc worn | asc mean | asc <=+2 / +3 / +4 / >=+5 | near worn | near mean | near <=+2 / +3 / +4 / >=+5 |
|---|---|---|---|---|---|---|
| body | 96% | 3.83 | 4 / 8 / 88 / 1 | 82% | 2.54 | 44 / 15 / 39 / 2 |
| cloak | 99% | 3.68 | 8 / 12 / 78 / 2 | 88% | 2.17 | 50 / 16 / 34 / 1 |
| shirt | 90% | 4.3 | 2 / 3 / 57 / 37 | 43% | 3.69 | 14 / 10 / 52 / 25 |
| helm | 90% | 4.39 | 10 / 7 / 50 / 33 | 85% | 2.52 | 47 / 12 / 27 / 14 |
| gloves | 98% | 3.78 | 7 / 9 / 80 / 5 | 87% | 2.3 | 49 / 15 / 34 / 2 |
| boots | 99% | 3.7 | 7 / 11 / 81 / 1 | 85% | 1.99 | 55 / 13 / 31 / 1 |
| shield | 32% | 3.65 | 10 / 15 / 69 / 7 | 38% | 1.89 | 55 / 22 / 20 / 3 |

All worn pieces: asc mean +3.92, 85% at +4 or more, median total 24; near mean +2.39, 39% at +4 or more, median total 13. Near-ascenders who reached Dlvl 40+ (212 games): mean +3.32, 63% at +4 or more. Rust/fire/corrode/rot-proof: 59% of asc pieces, 34% near; greased 21% / 12%.

Wielded weapon at the end: asc mean +6.23 (n 337), shares <=+2 / +3-4 / +5-6 / >=+7 = {'le2': 3, '3-4': 2, '5-6': 52, 'ge7': 43}; near mean +4.48, {'le2': 22, '3-4': 18, '5-6': 39, 'ge7': 20}.

**asc reads seen** (272 games with snapshots): enchant armor 116 in 31 games, enchant weapon 173, confused (erodeproofing) 54 in 22 games, cursed-style (black) 1. Targets [['cloak', 34], ['gloves', 17], ['helm', 16], ['boots', 14], ['body', 14], ['shirt', 12], ['shield', 8], ['?', 1]]. Pieces worn at read [[0, 11], [1, 71], [2, 7], [3, 6], [4, 7], [5, 3], [6, 7], [7, 4]]; take-off in the 200 turns before [107, 116]; identified enchant-armor stack BUC {'blessed': 48, 'uncursed': 3}; dipped in holy water in the 600 turns before [36, 116]. Median turn / Dlvl / XL of armor reads 43762.0 / 11 / 18.0, weapon reads 42588 / 10 / 18.

Armor read sequences (start level to end level, reads): start [[0, 14], [1, 4], [2, 9], [3, 7]] end [[1, 2], [2, 6], [3, 7], [4, 15], [5, 2], [6, 2]] reads per sequence [[1, 25], [2, 5], [3, 4]]. Weapon: start [[0, 3], [1, 7], [2, 1], [3, 4], [4, 1], [5, 5], [6, 1]] end [[1, 2], [2, 4], [3, 3], [4, 1], [5, 2], [6, 4], [7, 6]].

Holy-water dips (1374 in 133 games): potion 485, other scroll 231, weapon/other 123, ring/amulet 116, tool 63, scroll of remove curse 63, scroll of enchant armor 55, scroll of enchant weapon 52, stone/gem 44, container 39.

**near reads seen** (382 games with snapshots): enchant armor 105 in 40 games, enchant weapon 118, confused (erodeproofing) 11 in 9 games, cursed-style (black) 6. Targets [['cloak', 35], ['gloves', 21], ['helm', 18], ['boots', 15], ['body', 11], ['shirt', 3], ['shield', 2]]. Pieces worn at read [[0, 7], [1, 59], [2, 15], [3, 7], [4, 8], [5, 4], [6, 2], [7, 2]]; take-off in the 200 turns before [93, 104]; identified enchant-armor stack BUC {'blessed': 34, 'uncursed': 8, 'unknown': 1}; dipped in holy water in the 600 turns before [51, 104]. Median turn / Dlvl / XL of armor reads 23416 / 8.0 / 12, weapon reads 10742.5 / 6.5 / 10.0.

Armor read sequences (start level to end level, reads): start [[-3, 1], [0, 21], [1, 6], [2, 5], [3, 4], [5, 1]] end [[0, 1], [1, 8], [2, 3], [3, 9], [4, 14], [5, 1], [6, 2]] reads per sequence [[1, 28], [2, 9], [3, 1]]. Weapon: start [[0, 5], [1, 5], [3, 1], [4, 2]] end [[1, 1], [2, 5], [3, 2], [5, 2], [6, 3]].

Holy-water dips (624 in 128 games): potion 183, other scroll 138, tool 42, scroll of enchant armor 40, stone/gem 33, unicorn horn 32, scroll of enchant weapon 30, weapon/other 27, container 26, spellbook 25.

Over-enchant losses seen: armor 4, weapons 3.
