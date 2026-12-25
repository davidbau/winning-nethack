## Mines, Sokoban and the order to do them

Two side branches decide a lot of games: the Gnomish Mines, which 76% of the games in the data enter, and Sokoban, which 19% enter. Do Sokoban first unless you are a dwarf or a gnome, go in at experience level 6 or better, and treat Minetown as a place to spend gold and test curses, not as a goal. The rest of the chapter says why, and how much the numbers can support.

### What the data shows, and what it can't

<!-- audit
2026-12-25 numbers from data/xlogfile.nh500, cohort of 17,558 games (1,000+ turns, accounts with <= 100 such games), achievements from the achieveX field:
- Entered Mines 13,285 (75.7%); Minetown 6,242 (35.6%; 47.0% of Mines entrants); luckstone 1,197 (6.8%; 19.2% of Minetown reachers); Sokoban 3,288 (18.7%); prize 1,111 (6.3%; 33.8% of Sokoban entrants).
- All 335 ascensions entered the Mines and Minetown; 333 (99.4%) entered Sokoban; 297 (88.7%) took the prize; 296 (88.4%) the luckstone. Of 14,270 games that never entered Sokoban, 2 ascended; of 4,273 that never entered the Mines, 0.
- Median game length: 2,331 turns without Sokoban, 10,978 with it.
- Deaths (death not quit/ascended/escaped) in the Mines (dnum 2): 6,174 of the 13,285 Mines entrants (46.5%); human 43.9%, dwarf 51.7%, gnome 49.0%, elf 51.9%, orc 46.8%. Deaths in Sokoban (dnum 4): 1,059 of 3,288 entrants (32.2%).
-->

{{figure:ascenders-route}}

*Nearly every ascension went through the Mines and Sokoban and took both prizes. Compare the funnel: 6% and 7% of all games do.*

Almost every ascender did all of it. Of the 335 ascensions, 99% entered Sokoban, 89% took the prize and 88% took the luckstone. Of the 14,270 games that never entered Sokoban, two ascended.

That does not prove the prize makes you win. A game has to survive long enough to reach Sokoban, and the median game that never gets there is 2,300 turns long against 11,000 for one that does. Players who take the prize are also players who play carefully and have the patience for a puzzle. What the figures do say is that this is the usual route of the people who win, and that very few of the games on NAO take it.

They also say the branches cost lives. Of the games that entered the Mines, 46% ended with the hero dead in the Mines. Of those that entered Sokoban, 32% died there. Dwarvish and gnomish heroes did not do better in the Mines (52% and 49% dead there, against 44% for humans), though they also get further into them. What killed them was not the residents but rothes, giant ants and giant bats. The residents killed everyone else: dwarves 9% of human deaths in the Mines, gnome lords 7%, gnomes 6%, and for elves and orcs a dwarf was 13%. The data cannot tell you whether a stronger hero would have survived the same trip; it can tell you that arriving early is the common way to die.

### Whether to enter the Mines

The first stairs you find on Dlvl 2 to 4 may be the Mines branch: a second down staircase on a level, leading to ragged cave levels with no rooms. You can always skip them. Everyone who ascends goes eventually, so the question is when.

<!-- audit
2026-12-25 Mines checked against dungeon.lua, minefill.lua, role.c, makemon.c:
- Branch on Dlvl 2-4 (base 2, range 3); Minetown on Mines level 3 or 4, so Dlvl 5-8; Mines' End Dlvl 10-13; 8 or 9 levels (dungeon.lua).
- Every filler level places 6-8 gnomes, a gnome lord, 2 dwarves, 2 random G, and one more h or G (minefill.lua), plus random generation.
- Peace: always-hostile monsters first, then race: human hatemask gnome|orc; elf hates orc; dwarf loves dwarf|gnome, hates orc; gnome loves dwarf|gnome, hates human; orc hates human|elf|dwarf (role.c); otherwise the monster is peaceful only if its alignment sign matches yours, with chance rn2(16+record) and rn2(2+|align|) both non-zero (makemon.c peace_minded). Dwarves are lawful 4, gnomes alignment 0.
- Dwarf kit (makemon.c m_initweap): cloak 6/7, iron shoes 6/7; one in four is armed: short sword, then mattock (1/2) or axe-or-spear with a roundsharp shield, plus an iron helm and mithril 1/3; else pick-axe 1/3 or dagger 2/3 of the other three quarters. Mattock overall 1/8, pick-axe 1/4, helm 1/4. A monster's weapon attack adds dmgval of the wielded weapon to its dice (uhitm.c mhitm_ad_phys), so a mattock dwarf does d8+d12.
- Gnomes in the Mines: 1/20 carry a candle at level creation (makemon.c m_initweap case S_GNOME). Other weapons: gnome 5/14 armed (darts, crossbow+bolts, bow+arrows, daggers, aklys), gnome lord 5/12 (makemon.c default branch).
-->

