## The invocation and the Planes
<!-- audit
2026-12-25 (checked against the 5.0 source; Companion audit lines carried over where used):
- Invocation (spell.c:231-310 deadbook): you must stand on the vibrating square and not on stairs (invocation_pos); the Book must not be cursed; you must carry the Bell and the Candelabrum (u.uhave.bell, u.uhave.menorah); the Candelabrum must have exactly 7 candles and be lit; the Bell must have been rung within the last 4 turns, (moves - age) < 5; Bell and Candelabrum must be uncursed; any other situation: "a feeling that something is amiss" and the dead are raised (1 in 3 a master lich or nalfeshnee, plus undead around you; spell.c:296-318). Reading the Book has no delay (objects.h: oc_delay 0).
- Bell of Opening: 3 charges at creation (mkobj.c:1048); every ring spends one (apply.c:1203-1255), and with no charge on the square it "makes no sound"; a charged ring on the square: "unsettling shrill sound" and the age is set. A cursed Bell summons undead.
- Candelabrum: lighting it anywhere but the square halves each candle's remaining life (apply.c:1366-1371).
- On success: mkinvokearea (mklev.c:2410-2600): "The floor shakes violently under you!", walls within 6 squares crumble, ring 1 (the 8 squares around you) becomes room with fire traps, rings 2-3 room, rings 4-5 moat (two squares wide), ring 6 room; a down stair appears under you; u.uevent.invoked set, achievement recorded; udemigod set and the Wizard clock shortened to d(2,6) turns (spell.c:290-295).
- Sanctum (sanctum.lua): noteleport, hardfloor, nommap, non-diggable; nine hostile aligned clerics, five demons (horned devil, barbed devil, erinys, marilith, nalfeshnee), liches and vampires; a ring of fire traps around the temple building; invisible barrier between east and west halves. The high priest carries the Amulet (priest.c:260-263). Offering the Amulet on Moloch's own altar: Moloch "mercilessly snuffs out your life" (pray.c:1544-1555).
- 2026-05-21 (Companion): bones convert a real Amulet to a fake; a wished-for Amulet is a fake; only the real one is accepted on the Astral altar (end.c:1413-1414).
- Real Amulet needed to climb out the top: from Dlvl 1 the up stair takes the real-Amulet bearer to the Plane of Earth (do.c:1503-1510); without it climbing out is done(ESCAPED) (dungeon.c:1527-1531). "(with a fake Amulet)" is the death-reason suffix for that case (end.c:1413).
- 2026-05-19 (Companion): Amulet pickup wish fires on the next moveloop iteration once (allmain.c:446-451); Mysterious Force: Gehennom only, never on the bottom 4 levels, trigger 1 in (4 + times fired), odds 3 + alignment, same-level outcome 1/4 L, 1/3 N, 1/2 C (do.c:1541-1565); level teleport blocked while carrying the Amulet (teleport.c:1185-1189). Verified again 2026-12-25.
- 2026-12-05 (Companion): casters carrying the Amulet pay rnd(2*energy) extra Pw per cast attempt (spell.c:1299-1311).
- Planes (earth.lua, air.lua, fire.lua, water.lua): you arrive on Earth at (69,16) with an Elvenking and a minotaur; Earth exit portal anywhere but the arrival corner; Air: arrive x 1-24, portal x 57-78; Fire: arrive (71,16), portal anywhere outside the SE corner; Water: arrive x 0-25, portal x 51-75 inside an air bubble; Astral: arrive bottom centre x 29 or 45, y 15. The new plane has no portal back: only the exit portal is placed. Entering the endgame is one-way (do.c:1640 cant_go_back). All planes: noteleport, hardfloor; Earth, Fire, Water shortsighted.
- 2026-05-19 and 2026-05-31 (Companion): Plane of Water drowning honors life saving; Breathless prevents it; self-zapped teleportation prints "A mysterious force prevents you from teleporting!"; Plane of Earth arrival cavern holds an Elvenking and a minotaur (earth.lua:55-56); farlook on an Astral altar reveals alignment only when adjacent (pager.c:744-754). Companion 2026-12-03: Elvenking has a guaranteed pick-axe, the minotaur a wand of digging; air storms and clouds (timeout.c:1852-1888); the `;` class genocide needs a blessed scroll (read.c do_class_genocide).
- Astral (astral.lua): three temples (west 7,9; centre-top 37,5; east 67,9) with altars of random alignment; every temple has a priest of its alignment, peaceful until offended (priest.c:253); each court holds six aligned clerics and six Angels of mixed alignment, the cross-aligned ones hostile; the three Riders are placed hostile near the temples; the walls are non-diggable and non-passwall. Entering a temple prints "a sense of peace" if its priest is coaligned and you are in good standing, "a forbidding feeling" otherwise (priest.c:470-492).
- Wrong altar: adjalign(-99), "Fortunately, ... permits you to live", done(ESCAPED), recorded as "escaped (in celestial disgrace)" (pray.c:1566-1575, end.c:1411). The Amulet is consumed before the alignment test (pray.c:1535-1540).
- Riders: Death LVL 30 speed 12 MR 100, two touches 8d8 AD_DETH (monsters.h:3144); AD_DETH on the hero: rn2(20) 17-19 touch of death unless magic resistance (then it falls through to drain), 5-16 permanent HP drain, 0-4 nothing (uhitm.c:3837-3873). Scare monster and Elbereth do not affect Riders (monmove.c:249-253). Companion 2026-07-30: Famine/Pestilence downgrade the second attack to a stun if the first landed that turn; eating a Rider corpse is fatal; wand of death heals Death; prayer works on Astral (pray.c:2265, 2307).
- Priests/Angels on Astral killed 11 cohort characters carrying the Amulet; the three wrong-altar offerings are "escaped (in celestial disgrace)" in the xlogfile.
-->

