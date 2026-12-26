# Armor ledger and enchantment strategy

Built from screen snapshots of ascender and near-ascender ttyrecs (`tools/armor_screens.py`, `armor_ledger.py`, `armor_analyze.py`, `armor_enchant_analyze.py`) and dumplogs (`armor_end.py`). Item names and enchantments are read from inventory lists on screen, so wear and take-off times resolve to a few turns. Messages checked against do_wear.c, read.c, wield.c.

## Coverage

| | ascenders | near-ascenders |
|---|---|---|
| games with a recording | 277 | 431 |
| with inventory snapshots | 261 | 408 |
| recording starts by turn 300 | 97 | 127 |
| recording starts by turn 3000 | 126 | 193 |
| recording reaches the last 10% of the game | 138 | 227 |
| median snapshots per game | 64 | 28 |
| median turns covered | 3118 | 2116 |

Times below come from games whose recording starts by turn 3000 unless marked otherwise; later-starting recordings give "first seen" times that run late.

## Kept and tried

A piece is kept if it stays worn 300 turns or more (temporary removals do not end the stint). A try-on is a piece gone again within 300 turns. Stints seen once with no end in view are unknown.

| slot | kept (asc / near) | try-ons (asc / near) | unknown (asc / near) |
|---|---|---|---|
| body | 137 / 210 | 108 / 107 | 36 / 30 |
| cloak | 166 / 236 | 171 / 169 | 57 / 44 |
| shirt | 29 / 14 | 20 / 0 | 15 / 7 |
| helm | 150 / 208 | 115 / 100 | 47 / 33 |
| gloves | 91 / 126 | 85 / 59 | 33 / 23 |
| boots | 235 / 256 | 225 / 147 | 61 / 47 |
| shield | 70 / 74 | 78 / 56 | 37 / 18 |

Of 3930 put-ons, 1440 were try-ons (37%). Reasons: situational (same item swapped in 3+ times) 603; tried, then the old piece came back 420; tried, then removed with no old piece back 385; cursed 16; negative enchantment 16.

Most-tried pieces that were not kept: water walking boots (89), speed boots (79), robe (74), gauntlets of power (66), mithril-coat (60), cloak of protection (51), cloak of magic resistance (41), helmet (39), helm of brilliance (38), mummy wrapping (38).

## Special armor timing

Median turn a piece was first kept (games whose recording starts by turn 3000; n in brackets), with Dlvl and XL for all first-kept sightings.

