## Medusa {#medusa}

<!-- audit
2026-12-26 data: data/late1-summary.md and data/late1-summary.json (kill-Medusa timing from 954 dumplog livelogs; crossing method, events, danger and arrival kit from ttyrec recordings: 26 and 45 arrivals, 23 and 44 games on the level with 30+ messages), data/late1-spot.md (12 random hits per detector), data/late2-timeline.json (order of Medusa, Quest and Gehennom). Intervals on arrival kit are 90% account-resampled intervals of the median; shares of crossing methods and danger use 90% Wilson intervals over games (tools/brief_fig_17.py).
2026-12-26 caveats: recordings are partial, so every event count is a lower bound. The late1 detectors (levitation ring on, blindfold worn, gaze reflected, dig down) were spot-checked by reading 12 hits each (data/late1-spot.md: several "med_dig_pit_hole" and "med_float_up" hits are on other levels and the Medusa filter is by dungeon level at the time of the message) but their precision was NOT measured and nothing was replayed on screen frames. Crossing method is read from inventory lines and messages, so a game with levitation boots and a ring would show as levitation; "no crossing seen" means no sign in the recorded stretch, not that no method was used. Methods are given as exclusive categories in the figure (levitation, flying, both, dug down, none). "First arrival seen" is the first Medusa arrival in a recording: the ascender median turn is 49,900 against a kill turn of 31,800 in the livelog, so most ascender rows are the return trip with the Amulet; the near-ascender median is 32,300 against 29,300. Deaths on the level: 9 recorded near-ascender deaths (late1 medusa_deaths) against 3 in the whole-cohort death table (late1 near_death_stage, "at Medusa"), because the second table needs the level to resolve from the dumplog; I quote the first as "at least 9 in the recordings".
2026-12-26 C source (nethack-c/upstream, re-read for this chapter):
- dat/medusa-1..4.lua: all four layouts place Medusa with asleep=1 on the down stairs (layout 1 at 36,10; 2 at 68,10; 3 and 4 on the random "medloc" that is also the down stair). All four are noteleport; none is hardfloor. Layout 2 places six electric eels at (10-11, 13-15), by the arrival island (arrival region 2-5, 3-16). dat/dungeon.lua: medusa base -5 range 4, castle base -1, so 0 to 3 filler levels lie between them.
- mhitu.c gazemu AD_STON: the gaze works only if she can see you (she is not blind), you can see her (canseemon) and are not Unaware. If you are Blind, canseemon fails and the gaze does nothing. If you have Reflecting and she is in your line of sight, the gaze is reflected (ureflects) whether or not she can see you; she is turned to stone only if she can see you (m_canseeu) and does not reflect herself (mon_reflects); if she cannot see you, "doesn't seem to notice that her gaze was reflected" and she lives. A hallucinating hero is protected 3 times in 4.
- mhitm AD_WRAP (uhitm.c mhitm_ad_wrap, mhitu case): a wrapping monster grabs with 1 in 10 per hit (u_slip_free can stop it); once stuck, the next hit drowns you if the monster stands in water and you are not Swimming, Amphibious or Breathless; no check for Levitation or Flying. Killer text "drowned in a pool of water by a giant eel" on Medusa's level, "in a moat" at the Castle.
- do.c dodown: if you have any Levitation (even from boots, ring or an artifact) you cannot use '>' ("You are floating high above the stairs"); Flying is a different property and does not block it. doup has no levitation check.
- dig.c dig_check and dungeon.c Can_dig_down: Medusa's level has no hardfloor flag, so you can dig down anywhere except on the stairs; you arrive on the level below at a random place.
- mondata.h flesh_petrifies: includes Medusa; her corpse is as bad as a cockatrice's.
LEFT OUT as unverified: whether the near-ascenders who dug down later came back for the stairs; which crossing method is safest; why ascenders show a blindfold more often than reflection (the detector sees the message "you can't see any more", not why).
2026-12-26 recheck (second pass): Perseus statue read from dat/medusa-1..4.lua: shield of reflection (cursed, +0) 75% in layouts 1, 3 and 4 and 25% in layout 2; levitation boots 25% in 1, 3, 4 and 75% in 2; blessed +2 scimitar 50% and a sack 50% in all four; the statue sits on Medusa's square (36,10 and 68,10 in layouts 1 and 2; "medloc" in 3 and 4). Water monsters: giant eels in layouts 1 (3), 3 (2) and 4 (2); layout 2 has NO giant eels (the reviewer's "all four" is wrong), but six electric eels, a titan and jellyfish; jellyfish in all four; a kraken at 7,7 in layout 4. mhitu.c u_slip_free: a greased cloak (or body armor or shirt when there is no cloak) or an oilskin cloak makes a wrap slip off, grease wears off 1 time in 2, a cursed one fails 1 time in 3; mhitu.c 1748: the gaze also needs the hero not Stone_resistant. Digging down skips her; any climb up from the level below arrives on her island, so the reviewer's point is adopted. Review fixes: the lead and opening no longer say deaths on her level separate the groups (3 of 570 near-ascenders in the whole-cohort table; 9 of 44 observed games is a partial recording, which over-represents the end of a game); the arrival-kit paragraph and figure panel were cut (ascender rows are the return trip with the Amulet, turn 49,900). The late1 detectors have no screen-replay precision (12 hits each read, no precision measured).
2026-12-26 rewritten for readers: cut sample sizes, group ratios, recording caveats and death tables from the visible text; kept in the audit above.
-->

