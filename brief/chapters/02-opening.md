## The opening: Dlvl 1 to 4 {#opening}

<!-- audit
2026-12-26 sources and checks:
- Numbers: data/events-progression.md (opening paragraph: gold by turn 50, first sale about 1,900 for ascenders and 1,200 for others, first purchase about 1,550, first prayer near 2,000, Mines entry 1,160 median; gray stones: 18 kick events by ascenders and 31 by others against 83 and 120 pickups); data/events-progression.json report.pet_trip_h (trips with the pet beside the hero: ascenders 96% of 899 trips on Dlvl 1-4 in 71 games, 95% of 809 on 5-9, 94% of 126 on 10-14; near-ascenders 99% of 764, 95% of 654, 90% of 95; only games where the pet is drawn highlighted; trips from one game are not independent, so no interval); data/events-story-data.json (Elbereth: 391 ascender engravings, 144 on Dlvl 1-4 and 193 on 5-10, 168 with a hostile adjacent, 49 below half HP; prayer: 364 ascender prayers, 307 not hungry, 35 weak or fainting, 47 below a third of HP, 2 too soon); data/events-story.md (first Elbereth about turn 1,200 for players who use it; prayer 0.16 per 1,000 turns against 0.28 for near-ascenders; 28% of near-ascender prayers below a third of HP against 13%; 29% weak or fainting against 10%); events-progression.md ratios depth-matched: prayer 0.67 (0.3 to 1.2), Elbereth 0.44 (0.2 to 1.2), both intervals include 1; data/xlogfile.nh500 for early deaths and ascension counts by role (tools/brief_fig_02.py; cohort of 17,558 games of 1,000+ turns by accounts with at most 100 such games).
- Mines branch is on Dlvl 2 to 4 (dat/dungeon.lua, Gnomish Mines branch base 2 range 3).
- Pets (dog.c keepdogs): a pet comes along only if it is adjacent (monnear) when you take the stairs and is not eating or trapped ("is still eating"/"trapped"); a pet carrying the Amulet stays behind. Separation (dog.c mon_catchup_elapsed_time): tameness drops by (turns away + 75) / 150; if that is not less than the remaining tameness the pet goes untame or hostile. Starting domestic pets have tameness 10 (dog.c initedog), so about 1,400 turns apart (10 x 150 - 75) turns one wild. keepdogs (rechecked 2026-12-26) also leaves behind a pet that is helpless (asleep or paralyzed), eating, trapped, or carrying the Amulet.
- Prayer (allmain.c: prayer timeout starts at 300 per u_init.c and drops 1 per turn; pray.c can_pray: major trouble is answered at timeout 200 or less, minor at 100 or less, none only at 0; major trouble includes Weak hunger (uhs >= WEAK) and critically low HP: HP <= 5, or HP times a divisor <= max HP (max HP capped at 15 per level), divisor 5 at XL 1-5, 6 at XL 6-13, 7 at XL 14-21, 8 at XL 22-29, 9 at 30 and up (pray.c critically_low_hp, rechecked 2026-12-26: at XL 10 a hero at a fifth of maximum HP is not in trouble, the timeout is above 0, and the prayer is made too soon); a prayer made too soon (p_type 0) goes badly; Luck < 0 or negative alignment fails (p_type 1). pleased(): with alignment record below 4, the god acts at all only if the record is above 0 or a rnl(2) draw is 0, so at alignment 0 and Luck 0 it is a coin flip (pray.c 1129-1130). Starting alignment record 0 for Caveman, Priest, Tourist, Valkyrie and Wizard, 10 for the other roles (role.c, the first field after the level cutoff).
- Elbereth (monmove.c onscary): ignored by humans and elves (@ class), uniques, shopkeepers and guards, blind or peaceful monsters, minotaurs, Riders, Angels and lawful minions, and everything in Gehennom and the endgame; shopkeepers in shops and priests in temples ignore any scare. mon.c setmangry: attacking from an Elbereth square, if the target would respect it or is peaceful, deletes the engraving, prints "You feel like a hypocrite", and costs 5 alignment (rnd(5) when the record is 5 or less).
- Gray stones: a loadstone is created cursed (mkobj.c) and weighs 500; a cursed loadstone cannot be dropped (do.c). Kick range is Str/2 minus weight/40 (dokick.c): a loadstone never reaches 2 and gives "Thump!", while luckstone, touchstone and flint (weight 10, objects.h) slide.
- Left out as unverifiable or not in the data: that keeping the pet helps win (no difference found); first-prayer timing by role; how many early deaths were pet-related.
- Rechecked 2026-12-26: data/early-summary.md (now exists) is used for the pace table, the survivorship caveat, the rates in turns 0 to 5,000 and 5,000 to 10,000 (ratios of pooled rates per 1,000 observed turns, 90% intervals resampling accounts), the milestones reached by turn 5,000 and the first-prayer median (2,271, quartiles 1,484 to 4,266, 23 ascender games recorded from the start; 2,234 for ordinary games). Ordinary = games of 5,000+ turns that ended above Dlvl 20 without Gehennom. The sample rule (30 accounts) is not met: 16 ascender accounts have 300 or more observed turns in 0 to 5,000, 12 in 5,000 to 10,000, 10 in 10,000 to 15,000. Ordinary games at 10,000 and 15,000 are the 31% and 10% who last that long.
- pet_trip_h definition (tools/events_fix.py): a level change counts only when a highlighted pet was on the map when the hero left, and "with pet" means it appears within four squares after arrival. So it is neither all trips nor "pet adjacent at departure"; figure and text now say "pet in view when you leave".
- Early killers (xlogfile cohort, dead before turn 2,000, 5,416 games): giant bat 295, dwarf 291, gnome 214, gnome lord 204, small mimic 193, rothe 161, hobbit 135, giant ant 118, little dog 118, kitten 118. The 394 quits before turn 2,000 are in the denominator (games reaching turn 1,000) but not counted as deaths.
- Two measures of Elbereth, both true: per engraving prompt, matched by depth, ratio 0.44 (0.2 to 1.2, events-progression.md); counted as clusters of three or more engravings on one square, ratio 0.5 (0.3 to 0.9, pipelines-summary.md; the camps chapter).
-->
<!-- TODO-data: n and quartiles for the first purchase, sale and Elbereth turns (only the medians survive in events-story.md, from recordings that begin the game: 128 ascender and 201 near-ascender games). -->

{{figure:opening-lead}}

*Above: the share of level changes, with the pet in view when you left, where it arrived with you. Below: the share of all games that reached turn 1,000 and were dead before turn 2,000, by role.*

Near-ascenders play the same first two thousand turns as ascenders. Ordinary games do not: by turn 2,000 the ascenders are about one experience level ahead (5 against 4), with 13 more hit points and four points better armor class, and they are almost never Weak or Fainting from hunger. Sixteen ascender accounts contribute this, so read it as direction, not as a rate. "Ordinary" is defined in [how to read the numbers](#how-to-read-the-numbers).

### How fast the character grows

| Turn | | XL | Max HP | AC | Games |
|---|---|---|---|---|---|
| 2,000 | ascenders | 5 | 45 | 2 | 32 |
| | ordinary | 4 | 32 | 6 | 430 |
| 5,000 | ascenders | 7 | 57.5 | -0.5 | 26 |
| | ordinary | 7 | 50 | 2 | 302 |
| 10,000 | ascenders | 9 | 80.5 | -3 | 18 |
| | ordinary | 9 | 62 | -1 | 61 |
| 15,000 | ascenders | 10 | 88 | -4 | 17 |
| | ordinary | 9 | 61 | 1 | 19 |

*Medians among recorded games that cover that turn and start at the beginning. Ordinary games that last to 10,000 turns are 31% of the group and those that last to 15,000 are 10%, so the later rows compare ascenders with the strongest of the rest. HP is counted in fewer games than the other columns.*

Four things separate the groups in the early recordings, and none can be called a cause. Weak and Faint messages in turns 0 to 5,000 are a tenth as common for ascenders (ratio 0.1, interval 0.0 to 0.2) and the Faint message almost never appears (1 event in 16 accounts). By turn 5,000, 68% of ascender games have entered a temple against 34% of ordinary ones, and among games that last at least 5,000 turns all 35 ascender games go on to enter Sokoban, against 38% of 686 ordinary ones. From turn 5,000 to 10,000 ascenders use a holy altar far more (24 times the rate, interval 2 to 130), dip in fountains more (15 times, 2 to 55) and buy more in shops (5 times, 1.4 to 10).

Both groups of deep players survived the opening, so the near-ascender comparison cannot show what keeps a character alive. The data offers one fact about survival: of all players who got past turn 1,000, 31% were dead before turn 2,000, and it says nothing about which of their choices would have saved them.

### What ascenders do

They take the pet. On Dlvl 1 to 4, in 96% of level changes with the pet in view it arrived with the hero, and 95% on Dlvl 5 to 9. This is from the 177 games where the pet is drawn highlighted, which means players who set that option, and trips from one game are not independent. Near-ascenders did the same or a little more, 99% and 95%, so this is not a mark of winners, only of competent players. In recordings that start the game, ascenders make a first purchase at about turn 1,550 and a first sale at about 1,900; near-ascenders sell earlier, at about 1,200. The first prayer comes at a median of turn 2,300 (middle half 1,500 to 4,300, 23 games) and they are rarely emergencies: in the first 15,000 turns 4% of ascender prayers were at low hit points against 12% in ordinary games. Across the whole game ascenders pray about 0.16 times per 1,000 turns against 0.28 for near-ascenders, though a lower rate is also what a game that rarely runs into trouble looks like. Only 13% of ascender prayers came with hit points below a third, against 28%, and 10% came when Weak or Fainting from hunger, against 29%. In 364 ascender prayers, two were made too soon. Players who engrave Elbereth do it for the first time around turn 1,200, mostly on Dlvl 1 to 10 (86% of ascender engravings), and four in ten with a hostile monster adjacent. Matched by depth, ascenders engrave and pray less than near-ascenders per turn, but the intervals include 1 (ratios 0.44 and 0.67, intervals 0.2 to 1.2 and 0.3 to 1.2), so that is not firm. Counted as clusters of engravings on one square, ascenders do it half as often (ratio 0.5, interval 0.3 to 0.9; see [camps and long stays](#camps-and-long-stays)).

### What they do not do

They do not rush the Mines: the median entry is turn 1,160, the same as for near-ascenders. They rarely kick a gray stone first. In the recordings, ascenders kicked a gray stone 18 times and picked one up 83 times.

### What kills early characters

Of the 5,416 players who died before turn 2,000, giant bats killed 295, dwarves 291, gnomes 214, gnome lords 204, small mimics 193, rothes 161 and hobbits 135. The Mines and the first levels do the killing. If you want a reason to keep the pet close until Minetown, that is the one.

### The roles are not equal

The early-death rate runs from 24% for Monks and Barbarians to 40% for Healers, with Valkyries at 26% and Wizards at 31%. Quits are in the denominator but not counted as deaths: 394 games ended in a quit before turn 2,000. The rate does not track who wins: Tourists die early 32% of the time and still ascended 3.7% of their 995 games, Cavemen 5.0% of 317, against 1.3% of 3,199 Valkyrie games and 1.1% of 4,853 Wizard games. Players choose their roles, so these rates mix skill with role and are not role strengths. The one safe conclusion is that the first two thousand turns kill about three characters in ten, whoever they are.

### The pet follows only if it is adjacent

Wait on the stairs until it is next to you, and look for the message that it is still eating or trapped, because then it stays behind. A sleeping or paralyzed pet does not follow either. A starting pet has 10 points of loyalty and loses about one for every 150 turns you are apart, so after about 1,400 turns away it has gone wild.

### The first prayer works earlier than you think

The prayer timeout starts at 300 and drops by one a turn, and serious trouble is answered once it is 200 or less, from about turn 100. Serious trouble means Weak from hunger, or hit points of 5 or fewer, or below a fraction of your maximum that depends on your level: a fifth at experience levels 1 to 5, a sixth at 6 to 13, a seventh at 14 to 21. Five roles, Cavemen, Priests, Tourists, Valkyries and Wizards, begin with alignment 0. At 0 your god fixes your trouble only half the time, so kill a few hostile monsters first. A prayer made too soon costs you.

### Attacking from Elbereth erases it

Humans, elves, minotaurs, shopkeepers, guards, uniques and blind or peaceful monsters ignore it, and it does nothing in Gehennom or the endgame. Attack from the square and, if the target would have respected it, the engraving is erased and you lose 5 alignment.

### A gray stone is a gamble

A loadstone is always created cursed, and a cursed one cannot be dropped. Kick any gray stone: a loadstone does not move and says "Thump!", and the others slide away.

### What to do

Walking with the pet until Minetown is the usual advice, and it is mine; the data shows no difference in the pet between ascenders and near-ascenders. Pray when you are Weak, or when hit points are 5 or less, or below a fifth of maximum at experience levels 1 to 5, a sixth at 6 to 13, a seventh at 14 to 21. Above that line you are not in trouble, and a prayer before the timeout has run out goes badly; after a good prayer wait about 1,000 turns. Elbereth is a way to stop for a breath, not a way to fight. Kick gray stones, and leave the heavy one. The [timeline](#timeline) shows where the rest of the list begins.