| slot | piece | asc games (% of asc) | asc first kept T | asc Dlvl / XL | near games (%) | near first kept T | near Dlvl / XL |
|---|---|---|---|---|---|---|---|
| body | silver dragon scale mail | 75 (29%) | 22170 [13] | 8 / 14 | 58 (14%) | 5168 [14] | 9 / 12 |
| body | mithril-coat | 31 (12%) | 2556 [30] | 4 / 6 | 83 (20%) | 3036 [56] | 6 / 7 |
| body | gray dragon scale mail | 30 (11%) | 3334 [9] | 8 / 9 | 53 (13%) | 3671 [19] | 6 / 7 |
| body | leather armor | 10 (4%) | 783 [6] | 2 / 2 | 29 (7%) | 682 [14] | 2 / 3 |
| body | ring mail | 11 (4%) | 142 [3] | 1 / 1 | 16 (4%) | 815 [7] | 3 / 3 |
| body | other dragon scale mail | 11 (4%) | 56045 [2] | 8 / 20 | 14 (3%) | 5749 [5] | 8 / 10 |
| body | studded leather armor | 11 (4%) | 2168 [10] | 4 / 4 | 10 (2%) | 1463 [9] | 3 / 2 |
| body | splint mail | 8 (3%) | 297 [1] | 1 / 1 | 11 (3%) | 802 [3] | 4 / 3 |
| body | leather jacket | 5 (2%) | 801 [2] | 3 / 2 | 11 (3%) | - | None / None |
| body | scale mail | 5 (2%) | 370 [5] | 2 / 1 | 8 (2%) | 2360 [6] | 4 / 6 |
| body | banded mail | 3 (1%) | 5178 [3] | 2 / 4 | 10 (2%) | 1773 [9] | 4 / 4 |
| body | chain mail | 3 (1%) | 54 [2] | 1 / 1 | 9 (2%) | 991 [8] | 4 / 2 |
| cloak | cloak of magic resistance | 72 (28%) | 11553 [11] | 9 / 19 | 96 (24%) | 4714 [17] | 11 / 13 |
| cloak | robe | 38 (15%) | 3646 [8] | 8 / 14 | 53 (13%) | 3194 [17] | 6 / 9 |
| cloak | cloak of protection | 26 (10%) | 4529 [10] | 9 / 11 | 44 (11%) | 2472 [14] | 8 / 10 |
| cloak | dwarvish cloak | 17 (7%) | 2312 [17] | 4 / 5 | 31 (8%) | 3266 [29] | 5 / 5 |
| cloak | cloak of displacement | 9 (3%) | 3678 [5] | 9 / 12 | 36 (9%) | 4206 [18] | 5 / 8 |
| cloak | elven cloak | 6 (2%) | 12101 [3] | 4 / 8 | 18 (4%) | 1446 [6] | 7 / 6 |
| cloak | cloak of invisibility | 5 (2%) | 3469 [5] | 6 / 6 | 13 (3%) | 4450 [8] | 5 / 8 |
| cloak | mummy wrapping | 2 (1%) | 3925 [1] | 22 / 13 | 14 (3%) | 6651 [9] | 6 / 9 |
| cloak | apron | 3 (1%) | 1147 [3] | 4 / 2 | 7 (2%) | 2196 [6] | 5 / 5 |
| shirt | Hawaiian shirt | 75 (29%) | 46145 [9] | 6 / 20 | 52 (13%) | 16982 [6] | 11 / 12 |
| shirt | T-shirt | 28 (11%) | 41132 [4] | 12 / 20 | 8 (2%) | - | None / None |
| helm | dwarvish iron helm | 33 (13%) | 1883 [27] | 5 / 5 | 60 (15%) | 2370 [34] | 6 / 6 |
| helm | elven leather helm | 41 (16%) | 14898 [10] | 8 / 12 | 47 (12%) | 4880 [16] | 7 / 9 |
| helm | helm of brilliance | 44 (17%) | 38572 [5] | 14 / 20 | 38 (9%) | 26553 [6] | 22 / 17 |
| helm | orcish helm | 18 (7%) | 605 [15] | 3 / 1 | 42 (10%) | 1486 [26] | 4 / 4 |
| helm | iron skull cap | 20 (8%) | 514 [19] | 2 / 1 | 30 (7%) | 1032 [26] | 3 / 3 |
| helm | helmet | 12 (5%) | 2562 [8] | 6 / 5 | 26 (6%) | 1636 [17] | 4 / 5 |
| helm | helm of telepathy | 6 (2%) | 21044 [2] | 14 / 11 | 14 (3%) | 4147 [4] | 3 / 8 |
| helm | fedora | 7 (3%) | - | None / None | 10 (2%) | 2558 [2] | 4 / 4 |
| helm | helm of caution | 2 (1%) | - | 19 / 20 | 10 (2%) | 2326 [3] | 6 / 8 |
| helm | leather hat | 1 (0%) | 9655 [1] | 6 / 7 | 10 (2%) | 6992 [6] | 8 / 10 |
| helm | cornuthaum | 2 (1%) | 30292 [1] | 26 / 20 | 7 (2%) | 1274 [3] | 3 / 4 |
| gloves | gauntlets of power | 58 (22%) | 2809 [15] | 8 / 9 | 90 (22%) | 1956 [30] | 5 / 6 |
| gloves | leather gloves | 50 (19%) | 9662 [20] | 6 / 10 | 85 (21%) | 5161 [29] | 7 / 9 |
| gloves | gauntlets of dexterity | 37 (14%) | 35472 [2] | 14 / 25 | 40 (10%) | 6708 [13] | 7 / 10 |
| gloves | padded gloves | 4 (2%) | 6450 [4] | 7 / 8 | 4 (1%) | 1637 [2] | 4 / 6 |
| boots | speed boots | 107 (41%) | 5687 [23] | 12 / 15 | 109 (27%) | 1770 [36] | 5 / 5 |
| boots | iron shoes | 21 (8%) | 1786 [20] | 4 / 5 | 44 (11%) | 2357 [36] | 5 / 5 |
| boots | water walking boots | 17 (7%) | 23660 [7] | 12 / 15 | 29 (7%) | 6550 [5] | 24 / 14 |
| boots | hard shoes | 16 (6%) | 2322 [16] | 4 / 4 | 26 (6%) | 1850 [25] | 5 / 4 |
| boots | elven boots | 9 (3%) | 1646 [5] | 5 / 8 | 19 (5%) | 2618 [12] | 4 / 6 |
| boots | jumping boots | 7 (3%) | 4520 [4] | 4 / 9 | 18 (4%) | 6934 [7] | 15 / 12 |
| boots | high boots | 3 (1%) | 2854 [2] | 6 / 6 | 13 (3%) | 1654 [5] | 5 / 6 |
| boots | kicking boots | 3 (1%) | 4255 [3] | 3 / 7 | 12 (3%) | 9164 [8] | 6 / 10 |
| boots | low boots | 2 (1%) | 840 [2] | 4 / 4 | 6 (1%) | 1234 [6] | 3 / 4 |
| boots | walking shoes | 5 (2%) | 2852 [5] | 7 / 2 | 3 (1%) | 2723 [3] | 5 / 5 |
| shield | small shield | 27 (10%) | 7847 [10] | 5 / 10 | 84 (21%) | 2250 [8] | 4 / 10 |
| shield | shield of reflection | 21 (8%) | 16660 [4] | 25 / 18 | 27 (7%) | 3642 [7] | 8 / 10 |
| shield | wooden shield | 10 (4%) | 4267 [8] | 7 / 6 | 11 (3%) | 3497 [11] | 6 / 5 |
| shield | shield of drain resistance | 7 (3%) | - | 24 / 28 | 8 (2%) | 9058 [3] | 20 / 12 |
| shield | shield of shock resistance | 4 (2%) | 26885 [3] | 8 / 14 | 7 (2%) | 8176 [2] | 7 / 8 |
| shield | dwarvish roundshield | 2 (1%) | 7273 [2] | 7 / 8 | 7 (2%) | 1328 [3] | 4 / 5 |
| shield | elven shield | 3 (1%) | 8934 [2] | 4 / 8 | 6 (1%) | 4681 [4] | 8 / 7 |

