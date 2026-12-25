## Gehennom
<!-- audit
2026-12-25 (checked against the 5.0 source; Companion audit lines carried over where used):
- Gehennom has 20 to 24 levels (dungeon.lua, base 20 range 5): Valley first, Sanctum last, the vibrating-square level second to last (Invocation_lev, dungeon.c:2017). Special level ranges within Gehennom: Asmodeus 2-7, Juiblex 4-7, Baalzebub 6-9, Orcus 10-15, wizard1 11-16 with wizard2 and wizard3 the next two levels, fakewiz1 and fakewiz2 in the four levels above the invocation level (base -6 range 4), Vlad's Tower branch on Gehennom level 9-13 (dungeon.lua).
- 2026-05-18 (Companion): Valley of the Dead has noteleport + nommap + non-diggable walls; 2026-12-25: it is also hardfloor (valley.lua:10): you cannot dig down there. wizard1/2/3, tower1-3 (Vlad), sanctum and the Elemental Planes are hardfloor too; the invocation level cannot be dug (Can_dig_down, dungeon.c:1649). Asmodeus, Baalzebub, Juiblex, Orcus and the fake wizard levels are not hardfloor.
- Valley layout (valley.lua): arrival region lower right (58-72, 9-18); temple of Moloch at far left (1-5, 6-14); down stairs top left (1,1); three graveyards.
- Elbereth is ignored in Gehennom and in the endgame; scare monster scroll still works (monmove.c:241-305, teleport.c:62-70). 2026-05-19 (Companion): onscary returns FALSE for Inhell || In_endgame.
- 2026-12-03 (Companion): Gehennom prayer: "can't help you" then angrygods unless rnl(record)==0 (pray.c:2307-2313); dropped potions on hot Gehennom floors boil 50% (30% blessed), oil immune (do.c:318-346); teleport blocked on any Gehennom level where a demon lord or prince is present, including a follower (teleport.c:21-35); fire trap without fire resistance lowers max HP (trap.c dofiretrap).
- 2026-07-30 (Companion): only Asmodeus/Baalzebub/Juiblex/Orcus have their own levels; Yeenoghu and Demogorgon are G_NOGEN (monsters.h:3130 for Demogorgon). Orcus speed 9 (monsters.h:3079). 2026-12-25: demons gate in other demons (minion.c msummon): an ordinary demon sometimes brings a demon lord (1 in 20) and a lord sometimes a prince (1 in 50); this is how Demogorgon and Yeenoghu show up.
- 2026-05-19 (Companion): Asmodeus carries wands of cold and fire (makemon.c:804-807); Baalzebub bites for poison Str drain and gazes to stun; his lair is beetle-shaped; Orcus drops a magic lamp or a magic marker 50/50 (orcus.lua:107-111); Orcus is created with a wand of death (makemon.c:506-507); his touch of death is a spell, stopped only by magic resistance. Juiblex: speed 3, engulf for disease 4d10, acid spit 3d6 (monsters.h:3055).
- Bribery (minion.c:demon_talk, makemon.c:1397-1401): only Geryon, Dispater, Baalzebub and Asmodeus (MS_BRIBE). They are created peaceful and invisible. Demand = cash x (20..100 + 20 if in own lair)% , halved for a hero of the same alignment sign (lawful princes); a paid prince vanishes from the game (mongone); an underpaid one may still leave if rnd(5*Cha) exceeds the shortfall; otherwise he turns hostile. Wielding Excalibur or Demonbane makes princes hostile (2026-12-03 Companion).
- Down stairs are inside the lairs of Asmodeus (13,7; walls 0-20 x 0-11 non-diggable), Baalzebub (44,6; walls 0-47 x 0-12 non-diggable) and under Orcus (33,15) (asmodeus.lua, baalz.lua, orcus.lua). Juiblex: stairs down on the west edge, up on the east (juiblex.lua:60-61). Asmodeus and Baalzebub lairs have sleeping-gas and anti-magic traps.
- Vlad's Tower (tower1-3.lua): hardfloor, noteleport, non-diggable; entered by the branch stairs at the bottom (tower3), Vlad at the top with 3 vampires and 3 vampire ladies in niches. Candelabrum is Vlad's starting item (makemon.c:1353). Two chests in the niches hold 4-8 wax candles and 4-8 tallow candles (tower1.lua:63-71). Vlad: level 28, speed 26, weapon 2d10 and a level-draining bite (monsters.h:2313).
- Vlad's throne (sit.c:236-353): one sit in three triggers (rnd(6) > 4), then 1 of 13: 1-4 wish (and the throne disintegrates), 5 level drain, 6 grease everything and glib hands 100-200 turns, 7 lose an intrinsic, 8 level-teleport to the vibrating-square level (not if you carry the Amulet), 9 three demons, 10 confused blessed remove curse, 11 polymorph, 12 acid rnd(80) (rnd(16) resistant), 13 attribute shuffle. 2026-05-19 (Companion): so about 4/39 per sit is a wish.
- Wizard's tower (wizard1-3.lua, fakewiz1/2.lua): the three tower levels are consecutive; wizard1 is the shallowest and holds the Wizard (asleep on the Book, with a hell hound and a vampire lord) on an island inside a moat of krakens, giant eels and piranhas; wizard3 is the deepest and holds the portal to fakewiz1. fakewiz1 has the portal in a closet at (4,4) with a lich, a vampire lord and a kraken; fakewiz2 has the same closet with a random amulet and no portal. Every wizard level is noteleport and hardfloor. The tower interior is non-diggable and non-passwall.
- 2026-12-05 (Companion): after the Wizard is first killed (or the invocation happens first), udemigod is set; intervene() fires every 50-249 turns: nervous (2 in 6), curse items, aggravate, nasty monsters, resurrect the Wizard (wizard.c:785-821, allmain.c:363-368); random generation rate doubles to 1/25 in Gehennom (allmain.c:160); prayer timeout grows. The invocation shortens the first wait to d(2,6) turns (spell.c:293-297).
- Bell: created with 3 charges (mkobj.c:1048); every ring spends one; a Bell with no charge "makes no sound" on the vibrating square (apply.c:1203-1217). Lighting the Candelabrum anywhere but the vibrating square halves each candle's remaining life (apply.c:1366-1371).
- 2026-05-19 (Companion): blessed scroll of genocide on L removes all four lich kinds; the Wizard is not an L.
-->

