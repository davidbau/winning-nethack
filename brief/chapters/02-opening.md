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
- 2026-12-26 rewritten for readers: cut the sixteen-account caveat, temple/Sokoban/altar/fountain/shop rate ratios, pet-trip percentages (96/95/99), prayer-rate and Elbereth-rate ratios and intervals, sale/purchase turns, game counts in the table, early-killer counts, role ascension percentages and cohort definitions. Dropped as unverified in visible text: that Tourists ascend more than Valkyries/Wizards is kept only as a direction (3.7% vs 1.3%/1.1%); "Strong players eat before they are Weak" rests on the Weak-message ratio 0.1; "most have found a temple" is 68% by turn 5,000; "kick before they pick up" is from 18 kicks vs 83 pickups and is weak (dropped as a claim of habit).
- 2026-12-26 v2 refresh (data/v2/analysis-compare.md, early-summary.md, group1-compare.md; rawN, legacy 80x24 out): pace table old -> new (ascender / ordinary): 2,000 5/45/2 / 4/32/6 -> 4/35/3 / 4/35/6 (n 113 / 467); 5,000 7/57.5/-0.5 / 7/50/2 -> 7/53.5/-1 / 7/53/2; 10,000 9/80.5/-3 / 9/62/-1 -> 9/75/-6 / 8.5/66.5/-0.5; 15,000 10/88/-4 / 9/61/1 -> 10/88.5/-6.5 / 9/66.5/0.5. The one-level and +13 HP lead at 2,000 is gone, only AC (three points) remains; sentence rewritten. Weak ratio 0.1 -> 0.43 (0.21 to 0.81), Faint 0.09; "almost never Weak" -> "less than half as often". First prayer median 2,300 -> 2,445 (1,484 to 5,404, 78 games; ordinary 2,248), visible "around 2,400". "Rarely an emergency" dropped: low-HP prayers 4% -> 16% of ascender prayers (ordinary 25%), Weak 14%, direction only. First Elbereth 1,200 -> 1,092 (events), 1,190 (elb2), visible "1,100 to 1,200"; ascender engravings 87% on Dlvl 1 to 10 (223 + 361 of 675), still "mostly". Temples by 5,000: 68% -> 61% of ascender games vs 33%: "most" holds. Elbereth/prayer depth-matched ratios 0.44/0.67 -> 0.62/(see group1) with intervals including 1, not in visible text. Pet-trip panel of the figure now from data/v2/group1/events-report.json (pet_trip_h): ascenders 96/95/94% -> 98/97/97% (Dlvl 1-4, 5-9, 10-14), near 99/95/90% -> 99/97/93%; trip counts inflated by curses re-emission, shares not. Mines entry 1,160, early-death panel (xlog) unchanged. Sixteen-account caveat now 67 accounts, flag off. Dropped nothing else; the fountain/altar/shop rate ratios (altar 3.0, fountain 1.8, purchases 1.8, last two include 1) were never in visible text.
-->
<!-- TODO-data: n and quartiles for the first purchase, sale and Elbereth turns (only the medians survive in events-story.md, from recordings that begin the game: 128 ascender and 201 near-ascender games). -->

{{figure:opening-lead}}

*Above: the share of level changes, with the pet in view when you left, where it arrived with you. Below: the share of players who reached turn 1,000 and were dead before turn 2,000, by role.*

Of the characters that reach turn 1,000, about three in ten are dead before turn 2,000, whoever they are, and the Mines and the first levels do the killing. The best protection you can buy in the opening is time spent at the stairs with your pet next to you.

### How fast the character grows

By turn 2,000 a strong player has the same level and hit points as an ordinary one, but about three points better armor class, and is Weak from hunger less than half as often. The hit point lead opens after turn 5,000. These are typical values to measure yourself against:

| Turn | | XL | Max HP | AC |
|---|---|---|---|---|
| 2,000 | ascenders | 4 | 35 | 3 |
| | ordinary | 4 | 35 | 6 |
| 5,000 | ascenders | 7 | 53.5 | -1 |
| | ordinary | 7 | 53 | 2 |
| 10,000 | ascenders | 9 | 75 | -6 |
| | ordinary | 8.5 | 66.5 | -0.5 |
| 15,000 | ascenders | 10 | 88.5 | -6.5 |
| | ordinary | 9 | 66.5 | 0.5 |

*Typical character at each turn. Ordinary players who last to 10,000 turns are a third of their group, so the later rows compare ascenders with the strongest of the rest.*

Strong players eat before they are Weak, and by turn 5,000 most have found a temple. They do not rush the Mines: the typical entry is around turn 1,160, which is the same for players who die before reaching Minetown. The first prayer comes around turn 2,400.

### What kills early characters

Giant bats, dwarves, gnomes, gnome lords, small mimics, rothes and hobbits, in that order of toll. Keep the pet close until Minetown.

### The roles are not equal

The early-death rate runs from 24% for Monks and Barbarians to 40% for Healers, with Valkyries at 26% and Wizards at 31%. It does not track who wins: Tourists die early 32% of the time yet ascend more often than Valkyries or Wizards. Players choose their roles, so these rates mix skill with role. Do not read them as role strengths.

### The pet follows only if it is adjacent

Wait on the stairs until it is next to you. It stays behind if it is eating (you are told), trapped, asleep or paralyzed. A starting pet has 10 points of loyalty and loses about one for every 150 turns you are apart, so after about 1,400 turns away it has gone wild.

### The first prayer works earlier than you think {#the-first-prayer-works-earlier-than-you-think}

The prayer timeout starts at 300 and drops by one a turn. Serious trouble is answered once it is 200 or less, from about turn 100. Serious trouble means Weak from hunger, or hit points of 5 or fewer, or below a fraction of your maximum that depends on your level: a fifth at experience levels 1 to 5, a sixth at 6 to 13, a seventh at 14 to 21. Above that line you are not in trouble, and a prayer before the timeout has run out goes badly. After a good prayer wait about 1,000 turns.

Cavemen, Priests, Tourists, Valkyries and Wizards begin with alignment 0. At 0 your god helps only half the time, so kill a few hostile monsters first.

### Attacking from Elbereth erases it {#attacking-from-elbereth-erases-it}

Humans, elves, minotaurs, shopkeepers, guards, uniques and blind or peaceful monsters ignore Elbereth, and it does nothing in Gehennom or the endgame. If you attack from the square and the target would have respected it, the engraving is erased and you lose 5 alignment. Strong players first engrave it around turn 1,100 to 1,200, mostly on Dlvl 1 to 10, as a way to stop for a breath.

### A gray stone is a gamble

A loadstone is always cursed and cannot be dropped. Kick any gray stone: a loadstone does not move and says "Thump!", and the others slide away.

### What to do

Keep the pet beside you until Minetown. Pray when you are Weak or your hit points are under the line above, and not otherwise. Use Elbereth to stop for a breath, not to fight. Kick gray stones and leave the heavy one. The [timeline](#timeline) shows where the rest of the list begins.

### On screen

{{scene:elbereth}}
