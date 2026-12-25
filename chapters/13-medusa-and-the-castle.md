# Part Four: The Deep

## Medusa, the Castle and the way down
<!-- audit
2026-12-25 (checked against the 5.0 source; Companion audit lines carried over where used):
- Dungeons of Doom has 25 to 29 levels (dungeon.lua); Castle is the last. Medusa is placed lmax-4 .. lmax-1 (base -5, range 4: dungeon.lua, level_range in dungeon.c), so 0 to 3 filler levels lie between Medusa and the Castle. Medusa is therefore on Dlvl 21-28.
- Filler levels deeper than Medusa are mazes 4 times in 5 (rn2(5) && depth > medusa: mklev.c:1287); populate_maze puts 0-2 minotaurs, 7-11 random monsters, 7-12 traps on each (mkmaze.c:1095-1120). Minotaur: LVL 15, speed 15, claw 3d10 x2, butt 2d8 (monsters.h:1786).
- Big Room: 40% chance, Dlvl 10-12, 13 variants (dungeon.lua bigrm base 10 range 3 chance 40 nlevels 13). (Companion 2026-07-30: Big Room 40%, DL 10-12.)
- 2026-05-18 (Companion): quest portal Dlvl 11-16: Oracle DL 5-9 + base=6 range=2 chained off Oracle (dungeon.lua). XL 14 required (quest.h MIN_QUEST_LEVEL); alignment record 20 (MIN_QUEST_ALIGN); changed alignment is refused for good (quest.c is_pure / chat_with_leader). Verified again 2026-12-25 in quest.c: below XL14 the leader sends you home each visit (expulsion(FALSE)); a converted hero is banished and the leader never speaks to you again (pissed_off), so the quest stays closed.
- nemesis starts with the Bell of Opening (makemon.c:1378-1379); the Bell is created with 3 charges (mkobj.c:1048). Return portal only on the first quest level (quest.c). "nemesis carries an amulet of life saving" is wiki belief, not source-guaranteed; left out.
- Fort Ludios portal: Dlvl 11 up to just above Medusa, 1/3 chance per qualifying level, always in a vault (mklev.c:2647-2651). Level is non-diggable and noteleport (knox.lua). Gold: 60 squares, 600-900 each (Companion 2026-05-18). Croesus is not covetous.
- 2026-12-25: 5.0 randomizes temple donations (priest.c:630-660; suggested amount scales with peak level), so the old '400 x XL' rule was not repeated.
- Drawbridge tune: you must be adjacent to the bridge or its portcullis wall; the right tune toggles the bridge and records the achievement; wrong tunes give feedback only when adjacent and not Deaf; 'gears' = right note in place, 'tumblers' = right note misplaced (music.c:810-890).
- Medusa (monsters.h:2836): level 20, speed 12, flies and swims, resists stoning and poison, M3_WAITFORU. All four layouts generate her asleep, standing on the down stairs (medusa-1..4.lua); layouts 3 and 4 put downstairs and Medusa in one of several walled rooms. Her gaze needs: she can see you, you can see her, you are not Unaware (mhitu.c gazemu). Reflection kills her only if she can see you (mhitu.c:1722-1744). Mirror: sleeping Medusa "is too tired to look" (apply.c use_mirror).
- Dig down on Medusa's up-stair island works: only walls/rock flagged non-diggable resist (dig.c:225-245); level is not hardfloor. Falling into the Castle puts you in the west bank region (castle.lua teleport_region dir="down").
- 2026-05-19 (Companion): Perseus loot per layout: shield 75% in layouts 1/3/4 and 25% in 2; boots 25% (75% in 2); scimitar blessed +2 50%, sack 50%; shield cursed.
- 2026-05-18 (Companion): eel drown check uses the eel's tile; levitation or water walking does not save you once grabbed; layout 2 has electric eels, layout 4 has a kraken.
- Medusa corpse petrifies: flesh_petrifies includes PM_MEDUSA (mondata.h:203).
- Castle (castle.lua): arrival from above lands on the west bank (x 1-10), arrival from below on the east bank (x 69-79); drawbridge at the west; five trap doors on row 8 at x 40/44/48/52/55; wand chest in one of four corner towers, locked, with a potion of gain level; burned Elbereth and a cursed scroll of scare monster on its square. The wand of wishing is created with 1 charge (mkobj.c:1116); wresting works 1 zap in 121 once at 0 (zap.c zappable). Castle: no digging down (Can_dig_down fails on the bottom level), trap doors work and always lead to the Valley (trap.c:669, dig.c:812).
- 2026-05-18 (Companion): drawbridge passtune is 5 notes A-G with Mastermind feedback (music.c); wand of striking and force bolt destroy the bridge, wand of opening/knock opens, locking/wizard lock closes it (zap.c).
- Scroll of scare monster scares everything except the Wizard, lawful minions, Angels, Riders, humans (@), uniques, and shopkeepers or priests at home; Elbereth additionally fails against minotaurs, and everywhere in Gehennom and the endgame (monmove.c:241-305, teleport.c:62-70).
-->