Gehennom is a very long maze with a few fixed rooms. You will not explore it. You need three things from it (the Candelabrum, the Book, and the way to the Amulet), plus enough survival kit to walk past everything else. This chapter is the routing: what is different, which levels need what, and in what order the objectives fall.

### What changes when you go down

**Prayer is gone.** Your god cannot help you in Gehennom, and praying is more likely to anger them than not. Hit points, hunger, and curses are now yours to deal with from your pack. This is what the Castle shopping list is for.

**Elbereth is gone.** Engraved Elbereth does nothing here, or on the Elemental Planes and Astral. A scroll of scare monster still works everywhere, against everything except the Wizard, Angels, Riders, lawful minions, humans, and uniques. If you have a spare one, standing on it in a maze corridor is the one rest-and-recover place Gehennom gives you. Pick it up once; the second time it turns to dust.

**Teleportation is unreliable.** The Valley, the Wizard's levels and the Sanctum forbid it outright. On the other levels it fails while a demon lord or prince is present, including one that followed you down the stairs.

**The floor is hot.** A potion you drop or throw onto Gehennom ground has about an even chance of boiling away (a blessed one about a one in three; oil doesn't). Keep potions in a bag.

**Fire and lava.** Fire traps are everywhere, and each one without fire resistance also lowers your maximum HP. Lava kills: molten lava was the single most common cause of death in the cohort among characters who died in Gehennom proper, 12 of 111. A wand of cold turns lava to ground. Levitation gets you across. Fire resistance alone only gives you a few turns to climb out.

**Mazes, and a map that won't help.** Nearly every level is a maze with a minotaur or two, and the walls are diggable except where noted. A pick-axe or wand of digging is how you move: dig sideways toward the stairs and dig down where the floor allows. It does not allow it in the Valley, in the three Wizard's Tower levels, in Vlad's Tower, on the level above the Sanctum, or in the Sanctum. Everywhere else in Gehennom you can dig down from the arrival stairs. That includes the lairs of Asmodeus, Baalzebub, Juiblex and Orcus, which are therefore skippable.

**Demons summon demons.** Any demon you fight may gate in another one. The gates sometimes bring a demon lord. Demogorgon and Yeenoghu never appear on their own, only this way; between them they killed 11 cohort characters below the Castle. If a marilith or horned devil is hitting you, don't stand and trade blows.

### Getting down quickly

You have three ways to go down a maze level without finding its stairs.

- **Dig down** with a wand of digging or a pick-axe, on any level except the ones listed above.
- **Level teleport**, if you can control it. Read a confused scroll of teleportation, or step on a level teleporter, while wearing a ring of teleport control, and name your depth. From the Castle, any depth below the bottom sends you to the Valley. In Gehennom you may name any level you like, but the game will not put you in the Sanctum before the invocation: it puts you on the level above, the one with the vibrating square. That is a good price for one scroll. Without control, a random level teleport sends you only a few levels from where you stand and is as likely to send you up.
- **A trap door or hole**, which you can't plan on but should not fear. Anything that moves you down is a gift here.

You cannot teleport at all on the Valley, the three Wizard levels, or the Sanctum, and not on any level where a demon lord or prince is awake and with you. Level teleport is a different matter, and none of those levels blocks it.

### The Valley

You arrive on the lower right of a level with three graveyards. The down stair is in the top left corner, and the permanent temple of Moloch sits on the left edge below it. You cross the whole map. You can't teleport, magic mapping fails, and you can't dig down. The walls resist digging too. So you walk, past the undead in the graveyards.

Don't enter the temple to pray or offer. It belongs to Moloch, not to your god. The priest is peaceful, and there is nothing here you need.

### Choose your order

The three objectives, and the dependencies:

{{figure:flow-invocation}}
*What the invocation needs. Only the Bell comes from the main dungeon.*

The Bell you already have from the Quest. In the cohort, 543 of the 575 who entered Gehennom had it. That left 32 who went down without it and would have had to climb back. Of those 575, 457 got the Candelabrum, 427 the Book, 420 performed the invocation, and 335 ascended.

**The order I recommend: Vlad, then the Wizard, then the square.** Vlad's Tower branches off a Gehennom level between the ninth and thirteenth, and the Wizard's three levels begin between the eleventh and sixteenth, so Vlad usually comes first on the way down. The reason to do them in this order is practical. Vlad's tower gives you the candles (see below) and, if you want it, a wish, and nothing in it chases you afterwards. The Wizard, once killed, starts a clock that harasses you for the rest of the game. Get the Book last. Don't go down without the Bell. Of the 155 characters who entered Gehennom and never invoked, 30 died back in the Dungeons of Doom and 8 in the Quest. Among entrants who never performed the invocation, 86 had only the Bell, 30 had the Candelabrum but not the Book, and 7 had the Book and still did not finish. The Wizard's levels are where many characters with the Candelabrum stop.

### Vlad's Tower

The tower is an upward branch: find a second up staircase on one Gehennom level and climb three floors. The tower forbids teleporting, cannot be dug into or out of, and its floors are solid. You fight up the stairs.

The bottom floor has a dragon and eight other monsters. The top floor holds Vlad the Impaler, a vampire lord with level 28, speed 26, a heavy weapon and a bite that drains levels, plus six more vampires in the surrounding niches. Vlad starts with the Candelabrum. Take it from his body. Bring something that stops level drain, or enough levels to spare, and kill him in the doorway of the room where he can only come at you one at a time. Eight cohort characters died in the tower.

The niche chests hold the seven candles: one has four to eight wax candles and another four to eight tallow, so the tower alone supplies enough. Take them all. The Candelabrum takes seven. Don't light it anywhere but on the vibrating square: each time you light it elsewhere the candles lose half their remaining life. (Izchak's shop in Minetown is the usual earlier source.)