## Exchanges (kept piece replaced by kept piece)

**body**: ring mail to mithril-coat (13, 8 asc); mithril-coat to silver dragon scale mail (10, 5 asc); chain mail to mithril-coat (8, 2 asc); leather armor to mithril-coat (7, 0 asc); mithril-coat to gray dragon scale mail (7, 2 asc); leather jacket to mithril-coat (6, 0 asc); scale mail to mithril-coat (6, 2 asc); studded leather armor to mithril-coat (5, 3 asc)

**cloak**: cloak of magic resistance to robe (7, 4 asc); cloak of protection to cloak of magic resistance (6, 4 asc); cloak of magic resistance to cloak of protection (5, 1 asc); dwarvish cloak to cloak of displacement (4, 1 asc); robe to cloak of displacement (4, 1 asc); robe to cloak of magic resistance (4, 3 asc); mummy wrapping to cloak of magic resistance (3, 0 asc); dwarvish cloak to mummy wrapping (3, 0 asc)

**shirt**: Hawaiian shirt to T-shirt (1, 1 asc)

**helm**: orcish helm to dwarvish iron helm (10, 5 asc); iron skull cap to dwarvish iron helm (9, 4 asc); fedora to iron skull cap (6, 3 asc); helmet to dwarvish iron helm (5, 3 asc); helmet to elven leather helm (4, 2 asc); dwarvish iron helm to leather hat (4, 1 asc); dwarvish iron helm to elven leather helm (4, 2 asc); dwarvish iron helm to helm of brilliance (4, 2 asc)

**gloves**: leather gloves to gauntlets of power (7, 4 asc); leather gloves to gauntlets of dexterity (7, 2 asc); fencing gloves to gauntlets of power (3, 0 asc); gauntlets of power to gauntlets of dexterity (3, 3 asc); padded gloves to leather gloves (2, 1 asc); padded gloves to gauntlets of power (1, 1 asc); old gloves to leather gloves (1, 1 asc); gloves called leather to gloves called dex? (1, 0 asc)

**boots**: water walking boots to speed boots (15, 12 asc); speed boots to water walking boots (12, 8 asc); iron shoes to speed boots (6, 3 asc); iron shoes to elven boots (6, 1 asc); hard shoes to speed boots (5, 1 asc); iron shoes to water walking boots (5, 5 asc); hard shoes to iron shoes (4, 1 asc); high boots to water walking boots (3, 0 asc)

**shield**: small shield to shield of reflection (10, 5 asc); shield of reflection to small shield (3, 2 asc); small shield to wooden shield (3, 0 asc); wooden shield to elven shield (3, 1 asc); wooden shield to small shield (2, 1 asc); small shield to shield of shock resistance (2, 2 asc); large round shield to wooden shield (1, 0 asc); Uruk-hai shield to small shield (1, 1 asc)

Direction of the commonest pairs (forward count / reverse count):

