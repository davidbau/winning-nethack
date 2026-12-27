## Luck {#luck}

<!-- audit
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

Ascenders end with a blessed luckstone in the pack: 90% of them, against 67% of near-ascenders. Their Luck is high at the end (80% at 10 or more, against 51%), and one in three broke Sokoban's rules, against nearly half.

{{figure:luck}}

Valkyries, Samurai and Archeologists get the same effect from their quest artifacts (the Orb of Fate, the Tsurugi of Muramasa, the Heart of Ahriman); they are counted above.

### The luckstone {#the-luckstone}

The luckstone at the bottom of the Mines comes uncursed, never blessed. Ascenders take it around turn 13,800, and 88% of them get it. Then they bless it with [holy water](#holy-water). The state of the stone decides what it does:

- Blessed: good Luck never wears off, bad Luck still does.
- Uncursed: neither wears off.
- Cursed: bad Luck never wears off, good Luck does.

Without a stone, Luck moves one point toward zero every 600 turns (every 300 with the Amulet of Yendor or an angry god). An uncursed stone is the trap: any penalty you take stays with you for good. Of the ascenders, 9% end with an uncursed stone, against 22% of near-ascenders.

The stone works only in the main pack. In a bag it does nothing, and two stones are no better than one, because a cursed stone cancels a blessed one. A carried stone that is not cursed also adds 3 to your Luck, for a ceiling of 13. Luck helps in fights too: one point of to-hit for every three points of Luck, up to 5.

### What changes Luck {#what-changes-luck}

Luck is an integer from -10 to 10 before the stone's 3. Prayer needs it to be 0 or more (see [Prayer and Elbereth](#prayer-and-elbereth)); a prayer made too soon costs 3 more.

Up:

- Sacrificing at a co-aligned altar, by up to the value of the kill ([Altars](#altars)).
- Throwing an identified valuable gem to a co-aligned unicorn: +5 each. A gem you have not identified gives +1; glass gives nothing. To a cross-aligned unicorn the gift is a coin toss. Ascenders seldom do it.
- A full moon, +1 at the start of the game, and Luck settles toward +1 rather than 0 until the stone holds it.

Down:

- Killing a unicorn of your own alignment: -5.
- Killing a peaceful: -1, about half the time. A peaceful human, if you are lawful or neutral: -2 and you lose telepathy ("You murderer!"). Killing your own pet: -1 and a large alignment loss.
- Breaking a mirror, by any means: -2.
- Eating your own race, unless you are an orc or a Caveman: -2 to -5 ("You cannibal!").
- Friday the 13th: -1 at the start. A new moon changes no Luck but a cockatrice's hiss always starts stoning, so keep a lizard corpse to eat.

### Sokoban costs Luck {#sokoban-costs-luck}

Every breach of the rules in Sokoban costs 1 Luck, and they add up. Squeezing past a boulder you could not push (possible only with almost nothing in your pack, or in some polymorph forms) counts, and so does stepping onto one. Breaking a boulder with force bolt or a wand of striking, polymorphing it, or reading a scroll of earth there counts too. About two in three ascenders who entered kept every rule; just over half of the near-ascenders did. With no stone or a blessed one the points wear off in 600 turns each, so a few errors cost little. With an uncursed stone in the pack they never do.

### Knowing your Luck {#knowing-your-luck}

Nothing in the ordinary game shows it. The `^X` screen lists only the moon. A potion or wand of enlightenment says "lucky", "very lucky" (5 or more) or "extremely lucky" (10 or more), "unlucky" if it is negative, and whether the stone is holding your Luck; the end-of-game disclosure says the same. The start-of-game messages tell you the moon and the day: "You are lucky! Full moon tonight" and "Watch out! Bad things can happen on Friday the 13th."

Do not test with a prayer. Bless the stone, avoid the penalties above, and sacrifice if you think you are in the red.
