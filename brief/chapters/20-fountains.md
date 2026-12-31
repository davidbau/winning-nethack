## Fountains and sinks {#fountains-and-sinks}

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
2026-12-26 rewritten for readers: cut cell counts, step and use percentages with intervals, use-by-depth and XL splits, early-summary 15x claim, dip-prompt counts, the ascender and near-ascender Excalibur counts and median XL, sink-use percentages; heading id changed from fountains to fountains-and-sinks (08-holy-water links to it). Black pudding and amorous demon odds dropped from prose (kept above).
2026-12-26 v2 refresh (data/v2/optional-summary.md Part B, optional-fs-units.json, shops-compare.md; rawN native-size tty plus curses, legacy 80x24 out, 277 ascender / 431 near games): ascender fountain cells 1,524 -> 2,022, walked onto 33.5% -> 39.1% (32 to 45), interacted 12.1% -> 14.2% (10 to 19; "one in eight" -> "one in seven"), dipped 11.5% -> 13.7%, quaffed 0.6% -> 0.7% (1 in 170 -> 1 in 140); near 12.3% -> 13.0% interacted, quaffed 2.5% -> 2.4%. Use by Dlvl (ascender) 1-4 24.3 -> 25.6%, 5-9 20.6 -> 23.7%, 10-14 15.6 -> 23.1%, 15-19 10.8 -> 10.6%, 20+ 10.9 -> 10.0%: "a tenth" now starts at Dlvl 15, sentence changed to Dlvl 1 to 14 / deeper. Dip prompts (ascender) 383 -> 597, potions 70.8% -> 74.5% ("seven in ten" -> "three in four"), scrolls 11.6% now ahead of long swords 6.2% (9.4% before), so "long swords and scrolls" -> "scrolls and long swords"; diluted share of potion prompts 43% -> 42% (unchanged in text, "over two in five"). Sink cells interacted: ascender 3.4% -> 4.7% (9 of 70 games), near 6.3% -> 7.5%: "almost never used" -> "rarely used". Excalibur counts (data note): ascender 12 of 277 games (was 10 of 334, 9 blessed, median XL 11), near 16 of 431 (was 15 of 460); not in visible text. Figure panels use these values; the dip-class panel is rebuilt from the v2 units file. Cell and prompt counts from curses pieces are upper bounds (message-window repaint); shares used.
2026-12-27 groups pooled: ascenders and near-ascenders differ by 3.3 points or less on every row of the use figure (walked onto 39.1% against 41.1%, used 14.2 against 13.0, dipped 13.7 against 10.4, quaffed 0.7 against 2.4, sinks 4.7 against 7.5) and their intervals overlap, so fountains-use and fountains-dipped show one group, "strong players". Pooled as k/n over 4,358 fountain cells (2,022 + 2,336; k backed out of the printed percentages, within one count) and 588 sink cells (295 + 293): walked onto 40.2%, used 13.6%, dipped 11.9%, quaffed 1.6%, sink used 6.1%. Intervals combine the two groups' own account-resampled 90% intervals (tools/brief_pool.py pool_pct), so they still reflect players, not cells. Dip prompts 597 + 501 = 1,098: potion 73.0%, long sword 9.6%, scroll 10.1%, everything else 7.3%; the only visible gap is long swords (6.2% ascenders, 13.6% near), left pooled. Sentence "for every 140 fountains" now uses the pooled 13.6% used and 1.6% quaffed (19 and 2 of 140).
2026-12-27 ordinary comparison (data/ordinary-summary.md section 1, data/ordinary-fountains.json; tools/optional_fs.py with kind ordinary, ordinary_fountain_scan.py, ordinary_fs_tables.py): 2,805 ordinary fountain cells (199 accounts) and 358 sink cells from 656 ordinary games (233 accounts), same rules (glyph seen on 8 turns, same detector of walked, quaff, dip and result messages, resampling of players). Walked onto 46.4% (43.9 to 48.8) against 40.2% strong; used 9.5% (7.2 to 12.0) against 13.6%; dipped 7.1% (5.2 to 9.0) against 11.9% (8.9 to 14.8); quaffed 2.4% against 1.6%; sinks 5.9% against 6.1%. Strong players meet more fountains below Dlvl 10 (1,669 of 4,358 cells; 101 of 2,805 ordinary), where use is lower in both groups, so the depth-matched rows carry the sentence: Dlvl 1 to 4 dipped 14.0% (9.6 to 18.7) against 7.1% (5.2 to 9.4), Dlvl 5 to 9 14.1% (10.4 to 17.5) against 7.2% (4.8 to 9.8). Dip classes (distinct prompts per cell): potions 802 of 1,098 strong (73%) against 275 of 394 ordinary (70%); long sword 10% and 9%. First caption was "walked past, dipped into sometimes and almost never drunk from"; "walked onto" 40% against 46% is not a difference worth a sentence, the dip rate is. Ascender and near-ascender dipped rates (13.7, 10.4) are both above the ordinary rate.
-->