Below Dlvl 10 the game changes from a place you explore to a place you cross. This chapter covers the stretch from the Big Room to the trap doors of the Castle: the Quest, which most people should do before they are ready for it, Medusa, the maze levels nobody warns you about, and the Castle itself. The data at the end say what kills characters here. It is mostly not Medusa.

### The Big Room is a place to cross

About two dungeons in five have a Big Room on Dlvl 10 to 12: one huge lit chamber, in one of thirteen shapes, with the stairs somewhere in it. In the cohort 737 games, 4.2%, ever entered one. Anything awake can see you from across the room, so the danger is the crowd, not any one monster. Walk to the stairs along a wall, fight in a corner if you must, and go. Nothing in it is worth a long stay.

### The Quest: go at XL 14, not before

The portal to the Quest is on Dlvl 11 to 16, always the level six or seven below the Oracle. When you first arrive there you get a faint telepathic message about a "...ic transporter", and that tells you which level it is. The portal is an ordinary hidden magic trap: it stays invisible until you search next to it or step on it.

Your quest leader will not let you into the quest below experience level 14. Each time you show up too weak, the leader sends you home with no penalty, so a failed visit costs only the walk. You also need an alignment record of at least 20 and the alignment you started with. If you have converted, even by a helm of opposite alignment, the leader banishes you and will never speak to you again. Don't try on strange helmets before the Quest.

Doing the Quest is not optional if you want to ascend. The Bell of Opening is the quest nemesis's starting possession, and nowhere else in the game supplies one. Your role's artifact, which lies under the nemesis, is the reward most people think of, but the Bell is the item the game cannot be won without. Pick up both. Several of the artifacts give magic resistance, the one protection you will miss most below the Castle: the Orb of Detection, the Magic Mirror of Merlin and the Platinum Yendorian Express Card when carried, and the Sceptre of Might, the Eyes of the Overworld and the Eye of the Aethiopica when wielded or worn.

Experience level 14 is slow to get legitimately in the middle game. The usual ways are wraith corpses, a blessed potion of gain level, or simply fighting your way there. A wraith left on a graveyard level leaves a corpse only about a third of the time, so lead it out before you kill it.

When should you go? My advice: before Medusa if you are XL 14 and have a way to deal with your nemesis, and otherwise after the Castle, when you have a wish to spend. The Quest is on the way up, not down, so doing it late costs only walking.

The quest is where character mistakes become fatal fast. The cohort has 88 deaths inside quest dungeons, and 21 of the games that killed Medusa and never reached Gehennom ended there. The named killers are the role nemeses: Master Kaen seven times, Lord Surtur four, Ashikaga Takauji four. Ten of the 88 died in lava, more than any nemesis managed. If the quest map you land on has lava, you need fire resistance or levitation before you need courage.

### Fort Ludios: skip it

The portal to Fort Ludios is in a closed vault somewhere between Dlvl 11 and the level above Medusa, one level in three, and the vault has no door. You have to dig or teleport out of a normal vault to see it at all, and the guard arrives if you linger. Inside are sixteen soldiers and a lieutenant, four dragons, eels in the moat, and Croesus, who hits hard. The level forbids ordinary teleportation and cannot be dug. The treasury holds 36,000 to 54,000 zorkmids, and none of it is needed to win. Six of the 24 cohort deaths in the Fort were Croesus. Leave it unless you want the gold and gems for their own sake.

### Medusa

Medusa is the first real examination. Her level is a map of water with her island somewhere in it. Her stairs are the only way down except for digging. She sits asleep on them in every layout, and she is level 20: weapon, claw, a bite with poison, and the gaze that kills. She flies and swims, so she can cross the water to get to you. She resists stoning, so a cockatrice corpse does not work. And do not eat her corpse; it petrifies like any cockatrice's.