Whether the Mines are a fair fight depends on your race and your level.

A dwarvish or gnomish hero finds nearly everything in them peaceful, which makes the first Mines levels a pleasant walk to Minetown. The risk moves to the random monsters, so go at level 3 or 4 with the pet. A lawful human meets mostly peaceful dwarves and all-hostile gnomes. Everyone else, including humans of other alignments, elves and orcs, faces all of it at once.

Every filler level has 6 to 8 gnomes, a gnome lord, two dwarves and a few more gnome-class monsters, all placed before you arrive. A gnome is weak by itself, but about three in ten carry something to throw or shoot: darts, daggers, a crossbow, a bow. The dwarves are the problem. One in eight carries a mattock and hits for d8 plus d12 (up to 20), which is more than a level 1 hero's hit points. One in four carries a pick-axe, and you may hear "crashing rock" before you see them.

At level 6 with AC 6 or better the fight is a good one. At level 2 it isn't, and that is when most people arrive. Dwarves also drop what you most need. Six in seven wear iron shoes (AC 2), one in four an iron helm (AC 2), and the occasional mithril coat. On Mines level 1, a dwarf killed at the stairs is better equipment than anything you have found in the dungeon so far.

How to take a dwarf: it moves at 6 against your 12, so you can throw, step back, and throw again without it ever being adjacent. Fight on the stairs; it won't follow you up. If one with a mattock reaches you at under 20 hit points, go up.

### Minetown

Minetown is Mines level 3 or 4, so Dlvl 5 to 8. The town is peaceful and the watchmen are on your side, unless you steal, dig, break a door or anger a peaceful, and then the watch captain (level 10, two 3d4 weapon hits, and unaffected by Elbereth because he is human) comes for you. In the data 122 heroes died to watch captains. If you hear "Halt, thief!" or "Halt, vandal!", stop what you are doing.

One time in seven the town is Orcish Town instead: no shops, no priest, an unaligned altar, and a pack of hill orcs, Mordor orcs and an orc captain walking the streets. If the first thing you see is orcs and iron bars, go back up.

<!-- audit
2026-12-25 Minetown (minetn-1..7.lua): 1/7 is Orcish Town; every other variant has a temple (altar alignment random) and a candle shop (Izchak), a tool shop and a general store; variant 3 also has a wand shop and variant 4 a book shop. Altar BUC flash works on any altar except when blind (do.c, Companion audit 2026-12-03).
2026-12-25 protection (priest.c priest_talk): suggested = peak XL * rn1(101, 150 + 40*cheapskates) = 150..250 per level; quan = gold/(3*suggested), at least 1; the prompt quotes suggested*quan and twice that. Offer >= 2*suggested*quan and < 3*suggested*quan gives floor(offer/(2*suggested)) iterations; the first sets protection to rn1(3,2) = 2..4, later ones add 1 each (to 9, then 1 in N). So the first donation costs 300..500 per peak experience level for 2..4 AC points, and each further point the same price again. Less than the first quote: "Cheapskate" and the next price rises 40 per level; offering nothing costs alignment.
-->

Three things are worth doing.

**Drop everything on the altar.** Any altar, of any alignment, flashes black for cursed and amber for blessed. Do it once, with everything you carry, before you wear or use another unknown thing.

