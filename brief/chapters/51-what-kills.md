## Where players die {#where-players-die}

<!-- audit
2026-12-27 new chapter, after the Castle (18) and before Gehennom (19); summarises the whole run, so each stage is only a line and the deep stages point to their own chapters.
Sources and definitions (tools/killers_stage.py -> data/killers-stage.json; tools/killers_xl.py -> data/killers-xl.json; tools/brief_fig_killers.py -> brief/figures/killers-stage.svg):
- Cohort: tools/cohort_util.py, games of 1,000+ turns by accounts with at most 100 such games (17,558 games, 897 quits, 335 ascensions, 16,252 deaths; deaths exclude quit, ascended and every "escaped" ending). Games that ended before turn 1,000 are not in it, so the share of deaths on Dlvl 1-4 is a lower bound for all games.
- Stage = deathdnum and deathlev of the xlog: dnum 0 split at Dlvl 4, 9, 14, 20 (21 and below is the Medusa level, the maze levels between her and the Castle, and the Castle); 2 Mines (Dlvl 3 to 13); 4 Sokoban; 1 Gehennom; 7 the planes; 3, 5, 6 and 8 (Quest, Ludios, Vlad's, tutorial) together. Deaths per 100 games = deaths in the stage / 17,558: 22.2, Mines 35.2, Sokoban 6.0, Dlvl 5-9 22.2, 10-14 3.0, 15-20 1.0, 21+ 1.3, other branches 0.7, Gehennom 0.6, planes 0.3. Mines: 6,175 deaths of 13,285 games that entered (46%); Sokoban 1,059 of 3,288 (32%). Deaths on Dlvl 10 or deeper: 1,223 (7.0% of games, 7.5% of deaths).
- Near-ascender: not ascended and maxlvl 20 or more, or defeated Medusa, or entered Gehennom (607 games, 572 deaths; 4, 12, 6, 4, 22 and 45 of the first six stages and all of the deeper ones). Ordinary games in the chart are every other death.
- Median turn at death (all deaths in the stage): 1,664, 2,809, 7,044, 2,991, 9,016, 17,586, 27,521, other branches 26,036, Gehennom 44,329, planes 52,734. Median maximum HP at death (xlog): 29, 46, 63, 44, 75, 97, 116, 119, 172, 207. The xlog has no XL; XL at death is from dumplogs joined to the xlog by name and turn (676 dumplogs in the cohort, 341 of 954 not matched): near-ascenders who died on Dlvl 21 and below median XL 13 (107 games, quartiles 12 and 15), Gehennom 17 (93, 15 to 20), the planes 22 (52, 19 to 26); ascenders end at XL 24 (293 games, 19 to 30). Fewer than five dumplogs for the earlier stages, so none is quoted.
- Killer names: "killed by a X", with cockatrice and chickatrice petrification pooled as cockatrice, "drowned in a moat or pool by an eel" as eel, "choked on" any food as choking. Top five by stage (all deaths): Dlvl 1-4 giant bat 277, small mimic 189, rothe 125, hobbit 120, homunculus 118 (kitten 107); Mines dwarf 477, gnome lord 336, gnome 304, rothe 191, giant ant 152; Sokoban leocrotta 62, cockatrice 55, soldier ant 43, owlbear 36, energy vortex 35; Dlvl 5-9 rothe 185, giant ant 118, giant bat 106, soldier ant 102, pony 95; Dlvl 10-14 cockatrice 30, leocrotta 22, owlbear 16, troll 14, invisible stalker 13; Dlvl 15-20 cockatrice 11, rock troll 10, lieutenant 8, displacer beast 8, drowned 7; 21 and below minotaur 29, drowned 26, cockatrice 18, choked 16, Medusa 15 (drawbridge 9); Gehennom cockatrice 12, lava 12, choked 8, Demogorgon 6, Yeenoghu 5; planes Death 11, Famine 8, Pestilence 7. The old Dlvl 1-4 list (giant bat, dwarf, gnome, gnome lord, small mimic, rothe, hobbit, giant ant, little dog, kitten; deaths before turn 2,000) is in 02a-character.md's audit.
- "killed by a wand" (207 deaths, mostly Mines and Dlvl 1-4) is a wand backfiring on its user; not in any top five.
Mechanics checked in 5.0 source (counters):
- Speeds (include/monsters.h): giant bat 22, small mimic 3, rothe 9, hobbit 9, dwarf 6, gnome 6, gnome lord 8, homunculus 12, owlbear 12, giant ant 18, soldier ant 18, leocrotta 18, minotaur 15; the hero is 12. Dwarf weapon attack d8 (dwarvish mattock d12, objects.h).
- Elbereth and scare monster (monmove.c onscary): neither works on Rodney, lawful minions, Angels, the Riders, humans (S_HUMAN) or uniques, or on a shopkeeper or priest at home. A written Elbereth also fails against minotaurs, blind or peaceful monsters, shopkeepers and guards, and anywhere in Gehennom, the Elemental Planes and the Astral Plane. The scroll has none of the Elbereth-only restrictions, so it works on minotaurs.
- Small mimic: in a shop on Dlvl d it shows as a strange object `]` with probability (10 - d) / 10 for d under 10 (makemon.c set_mimic_sym, rn2(10) >= depth).
- Homunculus bite: sleep d10 turns with chance 1 in 5 per hit unless sleep resistant (uhitm.c mhitm_ad_slee).
- Cockatrice (uhitm.c mhitm_ad_ston): each hit that lands, 1 in 3 it hisses, then 1 in 10 (always on a new moon) you start to turn to stone; eating a lizard or an acidic corpse cures it (eat.c, cprefx and the Stoned cases), and so does prayer (pray.c TROUBLE_STONED).
- Eels (uhitm.c mhitm_ad_wrap): 1 in 10 per hit to wrap, next hit drowns you unless you swim, breathe under water or are breathless; a greased or oilskin cloak makes the wrap slip off (mhitu.c u_slip_free). Levitation does not help.
- Choking (eat.c choke, lesshungry): only when Satiated; 1 in 20 you vomit instead of dying (or always if breathless); the warning "You're having a hard time getting all of it down." appears at 1,500 nutrition and offers "Continue eating?".
- Lava (trap.c lava_effects): fire resistance (usurvive) lets you out of it alive; levitation keeps you above it.
- Death's touch and magic resistance: see chapter 20 audit.
-->

Of every hundred heroes who enter the Mines, 46 die there. Among all games lasting at least 1,000 turns, 35% end in a Mines death.

<!-- 2026-12-29 blue jelly (data/ybccheck-pets.md, tools/ybccheck_pets.py): strong games 0 deaths of 546; ordinary 6 of 656 (0.9%, about 1 in 110); all uncapped games of 1,000+ turns: 64 deaths of 17,498, Monks 15 of 744 (2.0%) against 0.37% overall (23% of blue-jelly deaths from 4% of games, about 5 times); passive AD_COLD d(level+1,6) fires 2 in 3 (uhitm.c passive); double punch needs Skilled+ bare hands and no shield; 85% of passive hits resisted by strong players. -->

{{figure:killers-stage}}

For comparison, your normal speed is 12. A monster with speed 18 gets three moves for every two of yours.

The typical hero who dies below Medusa has reached experience level 13. For deaths on the Planes, the typical level is 22.

**Dlvl 1 to 4: giant bat, small mimic, rothe, hobbit, homunculus.** The bat has speed 22 and the rothe three attacks, so do not try to run: fight in a corridor beside your pet, or engrave [Elbereth](#prayer-and-elbereth). A mimic has speed 3, so walk away from it. In a shop, a `]` ("strange object" on a farlook) is a mimic. A homunculus bite can put you to sleep unless you resist sleep.

**Mines: dwarf, gnome lord, gnome, rothe, giant ant.** Dwarves (speed 6, up to a d12 mattock) and gnomes (6 and 8) are slower than you, so back up the stairs and fight them there. Ants cannot be outrun. See [the Mines](#the-mines-and-minetown).

**Sokoban and Dlvl 5 to 9: rothe, giant ant, soldier ant, leocrotta, giant bat.** Same answer for the speed-18 ones: Elbereth, since none of them is human or a minotaur.

**Dlvl 10 to 14: cockatrice, leocrotta, owlbear, troll, invisible stalker.** Never hit a cockatrice bare-handed or eat it. “You are slowing down” means you’re turning to stone. Eat a lizard corpse at once. An acidic corpse or a [safe prayer](#prayer-and-elbereth) can save you too.

**Dlvl 15 to 20: cockatrice, rock troll, lieutenant, displacer beast, eel.** Soldiers are human and ignore both Elbereth and scare monster. An eel's grab drowns you on its next hit; a greased or oilskin cloak makes it slip off ([Medusa](#medusa)).

**Medusa to the Castle: minotaur, eel, cockatrice, choking, Medusa.** Elbereth does nothing against a minotaur; a scroll of scare monster does. When the game says "You're having a hard time getting all of it down", stop eating: if you go on while Satiated, choking kills you 19 times in 20. See [Medusa](#medusa) and [the Castle](#castle).

**Gehennom: cockatrice, lava, choking, Demogorgon, Yeenoghu.** Elbereth does not work here at all. Fire resistance can buy you time to get out of lava. See [Gehennom](#gehennom).

**Any depth: blue jelly.** Never melee one unless you resist cold. Even when you miss, two times in three it freezes you for about 5d6 damage, and a Monk with a double punch gets hit twice a turn. It never moves: throw or shoot at it, or walk around. Blue jellies killed no strong players, but they killed 1 ordinary player in 110, and Monks die to them five times as often as other roles.

**The planes: Death, Famine, Pestilence.** See [the planes](#invocation-and-planes).

<!-- 2026-12-31 Reader pass, NetHack 5.0: include/permonst.h NORMAL_SPEED. eat.c and timeout.c stoning. -->
