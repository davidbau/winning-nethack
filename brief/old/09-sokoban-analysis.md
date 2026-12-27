## Sokoban

<!-- audit
2026-12-26 added the companion's Sokoban Solutions section (mazesofmenace/spoilers/companion.md, 'Sokoban Solutions', all eight level variants; flip buttons and coordinate hover come from template.html sokobanFlip and style.css, already in this book) and its 'Monsters behind boulders' paragraph. Solutions credit: Boudewijn Waijers, Jukka Lahtinen and others for the steelypips.org archive (Kate Nepveu), kept in the blockquote.
2026-12-26 rechecked (second pass): the 14,270 games that never entered Sokoban are all cohort games, most of which died long before it, so the old 'two ascensions from 14,270' is dropped; cohort shares recomputed from data/xlogfile.nh500 (prize 297/335 = 88.7% against 461/607 = 76.0%; luckstone 296/335 = 88.4% against 463/607 = 76.3%); deaths in the branch (death dungeon number 4) 1,096 of 3,288 entrants (33%), 45 of them after the prize, median turn 6,961, killers counted by monster name (cockatrice 47 including corpses and eggs); xlog near-ascender definition in tools/brief_xlog.py tests the token killed_medusa, which the log never writes (it writes defeated_medusa), so in practice near-ascenders there are non-ascenders who entered Gehennom or reached Dlvl 20+; prose now says that. pray.c can_pray: Luck < 0 gives prayer type 1 and dopray calls angrygods for it, so praying at negative Luck angers the god; sacrifice at a co-aligned altar with timeout above 0 prints 'hopeful feeling' (+1 Luck if negative) or 'reconciliation' (negative Luck set to 0). monmove.c onscary: a scroll of scare monster on the square scares everything except Rodney, lawful minions, Angels, Riders, humans (@) and uniques, and shopkeepers or priests at home, with none of Elbereth's blind, peaceful, minotaur limits; only the engraving is erased by attacking, with the hypocrite penalty of 5 alignment (rnd(5) when the record is 5 or lower), because the scroll makes onscary true (mon.c setmangry). pickup.c: a cursed scare monster scroll turns to dust when picked up. dungeon.c level_difficulty: the top floor counts as four levels beyond the level the branch stairs are on (entry floor one beyond). The 203-of-383 wand-of-polymorph claim is not used here.
2026-12-26 mimic claws: AT_CLAW AD_STCK 3d6 x2 (monsters.h). Level difficulty in an up branch = depth + 2*(entry_lev - dlevel + 1), so the top floor counts as four levels beyond the entrance (dungeon.c).
2026-12-26 numbers: data/events-progression.md (954 dumplogs: 383 ascensions, 571 deep non-ascenders; medians of the turn stamped on the achievement line; 88% / 81% prize, 88% / 79% luckstone, 90% / 67% blessed luckstone at the end). Rule-keeping and entry counts from data/xlogfile.nh500, cohort of games of 1,000+ turns by accounts with <= 100 such games: ascenders 335, 333 entered Sokoban, 297 took the prize, 229 of the 333 kept the "sokoban" conduct token (topten.c adds it only when the branch was entered and the rule counter is zero); near-ascenders there = not ascended and (killed Medusa or entered Gehennom or maxlvl >= 20): 607, 582 entered, 343 kept every rule. Wilson intervals 64-74% and 55-63%. Camps: data/pipelines-summary.md (62 ascender camps, 21 Sokoban puzzle work, 20 in the Sokoban branch).
2026-12-26 checked against upstream src and dat:
- Sokoban branch is chained to the Oracle level, base 1, going up; four levels; each of the four floors has two map variants and the variant is picked at random, rnd(2) (dungeon.lua, mkmaze.c).
- All Sokoban maps are noteleport, premapped, solidify (undiggable walls); the two entry-floor maps also hardfloor (soko*.lua).
- Top floor: soko1-1 gives the bag of holding with percent(75), soko1-2 with percent(25), otherwise the amulet of reflection; both not cursed; same square has a burned Elbereth and a cursed scroll of scare monster; two giant mimics posing as boulders, placed at random; filled treasure zoo; zoo monsters created asleep (mkroom.c). So the overall bag chance is one in two, NOT three in four.
- Two scrolls of earth lie on the entry floor in both variants (soko4-1, soko4-2).
- Luck: sokoban_guilt() does Luck -1 and counts a violation; called for squeezing onto a boulder square (m-prefix or dropped pack), stepping over as a giant, polymorphing a boulder (poly_obj), fracturing one (fracture_rock), reading a scroll of earth, dismounting onto a boulder (hack.c, zap.c, read.c, steed.c). Luck moves one point toward base every 600th turn (300 with the Amulet or an angry god); a non-cursed luckstone stops good Luck decaying and a blessed one lets bad Luck recover (timeout.c).
- Pits and holes: Levitation and Flying do not avoid them in Sokoban (trap.c, "You can't escape the Sokoban level traps"); floating up out of a pit takes a struggle ("air currents").
- Boulders cannot be pushed diagonally in Sokoban (hack.c).
- A cursed scroll of scare monster turns to dust when picked up (pickup.c). A bag of holding explodes if a wand of cancellation, a bag of tricks or another bag of holding goes in (pickup.c).
- Companion/ch05 error found: the "bag three times in four" claim is only half right (see above).
Left out as unverified: where the two mimics stand; how much the zoo's monsters differ by entry depth.
2026-12-26 rewritten for readers: cut from visible text: sample sizes, intervals, killer counts, dumplog shares, camp counts, pet remark. Heading ids unchanged.
2026-12-26 v2 rerun (native-size tty + curses, dd): camps ascender 62 -> 81, Sokoban puzzle work 21 of 62 (34%) -> 40 of 81 (49%), Sokoban branch 39 of 81; visible 'a third of the long stays' -> 'about half'. Prowler supplies 15 of the 41 Sokoban camps (26 of 52 without: 50%). Figure and all Sokoban shares are dumplog/xlog based: unchanged. scroll_earth depth-matched ratio 0.62 -> 0.91 (0.38-1.69), not quoted in the text.
-->