Of the 407 cohort games that took the Amulet from the high priest, 335 ascended. That is 82%. The other 72 fell in four places: to a Rider on the Astral Plane, to something else on the Astral Plane, on the elemental planes, and on the climb out. This chapter is the ritual first, then those four, in the order you meet them.

### The invocation

You stand on the vibrating square with the Bell, the Candelabrum and the Book. For the invocation to work, all of the following must be true:

- You are on the vibrating square, and the square is not under a staircase.
- The Candelabrum has seven candles on it, and is lit.
- You have rung the Bell on the square within the last few turns (the game allows four).
- None of the three is cursed. A cursed Book reads as scrambled and does nothing; a cursed Bell or Candelabrum makes the invocation fail with a message and nothing else.
- You carry all three.

Do it in that order: light the Candelabrum, ring the Bell, read the Book. Reading the Book takes no time, so the four-turn window is wide. If one of the conditions is wrong, the game tells you something is amiss and you have **raised the dead**: sometimes a master lich or a nalfeshnee, plus undead around you. Do not practise.

Two limits are easy to forget. The Bell has three charges, and every ring uses one, anywhere, so don't ring it for fun. A Bell with no charge makes no sound on the square. A scroll of charging puts charges back, up to five. Light the Candelabrum on the square, not before: each time it is lit elsewhere the candles lose half their remaining life.

When it works, the floor shakes, the maze walls near you crumble, and a stair leading down appears under your feet. The area it clears is worth reading: the eight squares around you become fire traps, then two rings of clear floor, then **a moat two squares wide**, then more floor. You will cross all of that again on the way up, carrying the Amulet. Have a plan for the water before you read the Book, not after: levitation, water walking, or ice. Fire resistance covers the ring of traps.

The invocation also starts the Wizard's harassment clock if his death has not already, and shortens its first wait to a couple of dozen turns at most. Expect the first interruption soon after you descend.

### The Sanctum

You arrive on the east side of a level with no map and no teleportation. The temple of Moloch is on the west side of an invisible barrier, enclosed in a building ringed by fire traps, and the door into it is secret. The level holds nine hostile priests of Moloch, five named demon kinds (a horned devil, a barbed devil, an erinys, a marilith, a nalfeshnee), liches and vampires. It is the busiest level in the game, and nothing you have used so far makes it quiet: Elbereth is ignored, you can't dig, and you can't teleport. The cohort lost 13 characters who performed the invocation and never lifted the Amulet: three to priests of Moloch, one to the Wizard, two to cockatrice petrification, one to her own death ray, and the rest to one-off monsters.

The high priest carries the Amulet. He casts spells, summons, and hits hard in melee. Kill him at range if you can. A wand of death works on him. When he dies the Amulet is on the floor. Pick it up.

**Take the wish.** The moment the Amulet is in your pack, you are granted a wish before your next move. You get exactly one, and the game does not wait while you think about the list, so decide it before you enter the Sanctum. Spend it on what the climb will need: the missing resistance, or armor.

