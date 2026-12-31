## The invocation and the planes {#invocation-and-planes}

<!-- audit
2026-12-26 data: data/late2-summary.json (stage entry quartiles for Candelabrum, Book, invocation, planes, Astral and ascension; stage counts among Gehennom entrants; near-ascender deaths by stage and by killer; arrival kit at invocation, entering the planes and the Astral Plane: 62 and 13, 121 and 19, 155 and 17 recordings), data/late2-timeline.json (gaps between events computed in this pass, from the first occurrence of each event kind in each game), data/events-progression.md. Shares of entrants are 90% Wilson over games (tools/brief_fig_20.py).
2026-12-26 caveats: the late2 detectors were not measured for precision, and the Rider-kill and Astral-killer messages were not spot-checked, so I quote the Astral death table as recorded killer text ("at least 42 by the Riders") and not as cause. The 24 "other or unlisted" Astral deaths are the remainder of 77 after the listed ones, not a separate class. Ascender times are for games that reached each stage; the near-ascenders who reached a stage are a self-selected few (129 invocations out of 377 entrants).
2026-12-26 C source (nethack-c/upstream/src), re-read for this chapter:
- spell.c deadbook: reading the Book at the vibrating square (invocation_pos, not on stairs): a cursed Book gives "runes appear scrambled"; without both the Bell and the Candelabrum in the pack "A chill runs down your spine" (and "faint chime" if no Bell, "Vlad's doppelganger is amused" if no Candelabrum); the Candelabrum must hold 7 candles and be lit, the Bell must have been rung within 4 turns (moves minus age below 5); any of them cursed gives "The invocation fails"; if one is not primed, "something is amiss" and "You raised the dead" (1 in 3 a master lich, else a nalfeshnee, hostile). On success mkinvokearea, udemigod is set, and the next intervene is within d(2,6) turns.
- apply.c use_bell: the Bell of Opening starts with 3 charges (mkobj.c); at the vibrating square a charged, uncursed Bell issues "an unsettling shrill sound" and stamps its age; a cursed one raises undead. apply.c candelabrum lighting: away from the vibrating square (or on stairs) "rapidly consumed" and age = (age+1)/2.
- pray.c (re-read in the second pass, offer_too_soon 1480, offer_real_amulet 1529, dosacrifice 1860): offering the Amulet on any altar that is not a high altar (Astral temples or Moloch's Sanctum altar) does nothing but "you feel ashamed" (or "an urge to return to the surface" at your own alignment's altar); on an unaligned altar in Gehennom Moloch is angered. On a high altar of another alignment you "escape" (game over, not ascension: "celestial disgrace" is the ending); on Moloch's Sanctum altar "mercilessly snuffs out your life"; only your own alignment's Astral high altar ascends.
- dungeon.c: the Sanctum's high priest carries the Amulet; endgame entry needs the Amulet (u.uhave.amulet) in goto_level; from the Dungeons' first level the up stairs lead to the Plane of Earth.
- uhitm.c mhitm_ad_deth and mcastu.c touch_of_death (re-read in the second pass; the old line said instant death and was wrong): rn2(20): 0-4 nothing, 5-16 and 17-19 with magic resistance a drain of life force (permanent loss of maximum hit points), 17-19 without magic resistance the touch of death: damage 50+8d6 (58 to 98) and a drain of half of that (29 to 49) from the maximum, fatal only if the drain reaches the maximum (a maximum of 49 or less) or the damage kills; Death has two touches a turn.
LEFT OUT as unverified: which method killed the Riders (the 362 ascender games with a Rider kill have no detector for method); why 24 Astral deaths have no listed killer; the exact order of the planes' monsters; whether "quit" deaths in the planes were deliberate.
2026-12-26 recheck (second pass): apply.c use_bell 1205 to 1310: a charged Bell of Opening spends one charge on every ring (consume_obj_charge), at the vibrating square a Bell with no charge "makes no sound", a charged uncursed one "issues an unsettling shrill sound" and stamps its age; a Bell with 3 charges therefore pays for three rings in the whole game, so do not ring it earlier. do.c 1541: in Gehennom, climbing stairs with the Amulet has a chance, 1 in 4 at first and falling each time it fires, of a mysterious force that keeps you on the level or sends you down (not in the bottom three levels). teleport.c 1185: level teleport with the Amulet fails ("very disoriented"); teleport.c 865: ordinary teleport with the Amulet fails 1 time in 3. Endgame levels (dat/earth, air, fire, water, astral.lua): all noteleport and hardfloor; Earth landing in the lower-right cavern, mostly diggable rock, portal random; Air no gravity, stormy, landing lower left; Fire lava lakes and fire traps, hot; Water: you land in an air bubble in the left third and the portal is in a bubble in the right third; Astral: three temples with high altars of shuffled alignments, hostile Angels, the three Riders placed at random places, aligned clerics. Rider touches: Death AD_DETH, Pestilence AD_PEST, Famine AD_FAMN, two touches each (monsters.h). Review fixes: the lead and advice no longer say "every near-ascender who reached Astral died there" (that is the definition of a near-ascender); the figure is the union funnel (511 invocation, 489 Amulet, 476 planes, 460 Astral, 383 ascended; one ascender log lacks the Gehennom entry line, hence one more than the entrant tables); the kit paragraph and the "ascenders killed a Rider in 362 games" line were cut. The late2 detectors have no screen-replay precision.
TODO-data: which escape items still work while carrying the Amulet beyond the two teleport rules above; not read.
2026-12-26 rewritten for readers: cut funnel counts, stage medians, near-ascender stage deaths and Astral table counts; Amulet median 53,200 and about 355 turns after invocation, Astral about 2,100 turns after the Amulet (invocation absolute median dropped as inconsistent).
2026-12-26 v2 rerun: no visible change. Funnel counts, Amulet and Astral timings and Astral killer text are dumplog based (identical), so the figure is unchanged. Wizard messages (revive taunt, curse glow, nervous) ratios 1.5 / 1.4 / 1.5 -> 1.4 / 1.2 / 1.5; arrival kit at invocation and Astral within 8% (near HP at the invocation 229 -> 241).
-->

