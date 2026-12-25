## What actually kills characters early

Most early deaths come from a short list of ordinary monsters, met at the wrong experience level, in the wrong place, with no way out. The useful question for each is not how to beat it but what it is good at, and what that tells you to do instead. Most of the answers are not "fight in a corridor".

{{figure:killers-D1-4}}

*What killed the heroes that died on Dlvl 1 to 4.*

{{figure:killers-D5-8}}

*What killed the heroes that died on Dlvl 5 to 8.*

The data cannot tell you whether a given death was avoidable. A hero killed by a rothe may have walked into five of them at experience level 2, or had every escape and ignored them. What it can say is where the deaths are. The median hero killed by a giant bat or a small mimic had 23 to 28 maximum hit points. The median hero killed by a soldier ant had 59 and had been playing for 4,800 turns, so that one is a mid-game killer that happens to appear on the early floors.

{{figure:killer-speeds}}

*Speed in movement points per turn. You have 12 unless you are Fast.*

Speed is the number to learn first. A monster of speed 18 acts three times for your two and you cannot outrun it. One of speed 9 acts three times for your four, so you can leave it behind. One of speed 6 or less will never catch you at all.

### Stairs beat nearly everything

<!-- audit
2026-12-25 follow rule (dog.c keepdogs): only pets, following shopkeepers, the Wizard, and adjacent non-fleeing monsters with M2_STALK follow. Checked in monsters.h: giant bat, dwarf, rothe, ants, gnomes, gnome lord, hill orc, hobbit, small mimic, pony, jackal and giant spider do not have M2_STALK. Homunculus has it, as do imps and zombies. Companion (Rule 6, chapter on fighting): "fight in a corridor" is generic; the stairs rule is not in it.
-->

Stand on the stairs. If a fight goes wrong, go up or down. Monsters follow you only if they are adjacent when you leave and are the kind that follow, and almost none of the early killers are. Giant bats, dwarves, rothes, every ant, gnomes, hill orcs, small mimics and ponies stay behind. Homunculi, imps and zombies do follow. When you come back, they will be somewhere else, and you will have hit points.

This costs a turn or two of walking, and it is the best defence available to a hero with nothing in the pack. It is the reason to fight at the top of the Mines stairs, to open Dlvl 3 and 4 from the stairs you arrived on, and to prefer the up stairs when you can't decide. A fight you can leave at any moment is a fight where only a single bad turn hurts.

