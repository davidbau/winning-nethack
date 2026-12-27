## Escape and kill tools {#escape-and-kill-tools}

<!-- audit
2026-12-27 numbers: data/kitmile-summary.json and .md (Kaplan-Meier first turn among ascender games recorded from the start, conditional on ever having it: wand of teleportation 11,283 / 15,117 / 21,219 (30 events), polymorph yourself 7,773 / 15,255 / 25,516 (18), ring of conflict 22,132 / 29,626 / 42,076 (15), read charging 25,525 / 30,288 / 39,416 (21), wand of death 28,014 / 33,927 / 50,913 (14), life saving 30,523 / 40,917 / 49,498 (12); bribe: dumplog Major events, exact turns, 165 of 383 ascenders 32,431 / 39,507 / 48,925, near 126 of 570 median 38,225.5). Near-ascender medians (from-start games, events 35, 22, 13, 22, 11): 15,458, 13,445, 22,109, 21,562, 28,491; life saving near has 5 events and is not drawn. End-of-game shares (dumplogs, 383 and 570): wand of teleportation 85 and 64 percent, ring of conflict 76 and 36, wand of death 88 and 42, life saving (held, used or wished) 81 and 38, bribed 43 and 22, polymorphed yourself 41 and 49 (1 minus the share with the polyselfless conduct: 164 of 400 ascenders and 450 of 998 near-ascenders in the xlog, 41 and 45 percent; the dumplog read gives 49 for near). Figure: tools/brief_fig_kit.py (kit-tools.svg).
2026-12-27 caveats: timing is censored (only 14 ascenders are recorded past turn 30,000 from the start), so the late rows have 12 to 21 events; near-ascender timing comes from games that end earlier. Teleport control share 50 percent of ascenders (data/kitskills-tables.md). End-of-game inventory counts wands still held, so a wand used up or left behind is missed (lower bounds). Wand of death and conflict shares are higher among ascenders in part because near-ascenders die before they reach the places that hold them.
2026-12-27 new scan (tools/kit_late_scan.py, tools/kit_late_ls.py, output data/kit-late.json, run on the 954 dumplogs and the rawN message tables): (a) Bribes: Major events lines 'bribed X with N zorkmids for safe passage'. Ascenders: Asmodeus in 140 games, Baalzebub 121, Dispater 3, Geryon 3 (165 bribers); 267 bribes, amounts at the 10, 25, 50, 75, 90th percentile 6, 39, 149, 421, 819; near 190 bribes, 20, 68, 181, 500, 900. Share of ascenders who bribed by alignment: neutral 75 of 156, chaotic 44 of 94, lawful 46 of 133. (b) Life saving: 'averted death (cause)' lines. Ascenders: 68 of 383 games, 105 saves, first save median turn 50,337 (quartiles 39,063 and 56,868); causes: Riders (Famine, Pestilence, Death) 29, stoning 15, choked on a wraith corpse 5, water 5, lava 3, disintegration 2, poison 1, other monsters 45. Near-ascenders: 150 of 570 games, 286 saves, median first 41,720; Riders 61, stoning 14. End inventory: amulet of life saving worn in 217 ascender games and carried unworn in 79; near-ascenders worn 4 and carried unworn 79 (83 died with one in the pack; the 79 unworn hold also 5 'quit' deaths). Ascenders carry it unworn when it is a spare, so only the near-ascender figure is read in the text. (c) Charging: the line after 'What do you want to charge?' in the message tables, games counted once per target: ascenders 155 games, marker 84, wand of death 55, wand of wishing 34, polymorph 14, teleportation 12, stasis 10, digging 7; near 57 games, marker 27, wishing 17, death 7. Counts are of games where the glow message showed in the tables, so lower bounds on who charged what; shares in the text are of those games. Spot checks: 25 charging samples read (wand of death 'glows briefly', marker 'glows white', wishing 'glows feebly blue'), all were charging results; several curses-repeated lines were deduplicated by counting games.
2026-12-27 self-polymorph forms seen (rawN 'You turn into'): ascenders 20 games, near 35, mixed forms (traps 4, werecreatures, xorn, dragons), too few to say what ascenders aim for; ascender polymorph control 3 percent (dumplog).
2026-12-27 C source (nethack-c/upstream/src, 5.0):
- teleport.c u_teleport_mon: a priest in his temple resists; a Rider or a monster with teleport control is placed next to you with chance 12 in 13 (rn2(13)), otherwise rloc. zap.c zapyourself WAN_TELEPORTATION calls tele(); bhitm sends the target away; objects zapped with it are moved (rloco). engrave.c: engraving with teleportation makes the engraving vanish.
- mondata.c resist_conflict: resist_chance = min(19, Cha - monster level + your level), the monster resists if rnd(20) > chance. monmove.c dochug: with Conflict a monster that fails the roll attacks even if peaceful (line 967); dogmove.c pets too. eat.c gethungry: Conflict costs one extra nutrition on even turns.
- read.c recharge: wand of wishing lim 1 explodes at any previous recharge (n > 0); other wands explode when n^3 > rn2(343), n = number of previous recharges (0, 0.29, 2.3, 7.9, 18.7, 36.4 percent); directional wands lim 8, others 15; blessed n = rn1(5, lim - 4) = 4 to 8 for lim 8, uncursed rnd of that; spe set to n if spe < n else spe + 1; cursed strips charges; p_glow2 blue when spe reaches lim, else p_glow1 'glows briefly'. A magic marker can be recharged once (10-marker chapter audit).
- zap.c zhitm ZT_DEATH: Death is healed; nonliving, demons, vampires in bat form and anything resisting magic missile (resists_magm) are unaffected; others die. zap.c zhitu ZT_DEATH: nonliving or demon hero 'You seem unaffected', Antimagic 'You aren't affected', else die; Reflecting bounces the ray (zap.c 4966).
- minion.c demon_talk: Excalibur or Demonbane wielded makes them angry; demand = cash * (rnd(80) + 20 * Athome) / (100 * (1 + (sgn(hero alignment) == sgn(demon alignment)))), Athome = in Gehennom and not a shapechanger; all four are chaotic so a chaotic hero pays half; money_cnt counts only gold in the top level of inventory (a bag is not counted); offer >= demand: 'vanishes, laughing about cowardly mortals' (mongone: removed, no corpse); offer > 0 and rnd(5 * Cha) > demand - offer: 'scowls at you menacingly, then vanishes'; otherwise angry and hostile; bribe(): an offer above your gold is capped at your gold, so offering all always meets a demand that is at most your cash; if the demon has the Amulet or you are Deaf the demand is cash + rn1(1000, 125), unmeetable. makemon.c: a demon prince with msound MS_BRIBE is made peaceful and invisible whatever your alignment. monsters.h: MS_BRIBE is Geryon, Dispater, Baalzebub, Asmodeus only. livelog 'bribed ... for safe passage'.
- end.c done(): Lifesaved (worn amulet) and how <= GENOCIDED: 'But wait...', amulet crumbles, Con -1, savelife: HP = min(max, 50 + 10 * (Con / 2)), hunger reset if under 500 or choking, sickness cured; genocide still kills; livelog 'averted death (cause)'.
- polyself.c polyself: Unchanging fails; without Polymorph_control, forced control, dragon armor (draconian), lycanthropy or vampirism: system shock if rn2(20) > Con (rnd(30) damage); draconian polymorph without control becomes that dragon: dragon scales stay as skin, dragon scale mail 'reverts to scales'; otherwise random form, 1 in 5 (and your own race) becomes newman(): level changes by -2 to +2, level below 1 kills ('dead'), HP and Pw re-rolled. break_armor: a large form bursts body armor and cloak. trap.c polymorph trap: Antimagic 'You feel momentarily different'.
2026-12-27 LEFT OUT: what the wands were aimed at (the tables show the zap prompts but not the target), what ascenders engrave-test (no usable engraving record), how each wand of death or teleportation was acquired (no source field), which gold amount the heroes carried before a bribe, and whether ascenders stash gold in a bag first (the small amounts suggest it; unverified).
-->