**Buy protection from the priest if you can afford it.** Chat to the priest and pay the second number in the prompt. The price is set by the highest experience level you have ever reached: between 300 and 500 zorkmids per level for the first donation, which gives 2 to 4 points of permanent AC. Further donations cost the same again for one point each. So the first payment is the one that matters, and it is cheapest early, which pulls against the advice to go at a higher level. At level 6 that is 1,800 to 3,000, more gold than most heroes have found. If you cannot afford the first quote, pay nothing: a gift below it from someone who could pay more makes you a cheapskate and raises the price next time.

**Sell and price-identify.** Shops pay half the base price, so an offer narrows down what an unknown scroll or potion is. Sell what you don't need, because gold is what the priest wants.

What to skip: almost everything on the shelves. The candle shop matters only if you will go for the Candelabrum, which is deep in the game, and the gold is better spent on the priest.

### The luckstone

<!-- audit
2026-12-25 Mines' End (minend-1..3.lua): each variant places one not-cursed luckstone carrying the achievement; minend-1 also has four mimics posing as a luckstone, loadstone, flint and touchstone, plus one real cursed loadstone, among gem piles (minend-1.lua 55-77). A luckstone carried not-cursed adds 3 to Luck (set_moreluck, attrib.c); Luck = u.uluck + u.moreluck (you.h) and prayer fails when that sum is negative (pray.c can_pray).
2026-12-25 Companion error: it says an uncursed luckstone keeps a Sokoban Luck penalty "for good", so prayer stays broken. A penalty of -1 under a carried non-cursed luckstone gives Luck +2, so prayer works; the stone only stops the penalty itself from timing out.
-->

Mines' End has one luckstone in each of its three maps, and it is the usual source of Luck. A non-cursed luckstone in your pack adds 3 to your Luck. That matters in two ways. A prayer for minor trouble, the kind a Luck of 0 never fixes, works three times in five at Luck 3. And a Luck penalty such as Sokoban's no longer makes your prayers fail, because the stone's 3 is added to it. The stone also stops Luck from timing out toward zero, which is good while you are above it and bad if a penalty is stuck below. A blessed stone lets bad Luck time out and still keeps good Luck; carry it blessed if you can.

Take the luckstone if you are strong and the map is cooperative. In one of the three maps the real stone sits among mimics posing as stones and a real cursed loadstone. Search before you step on any stone, at full hit points: a giant mimic found that way can still stick to you. The kick test is not reliable there. Only 7% of the games in the data get it, which is 19% of those that reach Minetown.

### Sokoban

The entrance is the extra up staircase on the level below the Oracle, Dlvl 6 to 10. Sokoban is four levels, each higher than the last, and on each you push boulders into pits or holes to open a route to the stairs up. The levels come premapped, teleportation is off, and the walls can't be dug. Their monsters are chosen as if you were deeper than the entrance: the first floor counts as one level below it, the top as four. A Dlvl 8 entrance has Dlvl 12 monsters on the top floor, and the data shows what that does to a hero who arrives at level 5: leocrottas, soldier ants, owlbears and mumakil are the top killers there.

The first floor has two scrolls of earth near the entrance. Do not read them. It also has four food items, a ring and a wand lying about.

<!-- audit
2026-12-25 Sokoban Luck (trap.c sokoban_guilt: Luck -1 and the Sokoban conduct counter): called when you squeeze onto or past a boulder with the m prefix or by dropping everything (hack.c), step over one as a giant (hack.c), dismount onto one (steed.c), polymorph a boulder (zap.c poly_obj), fracture one by force bolt, striking or digging (zap.c fracture_rock, dig.c) and read a scroll of earth (read.c). Not penalised: pushing a boulder into a corner (you simply lose the level), bare-handed force-fighting a boulder, thrown or fired missiles passing over boulders (only the heavy iron ball stops, zap.c bhit), a boulder filling a pit or hole, and monsters destroying boulders. Luck recovers 1 per 600 turns, or per 300 with the Amulet or an angry god, unless a luckstone holds it (timeout.c).
2026-12-25 top floor (soko1-1.lua, soko1-2.lua): a filled treasure zoo with two giant mimics posing as boulders; prize at a random spot, 75% bag of holding, 25% amulet of reflection, both not cursed, with a cursed scroll of scare monster and a burned Elbereth under it. Floors 2-4 place no monsters, only random generation (soko*.lua). Level difficulty = depth + 2*(entry_lev - dlevel + 1) in a branch that builds up (dungeon.c level_difficulty).
2026-12-25 bag of holding explodes if a bag of holding, bag of tricks or wand of cancellation is put in (pickup.c).
-->

