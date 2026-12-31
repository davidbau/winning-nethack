## Gehennom {#gehennom}

<!-- audit
2026-12-26 data: data/late2-summary.json (stage entry quartiles, milestone shares among Gehennom entrants: 382 ascenders and 377 near-ascenders; near-ascender deaths by level for the 299 with a known level; top causes before the invocation; down methods; rate ratios; arrival kit at three points), data/late2-timeline.json (gaps between events computed in this pass: Valley to Vlad, Valley to invocation, Medusa to Valley), data/events-progression.md, data/tricks-summary.md. Shares of entrants are 90% Wilson over games (tools/brief_fig_19.py); kit intervals are quartiles from late2 (not account-resampled).
2026-12-26 caveats: late2 finds events by screen-message and livelog detectors whose precision was NOT measured, and the "prince fight" counters (Yeenoghu, Asmodeus per 1,000 turns) count a detector's messages that I did not read or spot-check, so I quote them as "recorded fights" and do not say how a fight was resolved. Kit at the Valley is from 14 ascender and 13 near-ascender recordings: very small. "Killed" means the livelog line "killed Juiblex" and so on, which the near-ascender could have earned without the hero doing the killing (a pet or a rival demon); I did not check that. Counts of deaths are lower bounds (the 299 with a known level out of the near-ascenders who died in Gehennom or later).
2026-12-26 C source (nethack-c/upstream/src, dat/), re-read for this chapter:
- pray.c can_pray and dopray: prayer_done in Gehennom prints "Since you are in Gehennom, <god> can't help you." and then angrygods unless u.ualign.record > 0 and rnl(u.ualign.record) is 0 (re-read in the second pass: pray.c line 2307, after the message the god is angered unless the alignment record is above 0 and rnl(record) is 0, so prayer in Gehennom almost always angers him; the earlier prose understated this). Offering a corpse to convert needs ugod_is_angry (lines 1637-1647).
- trap.c trapeffect_fire_trap: without fire resistance the damage includes losing max HP (rn2(num+1) where num = d(2,4)); with resistance num = rn2(2) and no max HP loss.
- dat/dungeon.lua: Gehennom base 20 range 5; valley base 1; juiblex base 4 range 4; baalz base 6 range 4; asmodeus base 2 range 6; wizard1 base 11 range 6 (wizard2, wizard3 follow at +1, +2 inside the tower); orcus base 10 range 6; fakewiz base -6 range 4. Branch from the Dungeons of Doom to Vlad's Tower is in Gehennom with base 9 range 5, going up.
- hardfloor in the .lua: valley, sanctum, wizard1-3, tower1-3. Not hardfloor: asmodeus, orcus, juiblex, baalz and the fake wizard levels. Valley is noteleport. teleport.c: teleporting on any Gehennom level fails while a demon lord or prince is on the level (the Sanctum cannot be reached by level teleport before the invocation; not repeated in prose).
- minion.c: bribery for demon princes whose monster entry is MS_BRIBE: Geryon, Dispater, Baalzebub and Asmodeus. demon_talk: demand = cash * (rnd(80) + 20 if at home) / (100 * (1 + same alignment sign)); if you hold Excalibur or Demonbane the prince is hostile; a paid prince vanishes ("vanishes"). Created peaceful and invisible.
- wizard.c: nasty and intervene; allmain.c: after udemigod is set, intervene fires every rn1(200,50) turns (50 to 249), kinds: 2 in 6 "you feel vaguely nervous", 1 in 6 curse items, then aggravate, summon nasties, resurrect the Wizard. allmain.c maybe_generate_rnd_mon: 1 in 25 per turn after udemigod, 1 in 50 below the Castle, 1 in 70 above.
- minion.c msummon: an ordinary demon summons a lord 1 in 20, another ordinary demon 1 in 6; a lord summons a prince 1 in 50 or a lord 1 in 20; a prince or the Wizard a prince 1 in 20 or a lord 1 in 4.
- mkobj.c: Book of the Dead is placed on wizard1 as a floor object with blessorcurse(17): about 3% cursed. (Earlier notes in this book call it always cursed: that is wrong in the source I read.)
2026-12-26 computed from data/late2-timeline.json: Vlad destroyed before the Wizard killed in 375 of 378 ascender and 136 of 139 near-ascender games with both; medians from Valley entry: Vlad 8,068 (ascenders) and 8,638 (near), Wizard 14,232 and 13,056, invocation 14,402 and 13,165.
LEFT OUT as unverified: whether level teleport is faster in turns than stairs after correcting for what the player wanted (the late2 3.6x arrival ratio is a rate of "arrived by teleport" lines, not a speed); why 66% of near-ascenders who entered died before the invocation (the death table gives place and killer, not cause); what "grave levels" with bones are (not read); that a hero in the Valley is safer with a resting spot: unverified.
2026-12-26 recheck (second pass): hardfloor and dig limits: Can_dig_down is false for hardfloor levels, the bottom level (Sanctum) and the invocation (vibrating square) level (dungeon.c 1649). minion.c demon_talk: demand = cash x (rnd(80) + 20 if the prince is at home) / (100 x (1 + 1 if your alignment sign matches his)); no gold means hostile at once; Excalibur or Demonbane in hand also makes him hostile; a paid prince vanishes. Wizard's tower: wizard1.lua holds the Wizard and the Book at (16,5); wizard3.lua has a magic portal back to "fakewiz1" at (25,11) and fakewiz1.lua has the portal to the tower at (4,4), so the tower is entered by a portal on a fake Wizard level; walls are non-diggable and non-passwall. Review fixes: the lead and the first figure panel now use everyone who entered Gehennom (759: 382 ascenders and 377 near-ascenders), because ascender rows on Vlad, the Wizard and the invocation are 100% by definition; the kit panel and paragraph (14 and 13 recordings) were cut; the prince-fight rates and the conflict ratio were cut (conflict_on matched ratio is 1.06 with interval 0.74 to 1.62, against a crude 2x; the prince-fight detectors have no measured precision and count fights the hero chose); "go for Vlad first" no longer presented as an insight (near-ascenders did the same order, 136 of 139); the quit line is now neutral (22 games ended by quitting, the data cannot say why). The late2 detectors have no screen-replay precision.
2026-12-26 rewritten for readers: cut entrant counts, rate ratios, kill shares, prayer counts, quartiles and per-level death counts; led with no prayer in Gehennom.
2026-12-26 v2 rerun: no visible change. Counts 759 / 511 / 489 / 476 / 382 / 377, deaths by level, killer lists, the Valley, Vlad and Wizard timings and the demon-kill shares are dumplog based (identical). Lava burns: ascender / near rate ratio 0.08 (0.02-0.38) -> 0.16 (0.05-0.46), tty 0.12 (0.03-0.47), events 3 vs 18 -> 5 vs 14: 'far less often' still stands. Fire-trap ratio 1.42 -> 1.34, lava freezes 1.37 -> 1.58 (not quoted). protection_reward ratio 1.93 -> 6.14 (2.15-17.9), elbereth_read 2.3 -> 0.14 (tty 0 events: curses re-emission, do not use), moloch_donation 2.41 -> 0.73 (0.24-9.5): none are in the visible text. Arrival kit at the Valley, invocation and Astral within 8% (ascender HP entering Gehennom 156 -> 144).
-->