- boots: speed boots to water walking boots 12 / 15
- body: ring mail to mithril-coat 13 / 0
- shield: shield of reflection to small shield 3 / 10
- cloak: cloak of magic resistance to cloak of protection 5 / 6
- cloak: cloak of magic resistance to robe 7 / 4
- helm: orcish helm to dwarvish iron helm 10 / 1
- body: mithril-coat to silver dragon scale mail 10 / 0
- helm: iron skull cap to dwarvish iron helm 9 / 0
- body: chain mail to mithril-coat 8 / 0
- helm: helmet to dwarvish iron helm 5 / 3
- gloves: leather gloves to gauntlets of power 7 / 1
- body: leather armor to mithril-coat 7 / 0
- body: mithril-coat to gray dragon scale mail 7 / 0
- gloves: leather gloves to gauntlets of dexterity 7 / 0
- boots: iron shoes to elven boots 6 / 1
- body: leather jacket to mithril-coat 6 / 0

## What is worn by stage (ascenders)

**body**: T 0-1000: (none seen worn) 60, leather armor 10, ring mail 9 (of 111) | T 1000-3000: (none seen worn) 45, mithril-coat 13, leather armor 9 (of 108) | T 3000-8000: (none seen worn) 34, mithril-coat 20, leather armor 7 (of 84) | T 8000-20000: (none seen worn) 19, mithril-coat 13, gray dragon scale mail 7 (of 55) | T 20000-40000: silver dragon scale mail 19, gray dragon scale mail 11, (none seen worn) 11 (of 48) | T 40000-400000: silver dragon scale mail 58, (none seen worn) 36, gray dragon scale mail 20 (of 126)

**cloak**: T 0-1000: (none seen worn) 81, cloak of magic resistance 15, robe 8 (of 111) | T 1000-3000: (none seen worn) 57, cloak of magic resistance 15, dwarvish cloak 15 (of 108) | T 3000-8000: (none seen worn) 33, cloak of magic resistance 14, dwarvish cloak 11 (of 84) | T 8000-20000: (none seen worn) 21, cloak of magic resistance 9, cloak of protection 6 (of 55) | T 20000-40000: cloak of magic resistance 14, cloak of protection 13, (none seen worn) 9 (of 48) | T 40000-400000: cloak of magic resistance 52, (none seen worn) 33, robe 23 (of 126)

**boots**: T 0-1000: (none seen worn) 94, speed boots 5, hiking boots 3 (of 111) | T 1000-3000: (none seen worn) 52, iron shoes 16, hard shoes 11 (of 108) | T 3000-8000: (none seen worn) 26, iron shoes 17, speed boots 12 (of 84) | T 8000-20000: (none seen worn) 14, speed boots 11, iron shoes 9 (of 55) | T 20000-40000: speed boots 29, (none seen worn) 7, jumping boots 3 (of 48) | T 40000-400000: speed boots 79, (none seen worn) 30, water walking boots 8 (of 126)

**gloves**: T 0-1000: (none seen worn) 95, leather gloves 12, gauntlets of power 2 (of 111) | T 1000-3000: (none seen worn) 79, leather gloves 15, gauntlets of power 8 (of 108) | T 3000-8000: (none seen worn) 53, leather gloves 13, gauntlets of power 10 (of 84) | T 8000-20000: (none seen worn) 22, leather gloves 21, gauntlets of power 8 (of 55) | T 20000-40000: leather gloves 18, gauntlets of power 15, (none seen worn) 8 (of 48) | T 40000-400000: gauntlets of power 40, gauntlets of dexterity 34, (none seen worn) 33 (of 126)

**helm**: T 0-1000: (none seen worn) 72, iron skull cap 16, orcish helm 10 (of 111) | T 1000-3000: (none seen worn) 55, dwarvish iron helm 20, iron skull cap 10 (of 108) | T 3000-8000: (none seen worn) 35, dwarvish iron helm 24, iron skull cap 7 (of 84) | T 8000-20000: (none seen worn) 21, dwarvish iron helm 11, orcish helm 7 (of 55) | T 20000-40000: elven leather helm 14, (none seen worn) 13, helm of brilliance 9 (of 48) | T 40000-400000: helm of brilliance 41, (none seen worn) 41, elven leather helm 30 (of 126)

**shield**: T 0-1000: (none seen worn) 92, small shield 18, wooden shield {buy 67} 1 (of 111) | T 1000-3000: (none seen worn) 84, small shield 16, wooden shield 2 (of 108) | T 3000-8000: (none seen worn) 57, small shield 14, wooden shield 6 (of 84) | T 8000-20000: (none seen worn) 28, small shield 11, shield of reflection 4 (of 55) | T 20000-40000: (none seen worn) 27, shield of reflection 10, small shield 6 (of 48) | T 40000-400000: (none seen worn) 92, shield of reflection 12, shield of drain resistance 8 (of 126)

