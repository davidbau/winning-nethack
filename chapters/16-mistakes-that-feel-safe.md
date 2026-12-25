# Part Five: Judgment

## Mistakes that feel safe

Most characters do not die to a bad roll. They die to something they did on purpose, for a reason that sounded fine. This chapter is the catalogue, ordered roughly by when each one bites. The numbers are NAO deaths in games of 1,000 or more turns (16,256 deaths); a death text shows what ended the game, not who chose it, so read the counts as a ranking of hazards. The ones with the most deaths get the most room; a few rare ones are here because the first mistake is also the last.

{{figure:self-inflicted}}
*Deaths whose killer text names a hazard rather than a monster; shopkeepers and the Watch lead, then cockatrices and old corpses.*

### Mounting your pony at experience level 1

<!-- audit
2026-12-25:
- slip test: Confusion/Fumbling/Glib/Wounded_legs, cursed or greased saddle, or u.ulevel + mtame < rnd(MAXULEV/2 + 5) = rnd(20) (steed.c:338-343); damage rn1(5,10) = 10-14 (steed.c:354)
- starting pet tameness 10 (Companion audit 2026-12-05), so XL1 fails on rolls 12-20, 9 in 20; XL5 5 in 20; XL10 never
- all 42 "slipped while mounting" deaths are Knights (xlogfile, cohort), median turn 1,168
-->
A Knight starts with a saddled pony, and riding feels like the point of the role. At level 1 the mount check fails 9 times in 20, at level 5 one time in 4, and from level 10 never. A failure costs 10 to 14 HP, which is most of a first-level Knight. All 42 slipped-mounting deaths in the data are Knights, at a median of turn 1,168. Mount at full HP, and never while confused or with wounded legs.

### Killing a gas spore next to you

