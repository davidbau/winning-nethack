# Crowds: where strong players stand when several monsters come at once

Made by `tools/crowds_scan.py` (scan on quadro from the rescan of `tools/crowds_rescan.py`; analysis in `tools/crowds_analysis.py`). Definitions are in the `tools/crowds_scan.py` docstring.

- strong: 868 pieces, 186 accounts, 3804 crowd moments; ordinary: 515 pieces, 186 accounts, 923 crowd moments. Observed turns: 3005047 strong, 2582129 ordinary. Crowds per 1,000 observed turns: 1.27 strong, 0.36 ordinary.


## Findings

Crowd = 3 or more hostile letters within 2 squares of the hero at a screen where the game waits for a key; the first 30 turns are measured. After dropping the elemental planes: 3,804 strong crowds (868 pieces, 186 accounts) and 923 ordinary crowds (515 pieces, 186 accounts). Intervals are 5th to 95th percentile over account resamples; "NOT DIFFERENT" means they overlap. Stand square tables are first because the main question is where the hero decides to fight.

1. Where the hero stands (table 1): doorways and the room squares beside them hold 42% of strong stands and 39% of ordinary stands (NOT DIFFERENT). Room wall or corner 14% and 14%. Open room floor 22% and 17% (strong higher). A cave level (Mines-like, no rooms) 15% and 14%. Corridors hold 3% of strong stands and 7% of ordinary stands (strong lower); no corridor class other than a junction (2.1% and 4.9%) has even 1% of stands. Nobody in either group hunts for a corridor in a crowd.
2. Open squares, not labels, limit attackers (source checks: monsters and the hero attack diagonally through doorways). A stand with 2 or fewer open squares is 7.0% of strong stands and 4.2% of ordinary stands (strong higher); the mean is 5.5 and 5.65 open squares (NOT DIFFERENT). Strong players are at a choke point when the crowd appears in 7.2% of crowds against 3.3%, and 4.9% against 2.3% reach one afterwards, but 93% of strong stands still have 3 or more open squares.
3. Whether the hero moves (table 2): 54.5% of strong crowds and 69.9% of ordinary crowds never see the hero change square (strong lower). Strong players move 1 to 4 squares before the stand in 25% of crowds against 15%, and 5 or more in 5.4% against 1.0%. When the stand is elsewhere it is toward the monsters in 69% of strong cases and 61% of ordinary cases, away in 25% and 32% (NOT DIFFERENT); the median stand is 1 square from the start, reached in 2 turns.
4. Escape route: strong players stand on or beside the stairs in 4.0% of crowds, ordinary players in 10.0% (strong lower). 72% of ordinary stands on the stairs end by taking them, 44% of strong ones (strong lower; 79 and 54 crowds). 4.0% of strong crowds and 8.7% of ordinary crowds end in stair use. Stairs are a retreat chosen by hurt ordinary players more than a planned stand.
5. Outcome by stand square: inside a cohort the class barely matters. Strong crowds bottom out at 0.84 to 0.89 of max HP at doorways, room squares, walls, open floor, caves and corridor junctions; ordinary at 0.71 to 0.73 for the same (0.79 at junctions). The exceptions are stairs (0.72 strong, 0.49 ordinary) and room corners (0.75, 0.59), squares chosen when the fight is already going badly (small n for corners). Deaths within 50 turns: 0.6% to 1.8% for strong stands at doorways, room squares and walls; 4% to 8% for ordinary.
6. Moving against staying: strong players who move to a stand end with the same minimum HP as comparable stayers (-0.004, interval -0.025 to 0.011) and 1.2 points fewer deaths; ordinary movers end 0.13 lower with 7 points more deaths, because they move after they are hurt (selection, not an effect of the squares). By stand class the strong rows are all inside their intervals of zero except stairs and room corners (lower: chosen in trouble) and a doorway (-0.026, interval touching 0).
7. Cohort gap that does not depend on position: strong crowds are bigger (3.7 monsters at the start against 3.35) and longer, yet reach a higher minimum HP (0.85 against 0.71) and die less (1.7% against 5.1% within 50 turns) at every stage: Dlvl 1-4 0.82 against 0.72, Dlvl 5-9 0.85 against 0.74, Dlvl 10+ 0.85 against 0.60. They kill 4.2 monsters per crowd against 2.1.
8. By monster group (table in stage and group sections; small cells flagged): the stand-square mix is NOT DIFFERENT for jackals, gnome/dwarf/orc packs, killer bees, giant beetles, zombies and werecreatures, except that strong players stand on open floor more against werecreatures (29% against 11%) and the "other" group has fewer corridor stands (2.1% against 6.5%). Minimum HP is higher for strong players against gnome/dwarf/orc packs, killer bees, zombies, werecreatures, soldier ants and soldiers; jackals and giant beetles are NOT DIFFERENT. The hero never moves in 39% of strong killer bee crowds and 37% of beetle crowds against 71% and 90% for ordinary (strong lower); soldier ant and soldier ordinary cells have 4 to 11 crowds.
9. By stage: at Dlvl 1-4 strong and ordinary stand squares are NOT DIFFERENT except more strong stands on open floor (24% against 13%) and fewer in corridors; at Dlvl 5-9 NOT DIFFERENT in every class; at Dlvl 10+ strong stand in doorways more (25% against 13%), beside or on stairs less (3.6% against 20%) and at squares with fewer open squares (5.4 against 6.3).
10. Fight or flee by HP band (table 10; decisions with an engaged monster next to the hero). Crowd against single monster, same cohort: above 2/3 HP the strong hero flees 13.6% of crowd decisions against 9.0% for single monsters, at 1/3 to 2/3 it flees 19.1% against 13.8% and fights 56% against 71%; ordinary players fight less and flee more in a crowd at the top two bands (fight 66% against 76% and 56% against 71%, flee 17.6% against 9.2% and 24% against 17%). At or below 1/3 HP flee rates are the same in a crowd and against one monster in both cohorts (strong 30% and 32%, ordinary 39% and 37%). Strong against ordinary: no difference in a crowd at any band except fleeing at full health (13.6% against 17.6%, strong lower); against single monsters ordinary players fight more at full health (76% against 66%) and nothing else differs.
11. First 3 turns (decision inferred from the next screen; no keys in the recordings): stand and melee 57% strong, 53% ordinary (NOT DIFFERENT); step away or to fewer open squares 22% and 19% (NOT DIFFERENT); wand, scroll, potion or spell 16% and 14% (NOT DIFFERENT); throw or fire 0.9% and 3.8%, stairs 2.7% and 6.8%, Elbereth 0.6% and 2.3%, prayer 0.2% and 0.8% (strong lower for all four). Strong players zap wands in 9.6% of crowds against 5.7% and see a fire, cold, lightning or death ray in 8.8% against 1.6% (strong higher); sleep rays 1.3% and 0.8%, read scrolls 2.5% and 2.2%, spells 10% and 12%, first attack ranged 12% and 14% (NOT DIFFERENT). A pet is within 2 squares in 8% of strong crowds and 21% of ordinary ones.
12. Best tactic: none beats standing and fighting. With stage, start HP band and monster group held fixed, stepping away (or to fewer open squares) is no different from standing and meleeing in minimum HP (+0.00 to +0.01) or deaths; wand, scroll, potion or spell is 0.02 to 0.04 lower; throw or fire 0.02 to 0.08 lower; Elbereth 0.23 to 0.33 lower; stairs 0.15 lower with 4.6 points more deaths; prayer 0.34 to 0.66 lower. This is selection: those tactics are used when the crowd is already winning (prayer starts at 0.50 HP and 31% at or below 1/3; Elbereth at 0.72), and holding the three controls fixed does not remove it. The honest reading: what strong players do in the first 3 turns differs from ordinary play by using fewer escapes, not by a better opening.
13. Unseen targets: 2.1% of strong melee attacks and 1.8% of ordinary ones are on a monster the hero cannot see (NOT DIFFERENT); 11.1% and 11.2% of thrown or fired volleys are at an unseen target (blind 3.1% and 2.1%, result naming "it" 3.0% and 2.5%, no monster letter on screen 6.2% and 7.5%; all NOT DIFFERENT), and 15.7% and 16.9% of those unseen volleys are fired from a corridor square (NOT DIFFERENT). Per 1,000 observed turns strong players attack unseen monsters in melee 2.1 times against 0.9 (strong higher), a rate difference from fighting more, not a different share.
14. Elbereth: 1,883 strong and 1,805 ordinary engravings; 77% and 73% are made with no engaged hostile within 2 squares (resting or precaution), 20% and 25% in a fight with 1 to 2 monsters near, 2.7% and 1.6% in a crowd (51 and 28 engravings). In a crowd the median HP fraction is 0.56 strong and 0.51 ordinary, quartiles 0.30 to 0.79 and 0.24 to 0.74 (NOT DIFFERENT), the median absolute HP 46 and 26 (differ), 3 and 2 monsters adjacent, 6 and 4.5 turns into the fight. In a fight with 1 to 2 monsters near the median is 0.75 and 0.61 of max HP (NOT DIFFERENT). After a crowd engraving the hero attacked within 10 turns in 67% (strong) and 32% (ordinary), which erases it in this source (strong higher); 10% and 7% died within 50 turns (NOT DIFFERENT). @ or H is among the adjacent letters in 22% and 11% of crowd engravings; humans ignore Elbereth (monmove.c:259-261) and in the H class only minotaurs do (monmove.c:301); this source has no scuff when a monster flees.

## Tables

### Crowds: stand square class (share of crowds with at least one attack)

| stand square | strong % | ordinary % | verdict |
|---|---|---|---|
| cave level | 14.7 (12.9 to 16.9); n=3500 | 13.5 (11.1 to 15.6); n=768 | NOT DIFFERENT |
| stairs | 2.3 (1.4 to 3.1); n=3500 | 7.0 (4.0 to 10.5); n=768 | strong lower |
| next to stairs | 1.7 (1.4 to 2.1); n=3500 | 3.0 (1.9 to 4.2); n=768 | NOT DIFFERENT |
| doorway | 24.0 (21.4 to 26.3); n=3500 | 21.4 (18.8 to 24.6); n=768 | NOT DIFFERENT |
| room next to doorway | 17.9 (16.4 to 19.2); n=3500 | 17.2 (14.2 to 21.0); n=768 | NOT DIFFERENT |
| corridor next to opening | 0.3 (0.1 to 0.4); n=3500 | 1.2 (0.5 to 1.8); n=768 | strong lower |
| room corner | 0.9 (0.6 to 1.3); n=3500 | 0.9 (0.4 to 1.5); n=768 | NOT DIFFERENT |
| room wall | 13.2 (11.5 to 15.0); n=3500 | 13.2 (10.5 to 15.7); n=768 | NOT DIFFERENT |
| room open floor | 22.3 (20.3 to 24.5); n=3500 | 16.9 (13.9 to 19.7); n=768 | strong higher |
| corridor dead end | 0.0 (0.0 to 0.1); n=3500 | 0.0 (0.0 to 0.0); n=768 | NOT DIFFERENT |
| corridor straight | 0.4 (0.3 to 0.6); n=3500 | 0.4 (0.1 to 0.8); n=768 | NOT DIFFERENT |
| corridor bend | 0.3 (0.1 to 0.4); n=3500 | 0.4 (0.1 to 0.8); n=768 | NOT DIFFERENT |
| corridor junction | 2.1 (1.6 to 2.7); n=3500 | 4.9 (3.7 to 6.6); n=768 | strong lower |
| **any corridor class** | 3.1 (2.5 to 3.8); n=3500 | 6.9 (5.2 to 8.8); n=768 | strong lower |
| **doorway or room next to doorway** | 41.8 (38.5 to 44.4); n=3500 | 38.5 (35.2 to 43.3); n=768 | NOT DIFFERENT |
| **stairs or next to stairs** | 4.0 (3.1 to 5.0); n=3500 | 10.0 (7.0 to 13.8); n=768 | strong lower |
| **room wall or corner** | 14.1 (12.2 to 16.3); n=3500 | 14.1 (11.0 to 16.3); n=768 | NOT DIFFERENT |

Open squares around the stand square (crowds):

| open of 8 | strong % | ordinary % | verdict |
|---|---|---|---|
| 2 or fewer open squares | 7.0 (5.9 to 8.1); n=3500 | 4.2 (2.6 to 5.8); n=768 | strong higher |
| 3 | 13.3 (11.4 to 15.0); n=3500 | 10.7 (8.9 to 12.5); n=768 | NOT DIFFERENT |
| 4 to 5 | 30.0 (27.6 to 32.5); n=3500 | 36.5 (32.8 to 39.9); n=768 | strong lower |
| 6 to 8 | 49.7 (47.0 to 52.0); n=3500 | 48.7 (44.4 to 52.9); n=768 | NOT DIFFERENT |
| mean open squares | 5.5 (5.39 to 5.61); n=3500 | 5.65 (5.51 to 5.79); n=768 | NOT DIFFERENT |

### Crowds: how far the hero went to stand

|  | strong | ordinary | verdict |
|---|---|---|---|
| never moved (stood where the crowd found them) | 54.5 (52.8 to 56.4); n=3804 | 69.9 (66.9 to 72.3); n=923 | strong lower |
| moved, stand square 0 moves from start (stand = start square) | 12.4 (11.1 to 13.7); n=3804 | 8.1 (6.8 to 9.5); n=923 | strong higher |
| stand 1 to 4 moves from the start | 25.0 (23.9 to 26.2); n=3804 | 15.1 (12.5 to 17.3); n=923 | strong higher |
| walked 5 or more moves to the stand | 5.4 (4.7 to 6.3); n=3804 | 1.0 (0.5 to 1.5); n=923 | strong higher |
| of crowds with a stand elsewhere: stand is toward the monsters | 69.1 (67.0 to 71.2); n=1158 | 60.8 (51.6 to 68.7); n=148 | NOT DIFFERENT |
| of crowds with a stand elsewhere: stand is away the monsters | 25.2 (22.8 to 27.5); n=1158 | 32.4 (26.3 to 40.7); n=148 | NOT DIFFERENT |
| of crowds with a stand elsewhere: stand is sideways the monsters | 5.7 (4.4 to 7.2); n=1158 | 6.8 (3.2 to 11.1); n=148 | NOT DIFFERENT |
| moves to the stand, median | 2.0 (1.0 to 2.0); n=1158 | 1.0 (1.0 to 1.0); n=148 | NOT DIFFERENT |
| turns to the first attack at the stand, median | 2.0 (2.0 to 3.0); n=1158 | 2.0 (1.0 to 2.0); n=148 | NOT DIFFERENT |
| distance of stand from start, median (squares) | 1.0 (1.0 to 1.0); n=1158 | 1.0 (1.0 to 1.0); n=148 | NOT DIFFERENT |

