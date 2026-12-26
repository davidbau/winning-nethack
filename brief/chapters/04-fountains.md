## Fountains and sinks {#fountains}

<!-- audit
2026-12-26 numbers from data/optional-summary.md Part B (tools/optional_fs.py, optional_fs_analyze.py): cells counted only if the symbol stayed on the map for 8 distinct turns with no adjacent letter or digit; fountain and sink share one symbol and are told apart by colour; a cell is "used" when a quaff or dip prompt, a result message or a kick message appears with the hero on (kick: next to) it. Partial coverage: lower bounds. 90% intervals resample players. Dip classes in the second figure come from data/optional-fs-units.json (distinct dip prompts per cell, tools/brief_fig_04.py).
2026-12-26 mechanics checked in nethack-c/upstream/src:
- fountain.c dipfountain: Excalibur needs a long sword, XL 5 or more, !rn2(Knight ? 6 : 30), quantity 1, not already an artifact, and Excalibur not yet in existence. A non-lawful hero gets the sword cursed, a 1 in 3 chance of -1, rustproofing removed, and the fountain disappears; a lawful hero gets it blessed, rust removed and rustproof, and the fountain also disappears. The sequence that follows for every other dip: water_damage with force set (no luck protection); if the item was changed and !rn2(2) nothing else happens; otherwise rnd(30): 16 curse, 17-20 uncurse (or "a feeling of loss"), 21 water demon, 22 water nymph, 23 snakes, 24 gem or gush, 25 gush, 26-27 flavour, 28 lose a tenth of your gold if you carry more than 10, 29 coins, else nothing. Finally dryup: 1 in 3.
- trap.c water_damage: scrolls and spellbooks other than blank ones fade to blank (no luck check when force is set); a potion that is not water dilutes once (stack-wide), a diluted one becomes plain uncursed water (blessed and cursed cleared); acid is destroyed; iron things rust; non-waterproof containers let water into their contents.
- fountain.c dowaterdemon: wish if rnd(100) > 80 + level_difficulty(), so (20 - difficulty)% at most.
- dokick.c sink kick: 4 in 5 "Klunk"; otherwise black pudding (1 in 3, once per sink), amorous demon (1 in 3, once per sink), else 1 in 3 "Flupp" with a ring (once per sink, a random ring), else a hurt foot. Starting from a fresh sink the ring is 4/135 per kick, about 3%.
- do.c dosinkring: ring dropped down a sink is identified or called by effect for many types; afterwards 1 in 20 it backs up and comes back, else 1 in 5 of the rest is buried, else it is used up.
2026-12-26 rechecked by the revision pass. Excalibur odds simulated from dipfountain and dryup: per dip, Lady with probability 1/6 (Knight) or 1/30; else water_damage on a plain long sword rusts it for the first three dips (a change, so half the time the dip ends before dryup), after that nothing changes and dryup runs every dip at 1/3; the Lady branch also removes the fountain for a non-lawful hero. 400,000 trials each: Knight 0.488, others 0.131, so about one in two and one in eight (a rustproof sword would give 0.376 and 0.093). The fountain also dries up in town only after a warning, and a successful Excalibur dip in town angers the watch (in_town test at the end of the Lady branch). dosinkring: 1/20 returns, of the rest 1/5 is buried (about 19% overall, diggable), the rest (about 76%) is used up. water_damage destroys potions of acid. Diluted share of potion prompts recomputed: 117 of 272 = 43%. Early-summary: ascenders dipped 14.6 times as often as ordinary games in turns 5,000 to 10,000 (interval 2.0 to 55.4, 12 ascender accounts against 145).
Left out as unverified or not in the data: Excalibur by role (the recordings do not give the role of the seven who got it); water-moccasin and nymph rates among ascenders (counts of prompts only).
-->

<!-- TODO-data: roles and XL of the seven ascender Excalibur games; dip-prompt counts by dip outcome (how many dips ended in blank scrolls vs water) -->

{{figure:fountains-use}}

*Fountains are walked past, dipped into sometimes and almost never drunk from.*

An ascender uses about one fountain cell in eight, nearly always by dipping something into it, and drinks from one about once in 170 cells. They use them early: levels seen on Dlvl 1 to 9 get used a fifth to a quarter of the time, deep ones about a tenth. The reasons to dip are to dilute potions, to blank scrolls, and, if you are lawful with a long sword, to try for Excalibur. Sinks are the same symbol and almost never used.

### Use, by depth and level

Ascenders' recordings show 1,524 fountain cells on 612 levels in 75 games. The hero stepped onto a third of them (34%, 26 to 39%) and used 12% (7 to 17%). Dips were 11.5% of all cells and quaffs 0.6%. Near-ascenders look the same, except that they quaff more (2.5%, 1 to 4%). In 23 of the 75 ascender games that saw a fountain, the hero used one at least once.

