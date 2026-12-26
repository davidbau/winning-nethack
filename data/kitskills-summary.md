# Resistances, intrinsics and skills: when ascenders get them

Built from 794 recorded games (334 ascenders, 460 near-ascenders; message tables from replayed ttyrecs, inventory screens, `data/kitskills-*.json`) and 953 dumplogs (383 ascenders, 570 near-ascenders with a Final Attributes block). Scripts: `tools/kitskills_scan.py`, `kitskills_wear.py`, `kitskills_dump.py`, `kitskills_analyze_a.py`, `kitskills_analyze_b.py`, `kitskills_report.py`. Raw scans are in `~/nao/events/kitskills/` on quadro. Everything from recordings is a lower bound: most ascender recordings start late, so "from the start" below means games whose first piece starts by turn 300 (142 ascender and 207 near-ascender games), and even those have gaps. End-state numbers (dumplogs) are complete for the games they cover.

## The first intrinsic (answer first)

The first intrinsic an ascender gains from anything but its role is **telepathy from a floating eye corpse**, in about two games out of three where any gain is seen.

From-start games, intrinsic gains seen from eating, potions or armor (role-granted gains at an experience level are separate, below):

| | ascenders | near-ascenders |
|---|---|---|
| games from the start | 142 | 207 |
| games where a non-role intrinsic gain shows | 39 (28%) | 84 (41%) |
| median turn of the first gain (interquartile range) | 4,259 (3,053 to 6,727); 90% interval for the median 3,579 to 5,645 | 2,934 (1,477 to 5,373); 2,310 to 3,716 |
| median XL / Dlvl at the first gain | XL 6, Dlvl 5 | XL 5, Dlvl 5 |
| seen by turn 5,000 | 22 of 142 games | 61 of 207 |
| first gain is telepathy | 20 of 39 | 43 of 84 |
| first gain is poison resistance by eating | 9 | 14 |
| first gain is the speed potion or wand (intrinsic speed) | 4 | 14 |
| other (cold, fire, disintegration, teleport control, blue dragon armor) | 6 | 13 |
| source: corpse / tin or glob / potion or wand / worn armor | 27 / 4 / 4 / 2 | 52 / 13 / 12 / 2 |

All recordings (lower bound on who gets what): first gain is telepathy 22 of 59 ascender games and 43 of 104 near-ascender games.

Corpses behind the first gain (all pieces, first gain per intrinsic): telepathy is the floating eye in 24 of 27 ascender games and 45 of 50 near-ascender games (the rest are a tin of floating eye or a mind flayer). Poison resistance: cave spider, violet fungus, white unicorn, killer bee, quivering blob and shrieker, each a few games. Cold: winter wolf (cub), blue jelly, frost giant, yeti, ice troll, gelatinous cube. Fire: fire ant, red naga, flesh golem, gelatinous cube. Shock: gelatinous cube, blue dragon (tin), flesh golem, storm giant. Sleep: elves (Grey-elf, green-elf, woodland-elf) and an orange dragon. Disintegration: black dragon in 10 of 12 gains. Teleport control: tengu. Teleportitis: tengu, water nymph, leprechaun.

**Order in which the intrinsics arrive** (median turn of the first observed gain, from-start games; ascenders / near-ascenders; the number of games is small for everything past poison):

| intrinsic | n asc / near | median turn asc / near | median XL asc / near |
|---|---|---|---|
| telepathy | 25 / 50 | 4,259 / 2,429 | 6 / 5 |
| poison resistance (eating) | 20 / 32 | 6,752 / 5,638 | 7 / 7 |
| cold resistance | 9 / 11 | 10,137 / 7,431 | 9 / 9 |
| sleep resistance | 5 / 9 | 14,006 / 9,300 | 10 / 9 |
| fire resistance | 5 / 6 | 21,893 / 10,126 | 13 / 8 |
| shock resistance | 4 / 5 | 23,815 / 5,876 | 12.5 / 9 |
| disintegration resistance | 5 / 2 | 30,238 / 33,772 | 15 / 14 |
| teleport control (eating) | 2 / 3 | 15,490 / 24,189 | 10.5 / 14 |

The most common first-two sequence is telepathy then poison resistance (20 games), then poison then telepathy (7), telepathy then cold (5), speed potion then telepathy (4). Ascenders and near-ascenders get the cheap eating intrinsics at about the same stage; the disintegration gain (black dragon) comes late for both.