### Escape route: stands on stairs

|  | strong % | ordinary % | verdict |
|---|---|---|---|
| stand on stairs (share of crowds with a stand) | 2.3 (1.6 to 3.1); n=3500 | 7.0 (4.5 to 10.2); n=768 | strong lower |
|   of those: crowd ends in stair use | 44.3 (35.4 to 52.9); n=79 | 72.2 (55.7 to 84.0); n=54 | strong lower |
| stand next to stairs (share of crowds with a stand) | 1.7 (1.4 to 2.1); n=3500 | 3.0 (1.9 to 4.3); n=768 | NOT DIFFERENT |
|   of those: crowd ends in stair use | 21.7 (15.1 to 28.0); n=60 | 13.0 (3.8 to 27.3); n=23 | NOT DIFFERENT |
| stand on or next to stairs (share of crowds with a stand) | 4.0 (3.1 to 4.9); n=3500 | 10.0 (6.8 to 13.9); n=768 | strong lower |
|   of those: crowd ends in stair use | 34.5 (28.6 to 41.4); n=139 | 54.5 (38.2 to 67.9); n=77 | NOT DIFFERENT |
| any crowd ends in stair use | 4.0 (3.4 to 5.0); n=3804 | 8.7 (5.4 to 12.3); n=923 | strong lower |

### Position at the start of the crowd, moves into each class, and position at decisions

"moved into" = share of crowds in which the hero stood on a square of that class other than the starting square at some later sample.

| position | at start: strong % | ordinary % | verdict | moved into: strong % | ordinary % | verdict | decisions: strong % | ordinary % | verdict |
|---|---|---|---|---|---|---|---|---|---|
| cave level | 15.0 (13.1 to 17.0); n=3804 | 13.7 (11.4 to 15.9); n=923 | NOT DIFFERENT | 6.2 (5.1 to 7.4); n=3804 | 3.8 (2.8 to 4.8); n=923 | strong higher | 14.3 (11.2 to 17.4); n=3804 | 12.6 (9.8 to 15.1); n=923 | NOT DIFFERENT |
| stairs | 2.3 (1.6 to 3.0); n=3804 | 6.4 (3.5 to 9.4); n=923 | strong lower | 0.9 (0.6 to 1.3); n=3804 | 1.4 (0.8 to 2.1); n=923 | NOT DIFFERENT | 2.8 (1.6 to 4.2); n=3804 | 7.1 (3.7 to 11.1); n=923 | NOT DIFFERENT |
| next to stairs | 1.6 (1.3 to 1.9); n=3804 | 3.3 (2.2 to 4.5); n=923 | strong lower | 1.8 (1.5 to 2.2); n=3804 | 1.4 (0.8 to 2.2); n=923 | NOT DIFFERENT | 1.2 (1.0 to 1.4); n=3804 | 2.3 (1.6 to 3.1); n=923 | strong lower |
| doorway | 27.1 (24.6 to 29.5); n=3804 | 22.0 (19.7 to 24.5); n=923 | strong higher | 12.0 (10.6 to 13.3); n=3804 | 6.9 (5.5 to 8.7); n=923 | strong higher | 23.2 (20.0 to 26.3); n=3804 | 21.2 (18.6 to 24.2); n=923 | NOT DIFFERENT |
| room next to doorway | 16.2 (14.7 to 17.5); n=3804 | 16.9 (14.5 to 19.8); n=923 | NOT DIFFERENT | 19.4 (17.3 to 21.3); n=3804 | 10.9 (9.2 to 13.2); n=923 | strong higher | 18.5 (16.6 to 20.6); n=3804 | 16.1 (13.2 to 19.9); n=923 | NOT DIFFERENT |
| corridor next to opening | 0.3 (0.2 to 0.6); n=3804 | 1.2 (0.7 to 1.9); n=923 | strong lower | 0.8 (0.5 to 1.2); n=3804 | 1.1 (0.5 to 1.6); n=923 | NOT DIFFERENT | 0.2 (0.1 to 0.3); n=3804 | 0.9 (0.5 to 1.5); n=923 | strong lower |
| room corner | 0.8 (0.6 to 1.1); n=3804 | 0.8 (0.4 to 1.1); n=923 | NOT DIFFERENT | 2.8 (2.3 to 3.2); n=3804 | 0.4 (0.0 to 1.0); n=923 | strong higher | 1.1 (0.8 to 1.5); n=3804 | 1.0 (0.5 to 1.6); n=923 | NOT DIFFERENT |
| room wall | 12.6 (11.3 to 14.0); n=3804 | 12.2 (9.8 to 14.4); n=923 | NOT DIFFERENT | 14.4 (13.1 to 15.5); n=3804 | 7.2 (5.6 to 8.4); n=923 | strong higher | 12.8 (11.8 to 14.1); n=3804 | 13.5 (10.6 to 16.1); n=923 | NOT DIFFERENT |
| room open floor | 21.3 (19.8 to 23.5); n=3804 | 18.4 (15.7 to 21.2); n=923 | NOT DIFFERENT | 18.9 (17.1 to 20.8); n=3804 | 9.6 (7.8 to 12.0); n=923 | strong higher | 23.5 (21.7 to 25.7); n=3804 | 19.7 (16.4 to 22.4); n=923 | NOT DIFFERENT |
| corridor dead end | 0.0 (0.0 to 0.0); n=3804 | 0.1 (0.0 to 0.3); n=923 | NOT DIFFERENT | 0.1 (0.0 to 0.2); n=3804 | 0.0 (0.0 to 0.0); n=923 | strong higher | 0.0 (0.0 to 0.0); n=3804 | 0.0 (0.0 to 0.0); n=923 | NOT DIFFERENT |
| corridor straight | 0.5 (0.3 to 0.7); n=3804 | 0.4 (0.1 to 0.8); n=923 | NOT DIFFERENT | 0.4 (0.2 to 0.6); n=3804 | 0.2 (0.0 to 0.5); n=923 | NOT DIFFERENT | 0.3 (0.2 to 0.4); n=3804 | 0.4 (0.2 to 0.7); n=923 | NOT DIFFERENT |
| corridor bend | 0.2 (0.1 to 0.3); n=3804 | 0.3 (0.1 to 0.7); n=923 | NOT DIFFERENT | 0.3 (0.2 to 0.5); n=3804 | 0.1 (0.0 to 0.3); n=923 | NOT DIFFERENT | 0.2 (0.1 to 0.4); n=3804 | 0.3 (0.0 to 0.7); n=923 | NOT DIFFERENT |
| corridor junction | 2.1 (1.7 to 2.5); n=3804 | 4.3 (3.1 to 6.0); n=923 | strong lower | 1.4 (1.1 to 1.8); n=3804 | 1.3 (0.7 to 2.0); n=923 | NOT DIFFERENT | 2.0 (1.4 to 2.8); n=3804 | 4.9 (3.1 to 6.9); n=923 | strong lower |

Mean open squares around the hero:

|  | strong | ordinary | verdict |
|---|---|---|---|
| open squares at the start | 5.48 (5.39 to 5.57); n=3804 | 5.73 (5.58 to 5.89); n=923 | strong lower |
| open squares at the stand | 5.5 (5.4 to 5.59); n=3500 | 5.65 (5.5 to 5.81); n=768 | NOT DIFFERENT |
| fewest open squares reached in the crowd | 5.01 (4.92 to 5.09); n=3804 | 5.43 (5.26 to 5.6); n=923 | strong lower |

### Outcome by stand square class (pooled over stage; see the stage-controlled table below)

| cohort | stand square | crowds | minimum HP fraction, mean | hero kills per crowd | died within 50 turns % | cleared % | left level % |
|---|---|---|---|---|---|---|---|
| strong | cave level | 514 | 0.84 (0.82 to 0.87); n=514 | 3.65 (3.21 to 4.09); n=514 | 2.5 (1.2 to 4.4); n=514 | 1.9 (1.0 to 3.0); n=514 | 3.3 (2.0 to 4.7); n=514 |
| strong | stairs | 79 | 0.72 (0.67 to 0.78); n=79 | 3.16 (2.52 to 3.72); n=79 | 3.8 (0.0 to 7.7); n=79 | 2.5 (0.0 to 5.8); n=79 | 44.3 (35.9 to 51.8); n=79 |
| strong | next to stairs | 60 | 0.85 (0.81 to 0.9); n=60 | 2.67 (2.29 to 3.1); n=60 | 0.0 (0.0 to 0.0); n=60 | 6.7 (1.7 to 12.3); n=60 | 23.3 (15.5 to 30.6); n=60 |
| strong | doorway | 839 | 0.85 (0.82 to 0.87); n=839 | 5.12 (4.53 to 5.62); n=839 | 0.6 (0.1 to 1.2); n=839 | 2.3 (1.4 to 3.0); n=839 | 1.4 (0.8 to 2.4); n=839 |
| strong | room next to doorway | 625 | 0.86 (0.83 to 0.88); n=625 | 5.11 (4.55 to 5.61); n=625 | 1.6 (0.8 to 3.0); n=625 | 2.2 (1.2 to 3.7); n=625 | 2.4 (1.3 to 3.7); n=625 |
| strong | corridor next to opening | 9 | 0.83 (0.64 to 0.95); n=9 | 3.67 (2.67 to 5.01); n=9 | 0.0 (0.0 to 0.0); n=9 | 0.0 (0.0 to 0.0); n=9 | 0.0 (0.0 to 0.0); n=9 |
| strong | room corner | 32 | 0.75 (0.68 to 0.85); n=32 | 3.75 (2.85 to 4.49); n=32 | 0.0 (0.0 to 0.0); n=32 | 6.2 (0.0 to 12.1); n=32 | 0.0 (0.0 to 0.0); n=32 |
| strong | room wall | 461 | 0.86 (0.84 to 0.88); n=461 | 4.75 (4.3 to 5.29); n=461 | 1.3 (0.6 to 2.4); n=461 | 4.1 (2.1 to 6.8); n=461 | 3.9 (2.5 to 5.1); n=461 |
| strong | room open floor | 782 | 0.86 (0.84 to 0.88); n=782 | 4.01 (3.65 to 4.33); n=782 | 1.8 (0.9 to 2.9); n=782 | 2.7 (1.6 to 3.5); n=782 | 5.6 (4.3 to 7.4); n=782 |
| strong | corridor dead end | 1 | 0.87 (n=1) | 2.0 (n=1) | 100.0 (n=1) | 0.0 (n=1) | 0.0 (n=1) |
| strong | corridor straight | 15 | 0.83 (0.7 to 0.92); n=15 | 3.33 (2.33 to 4.47); n=15 | 0.0 (0.0 to 0.0); n=15 | 6.7 (0.0 to 21.4); n=15 | 0.0 (0.0 to 0.0); n=15 |
| strong | corridor bend | 9 | 0.59 (0.36 to 0.83); n=9 | 4.33 (2.43 to 5.82); n=9 | 0.0 (0.0 to 0.0); n=9 | 11.1 (0.0 to 30.0); n=9 | 0.0 (0.0 to 0.0); n=9 |
| strong | corridor junction | 74 | 0.89 (0.86 to 0.91); n=74 | 4.27 (3.33 to 5.13); n=74 | 1.4 (0.0 to 4.2); n=74 | 4.1 (1.0 to 7.6); n=74 | 1.4 (0.0 to 3.7); n=74 |
| strong | no attack made | 304 | 0.83 (0.8 to 0.86); n=304 | 0.49 (0.37 to 0.62); n=304 | 3.6 (1.9 to 6.1); n=304 | 2.3 (0.4 to 4.1); n=304 | 13.2 (9.5 to 17.7); n=304 |
| ordinary | cave level | 104 | 0.72 (0.68 to 0.76); n=104 | 2.14 (1.83 to 2.43); n=104 | 3.8 (1.1 to 6.8); n=104 | 0.0 (0.0 to 0.0); n=104 | 3.8 (1.2 to 6.8); n=104 |
| ordinary | stairs | 54 | 0.49 (0.38 to 0.59); n=54 | 1.74 (1.11 to 2.44); n=54 | 7.4 (2.6 to 12.5); n=54 | 0.0 (0.0 to 0.0); n=54 | 75.9 (64.0 to 85.2); n=54 |
| ordinary | next to stairs | 23 | 0.73 (0.64 to 0.82); n=23 | 2.26 (1.7 to 2.84); n=23 | 4.3 (0.0 to 10.7); n=23 | 0.0 (0.0 to 0.0); n=23 | 13.0 (4.0 to 26.3); n=23 |
| ordinary | doorway | 164 | 0.73 (0.7 to 0.76); n=164 | 2.83 (2.39 to 3.47); n=164 | 7.9 (3.9 to 12.0); n=164 | 2.4 (0.6 to 5.0); n=164 | 0.6 (0.0 to 1.7); n=164 |
| ordinary | room next to doorway | 132 | 0.71 (0.67 to 0.76); n=132 | 2.58 (2.2 to 2.98); n=132 | 4.5 (1.8 to 7.7); n=132 | 7.6 (4.1 to 11.1); n=132 | 3.8 (1.4 to 6.5); n=132 |
| ordinary | corridor next to opening | 9 | 0.82 (0.65 to 0.95); n=9 | 2.11 (1.57 to 2.5); n=9 | 0.0 (0.0 to 0.0); n=9 | 11.1 (0.0 to 33.3); n=9 | 0.0 (0.0 to 0.0); n=9 |
| ordinary | room corner | 7 | 0.59 (0.39 to 0.76); n=7 | 2.57 (1.0 to 4.58); n=7 | 0.0 (0.0 to 0.0); n=7 | 0.0 (0.0 to 0.0); n=7 | 0.0 (0.0 to 0.0); n=7 |
| ordinary | room wall | 101 | 0.73 (0.68 to 0.77); n=101 | 2.05 (1.74 to 2.31); n=101 | 5.0 (2.1 to 9.1); n=101 | 3.0 (0.8 to 6.5); n=101 | 5.9 (0.0 to 15.9); n=101 |
| ordinary | room open floor | 130 | 0.73 (0.69 to 0.77); n=130 | 2.54 (2.23 to 2.83); n=130 | 5.4 (2.6 to 8.4); n=130 | 0.8 (0.0 to 2.3); n=130 | 3.8 (1.3 to 6.7); n=130 |
| ordinary | corridor dead end | 0 | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) |
| ordinary | corridor straight | 3 | 0.79 (0.76 to 0.84); n=3 | 2.67 (2.33 to 3.0); n=3 | 0.0 (0.0 to 0.0); n=3 | 0.0 (0.0 to 0.0); n=3 | 0.0 (0.0 to 0.0); n=3 |
| ordinary | corridor bend | 3 | 0.85 (0.72 to 0.98); n=3 | 4.33 (3.33 to 5.33); n=3 | 0.0 (0.0 to 0.0); n=3 | 0.0 (0.0 to 0.0); n=3 | 0.0 (0.0 to 0.0); n=3 |
| ordinary | corridor junction | 38 | 0.79 (0.72 to 0.85); n=38 | 1.79 (1.43 to 2.19); n=38 | 5.3 (0.0 to 11.9); n=38 | 7.9 (2.3 to 16.7); n=38 | 0.0 (0.0 to 0.0); n=38 |
| ordinary | no attack made | 155 | 0.72 (0.68 to 0.76); n=155 | 0.35 (0.27 to 0.45); n=155 | 3.2 (1.1 to 5.6); n=155 | 1.3 (0.0 to 3.3); n=155 | 13.5 (9.3 to 18.6); n=155 |

