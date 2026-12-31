## The Mazes of Menace {#the-dungeon}

<!-- audit
2026-12-26 sources and checks:
- Depth ranges from nethack-c/upstream/dat/dungeon.lua (5.0) and src/dungeon.c level_range/mklev.c mk_knox_portal: Dungeons of Doom 25 to 29 levels (rn1(5,25)); Mines branch base 2 range 3 = Dlvl 2 to 4; Oracle base 5 range 5 = Dlvl 5 to 9; Sokoban branch chainlevel oracle base 1, direction up = the level just BELOW the Oracle (Dlvl 6 to 10), with a second up staircase; the brief request said "level above the Oracle", the source and the dumplogs say below (335 of 335 dumplogs with both listed: Sokoban stairs on Oracle level + 1); Quest portal chainlevel oracle base 6 range 2 = Oracle + 6 or 7 = Dlvl 11 to 16; Bigroom base 10 range 3, 40 percent = Dlvl 10 to 12; Rogue level base 15 range 4 = Dlvl 15 to 18; Medusa base -5 range 4 counted from the last level, Castle base -1 = last level (Dlvl 25 to 29; Medusa's Dlvl is not stated in the book because the formula gives the last 4 levels before the Castle and the wiki's 21 to 24 was not confirmed); Fort Ludios: the branch is made only in a vault of the main dungeon, below Dlvl 10, above Medusa, not on the Quest-entry level, 1 in 3 per qualifying vault (mklev.c mk_knox_portal; data/ludios-summary.md), median portal level 17.
- Route numbers: 383 ascender dumplogs (data/dungeon-paths.json, data/dungeon-paths.md; tools/dungeon_dumplog.py reads the Major events list: "entered the Gnomish Mines", "reached Mine Town", "acquired the Mines' End luckstone", "entered Sokoban", "acquired the Sokoban ..." prize, and the dungeon overview for the deepest Mines level; tools/dungeon_paths.py groups). First-entry turn medians: Mines 1,160 (quartiles 720 to 1,880), Minetown 3,500, Sokoban 9,500, luckstone 13,780, prize 14,820. Shares of 383: luckstone before Sokoban 132 (34%); Minetown, then all of Sokoban to the prize, then the Mines' bottom 125 (33%); Sokoban begun, the Mines' bottom, then the prize 44 (11%); Sokoban entered before Minetown 36 (9%; 38 games by raw order, 2 sit in the no-luckstone group); no luckstone event 43 (11%); other 3. Sokoban entered before the luckstone: 205 (54%); returned to the Mines after entering Sokoban (Minetown or luckstone after Sokoban entry): 207 (54%). Entered Sokoban before the Mines: 5 games or fewer (about 1%). Mines bottom: the overview shows 8 or more Mines levels in 375 of 382 games (98%); luckstone taken 338 (88%). Mines length is 8 or 9, so "reached the bottom" is only exact for the luckstone event.
- The first-visit depth could not be measured: the first trip into the Mines is rarely one trip (the 25 recording pieces that start at the game start and cover the first return show stair dancing at Mines level 1, in and out several times), and the dumplog has only first-arrival turns. Not claimed in the text. Tool: tools/dungeon_visits.py (kept for the record, output not used).
- Map: from the NetHack companion (spoilers/dungeon_map.py output), spelling fixed to Mines' End, depth labels added from the source above (tools/brief_fig_dungeon.py, base copy data/dungeon-map-base.svg). The Gehennom and Elemental Planes maps are the companion's next two (data/gehennom-map-base.svg, data/planes-map-base.svg), joined under the first so the three read as one map and break across printed pages between them. Gehennom Dlvl labels come from nethack-c/upstream/dat/dungeon.lua: Dungeons of Doom 25 to 29 levels, Gehennom 20 to 24 below the Castle, so Gehennom level k is Dlvl 25+k to 29+k (valley 1, asmodeus 2 to 7, juiblex 4 to 7, baalz 6 to 9, orcus 10 to 15, wizard1 11 to 16, Vlad's Tower branch 9 to 13, sanctum last).
2026-12-26 new chapter.
-->

<!-- 2026-12-29 Gehennom 20 to 24 levels: dat/dungeon.lua name Gehennom base = 20, range = 5 (same form as the Dungeons of Doom base 25, range 5 = 25 to 29). -->
The Dungeons of Doom go down 25 to 29 levels to the Castle. Below it is Gehennom, 20 to 24 more levels. Side branches lead off the main route: the Mines, Sokoban, the Quest, Fort Ludios and Vlad’s Tower. Together they are the Mazes of Menace. Strong players leave the main route and come back to it several times on the way down.

{{figure:dungeon-map}}

{{figure:dungeon-map-gehennom}}

{{figure:dungeon-map-planes}}

*The whole route, from the entrance to the Astral Plane: the main dungeon with its branches, then Gehennom, then the Elemental Planes. Dlvl ranges are the possible depths.*

The Gnomish Mines is the first branch you meet: a second down staircase on Dlvl 2, 3 or 4. The Oracle is on Dlvl 5 to 9. You enter Sokoban by a second up staircase on the level just below the Oracle. Both branches pay out early (Minetown's shops and temple, the Mines' End luckstone, the Sokoban prize), and neither is on the way to Medusa.

You can skip the Mines, Sokoban and Fort Ludios. You’ll need the Bell of Opening from [the Quest](#quest) and the Candelabrum from [Vlad’s Tower](#gehennom) to open the way to the Amulet. The Quest portal level is Dlvl 11 to 16. If Fort Ludios exists, its portal is in a vault between Dlvl 11 and the level above Medusa. The Big Room, when it exists, is on Dlvl 10 to 12.

### Mines first, Sokoban later, Mines later again {#how-ascenders-move-between-branches}

Almost every ascender visits the Mines first: they enter at about turn 1,200 and reach Minetown at about 3,500. Sokoban comes later, at about turn 9,500. Hardly anyone does Sokoban before the Mines (about 1 in 100).

At Minetown, do you press on for the luckstone or turn back for Sokoban?

{{figure:dungeon-paths}}

*Routes between the Mines and Sokoban, with the median turn of each first arrival.*

- A third go to the bottom of the Mines first, take the luckstone, and only then enter Sokoban (Sokoban at a median turn of 13,700).
- A third stop at Minetown, do all of Sokoban, and return to the Mines for the luckstone much later (median turn 20,000).
- About one in nine split Sokoban around the luckstone: start it, go back down for Mines' End, then return to finish it.
- One in ten enter Sokoban before reaching Minetown at all.
- About one in nine never take the luckstone.

More than half of ascenders go back into the Mines after they have entered Sokoban. Practically all ascenders reach the bottom of the Mines at some point; almost nine in ten take the luckstone.


### When to stop searching {#searching}

Each search finds a hidden door or passage next to you about one time in seven. Fifteen searches in one spot miss it 10% of the time and thirty miss 1%, so if thirty found nothing, go somewhere else. Bad Luck makes searching close to useless, and good Luck helps a lot.

On Dlvl 1 and 2 the doors and corridors between the stairs are never hidden. Only dead-end closets are. A scuffed engraving reading "ad aerarium" marks a closet with a teleport trap into the vault: search there.

<!-- 2026-12-29 data/ybccheck-search.md (tools/ybccheck_search.py; 546 strong games, 298 ordinary): dosearch0 chance 1/7 per hidden square at Luck 0 and +-1 (15 searches miss 9.9%, 30 miss 1.0%); Luck +2..+4 28%, +5..+7 42%, -2 or worse 0.4%; lenses 1/5; room doors secret only past depth 2 (1 in 8), corridor squares 1 in 100; closets/niches at any depth; strong players' successful searches found it within 15 counted turns 94% of the time (30 turns 98.5%); among spots that found nothing 43 to 47% of strong players' ran past 30 turns; 'ad aerarium' followed by a find within one square in 69% of sightings. Ordinary players put about 42 search turns per 1,000 into Dlvl 1-2, strong players about 13: not stated in prose. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: dat/dungeon.lua, pray.c and quest.c. Branch goals. -->