{{figure:sokoban}}

*Ascenders finish Sokoban more often than near-ascenders. They arrive about 1,700 turns later and take the prize about 1,300 turns later.*

Nearly every ascender went through Sokoban, and nine in ten took the prize (76% of near-ascenders did). They go in late, around turn 9,500, and take the prize near turn 14,800. Go in when you are strong, not early. 90% of ascenders end the game carrying a blessed luckstone, against 67% of the others.

### A third of the games that enter end there

A third of the games that enter Sokoban end inside it, at a median of turn 6,961. The commonest killers are leocrottas, soldier ants, owlbears, energy vortices, gargoyles, mumakils and white unicorns, then giant mimics and cockatrices. Do not go in much before turn 9,500 unless you are already killing soldier ants and owlbears.

### Keep the rules: it is cheap

Seven in ten ascenders who entered never broke a Sokoban rule. A break costs one point of Luck, which matters only if you need Luck soon. Rule breakers also ascend, so this is a cheap habit, not a requirement.

Sokoban is also where players park: about half of the long stays by ascenders were puzzle work in the branch. See [Camps and long stays](#camps-and-long-stays).

### What breaks the rules, and what it costs

You push boulders straight, never diagonally, into pits and holes. Each of these costs 1 Luck and counts as a violation:

- squeezing onto a boulder's square (the move-without-fighting prefix, or dropping your pack to fit)
- stepping over one as a giant
- breaking one, by force bolt, striking, a pick-axe or digging, or polymorphing it
- reading a scroll of earth
- dismounting onto one

The first floor has two scrolls of earth near the start. Leave them on the floor.

Luck drifts back by one point every 600 turns, so one slip leaves you unable to pray safely for up to 600 turns: praying at negative Luck angers your god. Sacrifice at a co-aligned altar repairs it faster: "a hopeful feeling" adds one Luck if it is negative, and "a feeling of reconciliation" sets negative Luck to zero (see [Camps and long stays](#camps-and-long-stays)). A luckstone changes the drift. An uncursed stone freezes Luck where it is, penalty included. A blessed stone lets a penalty heal and still protects good Luck. Carry the Mines' End stone blessed ([Holy water](#holy-water) does that), or leave it in the sack until you are done.

Flying and levitating do not get you across the pits and holes. In Sokoban they still catch you. The boulder is the only way across.

### The top floor

The last floor is a treasure zoo behind closed doors, one of them locked. Its monsters are made asleep, and they are generated as if you were four levels deeper than the level you left by the stairs. Two giant mimics pose as boulders at random spots, so a boulder the puzzle does not need can bite, and both of its claws stick to you.

The prize is a bag of holding or an amulet of reflection. The floor comes in two maps: one gives the bag three times in four, the other one time in four. Overall it is a coin flip, not the three-in-four you may have read. You cannot choose the map, so take what is there.

The prize lies on a square with a burned Elbereth and a cursed scroll of scare monster. That is the safest spot on the floor if the zoo wakes. The scroll scares everything except humans, elves and a few special monsters, and it keeps working when you attack from the square. Attacking costs you the engraving and about five points of alignment, not the scroll. Take the prize and leave the scroll, which turns to dust when you pick it up. Choose the prize from the pick-up menu: a plain pick-up of the pile can offer both.

Put the amulet on at once. Keep wands of cancellation, bags of tricks and other bags of holding out of the bag of holding. Any of them blows it up and takes everything inside.

### Monsters behind boulders

A monster trapped behind a boulder cannot get to you, but you can still get to it: thrown daggers and darts fly straight over a boulder, and most attack spells (magic missile, cone of cold) pass over too. Do not clear the way with force bolt or a wand of striking. They shatter the boulder, which costs Luck and a piece you need for the puzzle.

