# Part Two: The First Two Thousand Turns

## The opening turns

Of the games in the data that reached turn 1,000, 31% were dead before turn 2,000. The monsters that did it are the subject of [the chapter on early killers](#what-actually-kills-characters-early). This chapter covers the decisions that come first: what to do with your kit and your pet, when the first prayer works, how Elbereth behaves in 5.0, and what to leave alone.

{{figure:opening-deaths}}

*Share of games alive at turn 1,000 that were dead before turn 2,000, by role. Games that ended earlier are not counted, so the true rates are higher.*

Players pick their roles, and Monk and Barbarian attract people with some experience while Healer does not. Still, the order roughly follows starting hit points and armor.

### Know what your kit is for

<!-- audit
2026-12-25 starting inventories checked against u_init.c (5.0):
- Archeologist: a worn fedora raises the Luck baseline by 1 (timeout.c nh_timeout, baseluck += 1), so Luck moves from 0 to +1 at the next turn divisible by 600 and stays. Bullwhip is d2; pick-axe skill can reach Expert.
- Healer: 4 healing + 4 extra healing. healup() adds max HP only when the heal overflows: healing +1 (uncursed or blessed), extra healing +2 uncursed or +5 blessed (potion.c peffect_healing, peffect_extra_healing). Companion errors: none on this.
- Tourist: the potions are extra healing (2), not healing; 4 magic mapping; 10 random food items (u_init.c Tourist[]). The Companion said "a couple of healing potions". Camera: flash_hits_mon (uhitm.c): within 2 squares (dist2 < 9) a monster flees 3 times in 4, and at dist2 < 3 (adjacent) blindness has no timer, i.e. permanent; further away it lasts rnd(1+50/dist2) turns.
- Wizard: no food at all, and none added for orcs (u_init.c Wizard[], u_init_race).
- Knight: mounting fails if ulevel + tameness < rnd(20) (steed.c mount_steed), damage rn1(5,10) = 10..14. A starting pony has tameness 10 (dog.c initedog): XL1 fails 9 in 20, XL5 5 in 20, XL10 never.
- Rogue: the kit has a potion of sickness; only missiles (darts, arrows, shuriken) can be poisoned, not daggers (is_poisonable).
- Starting alignment record 0 for Cav, Pri, Tou, Val, Wiz; 10 for the rest (role.c initrecord).
-->

Most roles need no advice: wield what you start with and hit things. A few kits have a use people miss.

**Archeologist.** Wear the fedora. In 5.0 it raises your Luck by one, arriving at the next turn divisible by 600 and staying. That helps your prayers, as the prayer section explains. Wield the pick-axe, not the whip: it does d6 and is your best skill.

**Healer.** The eight potions are your hit points. A potion that heals past your maximum raises the maximum: one point for healing, two for extra healing, five for blessed extra healing. At level 1 your maximum is about a dozen, so any potion drunk in an emergency overflows. Drink them when you are in trouble and collect the gain anyway. The wand of sleep is a ray and bounces back off walls, so don't zap it at one next to you.

**Knight.** Walk for now. Mounting fails if your level plus the pony's tameness is below a d20 roll, and a fresh pony has tameness 10. At level 1 you fall off 45% of the time for 10 to 14 damage, most of your hit points. At level 5 it is still one try in four. At level 10 it cannot fail.

**Tourist.** The two potions are extra healing, the scrolls are magic mapping, and the darts are your only real weapon, so throw them from behind the pet. The camera is better than it looks: a flash from adjacent blinds a monster for good, and within two squares it also flees three times in four. A blind monster ignores Elbereth, so choose one or the other.

**Wizard.** You have no food. Hungry arrives around turn 750 and Weak around 850, so your first prayer is likely decided by hunger. Eat what you and the kitten kill. Take off the cloak of magic resistance before you read-test scrolls: destroy armor hits the cloak first.

**Everyone else.** Valkyries, Barbarians, Samurai and Cavemen can simply fight; follow the rest of this chapter anyway. Rangers and Rogues should shoot or throw before contact and melee only what is already hurt.

### The pet will not feed itself

Your pet's hunger clock starts at about turn 1,000. Five hundred turns later it is "confused from hunger" and down to a third of its hit points, and 250 turns after that it starves: turn 1,750 if it never eats. It eats fresh corpses whenever it stands on one, hungry or not, so it eats what dies near it. Let it. When something dies next to your pet, step off and don't take the meal unless you are Weak.

Pets also leave. One that is not adjacent when you take the stairs stays behind, and each 150 turns apart costs one point of loyalty. A starting pet has ten, so about 1,500 turns away is enough for it to go wild or hostile, and sooner if it would have starved in the meantime. That is the likely source of the 378 deaths in the data, out of 16,255, that name a kitten or little dog as the killer; some name the animal ("a kitten called Dot"). The data can't say how many were abandoned pets. Hitting your own pet does the same thing faster.

What a pet will fight changed in 5.0. At full health it attacks monsters up to two levels above its own; each fifth of health it loses lowers that by one, so at 60% to 80% it fights only its own level or lower. A little dog (level 2) takes on a gnome lord or a dwarf when healthy and never a small mimic. It attacks peaceful monsters freely and you pay nothing. It avoids a floating eye nine times in ten, and the tenth time it attacks and is paralyzed. A little dog or kitten moves at 18, which makes it the best answer to a giant bat.

On the stairs, wait until the pet is adjacent. One that is eating or trapped won't follow.

### The first prayer

<!-- audit
2026-12-25 prayer rules re-read in the 5.0 source:
- Timeout starts at 300 and drops 1 per turn (u_init.c, allmain.c). Major trouble is answered at timeout <= 200, minor at <= 100 (pray.c can_pray). A prayer that is too soon: timeout += rnz(250), Luck -3, god angered (pray.c prayer_done p_type 0 -> gods_upset).
- Major troubles: Weak hunger, HP <= 5 or HP*divisor <= maxHP with divisor 5 at XL1-5, 6 at XL6-13, 7 at 14-21 (maxHP capped at 15*XL), stoning, sliming, strangling, sickness, lava, cursed levitation, lycanthropy. Minor: cursed items, Hungry, blindness, stun, confusion (pray.c critically_low_hp, in_trouble). Prayer fixes Weak by resetting nutrition to 900.
- pleased(): record < 4 (STRIDENT): action = 1 if record > 0, else 0 on half of rnl(2) draws; action 0 fixes nothing. Off an altar action = rn1(Luck+2,1) capped at 3: action 3 (needed to fix minor trouble) has chance Luck/(Luck+2): 1/3 at Luck 1, 3/5 at Luck 3. At Luck 0 minor troubles are never fixed.
- Start record: 0 for Cav, Pri, Tou, Val, Wiz (role.c). xkilled adds mtmp->malign: set_malign gives always-hostile and coaligned 0 (neutral hero vs newts, jackals, rats), always-hostile not coaligned max(5,|align|), other hostile coaligned 3 or more, other hostile not coaligned |align| (makemon.c set_malign, mon.c xkilled).
- New timeout after a successful prayer is rnz(350): over 300,000 simulated draws, median 349, 75th percentile 582, 90th 880, 99th 1892; chance a repeat major-trouble prayer works after 300 / 500 / 1000 turns is 66% / 88% / 94.5%.
- Luck < 0 fails every prayer; Friday the 13th sets the Luck baseline to -1 (timeout.c, allmain.c). Mirror broken: Luck -2 (dothrow.c, uhitm.c).
- Companion errors: Rule 4 says prayer "will almost certainly save you" with decent alignment; it misses the alignment-0 coin flip for five roles.
-->

Your god answers a prayer about serious trouble once the prayer timeout is 200 or less. It starts at 300 and drops by one a turn, so a real emergency is answered from about turn 100. The old advice to wait a thousand turns is wrong, and has cost players a prayer that would have worked.

Serious trouble means Weak from hunger, choking, stoning or sliming, food poisoning or illness, lycanthropy, cursed levitation, or low hit points. Low is 5 or fewer, or a fifth of your maximum or less, at levels 1 to 5 (a sixth at 6 to 13). At 16 maximum the number is 5; at 40, 8. There is a gap between "too healthy to pray" and "one hit from dead", and at 6 hit points a dwarf with a mattock lives in it. Escape or Elbereth first; pray when you can't.

Three things disappoint a first prayer.

*Alignment zero.* Valkyries, Wizards, Priests, Cavemen and Tourists begin at alignment 0; the other roles begin at 10. At zero your god does nothing half the time, which is a coin flip at the worst moment. Any positive alignment is enough for your god to fix your worst problem, so kill something hostile before you need it. What counts is not obvious. Killing an always-hostile monster of your own alignment earns nothing, and for a neutral hero that includes newts, jackals and sewer rats. Always-hostile monsters of a different alignment are worth at least 5, so a lawful or chaotic hero gets it from anything hostile, and a neutral one wants a kobold or a goblin.

*Minor trouble.* Off an altar, at Luck 0, your god fixes only major trouble. Praying because you are merely Hungry, or because your armor is cursed, gets "You feel that your god is pleased" and nothing else, and resets the timeout. Minor trouble is fixed only when Luck is above zero, and then only some of the time: one prayer in three at Luck 1.

*Luck below zero.* Every prayer fails. That includes a Sokoban shortcut, a killed peaceful (half the time) and a broken mirror. On a Friday the 13th your Luck is -1 from the start and no prayer works at all.

A prayer made too soon is worse than none: it costs 3 Luck and angers your god. After a good prayer the next timeout is random and wide: half of them are 350 or less, one in ten is over 880. A second major-trouble prayer works two times in three after 300 turns, nine times in ten after 500, and nineteen times in twenty after 1,000.

<!-- audit
2026-12-25 food: Hungry at nutrition <= 150, Weak <= 50, start 900, ration 800, cram 600, lembas 800, tripe 200 (eat.c newuhs, objects.h). Corpse age: always safe under 30 turns, always tainted past about 175 (eat.c; Companion audit 2026-05-18).
-->

Food is mostly a prayer question for the first thousand turns. You start with 900 nutrition and use one a turn. Eat fresh corpses (under 30 turns old) and save the rations for levels where nothing is edible. If you are Weak and the prayer is available, pray: it resets you to 900. Don't pray for Hungry.

### Elbereth, 5.0 version

<!-- audit
2026-12-25 Elbereth checked against 5.0 (engrave.c, monmove.c, mon.c, allmain.c, hack.c):
- Engraving is now an occupation (engrave.c engrave()): fingers in dust write 10 characters per action, so Elbereth takes one action and exists from then on; a dulled weapon or a gem writes 1 character per action. The Companion's "instant/several turns" table is right for 5.0 only in effect.
- Nothing in 5.0 smudges or erases an engraving because a monster was frightened by it: sengr_at is called only from onscary (monmove.c), teleport.c and the hypocrite check (mon.c); distfleeck sets scared for an adjacent monster and calls monflee for rnd(10) turns, rnd(100) one time in seven. The older rule (a scared monster erases it one time in seven) is from memory of 3.6 and not checkable here.
- Ways it wears: monsters acting on their own square (monmove.c wipe_engr_at), you fighting, throwing, kicking, applying a whip or digging (uhitm.c, dothrow.c, dokick.c, apply.c, dig.c: u_wipe_engr), you leaving the square (hack.c maybe_smudge_engr, up to rnd(5) characters on the old and new squares), and a random scuff of 1 to 3 characters on 1 turn in 40+3*Dex (allmain.c). Being hit does not scuff (mhitu.c has no wipe call).
- Each dust character becomes a random symbol with probability 1/25 when written (engrave.c): 28% of Elbereths. Matching is case-insensitive and needs the whole engraving to be the word (sengr_at strict).
- Ignored by humans and elves (S_HUMAN), unique monsters, minotaurs, shopkeepers and guards, priests in their temple, blind and peaceful monsters, the Riders, Angels, lawful minions and the Wizard; dead in Gehennom and the endgame (monmove.c onscary). A scared monster with no square to move to attacks anyway (monmove.c panicattk).
- Hypocrisy (mon.c setmangry): any attack from the square deletes the engraving, whatever its kind, if the target would have respected it or is peaceful, and costs 5 alignment (rnd(5) if record <= 5). Companion's audit of 2026-05-23 confirmed for thrown, zapped and cast attacks.
-->

Elbereth in 5.0 is a different tool from the one in older guides. Write it with `E`, `-` for your fingers, and the word; if something is already written there, answer no to adding to it. It takes one action. Look at it afterward with `:`: more than one dust Elbereth in four is misspelled, and the game says "You write in the dust" either way.

A monster that is next to you, would respect the word, and sees you standing on it, turns and runs for a few turns. It does nothing else:

- Anything at range keeps firing. Archers, spell-casters and gnomes with crossbows ignore it; break line of sight instead.
- Humans and elves, minotaurs, shopkeepers, guards, uniques and blind monsters walk through it.
- A frightened monster with nowhere to go attacks anyway. A dead-end corridor with three more behind the first is that case.

Better than before: a monster being scared no longer smudges it, and being hit no longer scuffs it. You wear it out yourself. Standing on it scuffs it about once in 80 turns, and stepping off it smudges it, so a long rest needs a look at the word every few turns.

Worse than before: any attack from the square, melee, thrown, fired, zapped or cast, deletes the engraving whatever it was made of, and you lose alignment and get "You feel like a hypocrite". The wipe only happens when the target would have respected it, so hitting a human or a blind monster from Elbereth is free. It also kills the old Rogue habit of standing on Elbereth in a doorway and throwing daggers at whatever waits outside.

So write it to stop fighting, not to fight: when you are hurt and can't leave, and before the dwarf has made the last of your hit points. Then quaff, eat, change weapons, put on armor, wait for the pet. When you want the fight back, step off. Burning it with a wand of fire or lightning stops the scuffing, but your own attacks still erase it.

A scroll of scare monster does the same thing without the engraving's weaknesses, but turns to dust if you pick it up the wrong way. Pick one up once; after that, drop it only where you mean to leave it.

### Fight on the stairs

<!-- audit
2026-12-25 stairs and resting:
- Only some monsters follow you across a staircase: your pets, a shopkeeper you owe, the Wizard, and adjacent monsters flagged as stalkers that are not fleeing (mondata.c levl_follower, dog.c keepdogs). Of the early killers in the data only the homunculus is a stalker (monsters.h M2_STALK): giant bat, dwarf, dwarf lord, rothe, giant, soldier and fire ants, gnome and gnome lord, hill orc, hobbit, small mimic, pony, jackal and giant spider are not. Zombies and imps are stalkers too.
- 5.0 hit point regeneration below level 10 is a per-turn chance of (level + Con)% to heal 1 HP when not encumbered (allmain.c regen_hp); 3.4.3 healed far more slowly at low level.
-->

Almost nothing on the first eight levels follows you up or down a staircase. The monsters that do are your pets, a shopkeeper you owe, and adjacent "stalkers" that are not running away: zombies, imps, homunculi. Giant bats, dwarves, rothes, ants, gnomes, hill orcs and mimics stay behind. This is the most reliable escape the early game offers, and few players use it. Fight on the stairs when you are unsure, and when your hit points are under half, go up and rest there.

Resting works better in 5.0 than it used to. Each turn you heal a point with probability (level + Constitution) percent, so at level 1 with Con 16 you recover about one hit point in six turns, and a hundred turns of `20s` puts back most of a level 1 hero's health. Monsters you left are still on the level when you return, so the stairs buy time, not a kill. Use the time to put on armor, eat and let the pet catch up.

### Unknown items on the first four levels

<!-- audit
2026-12-25 supply chests (mklev.c): every level above the Oracle has a 2/3 chance of one chest (2/3) or large box (1/3), locked 5/6, holding a potion of healing (half the time, sometimes two) or one of extra healing, speed, gain energy, enchant weapon, enchant armor, confuse monster, scare monster (rerolled if cursed), wand of digging, or a healing spellbook. The level with the Mines stairs gets a food ration (3/5), cram or lembas.
2026-12-25 scroll probabilities per 1000 (objects.h): identify 180, light 90, enchant weapon 80, remove curse 65, enchant armor 63, teleportation 55, destroy armor 45, create monster 45, magic mapping 45, amnesia 35, fire 30, punishment 15. Destroy armor picks the cloak first, then body armor, with a 1/4 chance each that a helmet, gloves, boots or shield replaces the choice (do_wear.c some_armor).
2026-12-25 fountains (fountain.c): a quaff rolls 1-30; 23 is a water demon, a wish only if rnd(100) > 80 + level (17% at Dlvl 3); 21 poison, 22 snakes, 28 a nymph.
2026-12-25 #force (Companion audit 2026-12-03, lock.c): a blade breaks about 0.7% a turn against a 6% a turn chance to open, about one attempt in ten; a blunt weapon destroys the box a third of the time and shatters potions.
2026-12-25 engrave-testing a wand uses a charge (engrave.c zapwand/zappable); digging, fire and lightning identify themselves.
-->

Every level above the Oracle has a two in three chance of a supply chest, new in 5.0 and the best thing in the early dungeon. It is usually a chest, sometimes a large box, usually locked, and holds at least one item for staying alive: half the time a potion of healing, otherwise extra healing, speed, energy, enchant armor or weapon, confuse monster, scare monster, a wand of digging or a healing spellbook. Open every box you see on those levels. A lock pick, key or credit card opens one safely; forcing it with a blade breaks the blade about one time in ten, and bashing it with a blunt weapon wrecks the box a third of the time, potions included. The level with the Mines stairs holds food the same way.

For unknown scrolls, a shop price is the first test: the cheapest scroll, 20 zorkmids before markup, is identify, and identify is also the most common scroll (18%). Reading the rest at full health is a fair gamble. Destroy armor (4.5%) takes your cloak, amnesia (3.5%) takes some of your map and discoveries, fire (3%) singes, punishment (1.5%) chains a ball to you. None of them kills a healthy character. Potions are riskier and rarely worth drinking: sleeping with a monster nearby is the usual way they hurt.

Don't quaff from fountains. A quaff has a 1 in 30 chance of a water demon, which grants a wish only about one time in six at Dlvl 3 and otherwise usually kills a level 1 character.

Engrave-test wands. `E`, then the wand letter, gives a message that identifies some outright (digging, fire, lightning) and narrows the rest. It uses a charge, and it is still the cheapest information in the early game.

### What not to do on levels 1 to 4

- **Don't take the Mines stairs because they were the first stairs you found.** [The next chapter](#mines-sokoban-and-the-order-to-do-them) says when to go.
- **Don't pick up gray stones.** One kind is a loadstone, which is heavy and cannot be dropped. [The nethackrc](#nethackrc) keeps them out of your pack; if you see one anyway, kick it, and if it doesn't move, leave it.
- **Don't melee a floating eye.** The blue `e` paralyzes you for a long time if you hit it while it can see. Throw things or walk around.
- **Don't leave the pet.** A few turns of waiting is cheaper than losing it.
- **Don't kill peacefuls.** It costs five alignment and, half the time, a point of Luck, and that is your next prayer.
- **Don't go below Dlvl 4 weak.** Rothes, soldier ants and dwarves with mattocks live on Dlvl 5 to 8. I would rather reach Dlvl 5 at experience level 5.
- **Don't stay Hungry.** Eat at the message, and keep a ration for the day the level has no corpses.