The rules, and what breaking them costs. You can push a boulder only straight, never diagonally, and you cannot squeeze diagonally between boulders. Each break of the following costs 1 Luck, and each one counts against the Sokoban conduct:

- squeezing past a boulder you can't push (including dropping your pack to fit)
- stepping over a boulder as a giant
- breaking one: force bolt, a wand of striking, digging with a pick-axe, polymorphing it
- reading a scroll of earth
- dismounting onto a boulder

Things that look like cheating and cost nothing: throwing daggers and arrows past a boulder at the monster behind it, pushing a boulder into a corner (you lose the level, not Luck), and letting a boulder fill a pit. Pits and holes can't be crossed even by flying or levitating, and the pit is the only place in the level where being stuck is fine: you climb out.

Luck comes back one point per 600 turns unless a luckstone holds it where it is, so a single slip costs you a prayer for up to 600 turns, not the game. The prize is there whether or not you broke a rule.

The top floor is a treasure zoo with the prize in the middle, and two of its boulders are giant mimics (level 9, two 3d6 claws that stick to you). If a boulder is not one the puzzle needs, it may be a mimic: it is slow, but it holds on once it touches you. Wake the zoo from its door, not from inside it.

The prize is a bag of holding three times in four and an amulet of reflection once. You cannot choose; the level chose when it was made. Wear the amulet at once. Use the bag: never put a wand of cancellation, a bag of tricks or another bag of holding in it. The scroll of scare monster under the prize is cursed and crumbles when picked up, so leave it.

### Who gets through

<!-- audit
2026-12-25 per-role Sokoban from the cohort (entrants, prize, died in Sokoban): Caveman 53, 60.4%, 20.8%; Barbarian 297, 41.8%, 29.0%; Samurai 176, 40.9%, 30.1%; Knight 192, 38.0%, 28.1%; Ranger 100, 38.0%, 30.0%; Archeologist 124, 37.1%, 37.9%; Priest 149, 36.9%, 42.3%; Monk 239, 36.4%, 30.1%; Healer 96, 36.5%, 30.2%; Valkyrie 675, 33.2%, 31.3%; Tourist 209, 33.0%, 27.8%; Rogue 216, 27.3%, 26.4%; Wizard 762, 25.9%, 37.8%. Share of each role's committed games that entered Sokoban ranges from 9% (Archeologist) to 32% (Monk).
-->

Among the games that entered Sokoban, about a third took the prize, and the roles barely differ. Barbarians and Samurai took it in 41%, Valkyries 33%. The two outliers are Wizards, who took it in 26% and died there in 38%, and Priests, who died there in 42%. Rogues took it least (27%) without dying there more often than others. Cavemen took it in 60% of 53 entries, too few to lean on. The reading I'd take: the top floor's zoo and its mimics are a melee problem, so a Wizard or Priest should arrive with a ranged attack and a pet, and should expect to leave and come back.

### The Oracle, and the order

The Oracle is the level with the centaur statues, one above Sokoban's entrance. She sells two things: rumors and experience points. A first consultation of each kind gives experience, a tenth of the price: 5 points for the 50 zorkmid minor one and between 55 and 100 for a major one, which costs 500 plus 50 per level. It is not a bargain, and the gold is worth more at the priest. Don't drink from her fountains.

My order, then. Descend the main dungeon to the Oracle, opening supply chests and passing the Mines stairs. If you are a dwarf or a gnome, take the Mines first, at level 3 or 4 with the pet: it is peaceful, Minetown's priest is at his cheapest, and you can afford the trip. Everyone else goes to Sokoban at level 6 or higher, takes the prize, and then goes to Minetown for the temple and to the bottom of the Mines for the luckstone. The Mines are better at level 8 with a bag of holding and a plan than at level 3 with a kitten.
