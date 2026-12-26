## Sokoban

<!-- audit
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
-->

{{figure:sokoban}}

*Ascenders finish Sokoban more often than near-ascenders. They arrive about 1,700 turns later and take the prize about 1,300 turns later.*

Nearly every ascension went through Sokoban. Of the 335 ascensions in the cohort, 333 entered and 297 (89%) took the prize; two never went in. Among near-ascenders 461 of 607 (76%) took it. The dumplogs say the same thing with timing: ascenders step in at turn 9,500 (others 7,800) and take the prize at 14,800 (13,500). They get there later, not slower: the gap between entry and prize is about the same in both groups (read from medians of different games, so only roughly). Dumplog shares are 88% of 383 ascender games against 81% of 571 deep games that did not ascend, and 90% of ascenders carry a blessed luckstone at the end against 67%. There are no intervals on the dumplog numbers. Among ordinary games that last 15,000 turns, 79% enter Sokoban and 33% take the prize; all 35 ascender games that long entered and 83% took it. Those are survivors on both sides.

### A third of the games that enter end there

Of 3,288 cohort games that entered Sokoban, 1,096 (33%) ended inside it, at a median of turn 6,961; 45 of them had already taken the prize. The commonest killers: leocrotta (62), soldier ant (43), owlbear (36), energy vortex (35), gargoyle (30), mumak (29), white unicorn (26), giant mimic (19), and cockatrice touches or corpses (47). Thirty-seven more quit. The log has no experience level at entry, so it cannot say what level is safe. Ascenders go in around turn 9,500; do not go in much sooner than that unless you are already killing soldier ants and owlbears.

### Keep the rules: it is cheap

Seven in ten ascenders who entered never broke a Sokoban rule (229 of 333). For near-ascenders it is six in ten (343 of 582). The 95% intervals (64 to 74% and 55 to 63%) do not overlap, but the groups here come from the cohort log, where a near-ascender is a non-ascender who reached Gehennom or Dlvl 20, so read it as a lean. A break costs one point of Luck and matters only if you need Luck soon. Rule breakers also ascend: the cohort includes 104 of them. The data cannot say how many others lost a game to the missing Luck.

Sokoban is also where players park. Of 62 long stays by ascenders (2,500 or more turns on one level), 21 were puzzle work, and 20 were in the Sokoban branch. See [Camps and long stays](#camps-and-long-stays).

### What breaks the rules, and what it costs

You push boulders straight, never diagonally, into pits and holes. Each of these costs 1 Luck and counts as a violation:

- squeezing onto a boulder's square (the move-without-fighting prefix, or dropping your pack to fit)
- stepping over one as a giant
- breaking one, by force bolt, striking, a pick-axe or digging, or polymorphing it
- reading a scroll of earth
- dismounting onto one

The first floor has two scrolls of earth near the start. Reading one costs a point of Luck and counts as a break.

Luck drifts back by one point every 600 turns, so one slip leaves you unable to pray safely for up to 600 turns: praying at negative Luck angers your god. Sacrifice at a co-aligned altar repairs it faster: "a hopeful feeling" adds one Luck if it is negative, and "a feeling of reconciliation" sets negative Luck to zero (see [Camps and long stays](#camps-and-long-stays)). A luckstone changes the drift. An uncursed stone freezes Luck where it is, penalty included. A blessed stone lets a penalty heal and still protects good Luck. Carry the Mines' End stone blessed ([Holy water](#holy-water) does that), or leave it in the sack until you are done.

Flying and levitating do not get you across the pits and holes. In Sokoban they still catch you. The boulder is the only way across.

### The top floor

The last floor is a treasure zoo behind closed doors, one of them locked. Its monsters are made asleep, and they are generated as if you were four levels deeper than the level you left by the stairs (the entry floor counts as one). Two giant mimics are placed on the floor posing as boulders, at random spots, so a boulder the puzzle does not need can bite, and both of its claws stick to you.

The prize is a bag of holding or an amulet of reflection. The floor comes in two maps, and the map decides: one gives the bag three times in four, the other one time in four. Overall it is a coin flip, not the three-in-four you may have read. You cannot choose the map, so take what is there.

The prize lies on a square with a burned Elbereth and a cursed scroll of scare monster. That is the safest spot on the floor if the zoo wakes. The scroll does the work: it scares everything except humans, elves and a few special monsters, and it keeps working when you attack from the square. Attacking costs you the engraving and about five points of alignment, not the scroll. Take the prize and leave the scroll, which turns to dust when you pick it up. When you pick up, choose the prize from the menu: a plain pick-up of the pile can offer both.

Put the amulet on at once. The bag of holding is useful the moment you have it, but keep wands of cancellation, bags of tricks and other bags of holding out of it. Any of them blows the bag up and takes everything inside.

### What to do

Go in with a way to kill at range and a way to get out. The pet is an opinion, not a finding: the data shows no effect from keeping one.

Do the puzzle by the rules. It costs little, and a blessed luckstone makes the odd mistake free. Leave the earth scrolls on the floor, take the prize, and leave.