You arrive by the up stairs on a small island at one edge. There are four layouts. In two of them the arrival island is a strip on the west and Medusa's walled building stands in the middle or on the east. The other two start you at the top centre or the east edge, with several walled rooms ahead, and Medusa and the stairs are in one of them. A rough picture of the first kind:

```
  arrival island            open water            Medusa's island
  +--------+        ~~~~~~~~~~~~~~~~~~~~~~~~~    +------------------+
  |  <     |        ~~~ eels, jellyfish ~~~~~    | walls, doors     |
  |        |        ~~~~~~~~~~~~~~~~~~~~~~~~~    |   Medusa on >    |
  +--------+        ~~~~~~~~~~~~~~~~~~~~~~~~~    +------------------+
   (A) dig down here and skip all of it
```

#### Option A: don't cross

You can dig down from the arrival island with a pick-axe or a wand of digging. The floor there is ordinary floor, the level lets you dig, and you fall to the Castle's west bank, the same side as the drawbridge. You skip Medusa, the eels, the Perseus statue, and her kill, which the achievement list counts. You also skip the downstairs, so a later climb back from Gehennom has to cross the water in the other direction, with the Amulet in your pack and no digging allowed up. That argues for crossing once and killing her, if you can. The cheap version is to take what you came for, then dig.

#### Option B: cross and kill her

**Crossing the water.** In rough order of preference:

- **Levitation.** A ring, boots, potion or spell. The ring is the best, since you can take it off at will.
- **Water walking boots.**
- **A wand of cold.** Zap across the water to freeze a path. You may slip on the ice, and fire melts it again.
- **A scroll of earth.** The boulders drop into the water and fill it. An unconfused, uncursed scroll also drops one on you; a hard hat limits that to 2 damage.
- **Polymorph** into something that flies or swims, if you can control it.
- **Jumping**, for a narrow gap.

Levitation and water walking do not protect you from eels. A giant eel in the adjacent water can wrap you, and the drowning check uses the eel's square, not yours. Once it has you, being airborne does not help. Three things do: an oilskin cloak or greased armor (the eel slips off; grease wears away, oilskin doesn't), magical breathing, and killing the eel first. Kill them at range from solid ground. One layout has six electric eels in place of giant ones, and the fourth has a kraken. The cohort shows how often this goes wrong: of the 233 deaths in the main dungeon on Dlvl 21 and deeper, 26 were drownings.

**The gaze.** Your options:

- **Reflection**, from an amulet, a shield, or silver dragon scale mail. Her gaze bounces back and kills her if she can see you. If you are invisible and she cannot see you, it doesn't. This is the clean answer.
- **A blindfold or towel**, worn before she is in line of sight. You then need telepathy to fight her, which means you want the helm of telepathy or the intrinsic from a floating eye. Blind exploring of the island is miserable.
- **A mirror**, applied toward her when she is awake and in a straight line. A sleeping Medusa is "too tired to look" and nothing happens; wake her first.
- **A wand of death or a finger of death spell** while she is still asleep, so she never gets a turn.

The gaze only works if you can see her and are conscious. That is why a blindfold works.

**Perseus.** One statue on or near her island is named Perseus. Break it with force bolt, striking or a pick-axe. The contents are random: a cursed shield of reflection, a pair of levitation boots, a blessed +2 scimitar, a sack. The shield is 75% in three layouts and 25% in the other (where the boots are 75% instead). Uncurse the shield before you rely on it, and don't count on it. Carrying your own reflection from Sokoban is the plan; Perseus is the backup.

### The levels below Medusa are mazes

Between Medusa and the Castle there are anywhere from none to three more levels. Four out of five of them are mazes, not rooms and corridors. Each maze has up to two minotaurs, seven to eleven other random monsters, and traps in the passages. The minotaur is level 15 and fast, and it hits three times a turn for up to 30, 30 and 16.

Elbereth does not stop a minotaur. A scroll of scare monster does: it scares everything that isn't the Wizard, an Angel, a Rider, a lawful minion, a human or a unique, and it works in Gehennom and on every plane, where engraved Elbereth is ignored. Standing on one in a maze corridor is a proper refuge. Don't pick it up more than once: a scroll picked up a second time falls to dust. Otherwise, wands of sleep, digging down, and an escape item are your answers. The cohort agrees: minotaurs killed 29 of the 233 characters who died in the main dungeon on Dlvl 21 and deeper, the largest single cause, ahead of Medusa herself with 15.

If you dig down you skip all of this. A wand of digging has four to eight charges and a pick-axe is free. That is a good reason to carry both.