### Moving to a stand square against staying put

For each crowd where the hero moved and then stood at a square: its minimum HP fraction and death rate minus the mean of crowds where the hero never moved from a square of the same class as this crowd's starting square, same stage (stayer groups of 5 or more). This is where the hero would have fought had they stayed, estimated from other crowds. Selection caveat in the caveats section.

| cohort | stand square reached | moved crowds | min HP fraction minus stayers (mean) | death within 50 turns minus stayers (mean) |
|---|---|---|---|---|
| strong | cave level | 209 | 0.006 (-0.026 to 0.032); n=209 | -0.013 (-0.03 to 0.012); n=209 |
| strong | stairs | 25 | -0.137 (-0.241 to -0.023); n=25 | 0.036 (-0.042 to 0.117); n=25 |
| strong | next to stairs | 29 | 0.026 (-0.024 to 0.083); n=29 | -0.031 (-0.043 to -0.023); n=29 |
| strong | doorway | 349 | -0.024 (-0.055 to 0.002); n=349 | -0.009 (-0.015 to -0.002); n=349 |
| strong | room next to doorway | 327 | -0.004 (-0.033 to 0.017); n=327 | -0.007 (-0.016 to 0.004); n=327 |
| strong | corridor next to opening | 4 | 0.03 (-0.431 to 0.192); n=4 | -0.008 (-0.011 to -0.007); n=4 |
| strong | room corner | 13 | -0.172 (-0.281 to -0.056); n=13 | -0.02 (-0.025 to -0.013); n=13 |
| strong | room wall | 223 | 0.003 (-0.019 to 0.024); n=223 | -0.019 (-0.028 to -0.007); n=223 |
| strong | room open floor | 407 | 0.016 (-0.01 to 0.039); n=407 | -0.018 (-0.026 to -0.008); n=407 |
| strong | corridor dead end | 1 | -0.052 (n=1) | 1.0 (n=1) |
| strong | corridor straight | 5 | -0.156 (-0.349 to -0.009); n=5 | -0.011 (-0.021 to -0.003); n=5 |
| strong | corridor bend | 4 | -0.167 (-0.55 to 0.062); n=4 | -0.026 (-0.035 to -0.012); n=4 |
| strong | corridor junction | 25 | 0.021 (-0.026 to 0.062); n=25 | -0.03 (-0.037 to -0.023); n=25 |
| strong | ALL | 1621 | -0.004 (-0.025 to 0.011); n=1621 | -0.012 (-0.017 to -0.005); n=1621 |
| ordinary | cave level | 24 | -0.132 (-0.211 to -0.034); n=24 | 0.062 (-0.018 to 0.146); n=24 |
| ordinary | stairs | 9 | -0.121 (-0.23 to -0.027); n=9 | -0.027 (-0.047 to -0.011); n=9 |
| ordinary | next to stairs | 3 | -0.207 (-0.425 to 0.011); n=3 | -0.02 (-0.036 to -0.004); n=3 |
| ordinary | doorway | 47 | -0.168 (-0.229 to -0.101); n=47 | 0.129 (0.024 to 0.235); n=47 |
| ordinary | room next to doorway | 47 | -0.107 (-0.179 to -0.036); n=47 | 0.072 (0.019 to 0.128); n=47 |
| ordinary | corridor next to opening | 3 | -0.064 (-0.325 to 0.196); n=3 | -0.005 (-0.016 to 0.0); n=3 |
| ordinary | room corner | 2 | -0.187 (n=2) | -0.006 (n=2) |
| ordinary | room wall | 29 | -0.113 (-0.218 to -0.007); n=29 | 0.091 (0.016 to 0.204); n=29 |
| ordinary | room open floor | 46 | -0.142 (-0.256 to -0.077); n=46 | 0.07 (0.01 to 0.136); n=46 |
| ordinary | corridor junction | 9 | -0.037 (-0.203 to 0.114); n=9 | -0.055 (-0.067 to -0.043); n=9 |
| ordinary | ALL | 219 | -0.13 (-0.162 to -0.095); n=219 | 0.073 (0.042 to 0.108); n=219 |

### Stand square by stage (strong / ordinary, %; "(strong higher/lower)" marks non-overlapping intervals)

| stage | crowds s/o | corridor | doorway | stairs or next | room wall or corner | room open floor | room next to doorway | open squares at stand | never moved | min HP fraction | died in 50 turns |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dlvl 1-4 | 220 / 341 | 4.1 / 10.5 (strong lower) | 20.5 / 23.1  | 6.2 / 11.2  | 16.4 / 13.7  | 23.6 / 12.3 (strong higher) | 14.9 / 14.1  | 5.6 / 5.22  | 68.2 / 70.4  | 0.82 / 0.72 (strong higher) | 0.0 / 0.05 (strong lower) |
| Dlvl 5-9 | 600 / 460 | 5.3 / 5.2  | 19.3 / 22.4  | 4.4 / 5.7  | 14.7 / 13.9  | 27.9 / 19.8  | 18.3 / 20.6  | 6.0 / 5.79  | 63.2 / 68.3  | 0.85 / 0.74 (strong higher) | 0.0 / 0.04 (strong lower) |
| Dlvl 10+ | 2984 / 122 | 2.6 / 3.9  | 25.1 / 12.6 (strong higher) | 3.7 / 23.3 (strong lower) | 13.8 / 15.5  | 21.2 / 18.4  | 18.0 / 12.6  | 5.39 / 6.33 (strong lower) | 51.7 / 74.6 (strong lower) | 0.85 / 0.6 (strong higher) | 0.02 / 0.1 (strong lower) |

### Stand square by monster group (strong / ordinary, %; "(strong higher/lower)" marks non-overlapping intervals)

| monster group | crowds s/o | corridor | doorway | stairs or next | room wall or corner | room open floor | room next to doorway | open squares at stand | never moved | min HP fraction | died in 50 turns |
|---|---|---|---|---|---|---|---|---|---|---|---|
| jackal | 47 / 90 | 9.1 / 8.5  | 27.3 / 36.6  | 9.1 / 8.5  | 15.9 / 15.5  | 22.7 / 9.9  | 6.8 / 11.3  | 5.59 / 5.1  | 70.2 / 74.4  | 0.84 / 0.78  | 0.0 / 0.02  |
| gnome/dwarf/orc pack | 417 / 335 | 4.7 / 4.2  | 16.6 / 14.0  | 5.7 / 13.0  | 14.0 / 11.6  | 24.2 / 16.8  | 20.0 / 16.1  | 6.03 / 6.04  | 63.8 / 73.4 (strong lower) | 0.82 / 0.71 (strong higher) | 0.01 / 0.02  |
| soldier ant | 156 / 11 | 0.0 / 0.0  | 29.1 / 18.2  | 0.7 / 0.0  | 10.6 / 0.0 (strong higher) | 31.8 / 45.5  | 14.6 / 27.3  | 5.32 / 6.45  | 39.1 / 36.4  | 0.79 / 0.15 (strong higher) | 0.01 / 0.82 (strong lower) |
| killer bee | 209 / 31 | 3.5 / 7.7  | 27.1 / 30.8  | 1.0 / 11.5 (strong lower) | 14.6 / 11.5  | 23.1 / 15.4  | 21.1 / 15.4  | 5.67 / 5.46  | 38.8 / 71.0 (strong lower) | 0.89 / 0.79 (strong higher) | 0.01 / 0.06  |
| giant beetle | 91 / 10 | 0.0 / 0.0  | 39.3 / 50.0  | 0.0 / 0.0  | 6.0 / 0.0 (strong higher) | 21.4 / 30.0  | 22.6 / 10.0  | 4.96 / 5.3  | 37.4 / 90.0 (strong lower) | 0.84 / 0.79  | 0.02 / 0.0  |
| zombie | 548 / 45 | 2.3 / 2.9  | 29.0 / 34.3  | 1.5 / 0.0 (strong higher) | 17.4 / 22.9  | 12.9 / 11.4  | 25.8 / 17.1  | 5.23 / 5.26  | 47.4 / 66.7 (strong lower) | 0.9 / 0.71 (strong higher) | 0.0 / 0.02  |
| werecreature | 70 / 68 | 13.6 / 20.6  | 19.7 / 25.4  | 3.0 / 9.5  | 19.7 / 9.5  | 27.3 / 11.1 (strong higher) | 6.1 / 15.9  | 5.33 / 4.89  | 57.1 / 66.2  | 0.78 / 0.67  | 0.0 / 0.06 (strong lower) |
| soldier | 342 / 4 | 4.9 / 0.0 (strong higher) | 33.0 / 25.0  | 3.9 / 25.0  | 9.7 / 25.0  | 18.4 / 0.0 (strong higher) | 15.2 / 25.0  | 4.88 / 4.25  | 43.6 / 0.0 (strong higher) | 0.77 / 0.45 (strong higher) | 0.04 / 0.25  |
| other | 1924 / 329 | 2.5 / 7.2 (strong lower) | 21.0 / 20.5  | 5.1 / 9.1  | 14.2 / 17.5  | 24.5 / 19.8  | 15.9 / 20.2  | 5.59 / 5.65  | 59.7 / 67.5 (strong lower) | 0.86 / 0.72 (strong higher) | 0.02 / 0.07 (strong lower) |

### Stand square in single-monster fights with 4 or more adjacent screens

| stand square | strong % | ordinary % | verdict |
|---|---|---|---|
| cave level | 16.8 (14.9 to 18.8); n=9077 | 11.0 (9.0 to 13.0); n=7635 | strong higher |
| stairs | 2.0 (1.7 to 2.4); n=9077 | 2.3 (1.7 to 3.0); n=7635 | NOT DIFFERENT |
| next to stairs | 2.5 (2.2 to 2.9); n=9077 | 3.4 (3.0 to 3.8); n=7635 | strong lower |
| doorway | 15.6 (14.1 to 16.9); n=9077 | 12.1 (10.9 to 13.2); n=7635 | strong higher |
| room next to doorway | 17.9 (16.5 to 19.4); n=9077 | 19.4 (18.1 to 21.1); n=7635 | NOT DIFFERENT |
| corridor next to opening | 1.9 (1.5 to 2.3); n=9077 | 2.6 (2.2 to 3.0); n=7635 | NOT DIFFERENT |
| room corner | 1.1 (0.9 to 1.3); n=9077 | 1.3 (1.1 to 1.5); n=7635 | NOT DIFFERENT |
| room wall | 12.5 (11.6 to 13.7); n=9077 | 11.8 (10.8 to 12.8); n=7635 | NOT DIFFERENT |
| room open floor | 18.7 (17.5 to 20.0); n=9077 | 17.5 (16.0 to 18.9); n=7635 | NOT DIFFERENT |
| corridor dead end | 0.2 (0.1 to 0.2); n=9077 | 0.4 (0.3 to 0.6); n=7635 | strong lower |
| corridor straight | 3.0 (2.6 to 3.5); n=9077 | 6.1 (5.4 to 7.0); n=7635 | strong lower |
| corridor bend | 0.7 (0.6 to 1.0); n=9077 | 1.8 (1.4 to 2.2); n=7635 | strong lower |
| corridor junction | 6.9 (6.0 to 7.7); n=9077 | 10.2 (9.2 to 11.1); n=7635 | strong lower |
| mean open squares at stand | 5.11 (5.0 to 5.22); n=9077 | 4.93 (4.86 to 5.0); n=7635 | strong higher |
| never moved | 30.3 (27.2 to 33.6); n=9482 | 43.7 (41.8 to 45.5); n=7934 | strong lower |

### Stand square in serious single fights (HP fell to 1/2 or below)

| stand square | strong % | ordinary % | verdict |
|---|---|---|---|
| cave level | 14.2 (11.1 to 17.6); n=865 | 12.6 (10.4 to 15.0); n=1646 | NOT DIFFERENT |
| stairs | 3.9 (2.4 to 5.6); n=865 | 4.2 (2.7 to 6.0); n=1646 | NOT DIFFERENT |
| next to stairs | 4.2 (2.8 to 5.6); n=865 | 3.6 (2.8 to 4.3); n=1646 | NOT DIFFERENT |
| doorway | 15.1 (11.7 to 18.1); n=865 | 11.1 (9.4 to 12.8); n=1646 | NOT DIFFERENT |
| room next to doorway | 19.4 (16.3 to 22.9); n=865 | 18.6 (16.3 to 21.1); n=1646 | NOT DIFFERENT |
| corridor next to opening | 2.2 (1.3 to 2.9); n=865 | 2.6 (1.8 to 3.5); n=1646 | NOT DIFFERENT |
| room corner | 0.6 (0.2 to 1.1); n=865 | 1.6 (1.0 to 2.2); n=1646 | NOT DIFFERENT |
| room wall | 10.4 (8.7 to 12.3); n=865 | 10.1 (8.8 to 11.3); n=1646 | NOT DIFFERENT |
| room open floor | 14.1 (12.1 to 16.2); n=865 | 18.1 (15.3 to 20.5); n=1646 | NOT DIFFERENT |
| corridor dead end | 0.5 (0.1 to 1.0); n=865 | 0.4 (0.1 to 0.6); n=1646 | NOT DIFFERENT |
| corridor straight | 4.6 (3.2 to 6.2); n=865 | 5.7 (4.3 to 6.9); n=1646 | NOT DIFFERENT |
| corridor bend | 0.7 (0.3 to 1.2); n=865 | 1.9 (1.3 to 2.5); n=1646 | strong lower |
| corridor junction | 10.1 (7.8 to 13.4); n=865 | 9.6 (8.0 to 11.4); n=1646 | NOT DIFFERENT |
| mean open squares at stand | 4.88 (4.67 to 5.07); n=865 | 4.95 (4.84 to 5.08); n=1646 | NOT DIFFERENT |
| never moved | 36.9 (32.7 to 41.3); n=910 | 41.7 (39.0 to 44.2); n=1715 | NOT DIFFERENT |