## Weapons

Exchanges of kept weapons: quarterstaff to Magicbane (23, 9 asc); spear to Mjollnir (11, 1 asc); long sword to Excalibur (7, 5 asc); katana to Snickersnee (7, 4 asc); silver saber to Stormbringer (7, 7 asc); Stormbringer to silver saber (6, 6 asc); dagger to daggers (5, 4 asc); daggers to dagger (5, 4 asc); dwarvish spear to Mjollnir (4, 0 asc); runed dagger to orcish bow (3, 3 asc); orcish bow to runed dagger (3, 3 asc); Excalibur to lance (3, 1 asc).

Weapons kept by ascenders: silver saber 36, Magicbane 28, quarterstaff 19, katana 16, Excalibur 14, dagger 12, long sword 11, Vorpal Blade 11, Stormbringer 9, Mjollnir 9, bullwhip 8, battle-axe 8.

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

**asc reads seen** (261 games with snapshots): enchant armor 721 in 78 games, enchant weapon 474, confused (erodeproofing) 132 in 36 games, cursed-style (black) 5. Targets [['cloak', 173], ['helm', 157], ['gloves', 110], ['boots', 110], ['body', 75], ['shirt', 46], ['shield', 41], ['?', 9]]. Pieces worn at read [[0, 233], [1, 200], [2, 95], [3, 57], [4, 16], [5, 62], [6, 23], [7, 3]]; take-off in the 200 turns before [681, 689]; identified enchant-armor stack BUC {'unknown': 4, 'blessed': 189, 'uncursed': 21, 'cursed': 1}; dipped in holy water in the 600 turns before [271, 689]. Median turn / Dlvl / XL of armor reads 46126 / 10 / 18, weapon reads 45457.5 / 10 / 17.0.

Armor read sequences (start level to end level, reads): start [[-1, 1], [0, 52], [1, 14], [2, 22], [3, 29], [4, 1]] end [[1, 9], [2, 14], [3, 31], [4, 55], [5, 7], [6, 3]] reads per sequence [[1, 89], [2, 19], [3, 7], [4, 2], [6, 1], [14, 1]]. Weapon: start [[-1, 1], [0, 3], [1, 8], [2, 3], [3, 5], [4, 1], [5, 9], [6, 1]] end [[1, 3], [2, 4], [3, 5], [4, 3], [5, 2], [6, 8], [7, 6]].

Holy-water dips (3400 in 163 games): potion 1130, other scroll 485, weapon/other 396, ring/amulet 366, tool 159, scroll of enchant weapon 131, scroll of enchant armor 124, scroll of remove curse 100, stone/gem 96, wand 91.

**near reads seen** (408 games with snapshots): enchant armor 403 in 91 games, enchant weapon 242, confused (erodeproofing) 73 in 17 games, cursed-style (black) 8. Targets [['gloves', 80], ['cloak', 77], ['helm', 73], ['boots', 65], ['body', 53], ['shirt', 41], ['shield', 13], ['?', 1]]. Pieces worn at read [[0, 116], [1, 122], [2, 39], [3, 23], [4, 25], [5, 12], [6, 11], [7, 2]]; take-off in the 200 turns before [320, 350]; identified enchant-armor stack BUC {'blessed': 68, 'uncursed': 24, 'unknown': 9}; dipped in holy water in the 600 turns before [166, 350]. Median turn / Dlvl / XL of armor reads 21547 / 10.5 / 13, weapon reads 18493.0 / 7.0 / 12.0.

Armor read sequences (start level to end level, reads): start [[-3, 2], [-2, 1], [-1, 2], [0, 52], [1, 19], [2, 13], [3, 10], [5, 1]] end [[0, 4], [1, 17], [2, 22], [3, 27], [4, 25], [5, 3], [6, 2]] reads per sequence [[1, 77], [2, 20], [3, 3]]. Weapon: start [[0, 8], [1, 11], [2, 1], [3, 2], [4, 2], [5, 1]] end [[1, 2], [2, 9], [3, 4], [4, 2], [5, 4], [6, 3], [7, 1]].

Holy-water dips (1176 in 151 games): potion 312, other scroll 299, scroll of enchant armor 80, scroll of enchant weapon 67, weapon/other 64, stone/gem 61, tool 60, ring/amulet 56, container 50, unicorn horn 37.

Over-enchant losses seen: armor 13, weapons 3.