{{figure:gehennom-sinks}}

*Of the games that entered Gehennom, about two in three performed the invocation; the rest all died on the way down, on many different levels.*

**Do not pray in Gehennom.** Your god can’t help you here and may punish you for asking. Elbereth has lost its power too.

### Expect about 14,000 turns from the Valley to the invocation {#what-gehennom-does-to-you}

The Valley of the Dead is the first level of Gehennom. At the bottom you’ll need the Bell, the Candelabrum and the Book of the Dead for the *invocation*, the ritual that opens the way to the Amulet. Winners typically reach the Valley around turn 37,000 and perform the ritual about 14,000 turns later.

A fire trap can take points off your maximum HP. Fire resistance protects your maximum and cuts the blast to at most one point.

Demons summon help. While a demon lord or prince is on the level you can’t count on teleportation. In the Valley you can’t teleport at all. [Set aside a bribe](#bribing-a-demon-prince) before you meet Asmodeus.

You can dig down on every Gehennom level except the Valley, the Wizard's and Vlad's tower levels, the level with the vibrating square, and the Sanctum. Bring a pick-axe or a wand of digging for the mazes, and a way over lava.

Keep some gold **outside your bag** for Geryon, Dispater, Baalzebub and Asmodeus. A prince asks for 1% to 80% of your loose gold, or 21% to 100% at home. If you share his alignment, halve the demand. Pay and he vanishes. If the demand rounds down to zero, he attacks. Put away Excalibur or Demonbane before you meet him. If you’re deaf, he’ll demand more than you have.

**Visit Vlad before you kill the Wizard.** Look for stairs leading up to Vlad’s tower on the ninth through thirteenth levels of Gehennom, counting the Valley as the first. Get the Candelabrum and search the chests for candles. You need seven. Apply the candles with `a` to attach them. Save the flame for the [vibrating square](#what-the-game-does-to-you-1).

Near the bottom of Gehennom, look for a tiny tower surrounded by a moat. There are two, on different levels, and they look alike. One has a portal on its center square that takes you to the foot of the Wizard’s Tower. If you step there and nothing happens, try the other one.

Climb to the top for the Book of the Dead. I’d find the [vibrating square](#what-the-game-does-to-you-1) first, so you can go straight there with the Book.

Once you kill the Wizard, random monsters appear twice as often. He can curse your gear, summon monsters, wake them up or come back himself. After the first interruption, expect another every 50 to 249 turns. The invocation starts the harassment even if you’ve spared him.

### Kill Vlad first, then the Wizard {#what-the-numbers-say-1}

99% of winners killed Vlad first. Counting from your arrival in the Valley, the median ascender needed about 8,100 turns to get to Vlad, 14,200 to the Wizard and 14,400 to the invocation.

The danger lasts all the way down. Before the invocation, heroes died to cockatrices and their corpses, lava, Yeenoghu, minotaurs, Demogorgon and Asmodeus.

Ascenders killed the named demons more often than near-ascenders did: Juiblex, Orcus, Baalzebub, Asmodeus and Yeenoghu. Stairs were the usual way down for both; ascenders used level teleport a little more.

<!-- 2026-12-27 revision: Safety and sequence review against NetHack 5.0. See data/field-notes.md for source checks. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: dat/fakewiz1.lua, fakewiz2.lua and dungeon.lua. Portal (4,4) is relative to the centered 9 by 9 map. -->