**Never offer this Amulet on Moloch's altar.** The altar in the Sanctum is the high altar of the enemy. Offering the Amulet there kills you. The offering belongs on the Astral Plane.

If the crowd at the Sanctum's stairs is more than you can handle, go back up. Monsters adjacent to you follow you on the stairs, and only those. A fight at the top of the stairs against three followers is easier than the fight in the room.

### The climb

Your goal is the top of the Dungeons of Doom, forty or more levels above you. Every staircase has to be walked, because you cannot level teleport while carrying the Amulet, and digging up only drops rocks. Four things work against you:

- **The Wizard of Yendor** teleports to you, summons monsters, and steals the Amulet with his claw. Kill him quickly each time; he comes back.
- **Covetous monsters** and demon lords can reach you the same way.
- **The Mysterious Force**, in Gehennom only. Each time you climb a staircase there is a chance (starting at one in four, and lower every time it fires) that a force grabs you. Then you stay on the level, moved to a random spot, or you are sent down one to three levels. Lawful characters are sent down most often and farthest; chaotic ones lose at most one level, and stay put half the time. It doesn't fire on the bottom four levels of Gehennom, and it stops when you leave Gehennom. Even so, it is the reason the climb takes longer than the descent.
- **No Elbereth below the Castle**, so rest where a scroll of scare monster lies, or not at all.

Casters should drop the Amulet to cast: carrying it costs an extra random amount, up to twice the spell's cost, on every attempt, whether or not the spell succeeds.

The first obstacle is the one you made: the island and its moat. After that, run. Dig through maze walls toward the up stairs. Don't fight what you can leave behind. Six of the 72 died on this stretch: to a captain on Dlvl 47, an Archon, two cockatrices, Demogorgon, and a captain who petrified a character on Dlvl 1. Two more reached Dlvl 1 and walked out of the top stairs without the real Amulet, one of them carrying a fake.

**Only the real Amulet counts.** A bones file turns a dead adventurer's Amulet into a fake, and a wish for the Amulet gives a fake. The only real one is on the high priest. If you have picked up any other, you will find out on Dlvl 1, or on the Astral altar, and not before.

### The planes

From Dlvl 1, the up stairs take you into the Plane of Earth if and only if you hold the real Amulet. There is no way back. On each plane you arrive in a region and have to find a magic portal to the next; the portal on the other side is not placed, so you can't return. Four planes, then Astral.

{{figure:amulet-failures}}
*Where the 72 Amulet carriers who did not ascend ended, from the cohort.*

**Earth.** You land in a small cavern in the south-east corner with an Elvenking and a minotaur, who carry a pick-axe and a wand of digging respectively. Take the tools. The rest of the plane is solid rock with caverns scattered in it, earth elementals, stone giants and rock trolls among them. The portal is in one of the other caverns; dig to it. No cohort character died here.

**Air.** An open sky of drifting clouds and air elementals that hit many times a turn. You arrive at the west end and the portal is at the east, so head east. Storms occasionally throw lightning bolts across the plane that can destroy wands and rings; being inside a cloud when thunder breaks leaves you helpless for three turns. Shock resistance or reflection helps; keep spare charged items in a bag. Seven of the ten elemental-plane deaths were here: an air elemental, a yellow dragon and a green dragon, a captain, a disintegration blast, a character caught in her own death field, and one who picked up an artifact that did not like him.

**Fire.** Lava and fire traps, fire elementals, hell hounds. Fire resistance is the entire price of admission. One cohort death.

**Water.** An open sea with air bubbles to stand in, and giant eels and krakens that drown you. You arrive in the west and the portal is in a bubble in the east. A blessed scroll of genocide on `;` takes them all. Two cohort deaths, to a kraken and a water elemental.

On every plane, self-teleportation fails and the game says a mysterious force prevents it. A wand of teleportation still moves monsters away from you. Confused gold detection shows the portal as a trap, in any plane.

### Astral

You arrive at the bottom of a large symmetric map, in front of three temples: one to the west, one in the middle at the top, one to the east. Each altar has a random alignment, so you can't tell which is yours from where you stand. The walls cannot be dug through or walked through, and some doors are locked. You are in a hurry.

**Which altar?** If you offer the Amulet at the wrong one, the other god takes it, your game ends with you alive, and it does not count as an ascension. The cohort has three of these, logged as "escaped, in celestial disgrace". Two ways to tell:

- Look at an altar with `;` when you are adjacent to it. From farther away you see only "aligned high altar".
- Walk into the temple. If its priest is of your alignment you feel a sense of peace; if not, a forbidding feeling. Temple priests start out peaceful, so the test costs nothing, though some of the doors are locked.

You must stand on the altar and offer the Amulet. Your god takes it, and you ascend.

**The Riders.** Death, Famine and Pestilence are on the level from the start, each near one temple, and they are hostile. They are level 30 and speed 12, they see invisible, they fly, they regenerate, and they hit twice a turn for 8d8. Elbereth and scare monster do not affect them. They cannot be killed for good. A corpse revives: Death after at least 6 turns, Famine and Pestilence after at least 12, and in every case within 67. Eating a Rider corpse kills you. Killing one is therefore useful only as a pause of a few turns, and a pause is enough to reach an altar from the next room. Reaching the altar is the plan.

What each does, and what protects you:

- **Death.** Each touch rolls: three times in twenty it is the touch of death, which kills outright unless you have magic resistance, and then it drains you instead. Twelve in twenty drain your maximum hit points for good whatever you wear, and five in twenty do nothing. Magic resistance is the single most useful thing to wear here. A wand of death does not kill him; it heals him.
- **Famine.** Each touch drains 40 to 79 turns of hunger on top of the damage. Eat before you arrive, and carry food.
- **Pestilence.** Each touch can start an illness with a short clock. Sickness resistance prevents it. Otherwise a unicorn horn or a prayer cures it, and prayer works here.

The data give a different order from the usual advice. Of 389 characters who reached Astral, 33 (8.5%) were killed by a Rider: Death 14, Famine 10, Pestilence 9. Famine is nearly as common as Pestilence, not much less. Another 11 of the 54 Astral deaths were clerics and Angels from the temple courts, 6 were ordinary monsters (a knight and a caveman player-monster, an orange dragon, a minotaur, a baluchitherium, an Olog-hai), 3 offered at the wrong altar, and one quit.

From that list, what matters on Astral, in order: **Magic resistance** against Death. **Speed**, because the Riders move at 12 and you can outpace them in speed boots. **A short route**: pick an altar before you go, via the peace test, and walk straight there along the wall. **Hit points and a way to heal**, because Famine and Death both lower what you have. **A last escape**, an amulet of life saving, which is the best thing on the level to have.

The horde is mixed. Moloch's own priests and Angels are hostile to everyone; the aligned ones are hostile only when their alignment is not yours. If you feel boxed in, a ring of conflict turns the crowd on itself.

Offer the Amulet at the right altar, and the game is over, with you the winner. In the cohort, 335 of the 389 who got this far did. By alignment it hardly matters: 111 of 132 lawful, 132 of 149 neutral, 92 of 108 chaotic.

### What to have on you

The failures above point at a short list. None of it is new, but this is the chapter where the lack of any one item is paid for.

- **Magic resistance, worn.** Death's touch, Orcus's and the Wizard's spells. It is the one item the Riders, the Sanctum and Gehennom all test.
- **Reflection** for dragon breath and wands. Dragons killed several Amulet carriers, on the Air plane, on Astral and in Gehennom.
- **Fire resistance** for the ring of traps after the invocation, the Sanctum's fire traps and the Plane of Fire.
- **Sickness resistance or a unicorn horn** for Pestilence, and **food** you have already eaten once, for Famine. Do not start the last climb hungry.
- **A way over water**, twice: the two-square moat around the invocation stairs on the way back, and the Plane of Water. Levitation does both; so does water walking, for the moat.
- **A digging tool**, for the maze climb and the Plane of Earth. Take the Elvenking's pick-axe if yours is gone.
- **A scroll of scare monster** to drop and stand on when you must rest on the climb. Pick it up only once.
- **A life-saving amulet**, if you have one. It saves you from the Death roll, from drowning on Water, and from the final mistakes.
- **The real Amulet,** not a wished-for one.

By role, the sample is small, but it is all we have: of those who reached Astral, 24 of 25 Priests ascended, 37 of 40 Tourists, 25 of 27 Rogues, 43 of 50 Valkyries, 54 of 66 Wizards, 30 of 39 Barbarians and 24 of 32 Samurai. The spread is within what a few dozen games produce, so don't read a role's name as a verdict; read the Rider tally above as the message, and bring magic resistance.
