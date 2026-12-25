## Resistances and what needs what

<!-- audit
2026-12-25 (checked against NetHack-5.0 source):
- Magic resistance (Antimagic) stops: magic missile and striking/force bolt (zap.c:2715, 2793, 4411), the death ray (zap.c:4497), the monster spells touch of death, destroy armor, stun, psi bolt/open wounds at half damage, confuse and weaken (mcastu.c:284-773), polymorph traps (trap.c:2486, 2846), and, both a benefit and a cost, ordinary teleport traps and involuntary level teleporters (teleport.c:1502, 1550). It does not stop Medusa's gaze, breath weapons, or an ordinary rotted-corpse poisoning. Companion table: "magic traps do not check it" kept as written (not re-checked).
- No role starts with magic resistance except the Wizard, who starts WEARING a cloak of magic resistance (u_init.c:169). Companion audit 2026-07-30 (no role grants it intrinsically) confirmed.
- Medusa's gaze (mhitu.c, gazemu): blocked by being blind, by stoning resistance, or by being unaware; REFLECTION reflects it and kills her unless she cannot see you (invisible, without her seeing invisible) or she reflects. Medusa's level has no hard floor, so you can dig down from the arrival island and land on the Castle's west bank (medusa-1.lua flags; castle.lua teleport_region, dir=down). Medusa: level 20, bite poisonous, flies and swims (monsters.h:2836).
- 5.0 change: reflection and free action both stop the floating eye's passive paralysis; being unable to see it does too (uhitm.c:6015-6045). Free action also stops gelatinous cube and ghoul paralysis (uhitm.c:3448, 6054).
- Poison (attrib.c, poisoned()): with no resistance, a poisoned hit is an instadeath only 1 time in 30 (1 in 30 for thrown arrows too) and only if your HP is no more than 6+4d6 (10 to 34); otherwise you lose max HP, Con and one more attribute. The Companion's "instakill" framing overstates it for a healthy character. Rotted corpses are food poisoning, a different thing (they appear in the cohort deaths as "poisoned by a rotted ...").
- Lizard corpse (eat.c:827, 1237): cures stoning, cuts Stun and Confusion to 2 turns, and may give a few turns of stoning resistance (d(3,6) turns, level 5 vs chance 6, so usually). Companion line on acid blob confirmed (eat.c:994).
- Unicorn horn (apply.c, use_unicorn_horn): fixes sickness, blindness, hallucination, vomiting, confusion, stun, deafness, nothing else (no attribute restore in 5.0); uncursed fixes 0 troubles 35%, 1 35%, 2 23%, 3 6%; blessed up to 7. A cursed horn causes a trouble. Cursed or not it is still worth carrying.
- Lava (trap.c, lava_effects): fire resistance lets you walk through lava; organic boots burn off. Water walking alone: lava hurts 6d6 and burns your items (the Companion's "fireproofed boots cross lava" is true only with fire resistance or enough HP to take 6d6; not retested). 
- Valley (valley.lua): noteleport, hardfloor, nommap; fixed traps include one sleeping gas trap, two anti-magic and two magic traps. Castle (castle.lua): noteleport; walls and floor not diggable; five trap doors inside; four soldiers outside the drawbridge, two barracks, four dragons guarding the storerooms, eight sea monsters in the moat. Levitation stops you from falling through a trap door (trap.c, check_in_air).
- Wizard's Tower (wizard1.lua map): a ring of water surrounds the central chamber; the outer walls are non-diggable and non-passwall.
- Telepathy: intrinsic works only blind; worn/extrinsic also within 8 squares when you can see (youprop.h:156-157). Companion confirmed.
- Prayer (pray.c:1166-1345): with no trouble and good Luck, "pat on head" picks rn2((Luck+6)/2); case 5 grants telepathy, then speed, then stealth, then protection; cases 7 and 8 crown you if alignment >= 20, giving see invisible and fire, cold, shock, sleep and poison resistance. That needs Luck 10 or more.
- Role intrinsics: attrib.c:23-105, copied as the figure. Race: elf sleep resistance XL4, orc poison resistance XL1.
- Sokoban prize (soko1-1.lua, soko1-2.lua): one top floor gives the bag of holding 75% and the amulet of reflection 25%, the other the reverse, so about half of all games get each. The Companion's single figure does not say this.
- 5.0 change: a wand of speed monster zapped at yourself no longer gives intrinsic speed, only a temporary very-fast state (zap.c:2845). A blessed potion of see invisible grants the intrinsic only 1 time in 10 (potion.c:867; 1 in 4 if you already are invisible, less if you already see invisible).
- Fire traps are generated only in Gehennom (mklev.c:1983). A helmet blocks a mind flayer's head attack 7 times in 8 (uhitm.c:3235).
- Acidic corpses also cure delayed stoning (eat.c:3944).
- Levels below Medusa: four in five are mazes (mklev.c:1287). Cohort deaths there are mostly minotaurs.
- Not verified and left out: exact chance for a corpse to convey a resistance at each level; Perseus statue contents; whether soldiers carry wands of sleep; which demon lord uses which ray; the Plane of Water requirement.
-->

You can't carry every defense, and the dungeon doesn't need you to. It asks for a short list at each gate, and the deaths come from walking up to a gate with the wrong half of it. This chapter gives the list, says where each item comes from, and ends with an order to collect them in.

{{figure:gate-needs}}

*What each gate needs, and what kills you without it. Every gate also needs what came before it.*

### What the game does to people at the gates

Of 17,558 NAO games that lasted a thousand turns (from accounts with no more than 100 such games), 696 (4.0 percent) killed Medusa and 575 went on into Gehennom. So the wall is Medusa. Between killing her and entering Gehennom, 107 more died, which is 15 percent of those who killed her. In Gehennom itself 111 died, about one in five of those who got in. Of those who went in, about six in ten ascended (335 ascensions in all).

Medusa's own level is hard to see in the death records, because the game records only the depth. In the main dungeon, on Dlvl 21 to 24 (which includes the levels just above her), 82 players who had not yet killed her died. Seven were petrified by her gaze, and ten were drowned by an eel or a python in the water. Seven more were stoned by cockatrices. In the whole cohort, 15 players died of her gaze. These deaths are about reflection and about water, and nearly all of them are a missing item rather than bad luck.

Between Medusa and the Castle the levels are mostly mazes: four in five are, and the leading killer is the minotaur. At the Castle, 12 died when the drawbridge fell on them, and 11 more drowned, mostly to eels. Of 922 deaths at Dlvl 10 or deeper in the main dungeon, 8.4 percent were stoning (cockatrices and Medusa), 6.1 percent were blasts, rays and fire, and 3.6 percent were drowning. In Gehennom the top single cause of death was molten lava, 12 of the 111.

These are NAO players of every skill. The numbers say where defenses fail, and not how much each defense is worth.

### Magic resistance and reflection come first

These two do different jobs and you need both.

**Magic resistance** makes you immune to the touch-of-death spell and the destroy-armor spell that liches and other casters use, to the wand of death's ray, to magic missile, to striking and force bolt, and to polymorph traps. It also halves the damage from some of the other spells. Polymorph traps start appearing at Dlvl 8, and Orcus in Gehennom always carries a wand of death. Magic resistance does not stop breath, gazes or poison.

It has a cost: it blocks teleport traps and level teleporters. That sounds good and usually is, but you can no longer use a trap to get somewhere. Take the cloak off to use one.

The sources are few. A cloak of magic resistance. Gray dragon scale mail. The artifact Magicbane, wielded. A Wizard starts wearing the cloak, and no other role starts with any. That is why the standard kit is gray dragon scale mail with a cloak of protection over it: the scale mail is the resistance and the cloak is the magic cancellation.

**Reflection** bounces rays and breath back to where they came from. Magic resistance stops the death ray but not a black dragon's disintegration breath; reflection stops both, and it stops lightning, cold and fire from dragons and from wands. It turns Medusa's gaze back on her and kills her. And in 5.0 it also makes a floating eye harmless to hit in melee. It does not stop spells or touch attacks.

Sources: silver dragon scale mail, a shield of reflection, an amulet of reflection. The amulet is the Sokoban prize about half the time (the other half it is a bag of holding), which is the reason to do Sokoban.

If you have to choose, get reflection before Medusa and magic resistance before the Valley. The order follows from where each one kills you.

### Medusa: three problems, one level

Medusa waits by the downstairs on an island, and the level around it is water. It poses three problems.

**Her gaze.** You can avoid it by being blind (a blindfold), by having stoning resistance, or by reflection, which kills her. Blind, you still face her weapon and her poisonous bite, and without telepathy you can't see her. A blindfold with telepathy shows you every mind on the level, so you can fight her blind: that is the standard plan, and the price is a floating eye corpse.

**The water.** You cannot walk to her island. Your options are levitation (ring or boots), water walking boots, or digging down. Digging down on the arrival island takes you to the Castle's west bank and skips Medusa entirely, but you also skip her loot and lose the Medusa achievement, and you still have to cross water at the Castle. It is the fallback. If you levitate, take along something to break a curse: levitation boots that turn out cursed leave you unable to come down.

**The eels.** Giant eels and electric eels wrap you and drown you if you stand beside water. Magical breathing, in an amulet, prevents the drowning. Without it, stay out of reach of the water's edge and don't fight an eel from the shore.

### Poison, and why not to fear it too much

Without poison resistance, each poisonous hit has a small chance of being "deadly." That chance is one in thirty, for a bite, a sting and a poisoned arrow alike, and even then you die only if your hit points are at or below a number between 10 and 34. At more than 34 HP, the bad outcome is a loss of maximum HP, of Constitution, and of three points of another attribute. That hurts, and it adds up over a long game. It is not a lottery of instant death for a healthy character.

So: poison resistance is a good thing to get in the early game and not an emergency. Barbarians, Healers and orcs start with it. Monks get it at level 3, and Tourists at 20. The rest of you get it from killer bee or scorpion corpses (unusually good odds), most other poisonous corpses, or a ring or amulet. Eat only fresh corpses: in this cohort 38 players died of a rotted gnome corpse alone.

### Free action, sleep resistance and see invisible

**Free action** stops paralysis from gelatinous cubes and ghouls, from monster spells, and from a floating eye's passive gaze. It does not stop slowing. Sources: a ring of free action, or orange dragon scale mail. Without it, a gelatinous cube can paralyze you for many turns while everything near you attacks.

**Sleep resistance** stops sleep gas traps, sleep rays and sleeping attacks. Elves have it from level 4, Monks from level 1. Everyone else can get it from an elf corpse (not your own race), from orange dragon scale mail, or from prayer-gifted crowning. The Valley has a sleeping gas trap, and any hostile with a wand of sleep turns an ordinary fight into a loss.

**See invisible** matters more than its reputation. In this data, an invisible stalker killed 15 of the 922 players who died at Dlvl 10 or deeper in the main dungeon, and four more were killed by an invisible Wizard of Yendor in Gehennom. You need a ring of see invisible; a Monk has it from level 1, and a Ranger from 15. A blessed potion of see invisible gives it permanently one time in ten, and a crowning gives it for certain.

### Telepathy, speed and the way home

**Telepathy** works from the intrinsic only while you are blind. Then you see every mind on the level. An extrinsic source (a helm, an amulet) also shows you minds within eight squares when you can see. The only common source is a floating eye corpse, and it conveys it always. Kill the eye from a distance with a wand or arrows, or while blind, or with free action or reflection; don't melee it.

**Speed.** Intrinsic speed gives you an extra move about a third of the time. Speed boots, or blue dragon scale mail, give about two in three. Barbarians, Cavemen, Knights and Valkyries get it at level 7, Archeologists at 10, Samurai and Monks at the start. A wand of speed monster no longer gives the intrinsic in 5.0: zapped at yourself it gives a few dozen turns of very fast and nothing permanent.

**Levitation** is for crossing, not for living in. Check these before you rely on it:

- A ring of levitation you can remove is a tool. Levitation boots you can't remove are a trap.
- You can't pick up anything, or go down stairs, while levitating.
- You can't fall through the Castle's trap doors while floating, and those trap doors are the way down to the Valley. Take it off before you reach them.

**Water walking** crosses water but not lava: over lava you take 6d6 damage and your leather boots burn up. Fire resistance is what lets you walk through lava, and even then unprotected leather boots burn off.

### Two things to carry from the start

**A lizard corpse.** It never rots, cures stoning when eaten, and shortens confusion and stun to two turns. Carry one from the first time you see one. Stoning accounted for 77 of those 922 deep deaths. With a lizard corpse, delayed stoning is a nuisance; without one you need an acidic corpse or a prayer.

**A unicorn horn.** It cures confusion, stun, blindness, hallucination, vomiting, deafness and sickness. It fixes more than one problem per use only some of the time: an uncursed horn fixes nothing about a third of the time, so apply it twice. A cursed horn makes things worse, so identify it first with a pet or an altar.

### The Castle, the Valley and Gehennom

**The Castle** is a fortress with a drawbridge. You need a way to open it: a wand of opening, the spell of knock, or the five-note tune, played on a horn or flute (a prayer with decent Luck will hint at the notes, or you can find them by playing the drawbridge's mastermind game). A wand of striking or force bolt destroys the bridge and leaves open moat in front of the gap. The walls can't be dug. Inside: soldiers, four dragons around the storerooms, and the throne room court. Outside, eight sea monsters in the moat. The trap doors toward the east end of the central hall drop you into the Valley.

Reflection is the Castle's defense: dragon breath and the wands soldiers zap at you. Levitation or water walking get you across the moat if you destroyed the bridge, and let you attack from the other side. Stay off the moat edge.

**The Valley** has no teleport, no magic mapping and no digging down. It has a sleeping gas trap, two anti-magic traps and two magic traps, and a lot of undead: ghosts, vampires and vampire bats, zombies, mummies and a lich. Magic resistance is what the lich needs. Level drain is the other danger, and drain resistance (a black dragon, or the new shield of drain resistance) is worth having. Mostly the Valley is a long walk, and the way to survive is to fight in doorways and to pray when your hit points are low.

**Gehennom proper.** Fire resistance is the one thing you must have. Lava is the leading single killer there, and the mazes have fire traps. With fire resistance you can walk through lava. Without it you have to levitate, and one slip is fatal. A ring of fire resistance, red dragon scale mail, or the intrinsic from a fire ant or red mold corpse all do it. Add reflection and magic resistance. Demon lords throw spells at you, and Orcus carries the wand of death. In this cohort Demogorgon and Yeenoghu killed 11 of the 111 who died in Gehennom.

**The invocation.** Everything before. The Wizard's Tower has an inner moat, so you need levitation or water walking there. Vlad's Tower has vampires, and drain resistance saves levels. Master mind flayers eat brains through the head; a helmet blocks seven of every eight tentacle attacks. And you want an amulet of life saving, because the last levels are the places where a good kit still gets killed once.

### Where each one comes from

A corpse conveys a resistance with a chance that rises with the monster's level: a monster of level 10 conveys it two times in three, a level 3 monster one time in five, and the exceptions (floating eye, killer bees, scorpions) are generous. Eat only corpses you know are safe, and never anything that has been dead for a long time.

| Defense | Corpses | Items |
|---|---|---|
| Fire | red dragon, fire ant, fire giant, hell hound, salamander, red mold | ring; red dragon scales |
| Cold | white dragon, frost giant, winter wolf, brown mold, blue jelly | ring; white dragon scales |
| Shock | blue dragon, electric eel | ring; blue scales; shield of shock resistance (new in 5.0) |
| Sleep | any elf | orange scales |
| Poison | killer bee, scorpion, green dragon, most poisonous corpses | ring; amulet versus poison; alchemy smock; green scales |
| Magic resistance | none | cloak; gray scales; Magicbane |
| Reflection | none | silver scales; shield; amulet |
| Free action | none | ring; orange scales |
| See invisible | none | ring; blessed potion (1 in 10) |
| Telepathy | floating eye (always) | helm; amulet |
| Drain resistance | none | black scales; shield of drain resistance (new in 5.0) |

The one source that gives several at once is a crowning. If you pray safely, with no trouble, while your Luck is high (10 or more, which in practice means a luckstone) and your alignment is good, the god sometimes crowns you, and you gain see invisible and fire, cold, shock, sleep and poison resistance. A lesser outcome of the same prayer, at lower Luck, grants telepathy, then speed, then stealth. It is not a plan, but a player with a luckstone and a long timeout should know it is on the table.

### Where you get each one, by role

{{figure:role-starts}}

*Experience level at which each role gains its defenses. Orcs and elves add their own, and the Wizard's magic resistance is a worn cloak.*

What each role is missing:

- **Valkyrie.** Cold from the start. She needs poison, fire, shock and sleep from items, and reflection and magic resistance from the usual places.
- **Wizard.** Magic resistance from the first turn, in a cloak. A Wizard whose cloak is stolen or ruined has no resistance left, and no protection from the wand of death.
- **Monk.** The broadest set, almost all of it intrinsic by level 15. A Monk needs reflection and magic resistance and not much else, and shouldn't wear body armor to get them.
- **Barbarian, Healer, Tourist, Orc.** Poison. Everyone else should seek it.
- **Samurai, Knight, Archeologist, Caveman, Rogue.** Speed or stealth and no resistance: everything comes from items. **Priest** (fire at 20) and **Ranger** (see invisible at 15) are nearly as bare, and a Priest sees which items are cursed, which makes him the safest role for trying unknown rings and boots.

### The order to collect them in

This is my order, from the first game turn to the Castle. Where good players disagree I say so.

1. **A way to cure stoning, and a unicorn horn** (Dlvl 1 to 10). A lizard from any source; a horn from the first unicorn you meet that is not co-aligned.
2. **Poison resistance** (Dlvl 5 to 10, unless you start with it). Killer bees and scorpions, or a ring.
3. **Free action** (before Dlvl 10). Some players take speed first and free action second. I take free action: speed makes a fight easier and paralysis ends it.
4. **Sleep resistance and see invisible** (Dlvl 10 to 15). Neither is rare for long, and both appear on the lists of causes of death.
5. **Telepathy** (any time you can kill a floating eye safely). Cheap, and it makes a blindfold into a weapon.
6. **Reflection** (before Medusa). Sokoban, or the first silver dragon.
7. **Magic resistance** (before the Valley, sooner if you can). If you are a Wizard you have it; the rest should get a cloak or gray dragon scale mail.
8. **Levitation or water walking** (before Medusa). These are the tools that are easy to forget, and you can't improvise one at the water's edge.
9. **Fire, shock and cold resistance** (before Gehennom). Fire first.
10. **Magical breathing** (before Medusa, if you can). Not for everyone, but nothing replaces it.