**The throne.** The top room has a throne that disintegrates only after it grants a wish. One sit in three does anything; when it does, one of thirteen things happens. Four of the thirteen are a wish, after which the throne turns to rubble. The other nine are bad: a permanent level drain; grease on everything you carry and slippery hands for 100 to 200 turns; loss of an intrinsic; three demons; a confused remove curse; a forced polymorph; acid for up to 80 damage; a stat shuffle; or a level teleport to the vibrating-square level, which can be a free ride or a stranding. The odds work out to roughly one wish in ten sits. Sit at full HP, with acid resistance if you have it, and expect about two of the bad results before the wish. If you have no use for another wish, leave it; it will wait.

### The Wizard's Tower

Three consecutive Gehennom levels each carry a piece of the tower in the middle of a maze. All three forbid teleporting and digging down, so on each you walk through the maze to the stairs. You do not enter the tower by walking in. The entrance is a magic portal on one of the two "fake wizard" levels, which lie a few levels above the invocation level. Each is a small copy of the Wizard's island set in a maze: a ring of water with a kraken in it, and a walled cell in the middle holding a lich and a vampire lord. The portal is under the lich on one of them. The other has a random amulet in the same spot and no portal. Cross the water, kill the occupants, and step on the portal. You arrive at the bottom of the real tower, on the deepest of the three wizard levels, and climb inside to the top.