### What the hero does in a crowd (share of crowds unless stated)

|  | strong | ordinary | verdict |
|---|---|---|---|
| hero at a choke point (2 or fewer open squares) at the start | 7.2 (6.2 to 8.4); n=3804 | 3.3 (2.1 to 4.7); n=923 | strong higher |
| reached a choke point later (start was not one) | 4.9 (4.2 to 5.6); n=3804 | 2.3 (1.5 to 3.2); n=923 | strong higher |
| moved to a square with fewer open squares during the crowd | 26.9 (25.6 to 28.5); n=3804 | 16.6 (14.9 to 18.6); n=923 | strong higher |
| stair use ends the crowd | 4.0 (3.3 to 5.0); n=3804 | 8.7 (5.9 to 12.5); n=923 | strong lower |
| Elbereth engraved | 0.9 (0.4 to 1.4); n=3804 | 3.1 (1.9 to 4.6); n=923 | strong lower |
| first attack ranged | 12.4 (9.9 to 15.2); n=3804 | 14.1 (11.1 to 18.1); n=923 | NOT DIFFERENT |
| any wand zap | 9.6 (7.9 to 11.1); n=3804 | 5.7 (4.4 to 7.5); n=923 | strong higher |
| any scroll read | 2.5 (1.8 to 3.2); n=3804 | 2.2 (1.4 to 3.0); n=923 | NOT DIFFERENT |
| any potion quaffed | 1.8 (1.4 to 2.2); n=3804 | 2.0 (1.1 to 2.7); n=923 | NOT DIFFERENT |
| any spell cast | 10.4 (7.4 to 14.0); n=3804 | 11.7 (7.5 to 16.9); n=923 | NOT DIFFERENT |
| sleep ray message | 1.3 (1.0 to 1.6); n=3804 | 0.8 (0.2 to 1.4); n=923 | NOT DIFFERENT |
| fire, cold, lightning or death ray message | 8.8 (7.3 to 10.2); n=3804 | 1.6 (0.9 to 2.6); n=923 | strong higher |
| scare monster read message | 0.0 (0.0 to 0.0); n=3804 | 0.0 (0.0 to 0.0); n=923 | NOT DIFFERENT |
| prayer | 0.3 (0.2 to 0.5); n=3804 | 1.3 (0.7 to 2.0); n=923 | strong lower |
| pet within 2 squares at the start | 8.1 (6.1 to 11.0); n=3804 | 20.9 (17.0 to 25.6); n=923 | strong lower |
| pet in view (7 squares) at the start | 12.5 (9.0 to 16.3); n=3804 | 27.3 (22.1 to 33.0); n=923 | strong lower |
| hero HP at or below 1/2 at the start | 3.7 (2.7 to 5.0); n=3804 | 7.6 (6.1 to 9.0); n=923 | strong lower |
| HP fraction at the start, mean | 0.91 (0.89 to 0.92); n=3804 | 0.85 (0.84 to 0.86); n=923 | strong higher |
| minimum HP fraction, mean | 0.85 (0.83 to 0.87); n=3804 | 0.71 (0.69 to 0.73); n=923 | strong higher |
| hero kills per crowd | 4.15 (3.79 to 4.46); n=3804 | 2.05 (1.87 to 2.21); n=923 | strong higher |
| monsters within 2 at the start, mean | 3.71 (3.66 to 3.76); n=3804 | 3.35 (3.29 to 3.4); n=923 | strong higher |
| peak monsters within 2, mean | 4.5 (4.42 to 4.57); n=3804 | 3.66 (3.57 to 3.74); n=923 | strong higher |
| turns from first to last crowd screen, mean | 5.47 (5.18 to 5.77); n=3804 | 3.02 (2.79 to 3.27); n=923 | strong higher |
| outcome: cleared | 2.7 (2.2 to 3.2); n=3804 | 2.6 (1.8 to 3.5); n=923 | NOT DIFFERENT |
| outcome: left level | 5.2 (4.3 to 6.2); n=3804 | 9.3 (6.6 to 12.8); n=923 | strong lower |
| outcome: dispersed | 90.5 (88.7 to 91.6); n=3804 | 83.0 (79.1 to 86.3); n=923 | strong higher |
| outcome: died (within 50 turns of the crowd) | 1.7 (1.1 to 2.4); n=3804 | 5.1 (3.7 to 6.5); n=923 | strong lower |

### Monster group by stage (strong / ordinary; cells with fewer than 10 crowds omitted)

| group | stage | crowds s/o | min HP fraction | died within 50 turns | hero kills per crowd | at a choke point at the start |
|---|---|---|---|---|---|---|
| jackal | Dlvl 1-4 | 16 / 58 | 0.8 / 0.78  | 0.0 / 0.03  | 3.19 / 2.38  | 0.19 / 0.02  |
| jackal | Dlvl 5-9 | 23 / 23 | 0.87 / 0.81  | 0.0 / 0.0  | 2.83 / 2.17  | 0.0 / 0.04  |
| jackal | Dlvl 10+ | 8 / 9 | 0.81 / 0.67  | 0.0 / 0.0  | 5.88 / 0.89 (strong higher) | 0.0 / 0.0  |
| gnome/dwarf/orc pack | Dlvl 1-4 | 59 / 94 | 0.79 / 0.7  | 0.0 / 0.03  | 2.66 / 1.97 (strong higher) | 0.03 / 0.04  |
| gnome/dwarf/orc pack | Dlvl 5-9 | 201 / 201 | 0.8 / 0.74  | 0.0 / 0.01  | 3.42 / 2.23 (strong higher) | 0.01 / 0.03  |
| gnome/dwarf/orc pack | Dlvl 10+ | 157 / 40 | 0.87 / 0.62 (strong higher) | 0.01 / 0.0  | 4.41 / 2.65 (strong higher) | 0.03 / 0.0  |
| soldier ant | Dlvl 5-9 | 11 / 5 | 0.9 / 0.16 (strong higher) | 0.0 / 0.8 (strong lower) | 4.0 / 2.4  | 0.0 / 0.0  |
| soldier ant | Dlvl 10+ | 138 / 5 | 0.79 / 0.1 (strong higher) | 0.01 / 0.8 (strong lower) | 8.68 / 1.4 (strong higher) | 0.11 / 0.0 (strong higher) |
| killer bee | Dlvl 5-9 | 24 / 17 | 0.91 / 0.75  | 0.0 / 0.06  | 4.83 / 2.76 (strong higher) | 0.08 / 0.06  |
| killer bee | Dlvl 10+ | 180 / 10 | 0.89 / 0.8  | 0.01 / 0.0  | 7.28 / 4.5  | 0.03 / 0.1  |
| giant beetle | Dlvl 5-9 | 4 / 8 | 0.92 / 0.81 (strong higher) | 0.0 / 0.0  | 6.5 / 3.5  | 0.0 / 0.12  |
| giant beetle | Dlvl 10+ | 84 / 0 | 0.84 / None  | 0.02 / None  | 6.36 / None  | 0.13 / None  |
| zombie | Dlvl 1-4 | 15 / 27 | 0.73 / 0.72  | 0.0 / 0.04  | 3.27 / 1.48 (strong higher) | 0.07 / 0.0  |
| zombie | Dlvl 5-9 | 18 / 13 | 0.93 / 0.71 (strong higher) | 0.0 / 0.0  | 2.06 / 2.54  | 0.0 / 0.0  |
| zombie | Dlvl 10+ | 515 / 5 | 0.9 / 0.65 (strong higher) | 0.0 / 0.0  | 7.52 / 1.8 (strong higher) | 0.06 / 0.0 (strong higher) |
| werecreature | Dlvl 1-4 | 15 / 32 | 0.8 / 0.66  | 0.0 / 0.06  | 3.93 / 2.19  | 0.0 / 0.09 (strong lower) |
| werecreature | Dlvl 5-9 | 33 / 31 | 0.76 / 0.67  | 0.0 / 0.03  | 2.82 / 2.26  | 0.09 / 0.06  |
| werecreature | Dlvl 10+ | 22 / 5 | 0.8 / 0.77  | 0.0 / 0.2  | 3.91 / 1.6 (strong higher) | 0.14 / 0.0 (strong higher) |
| soldier | Dlvl 10+ | 337 / 1 | 0.77 / 0.85  | 0.04 / 1.0  | 4.29 / 0.0  | 0.15 / 0.0  |
| other | Dlvl 1-4 | 100 / 121 | 0.87 / 0.72 (strong higher) | 0.0 / 0.07 (strong lower) | 2.14 / 1.83  | 0.03 / 0.02  |
| other | Dlvl 5-9 | 281 / 161 | 0.87 / 0.76 (strong higher) | 0.0 / 0.05 (strong lower) | 1.89 / 1.76  | 0.04 / 0.02  |
| other | Dlvl 10+ | 1543 / 47 | 0.86 / 0.56 (strong higher) | 0.03 / 0.13 (strong lower) | 2.85 / 0.96 (strong higher) | 0.08 / 0.0 (strong higher) |

### Fight or flee by HP band, crowd against single monster (decisions with an engaged monster next to the hero)

fight = melee, throw or fire; flee = step away, stairs, Elbereth, prayer, wand, scroll, potion, spell or apply; the rest is wait, search, sidestep and unread actions.

| situation | HP | action | strong % | ordinary % | verdict |
|---|---|---|---|---|---|
| crowd (3+ within 2) | above 2/3 | fight | 59.5 (53.4 to 65.1); n=26112 | 66.1 (61.3 to 69.8); n=1787 | NOT DIFFERENT |
| crowd (3+ within 2) | above 2/3 | flee | 13.6 (12.3 to 15.3); n=26112 | 17.6 (14.8 to 20.8); n=1787 | NOT DIFFERENT |
| crowd (3+ within 2) | 1/3 to 2/3 | fight | 56.3 (51.3 to 60.2); n=5343 | 56.2 (49.6 to 61.6); n=621 | NOT DIFFERENT |
| crowd (3+ within 2) | 1/3 to 2/3 | flee | 19.1 (16.9 to 21.7); n=5343 | 24.0 (20.1 to 27.8); n=621 | NOT DIFFERENT |
| crowd (3+ within 2) | at or below 1/3 | fight | 42.1 (35.0 to 47.2); n=1032 | 29.7 (17.7 to 38.6); n=192 | NOT DIFFERENT |
| crowd (3+ within 2) | at or below 1/3 | flee | 29.7 (26.0 to 33.9); n=1032 | 39.1 (30.5 to 49.6); n=192 | NOT DIFFERENT |
| single monster in view | above 2/3 | fight | 65.9 (64.0 to 67.5); n=85471 | 76.4 (74.5 to 78.1); n=46221 | strong lower |
| single monster in view | above 2/3 | flee | 9.0 (8.2 to 10.2); n=85471 | 9.2 (8.0 to 10.7); n=46221 | NOT DIFFERENT |
| single monster in view | 1/3 to 2/3 | fight | 70.8 (67.0 to 73.3); n=8671 | 71.3 (68.4 to 73.8); n=10533 | NOT DIFFERENT |
| single monster in view | 1/3 to 2/3 | flee | 13.8 (11.9 to 16.2); n=8671 | 16.7 (14.5 to 19.5); n=10533 | NOT DIFFERENT |
| single monster in view | at or below 1/3 | fight | 50.7 (44.9 to 55.8); n=1480 | 47.3 (43.0 to 50.6); n=2644 | NOT DIFFERENT |
| single monster in view | at or below 1/3 | flee | 31.8 (28.2 to 36.3); n=1480 | 36.6 (32.6 to 41.3); n=2644 | NOT DIFFERENT |
| two monsters in view | above 2/3 | fight | 68.5 (66.6 to 70.2); n=23306 | 74.8 (72.2 to 76.9); n=8353 | strong lower |
| two monsters in view | above 2/3 | flee | 11.2 (10.4 to 12.3); n=23306 | 12.0 (10.1 to 14.5); n=8353 | NOT DIFFERENT |
| two monsters in view | 1/3 to 2/3 | fight | 69.4 (64.8 to 72.6); n=2770 | 67.9 (63.5 to 72.0); n=2365 | NOT DIFFERENT |
| two monsters in view | 1/3 to 2/3 | flee | 16.5 (14.5 to 19.3); n=2770 | 20.1 (16.8 to 23.8); n=2365 | NOT DIFFERENT |
| two monsters in view | at or below 1/3 | fight | 52.9 (45.0 to 59.0); n=546 | 48.4 (44.0 to 52.7); n=708 | NOT DIFFERENT |
| two monsters in view | at or below 1/3 | flee | 28.2 (23.7 to 33.4); n=546 | 32.5 (29.2 to 36.4); n=708 | NOT DIFFERENT |

### First 3 turns after the crowd appears: the main tactic (priority: stairs, Elbereth, wand/scroll/potion/spell, prayer, step away, throw or fire, else stand and melee)

Reads actions from the screens and prompts; key presses are not in the recordings.

| tactic | strong % | ordinary % | verdict |
|---|---|---|---|
| stand and melee | 57.4 (54.5 to 59.9); n=3804 | 53.3 (48.3 to 57.3); n=923 | NOT DIFFERENT |
| step away or to fewer open squares | 22.1 (19.7 to 24.7); n=3804 | 19.4 (17.5 to 21.1); n=923 | NOT DIFFERENT |
| throw or fire | 0.9 (0.6 to 1.3); n=3804 | 3.8 (2.1 to 5.8); n=923 | strong lower |
| wand, scroll, potion or spell | 16.2 (13.2 to 19.4); n=3804 | 13.7 (10.1 to 17.5); n=923 | NOT DIFFERENT |
| Elbereth | 0.6 (0.2 to 1.0); n=3804 | 2.3 (1.2 to 3.3); n=923 | strong lower |
| stairs | 2.7 (2.1 to 3.4); n=3804 | 6.8 (4.5 to 9.4); n=923 | strong lower |
| prayer | 0.2 (0.1 to 0.3); n=3804 | 0.8 (0.3 to 1.4); n=923 | NOT DIFFERENT |