{{figure:invocation-and-planes}}

*Most games that reached the Astral Plane ascended; of those that did not, the killer is most often one of the Riders.*

At the bottom of Gehennom you’ll run out of stairs. You have to make the last flight yourself. Save a charge in the Bell of Opening.

### Find the vibrating square {#what-the-game-does-to-you-1}

Walk the passages, covering the squares you missed on the first trip. When the game stops you with “You feel a strange vibration under your feet,” mark that square. Flying or levitating, you’ll feel it “beneath you.”

Stand on that square with the Bell, the Candelabrum and the Book of the Dead out of their bags. Check that none is cursed.

1. Apply the Candelabrum with `a` to light all seven candles. Lighting it elsewhere halves its remaining burn time.
2. Apply the Bell of Opening with `a` to ring it. An empty Bell needs charging.
3. Read the Book with `r` within four turns of ringing.

“A chill runs down your spine” means you’re missing something. If “something is amiss,” check the light and the Bell before trying again. Be ready to fight the dead.

A cursed Book gives only scrambled runes. It is cursed about 3% of the time, so check before you carry it down.

The invocation opens a way down to Moloch’s temple in the Sanctum. Expect the Wizard to interfere within 12 turns. Look for a rectangular room with no visible entrance. Search its walls for a secret door. Inside, kill the high priest and take the Amulet of Yendor. The first time you pick it up, you get a wish.

**Cast before you pick it up.** Once you carry the Amulet, even a 10 Pw spell can fail for lack of power when you have 20. The Amulet drains 1 to 20 Pw first. If that leaves you short, you lose the turn too. Budget 30 Pw to cover both costs.

<!-- Mechanic check, 2026-12-27. NetHack 5.0.1, 08eef34d84.
spell.c spelleffects_check (1298–1321) checks possession. If you have at least the normal cost, it immediately subtracts rnd(2 * energy), floors Pw at zero and spends the turn even if the second check fails. Having triple the cost covers energy only.
Cross-check: Companion 3b089ac, lines 9894 and 9997. -->

Climb back to the first level of the Dungeons of Doom. The Amulet blocks level teleport and sometimes defeats ordinary teleport. In Gehennom a mysterious force may put you back on the same level or lower. Keep climbing. Take the upstairs on level one with the Amulet to reach Earth.