<!-- 2026-12-29 dip contents in "Dipping potions and scrolls": data/holywater-summary.md sections 2 and 3 (1,992 potion dips in 114 games; 332 scroll dips in 49 games; unidentified 19% of potion dips, 2% of scroll dips; 92% of first dilutions followed by a second within 300 turns; 72% of dips are one bottle; lower bounds, partial recordings). -->
<!-- TODO-data: roles and XL of the seven ascender Excalibur games; dip-prompt counts by dip outcome (how many dips ended in blank scrolls vs water) -->

{{figure:fountains-use}}

*Strong players dip into about twice as many fountains as ordinary players, and almost nobody drinks from one.*

**Dip, don’t drink.** For every 140 fountains strong players see, they use about twenty and drink from two. Ordinary players use fewer: at the same depth, strong players dip into 14 in 100 and ordinary players 7 in 100.

Bring spare potions to make water, spare scrolls to make blank paper and, if you’re lawful, a long sword to try for Excalibur.

{{figure:fountains-dipped}}

*Potions are more than seven in ten of the dips.*

In 40% of potion dips the bottle is already diluted. Why dip it again?

### Dipping potions and scrolls

Stand on the fountain, type `#dip` and choose a stack. Dip ten identical potions once and you get ten diluted potions. Dip them again and you have ten bottles of uncursed water, ready for [the altar](#holy-water). Keep acid out of the mix. Water destroys it.

Ten scrolls take just one dip. Now you have ten blanks for [the marker](#the-marker). Water can erase a spellbook just as easily.

What strong players put in the water is mostly junk, but not only junk. Healing, fruit juice, object detection, invisibility and booze lead the diluted potions, and about one bottle in five is not identified yet. Strong players dip 90% of diluted stacks a second time to make plain water, and most dips are a single bottle. The scrolls that fade are the ones they do not want to read: create monster, light, teleportation, destroy armor, confuse monster and amnesia.

Each dip has a second roll, and that is where the risk is. Half the time a dip that changed something stops there. Otherwise one dip in thirty each brings a water demon, a water nymph or a swarm of water moccasins, and one in thirty curses the item. About one in eight uncurses a cursed item. A dip that gets this far dries the fountain up one time in three. Expect only a few dips per fountain, so dip the stack, not the single item.

The water demon can grant a wish, but the chance is (20 minus the level difficulty) percent: about 15% on Dlvl 5, nothing once the difficulty reaches 20. At the depths where players dip, a demon is a fight that might pay, not a plan.

### Excalibur

Excalibur is a long sword that does an extra 1 to 10 points of damage per hit and protects you from level drain while you wield it.

**Wait until experience level 5.** If you’re lawful, dip a single ordinary long sword. Each dip gives a Knight one chance in six of drawing Excalibur, anyone else one in thirty. A hand rises from the water, the sword comes back blessed, rustproof and fully repaired, and the fountain vanishes.

If Excalibur already exists, you’re out of luck. If you’re neutral or chaotic, the same hand can curse your sword, strip its rustproofing and even take a point of enchantment.

Dipping rusts an ordinary long sword a little each time, but Excalibur comes back fully repaired. Keep dipping a fresh long sword until the fountain dries up, and a lawful Knight’s odds approach one in two. For other lawful heroes they’re about one in eight.

{{scene:excalibur}}

### Sinks {#sinks}

**Ascenders leave sinks alone.** More than half of their games pass in sight of a sink, and a quarter walk onto one, but only 4% touch one at all: a kick, a ring dropped down it, a potion poured in. Not one drank from one.

<!-- 2026-12-31 per-game sink use (tools/optional_fs.py units in data/v2/optional-fs-units.json, same rules as the fountain figure: sink cell seen on at least 8 distinct turns; used = quaff or dip prompt, a sink result message, or Klunk with the hero within one cell). Ascender games with replays 277: saw a sink 150 (54%), walked onto one 67 (24%), any use 11 (4.0%): kicked 4, poured a potion 3, dropped a ring down it 5 or more, drank 0. Near-ascenders 431 games: saw 167 (39%), used 19 (4.4%; drank 5). All counts are floors (partial recordings). -->

A sink looks like a fountain but is white. It is not worth much. Kicking one gives only a "Klunk" four times in five. Beyond that you can meet a black pudding or an amorous demon, each once per sink, or see "Flupp" and find one random ring, once per sink: about three kicks in a hundred on a fresh sink. A random ring is a gamble, because it may be cursed.

A ring dropped down a sink is a test: many ring types identify themselves by what the sink does. But you pay for it. One time in twenty the ring comes back, one in five is buried at the sink (you can dig it up), and about three times in four it is gone for good.

<!-- 2026-12-31 Reader pass, NetHack 5.0: cmd.c dip, include/artilist.h Excalibur, artifact.c spec_dbon. -->