The decline with depth and time is sharp. On levels seen at Dlvl 1 to 4 the hero used a fountain 24% of the time, on Dlvl 5 to 9 21%, on Dlvl 15 and deeper 11%. By experience level: 27% for XL 1 to 7, 33% for XL 8 to 12, 21% for XL 13 to 17 and 3% from XL 18. These are shares of levels seen at each depth or level, so they show when fountains get used, not why. In turns 5,000 to 10,000, ascenders dipped about 15 times as often per turn as ordinary games (12 ascender accounts against 145, interval 2 to 55: a small sample, but the interval excludes 1).

{{figure:fountains-dipped}}

*Seven in ten dip prompts are potions.*

Looking at the dip prompts, 71% of the 383 distinct items offered by ascenders were potions, 9% long swords, 9% scrolls, and the rest armor, rings and amulets, spellbooks and odd things. 43% of the potion prompts (117 of 272) were for potions already diluted: the players are making water.

### Dipping potions and scrolls

A dip nearly always works. A scroll that is not blank turns into blank paper: this happens every time, whatever your luck. A spellbook does the same. A potion is diluted the first time, and a diluted potion turns into plain water the second time, with the blessed or cursed state wiped out. The exception is a potion of acid, which the water destroys. The whole stack is changed in one dip. So two dips of a stack of ten potions give ten potions of uncursed water, and one dip of ten scrolls gives ten blank scrolls. [Holy water](#holy-water) and [the marker](#the-marker) pick it up from there.

Each dip then has a second roll, and that is where the risk is. When the dip changed something, half the time that is the end of it. Otherwise one dip in thirty each brings a water demon, a water nymph or a swarm of water moccasins, and one in thirty curses the item. About one in eight uncurses a cursed item. A dip that gets this far then dries the fountain up one time in three. Plan on a few dips per fountain, so dip the stack, not the single item.

The water demon can grant a wish (at the same odds when you quaff), but the chance is (20 minus the level difficulty) percent: about 15% on Dlvl 5, nothing once the difficulty reaches 20. At the depths where ascenders dip, a demon is a fight that might pay, not a plan.

### Excalibur

A lawful character at experience level 5 or more who dips a single long sword has a one in thirty chance per dip of being given Excalibur. A Knight has one in six. A hand rises from the water, the sword becomes blessed, rustproof and fully repaired, and the fountain disappears. If you are not lawful, the same roll curses the sword, may take a point of enchantment, strips any rustproofing, and also removes the fountain. Only one Excalibur can exist at a time, and the sword must be a single long sword. A dip that does not fire can still rust it.

The arithmetic is against a non-Knight. A dip that rusts the sword (the first three dips) skips the dry-up roll half the time, so the fountain lasts longer than one in three per dip suggests. Working it through: a Knight who keeps dipping at one fountain gets Excalibur about one time in two, a non-Knight about one time in eight, and the sword is rusty by then. In the recordings, 10 of 334 ascender games dipped a long sword or met the Lady: she blessed the sword in seven and refused in none. The median XL in those ten games was 12. Near-ascenders: 15 of 460 games, 9 blessed, median XL 9. These counts are lower bounds.

### Sinks

A sink looks like a fountain but is white, and it is not worth much. Ascenders used 3.4% of the sink cells they saw (1 to 7%), in 5 of 58 games that saw one; near-ascenders 6.3%. Kicking a sink gives only a "Klunk" four times in five. Beyond that you can meet a black pudding (about one kick in fifteen) or an amorous demon (about one in twenty), each once per sink, or see "Flupp" and find one random ring, once per sink: about three kicks in a hundred on a fresh sink. A random ring is a gamble, because it may be cursed.

A ring dropped down a sink is a test: many ring types identify themselves by what the sink does. But you pay for the test: one time in twenty the ring comes back, about one in five of the rest is buried at the sink (you can dig it up), and about three times in four it is gone for good. Do it with a ring you can spare.

### What to do

Dip stacks of potions twice to get water and stacks of scrolls once to get blank paper, on a level where you can fight what comes up. Do it early, while you can use the blank scrolls and holy water. Do not quaff. If you are a Knight with a long sword and XL 5 or more, dip it: about one fountain in two gives Excalibur. Another lawful character can try, and about one fountain in eight pays. Not in Minetown: the first dry-up warns the watch, and the next one or an Excalibur dip turns them hostile (see [The Mines and Minetown](#the-mines-and-minetown)). If you are not lawful, do not dip a long sword once you reach XL 5, because the same roll that would give a lawful character Excalibur gives you a cursed sword. Ignore sinks unless a ring is worth a few kicks.