{{figure:medusa-crossing}}

*Ascenders cross mostly by levitation and a blindfold; weaker players more often dig down or go without a plan.*

Put on a blindfold before you reach her island and cross by levitation or flying. Almost everyone who gets this far kills Medusa, at about turn 30,000, and few die on her level. What matters is how you cross.

### What the game does to you

Medusa is generated asleep on the down stairs, in all four versions of the level, and a statue of Perseus stands there too. The level does not allow teleporting. You arrive on the up-stairs island and she is across the water. She is level 20 with a weapon, claws, a poisonous bite and the gaze.

Her gaze turns you to stone if she can see you, you can see her, you are not asleep and you do not resist stoning. A blindfold or being blind stops it, because you cannot see her; so does stone resistance. Reflection turns the gaze back on her and kills her, but only if she can see you: if you are invisible and she cannot see invisible, the gaze bounces harmlessly and she lives. Eating her corpse turns you to stone.

Levitation gets you over the water but keeps you off the stairs: with a ring, boots or anything else that makes you float, you cannot go down. Take it off first, or cross by flying, which does not have that restriction.

Every version has jellyfish in the water. Three have giant eels, and one of those a kraken as well; the fourth has six electric eels beside the arrival island and a titan. An eel grabs on one hit in ten, and the next hit drowns you if you are not swimming, breathing under water or breathless. Levitation does not help once you are held. A greased cloak, or an oilskin cloak, makes the eel slip off (the grease wears off one time in two).

Perseus's statue holds a shield of reflection (3 times in 4 in three versions, 1 in 4 in the other), levitation boots (the reverse), a blessed +2 scimitar half the time and a sack half the time. The statue stands on Medusa's square, so you reach it by killing her first; break it with force bolt or a pick-axe. The shield is cursed and +0.

Digging down on the up-stairs island is possible: the floor is not hard. You skip Medusa and drop to the level below at a random spot, but any climb back up comes out on her island with the water between you and the up stairs. Weaker players do this about twice as often as ascenders.

### What to do

Cross by levitation and put on a blindfold before you land on her island, unless you have reflection. Flying is better than levitation, because it does not stop you using the stairs. If you levitate, take the item off before you go down.

If you have reflection let her gaze kill her; otherwise fight her blindfolded, with telepathy or by feel, and away from the water's edge, where eels cannot reach you. A greased cloak is the cheap answer to the eels.

Digging down skips her, but the climb back arrives on her island. Keep a crossing item (levitation, water walking or flying) for the return.