**Role-granted gains** (messages at experience levels, `attrib.c` role tables, separated from the eaten gains): "You feel stealthy!" is the first role gain in 22 of 53 ascender games with a role gain and 54 of 82 near-ascender games (median turn 1,398 and 939, XL 3: it is the Valkyrie's XL 3 gain). "You feel quick!" follows in 7 and 10 games (median turn 3,549 and 3,376, XL 7): the XL 7 speed gain belongs to Barbarian, Caveman, Knight and Valkyrie (Archeologist gets it at XL 10; Monk and Samurai start Fast). Warning ("sensitive") comes at XL 15 for Caveman, Healer, Priest and Wizard (Monk XL 7). Wizards and Monks get teleport control at XL 17 (the end-state teleport control is 85% of ascender casters against 32% of fighters). Priests get fire resistance at XL 20, Tourists poison resistance at XL 20, Monks poison resistance at XL 3 and fire, cold and shock at XL 11, 13 and 15.

**First worn resistance item** (inventory screens; Wizard's starting cloak of magic resistance excluded; from-start games only for timing): median turn 4,842 for ascenders (interquartile range 2,268 to 10,236; 45 of 142 games show one) and 3,581 for near-ascenders (1,727 to 7,779; 79 of 207). The first piece is **speed boots** in 20 of 45 ascender games and 29 of 79 near-ascender games, then gray or silver dragon scale mail (5 and 5, 12 and 8), amulet of reflection, ring of see invisible, amulet of life saving. Over all recordings (late-starting, so later times) the first worn piece is a cloak of magic resistance in 42 of 189 ascender games, an amulet of life saving 41, amulet of reflection 27, speed boots 23, ring of free action 18, silver DSM 15, gray DSM 13.

## What verified in the C source (5.0)

- Corpse gains and their messages (`eat.c`, `givit`): fire "You feel a momentary chill.", sleep "You feel wide awake.", cold "You feel full of hot air.", disintegration "You feel very firm.", shock "Your health currently feels amplified!", poison "You feel healthy." ("especially healthy" if already resistant), teleportitis "You feel very jumpy.", teleport control "You feel in control of yourself.", telepathy "You feel a strange mental acuity." Role gains (`attrib.c`, `adjabil`) print "You feel <word>!" with an exclamation mark (quick, stealthy, sensitive for warning, perceptive for searching, controlled for teleport control, healthy or hardy, cool, warm, insulated): the exclamation mark separates them from the eaten gains.
- Speed: speed boots "You feel yourself speed up" (and "a bit more" when already Fast), a non-cursed potion of speed gives intrinsic Fast with "Your quickness feels very natural." (`potion.c`). **New in 5.0: blue dragon scale mail and scales give speed** ("You speed up.") in addition to shock resistance, and black dragon armor adds drain resistance to disintegration resistance (`do_wear.c dragon_armor_handling`). Gray gives magic resistance, silver reflection, red fire, white cold, orange sleep, green poison, yellow acid (`objects.h`). Gold has no property.
- Skill messages: "You feel more confident in your <weapon> skills." means a skill can be advanced; "You are now <level> skilled in <skill>." after the advance (`weapon.c`); at the end the attribute list says "could have enhanced" for an unspent skill (`insight.c`).
- Skill caps per role come from the `Skill_*` tables in `u_init.c` (parsed into `data/kitskills-b.json`, key `caps`): Valkyrie: long sword, axe, dagger, hammer, spear, two-handed sword Expert, two-weapon Skilled; Samurai: long sword Expert, two-weapon Expert, martial arts Master (`martial arts` 5), bow Expert; Knight: long sword Expert, lance Expert, two-weapon Skilled; Rogue: dagger Expert, two-weapon Expert; Barbarian and Archeologist two-weapon Basic; Wizard dagger Expert and attack spells Expert; Priest mace Expert, no two-weapon; Monk martial arts Grand Master.
- Not available: the enlightenment screen ("Current Attributes") shows in the recordings of only 3 pieces, so mid-game intrinsic checks from enlightenment cannot be done. Unidentified items (appearance names such as "tattered cape") do not match the item-name patterns, so worn-kit counts below miss anything still unidentified.

## What to say in the chapters

- **Resistances by stage**: the cheap corpse intrinsics arrive in a fixed order that matches what is easy to find: telepathy from the first floating eye (turn 4,000 or so; kill it blind or with a ranged attack, then eat it), poison from a killer bee or similar (turn 6,000 to 7,000), cold and sleep around turn 10,000 to 14,000, fire, shock and disintegration only in the 20,000s and 30,000s and often from a dragon corpse or armor. Speed boots are the first worn special item (turn 4,800 median in from-start games). By the end 98% of ascenders are very fast and 98% have magic resistance, 75% free action, 83% reflection, 89% see invisible, 79% disintegration resistance; near-ascenders are 59%, 75%, 35%, 78%, 67% and 42%. The gaps that separate the groups are speed, free action, disintegration resistance, shock resistance and life saving; reflection and the common eating intrinsics do not separate them.
- **Arrival kit** is the weakest part of the data (inventory screens of 10 to 44 games per stage, no appearance matching). The Castle row is the best covered: of 44 ascender games with an inventory screen within 3,000 turns before the first Castle arrival, 73% show a speed item worn, 73% reflection, 61% magic resistance, 39% a free action ring, 32% a life saving amulet. These are lower bounds (the end-state shares for magic resistance and speed are 98%), so say "most" and not a percentage in the chapter, or use the end-state table only.
- **Skills and weapons**: ascenders and near-ascenders reach Expert in their main weapon about equally (88% and 89% have at least one Expert skill), and unspent skill slots are similar (12% and 9%). What differs is two-weapon combat: 38% of ascenders end wielding two weapons against 17%, and 32% reach Skilled or better in it against 18%; for Knights it is 95% against 44%, for Valkyries 60% against 24% (Skilled or better), for Samurai 81% against 70%, for Rogues 87% against 68%, for Tourists 75% against 39%. Archeologists and Barbarians are capped at Basic (88% and 70% of ascenders are at Basic).
- Artifacts in hand at the end, ascenders: Wizards Magicbane (42 of 66), Valkyries Mjollnir (21 of 50) or Excalibur (14), Knights Excalibur (15 of 22), Samurai Snickersnee (9 of 26) or Excalibur (8), Priests Demonbane (12 of 23), Cavemen Sceptre of Might (14 of 17), Rangers Longbow of Diana (9 of 14), Archeologists Grayswandir (17 of 34), Tourists Grayswandir, Vorpal Blade, Fire Brand. Rogues and Barbarians use whatever Stormbringer, Grayswandir or Vorpal Blade they find. Near-ascenders mostly the same artifacts; Excalibur is more common among near-ascender Knights (25 of 32 against 15 of 22).
- Skill advancement timing, from-start games: the first "more confident" message comes at median turn 2,585 for ascenders (72 games) and 2,311 for near-ascenders (128), and the first advance at 2,982 and 2,457.

## Detector checks

Message detectors were read in context on 16 random detections (`data/kitskills-spotcheck.txt`) and in samples by intrinsic; all were what the pattern says (floating eye corpses, tins, killer bees, "Welcome to experience level 7. You feel quick!"). The "You speed up." message is ambiguous between blue dragon armor and a zapped wand of speed monster (the check uses the "dressing maneuver" context). I did not replay frames independently of the message tables, which themselves come from replayed screens. Not checked: the item-name patterns for the stage table against unidentified appearances (known to undercount).


## Tables

### End state (dumplog Final Attributes; 383 ascenders, 570 near-ascenders)

| | ascenders | near-ascenders |
|---|---|---|
| very fast | 98% | 59% |
| fast (not very) | 1% | 24% |
| magic resistance | 98% | 75% |
| reflection | 83% | 78% |
| free action | 75% | 35% |
| see invisible | 89% | 67% |
| poison resistance | 99% | 94% |
| cold resistance | 99% | 94% |
| fire resistance | 99% | 85% |
| shock resistance | 97% | 72% |
| sleep resistance | 99% | 86% |
| disintegration resistance | 79% | 42% |
| telepathy | 96% | 93% |
| warning | 61% | 52% |
| stealth | 62% | 66% |
| teleport control | 50% | 39% |
| searching | 45% | 38% |
| regeneration | 27% | 22% |
| life saving amulet | 65% | 1% |
| drain resistance | 30% | 25% |
| conflict | 38% | 16% |
| polymorph control | 3% | 7% |
| slow digestion | 18% | 19% |
| levitation/water walking | 14% | 12% |
| half physical damage | 25% | 17% |
| half spell damage | 51% | 35% |
| protection (spell/prayer) | 28% | 25% |

### End state by role group (ascenders / near-ascenders)

| group (n asc / near) | magic resistance | reflection | free action | see invisible | very fast | teleport control | life saving amulet | warning |
|---|---|---|---|---|---|---|---|---|
| Fighters (161 / 299) | 99% / 68% | 84% / 81% | 81% / 33% | 91% / 68% | 98% / 55% | 32% / 24% | 68% / 1% | 58% / 47% |
| Casters (89 / 150) | 98% / 85% | 87% / 80% | 66% / 29% | 85% / 59% | 97% / 61% | 85% / 69% | 56% / 1% | 99% / 78% |
| Skirmishers (37 / 41) | 97% / 76% | 81% / 71% | 78% / 44% | 97% / 73% | 100% / 63% | 70% / 59% | 73% / 0% | 68% / 54% |
| Weak starts (96 / 80) | 98% / 80% | 79% / 71% | 71% / 50% | 85% / 75% | 98% / 66% | 40% / 25% | 65% / 1% | 27% / 22% |

### Worn kit at a stage (nearest inventory screen within 3,000 turns before the cutoff; ascenders / near-ascenders)

| stage (n asc / near) | magic resistance | reflection | speed item | free action ring | any dragon scale mail | life saving amulet | cloak of protection |
|---|---|---|---|---|---|---|---|
| turn 5000 (81 / 133) | 12% / 14% | 5% / 6% | 11% / 14% | 1% / 0% | 9% / 12% | 0% / 1% | 5% / 5% |
| turn 15000 (30 / 30) | 20% / 27% | 17% / 37% | 20% / 23% | 10% / 0% | 10% / 27% | 0% / 0% | 10% / 7% |
| turn 25000 (17 / 23) | 29% / 52% | 41% / 65% | 35% / 35% | 12% / 4% | 24% / 57% | 6% / 0% | 24% / 13% |
| turn 35000 (20 / 15) | 60% / 40% | 65% / 47% | 65% / 20% | 25% / 13% | 75% / 27% | 30% / 7% | 25% / 0% |
| at Medusa kill (10 / 20) | 50% / 30% | 60% / 50% | 40% / 20% | 30% / 5% | 50% / 40% | 10% / 5% | 20% / 15% |
| at Castle arrival (44 / 34) | 61% / 44% | 73% / 68% | 73% / 50% | 39% / 21% | 73% / 59% | 32% / 3% | 11% / 21% |
| at entering Gehennom (12 / 14) | 50% / 50% | 75% / 64% | 50% / 43% | 17% / 7% | 67% / 71% | 17% / 14% | 8% / 21% |

### Skills at the end, by role (dumplog skill lists)

| role | n asc / near | main weapon skill at Expert (asc / near) | two-weapon Skilled+ (asc / near) | skill slots unspent (asc / near) | most common artifact in hand (asc) |
|---|---|---|---|---|---|
| Archeologist | 34 / 40 | saber 68% / saber 55% | 0% / 0% | 21% / 8% | Grayswandir 17, Werebane 3, Vorpal Blade 2 |
| Barbarian | 27 / 56 | axe 67% / axe 70% | 0% / 0% | 15% / 11% | Stormbringer 6, Grayswandir 5, Vorpal Blade 4 |
| Caveman | 17 / 8 | mace 94% / mace 75% | 0% / 0% | 0% / 0% | Sceptre of Might 14, Mjollnir 1, Excalibur 1 |
| Healer | 22 / 18 | quarterstaff 86% / quarterstaff 72% | 0% / 0% | 5% / 6% | Magicbane 3, Dragonbane 1, Frost Brand 1 |
| Knight | 22 / 32 | long sword 82% / long sword 91% | 95% / 44% | 14% / 6% | Excalibur 15, Fire Brand 3, Grayswandir 1 |
| Monk | 19 / 48 | - / - | 0% / 0% | 0% / 2% | Magicbane 2, Stormbringer 2, Grayswandir 2 |
| Priest | 23 / 30 | mace 78% / mace 87% | 0% / 0% | 4% / 7% | Demonbane 12, Sceptre of Might 2, Excalibur 2 |
| Ranger | 14 / 10 | bow 79% / bow 70% | 0% / 0% | 0% / 0% | Longbow of Diana 9, Grayswandir 2, Dragonbane 1 |
| Rogue | 23 / 31 | dagger 100% / dagger 65% | 87% / 68% | 26% / 23% | Stormbringer 6, Grayswandir 3, Magicbane 3 |
| Samurai | 26 / 43 | long sword 100% / long sword 79% | 81% / 70% | 12% / 14% | Snickersnee 9, Excalibur 8, Grayswandir 3 |
| Tourist | 40 / 23 | dagger 38% / dagger 52% | 75% / 39% | 15% / 4% | Grayswandir 11, Vorpal Blade 9, Fire Brand 7 |
| Valkyrie | 50 / 112 | hammer 50% / hammer 56% | 60% / 24% | 22% / 13% | Mjollnir 21, Excalibur 14, Vorpal Blade 3 |
| Wizard | 66 / 120 | dagger 89% / dagger 79% | 0% / 0% | 5% / 7% | Magicbane 42, Stormbringer 4, Sting 2 |

Overall: two weapons wielded at the end 38% of ascenders against 17% of near-ascenders; two-weapon Skilled or better 32% against 18%; riding above Unskilled 9% against 8%; at least one skill at Expert 88% against 89%; unspent skill slots 12% against 9%.