### Finding the portals

Each elemental plane has a magic portal to the next. A portal counts as a trap. A **cursed scroll of gold detection** reveals traps disguised as gold. An uncursed one read while confused detects traps too. Drink uncursed booze to get confused, read the scroll, then [apply your horn](#cures) to clear your head. Bring several scrolls and note the locations before dismissing the map. You can’t teleport on these planes.

Out of scrolls? **Wield or wear the Amulet.** “Warm” puts the portal within 12 squares in a straight line, “very warm” within eight and “hot” within three. Silence tells you little. The game checks only one turn in 15 on average.

<!-- Mechanic check, 2026-12-27. NetHack 5.0.1, 08eef34d84.
allmain.c calls amulet each turn with the Amulet. wizard.c amulet checks the neck or primary weapon slot and !rn2(15). include/hack.h distu gives squared distance, tested against 9, 64 and 144.
Cross-check: Companion 3b089ac, lines 9946–9958. -->

- **Earth.** Dig through the rock from the lower right. You can’t dig down.
- **Air.** Fly or levitate. On foot, three attempts to move in four get you nowhere.
- **Fire.** Check fire resistance before crossing the lava fields.
- **Water.** You start in a bubble on the left. The portal moves with a bubble on the right. Watch for [eels](#wishes-and-genocide).

<!-- 2026-12-29 Riders' cures: mhitm_ad_pest/diseasemu (make_sick, no Sick_resistance); potion.c peffect_healing cures sickness only if blessed, extra healing and full healing if not cursed; use_unicorn_horn; mhitm_ad_famn morehungry(rn1(40,40)) = 40 to 79 unless fainted; eat.c oc_delay K-ration 1, lembas 2. Prayer and holy water also cure sickness. Stack sizes at the end of the game, 408 ascender dumplogs: K-rations carried by 96, median 3 (quartiles 2 to 4, max 11), 80% carry two or more; lembas carried by 105, median 1 (quartiles 1 to 2), 32% two or more; scan run 2026-12-29 over data/dumplogs on the analysis machine (inventory lines). -->

### Expect about 2,100 turns to Astral, then about 120 more {#what-the-numbers-say-2}

The trip from the Amulet to Astral takes about 2,100 turns. After that the median winner needs just 120 more.

On Astral the three Riders stand between you and the altars. A [wand of death](#wand-of-death) can kill Famine or Pestilence, but it heals Death. Keep moving after a kill. The Riders come back to life.

Death can drain maximum HP even through magic resistance. Each hit from Pestilence gives you a deadly illness. Apply a non-cursed unicorn horn, or quaff a non-cursed potion of extra healing or full healing. Each hit from Famine costs 40 to 79 nutrition. Keep a stack of K-rations (one turn each to eat) or lembas wafers (two turns) where you can grab them.

### Find your altar and offer the Amulet {#one-last-look}

On Astral, Brudee the Tourist survived a blow from Famine that should have killed her. Eight turns later she killed Famine.

Brudee still had to find the right altar.

> There is a high altar to The Lady (neutral) here.

The Lady was her goddess. Brudee offered the Amulet and ascended.

Your altar may not be where you expect. The three alignments change places each game. Step next to a high altar and look with `;`. If you see only “aligned high altar,” you still do not know whose it is.

{{scene:astral-altars}}

**Offer the Amulet only on your own god’s high altar.** Another god’s altar on Astral ends the game as an escape, not an ascension. Offering it to Moloch in the Sanctum can kill you.

One in six heroes who reached Astral still missed ascension. Take one last look. When you’re sure, stand on your altar, type `#offer` and choose the Amulet of Yendor.

> An invisible choir sings, and you are bathed in radiance...

<!-- 2026-12-27 revision: Safety and sequence review against NetHack 5.0. See data/field-notes.md for source checks. -->

<!-- 2026-12-27 revision: Updated equipment counts use handedness. Camp episodes, spell sightings and mechanics in data/field-notes.md. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: dat/sanctum.lua secret temple door, potion.c peffect_booze, read.c gold detection, mkobj.c rider_revival_time, zap.c ZT_DEATH. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: hack.c air movement. -->