### Outcome by first-3-turns tactic, strong and ordinary pooled, controlled for stage, start HP and monster group

"minus melee (control)": the tactic's minimum HP fraction (or death rate) minus the mean of stand-and-melee crowds in the same stratum of the control (strata with at least 5 melee crowds; start HP bands above 2/3, 1/3 to 2/3, at or below 1/3), averaged over the tactic's crowds; interval = account resamples. Death columns are differences in rate (fraction).

| tactic | crowds | start HP fraction mean | start at or below 1/3 % | min HP fraction mean | died in 50 turns % | min HP minus melee (stage) | death rate minus melee (stage) | min HP minus melee (stage x start HP) | death rate minus melee (stage x start HP) | min HP minus melee (stage x monster group) | death rate minus melee (stage x monster group) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| stand and melee | 2676 | 0.9 (0.88 to 0.91); n=2676 | 1.2 (0.8 to 1.8); n=2676 | 0.84 (0.82 to 0.86); n=2676 | 1.9 (1.3 to 2.7); n=2676 | -0.0 (-0.015 to 0.013); n=2676 | 0.0 (-0.006 to 0.008); n=2676 | 0.0 (-0.01 to 0.007); n=2673 | 0.0 (-0.005 to 0.007); n=2673 | -0.0 (-0.015 to 0.013); n=2658 | -0.0 (-0.006 to 0.008); n=2658 |
| step away or to fewer open squares | 1020 | 0.91 (0.89 to 0.92); n=1020 | 1.3 (0.7 to 2.0); n=1020 | 0.85 (0.82 to 0.87); n=1020 | 1.8 (1.0 to 3.0); n=1020 | 0.006 (-0.018 to 0.028); n=1020 | -0.002 (-0.009 to 0.009); n=1020 | -0.0 (-0.015 to 0.014); n=1017 | -0.001 (-0.009 to 0.007); n=1017 | 0.009 (-0.013 to 0.028); n=1007 | -0.003 (-0.01 to 0.007); n=1007 |
| throw or fire | 69 | 0.83 (0.77 to 0.87); n=69 | 4.3 (0.0 to 10.0); n=69 | 0.75 (0.69 to 0.81); n=69 | 1.4 (0.0 to 4.7); n=69 | -0.079 (-0.14 to -0.016); n=69 | -0.002 (-0.018 to 0.023); n=69 | -0.023 (-0.059 to 0.011); n=69 | -0.007 (-0.027 to 0.026); n=69 | -0.068 (-0.134 to -0.007); n=69 | -0.006 (-0.022 to 0.023); n=69 |
| wand, scroll, potion or spell | 741 | 0.89 (0.87 to 0.9); n=741 | 3.4 (2.3 to 4.8); n=741 | 0.8 (0.77 to 0.83); n=741 | 3.1 (1.7 to 4.8); n=741 | -0.04 (-0.068 to -0.017); n=741 | 0.012 (-0.001 to 0.028); n=741 | -0.023 (-0.04 to -0.006); n=741 | 0.009 (-0.003 to 0.025); n=741 | -0.035 (-0.063 to -0.012); n=731 | 0.01 (-0.004 to 0.028); n=731 |
| Elbereth | 43 | 0.72 (0.65 to 0.82); n=43 | 4.7 (0.0 to 10.0); n=43 | 0.5 (0.43 to 0.58); n=43 | 7.0 (1.4 to 14.3); n=43 | -0.324 (-0.395 to -0.254); n=43 | 0.052 (0.001 to 0.155); n=43 | -0.23 (-0.321 to -0.174); n=43 | 0.049 (-0.001 to 0.146); n=43 | -0.325 (-0.406 to -0.239); n=39 | 0.035 (-0.016 to 0.113); n=39 |
| stairs | 165 | 0.87 (0.85 to 0.9); n=165 | 1.2 (0.0 to 2.7); n=165 | 0.68 (0.62 to 0.75); n=165 | 6.7 (3.1 to 10.2); n=165 | -0.154 (-0.219 to -0.086); n=165 | 0.046 (0.012 to 0.078); n=165 | -0.149 (-0.202 to -0.085); n=163 | 0.048 (0.013 to 0.084); n=163 | -0.153 (-0.223 to -0.085); n=164 | 0.045 (0.011 to 0.08); n=164 |
| prayer | 13 | 0.5 (0.4 to 0.6); n=13 | 30.8 (15.4 to 58.3); n=13 | 0.19 (0.06 to 0.29); n=13 | 23.1 (7.7 to 45.5); n=13 | -0.644 (-0.762 to -0.54); n=13 | 0.215 (0.058 to 0.417); n=13 | -0.337 (-0.484 to -0.214); n=12 | 0.232 (0.064 to 0.444); n=12 | -0.658 (-0.762 to -0.562); n=13 | 0.22 (0.059 to 0.406); n=13 |

Same, by cohort (raw):

| tactic | cohort | crowds | min HP fraction | died in 50 turns % |
|---|---|---|---|---|
| stand and melee | strong | 2184 | 0.86 (0.84 to 0.87); n=2184 | 1.5 (0.9 to 2.3); n=2184 |
| stand and melee | ordinary | 492 | 0.76 (0.74 to 0.78); n=492 | 4.1 (2.8 to 5.4); n=492 |
| step away or to fewer open squares | strong | 841 | 0.86 (0.84 to 0.88); n=841 | 1.2 (0.6 to 2.1); n=841 |
| step away or to fewer open squares | ordinary | 179 | 0.76 (0.73 to 0.79); n=179 | 4.5 (2.1 to 7.2); n=179 |
| throw or fire | strong | 34 | 0.81 (0.72 to 0.88); n=34 | 2.9 (0.0 to 9.4); n=34 |
| throw or fire | ordinary | 35 | 0.69 (0.6 to 0.78); n=35 | 0.0 (0.0 to 0.0); n=35 |
| wand, scroll, potion or spell | strong | 615 | 0.83 (0.8 to 0.85); n=615 | 2.0 (0.7 to 3.6); n=615 |
| wand, scroll, potion or spell | ordinary | 126 | 0.64 (0.59 to 0.7); n=126 | 8.7 (4.5 to 14.2); n=126 |
| Elbereth | strong | 22 | 0.53 (0.42 to 0.61); n=22 | 4.5 (0.0 to 16.7); n=22 |
| Elbereth | ordinary | 21 | 0.46 (0.38 to 0.59); n=21 | 9.5 (0.0 to 22.7); n=21 |
| stairs | strong | 102 | 0.79 (0.75 to 0.84); n=102 | 6.9 (2.1 to 12.8); n=102 |
| stairs | ordinary | 63 | 0.51 (0.43 to 0.6); n=63 | 6.3 (2.0 to 10.2); n=63 |
| prayer | strong | 6 | 0.23 (0.06 to 0.54); n=6 | 16.7 (0.0 to 50.0); n=6 |
| prayer | ordinary | 7 | 0.15 (0.05 to 0.26); n=7 | 28.6 (0.0 to 50.0); n=7 |

### Attacks on monsters the hero cannot see

Per piece sums, ratio of sums with account-resampled intervals. Raw counts are in the json (`unseen_counts`).

|  | strong | ordinary | verdict |
|---|---|---|---|
| melee attacks on an unseen monster ("You hit it") per melee attack | 2.1 (1.6 to 2.8); n=868 | 1.8 (1.4 to 2.4); n=515 | NOT DIFFERENT |
| thrown or fired volleys that are at an unseen target (blind, result names "it", or no monster letter on screen) per volley | 11.1 (9.6 to 12.9); n=868 | 11.2 (9.1 to 13.1); n=515 | NOT DIFFERENT |
|   of volleys: hero Blind | 3.1 (2.2 to 4.1); n=868 | 2.1 (1.6 to 2.7); n=515 | NOT DIFFERENT |
|   of volleys: result names "it" | 3.0 (2.4 to 3.6); n=868 | 2.5 (1.8 to 3.5); n=515 | NOT DIFFERENT |
|   of volleys: no monster letter on screen | 6.2 (5.1 to 7.5); n=868 | 7.5 (5.6 to 9.3); n=515 | NOT DIFFERENT |
| volleys fired from a corridor square per volley | 9.8 (8.0 to 12.0); n=868 | 12.5 (10.3 to 14.5); n=515 | NOT DIFFERENT |
| unseen-target volleys fired from a corridor square per unseen volley | 16.0 (13.4 to 19.1); n=868 | 19.3 (15.4 to 24.3); n=515 | NOT DIFFERENT |
| volleys thrown or fired per 1,000 observed turns | 2.78 (2.07 to 3.51); n=868 | 3.76 (2.81 to 4.96); n=515 | NOT DIFFERENT |
| unseen-target volleys per 1,000 observed turns | 0.31 (0.23 to 0.41); n=868 | 0.42 (0.29 to 0.61); n=515 | NOT DIFFERENT |
| melee attacks on an unseen monster per 1,000 observed turns | 2.12 (1.62 to 2.74); n=868 | 0.88 (0.67 to 1.15); n=515 | strong higher |

### Elbereth: when it is engraved (quartiles 25 / 50 / 75; verdict compares the medians' intervals)

| situation | measure | strong | ordinary | verdict |
|---|---|---|---|---|
| all engravings | HP fraction | 0.63 / 0.94 / 1.0; n=1883 | 0.63 / 1.0 / 1.0; n=1805 | NOT DIFFERENT |
| all engravings | absolute HP | 16.0 / 26.0 / 54.0; n=1883 | 17.0 / 24.0 / 28.0; n=1805 | NOT DIFFERENT |
| all engravings | turns since the fight began | 2.0 / 3.0 / 8.0; n=508 | 1.0 / 4.0 / 8.75; n=546 | NOT DIFFERENT |
| all engravings | hostiles adjacent | 0.0 / 0.0 / 0.0; n=1883 | 0.0 / 0.0 / 0.0; n=1805 | NOT DIFFERENT |
| in a crowd (3+ within 2) | HP fraction | 0.3 / 0.56 / 0.79; n=51 | 0.24 / 0.51 / 0.74; n=28 | NOT DIFFERENT |
| in a crowd (3+ within 2) | absolute HP | 31.0 / 46.0 / 78.5; n=51 | 13.5 / 26.0 / 42.25; n=28 | differ |
| in a crowd (3+ within 2) | turns since the fight began | 2.0 / 6.0 / 11.5; n=47 | 2.0 / 4.5 / 12.5; n=26 | NOT DIFFERENT |
| in a crowd (3+ within 2) | hostiles adjacent | 2.0 / 3.0 / 4.0; n=51 | 2.0 / 2.0 / 3.0; n=28 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | HP fraction | 0.47 / 0.75 / 0.97; n=376 | 0.34 / 0.61 / 0.89; n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | absolute HP | 16.0 / 32.0 / 56.0; n=376 | 11.75 / 19.0 / 37.0; n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | turns since the fight began | 1.0 / 3.0 / 7.0; n=289 | 1.0 / 4.0 / 8.0; n=401 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | hostiles adjacent | 0.0 / 1.0 / 1.0; n=376 | 1.0 / 1.0 / 1.0; n=452 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | HP fraction | 0.74 / 1.0 / 1.0; n=1456 | 0.9 / 1.0 / 1.0; n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | absolute HP | 17.0 / 24.0 / 53.0; n=1456 | 21.0 / 24.0 / 24.0; n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | turns since the fight began | 2.0 / 4.0 / 8.0; n=172 | 2.0 / 4.0 / 9.0; n=119 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | hostiles adjacent | 0.0 / 0.0 / 0.0; n=1456 | 0.0 / 0.0 / 0.0; n=1325 | NOT DIFFERENT |

### Elbereth: what follows

