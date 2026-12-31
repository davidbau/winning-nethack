## Sokoban

<!-- audit
2026-12-26 chapter reduced to the companion's Sokoban solutions (mazesofmenace/spoilers/companion.md; credit in the blockquote). The earlier ascender analysis, figure and prose are saved in brief/old/09-sokoban-analysis.md: there was little contrast between ascenders and others. Flip buttons and coordinate hover: template.html sokobanFlip, style.css.
-->

Climb four levels of boulder puzzles for one of two prizes. An amulet of [reflection](#reflection) sends rays back at whoever fired them. An uncursed bag of holding halves the weight of everything you put in it.

A charged wand of cancellation will blow up your bag of holding **even if you put the wand in a sack first**. Carry that sack separately. Keep unidentified wands, other bags of holding and charged bags of tricks out too.

<!-- Mechanic check, 2026-12-27. NetHack 5.0.1, 08eef34d84.
pickup.c mbag_explodes checks nested contents. For a charged wand of cancellation rn2(1 << depth) <= depth is certain at depths 0 and 1. Empty wands of cancellation and empty bags of tricks are exempt.
Cross-check: Companion 3b089ac, lines 7140–7179. -->

Bless the bag to cut the weight of its contents from half to a quarter. Of 381 winners who finished with a bag of holding, all but three had a blessed one.

If you suddenly stagger under twice their normal weight, suspect a curse. **Uncurse the bag before opening it.** Each time you open a cursed bag, each stack inside has a 1 in 13 chance of vanishing. Keep a blessed scroll of remove curse outside the bag.

<!-- Mechanic check, 2026-12-27. NetHack 5.0.1, 08eef34d84.
mkobj.c weight rounds up the reduced contents weight and adds the bag separately. pickup.c use_container calls boh_loss before the menu. is_boh_item_gone rolls once per direct object, including a whole stack or a container.
Cross-check: Companion 3b089ac, lines 7140–7179. -->

### Sokoban Solutions

<!-- audit
2026-07-30 accuracy pass vs NetHack-5.0 dat/soko*.lua: no corrections. Verified prize odds (75/25), prize-chamber coords, variant->file mapping (spoiler L_N = soko(5-N)), pit-vs-hole per level, boulder tallies, scroll-of-earth positions, luck penalty, air-current mechanic.
-->
<!-- audit
2026-06-02:
- sokoban_guilt() fires −1 Luck per infraction (trap.c:7039-7054)
- triggers: squeezing past or stepping onto a boulder via
  passes-walls polyform / giant polyform / tiny polyform / very
  light inventory (hack.c:299, 307, 398, 403 via
  could_move_onto_boulder at hack.c:145-163); reading a scroll of
  earth (read.c:1951); polymorphing a boulder (zap.c:1711);
  fracturing a boulder with wand of striking (zap.c:5556);
  dismounting onto a boulder square (steed.c:767)
- levitation alone does NOT trigger sokoban_guilt; the −1 Luck
  penalty fires on boulder bypasses, not pit bypasses
- BUT Sokoban pits and holes themselves bypass the normal
  flying/levitating escape: trap.c:3014-3024 emits "Air currents
  pull you down into [pit]" and proceeds to the normal trap
  effect even when the hero is flying or levitating. So flying/
  levitation does not let you skip Sokoban's pits — different
  mechanic from the Luck penalty.
- digging walls is blocked by the level's `solidify` flag, which
  sets W_NONDIGGABLE and W_NONPASSWALL on every wall (sp_lev.c:
  315-323 solidify_map). Wand of digging fails on Sokoban walls
  and xorn / earth-elemental polyforms can't phase through them
  either. Like the air-currents mechanic above, this is a level-
  design constraint rather than a Luck penalty.
- counted as the `sokocheat` conduct counter (insight.c:2219,
  topten.c:446) — affects the "Sokoban completion" achievement
-->

Take the extra up staircase one level below the Oracle. Each level has two layouts, chosen at random. Push boulders onto pits to fill them. Cheating costs a point of Luck each time ([Luck](#what-changes-luck)), and flying or levitating does not carry you over a pit.

> *Solutions originally compiled by Boudewijn Waijers, with
> contributions by Jukka Lahtinen and others, for the steelypips.org
> NetHack archive maintained by Kate Nepveu. Adapted for 5.0 and
> reformatted for this guide.*

In the maps below, boulders are labeled A through T so the
solutions can reference them. The `^` symbols mark pits on Level 1
and holes on Levels 2–4; a hole drops you one level even if you are
flying. `<` marks the upstairs. Your starting position is marked `@`.
Coordinates are written **(column, row)**. "Finish X" means push
boulder X to the trap row and then along that row into the nearest
unfilled pit or hole, following the listed order. "Finish C like G"
means reuse G's route for C.

The arrows mark rolling boulder traps. In sokoban, a boulder pushed
onto one keeps rolling in the direction you pushed until it falls
into a hole or hits something.

After solving a level, push leftover boulders into corners so they
can't block you if you return later. Items sometimes hide under
boulders.

**A note on mirroring.** The level is fully mapped when you arrive.
Match its outline to the printed version; if it is flipped, swap left
and right (or up and down) in every step and count columns from the
opposite edge. [The web edition’s flip buttons do this visually, and its pager steps through each solution one step at a time.]{.web-only}

<!-- The pager below is generated from the solutions that follow (tools/soko_extract.py --build). On screen with scripts it replaces them, with a button to show them; in print and without scripts the full text stays. -->

{{html:sokoban}}

#### Level 1, Version A {.sokoban-level data-width=14 data-height=13}
<!-- audit
2026-05-19:
- Scrolls land at spoiler (3,12) and (4,12); lua coords (02,11) and (03,11) (soko4-1.lua:94-95).
- Spoiler-to-lua mapping: lua_xy+1 = spoiler_col, row.
- Level flags noteleport, hardfloor, sokoban, solidify, premapped set (soko4-1.lua:38).
- All 19 push steps verified against soko4-1.lua by simulation.
- Final remainder (boulder A) is exact.
-->

```
            11111
   12345678901234
 1 ┌────┐  ┌───┐
 2 │····│  │···│
 3 │·A··└──┘·B·│
 4 │·C······D··│
 5 │··┌─┐@┌─┐E·│
 6 ├──┴─┴─┼─┘·─┴┐
 7 │·^·^·<│·····│
 8 │·^┌───┤F····│
 9 └┐^│   │·G···│
10  │↑└───┘·H···│
11  │^^^^^←I·J··│
12  │··┌────────┘
13  └──┘
```

1. Push A right one square.
2. Push C up one square.
3. Push D right one square.
4. Push D left to (4,4).
5. Push E down to (11,8).

The map now looks like this:

```
            11111
   12345678901234
 1 ┌────┐  ┌───┐
 2 │····│  │···│
 3 │·CA·└──┘·B·│
 4 │··D········│
 5 │··┌─┐>┌─┐··│
 6 ├──┴─┴─┼─┘·─┴┐
 7 │·^·^·<│··@··│
 8 │·^┌───┤F·E··│
 9 └┐^│   │·G···│
10  │↑└───┘·H···│
11  │^^^^^←I·J··│
12  │··┌────────┘
13  └──┘
```

6. Push H left one square.
7. Finish I, J, E, G, H, F, B, D, and C.

One boulder (A) remains. The scrolls at (3,12) and (4,12) are scrolls of earth.

#### Level 1, Version B {.sokoban-level data-width=15 data-height=11}
<!-- audit
2026-05-19:
- Map walls/floors and all 12 boulders A-L match soko4-2.lua:9-21, 29-42.
- Upstair (2,2), branch portal (4,2) (soko4-2.lua).
- 10 pits: 5 at col 2 rows 3-7, plus 5 at row 9 cols 2-6 (soko4-2.lua:48-59).
- 2 rolling-boulder traps at (1,7) and (6,8) (soko4-2.lua:53, 60).
- 2 always-scrolls-of-earth at (2,10) and (3,10) (soko4-2.lua:63-64).
- Level flags noteleport, hardfloor, sokoban, solidify, premapped (soko4-2.lua:7).
- All 16 solution steps land on lua floor with cardinal approach squares.
- Final remainder (boulders D and E) is exact.
-->


```
            111111
   123456789012345
 1 ┌─┬────┐ ┌────┐
 2 │<│@···└─┘····│
 3 │^├┐·AB····C··│
 4 │^││··DE│·F·G·│
 5 │^││····│·····│
 6 │^├┴───┬┘H────┤
 7 │^│    │······│
 8 │↑└────┘······│
 9 │^^^^^←IJKL···│
10 │··┌───┐······│
11 └──┘   └──────┘
```

1. Push A down one square.
2. Push B right to (11,3).
3. Push H down to (10,8).
4. Push J up one square.
5. Finish I.
6. Push L up one square.
7. Finish K, J, H, and L.

The map now looks like this:

```
            111111
   123456789012345
 1 ┌─┬────┐ ┌────┐
 2 │<│>···└─┘····│
 3 │^├┐······BC··│
 4 │^││·ADE│·F·G·│
 5 │^││····│·····│
 6 │^├┴───┬┘·────┤
 7 │^│    │······│
 8 │↑└────┘······│
 9 │@····←·······│
10 │··┌───┐······│
11 └──┘   └──────┘
```

8. Push C down one square.
9. Push B left to (6,3).
10. Push G down one square, then left to (10,5).
11. Finish G.
12. Finish C and F like G.
13. Move B right to (11,3), then down two squares, then left
    to (10,5).
14. Finish B.
15. Move A up one square.
16. Finish A like B.

Two boulders (D and E) remain. The scrolls at (2,10) and (3,10) are scrolls of earth.

<!-- audit
2026-05-19:
- Map walls/floors and all 20 boulders A-T match soko3-1.lua:9-73.
- Both stairs, locked door (27,9), rolling-boulder trap (11,10), 15 hole traps all verified.
- Hole row at row 10 cols 12-26 (soko3-1.lua:59-73); rolling boulder at (11,10) (soko3-1.lua:58).
- Level flags noteleport, sokoban, solidify, premapped (soko3-1.lua:7); no hardfloor on level 2.
- All solution steps land on floor with reachable cardinal approach squares.
- Step 8's "push F up to (3,4)" is required: F at (3,7) seals the N-S corridor through (3,6).
- 15 filled holes match the bowling-alley count; final remainder (B, C, D, I, Q) is exact.
-->
#### Level 2, Version A {.sokoban-level data-width=29 data-height=12}

```
            11111111112222222222
   12345678901234567890123456789
 1 ┌────┬────┐       ┌─────────┐
 2 │····│····└─┐     │·········│
 3 │··AB│CD···@│     │·········│
 4 │·····E···┌─┘     │·········│
 5 │····│····│       │····<····│
 6 ├─·──┼────┴┐      │·········│
 7 │··F·│·····│      │·········│
 8 │·GH·│I·J·K│      │·········│
 9 │··L·····M·│      │·········│
10 │·NOP│Q··R·└──────┴────────+┤
11 │····│··S·T→^^^^^^^^^^^^^^^·│
12 └────┴──────────────────────┘
```

1. Push E left to (3,4).
2. Push L right to (9,9).
3. Push R right one square.
4. Finish T, S, M, R, K, J, and L.
5. Finish N, O, P, G, and E.
6. Push F left one square.
7. Finish H.
8. Push F up to (3,4).
9. Finish F and A.

Five boulders (B, C, D, I, and Q) remain.

#### Level 2, Version B {.sokoban-level data-width=26 data-height=14}
<!-- audit
2026-05-19:
- 16-boulder layout and all 22 solution steps verified by simulation against soko3-2.lua.
- Source file is soko3-2.lua (Sokoban .lua numbering runs bottom up; spoiler "Level 2" = second-from-top).
- Map is a stylized but topologically equivalent rendering of soko3-2.lua.
- Level flags noteleport, sokoban, solidify, premapped (soko3-2.lua:7); no hardfloor at this depth.
- Intermediate diagrams at steps 9 and 16 match simulated boulder positions.
- Step 17 (push H left) is necessary, not cosmetic.
- Step 21's "G right 1, D up 1" is gratuitous but harmless: those boulders don't reach a hole.
-->

```
            11111111112222222
   12345678901234567890123456
 1  ┌──┐          ┌─────────┐
 2 ┌┘·@└──────┐   │·········│
 3 │··········│   │·········│
 4 │·A┌───┐B─·│   │·········│
 5 │··│···│·C·│   │····<····│
 6 │·D·E····F─┤   │·········│
 7 │·G··H··│··│   │·········│
 8 │·────I·└┐·│   │·········│
 9 │··J···K·│·└┐  │·········│
10 │·──┐L─···M·└──┴────────+┤
11 │···│··N─·O→^^^^^^^^^^^^·│
12 │··P······┌──────────────┘
13 └───┐··│··│
14     └──┴──┘
```

1. Push B down two squares.
2. Push C left one square.
3. Push P right three squares, then up one square, to (7,11).
4. Finish O.
5. Push N down one square, then left to (3,12).
6. Push M left one square.
7. Push F up one square.
8. Push B left two squares.
9. Push K down two squares.

The map now looks like this:

```
            11111111112222222
   12345678901234567890123456
 1  ┌──┐          ┌─────────┐
 2 ┌┘·>└──────┐   │·········│
 3 │··········│   │·········│
 4 │·A┌───┐·─·│   │·········│
 5 │··│···│CF·│   │····<····│
 6 │·D·E·B···─┤   │·········│
 7 │·G··H··│··│   │·········│
 8 │·────I·└┐·│   │·········│
 9 │··J·····│·└┐  │·········│
10 │·──┐L─@·M··└──┴────────+┤
11 │···│·PK─··→·^^^^^^^^^^^·│
12 │·N·······┌──────────────┘
13 └───┐··│··│
14     └──┴──┘
```

10. Push M right one square, then down to (11,11). Finish M.
11. Push N right to (10,12), then up to (10,10). Finish N
    like M.
12. Push K down one square, then left to (3,12). Finish K
    like N.
13. Push P right one square, then down one square. Finish P
    like N.
14. Push L down two squares, then left to (3,12). Finish L
    like N.
15. Push I down one square, then right one square, then down
    to (8,12). Finish I like N.
16. Push J right to (8,9), then down to (8,12). Finish J
    like N.

The map now looks like this:

```
            11111111112222222
   12345678901234567890123456
 1  ┌──┐          ┌─────────┐
 2 ┌┘·>└──────┐   │·········│
 3 │··········│   │·········│
 4 │·A┌───┐·─·│   │·········│
 5 │··│···│CF·│   │····<····│
 6 │·D·E·B···─┤   │·········│
 7 │·G··H··│··│   │·········│
 8 │·────··└┐·│   │·········│
 9 │········│·└┐  │·········│
10 │·──┐·─·····└──┴────────+┤
11 │···│···─@·→········^^^^·│
12 │·········┌──────────────┘
13 └───┐··│··│
14     └──┴──┘
```

17. Push H left one square.
18. Push B down one square, then right one square, then down
    to (8,12). Finish B.
19. Push C down one square, then left two squares, to (7,6).
    Finish C like B.
20. Push F left one square, then down one square, then left
    to (7,6). Finish F like C.
21. Push G right one square. Push D up one square.
22. Push E right two squares, to (7,6). Finish E like F.

Four boulders (A, D, G, and H) remain.

<!-- audit
2026-05-19:
- 13-boulder layout and all 13 solution steps verified against dat/soko2-1.lua:9-62.
- Upstair (17,5), downstair (7,11), locked door (19,9) all match.
- 10 hole traps at row 10 cols 9-18; rolling-boulder trap at (8,10).
- Level flags noteleport, sokoban, solidify, premapped (soko2-1.lua:7).
- Final "three boulders remain" tally is exact.
-->
#### Level 3, Version A {.sokoban-level data-width=20 data-height=12}

```
            11111111112
   12345678901234567890
 1 ┌────────┬───┬─────┐
 2 │········│···│·····│
 3 │·AB··─CD│·─·│·····│
 4 │··│·E·F·│GH·│·····│
 5 ├─·│··─··│·─·│··<··│
 6 │···┌─·······│·····│
 7 │···│·I·─···─┤·····│
 8 │·J·│K·│···──┤·····│
 9 ├─L·│··└─────┴────+┤
10 │··M···→^^^^^^^^^^·│
11 │···│·@┌───────────┘
12 └───┴──┘
```

1. Push M left one square. Finish M.
2. Push J right one square.
3. Finish L, J, A, and B.
4. Push D down to (9,6).
5. Finish I.
6. Push K down two squares, then left to (3,10). Finish K.
7. Push E up one square.
8. Push F right one square, then up one square, to (9,3).
9. Push E down one square, then left one square, to (5,4).
10. Push E up one square, then left two squares. Finish E.
11. Push C down one square, then left three squares, to (5,4).
    Finish C like E.
12. Push D right two squares, then left to (8,6).
13. Push D up two squares, then left to (5,4). Finish D like E.

Three boulders (F, G, and H) remain.

#### Level 3, Version B {.sokoban-level data-width=22 data-height=13}
<!-- audit
2026-05-19:
- Upstair at spoiler (16,7); lua (15,6) (soko2-2.lua:25).
- All 16 boulders A-P map exactly to soko2-2.lua coords.
- Downstair/start at (7,12); rolling-boulder trap at (8,12).
- 11 holes at row 12 cols 9-19; two locked doors at (20,10) and (20,12).
- Level flags noteleport, sokoban, solidify, premapped (soko2-2.lua:7).
- 15 solution steps compress Boudewijn Waijers's original 22; each push geometrically reachable.
- Final "five boulders remain" tally is exact.
-->

```
            1111111111222
   1234567890123456789012
 1   ┌─┬────┐  
 2 ┌─┘·│····│  
 3 │···A····├─┬───────┐  
 4 │·─·BC─DE│·│·······│  
 5 │·FG─······│·······│  
 6 │·─··H·│···│·······│  
 7 │····─I└─J─┤···<···│  
 8 │··KL··M···│·······│  
 9 │·──···│···│·······├─┐
10 │····─N├───┤·······+·│
11 └─┐··O·└───┴───────┤·│
12   │··P@→^^^^^^^^^^^+·│
13   └────────────────┴─┘
```

1. Push O left two squares, to (4,11).
2. Finish P and N.
3. Push L down one square, to (5,9).
4. Push O up one square, to (4,10).
5. Finish L.
6. Push K right one square, to (5,8). Finish K.
7. Push O right one square, to (5,10). Finish O.

The map now looks like this:

```
            1111111111222
   1234567890123456789012
 1   ┌─┬────┐  
 2 ┌─┘·│····│  
 3 │···A····├─┬───────┐  
 4 │·─·BC─DE│·│·······│  
 5 │·FG─······│·······│  
 6 │·─··H·│···│·······│  
 7 │····─I└─J─┤···<···│  
 8 │······M···│·······│  
 9 │·──···│···│·······├─┐
10 │····─·├───┤·······+·│
11 └─┐····└───┴───────┤·│
12   │··@>→····^^^^^^·+·│
13   └────────────────┴─┘
```

8. Push G down to (4,8), then one square right, to (5,8).
   Finish G.
9. Push F one square right. Finish F like G.
10. Push M two squares right, to (10,8), then left to (5,8).
    Finish M.
11. Push J up two squares, to (10,5).
12. Finish I.
13. Push H right one square. Finish H.
14. Push A right two squares, to (7,3).
15. Push C down two squares, to (6,6). Finish C like H.

Five boulders (A, B, D, E, and J) remain.

#### Level 4, Version A {.sokoban-level data-width=26 data-height=18}

The prize on this version is usually a bag of holding, with a 1
in 4 chance of being an amulet of reflection instead.

<!-- audit
2026-05-19:
- 18-boulder layout and all 19 solution steps verified against dat/soko1-1.lua.
- Player start at lua (1,1) = spoiler (2,2).
- 16 holes plus 1 rolling boulder at row 1: hole col 7, rolling boulder col 8, holes cols 9-23.
- Four chamber passages at lua row 3 col 7, row 6 col 8, row 9 col 5, row 13 col 7.
- Intermediate map after step 13 shows 8 holes filled (F, G, H, I, K, L, M, N).
- Level flags noteleport, sokoban, solidify, premapped (soko1-1.lua:7).
- Final remainder of 2 boulders (A and E) is exact.
- Prize odds: 75% bag of holding, 25% amulet of reflection (soko1-1.lua:102-111).
- "Next to the treasure zoo" chambers at spoiler (17,12) / (17,14) / (17,16); zoo region (18,10)-(22,16).
-->

```
            11111111112222222
   12345678901234567890123456
 1 ┌────────────────────────┐
 2 │@·····^→^^^^^^^^^^^^^^^·│
 3 │·······┌──────────────┐·│
 4 └┬─────·└────┐         │·│
 5  │···········│         │·│
 6  │·A·B·C·D·E·│         │·│
 7 ┌┴──────·────┤         │·│
 8 │···F·G··H·I·│         │·│
 9 │···J········│         │·│
10 └┬───·──────┬┘   ┌─────┤·│
11  │··K·L·M···│  ┌─┤·····│·│
12  │·····N····│  │·+·····│·│
13  │·O·P···Q·┌┘  ├─┤·····│·│
14 ┌┴─────·─┬─┘   │·+·····+·│
15 │··R·····│     ├─┤·····├─┘
16 │········│     │·+·····│
17 │···┌────┘     └─┤·····│
18 └───┘            └─────┘
```

1. Push A left one square.
2. Push B left one square.
3. Push C left one square.
4. Push E right one square.
5. Push D right one square.
6. Push G to (9,8), then up three squares, then left one
   square. Finish G.
7. Finish H and I like G.
8. Push J left two squares, to (3,9).
9. Finish F like G.
10. Push N right three squares, to (11,12).
11. Push L to (6,11), then up three squares. Finish L.
12. Finish M and K like L.
13. Push N left three squares, then up one square, to (8,11).
    Finish N like L.

The map now looks like this:

```
            11111111112222222
   12345678901234567890123456
 1 ┌────────────────────────┐
 2 │>·····@→·······^^^^^^^^·│
 3 │·······┌──────────────┐·│
 4 └┬─────·└────┐         │·│
 5  │···········│         │·│
 6  │A·B·C···D·E│         │·│
 7 ┌┴──────·────┤         │·│
 8 │············│         │·│
 9 │·J··········│         │·│
10 └┬───·──────┬┘   ┌─────┤·│
11  │··········│  ┌─┤·····│·│
12  │··········│  │·+·····│·│
13  │·O·P···Q·┌┘  ├─┤·····│·│
14 ┌┴─────·─┬─┘   │·+·····+·│
15 │··R·····│     ├─┤·····├─┘
16 │········│     │·+·····│
17 │···┌────┘     └─┤·····│
18 └───┘            └─────┘
```

14. Push R to (8,15), then up four squares. Finish R like L.
15. Push Q to (8,13), then down three squares, then left to
    (3,16). Push Q up one square. Finish Q like R.
16. Finish P and O like Q.
17. Push J to (6,9), then down three squares. Finish J like L.
18. Push C to (9,6), then down three squares. Finish C like J.
19. Finish B and D like C.

Two boulders (A and E) remain. The bag-or-amulet prize is in one
of the small chambers ((17,12), (17,14), or (17,16)) next to the
treasure zoo.

#### Level 4, Version B {.sokoban-level data-width=26 data-height=17}

The prize on this version is usually an amulet of reflection, with
a 1 in 4 chance of being a bag of holding instead.

<!-- audit
2026-05-19:
- prize odds: 25% bag of holding, 75% amulet of reflection (soko1-2.lua:105)
- 28-step solution simulates cleanly; final remainder boulder (13,7), sokoban prize (13,8) (soko1-2.lua)
- level flags noteleport, premapped, sokoban, solidify (soko1-2.lua:7); no hardfloor on prize level
- diagonal boulder pushes blocked (hack.c:441-448)
-->

```
            11111111112222222
   12345678901234567890123456
 1   ┌──────────────────────┐
 2   │··→^^^^^^^^^^^^^^^^^^·│
 3   │··┌─────────────────┐·│
 4 ┌─┴┐·│    ┌───┐        │·│
 5 │··│A└┐  ┌┘···│        │·│
 6 │·····├──┤·N··│        │·│
 7 │·BC··│··│··O·│        │·│
 8 └┐··DE│···PQ·┌┘        │·│
 9  │F··G···│R··│   ┌─────┤·│
10  │·HI·│··│··S│ ┌─┤·····│·│
11  │·J·K└──┤·T·│ │·+·····│·│
12  │·······│··┌┘ ├─┤·····│·│
13  └──┐·L··│·┌┘  │·+·····+·│
14     └┬─·─┘·│   ├─┤·····├─┘
15      │·M···│   │·+·····│
16      │@·│··│   └─┤·····│
17      └──┴──┘     └─────┘
```

1. Push M right three squares, then up four squares to (11, 11).
2. Push T up one square.
3. Push S up two squares.
4. Push Q up one square.
5. Push P left three squares to (8, 8).
6. Push G left two squares.
7. Push D up two squares, then left one square.
8. Finish A.
9. Push B up one square.
10. Push C right one square. Finish C.
11. Push B down one square.

The map now looks like this:

```
            11111111112222222
   12345678901234567890123456
 1   ┌──────────────────────┐
 2   │··→·^^^^^^^^^^^^^^^^··│
 3   │··┌─────────────────┐·│
 4 ┌─┴┐·│    ┌───┐        │·│
 5 │··│·└┐  ┌┘···│        │·│
 6 │·@D··├──┤·N··│        │·│
 7 │·B···│··│·QO·│        │·│
 8 └┐···E│P····S┌┘        │·│
 9  │FG·····│R··│   ┌─────┤·│
10  │·HI·│··│·T·│ ┌─┤·····│·│
11  │·J·K└──┤M··│ │·+·····│·│
12  │·······│··┌┘ ├─┤·····│·│
13  └──┐·L··│·┌┘  │·+·····+·│
14     └┬─·─┘·│   ├─┤·····├─┘
15      │·····│   │·+·····│
16      │>·│··│   └─┤·····│
17      └──┴──┘     └─────┘
```

12. Push D right one square. Finish D.
13. Push B right two squares. Finish B.
14. Finish I.
15. Push E down one square, then left one square. Finish E.
16. Push F up three squares, then right two squares. Finish F.

The map now looks like this:

```
            11111111112222222
   12345678901234567890123456
 1   ┌──────────────────────┐
 2   │·@→······^^^^^^^^^^^··│
 3   │··┌─────────────────┐·│
 4 ┌─┴┐·│    ┌───┐        │·│
 5 │··│·└┐  ┌┘···│        │·│
 6 │·····├──┤·N··│        │·│
 7 │·····│··│·QO·│        │·│
 8 └┐····│P····S┌┘        │·│
 9  │·G·····│R··│   ┌─────┤·│
10  │·H··│··│·T·│ ┌─┤·····│·│
11  │·J·K└──┤M··│ │·+·····│·│
12  │·······│··┌┘ ├─┤·····│·│
13  └──┐·L··│·┌┘  │·+·····+·│
14     └┬─·─┘·│   ├─┤·····├─┘
15      │·····│   │·+·····│
16      │>·│··│   └─┤·····│
17      └──┴──┘     └─────┘
```

17. Push G right one square. Finish G.
18. Finish H and J like G.
19. Push P down one square, then left three squares, to (5,9).
    Finish P.
20. Push K to (6,9), then left one square. Finish K.
21. Push L right one square, then up one square, then left two
    squares. Finish L like K.

The map now looks like this:

```
            11111111112222222
   12345678901234567890123456
 1   ┌──────────────────────┐
 2   │·@→············^^^^^··│
 3   │··┌─────────────────┐·│
 4 ┌─┴┐·│    ┌───┐        │·│
 5 │··│·└┐  ┌┘···│        │·│
 6 │·····├──┤·N··│        │·│
 7 │·····│··│·QO·│        │·│
 8 └┐····│·····S┌┘        │·│
 9  │·······│R··│   ┌─────┤·│
10  │····│··│·T·│ ┌─┤·····│·│
11  │····└──┤M··│ │·+·····│·│
12  │·······│··┌┘ ├─┤·····│·│
13  └──┐····│·┌┘  │·+·····+·│
14     └┬─·─┘·│   ├─┤·····├─┘
15      │·····│   │·+·····│
16      │>·│··│   └─┤·····│
17      └──┴──┘     └─────┘
```

22. Push T down one square.
23. Push R to (11,8), then left three squares. Finish R like P.
24. Finish M like R.
25. Push T left one square. Finish T like R.
26. Push N right one square.
27. Push Q down to (12,9), then left one square. Finish Q
    like R.
28. Push N left one square. Finish N like Q.

Two boulders (O and S) remain. The amulet-or-bag prize is
in one of the small chambers ((17,11), (17,13), or (17,15)) next
to the treasure zoo.

---

<!-- 2026-12-27 revision: Safety and sequence review against NetHack 5.0. See data/field-notes.md for source checks. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: dat/soko4-*.lua and soko1-*.lua, zap.c, pickup.c. Prize and bag hazards. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: pickup.c mbag_explodes. At depths zero and one the explosion is certain. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: tools/kit_access.py, 383 ascended and 571 near-ascended final inventories, including container contents. 378 of 381 with a bag of holding had a blessed one. -->