The second tool is Elbereth, covered in [the opening chapter](#the-opening-turns). It works on every killer in this chapter, but it costs a turn to engrave while the monster hits you, so it is a second line after the stairs. Fighting from the square wipes it.

### Giant bats

<!-- audit
2026-12-25 monsters.h giant bat: lvl 2, speed 22, bite 1d6, M2_WANDER. m_move: bats move erratically: roughly one move in three is random (monmove.c). Companion says bats do 1d4; that is the plain bat. Giant bat deaths in the cohort: 324 on Dlvl 1-4, 160 on Dlvl 5-8; median max HP at death 28; Archeologists 2.1x over-represented, Rogues 1.4x, Healers 1.3x against their share of deaths (data, cohort deaths on Dlvl 1-8: 484 giant bat kills, 382 in the main dungeon).
-->

The top killer on Dlvl 1 to 4. A giant bat is level 2, bites for d6, and has speed 22, so it bites close to twice per turn. That is about four hit points a turn against an unarmored hero, and a character with 12 maximum hit points has three turns. But a bat flutters: roughly a third of its moves are random, so it hits you less often than the speed suggests and it is hard to pin down.

You can't outrun it and you can't corner it, so the only plans are to kill it or stop it from biting. The kill is not hard: it has about nine hit points, and any real weapon does it in two hits. What kills heroes is arriving with no weapon wielded, or fighting it at 6 hit points because it is "only a bat". Wield your weapon, let the pet engage it, and do not chase it when it flutters away. If you are at less than a third of your hit points, go up the stairs: it will not follow, or engrave Elbereth if you aren't on them.

Archeologists die to it twice as often as their share of deaths would predict, and Rogues and Healers more often than average. They start with the fewest hit points.

### Dwarves

<!-- audit
2026-12-25 dwarf: lvl 2, speed 6, weapon d8 (monsters.h); weapon damage adds dmgval, so a mattock d12 makes d8+d12 (max 20). Companion (Common Combat Deaths) says a mattock "does up to 12 damage"; its own table gives d8+d12. The kit: makemon.c m_initweap. Of 554 dwarf deaths on Dlvl 1-8, 471 were in the Mines; Tourists 1.65x, Rogues 1.5x, Priests 1.4x, Valkyries 0.4x.
-->

A dwarf is slow and fragile and carries the hardest hit in the early game. One in eight has a mattock, which hits for d8 plus d12 and can do 20 in one blow. One in four has a pick-axe, which hits for d8 plus d6. The rest have an axe, a dagger or nothing. You find out which only when it swings.

The answer is distance. A dwarf moves at 6, half of your speed, so you can step back, throw a dagger or fire an arrow, and step back again, and it never reaches you. If you cannot do that, fight it from the stairs. If you are already adjacent to one with a two-handed weapon and under 20 hit points, don't trade blows: go up. Dwarves are 9% of human deaths in the Mines and 13% for elves and orcs, who find them hostile.

Then kill the next one, because a dwarf is the best loot in the early game: the iron helm, the iron shoes, the pick-axe that lets you dig down past the rest of the Mines, possibly a mithril coat. Heroes who die to dwarves are mostly heroes who went into the Mines to get this and were not ready to pay for it.

### Rothes

<!-- audit
2026-12-25 rothe: lvl 2, speed 9, claw 1d3, bite 1d3, bite 1d8 (monsters.h), generated in small groups. m_initgrp (makemon.c): group size rnd(n), divided by 4 below XL3 and by 2 below XL5, minimum 1. Rothe deaths: 324 on Dlvl 5-8 (top killer there), 179 on 1-4; 310 of 503 in the main dungeon; median max HP at death 39; Cavemen 1.6x, Priests 1.5x, Archeologists 1.5x, Barbarians 0.6x.
-->

The top killer on Dlvl 5 to 8. A rothe has three attacks (d3, d3 and d8), averaging 8 hit points a round, and it comes in groups. At speed 9 it acts three times for your four, so three rothes together do about 20 hit points a turn. This is why they kill heroes who have survived everything else: a hero at level 5 with 40 hit points feels safe and is dead in two turns.

The group size is cut at low levels, which is why you rarely meet a pack at level 1 and why the same level 1 hero who gets lucky down the stairs meets a bigger group at level 5. Rothes are slower than you, so you can walk away from a pack and keep walking. Fighting one at a time in a corridor is the correct use of a corridor: the first rothe plugs it and the other two wait. In the open, go up the stairs or leave.

### Gnomes and gnome lords

<!-- audit
2026-12-25 gnome: lvl 1, speed 6, weapon d6; gnome lord lvl 3, speed 8, weapon d8 (monsters.h; checked speed and dice only). Weapon table (makemon.c m_initweap, S_GNOME): gnome 5/14 armed, gnome lord 5/12. Deaths: gnome lord 331 of 356 on Dlvl 1-8 in the Mines; gnome 339 deaths. Roles over-represented: gnome lord Rogue 1.8x, Priest 1.8x, Tourist 1.6x; gnome Samurai 1.6x, Healer 1.5x.
-->

Gnome lords kill more heroes than gnomes do, though a gnome lord is only a gnome with two more points of speed, a bigger die and a higher level. The reason is the kit: about two lords in five hold a crossbow, a bow, daggers or darts, and they fire it from range while you are walking toward them. Walk toward a line of gnomes in the open Mines and you take volleys without hitting back.

Fight them from a corridor mouth, where only one or two can fire, and use the narrow places the Mines levels have. Do not chase a gnome that retreats: it is drawing you into the others. Their weapons are worth taking: daggers are the best early thrown weapon, and a gnome with a candle carries one in about one case in twenty.

### Small mimics

<!-- audit
2026-12-25 small mimic: lvl 7, speed 3, one claw 3d4, no AD_STCK (monsters.h; only large and giant mimics stick). Shops: mkshobj_at (shknam.c) makes a mimic on a stocked square with probability depth/100 or so; recorded in the chapter notes, not re-derived here. Deaths: 189 on Dlvl 1-4 (222 of 243 in the main dungeon); median max HP 23; Archeologists 2.2x, Knights 1.6x. Companion mimic note: "small mimics are brown"; colours not checked; its tell for a `]` glyph is from 3.4.3 (strange-object glyph) and was not verified in 5.0.
-->

Level 7 on Dlvl 3 or 4, with a 3d4 claw. It is the only common early monster that out-levels you by five. Almost all of them are in shops, posing as an item, and you meet one by walking into it.

Its speed is 3. It acts once for every four of your turns, so it deals about two hit points per turn of the fight, and unlike its larger cousins it never sticks to you. If you walk into one, step away and you are free; nothing else will follow you out of the shop. The deaths come from standing and trading with it at under 25 hit points, because its claw does 7 on average and it has about 30 hit points. If you want the experience, which is large for the level, throw things at it from two squares away, or fight it at full health and walk away at under 15.

Searching as you walk the aisles of a shop shows a mimic before you touch it.

### Ants

<!-- audit
2026-12-25 giant ant: lvl 2, speed 18, bite 1d4. soldier ant: lvl 3, speed 18, bite 2d4 + sting 3d4 poison (AD_DRST). fire ant: lvl 3, speed 18, bite 2d4 + fire bite 2d4, small group. Poison (mhitu.c AD_DRST): only 1 in 8 sting hits poisons; mhitu poisoned(): in 5.0 the "instakill" case is 1/30 and is a heavy damage roll (max HP loss, fatal only if HP is at or below it), 5/30 lose a point of an attribute, the rest extra damage; poison resistance negates it. Deaths: giant ant 230 on Dlvl 5-8 and 135 on 1-4; soldier ant 209 on 5-8; fire ant 164 on 5-8. Soldier ant median max HP 59, median 4,800 turns; Samurai 2.4x over-represented, Monks 1.7x. 87 of 231 soldier-ant deaths were in the main dungeon, 102 in the Mines, 42 in Sokoban.
-->

An ant has speed 18. You get two actions for its three, so it always gets more attacks than you, and you cannot get away. That is all a giant ant is: it bites for d4, and a hero at level 3 beats it. A soldier ant is the same speed with two attacks, a 2d4 bite and a 3d4 sting, and about 19 hit points a turn if both hit. A fire ant bites for 2d4 and 2d4 fire, and the fire burns your scrolls and potions.

Against a soldier ant you will lose a straight fight until you have around 50 hit points and AC 4 or better. Median heroes killed by one had 59. What works is not being there: stairs, if you are on them, and Elbereth, if you are not. Engraving takes one action, and the ant gets one and a half attack rounds while you do it, so do it at about 25 hit points, not at 10. Once it is engraved, fight from the square only if you can accept that attacking from it wipes the engraving; stand on it and rest, throw nothing, and let the ants wander off.

The poison is less dreadful than the old games made it. Poison resistance saves you a few hit points and a point of Strength now and then; the sting is the damage, not the poison. Giant spiders, level 5 with speed 15 and a 2d4 poisonous bite, are the same problem deeper down and a worse one: treat them like soldier ants.

### Orcs, ponies, and the rest

<!-- audit
2026-12-25 hill orc: lvl 2, speed 9, weapon d6, large groups (G_LGROUP). pony: lvl 3, speed 16, kick 1d6, bite 1d2. homunculus: lvl 2, speed 12, bite 1d3 sleep (AD_SLEE; sleep resistance negates; otherwise 1 in 5 hits, rnd(10) turns; mhitu.c), chaotic, M2_STALK. Thrown food tames a domestic animal (mondata.h befriend_with_obj): any food for dogs and cats; for ponies and horses only vegetarian food (apple, carrot). Companion: homunculus sleep "puts you to sleep for several turns" is right; the Companion's elf-at-XL4 sleep resistance was not rechecked. Deaths: hill orc 174 on Dlvl 5-8; pony 151 on 5-8; homunculus 137 on 1-4; kitten 130 and little dog 121 on Dlvl 1-4 (378 across the cohort, some of them named pets).
-->

**Hill orcs** come in large groups, each hitting for d6 at speed 9. Fighting in a corridor is the right answer for orcs, because the group is the problem: one at a time they are easy, three at once are not. An orcish hero usually finds them peaceful, which is a real advantage on these floors.

**Ponies** have speed 16, a d6 kick and a d2 bite, and a hostile one is hard to get away from. A pony is a domestic animal, so a thrown apple or carrot tames it. A Knight starts with both.

**Homunculi** bite for 1d3 and put you to sleep for up to ten turns unless you are sleep resistant. Alone, one is trivial. With anything else in sight, sleeping is how you die, so kill it first or leave. It follows you on the stairs, which makes it one of the few early monsters that does.

**Kittens and little dogs** are among the top killers on Dlvl 1 to 4, and the data can't say how many were once your pets. A kitten has speed 18 and bites for d6, so a hostile one is as dangerous as a giant ant. A pet that has gone wild can be won back by throwing it food; a tripe ration or a fresh corpse will do. One that has gone hostile from neglect is worth the trouble.

### What to do

Which of these are you fighting? If you can't tell, assume it is the one that kills you.

The routine is short. Fight on the stairs when you can, and take the other stairs when you can't. Throw things at anything slow. At under a third of your hit points, leave, rather than rest and hope. Learn the speeds in the figure: a monster of speed 18 or more can't be outrun and must be stopped by stairs or Elbereth; one of speed 9 or less can be outrun. Look at what you are about to fight on arrival, before you step off the stairs.