{{figure:kit-tools}}

*Ascenders hold wands, rings and amulets that end or escape a fight far more often than near-ascenders. Polymorphing yourself is the exception: half of both groups do it. Dot: median turn it first appears; bar: the middle half of games.*

By the end 88% of ascenders have a wand of death, 85% a wand of teleportation, 76% a ring of conflict and four in five a life saving amulet, or have used one. Near-ascenders: 42%, 64%, 36% and 38%. Except for teleportation and polymorph, they arrive after turn 29,000.

### Wand of teleportation

Both groups find one around turn 15,000; more ascenders keep it. Zapped at yourself it moves you to a random square on the level, and half of ascenders have teleport control to choose where. Zapped at a monster it sends that monster elsewhere. Engraving with it makes the engraving vanish, which is how you name it.

Do not zap a Rider or any monster with teleport control: it lands next to you 12 times in 13. You cannot teleport yourself on a no-teleport level such as Sokoban.

### Ring of conflict

Monsters that fail a check fight each other, and peaceful monsters and your pet turn on you as well. Wear it among many weak monsters, with high Charisma, and take it off after: it costs extra nutrition.

### Charging

Ascenders read charging at a median of turn 30,000. The wand of death is the most common target after the magic marker, then the wand of wishing. Each recharge risks an explosion, from none the first time to about one in five by the fifth. A wand of wishing can be recharged once and a marker once: see [Wishes and genocide](#wishes-and-genocide) and [The marker](#the-marker). Charge a wand when it is empty, with a blessed scroll: a wand of death comes back with 4 to 8 charges.

### Wand of death

Ascenders have it by turn 34,000 and nine in ten carry one at the end. It kills any living monster that does not resist magic; undead, demons and golems shrug it off. The ray bounces, so stand where it cannot come back: magic resistance or reflection saves you if it does.

### Bribing a demon prince

Only Asmodeus, Baalzebub, Dispater and Geryon take a bribe; Orcus, Juiblex, Yeenoghu and Demogorgon fight. When one is next to you he demands a share of the gold you carry, from 21% to 100% in Gehennom and half that if you are chaotic. Pay and he vanishes for good, with no fight. Refuse and he turns hostile.

Gold in a bag does not count, so put it away first: the less you carry, the less he asks. 43% of ascenders bribed one, around turn 39,500; half the bribes were 149 zorkmids or less.

### Life saving

The amulet works only when worn. Of the near-ascenders who died with one in their pack, nearly all had not put it on. When it triggers you lose a point of Constitution and come back with about 50 plus five times your Constitution in hit points.

One ascender in five used one, half of them after turn 50,000, mostly against deep monsters and the Riders on the Astral Plane.

### Polymorphing yourself

Both groups do it, 41% of ascenders and 49% of near-ascenders, and almost nobody has polymorph control, so the form is random. Each polymorph risks a system shock of up to 30 hit points, and a large form bursts your body armor and cloak. Wear dragon scale mail and you become that dragon instead, with no shock. Magic resistance blocks polymorph traps: take it off to use one. For polymorphing objects, see [Polypiling and the other pipelines](#polypiling-and-the-other-pipelines).
