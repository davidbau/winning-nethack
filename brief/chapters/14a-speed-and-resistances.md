## Speed and resistances {#speed-and-resistances}

<!-- audit
2026-12-27 numbers: data/kitmile-summary.json and .md (first-turn medians and quartiles: Kaplan-Meier over ascender games recorded from the start, conditional on ever having it; speed 4,872 / 14,490 / 35,309, reflection 14,965 / 21,461 / 34,074, free action 17,921 / 24,237 / 35,176, magic resistance 19,263 / 27,626 / 31,831; near-ascender medians 5,277, 20,927, 34,089, 17,772 from 198 from-start near games, events 77, 29, 15, 22; end-of-game shares from dumplog Final Attributes, 383 ascenders and 570 near-ascenders: very fast 98 and 59 percent, fast but not very fast 1 and 24 (data/kitskills-tables.md), magic resistance 98 and 75, reflection 83 and 78, free action 75 and 35). Figure: tools/brief_fig_kit.py (kit-properties.svg).
2026-12-27 caveats: timing rows pool evidence (a piece in the pack under its identified name, or the wear or effect message), so unidentified boots, rings and cloaks are not seen until identified, and the late rows rest on 15 to 30 events; the near-ascender free action median (34,089, 15 events) is later than the ascender one but its middle half is wide, so the text does not compare the two. Near-ascender medians come from games that end earlier, so they are early by construction. Whether a game had a property is read at the end of the game; a game that lost it (cancelled cloak, boots taken off) is counted as without it.
2026-12-27 first worn special item (data/kitskills-summary.md, from-start games, 45 ascender and 79 near games with a worn resistance or speed item): speed boots in 20 of 45 ascender games, 29 of 79 near games; then gray or silver dragon scale mail.
2026-12-27 C source (nethack-c/upstream, 5.0):
- allmain.c u_calc_moveamt: moveamt starts at 12; Very_fast adds 12 on 2 turns in 3 (rn2(3) != 0), Fast adds 12 on 1 turn in 3 (rn2(3) == 0): average 20 and 16 per turn against 12. youprop.h: Very_fast = (HFast & ~INTRINSIC) || EFast, so intrinsic speed alone is Fast; timed speed and worn speed are Very_fast.
- do_wear.c: speed boots set EFast ("You feel yourself speed up"); blue dragon scales and scale mail set EFast with "You speed up." (dragon_armor_handling; new in 5.0). Orange dragon scales and mail set Free_action (EFree_action via W_ARM), objects.h lists orange as SLEEP_RES; black adds drain resistance, red infravision, green sickness resistance, yellow stoning resistance, gold hallucination resistance.
- zap.c zapyourself WAN_SPEED_MONSTER: speed_up(rn1(25, 50)) = 50 to 74 turns of Very_fast, comment says it no longer gives the intrinsic. potion.c peffect_speed: speed_up(rn1(10, 100 + 60 * bcsign)) and a non-cursed potion of speed also sets HFast |= FROMOUTSIDE ("Your quickness feels very natural"). eat.c: a quantum mechanic corpse toggles intrinsic Fast. attrib.c: Fast at XL 7 for Barbarian, Caveman, Knight and Valkyrie, XL 10 Archeologist, from the start for Monk and Samurai.
- objects.h: gray dragon scale mail and scales ANTIMAGIC, silver REFLECTING; cloak of magic resistance ANTIMAGIC; amulet of reflection and shield of reflection REFLECTING; ring of free action. u_init.c: the Wizard starts with a cloak of magic resistance. artilist.h: Magicbane DFNS(AD_MAGM) (wielded), Eye of the Aethiopica DFNS(AD_MAGM) (worn, Wizard quest artifact); Dragonbane and the Longbow of Diana SPFX_REFLECT (wielded). dat/soko1-1.lua and soko1-2.lua: the prize is a bag of holding with percent(75) in one and percent(25) in the other, else an amulet of reflection.
- Magic resistance (Antimagic) checks: zap.c zapyourself WAN_DEATH ("You aren't affected"), WAN_STRIKING ("Boing!"), WAN_MAGIC_MISSILE; mcastu.c touch of death (killed only if !Antimagic and rn2(m_lev) > 12), destroy armor ("A field of force surrounds you"), weaken, confuse, stun, psi bolt, open wounds; trap.c polymorph trap ("You feel momentarily different"); teleport.c tele_trap (always "a wrenching sensation") and level_tele_trap (blocked unless triggered by sitting or forcing).
- Free action checks: potion.c paralysis and sleeping potions (drunk and vapors); uhitm.c gelatinous cube and similar paralysis touch, and the floating eye passive (5.0: Free_action gives "You momentarily stiffen under its gaze"); polyself.c engulfed floating eye; trap.c chest trap paralysis; mcastu.c paralyze spell. Reflection in the same floating-eye passive: ureflects comes first.
- mhitu.c gazemu AD_STON: reflected Medusa gaze turns Medusa to stone if she can see you.
2026-12-27 LEFT OUT: where speed boots, rings of free action and cloaks of magic resistance come from in these games (found, bought or wished); the data has no source field. The first-wish share for dragon scale mail is in the wishes chapter.
-->

