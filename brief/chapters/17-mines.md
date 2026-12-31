## The Mines and Minetown

<!-- audit
2026-12-26 data: data/events-progression.md and .json (stage medians and quartiles: Mines, Minetown, luckstone, first protection from start), data/gold-audit.md and gold-audit-protection-rows.json (every protection purchase: offer, XL, Dlvl, turn), data/gold-summary.md (protection table: median offer, XL, turn, share covered by carried gold, purchases per game), data/shopgold2-summary.md (CORRECTED traceback of protection money; the earlier shopbag and gold tables are not used), data/pipelines-summary.md (camps), data/altar2-analysis.json (Minetown altar camps).
2026-12-26 caveats: recordings are partial, so counts are floors. Dlvl 5 to 8 is where Minetown can be, but the same depths can hold a main-dungeon temple, and the purchase rows carry no branch; "Dlvl 5 to 8" is therefore a hint of Minetown, not proof. The purchase rows' "game" field is an account name; I do not quote game counts from it. The 108 purchases are "confirmed or probable" (36 confirmed by the priest's reply).
2026-12-26 C source (nethack-c/upstream):
- priest.c priest_talk: suggested = u.ulevelpeak x rn1(101, 150 + 40 x cheapskate_count), i.e. 150 to 250 per level reached at most; quan = carried gold / (3 x suggested), at least 1; the prompt quotes suggested x quan and twice that; an offer of at least 2 x suggested x quan and under 3 x suggested x quan gives one pass of the protection loop per 2 x suggested; the first pass sets protection to 2 to 4 (rn1(3,2)) if there is none, later passes add 1 (always below 9, then 1 in the current value, to 20); a smaller offer than suggested x quan is "Cheapskate" (count +1, so +40 per level next time) if you could afford twice the offer, otherwise a thank-you; offering 0 costs 1 alignment if co-aligned. money_cnt (hack.c) counts only the loose gold in the main inventory: gold in a bag is not counted.
- pray.c angrygods: sets u.ublessed = 0 first (all divine protection lost on any angry-god result).
- dat/dungeon.lua: Minetown is Mines level 3 or 4 (base 3, range 2) with 7 variants; dat/minetn-1.lua is Orcish Town (shopkeeper corpses, iron bars, orcs, an aligned-cleric corpse instead of a priest, altar commented "defiled; useful for BUC but never coaligned"); minetn-2 to 7 place a temple altar with align[1] of a list shuffled in dat/nhlib.lua (law, neutral, chaos): one in three for a given hero.
- fountain.c dipfountain and dryup: a dip of a non-Excalibur item calls water_damage (force); if it did something there is a 1 in 2 chance of stopping there; otherwise rnd(30) picks an effect (21 water demon, 22 water nymph, 23 water moccasins, 28 gold loss); after those dryup runs: a 1 in 3 chance of drying (always once warned); so a dip that did something dries it 1 in 6 of the time, one that did nothing 1 in 3. In a town (in_town) the first time it would dry, a peaceful watchman in line of sight yells "Hey, stop using that fountain!" and the fountain is marked warned (if none sees you, "The flow reduces to a trickle"); after that it dries on the next dryup and angry_guards runs. A successful Excalibur dip in town also angers the guards.
- priest.c priest_talk: the protection branch does not test the priest's alignment; a cross-aligned temple priest sells it too (he must be peaceful and in his temple).
2026-12-26 (second pass) rechecked after review. priest.c priest_talk read again: the cheapskate count is kept per priest (EPRI); offer 0 or Escape (bribe returns 0) adds 1 and costs 1 alignment if co-aligned; an offer below suggested x quan adds 1 only if gold carried exceeds twice the offer; protection needs an offer of at least twice the first quoted number and less than three times it, so 500 per level in loose gold gives quan 1 but the buyer must still type the second quoted number (an offer of three times the first number or more buys nothing); an offer at or above the gold carried is capped to all gold. Clairvoyance is HClairvoyant incremented by 500 x offer / suggested up to double: a temporary intrinsic, not a spell. In the stage rows "others" are the 571 near-ascender dumplogs; the purchase rows (108 and 107 purchases, 37 and 45 games) come from 22 and 31 accounts. shopgold2-summary.md: honest sales 15% (29 purchases, 10 games) and 12% (74, 21 games) of early protection money, trick 25% and 9% (mostly three or four accounts). events-progression matched: priest protection ratio 0.92 (0.32 to 2.08), no depth difference. Median purchase Dlvl 12; 43 of 104 with a known level at Dlvl 5 to 8; rows carry no branch, so a trip back to Minetown is not shown. Mines content from C: makemon.c m_initweap (dwarf: 3 in 4 get no weapon-and-shield set, of which 1 in 3 gets a pick-axe = 1 in 4 of all dwarves; mattock 1 in 4 x 1 in 2 = 1 in 8), role.c (gnome and dwarf heroes: gnomes and dwarves are "lovers", mostly peaceful), dig.c watch_dig (one warning, then arrest; walls, doors, fountains, trees in town; zapped digging arrests at once), dat/minend-1/2/3.lua (seven niches and a shuffled place list; treasure chamber at x 69-70, y 4-5; three corner spots with level teleporters at two of them), dat/minetn-1.lua Orcish Town. Not verified in this pass: how many Catacombs undead there are (left out).
LEFT OUT as unverified: purchase timing relative to the first visit of a given game (rows do not carry visit order); how many ascenders enter the temple on first arrival; shop behaviour in Minetown specifically.
2026-12-26 v2 refresh (data/v2/group1-compare.md ch07, shops-compare.md, gold-audit.md, group1/events-matched.json; rawN, legacy 80x24 out; dd variant): depth-matched protection ratio 0.92 (0.32 to 2.08) -> 1.32 (0.85 to 1.85), tty 1.35: direction flipped, interval includes 1, "buy at the same rate" still the only reading and no sentence in the text rests on it. First priest protection in games recorded from the start: ascender 13,245 (12 games, Dlvl 8) -> 11,904 (23 games, Dlvl 6), near 4,703 -> 4,785 (40 games): updated in the figure only; the visible 17,600 first purchase (protbuy, dumplog end state) is not a rerun output and stays. Protection purchases (all, confirmed or probable) ascender 108 -> 155 (raw 207), median offer 6,132 -> 5,456, median XL 14 -> 12, turn 27,831 -> 23,714, Dlvl 12 -> 7.5; near median offer 3,600 -> 2,669 (tty 3,543; the XL 9 -> 6 change is curses). Visible "XL 12 to 14" kept (12 is inside). Traceback of ascender protection money: monster drops 17% -> 27% (tty 21%), vault 15% -> 13%, Ludios 14% -> 11%, unexplained 13% -> 7%: the visible "floor gold, kill drops, vaults and Fort Ludios" still holds, now with kill drops largest. Protection rows in the figure: 207 and 211 raw rows reduced to 159 and 141 by removing repeats of the same game, offer, level and Dlvl within 300 turns (curses repaint); 125 of 159 ascender rows inside 300 to 500 gold per level. Accounts with a purchase 22 / 31 -> 23 / 37. Camps (pipelines): ascender 62 -> 81 camps, near 55 -> 59 (tty 41 and 53), not quoted in the visible text. Stage medians (Mines 1,160, Minetown 3,500, luckstone 13,800) are dumplog-based and unchanged.
-->
<!-- 2026-12-26 rewritten for readers: protection rewritten from data/protbuy-summary.md (87% of ascenders hold priest points; first purchase median turn 17,600, middle half 11,900 to 21,300; typical final 9 points; any priest sells it: 112 of 135 purchases with known mood were at a forbidding-feeling temple). Dropped the old 13,200 first-purchase figure (wrong, early-biased), the XL 14 / turn 27,800 all-purchase medians, gold-source percentages, Dlvl 5 to 8 purchase counts, camp counts and stage quartiles. -->
<!-- 2026-12-26 mines rewrite for players, checked against nethack-c/upstream: dat/dungeon.lua: Mines branch base 2 range 3 (Dlvl 2 to 4), Mines length rn1(2,8) = 8 or 9 levels (dungeon.c), Minetown base 3 range 2 of the Mines (Mines level 3 or 4, Dlvl 5 to 8), nlevels 7; Mines' End last, nlevels 3. dat/minefill.lua: 6 to 8 gnomes, a gnome lord, 2 dwarves, 2 random G, one random h or G; no hill orcs (they are only in dat/minetn-1.lua, Orcish Town, 5 to 15 orcs and shamans, hostile). role.c: dwarf and gnome hero races have gnomes and dwarves as race-peaceful (peace_minded race_peaceful). u_init.c: only the Archeologist starts with a pick-axe (the dwarf-race mattock line is commented out). dig.c: effort 10 + rn2(5) + abon + spe - erosion + udaminc, doubled for a dwarvish hero; down done at effort > 250; W_NONDIGGABLE walls; dungeon.c Can_dig_down = not hardfloor, not the dungeon's last level, not the invocation level. Hard floor flag (dat/*.lua): Sokoban entry, Quest levels, Wizard's Tower, Vlad's Tower, Valley, Sanctum, Planes; Castle and Mines' End are last levels. Sokoban: every level has non_diggable walls. shk.c: a shopkeeper at the door says "Will you please leave your pick-axe outside?" and blocks it. Minetown variants (dat/minetn-1..7.lua; there is no plain Frontier Town file in 5.0: minetn-1 is Orcish Town): 2 Town Square, 3 Alley Town, 4 College Town, 5 Grotto Town, 6 Bustling Town, 7 Bazaar Town. Fountains: 1:2, 2:2, 3:2, 4:2, 5:3, 6:0, 7:2. Shops with chance: 2 general 90, tool 90, food 90, candle sure; 3 general and candle sure, tool 30 and 40, food 90, wand 30; 4 books and candle sure, tool, food, general 90; 5 and 6 candle, general, tool, food all fixed (6 has 2 watch captains); 7 candle sure, general 60, food 50 twice, tool 50 and 30. Temples have no chance roll in 2 to 7; altar align from the shuffled list. Orcish Town: shops dead (shopkeeper corpses, 7 candles scattered, empty wands), altar "noalign" defiled, no priest. Mines' End: minend-1 luckstone in niche place[5] (rubies), a mimic posing as a luckstone at place[7], loadstone at place[4], flint absent; minend-2 luckstone at (70,5) in the gem chamber, 9 potions at x10 (booze, object detection) at the west end; minend-3 nommap, luckstone at place[2] and flint at place[1], level teleporters on both, 5 scrolls, 4 spellbooks. Not verified: Catacombs undead count; digging down on the middle Sokoban floors. Stage turns kept from data/events-progression.md. -->

{{figure:mines-minetown}}

*Ascenders reach the Mines and Minetown on the same schedule as everyone else. A typical protection purchase costs 300 to 500 gold for each level you have reached.*

Take a pick-axe from a dwarf, buy protection in Minetown, and take the luckstone at the bottom. Ascenders enter the Mines at about turn 1,160, reach Minetown at about turn 3,500, and get the luckstone around turn 13,800; 88% get it, and at the end 90% carry a blessed luck item, usually the luckstone. See [Holy water](#holy-water).

### The Mines branch: a second staircase on Dlvl 2 to 4 {#the-branch}

A second down staircase on Dlvl 2, 3 or 4 leads into the Mines: eight or nine cave levels with no rooms. Minetown is the third or fourth of them (Dlvl 5 to 8) and Mines' End is the last (Dlvl 10 to 13). The ordinary levels hold gnomes, gnome lords and dwarves, plus the odd hobbit or dwarf lord. Hill orcs live only in Orcish Town. If you are a gnome or a dwarf, the gnomes and dwarves are generally peaceful, and killing a peaceful costs Luck and alignment. Anyone else faces crowded levels.

### A pick-axe from the dwarves {#a-pickaxe-from-the-dwarves}

Only the Archeologist starts with a pick-axe, but more than a third of the dwarves in the Gnomish Mines carry a pick-axe or a dwarvish mattock. By turn 5,000, 80% of strong players have a digging tool, and almost half took it in the Mines, mostly from a dwarf on the first two levels. A digging tool lets you:

- dig down for a fast descent and an escape from a bad fight (apply, direction `>`);
- dig through walls to shortcut a level;
- break into a closed [vault](#vaults).

Digging is slow, but dwarvish heroes dig twice as fast.

You cannot dig down on the Sokoban entry level, in the Quest, the Wizard's Tower, Vlad's Tower, the Valley, the Sanctum, the Planes, the Castle or Mines' End. Sokoban walls are undiggable on every level, and so are the Castle's.

Leave your pick-axe or mattock outside the shop. The shopkeeper won’t let you in with it.

In Minetown, dig into a wall, door, tree or fountain and the watch will warn you once. Try again and you’re under arrest. Zap a wand of digging and you get no warning. (When one watchman turns hostile they all do.)

### Minetown variants, shops and temple {#minetown}

Every variant but Orcish Town has a temple with a priest and a candle shop run by Izchak. Shops marked "maybe" may be missing.

{{html:town-maps}}

::: print-only
| Variant | Shops | Fountains | Note |
|---|---|---|---|
| Orcish Town | none; shopkeepers dead | 2 | no priest, defiled altar, orcs |
| Town Square | general, tool, food: maybe | 2 | |
| Alley Town | general; tool, food, wand: maybe | 2 | |
| College Town | books; general, tool, food: maybe | 2 | |
| Grotto Town | general, tool, food | 3 | mostly dark |
| Bustling Town | general, tool, food | 0 | two watch captains |
| Bazaar Town | general, tool, food: maybe | 2 | small shops |
:::

In the six ordinary towns the altar is lawful, neutral or chaotic at random, so it is yours one time in three. A priest of another god still sells protection; [Altars](#altars) covers sacrifice and conversion. Orcish Town comes up one game in seven. Its altar is defiled (good for finding blessed and cursed items, never yours) and there is no Izchak, only a few candles on the floor.

Dipping in a fountain in town draws the watch. A dip dries a fountain 1 time in 6 to 1 in 3. The first time, a watchman who sees you yells "Hey, stop using that fountain!"; the next time it dries and the watch turns hostile. Dip elsewhere.

### Protection from the priest

A temple priest can lower your armor class in return for a donation. Buy three points of protection at AC 0 and your AC drops to −3. You keep those three points even when you take off your armor.

**Stand beside a peaceful priest in the temple and type `#chat`.** A priest of another god will do. When the priest asks how much you’ll give, **pay the higher of the two suggested amounts.**

You can buy protection again. Watch what happened when one hero paid the same priestess twice.

- **2,024 or 4,048?** The hero paid 4,048. “Thou hast been rewarded for thy devotion.” Check your AC when you see that message. The first grant lowers it by 2 to 4 points. A large payment can buy several grants at once.
- **2,387 or 4,774?** With only 4,231 left, the hero paid 2,387. “Thou art indeed a pious individual.” That blessing gives you a glimpse of the surrounding map from time to time. Your AC stays the same.

Don’t round up too far. At three times the lower quote (6,072 for the first offer), you get no protection at all. “Thy selfless generosity is deeply appreciated” means your AC didn’t budge.

<!-- Mechanic check, 2026-12-27. NetHack 5.0.1, 08eef34d84.
priest.c priest_talk (635–725) displays X and 2X. Only offers from 2X inclusive to 3X exclusive reach the protection loop. Use the displayed X, which includes the loose-gold multiplier. do_wear.c find_ac subtracts u.ublessed. Outside Gehennom, pray.c prayer_done type 0 calls gods_upset then angrygods, which zeros u.ublessed before rolling punishment. A prayer that merely fails to fix a minor trouble is different.
Cross-check: Companion 3b089ac, Divine Relations, lines 4669 and 4807. -->

Take the gold out of your bag before you chat. The higher price starts at 300 to 500 gold per experience level you’ve reached. Show more gold and the priest may ask for more. Offering nothing, even by pressing Escape, makes the next visit more expensive.

Short of gold when you reach Minetown? Three in four strong players who buy protection wait for a return trip, usually about 6,500 turns later, around experience level 9.

Of 383 winners, 333 finished with protection. Half of those had nine points or more. Beyond nine, you can pay the higher price many times without gaining another point.

**Mind your prayer timing.** Anger your god by praying too soon and you can lose every point.

<!-- 2026-12-30 data/digtool-summary.md (tools/digtool_scan.py; 94 strong games recorded from the start: 82% have a digging tool by turn 5,000, 45% of those picked up in the Mines, 56% of Mines pick-ups on Mines level 1 and 24% on level 2, 10% Archeologist starts, wands about 22%). data/ordering-summary.md section 1 (43 strong games where the first purchase is seen from the start: 26% bought on the first Minetown visit, 74% on a later visit; median 6,500 turns after first arrival, quartiles 1,000 to 14,200; XL 9). data/protgold-summary.md (tools/protgold_scan.py, 42 games: floor gold 37%, monster drops 22%, vault 15%, selling 13%; gold first covers the price at about XL 9, a median 717 turns before the offer: they wait for gold). -->

### Mines' End: where the luckstone hides {#mines-end}

Kick each gray stone with `^D` toward open floor. If it won’t budge, leave it. A cursed loadstone is heavy enough to stop you and you can’t drop it.

- **Mimic of the Mines.** Search the walls for secret doors. Of seven niches, one holds the luckstone, four hide mimics and one holds a real loadstone.
- **Gnome King’s wine cellar.** Dig through the rock to the four squares full of gems. In the layout shown, head east. The wine is in the west.
- **Catacombs.** Magic mapping fails here. Check the three marked spots. Both the luckstone and the flint sit on level teleporters.

{{html:end-maps}}

<!-- 2026-12-27 revision: data/protbuy-spotcheck.txt lines 12–22 and priest.c 632–712. Two actual transactions at XL 11. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: cmd.c chat, priest.c priest_talk. Protection purchase. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: priest.c priest_talk, do_wear.c find_ac. data/protbuy-summary.md, 333/383 winners retained protection, median nine among holders. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: minend-2.lua non_diggable bounds, minend-3.lua mazewalk. Complete levels in data/mines-end.txt. -->