At the top the Wizard of Yendor sleeps on the Book of the Dead, with a hell hound and a vampire lord beside him, on an island in a moat holding krakens, giant eels and piranhas. You need a way across: levitation, water walking, or freezing the water. Kill him there. He regenerates, and he will come back. His spells include the touch of death, so you want magic resistance on, and his claw steals the Amulet if you are carrying it, which for now you are not.

Killing him the first time, or performing the invocation first, starts the clock. From then on every 50 to 250 turns something happens: he curses your gear, wakes the level, sends nasty monsters, or returns himself. Random monsters appear twice as often. Prayer, where you can use it, makes the next wait longer. You can't stop this. You can stop it from mattering by having the rest of the kit ready first, which is the reason for the order above.

### A route that works

Here is the sequence the order above produces, with the places that need stairs marked.

1. Step on a Castle trap door. You land in the Valley, lower right. Walk to the top-left stairs.
2. On each maze level below, dig down at once. A scroll of magic mapping works on every Gehennom level except the Valley and the Sanctum, and is the quick way to find the stairs on the levels where you can't dig.
3. Somewhere between the ninth and thirteenth levels of Gehennom one level has a second up staircase. That is Vlad. Go up, kill him, take the Candelabrum and candles, come back down.
4. Keep digging until you reach the three wizard levels, where the floor refuses you. Take the stairs through each. On the way, a fake wizard level appears a few levels above the invocation level. Cross its moat for the portal, and go through.
5. Climb the tower, cross the Wizard's moat, kill him, take the Book. The clock is now running. Go back to the portal and leave.
6. Dig or walk down to the level above the Sanctum, and find the square.

Anything that takes you down faster, such as a trap door, is welcome. Anything that makes you stop to fight is not.

### The four lairs

All four are skippable if you can dig down. If you need to go through (say you are mapping for the stairs), here is what each is.

**Juiblex's swamp.** He has speed 3 and engulfs you for disease damage of 4d10, plus an acid spit. A slow creature is easy to avoid. Use ranged attacks. The up stair is on the east edge and the down stair on the west, with the swamp between them. Giant mimics pose as fountains.

**Asmodeus.** Fire, cold and poison resistant, wands of cold and fire in his pack, and cold spells. His down stair is inside a walled lair that you cannot dig into, with sleeping gas and anti-magic traps. Dig down outside it instead.

**Baalzebub.** A poisonous bite that drains Strength and a stunning gaze, in a beetle-shaped maze, with the down stair in his chamber and the same traps. Dig down outside it.

**Orcus.** He carries a wand of death and his spells include the touch of death. Reflection answers the wand and magic resistance answers the touch, and you need both. The down stair sits under him. The abandoned town around him is full of random loot and an honour guard of liches, vampires and ghouls. One of a magic lamp or a magic marker is on the level, 50-50. A marker is a lot of wishes' worth of scrolls; a lamp can be wished on. It is worth a careful look if you are already there with the right resistances and a way to leave.

**Bribery.** Asmodeus and Baalzebub are two of four princes (with Geryon and Dispater) who can be paid. They come to you peaceful and invisible and ask for a share of the gold you carry in the open. Pay it and the prince vanishes for good. Pay too little and you may still get off; refuse or have nothing and he fights. Most of your gold should be in a bag with a little outside. Never have Excalibur or Demonbane wielded when a prince arrives; it makes them hostile on sight.

### What to bring

You packed it at the Castle: magic resistance, reflection, fire and poison resistance, free action, something to dig with, a unicorn horn, food for a long time (there is no prayer to fix hunger), holy water, remove curse, and a scroll or two of scare monster. Add one thing the Castle list lacks: a way to cross water and lava, because the Wizard's moat, the Valley and several mazes want it.

Where the cohort died in Gehennom proper (111 deaths) is a plain list. Lava 12. Cockatrice corpses 10, the same self-inflicted death as anywhere else in the game. Demogorgon 6 and Yeenoghu 5, both from gating. Jabberwocks 5, the Wizard 4, Orcus 4, Asmodeus 4, minotaurs 4. Seventeen of the 155 who entered and never invoked simply quit.

### The level above the Sanctum

The second-to-last level of Gehennom is the one you want to find. It has an up stair and no down stair. You can't dig down on it. Somewhere in its maze, at least 11 squares from the stairs and not in line with them, is the vibrating square. It is a hidden trap, and it shows as a trap once found: step on it and you "feel a strange vibration". If you have magic mapping, use it for the maze. Read gold detection while confused to reveal the square directly. Otherwise walk the maze; you will find it.

The Candelabrum, Bell and Book are used on that square. [The next chapter](#the-invocation-and-the-planes) picks it up there.