{{figure:kit-properties}}

*Ascenders end with speed, magic resistance and free action far more often than near-ascenders do. Reflection almost everyone has. Dot: median turn it first appears; bar: the middle half of games.*

By the end, 98% of ascenders are very fast, 98% have magic resistance, 83% have reflection and 75% have free action. Near-ascenders: 59%, 75%, 78% and 35%. The set arrives in the middle game, between turns 14,000 and 28,000, before the Castle and Gehennom ask for it.

### Speed

Be very fast, not just fast. A fast hero gets an extra move on one turn in three. A very fast hero gets one on two turns in three: five moves for every three turns, against four. Intrinsic speed is only fast: a Valkyrie, Barbarian, Caveman or Knight gains it at experience level 7, an Archeologist at 10, Monks and Samurai start with it. Near-ascenders first show speed earlier, around turn 5,000, but a quarter end merely fast; almost no ascender does.

Very fast comes from speed boots (often the first special piece an ascender puts on), from blue dragon scale mail (new in this version) or for a while from a wand of speed monster zapped at yourself: 50 to 74 turns, no longer permanent. A potion of speed gives a hundred turns of it, and an uncursed one also gives you the intrinsic. Speed boots are worth an enchant armor scroll at +3 like any piece: see [Armor and enchantment](#armor-and-enchantment).

### Magic resistance

Get it before Gehennom. It stops the wand of death and the touch of death that liches cast, and blunts magic missile, striking and the monster spells that destroy your armor, stun, weaken or confuse you. Sources are a cloak of magic resistance (Wizards start with one), gray dragon scale mail, and for Wizards the Eye of the Aethiopica from their quest. Magicbane gives it while you wield it.

It also stops what you may want. A teleportation trap and a polymorph trap do nothing to you, and a level teleporter works only if you sit on it. Take the item off before you step on one. Gray dragon scale mail is the most common first wish after silver: see [Wishes and genocide](#wishes-and-genocide).

### Reflection

Ascenders and near-ascenders get reflection at the same time, so there is nothing to learn from the contrast. The usual sources are silver dragon scale mail, an amulet of reflection and a shield of reflection. The Sokoban prize is the amulet in half the games: three in four in one version of the last level, one in four in the other (see [Sokoban](#sokoban)). Reflection bounces rays, dragon breath and the floating eye's passive gaze, and turns Medusa's gaze back on her: see [Medusa](#medusa).

### Free action

This is the one with the biggest gap after speed. A ring of free action or orange dragon scale mail (new in this version) stops you from being frozen by a gelatinous cube, a paralysis chest trap, a potion of paralysis or sleeping, a monster's paralysis spell, and the floating eye's gaze. With it you can melee a floating eye, and a gelatinous cube stops being a way to die.