<!-- audit
2026-12-25:
- gas spore: AT_BOOM 4d6 physical, gray `e`; floating eye is blue (monsters.h:325-340)
- 108 deaths, median Dlvl 3; Wizard 41, Archeologist 22
-->
A gray floating `e` that drifts toward you looks like a free kill. Its death explosion does 4d6 to everything next to it, and it does not matter who killed it: your pet can set it off. That is 108 deaths, 41 of them Wizards. Shoot it, or back off until it is two squares away. (A blue `e` is a floating eye: don't melee that either.)

### Eating the corpse you killed a while ago

<!-- audit
2026-12-25:
- rotted = (moves - age)/(10 + rn2(20)); cursed +2, blessed -2; rotted > 5 and not stone/slime/glob: "Ulch - that meat was tainted", Sick timer rn1(10,10) (eat.c:1880-1915); rotted > 5, or > 3 with 4 in 5, gives "You feel sick" rnd(8) damage (eat.c:1932-1938)
- Sick_resistance (Healer has none), not Poison_resistance, protects (Companion audit 2026-05-19)
- never rot: lizard, lichen, Riders, acid blob (eat.c:58-61); 5.0: globs never taint, they shrink away
- 193 deaths, median Dlvl 4; Valkyrie 57, Wizard 39
-->
Corpses are safe for about 30 turns. After that the age is divided by a random 10 to 29, and above 5 the meat is tainted: a fatal illness with 10 to 19 turns on the clock. The earliest this can happen is a corpse 60 turns old; by 175 it is certain. A corpse past 40 turns can still make you sick for a few HP. Poison resistance does nothing against it. Eat what you killed this minute, or carry a cure: prayer or a unicorn horn. Lizard and lichen corpses never rot. This was 193 deaths, the third-largest hazard in the figure.

### Quaffing and reading unknown items at low HP

<!-- audit
2026-12-25:
- potion of sickness: attribute loss -rn1(4,3) (-1 with poison res), losehp rnd(10), +5 if cursed; Healers immune (potion.c:975-1008)
- potion of acid: d(cursed ? 2 : 1, blessed ? 4 : 8) (potion.c:1308)
- scroll of earth: boulder on you and around you; a metallic helmet limits the damage to 2 (read.c:2307-2337)
- genocide naming own role or race kills (read.c:2905-2907); confused: "genocidal confusion" (read.c:2965-2975)
- 40 deaths by contaminated potion or acid, 62 by boulder or scroll of earth
-->
Testing things is how you identify them, and testing at 12 HP is how you die. A bad potion of sickness does up to 10 damage and costs 3 to 6 points of a random stat; acid does up to 8. A scroll of earth drops a boulder on your head for up to 20 unless you wear a metal helmet, which cuts it to 2. A scroll of genocide ends your game if you name your own role or race. Test at full HP with a helmet on, outside shops, never confused, one item at a time.

### Standing in line with a monster that holds a wand

<!-- audit
2026-12-25:
- monster wand of striking: hits if rnd(20) < 10 + u.uac, d(2,12); Antimagic: "Boing!" (muse.c:1612-1630)
- "killed by a wand": 207 deaths, median Dlvl 4; Valkyrie 43
- 6 beam wands give the player a visible warning shot (Companion audit 4183)
-->
"Killed by a wand" is 207 deaths, nearly all of them a monster's wand of striking: 2d12, ignored entirely with magic resistance. It hits when a d20 comes up under 10 plus your AC, so at AC 10 it almost always lands and at AC -10 never. A gnome that has picked up a wand turns a trivial fight into one that costs 13 HP a zap. A monster only zaps when it lines up with you, so close diagonally or around a corner, and kill the carrier first.

### Digging down in a shop

<!-- audit
2026-12-25:
- shopdig(1) when you fall through a hole you dug: the shopkeeper takes everything not worn or wielded only if you have a bill or debit and he is within 5 squares (shk.c:5061-5112); with nothing owed it does nothing
- a Knight loses alignment for digging in a shop (shk.c:5057-5060)
- 222 shopkeeper deaths (97 Wizards), 182 Watch deaths; xlogfile, cohort
-->
Shopkeepers and the Watch together killed 404 characters, the largest group in the figure. One shop trap you may not know: dig a hole in the floor while you owe anything and the shopkeeper takes your whole pack except what you wear and wield. In 5.0 he takes nothing if your bill is clear. Pay up first, or don't dig there. Shopkeepers also ignore Elbereth, so a fight that goes badly in a shop has no cheap exit.

### Praying twice in the same thousand turns

<!-- audit
2026-12-25:
- start timeout 300, minus 1 per turn (u_init.c:1005; allmain.c:276); after a good prayer rnz(350) (pray.c:1356) with a long tail
- can_pray: major trouble needs timeout <= 200, minor <= 100, none needs 0; Luck < 0, anger or negative alignment is "too naughty" (pray.c:2151-2156)
- too soon: Luck -3, timeout +rnz(250), gods_upset (pray.c:2316-2321); angrygods picks rn2(maxanger): 0-1 displeased, 2-3 lose a level, 4-6 curse items, 7-8 minion, 9+ lightning (pray.c:705-780)
- 5.0: low HP means <= 5, or under 1/5 of max at XL 1-5, 1/6 at XL 6-13, 1/7 at 14-21, 1/8 at 22-29, 1/9 at 30; max HP is capped at 15*XL for the test (pray.c:118-148)
- Luck baseline -1 on Friday the 13th (timeout.c:595-598)
- 45 deaths "killed by the wrath of", median Dlvl 5
-->
Prayer fixes low HP, hunger, stoning, sickness and strangulation, so people use it the moment HP looks bad. It works only if the timeout is under 200 for major trouble, your Luck is not negative, and you are in real trouble. The timeout starts at 300 and falls one a turn, so the first prayer is safe from about turn 100. A good prayer resets it to a random figure that averages about 350 and sometimes passes 1,000. Praying inside that window costs 3 Luck and angers the god: lost levels, cursed items, and as the anger builds, lightning. Wait about 1,000 turns between prayers. "Low HP" in 5.0 means under one fifth of your maximum at levels 1 to 5, shrinking to a ninth at level 30. On Friday the 13th Luck sits at -1 and prayer fails.

### Zapping an unknown ray down a short corridor

<!-- audit
2026-12-25:
- ray range rn1(7,7) = 7 to 13; each monster hit costs 2 range; rays bounce from walls (zap.c:4823-4830, 4951-4963)
- zap_hit() against your AC decides whether the ray hits you (zap.c:4960)
- 113 deaths from "zapped by himself/herself" or own fireball, median Dlvl 5; Wizard 41
-->
Fire, cold, lightning, sleep and death rays travel 7 to 13 squares and bounce. Kill the monster in front of you with a wall three squares behind it, and the ray comes back through you. Wizards, who zap the most, are 41 of 113 such deaths. Before zapping an unidentified wand, check that the open line behind the target is long, or aim along a long axis. The bounce rolls against your AC like any attack, so only resistance or reflection makes it safe.

### Digging down, or stepping into a trap door, at half HP

<!-- audit
2026-12-25:
- 5.0: falling through a hole or trap door does d(levels fallen, 6) damage, "falling down a mine shaft" (do.c:1989-1993, do_fall_dmg set at do.c:1809)
- hole_destination: 1 level, then each further level with probability 1/4 (trap.c:442-454)
- 54 deaths, median Dlvl 8; Wizard 15
-->
Older versions made holes free. In 5.0 a hole or trap door drops you one level, with a one in four chance for each level beyond that, and you take 1d6 per level fallen: usually about 4, up to 12 for a two-level drop. The death text says "mine shaft" wherever it happens. Dig down rested, and only to a level you could survive on arrival.

### The second use of Minetown's fountain

<!-- audit
2026-12-25:
- dryup(): in town the first drying is only a warning (FOUNTAIN_IS_WARNED); once warned, a dip or quaff that dries it calls angry_guards (fountain.c:201-222); the Excalibur branch also calls angry_guards in town (fountain.c:445-446)
- water demon 1/30 per quaff, wish only if rnd(100) > 80 + level_difficulty, so no wish from Dlvl 20 down (fountain.c:70-80, Companion audit)
- Excalibur dip: XL 5+, long sword quantity 1, 1/6 Knight else 1/30; a non-lawful hero's sword is cursed and may lose a point, the fountain vanishes (fountain.c:404-424)
- "killed by a water demon" 79, median Dlvl 4; watch captain 118
-->
Fountains look harmless in a safe town. The first time one dries up you get a warning. Use it again and the whole Watch turns hostile; a watch captain killed 118 characters in the data. Elsewhere a quaff or dip has one chance in thirty of a water demon, which grants a wish only on shallow levels and is otherwise a level-8 demon (79 deaths to water demons). A non-lawful hero who dips a long sword at level 5 or more has a 1 in 30 chance of cursing it and losing the fountain. Dip for Excalibur only if you are lawful, and not inside a town.

### Sacrificing at whichever altar you find

<!-- audit
2026-12-25:
- cross-aligned altar: if your god is already angry you convert (Luck -3, timeout +300); otherwise rn2(8+XL) > 5 gives Luck +1 and flips the altar, else Luck -1, and the temple priest turns hostile in the first case (pray.c:1638-1700)
- former pet's corpse: -3 alignment, permanent Aggravate_monster, then the negative offering (pray.c:1980-1990)
- same-race corpse for a non-chaotic: "You'll regret this infamous offense" (pray.c:1700-1716)
- 5.0: sacrifice cannot raise Luck above the corpse's value (pray.c:2098-2105)
-->
Sacrificing gets you Luck and gifts, so any altar seems worth using. At an altar of another alignment, the best you get is a gamble on flipping the altar, which also angers a temple priest; if your god is already angry, you are converted. A former pet's corpse permanently aggravates every monster. Your own race's corpse costs you alignment unless you are chaotic. In 5.0 an offering also cannot lift your Luck above the corpse's value, so a newt is wasted. Offer fresh, tough kills on your own altar.

### Killing peacefuls for the experience

<!-- audit
2026-12-25:
- killing a peaceful: -5 alignment, Luck -1 half the time (mon.c:3665, 3722); a pet: -15, always Luck -1, thunder (mon.c:3665, 3704)
- "You murderer!": killing an always-peaceful human or elf of one's own kind, lawful or neutral heroes only: lose intrinsic telepathy, Luck -2 (mon.c:3649-3660)
- Luck < 0 makes prayer fail (pray.c:2153)
-->
A peaceful dwarf asked for it, you think. Killing a peaceful costs 5 alignment and, half the time, a point of Luck. Luck below zero makes prayer fail, which is the thing you were relying on. Killing a peaceful human as a lawful or neutral costs 2 Luck and your telepathy as well, and killing your own pet costs 15 alignment and a point of Luck. Swap places with peacefuls and walk on.

### Squeezing through a Sokoban boulder

<!-- audit
2026-12-25:
- sokoban_guilt: change_luck(-1) and conduct counter (trap.c:7039-7045); triggers: squeezing past a boulder (hack.c:299, 307, 398, 403), dismounting onto one (steed.c:767), polymorphing one (zap.c:1711), breaking one with force bolt or striking (zap.c:5556), scroll of earth (read.c:1951)
- Luck times out one point per 600 turns, not at all with a luckstone (timeout.c:606-620)
-->
When a puzzle has gone wrong, a shortcut feels like patience saved. Squeezing past a boulder, breaking one with force bolt or striking, polymorphing one, or reading earth each cost 1 Luck. Luck comes back 600 turns per point, so a few shortcuts mean a thousand turns or more of failed prayers. Redo the puzzle as designed.

### Luck you never see

<!-- audit
2026-12-25:
- hero-caused mirror breakage Luck -2 (dothrow.c:2494-2496, dokick.c:444-446); an egg laid by you, -1 (dokick.c:448-450)
- Luck baseline: +1 full moon, -1 Friday the 13th, -4 after killing your Quest leader, +1 for an Archeologist wearing the fedora (timeout.c:595-604); Luck decays toward baseline one point per 600 turns, per 300 if you carry the Amulet or your god is angry (timeout.c:606-620)
- Archeologist taking off the fedora: Luck -1 (do_wear.c:523-525)
-->
You cannot read your Luck off the screen, and most of what lowers it is quiet. Breaking a mirror costs 2, however it happens. Archeologists lose a point each time they take off the fedora. Killing your Quest leader lowers the baseline by 4 for the rest of the game. A bad Luck score does not announce itself; the first sign is a prayer that goes wrong. After anything here that costs Luck, give it 600 turns per point before you pray. A luckstone that is cursed or uncursed keeps bad Luck from wearing off, so carry one only once your Luck is clean ([luck, prayer and altars](#luck-prayer-and-altars) has the rest).

### Engrave-testing in the middle of a fight

<!-- audit
2026-12-25:
- engraving with a wand of lightning blinds you for rnd(50) turns unless blind or resistant (engrave.c:718-732, 1248-1250)
- engraving with a wand of wishing is a zap: zapnodir gives the wish and uses a charge (engrave.c:594-596)
- cancellation and make invisible erase an existing engraving; the message is shared with teleportation (Companion audit 6819, 5789)
-->
Engraving is the safe way to find out what a wand does, and it is, in a quiet room. Lightning blinds you for up to 50 turns, and the flash comes with the message that identifies it. A wand of wishing engraved is a wand of wishing zapped: you get the wish, so be ready for it. Test wands when nothing hostile is on the level, standing on a square you can afford to leave. The details of reading the results are in [identification](#identification-without-scrolls-of-identify).

### Elbereth, then the attack

<!-- audit
2026-12-25:
- setmangry(via_attack): attacking while standing on Elbereth, when the monster respects it or is peaceful, gives alignment -5 (-rnd(5) at 5 or less) and erases the engraving (mon.c:4267-4285)
- Elbereth ignored by @ humans and elves, minotaurs, shopkeepers, guards, blind and peaceful monsters; no effect in Gehennom or the endgame (monmove.c:259-261, 282-302)
- dust scuffs when you fight or are hit (uhitm.c:553); the 5.0 source has no random erasure when a monster is scared
-->
Resting on Elbereth works, and hitting out from it does not: the first attack erases it and costs alignment ("You feel like a hypocrite"). Rest on it, heal, then step off and fight. It does nothing against humans, elves, minotaurs or shopkeepers, and nothing in Gehennom.

### Killing a unicorn of your own alignment

<!-- audit
2026-12-25:
- killing a co-aligned unicorn: Luck -5, "You feel guilty" (mon.c:3666-3669)
- sacrificing a co-aligned unicorn at a cross-aligned altar converts you (alignment record -1); at an altar of its own alignment, "an insult", Wis -1 (pray.c:1920-1940)
-->
A white unicorn next to a lawful character is not a threat but an offer: its horn is the best healing item in the game. Killing a unicorn of your own alignment costs 5 Luck, and prayer will not work for a long time. Leave it alone, or throw it gems for Luck from a distance, and take the horn from one of the other colors. You will find the horn more useful than the experience.

### Putting on an unknown amulet

<!-- audit
2026-12-25:
- amulet of strangulation: Strangled = 6 on wearing (do_wear.c:1036-1040); 90% generated cursed (mkobj.c:1063); prayer cures it as major trouble (pray.c TROUBLE_STRANGLED)
- pets avoid stepping on cursed objects (dogmove.c:145, 536)
- 7 deaths "killed by strangulation"
-->
An amulet might be life saving, so you try it on. Strangulation is another possibility: six turns to live, and nine times in ten it is cursed and will not come off. Only prayer fixes it. Put on unknown amulets only when your prayer is surely available. A pet will not step on a cursed item willingly, which is a free test.

### Reading a spellbook too hard for you

<!-- audit
2026-12-25:
- fail if rnd(20) > Int + 4 + XL/2 - 2*bookLevel (+2 lenses); blessed always succeeds, cursed always fails (spell.c:575-601)
- failure effect rn2(book level): 0 teleport, 1 aggravate, 2 blind, 3 gold stolen, 4 confusion, 5 contact poison, 6 explosion 2*rnd(10)+5; you are also helpless for the study time (spell.c:130-180, 605-612)
-->
The strong spells are in the high-level books. With Int 14 at level 5, a level-5 book fails half the time and a level-7 book 70%. A failure picks an effect below the book's level: a level-3 book can only teleport you, wake the level or blind you; at 5 or more it can poison you, and a level-7 book explodes for up to 25. You are helpless meanwhile. Blessed books always work and cursed ones always fail, so know which you hold (Priests see it); an uncursed book follows the formula, so read it only when the odds are good.

### Eating while Satiated

<!-- audit
2026-12-25:
- choke() only if canchoke = (u.uhs == SATIATED) when you start (eat.c:2746, 3077, 3138); warning at nutrition 1500 (eat.c:3310-3326); death at 2000, with 1/20 to vomit instead; Breathless never (eat.c:236-286)
- "Continue eating?" is asked only with paranoid_confirmation:eating (eat.c:3324)
- a food ration from under 700 stays below 1500 (eat.c:2125-2128)
- 86 deaths, median turn 10,279, Dlvl 10; Healer 23, Valkyrie 23
-->
Food is safe, and you will need it. Start a meal while the status line says Satiated and you can choke: the game warns at 1,500 nutrition and kills at 2,000, except one time in twenty you vomit instead. Eating a ration from under 700 never gets there, so eat when Hungry. Nothing asks you to stop, so watch the status line. Healers account for 23 of the 86 deaths.

### Handling a cockatrice

<!-- audit
2026-12-25:
- stoning timer 5 turns; a lizard corpse or any acidic corpse cures it (eat.c:829-877), as does prayer (timeout.c:128-165)
- hiss on 1/3 of landed hits, then !rn2(10) or new moon (uhitm.c:4215, 4245); 5.0 removed the lizard override on new moon (uhitm.c:4231-4243)
- Fumbling can trip you onto a corpse (timeout.c:1256-1261); falling down stairs while wielding one bare-handed stones you (do.c:1796)
- 211 deaths, median turn 12,022
-->
A cockatrice looks like an easy kill, and its corpse like a weapon. Hit one bare-handed, or pick up its corpse without gloves, and you turn to stone at once. The 211 petrified characters include many of the slow kind: a landed hit can hiss, and on a new moon every hiss starts the five-turn count; in 5.0 a lizard in your pack no longer prevents that. Wear gloves, wield a weapon, kill it from range, and when you start to stiffen eat a lizard or an acidic corpse, or pray.

### Putting a bag of tricks in a bag of holding

<!-- audit
2026-12-25:
- mbag_explodes: a wand of cancellation, bag of tricks or bag of holding inserted into a bag of holding goes off, always at the top level and with falling odds when nested; empty wands of cancellation and empty bags of tricks do not (pickup.c:2488-2505)
- explosion destroys the bag, each item vanishes 1/13 or scatters; d(6,6) damage (pickup.c:2510-2534, 2686-2692)
- a cursed bag of holding loses items 1/13 each opening (pickup.c:2536-2550)
-->
A bag of holding is the best container, and the old rule still holds: put a wand of cancellation, a charged bag of tricks or another bag of holding inside and the bag is gone. You take 6d6 and the contents scatter or vanish. Empty ones are safe. A cursed bag of holding loses items on each opening, so uncurse it before filling it.

### Polymorph traps and wands

<!-- audit
2026-12-25:
- polymorph trap: wearing iron shoes turns them into kicking boots instead; Antimagic or Unchanging blocks it (trap.c:2478-2490)
- system shock: without polymorph control, rn2(20) > Con gives rnd(30) damage (polyself.c:488-495)
- small forms drop body armor, large forms destroy it (polyself.c:1162-1228)
-->
A new form is often stronger, so a polymorph trap or a wand tempts you. Without control you can be shocked for up to 30 damage whenever a roll of 0 to 19 exceeds your Constitution: 7 times in 20 at Con 12, once in 20 at Con 18. Big forms burst your armor, small ones drop it, and you may land as something that cannot use your kit. Magic resistance blocks the trap. Take your best armor off before a polymorph you cannot stop.

### Falling down stairs with a full pack

<!-- audit
2026-12-25:
- going down stairs with any encumbrance, Punished or Fumbling: "You fall down the stairs", rnd(3) damage, then selftouch (do.c:1782-1796)
- 11 deaths "tumbling down a flight of stairs"
-->
Burdened seems harmless, but going downstairs Burdened or worse makes you fall for 1 to 3 HP, and if you are wielding a cockatrice corpse without gloves it stones you. Eleven characters died of the fall. Drop weight before stairs, particularly at low HP.

### Fighting beside water

<!-- audit
2026-12-25:
- eel: a wrap hit has a 1/10 chance to grab; the next wrap hit drowns you if the eel is in water and you are not Swimming, Amphibious or Breathless (uhitm.c:3376-3401)
- greased armor or oilskin cloak slips the grab (mhitu.c:1047-1077)
- 44 drowning deaths, median Dlvl 23
-->
Giant eels look slow and wet. Each landed wrap has a 1 in 10 chance of grabbing you, and the next one drowns you at any HP. Only magical breathing, swimming or a greased or oilskin cloak stops it. Keep two squares from water on Medusa's island and at the Castle moat, and kill eels from range.