| situation | outcome | strong % | ordinary % | verdict |
|---|---|---|---|---|
| all engravings | died within 50 turns | 0.4 (0.2 to 1.6); n=1883 | 1.6 (0.7 to 3.4); n=1805 | NOT DIFFERENT |
| all engravings | engraved again within 30 turns | 67.0 (32.1 to 80.8); n=1883 | 64.6 (39.4 to 78.8); n=1805 | NOT DIFFERENT |
| all engravings | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 27.2 (10.8 to 52.1); n=1883 | 13.7 (6.4 to 25.8); n=1805 | NOT DIFFERENT |
| all engravings | hero stays on the square 5 turns | 47.9 (36.7 to 50.9); n=1883 | 71.3 (51.0 to 83.7); n=1805 | strong lower |
| all engravings | no hostile adjacent 5 turns later (fled or killed) | 89.9 (80.2 to 96.1); n=1883 | 92.5 (85.5 to 96.6); n=1805 | NOT DIFFERENT |
| all engravings | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 1.4 (0.5 to 3.5); n=1883 | 0.3 (0.1 to 0.8); n=1805 | NOT DIFFERENT |
| all engravings | HP fraction 20 turns later minus at engraving, mean | 0.01 (-0.01 to 0.02); n=1607 | 0.02 (0.01 to 0.05); n=1589 | NOT DIFFERENT |
| in a crowd (3+ within 2) | died within 50 turns | 9.8 (2.3 to 26.1); n=51 | 7.1 (0.0 to 19.0); n=28 | NOT DIFFERENT |
| in a crowd (3+ within 2) | engraved again within 30 turns | 52.9 (33.3 to 61.8); n=51 | 50.0 (27.8 to 61.0); n=28 | NOT DIFFERENT |
| in a crowd (3+ within 2) | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 66.7 (56.7 to 81.8); n=51 | 32.1 (19.0 to 50.0); n=28 | strong higher |
| in a crowd (3+ within 2) | hero stays on the square 5 turns | 42.6 (29.8 to 59.1); n=51 | 48.1 (32.1 to 72.2); n=28 | NOT DIFFERENT |
| in a crowd (3+ within 2) | no hostile adjacent 5 turns later (fled or killed) | 31.0 (14.3 to 39.4); n=51 | 60.9 (40.5 to 85.0); n=28 | strong lower |
| in a crowd (3+ within 2) | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 21.6 (10.4 to 44.0); n=51 | 10.7 (2.8 to 26.7); n=28 | NOT DIFFERENT |
| in a crowd (3+ within 2) | HP fraction 20 turns later minus at engraving, mean | 0.05 (-0.02 to 0.24); n=23 | 0.13 (-0.01 to 0.33); n=17 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | died within 50 turns | 0.5 (0.0 to 2.3); n=376 | 3.5 (2.0 to 5.8); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | engraved again within 30 turns | 57.2 (38.5 to 62.7); n=376 | 52.2 (46.8 to 56.5); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 58.0 (30.6 to 68.8); n=376 | 32.1 (21.3 to 39.6); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | hero stays on the square 5 turns | 49.2 (40.6 to 57.9); n=376 | 59.6 (55.2 to 64.9); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | no hostile adjacent 5 turns later (fled or killed) | 75.7 (71.8 to 84.1); n=376 | 75.7 (71.1 to 81.3); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 4.0 (1.6 to 7.2); n=376 | 0.7 (0.0 to 1.7); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | HP fraction 20 turns later minus at engraving, mean | 0.01 (-0.0 to 0.05); n=295 | 0.05 (0.01 to 0.08); n=361 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | died within 50 turns | 0.1 (0.0 to 0.3); n=1456 | 0.8 (0.2 to 2.3); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | engraved again within 30 turns | 70.1 (30.5 to 83.0); n=1456 | 69.1 (35.4 to 85.7); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 17.9 (7.7 to 39.9); n=1456 | 7.1 (3.0 to 16.9); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | hero stays on the square 5 turns | 47.7 (32.9 to 51.5); n=1456 | 75.8 (47.0 to 88.3); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | no hostile adjacent 5 turns later (fled or killed) | 95.1 (87.3 to 98.2); n=1456 | 98.3 (95.3 to 99.3); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 0.0 (0.0 to 0.0); n=1456 | 0.0 (0.0 to 0.0); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | HP fraction 20 turns later minus at engraving, mean | 0.0 (-0.01 to 0.01); n=1289 | 0.01 (0.0 to 0.03); n=1211 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | died within 50 turns | 6.6 (1.7 to 20.0); n=61 | 8.2 (4.6 to 13.3); n=122 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | engraved again within 30 turns | 39.3 (11.8 to 52.5); n=61 | 42.6 (33.7 to 50.5); n=122 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 44.3 (29.6 to 55.2); n=61 | 19.7 (12.7 to 26.7); n=122 | strong higher |
| in a fight (1+ within 2), HP at or below 1/3 | hero stays on the square 5 turns | 58.3 (43.9 to 72.0); n=61 | 66.7 (58.2 to 75.7); n=122 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | no hostile adjacent 5 turns later (fled or killed) | 66.7 (54.8 to 78.6); n=61 | 82.8 (74.5 to 89.2); n=122 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 11.5 (3.1 to 33.3); n=61 | 1.6 (0.0 to 3.9); n=122 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | HP fraction 20 turns later minus at engraving, mean | 0.24 (0.18 to 0.35); n=37 | 0.25 (0.19 to 0.31); n=85 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | died within 50 turns | 0.8 (0.2 to 3.1); n=366 | 2.2 (0.8 to 4.4); n=358 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | engraved again within 30 turns | 59.6 (49.5 to 63.7); n=366 | 55.3 (48.8 to 59.7); n=358 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 61.5 (35.8 to 71.7); n=366 | 36.3 (23.6 to 47.4); n=358 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | hero stays on the square 5 turns | 46.8 (38.7 to 53.7); n=366 | 56.4 (51.3 to 63.3); n=358 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | no hostile adjacent 5 turns later (fled or killed) | 71.4 (64.2 to 79.5); n=366 | 72.6 (67.0 to 79.7); n=358 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 5.2 (3.1 to 10.8); n=366 | 1.1 (0.3 to 2.6); n=358 | strong higher |
| in a fight (1+ within 2), HP above 1/3 | HP fraction 20 turns later minus at engraving, mean | -0.02 (-0.03 to 0.03); n=281 | -0.0 (-0.03 to 0.03); n=293 | NOT DIFFERENT |

## Doorway stands by side, and the lure

**Verdicts (numbers from the tables below).**

- Lure: 1 of 3980 strong stands and 0 of 633 ordinary stands (a retreat of 2 or more moves away from the crowd, then a stand at a doorway or beside a door with the monsters in the corridor). Bottling without a retreat (hero already at a door, monsters in the corridor): 17 strong (0.4%) and 8 ordinary (1.3%). Luring is rare because the monsters are met in rooms: at first sighting 82.4% of strong crowds and 83.1% of ordinary crowds have the hostiles on room floor, 5.2% and 6.6% in a corridor, and the hero is in a room in 65.4% and 64.5%. Fast monsters are not the reason (all engaged species faster than the hero in 7.7% and 10.6% of crowds; some engaged species slower in 79.8% and 68.2%). Strong players retreat more often overall (340 of 3980, 8.5%, against 27 of 633, 4.3%); fought where first met: 55.7% strong, 69.5% ordinary.
- Hypothesis 1 (hero on the corridor side, crowd comes through, one at a time): 4 strong and 2 ordinary stands are corridor squares beside a door with the crowd coming through it, and 33 strong and 2 ordinary are a hero in the doorway with the crowd in the corridor; no stand-square class in the corridor has more than 3% of stands. Where it happens the maximum adjacent attackers is low (1.25 strong, 2.0 ordinary for corridor beside the door with the crowd coming through; 1.76 strong for the doorway with the crowd in the corridor) but the counts are too small for an outcome comparison. Not a common practice and not testable on these stands.
- Hypothesis 2 (hero on the room side, door behind): this is the common door stand: 659 strong and 118 ordinary stands are a room square beside a door (17% and 19% of crowds), 383 strong with the door behind the hero. With the crowd already on the hero's own side the hero faces 2.65 attackers at the peak (strong; ordinary 2.15); with the crowd coming through the door it is 1.48 (ordinary 1.38), the one-at-a-time effect, with minimum HP 0.88 against 0.86. Fighting in a doorway with a room-room door gives 2.38 at the peak against 1.37 for corridor-corridor passages. Crossing to the far side of the door within 20 turns (a retreat, or an advance after the fight) happens in 39% strong and 35% ordinary of room-beside stands and the door is closed in about 1% of them; whether monsters squeeze behind the hero is not observable here.