### The Castle

The last level of the Dungeons is a fortress inside a moat. You arrive on the west bank, outside the water, with the drawbridge ahead. Inside are barracks of soldiers, four dragon-guarded storerooms (armor, weapons, gems, food), a throne room full of court monsters, and the prize, a wand of wishing in a chest in one of the four corner towers. There is no way to dig down on this level and no down stair. The five trap doors in the hall beyond the throne room are the only exits, and every one of them drops you into the Valley of the Dead.

**Opening the drawbridge.** Four ways:

- **Play the passtune.** Any tonal instrument works: wooden or magic flute, tooled, frost or fire horn, bugle, harp. The tune is five notes from A to G, chosen per game. Each attempt tells you how many notes are right and how many are right but misplaced, like Mastermind. You must be next to the bridge or its gate for the tune to work or for the game to give hints, but not on the span or in the gateway. 251 cohort games opened the bridge with the tune, and 200 of those went on to Gehennom.
- **A wand of opening**, or the knock spell.
- **A wand of striking or force bolt** destroys the bridge. Then you need another way across, and the tune stops working.
- **Cross the moat** by levitation or water walking, and walk in through the back door.

Standing on the span when it moves can crush you. Twelve of the 233 deep main-dungeon deaths were drawbridges. Stand back and watch it.

**What is inside.** The soldiers are numerous; fight them in a corridor or let conflict do the work. Their equipment is decent. The throne room's court is random high-level monsters. Sitting on that throne is a gamble you can skip. The corner towers are the point.

**The wand of wishing.** The chest is locked, in one of the four corner towers, and sits on a square with a burned Elbereth and a cursed scroll of scare monster that stops food-eating monsters from disturbing it. Don't pick the scroll up; it turns to dust. Open the chest with a key, a wand of opening, or by force. Monsters cannot unlock chests, so you can leave it and come back. Inside are the wand and a potion of gain level. A potion of object detection shows which tower; otherwise look in all four.

The wand has one charge. After it reads 0:0 you can still wrest one more wish: each zap has a 1 in 121 chance of working, and you may zap as often as you like until it does. Write your wishlist before you go in. A short one: gray dragon scale mail or a cloak of magic resistance if you lack it, silver dragon scale mail or an amulet of reflection if you lack it, then speed boots, gauntlets of power, and charges for the escape items you are missing.

**Before you drop.** Check the list. Magic resistance, because Orcus and other spellcasters below can cast the touch of death. Reflection. Fire resistance. Poison resistance. Free action. A way to dig, a unicorn horn, a lot of food, holy water, scrolls of teleportation and remove curse. Your quest artifact. Gehennom has no prayer, and nothing you leave in the Castle will reach you below.

**Coming back.** Arriving from the Valley puts you on the east side of the fort, and the trap doors are in the corridor just inside its east door. Walk that corridor on the squares you know are clear.

### What kills you at these depths

{{figure:killers-D13-24}}
*The top killers on Dlvl 13 to 24, as a share of 507 deaths in the cohort.*

The figure is spread thin: rock trolls, cockatrices, lieutenants, winged gargoyles, displacer beasts and eels, with no killer above 5%. Deeper than that the pattern sharpens. Of the 233 characters who died in the main dungeon on Dlvl 21 and deeper:

| Cause | Deaths |
|---|---|
| Minotaurs | 29 |
| Drowning (eels, kraken) | 26 |
| Petrification (cockatrices, soldiers' corpses, other) | 21 |
| Medusa | 15 |
| Drawbridge crushing | 12 |
| Mind flayers ("brainlessness") | 4 |
| Everything else, mostly winged gargoyles, Olog-hai, trolls, soldiers, displacer beasts, titans | 126 |

Each of these has a known answer. Drowning needs the oilskin or the ranged kill. Petrification needs a lizard or acidic corpse in the pack and no melee with a cockatrice without gloves. A mind flayer needs killing before it is adjacent.

Sixteen of the 233 are in "everything else" because they choked on a snack, a ration or a wraith corpse. Stop eating when the game says you are satiated.

Overall, the characters who make it past the Castle are the ones who did not need Medusa to be hard. Of the 696 who killed her, 565 went on to Gehennom, 81%. Of the 131 who did not, 108 died in the Dungeons of Doom and 21 in the Quest. Kill her carefully, then dig down past the mazes, and arrive at the Castle with full hit points, ready for [Gehennom](#gehennom).
