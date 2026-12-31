## Luck {#luck}

<!-- audit
2026-12-28 clover: pray.c dosacrifice (about line 2085 to 2118): orig_luck saved, luck_increase = value*LUCKMAX/(MAXVALUE*2), zero if orig_luck > value, capped so Luck does not pass the corpse value; negative Luck is reset to 0; if u.uluck != orig_luck the game prints "You glimpse a four-leaf clover at your feet" (Blind: "You think something brushed your foot"; Hallucination: crabgrass). So the clover means Luck changed, including -n to 0; no clover means no change.
2026-12-27 data: data/luck-dump.json (tools/luck_extract.py on quadro over the 954 NAO dumplogs: 383 ascenders, 571 near-ascenders by xlog achieveX/maxlvl as in tools/kitskills_dump.py), data/luck-summary.json (tools/luck_analyze.py), figure tools/brief_fig_luck.py -> brief/figures/luck.svg; data/dungeon-paths.md (Mines' End luckstone median 13,780, quartiles 9,570 to 19,590, 338 of 383 ascenders = 88%); data/events-progression.md (90% against 67% blessed luckstone, same as the dumplog count here); data/pipelines-summary.json (unicorn gem events: 7 of 214 ascender games, 9 of 308 near-ascender games with 1,000 or more observed turns); data/prayer-summary.md (no bad prayer in 198 ascender prayers).
Counts (dumplog Inventory section; "luck item" = luckstone, Heart of Ahriman (a luckstone), Orb of Fate or Tsurugi of Muramasa, the items confers_luck() accepts): blessed luck item in the pack 344 of 383 ascenders (89.8%) and 382 of 571 near-ascenders (66.9%); uncursed (or BUC not shown) 33 (8.6%) and 126 (22.1%); cursed 2 and 5; none 4 and 58. Blessed luckstone proper (not quest artifacts): 315 and 351. Luck item only inside a container: 2 and 11. Two or more luckstones in the pack: 7 and 32 (quest artifacts not counted). Final Attributes "extremely lucky" (Luck of 10 or more, Luck = uluck + moreluck): 307 (80.2%) and 290 (50.8%); "unlucky": 0 and 11. "Bad luck did not time out" (uncursed or cursed stone): 35 ascenders, 132 near. Sokoban line "You did not violate any of the special Sokoban rules": 254 of 380 ascenders who entered (66.8%), 299 of 560 near-ascenders (53.4%); violated three or more times: 41 and 101 (10.8% and 18.0%).
Caveats: the dumplog shows the end state, not when Luck was gained or lost. Selection: near-ascenders who died early had less time to bless a stone. Quest artifacts (Valkyrie, Samurai, Archeologist) are in the 90% and 67%: 57 and 75 games carry one.
No scan of recordings for "You murderer!" or "You feel guilty": the dumplog has no such counts and recordings are partial; the Sokoban conduct line and the final Luck are the contrast I could show. Prayer outcomes are in chapter 02c's data (data/prayer-summary.md).
C source (nethack-c/upstream/src), read for this chapter:
- timeout.c nh_timeout: baseluck = 1 on a full moon, minus 1 on Friday the 13th (also -4 after killing the quest leader, +1 for an Archeologist in a fedora); only when moves % 600 == 0 (300 with the Amulet or an angry god) and uluck differs from baseluck; time_luck = stone_luck(FALSE), nostone = no luckstone carried and stone_luck(TRUE) == 0; uluck falls toward base if (nostone or time_luck < 0), rises if (nostone or time_luck > 0). So blessed stone: good Luck stays, bad Luck recovers; cursed: the reverse; uncursed: neither moves.
- attrib.c stone_luck: sums quantity over INVENTORY ONLY (not containers) of confers_luck objects, cursed minus, blessed plus, uncursed plus only with include_uncursed; returns the sign. set_moreluck: moreluck = +3 (LUCKADD) with a non-cursed majority, -3 cursed. change_luck clamps u.uluck to -10..10; Luck = uluck + moreluck (max 13). artifact.c confers_luck: luckstone or an artifact with SPFX_LUCK (Tsurugi of Muramasa, Orb of Fate in artilist.h).
- allmain.c: full moon "You are lucky!  Full moon tonight." change_luck(+1); new moon "Be careful!  New moon tonight." no Luck change; Friday the 13th change_luck(-1). calendar.c phase_of_the_moon, friday_13th use the real clock. uhitm.c (hissing cockatrice, mhitu AD_STON): new moon makes every hissing start stoning (otherwise 1 in 10), a lizard corpse no longer overrides it (5.0 comment).
- mon.c xkilled: peaceful or tame, change_luck(-1) (peaceful 1 in 2); human, not always hostile, malign <= 0, not a role monster, hero lawful or neutral: -2, "You murderer!", telepathy lost; coaligned unicorn (sgn alignment match): -5 "You feel guilty..."; quest leader -20; quest guardian -4. Tame: adjalign -15 and "rumble of distant thunder".
- dokick.c breakobj/hero_breaks (mirror -2, eggs), dothrow.c breakmsg (mirror -2), uhitm.c hmon mirror -2. eat.c cannibalism -rn1(4,2) = -2 to -5 and permanent aggravate monster (for non-orc, non-Caveman races).
- dothrow.c gem_accept (unicorn): coaligned: identified gem +5, named/formally guessed +2, unknown +1; cross-aligned: identified rn2(7)-3, otherwise rn2(3)-1; glass or non-gems: no change (nopick). 
- pray.c: can_pray p_type 1 if Luck < 0 (too naughty); prayer too soon: change_luck(-3) (p_type 0, plus rnz(250) timeout); cross-aligned altar -3 (water prayer) etc.; dosacrifice luck increase value * 10 / 48 (value up to the monster's difficulty + 1), capped at the value; mismatched conversions as in chapter 06.
- trap.c sokoban_guilt: if Sokoban: sokocheat++ and change_luck(-1). Callers: hack.c (moverock: could_move_onto_boulder squeeze after a failed push, "You squeeze yourself against the boulder" and the m-prefix step onto a boulder; allowed only with Passes_walls, a giant, a tiny form, or inventory weight 850 or more under the carrying limit (WT_SQUEEZABLE_INV, weight.h) and not riding), read.c scroll of earth, zap.c poly boulder (1711) and fracture_rock (5556, wand of striking or force bolt; by_you), steed.c dismount onto a boulder.
- insight.c: the Luck lines ("lucky", "very lucky" at 5 or more, "extremely lucky" at 10 or more, "extra luck", "Bad luck / Good luck does not time out for you") are in attributes_enlightenment, shown only with MAGICENLIGHTENMENT (wand or potion of enlightenment, final disclosure, wizard or explore mode); ^X in normal play shows only the BASIC set, but its status part lists "a full moon in effect" and the Friday the 13th line.
- uhitm.c find_roll_to_hit: to-hit adds sgn(Luck) * ((|Luck| + 2) / 3) (so +5 at Luck 13). rnd.c rnl: for x <= 15 adjusts by Luck/3 rounded away from 0 (applies to search, untrap and similar).
- sp_lev.c / minend-*.lua: Mines' End luckstone buc "not-cursed": uncurse() only; mkobj.c GEM_CLASS gives luckstones no blessorcurse, so it arrives uncursed.
2026-12-27 first version; written for readers.
-->

Luck helps you hit monsters and find secret doors. Let it fall below zero and even a timely prayer will fail.

Nine in ten ascenders end with a blessed luck item in the pack, usually the luckstone, against two in three [near-ascenders](#how-to-read-the-numbers), heroes who got deep and died. At the end 80% of ascenders have Luck 10 or more, against 51% of near-ascenders. Two in three ascenders kept every Sokoban rule, against just over half of near-ascenders.

{{figure:luck}}

### The luckstone {#the-luckstone}

**[Bless the luckstone](#holy-water) from Mines’ End.** Without a stone, Luck usually drifts one point toward normal every 600 turns. An uncursed stone preserves bad Luck as faithfully as good. Bless it and the penalties wear off while the gains stay. A cursed stone does the reverse.

The stone works only in the main pack, not in a bag. A luckstone that is not cursed also adds 3 to your Luck, and each three points of Luck add a point to hit.

<!-- 2026-12-29 data/luckevents-summary.md (tools/luckevents_scan.py; 463 strong games, 279 ordinary, lower bounds): unicorn gems dothrow.c 2331-2364 (identified +5 co-aligned, named +2, unknown +1, glass none; 37 strong games threw an identified gem gratefully = 30% of the 125 strong games that met a co-aligned unicorn; ordinary 1 of 24), pet kill -1 (mon.c 3665), prayer too soon -3 (pray.c 2320), Friday the 13th -1 (allmain.c 67; 0.5% of games), full moon +1 (allmain.c 60; 12.0% of games by the start clock, 8 in 1 is 12.5%), fedora do_wear.c 439, throne sit.c 106 (Luck + rn2(5) < 0 raises Luck by 1 instead of a wish: never at Luck 0 or better, always at -5 or worse) and 141 (curse costs Luck only if Luck > 0): throne sitting 14.3% strong games, 2.2% ordinary. Not listed: mirror (already), elf iron (#if 0), new moon (no Luck effect). Monk meat: alignment -1 only (eat.c violated_vegetarian), not Luck. -->

### What changes Luck {#what-changes-luck}

A unicorn’s color tells you its alignment. White is lawful, gray neutral and black chaotic. *Co-aligned* means it matches yours.

Up:

- Sacrificing at a co-aligned altar. This is important for ascenders: see [Altars](#altars).
- Throw an identified gem to a unicorn of your alignment for +5 Luck. A gem you’ve only named gives +2, an unknown gem +1 and glass nothing. Given the chance, strong players threw an identified gem in 37 of 125 games, ordinary players in just 1 of 24.
- A full moon when the game starts: +1. About 1 game in 8.
- Archeologists: wearing a fedora, +1 while it is on.

Down:

- Killing a unicorn of your own alignment: -5.
- Killing your pet: -1.
- Praying too soon: -3.
- Friday the 13th: -1 for the whole game, and prayer fails until you raise it. About 1 game in 200.
- Killing a peaceful: -1 half of the time. Killing a peaceful human as a lawful or neutral hero is murder: -2 more, and you lose telepathy ("You murderer!").
- Breaking a mirror: -2.
- Eating your own race, unless you are an orc or a Caveman: -2 to -5.
- Breaking a Sokoban rule: -1 each time. That means squeezing past or stepping onto a boulder, breaking one with force bolt or striking, polymorphing it, reading a scroll of earth, or dismounting onto one.

Sitting on a throne is a gamble. It can grant a wish or a genocide, but a curse costs 1 or 2 Luck when your Luck is positive, and at Luck -5 or worse it never grants a wish. Strong players sit on a throne in about 14% of their games, ordinary players in 2%.

### Knowing your Luck {#knowing-your-luck}

A potion or wand of enlightenment gives you the same clues as the end-of-game report. Look for “lucky,” “very lucky” (5 or more), “extremely lucky” (10 or more) or “unlucky” (below zero).

When an offering raises Luck, you “glimpse a four-leaf clover at your feet.” If you’re blind, you “think something brushed your foot.” Even a rise from −1 to zero counts.

<!-- 2026-12-31 Reader pass, NetHack 5.0: include/monsters.h unicorn alignments, dothrow.c gem gifts. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: timeout.c luck drift, data/luckevents-summary.md identified gem 37/125 strong vs 1/24 ordinary. -->