Crowds with a stand square (cave levels and the planes left out). First sighting = the earliest screen of the unbroken run (gaps of 3 turns or less) before the crowd with 2 or more engaged hostile letters in view; the stand is the square of most attacks (crowds_scan.py). Hero place from the position classes (doorway; room = any room class, stairs included; corridor = any corridor class). Monster place = the remembered glyph under each hostile letter within 7 squares (within 3 at the stand, over the stand's first 5 turns): # corridor, a door glyph doorway, anything else known room; two thirds of the known squares decide, otherwise "mixed", and "unknown" when no square was ever seen. A doorless doorway shows as floor and counts as room. Definitions in the `tools/crowds_doors.py` docstring; n per cell and full intervals in the json (`doorway_sides`).

### The lure: how often, and how it compares

Share of crowds with a stand square.

|  | strong % | ordinary % | verdict |
|---|---|---|---|
| monsters in a corridor at first sighting | 5.2 (4.5 to 5.9); n=3980 | 6.6 (4.8 to 8.8); n=633 | NOT DIFFERENT |
| monsters in a room at first sighting | 82.4 (80.7 to 84.1); n=3980 | 83.1 (79.7 to 86.4); n=633 | NOT DIFFERENT |
| monsters in a doorway at first sighting | 0.2 (0.1 to 0.3); n=3980 | 0.0 (0.0 to 0.0); n=633 | strong higher |
| monsters mixed or unknown at first sighting | 12.2 (10.9 to 13.5); n=3980 | 10.3 (8.4 to 12.3); n=633 | NOT DIFFERENT |
| hero in a corridor at first sighting | 10.9 (9.8 to 12.1); n=3980 | 15.8 (13.2 to 18.8); n=633 | strong lower |
| hero in a doorway at first sighting | 23.7 (21.3 to 25.5); n=3980 | 19.7 (17.2 to 22.3); n=633 | NOT DIFFERENT |
| hero in a room at first sighting | 65.4 (64.0 to 67.3); n=3980 | 64.5 (60.8 to 67.4); n=633 | NOT DIFFERENT |
| hero retreated (2 or more moves, away from the crowd) between sighting and stand | 8.5 (7.7 to 9.5); n=3980 | 4.3 (3.0 to 5.9); n=633 | strong higher |
| LURE: retreated, then stood at a doorway or beside a door with the monsters in the corridor | 0.0 (0.0 to 0.1); n=3980 | 0.0 (0.0 to 0.0); n=633 | NOT DIFFERENT |
| bottled (no retreat required): stand at a doorway or beside a door, monsters in the corridor | 0.4 (0.2 to 0.6); n=3980 | 1.3 (0.6 to 1.9); n=633 | NOT DIFFERENT |
| fought where first met (stand within 1 square of the sighting square) | 55.7 (53.1 to 57.9); n=3980 | 69.5 (66.1 to 73.2); n=633 | strong lower |
| hero at a door-class stand square | 42.2 (39.6 to 45.0); n=3980 | 47.7 (43.8 to 52.6); n=633 | NOT DIFFERENT |
| all engaged species faster than the hero (speed over 12) | 7.7 (6.5 to 9.0); n=3980 | 10.6 (7.5 to 14.9); n=633 | NOT DIFFERENT |
| all engaged species at speed 12 or faster | 20.2 (18.7 to 22.2); n=3980 | 31.8 (27.7 to 36.0); n=633 | strong lower |
| some engaged species slower than the hero (speed under 12) | 79.8 (77.6 to 81.4); n=3980 | 68.2 (64.2 to 72.9); n=633 | strong higher |

Moves between first sighting and the stand in lures: strong median 2.0 (quartiles 2.0 to 2.0, n=1), ordinary median None (n=0).

Outcome by how the stand came about (strong / ordinary):

| pattern | stands s/o | max adjacent attackers, mean | mean adjacent attackers | min HP fraction | hero kills | died within 50 turns % | open squares at the stand |
|---|---|---|---|---|---|---|---|
| lure (retreat, door-class stand, monsters in corridor) | 1 / 0 | 1.0 / None | 0.21 / None | 0.98 / None | 3.0 / None | 0.0 / None | 6.0 / None |
| bottled without a retreat | 16 / 8 | 2.31 / 1.5 (strong higher) | 1.56 / 0.97 | 0.85 / 0.8 | 2.19 / 1.62 | 0.0 / 0.0 | 5.25 / 4.75 |
| retreated, other stand | 339 / 27 | 2.42 / 1.78 (strong higher) | 1.64 / 1.23 (strong higher) | 0.8 / 0.67 (strong higher) | 4.3 / 1.48 (strong higher) | 1.8 / 14.8 (strong lower) | 5.11 / 5.0 |
| fought where first met | 2206 / 434 | 2.58 / 2.29 (strong higher) | 1.57 / 1.38 (strong higher) | 0.85 / 0.71 (strong higher) | 4.11 / 2.33 (strong higher) | 1.7 / 5.3 (strong lower) | 5.28 / 5.42 |
| moved, did not retreat, not bottled | 1488 / 172 | 2.3 / 2.15 | 1.52 / 1.32 (strong higher) | 0.86 / 0.76 (strong higher) | 5.26 / 2.91 (strong higher) | 0.7 / 5.2 (strong lower) | 5.49 / 6.09 (strong lower) |

### Hero place by monster place at first sighting (share of crowds, strong / ordinary %)

| hero \ monsters | room | doorway | corridor | mixed | unknown |
|---|---|---|---|---|---|
| room (hero) | 56.2 / 55.1 | 0.2 / 0.0 (strong higher) | 2.3 / 3.0 | 2.9 / 5.2 (strong lower) | 3.8 / 1.1 (strong higher) |
| doorway (hero) | 20.8 / 17.5 | 0.1 / 0.0 | 0.3 / 0.6 | 0.7 / 1.4 | 1.9 / 0.2 (strong higher) |
| corridor (hero) | 5.4 / 10.4 (strong lower) | 0.0 / 0.0 | 2.6 / 3.0 | 1.9 / 1.4 | 0.9 / 0.9 |

### Hero place by monster place at stand (share of crowds, strong / ordinary %)

| hero \ monsters | room | doorway | corridor | mixed | unknown |
|---|---|---|---|---|---|
| room (hero) | 64.0 / 61.9 | 0.1 / 0.0 (strong higher) | 1.6 / 1.4 | 2.1 / 2.4 | 0.9 / 0.0 (strong higher) |
| doorway (hero) | 22.9 / 23.5 | 0.0 / 0.0 | 0.2 / 0.6 | 0.7 / 1.7 | 0.3 / 0.0 (strong higher) |
| corridor (hero) | 2.7 / 3.6 | 0.0 / 0.0 | 2.9 / 2.8 | 1.6 / 1.9 | 0.0 / 0.0 |

### Transitions: cell at first sighting to cell at the stand (top 3 destinations; sighting cells with 40 or more strong crowds; full matrix in the json)

| sighting cell (hero x monsters) | strong n | strong goes to | ordinary n | ordinary goes to |
|---|---|---|---|---|
| room x room | 2237 | room x room 85%, doorway x room 11%, room x mixed 1% | 349 | room x room 85%, doorway x room 12%, room x mixed 1% |
| doorway x room | 827 | doorway x room 64%, room x room 35%, corridor x room 0% | 111 | doorway x room 63%, room x room 34%, room x mixed 1% |
| corridor x room | 216 | room x room 37%, corridor x room 24%, doorway x room 19% | 66 | doorway x room 39%, room x room 32%, corridor x room 21% |
| room x unknown | 153 | room x room 63%, doorway x room 18%, room x unknown 10% | 7 | doorway x room 57%, room x room 29%, doorway x corridor 14% |
| room x mixed | 117 | room x room 57%, room x mixed 20%, doorway x room 9% | 33 | room x room 79%, room x mixed 12%, doorway x mixed 3% |
| corridor x corridor | 105 | corridor x corridor 56%, corridor x mixed 13%, room x room 10% | 19 | corridor x corridor 79%, corridor x mixed 11%, corridor x room 5% |
| room x corridor | 91 | room x corridor 36%, room x room 32%, corridor x corridor 11% | 19 | room x room 32%, room x corridor 26%, room x mixed 21% |
| doorway x unknown | 77 | room x room 45%, doorway x room 31%, room x unknown 12% | 1 | doorway x mixed 100% |
| corridor x mixed | 76 | room x room 21%, corridor x mixed 21%, corridor x corridor 21% | 9 | corridor x mixed 33%, room x room 22%, room x corridor 11% |

### Doorway stands by side

Stands whose stand square is the doorway itself, a room square beside a door or a corridor square beside an opening. Hero in the doorway: the two ends of the passage are the sides (a side with 2 or more open squares of its 3 is a room, else a corridor); crowd side = where the hostile letters within 3 squares are over the first 5 turns of the stand. Hero beside the door: crowd on the hero's own side of the door line, through the door (far side or in the doorway), or mixed (neither holds two thirds). Door behind the hero = door and crowd centroid on opposite sides of the hero. Retreat through the door = within 20 turns a screen shows the hero on the far side of the door line (beside the door) or at the end of the passage away from the crowd (in the doorway). Door closed = "The door closes." within 20 turns (lock.c:1040).

C facts (NetHack 5.0 tree): the hero attacks before the movement test (hack.c:1987 do_attack, test_move at 2843), and monsters attack any adjacent square including diagonals (mon.c:2476-2483 monnear; only grid-bug forms are excluded); neither side can MOVE diagonally into or out of a doorway that has a door or a broken wall frame. So a hero in a doorway can be hit diagonally from the room side (up to 3 attackers) but from one square on the corridor side, and monsters on the room side cannot step past; a hero on the corridor side of a door is attacked from one square at a time if the corridor is 1 wide. The real limit is the open squares next to the hero on the crowd's side.

| hero position | crowd side | stands s/o | max adjacent attackers, mean (strong / ordinary) | 3 or more adjacent at the peak % (strong / ordinary) | min HP fraction (strong / ordinary) | hero kills (strong / ordinary) | died within 50 turns % (strong / ordinary) | retreated through the door within 20 turns % (strong / ordinary) | door closed within 20 turns % (strong / ordinary) |
|---|---|---|---|---|---|---|---|---|
| hero in the doorway: all | 953 / 160 | 2.2 / 2.03 | 34.8 / 19.4 (strong higher) | 0.85 / 0.73 (strong higher) | 5.5 / 2.87 (strong higher) | 0.6 / 8.1 (strong lower) | 40.5 / 55.0 (strong lower) | 1.5 / 0.6 |
| hero in the doorway | crowd in the room | 329 / 51 | 2.18 / 1.92 (strong higher) | 32.8 / 13.7 (strong higher) | 0.83 / 0.76 | 5.49 / 2.96 (strong higher) | 0.3 / 5.9 (strong lower) | 50.2 / 52.9 | 1.5 / 0.0 (strong higher) |
| hero in the doorway | crowd in the corridor | 33 / 2 | 1.76 / 1.5 | 24.2 / 0.0 (strong higher) | 0.8 / 0.73 | 6.27 / 3.0 | 0.0 / 0.0 | 54.5 / 100.0 (strong lower) | 0.0 / 0.0 |
| hero in the doorway | crowd on one side of a room-room door | 336 / 89 | 2.38 / 2.09 (strong higher) | 41.1 / 23.6 (strong higher) | 0.87 / 0.75 (strong higher) | 5.86 / 2.98 (strong higher) | 0.3 / 9.0 (strong lower) | 50.6 / 59.6 | 1.8 / 1.1 |
| hero in the doorway | crowd on one side of a corridor-corridor door | 91 / 6 | 1.37 / 1.5 | 3.3 / 0.0 | 0.88 / 0.64 (strong higher) | 4.44 / 1.33 (strong higher) | 1.1 / 0.0 | 36.3 / 100.0 (strong lower) | 0.0 / 0.0 |
| hero in the doorway | mixed | 164 / 12 | 2.45 / 2.42 | 45.7 / 25.0 | 0.83 / 0.54 (strong higher) | 5.24 / 2.42 (strong higher) | 1.8 / 16.7 | 0.0 / 0.0 | 1.8 / 0.0 (strong higher) |
| room beside the door: all | 659 / 118 | 2.37 / 2.02 (strong higher) | 40.8 / 24.6 (strong higher) | 0.86 / 0.71 (strong higher) | 5.41 / 2.57 (strong higher) | 1.8 / 5.1 | 38.5 / 34.7 | 1.4 / 3.4 |
| room beside the door | crowd on the hero's own side | 423 / 79 | 2.65 / 2.15 (strong higher) | 50.1 / 29.1 (strong higher) | 0.86 / 0.7 (strong higher) | 5.21 / 2.7 (strong higher) | 1.4 / 3.8 | 35.5 / 34.2 | 1.4 / 3.8 |
| room beside the door | crowd through the door (far side or in the doorway) | 132 / 21 | 1.48 / 1.38 | 8.3 / 4.8 | 0.88 / 0.74 (strong higher) | 5.58 / 2.81 (strong higher) | 0.8 / 4.8 | 47.0 / 42.9 | 2.3 / 0.0 (strong higher) |
| room beside the door | mixed | 104 / 18 | 2.38 / 2.17 | 44.2 / 27.8 | 0.79 / 0.71 | 6.04 / 1.72 (strong higher) | 4.8 / 11.1 | 40.4 / 27.8 | 0.0 / 5.6 |
| corridor beside the door: all | 23 / 7 | 2.43 / 1.71 | 39.1 / 14.3 | 0.92 / 0.78 | 3.09 / 2.0 | 0.0 / 0.0 | 52.2 / 28.6 | 0.0 / 0.0 |
| corridor beside the door | crowd on the hero's own side | 13 / 4 | 2.85 / 1.75 | 53.8 / 25.0 | 0.89 / 0.86 | 3.69 / 2.5 | 0.0 / 0.0 | 30.8 / 25.0 | 0.0 / 0.0 |
| corridor beside the door | crowd through the door (far side or in the doorway) | 4 / 2 | 1.25 / 2.0 (strong lower) | 0.0 / 0.0 | 0.98 / 0.61 | 2.75 / 1.0 | 0.0 / 0.0 | 50.0 / 50.0 | 0.0 / 0.0 |
| corridor beside the door | mixed | 6 / 1 | 2.33 / 1.0 | 33.3 / 0.0 | 0.95 / 0.83 | 2.0 / 2.0 | 0.0 / 0.0 | 100.0 / 0.0 | 0.0 / 0.0 |
| room beside the door | door behind the hero | 383 / 71 | 2.61 / 2.06 (strong higher) | 49.1 / 25.4 (strong higher) | 0.86 / 0.72 (strong higher) | 5.55 / 2.82 (strong higher) | 0.8 / 2.8 | 37.1 / 33.8 | 1.6 / 2.8 |
| room beside the door | crowd has the door | 276 / 47 | 2.04 / 1.96 | 29.3 / 23.4 | 0.85 / 0.7 (strong higher) | 5.22 / 2.19 (strong higher) | 3.3 / 8.5 | 40.6 / 36.2 | 1.1 / 4.3 |
| corridor beside the door | door behind the hero | 12 / 4 | 2.92 / 1.75 | 58.3 / 25.0 | 0.88 / 0.86 | 3.92 / 2.5 | 0.0 / 0.0 | 33.3 / 25.0 | 0.0 / 0.0 |
| corridor beside the door | crowd has the door | 11 / 3 | 1.91 / 1.67 | 18.2 / 0.0 | 0.97 / 0.68 | 2.18 / 1.33 | 0.0 / 0.0 | 72.7 / 33.3 | 0.0 / 0.0 |
| ONE-AT-A-TIME CASE: corridor beside the door, crowd coming through it | 4 / 2 | 1.25 / 2.0 (strong lower) | 0.0 / 0.0 | 0.98 / 0.61 | 2.75 / 1.0 | 0.0 / 0.0 | 50.0 / 50.0 | 0.0 / 0.0 |

Hostile letters adjacent at the peak, by position:

| hero position | adjacent at peak | strong % | ordinary % | verdict |
|---|---|---|---|---|
| hero in the doorway | 1 | 21.9 (19.1 to 26.1); n=953 | 20.0 (14.1 to 26.2); n=160 | NOT DIFFERENT |
| hero in the doorway | 2 | 41.7 (38.4 to 44.1); n=953 | 60.6 (54.1 to 66.9); n=160 | strong lower |
| hero in the doorway | 3 | 26.9 (23.8 to 29.2); n=953 | 16.9 (11.4 to 22.1); n=160 | strong higher |
| hero in the doorway | 4 or more | 8.0 (6.5 to 9.5); n=953 | 2.5 (0.7 to 4.6); n=160 | strong higher |
| room beside the door | 1 | 24.3 (21.3 to 26.8); n=659 | 30.5 (23.5 to 38.2); n=118 | NOT DIFFERENT |
| room beside the door | 2 | 33.7 (30.6 to 36.6); n=659 | 43.2 (35.4 to 50.0); n=118 | NOT DIFFERENT |
| room beside the door | 3 | 25.3 (22.5 to 28.9); n=659 | 17.8 (12.9 to 23.4); n=118 | NOT DIFFERENT |
| room beside the door | 4 or more | 15.5 (13.2 to 18.1); n=659 | 6.8 (3.7 to 9.8); n=118 | strong higher |
| corridor beside the door | 1 | 30.4 (18.2 to 45.0); n=23 | 42.9 (12.5 to 83.3); n=7 | NOT DIFFERENT |
| corridor beside the door | 2 | 30.4 (15.8 to 45.8); n=23 | 42.9 (0.0 to 75.0); n=7 | NOT DIFFERENT |
| corridor beside the door | 3 | 17.4 (5.0 to 29.4); n=23 | 14.3 (0.0 to 42.9); n=7 | NOT DIFFERENT |
| corridor beside the door | 4 or more | 21.7 (7.7 to 36.4); n=23 | 0.0 (0.0 to 0.0); n=7 | strong higher |


## Backing into tighter squares during a fight

**Verdict.** Heroes seldom back into a tighter square mid-fight: 7.9% of strong decisions and 6.9% of ordinary ones. Falling HP does not raise the rate (strong above 0.75 HP 7.8%, below 0.33 HP 8.5%; the cells are within each other's intervals or too thin to separate). A bigger crowd raises it a little (strong, full health: 2 hostiles 6.5%, 6+ hostiles 10.1%). A tighter square is within 3 steps in most decisions (strong 72.3%, ordinary 80.8%), so geography is not the limit; where one exists the rate is 9.3% strong, 8.1% ordinary, and a corridor square is within 3 steps in only 12.5% of strong and 27.1% of ordinary decisions. Most retreats are one square, to room floor with fewer open neighbours (a wall or corner) rather than into a doorway or corridor. Retreaters have about 0.2 to 0.3 fewer adjacent hostiles 5 turns later than stayers of the same HP band and crowd size, and the same minimum HP and death rate; this is selection (the hero chooses the moment) and partly mechanical (the hero has moved), so it does not show that retreating works.

Decisions: screens with 2 or more engaged hostile letters within 2 squares and 1 or more adjacent, hero on a room, doorway or stairs square (cave levels left out); n = decisions (strong / ordinary), intervals are account resamples. "Tighter" = the hero's next screen (at most 2 turns later) shows the hero on a square with fewer open neighbours than before. Definitions, the reach test (3 steps on the 9x9 grid the rescan stores on fight screens) and the action order are in the `tools/crowds_retreat.py` docstring.

### Rate of retreat to a tighter square (% of decisions, strong / ordinary)

| HP band \ hostiles within 2 | 2 | 3 | 4-5 | 6+ |
|---|---|---|---|---|
| above 0.75 | 6.5 / 5.6; n 21561 / 5451 | 8.1 / 10.7 (strong lower); n 9180 / 1050 | 8.7 / 5.7 (strong higher); n 8540 / 562 | 10.1 / 12.0; n 8927 / 158 |
| 0.5 to 0.75 | 5.6 / 6.6; n 3579 / 1707 | 7.8 / 10.1; n 1732 / 396 | 9.3 / 11.2; n 1967 / 178 | 8.8 / 9.4; n 3028 / 32 |
| 0.33 to 0.5 | 7.1 / 7.0; n 875 / 610 | 9.8 / 10.8; n 419 / 148 | 9.0 / 4.8; n 565 / 62 | 9.6 / 0.0 (strong higher); n 1134 / 13 |
| below 0.33 | 10.5 / 6.6; n 468 / 409 | 9.3 / 8.3; n 183 / 84 | 9.5 / 18.4; n 283 / 38 | 6.3 / 0.0 (strong higher); n 603 / 7 |

### What the hero does next (% of decisions, strong / ordinary)

| decisions | n s/o | stay and fight | tighter square | elsewhere | stairs, item, Elbereth, prayer |
|---|---|---|---|---|---|
| all decisions | 63044 / 10905 | 68.7 / 77.2 (strong lower) | 7.9 / 6.9 | 17.3 / 10.4 (strong higher) | 6.1 / 5.4 |
| HP above 0.75 | 48208 / 7221 | 69.7 / 79.2 (strong lower) | 7.8 / 6.5 (strong higher) | 17.3 / 10.1 (strong higher) | 5.2 / 4.2 |
| HP 0.5 to 0.75 | 10306 / 2313 | 68.1 / 77.0 (strong lower) | 7.6 / 7.6 | 16.7 / 10.1 (strong higher) | 7.6 / 5.3 |
| HP 0.33 to 0.5 | 2993 / 833 | 61.4 / 70.1 | 8.8 / 7.4 | 19.3 / 13.0 (strong higher) | 10.5 / 9.5 |
| HP below 0.33 | 1537 / 538 | 57.8 / 62.6 | 8.5 / 7.6 | 17.0 / 13.0 | 16.7 / 16.7 |
| hostiles within 2: 2 | 26483 / 8177 | 74.2 / 78.9 (strong lower) | 6.4 / 6.0 | 15.0 / 10.2 (strong higher) | 4.3 / 5.0 |
| hostiles within 2: 3 | 11514 / 1678 | 69.8 / 71.9 | 8.1 / 10.4 (strong lower) | 16.6 / 11.7 (strong higher) | 5.5 / 6.0 |
| hostiles within 2: 4-5 | 11355 / 840 | 65.9 / 73.5 (strong lower) | 8.8 / 7.4 | 18.6 / 10.6 (strong higher) | 6.7 / 8.6 |
| hostiles within 2: 6+ | 13692 / 210 | 59.5 / 71.4 (strong lower) | 9.6 / 10.5 | 21.4 / 10.5 (strong higher) | 9.4 / 7.6 |
| hero in a doorway | 16362 / 2480 | 73.9 / 77.0 | 7.3 / 10.6 (strong lower) | 12.7 / 7.4 (strong higher) | 6.1 / 5.0 |
| hero in a room | 46682 / 8425 | 66.9 / 77.3 (strong lower) | 8.1 / 5.8 (strong higher) | 18.9 / 11.3 (strong higher) | 6.1 / 5.6 |

### Is geography the limit? Reachable tighter squares and the retreat rate

|  | strong % | ordinary % | verdict |
|---|---|---|---|
| a tighter square within 3 steps (share of decisions) | 72.3 (69.0 to 74.9); n=63044 | 80.8 (76.4 to 84.8); n=10905 | strong lower |
|   retreat rate among decisions with one | 9.3 (8.9 to 9.9); n=45573 | 8.1 (7.5 to 8.7); n=8815 | strong higher |
|   retreat rate among decisions without one | 4.0 (3.2 to 5.1); n=17471 | 1.6 (1.2 to 2.1); n=2090 | strong higher |
| a tighter square 1 step away (share of decisions) | 53.1 (50.3 to 55.3); n=63044 | 60.8 (57.2 to 64.1); n=10905 | strong lower |
|   retreat rate among decisions with one | 11.9 (11.2 to 12.6); n=33445 | 10.6 (9.9 to 11.3); n=6630 | NOT DIFFERENT |
|   retreat rate among decisions without one | 3.3 (2.8 to 4.2); n=29599 | 1.1 (0.8 to 1.4); n=4275 | strong higher |
| a corridor square within 3 steps (share of decisions) | 12.5 (10.6 to 15.0); n=63044 | 27.1 (23.1 to 31.0); n=10905 | strong lower |
|   retreat rate among decisions with one | 9.9 (9.0 to 10.8); n=7891 | 11.0 (10.0 to 12.3); n=2957 | NOT DIFFERENT |
|   retreat rate among decisions without one | 7.6 (7.1 to 8.2); n=55153 | 5.3 (4.8 to 5.9); n=7948 | strong higher |

### Retreat rate when a tighter square is within 3 steps (% of decisions, strong / ordinary)

| HP band \ hostiles within 2 | 2 | 3 | 4-5 | 6+ |
|---|---|---|---|---|
| above 0.75 | 7.7 / 6.7; n 16872 / 4431 | 9.4 / 12.2; n 7303 / 879 | 9.8 / 6.5 (strong higher); n 6613 / 464 | 13.1 / 14.3; n 5482 / 126 |
| 0.5 to 0.75 | 7.0 / 8.0; n 2680 / 1357 | 9.1 / 12.1; n 1262 / 323 | 10.6 / 13.8; n 1326 / 138 | 12.0 / 12.5; n 1493 / 16 |
| 0.33 to 0.5 | 8.5 / 8.3; n 633 / 481 | 11.4 / 14.4; n 289 / 104 | 14.0 / 4.9 (strong higher); n 342 / 41 | 13.3 / 0.0 (strong higher); n 465 / 10 |
| below 0.33 | 12.3 / 7.1; n 333 / 340 | 8.6 / 9.9; n 128 / 71 | 13.9 / 24.1; n 151 / 29 | 9.0 / 0.0; n 201 / 5 |

### What a retreat looks like

| cohort | retreat decisions | squares moved | open neighbours new (old) | new square is | runs |
|---|---|---|---|---|---|
| strong | 4960 | 89% one square, 11% two | mean 4.25 (old 6.12) | 27% to a doorway, 4% to a corridor square, 68% to room floor | 5% are the 2nd or later tighter step in a row |
| ordinary | 749 | 99% one square, 1% two | mean 3.84 (old 5.69) | 21% to a doorway, 23% to a corridor square, 55% to room floor | 8% are the 2nd or later tighter step in a row |

### Outcome of retreating against staying, matched on HP band and crowd size

Each decision's outcome minus the mean outcome of stayers of its own cohort in its HP band x crowd size cell, averaged over the group (cells with 10 or more stayers). Mean difference with an account-resampled interval. This is selection: a hero retreats after seeing how the fight is going, so a retreat that follows a bad turn looks worse and one that follows a good turn looks better; the matched cell holds HP band and crowd size fixed, not the unseen reason.

| cohort | action | decisions | adjacent hostiles 5 turns later minus now | min HP fraction in the next 20 turns | min HP fraction in the next 20 turns minus HP now | died within 50 turns |
|---|---|---|---|---|---|---|
| strong | tighter | 4960 | -0.279 (-0.343 to -0.208); n=4706 | -0.001 (-0.017 to 0.012); n=4960 | -0.000 (-0.013 to 0.01); n=4960 | -0.004 (-0.01 to 0.003); n=4960 |
| strong | elsewhere | 10917 | 0.180 (0.099 to 0.257); n=10256 | 0.003 (-0.012 to 0.017); n=10917 | 0.004 (-0.009 to 0.016); n=10917 | 0.000 (-0.007 to 0.009); n=10917 |
| strong | escape | 3837 | -0.131 (-0.235 to -0.045); n=3575 | -0.020 (-0.037 to -0.005); n=3837 | -0.009 (-0.023 to 0.005); n=3837 | 0.027 (0.01 to 0.053); n=3837 |
| ordinary | tighter | 749 | -0.181 (-0.267 to -0.109); n=686 | 0.003 (-0.021 to 0.028); n=749 | 0.005 (-0.017 to 0.028); n=749 | 0.005 (-0.016 to 0.024); n=749 |
| ordinary | elsewhere | 1139 | 0.051 (-0.014 to 0.115); n=1017 | 0.005 (-0.015 to 0.026); n=1138 | 0.002 (-0.018 to 0.019); n=1138 | 0.001 (-0.016 to 0.02); n=1138 |
| ordinary | escape | 594 | -0.085 (-0.202 to 0.02); n=497 | -0.008 (-0.032 to 0.011); n=588 | 0.009 (-0.013 to 0.028); n=588 | -0.020 (-0.039 to 0.001); n=588 |

### Where a crowd starts and where it ends (hero place at the first and the last screen of the crowd, first 30 turns; share of crowds starting in each place)

| start -> end | strong % | ordinary % | verdict |
|---|---|---|---|
| room -> room | 91.7 (90.5 to 92.9); n=2245 | 92.7 (90.2 to 95.0); n=522 | NOT DIFFERENT |
| room -> doorway | 7.5 (6.3 to 8.8); n=2245 | 6.7 (4.7 to 9.0); n=522 | NOT DIFFERENT |
| room -> corridor | 0.8 (0.5 to 1.1); n=2245 | 0.6 (0.0 to 1.1); n=522 | NOT DIFFERENT |
| doorway -> room | 28.9 (26.1 to 32.2); n=1156 | 13.2 (8.5 to 18.2); n=204 | strong higher |
| doorway -> doorway | 70.1 (66.3 to 73.1); n=1156 | 84.8 (78.9 to 89.3); n=204 | strong lower |
| doorway -> corridor | 1.0 (0.6 to 1.6); n=1156 | 2.0 (0.5 to 3.8); n=204 | NOT DIFFERENT |
| corridor -> room | 16.9 (11.9 to 22.8); n=124 | 5.1 (0.0 to 10.6); n=59 | strong higher |
| corridor -> doorway | 5.6 (1.6 to 9.1); n=124 | 8.5 (3.0 to 14.5); n=59 | NOT DIFFERENT |
| corridor -> corridor | 77.4 (71.5 to 84.0); n=124 | 86.4 (78.1 to 93.7); n=59 | NOT DIFFERENT |


## Caveats

- Recordings are partial and ascender pieces are weighted toward later play: strong crowds are mostly Dlvl 10+ (2,984 of 3,804), ordinary mostly Dlvl 1-9 (801 of 923), so cohort rows pooled over stage mix depth with skill; the stage rows and the by-group rows are the fair comparison.
- The stand square is the square with most of the hero's attacks in the first 30 turns of the crowd, read from the screen before each key; a hero who moves while fighting has several squares and the mode is taken. The recordings hold output only, so keys are inferred from the next screen (as in the combat analysis).
- Position classes are read from the glyphs the screen shows. A square is closed when blank, wall or boulder; unlit floor never displayed reads as closed, so dark rooms can look narrower, and the ring two squares out (used for "next to a doorway") is not shown in the dark. The glyph under the hero comes from what that square showed earlier on the level (cells within 2 of the hero at every command wait, within 7 when a monster is in view); a square first reached by teleport or falling, or one covered by an object, has no known glyph and falls back to geometry (corridor when only # and no floor around). Monsters standing next to the hero hide the terrain under them, so a doorway or wall behind a monster is read as open or not a wall. Doorway = a door glyph under the hero, or walls on two opposite sides with an open square on a third; this also catches gaps in a wall that are not doors.
- Cave levels (the Gnomish Mines and the like) have no rooms or corridors: a stay on a level with 30 or more screens and no corridor or door glyph beside the hero is labelled "cave level" and its position classes are folded into that label (stairs kept); this is a heuristic and can mislabel a very short Mines visit as a room.
- The scan has no branch, so the elemental planes and the Astral Plane, which the status parse reads as Dlvl 1-4, are removed (Dlvl 1-4 at XL 14 or more, or elemental and vortex plane monsters in the crowd): 1,442 crowds, 672 single fights and 17,587 decisions dropped.
- "Hostile" is an inference: a letter not drawn underlined or reversed (the pet highlight) whose species has an open combat episode; peaceful monsters of an engaged species and a pet drawn without highlight count as hostile. F is left out.
- Crowd measures (stand square, minimum HP, kills, actions) cover the first 30 turns of a crowd; hero kills include kills in the 3 turns after, and kills per crowd are skewed by a few long wipe-outs (the mean is above the median).
- Moving to a stand is chosen with knowledge of how the fight is going: the comparison with crowds that never moved is selection-prone. Ordinary players move mostly when already hurt (min HP 0.13 lower, deaths 7 points higher than comparable stayers); strong players move at no cost (min HP unchanged, deaths 1 point lower). Neither is the effect of the square.
- First-3-turn tactics are chosen in response to the crowd: stairs, Elbereth, prayer and items are used when the fight is already going badly, so their lower minimum HP does not show they cause it; step-away and stand-and-melee are the only tactics chosen about equally often at all HP levels. Holding stage, start HP and monster group fixed does not remove this selection.
- Elbereth: the action is read from the engrave prompt ending in Elbereth; about 3 in 4 engravings are made with no engaged hostile within 2 squares (resting or precaution), and about two thirds are followed by another within 30 turns, so a count of engravings is not a count of emergencies. "Fled or killed" is no hostile letter next to the hero 5 turns later. Elbereth scuffing by monsters fleeing is not in this source (SOURCE_CHECKS); the engraving is erased by the hero's own attacks, which 44% of strong engravings in a low-HP fight are followed by within 10 turns.
- Unseen-target volleys: a throw or fire counts as unseen when the status line shows Blind, the result line names "it", or no monster letter is on the screen at the last sample; a throw at a monster beyond the 7-square window or around a corner is counted only if no letter is drawn. Melee at "it" counts "You hit/miss/kill it".
- Intervals are 5th to 95th percentile of 400 account resamples; ordinary has 186 accounts and 923 crowds, so group-by-stage cells for ordinary are small (soldier ant, soldier, beetle cells have 4 to 11 crowds and are not evidence).

## Source checks (NetHack 5.0 tree, nethack-c/upstream/src)

- Elbereth scares (onscary): nethack-c/upstream/src/monmove.c:241-302. Humans (S_HUMAN, so @) and unique monsters ignore magical scaring at monmove.c:259-261; shopkeepers in their shop and priests in their temple at 266-268; the Elbereth rule itself (sengr_at strict, hero on the square, not shopkeeper, guard, blind, peaceful, minotaur, Gehennom, endgame) at 295-302 (minotaur at 301).
- strict Elbereth text: engrave.c:251-262 (sengr_at: the engraving must be exactly Elbereth, case-insensitive, engr_time reached).
- monster scared and flees: monmove.c:535-567 (distfleeck: a nearby monster that sees onscary(u.ux,u.uy) gets scared=1 and monflee(rnd(10) or rnd(100))); dochug skips its melee attack when scared, monmove.c:968.
- attacking erases Elbereth: mon.c:4262-4285 (setmangry via_attack: hero standing on Elbereth who attacks a monster vulnerable to it loses alignment and "The engraving beneath you fades", del_engr_at); also u_wipe_engr at uhitm.c:553, dothrow.c:138, dokick.c:1384, apply.c:3561, dig.c:1335; monsters wipe dust under their own feet at monmove.c:734.
- no scuff when a monster flees: every sengr_at("Elbereth") call in src: mon.c:4267, monmove.c:295, teleport.c:75 (none erases on a monster fleeing); the user note that 5.0 scuffs on flee is not in this tree.
- diagonal attacks into doorways: monnear, mon.c:2476-2483: a monster attacks any square at distance 1 or diagonal except grid-bug forms (NODIAG); the hero attacks before the movement test, hack.c:1987 (do_attack) against test_move at hack.c:2843; so a doorway does not remove the diagonal room-side attackers and the open-square count, not the doorway label, is what limits attackers.
- ray and scroll messages used as flags: zap.c:71-77 (flash_types: "sleep ray", "bolt of fire", "bolt of cold", "death ray", "bolt of lightning", "magic missile"); zap.c:2860 ("The sleep ray hits you!"); read.c:1476-1486 (scare monster read: "You hear maniacal laughter in the distance" or "sad wailing" when confused or cursed).

## Candidate book sentences

- Strong players start moving 45% of the time when a crowd arrives, against 30% for ordinary players, and walk 5 or more squares to their stand in 5% of crowds against 1%.
- Doorways and the room squares beside them hold 42% of strong stands and 39% of ordinary stands; corridors hold 3% of strong stands and 7% of ordinary stands.
- Ordinary players stand on or beside stairs in 10% of crowds against 4% for strong players, and 72% of their stands on the stairs end by taking them.
- The square does not decide the outcome inside a cohort: strong crowds bottom out at 85% of HP and ordinary crowds at 71% whether the stand is a doorway, a wall or open floor.
- No opening move beats standing and fighting: stepping away ties it on minimum HP, and Elbereth, stairs, prayer and items all end lower because they are used when the crowd is already winning.
