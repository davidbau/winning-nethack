# Crowds: where strong players stand when several monsters come at once

Made by `tools/crowds_scan.py` (scan on quadro from the rescan of `tools/crowds_rescan.py`; analysis in `tools/crowds_analysis.py`). Definitions are in the `tools/crowds_scan.py` docstring.

- strong: 868 pieces, 186 accounts, 3804 crowd moments; ordinary: 515 pieces, 186 accounts, 923 crowd moments. Observed turns: 3005047 strong, 2582129 ordinary. Crowds per 1,000 observed turns: 1.27 strong, 0.36 ordinary.


## Findings

Crowd = 3 or more hostile letters within 2 squares of the hero at a screen where the game waits for a key; the first 30 turns are measured. After dropping the elemental planes: 3,804 strong crowds (868 pieces, 186 accounts) and 923 ordinary crowds (515 pieces, 186 accounts). Intervals are 5th to 95th percentile over account resamples; "NOT DIFFERENT" means they overlap. Stand square tables are first because the main question is where the hero decides to fight.

1. Where the hero stands (table 1): doorways and the room squares beside them hold 42% of strong stands and 39% of ordinary stands (NOT DIFFERENT). Room wall or corner 14% and 14%. Open room floor 23% and 18%. A cave level (Mines-like, no rooms) 15% and 14%. Corridors hold 3% of strong stands and 6% of ordinary stands (strong lower); no corridor class (straight, bend, dead end) has even 1% of stands, a junction 1.8% and 4.4%. Nobody in either group hunts for a corridor in a crowd.
2. Open squares, not labels, limit attackers (source checks: monsters and the hero attack diagonally through doorways). A stand with 2 or fewer open squares is 7.0% of strong stands and 4.2% of ordinary stands (strong higher); the mean is 5.5 and 5.65 open squares (NOT DIFFERENT). Strong players are at a choke point when the crowd appears in 7.2% of crowds against 3.3%, and 4.9% against 2.3% reach one afterwards, but 93% of strong stands still have 3 or more open squares.
3. Whether the hero moves (table 2): 54.5% of strong crowds and 69.9% of ordinary crowds never see the hero change square (strong lower). Strong players move 1 to 4 squares before the stand in 25% of crowds against 15%, and 5 or more in 5.4% against 1.0%. When the stand is elsewhere it is toward the monsters in 69% of strong cases and 61% of ordinary cases, away in 25% and 32% (NOT DIFFERENT); the median stand is 1 square from the start, reached in 2 turns.
4. Escape route: strong players stand on or beside the stairs in 3.9% of crowds, ordinary players in 9.6% (strong lower). 74% of ordinary stands on the stairs end by taking them, 44% of strong ones (strong lower; 77 and 51 crowds). 4.0% of strong crowds and 8.7% of ordinary crowds end in stair use. Stairs are a retreat chosen by hurt ordinary players more than a planned stand.
5. Outcome by stand square: inside a cohort the class barely matters. Strong crowds bottom out at 0.84 to 0.88 of max HP at doorways, room squares, walls, open floor and caves; ordinary at 0.71 to 0.74 for the same. The exceptions are stairs (0.72 strong, 0.48 ordinary) and room corners (0.71, 0.59), squares chosen when the fight is already going badly (small n for corners). Deaths within 50 turns: 0.7% to 1.6% for strong stands at doorways, room squares and walls; 4% to 8% for ordinary.
6. Moving against staying: strong players who move to a stand end with the same minimum HP as comparable stayers (-0.005, interval -0.027 to 0.011) and 1.3 points fewer deaths; ordinary movers end 0.13 lower with 7 points more deaths, because they move after they are hurt (selection, not an effect of the squares). By stand class the strong rows are all inside their intervals of zero except stairs and room corners (lower: chosen in trouble) and a doorway (-0.026, interval touching 0).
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
| stairs | 2.2 (1.4 to 3.0); n=3500 | 6.6 (3.7 to 10.1); n=768 | strong lower |
| next to stairs | 1.7 (1.4 to 2.1); n=3500 | 3.0 (1.9 to 4.2); n=768 | NOT DIFFERENT |
| doorway | 24.0 (21.3 to 26.3); n=3500 | 21.0 (18.4 to 24.1); n=768 | NOT DIFFERENT |
| room next to doorway | 17.9 (16.6 to 19.3); n=3500 | 17.8 (14.6 to 21.8); n=768 | NOT DIFFERENT |
| corridor next to opening | 0.3 (0.1 to 0.4); n=3500 | 0.8 (0.3 to 1.2); n=768 | NOT DIFFERENT |
| room corner | 1.0 (0.7 to 1.3); n=3500 | 0.9 (0.4 to 1.5); n=768 | NOT DIFFERENT |
| room wall | 13.3 (11.6 to 15.1); n=3500 | 13.3 (10.7 to 15.9); n=768 | NOT DIFFERENT |
| room open floor | 22.7 (20.6 to 24.8); n=3500 | 18.0 (14.9 to 20.8); n=768 | NOT DIFFERENT |
| corridor dead end | 0.0 (0.0 to 0.1); n=3500 | 0.0 (0.0 to 0.0); n=768 | NOT DIFFERENT |
| corridor straight | 0.3 (0.2 to 0.5); n=3500 | 0.4 (0.1 to 0.8); n=768 | NOT DIFFERENT |
| corridor bend | 0.2 (0.1 to 0.3); n=3500 | 0.3 (0.0 to 0.5); n=768 | NOT DIFFERENT |
| corridor junction | 1.8 (1.3 to 2.4); n=3500 | 4.4 (3.1 to 5.9); n=768 | strong lower |
| **any corridor class** | 2.6 (2.0 to 3.4); n=3500 | 5.9 (4.0 to 7.7); n=768 | strong lower |
| **doorway or room next to doorway** | 41.9 (38.5 to 44.6); n=3500 | 38.8 (35.2 to 43.5); n=768 | NOT DIFFERENT |
| **stairs or next to stairs** | 3.9 (3.1 to 4.9); n=3500 | 9.6 (6.6 to 13.5); n=768 | strong lower |
| **room wall or corner** | 14.2 (12.4 to 16.4); n=3500 | 14.2 (11.1 to 16.4); n=768 | NOT DIFFERENT |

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
| stand on stairs (share of crowds with a stand) | 2.2 (1.5 to 3.0); n=3500 | 6.6 (4.2 to 9.8); n=768 | strong lower |
|   of those: crowd ends in stair use | 44.2 (35.9 to 52.9); n=77 | 74.5 (57.1 to 86.7); n=51 | strong lower |
| stand next to stairs (share of crowds with a stand) | 1.7 (1.4 to 2.1); n=3500 | 3.0 (1.9 to 4.3); n=768 | NOT DIFFERENT |
|   of those: crowd ends in stair use | 21.7 (15.2 to 28.3); n=60 | 13.0 (3.7 to 26.1); n=23 | NOT DIFFERENT |
| stand on or next to stairs (share of crowds with a stand) | 3.9 (3.1 to 4.8); n=3500 | 9.6 (6.4 to 13.1); n=768 | strong lower |
|   of those: crowd ends in stair use | 34.3 (28.1 to 40.8); n=137 | 55.4 (39.3 to 70.1); n=74 | NOT DIFFERENT |
| any crowd ends in stair use | 4.0 (3.4 to 5.0); n=3804 | 8.7 (6.0 to 11.9); n=923 | strong lower |

### Position at the start of the crowd, moves into each class, and position at decisions

"moved into" = share of crowds in which the hero stood on a square of that class other than the starting square at some later sample.

| position | at start: strong % | ordinary % | verdict | moved into: strong % | ordinary % | verdict | decisions: strong % | ordinary % | verdict |
|---|---|---|---|---|---|---|---|---|---|
| cave level | 15.1 (13.3 to 17.4); n=3804 | 13.7 (11.4 to 15.9); n=923 | NOT DIFFERENT | 6.2 (5.2 to 7.4); n=3804 | 3.8 (2.7 to 4.7); n=923 | strong higher | 14.9 (11.7 to 17.9); n=3804 | 12.6 (9.9 to 15.2); n=923 | NOT DIFFERENT |
| stairs | 2.0 (1.4 to 2.7); n=3804 | 6.1 (3.4 to 9.0); n=923 | strong lower | 0.9 (0.6 to 1.3); n=3804 | 1.3 (0.8 to 1.9); n=923 | NOT DIFFERENT | 2.1 (1.4 to 2.9); n=3804 | 6.9 (3.5 to 11.1); n=923 | strong lower |
| next to stairs | 1.6 (1.3 to 2.0); n=3804 | 3.3 (2.1 to 4.6); n=923 | strong lower | 1.8 (1.5 to 2.3); n=3804 | 1.4 (0.8 to 2.3); n=923 | NOT DIFFERENT | 1.2 (0.9 to 1.4); n=3804 | 2.3 (1.5 to 3.1); n=923 | strong lower |
| doorway | 27.1 (24.5 to 29.5); n=3804 | 21.6 (19.2 to 24.0); n=923 | strong higher | 12.0 (10.5 to 13.4); n=3804 | 6.8 (5.3 to 8.5); n=923 | strong higher | 23.2 (19.8 to 26.3); n=3804 | 21.0 (18.3 to 24.0); n=923 | NOT DIFFERENT |
| room next to doorway | 16.2 (14.9 to 17.7); n=3804 | 17.4 (15.1 to 20.4); n=923 | NOT DIFFERENT | 19.4 (17.3 to 21.2); n=3804 | 10.9 (9.2 to 13.2); n=923 | strong higher | 18.5 (16.8 to 20.5); n=3804 | 16.8 (13.6 to 21.0); n=923 | NOT DIFFERENT |
| corridor next to opening | 0.4 (0.2 to 0.7); n=3804 | 0.8 (0.4 to 1.2); n=923 | NOT DIFFERENT | 0.9 (0.5 to 1.3); n=3804 | 0.7 (0.2 to 1.1); n=923 | NOT DIFFERENT | 0.2 (0.1 to 0.3); n=3804 | 0.5 (0.2 to 0.8); n=923 | NOT DIFFERENT |
| room corner | 0.8 (0.6 to 1.1); n=3804 | 0.8 (0.4 to 1.1); n=923 | NOT DIFFERENT | 2.8 (2.3 to 3.2); n=3804 | 0.4 (0.0 to 0.9); n=923 | strong higher | 1.1 (0.8 to 1.4); n=3804 | 1.0 (0.5 to 1.6); n=923 | NOT DIFFERENT |
| room wall | 12.6 (11.2 to 14.2); n=3804 | 12.4 (10.1 to 14.5); n=923 | NOT DIFFERENT | 14.5 (13.2 to 15.8); n=3804 | 7.2 (5.7 to 8.5); n=923 | strong higher | 12.8 (11.7 to 14.1); n=3804 | 13.6 (10.4 to 16.5); n=923 | NOT DIFFERENT |
| room open floor | 21.7 (20.1 to 23.8); n=3804 | 19.5 (16.6 to 22.6); n=923 | NOT DIFFERENT | 19.0 (17.0 to 20.8); n=3804 | 9.8 (7.9 to 12.2); n=923 | strong higher | 23.8 (21.8 to 26.1); n=3804 | 20.3 (17.0 to 23.1); n=923 | NOT DIFFERENT |
| corridor dead end | 0.0 (0.0 to 0.0); n=3804 | 0.1 (0.0 to 0.3); n=923 | NOT DIFFERENT | 0.1 (0.0 to 0.2); n=3804 | 0.0 (0.0 to 0.0); n=923 | strong higher | 0.0 (0.0 to 0.0); n=3804 | 0.0 (0.0 to 0.0); n=923 | NOT DIFFERENT |
| corridor straight | 0.4 (0.2 to 0.5); n=3804 | 0.4 (0.1 to 0.8); n=923 | NOT DIFFERENT | 0.4 (0.2 to 0.5); n=3804 | 0.2 (0.0 to 0.5); n=923 | NOT DIFFERENT | 0.2 (0.1 to 0.4); n=3804 | 0.4 (0.2 to 0.7); n=923 | NOT DIFFERENT |
| corridor bend | 0.1 (0.0 to 0.3); n=3804 | 0.2 (0.0 to 0.4); n=923 | NOT DIFFERENT | 0.3 (0.1 to 0.5); n=3804 | 0.1 (0.0 to 0.4); n=923 | NOT DIFFERENT | 0.2 (0.1 to 0.3); n=3804 | 0.2 (0.0 to 0.4); n=923 | NOT DIFFERENT |
| corridor junction | 1.8 (1.4 to 2.3); n=3804 | 3.9 (2.7 to 5.4); n=923 | strong lower | 1.5 (1.1 to 1.8); n=3804 | 1.3 (0.8 to 1.9); n=923 | NOT DIFFERENT | 1.8 (1.3 to 2.5); n=3804 | 4.5 (2.7 to 6.7); n=923 | strong lower |

Mean open squares around the hero:

|  | strong | ordinary | verdict |
|---|---|---|---|
| open squares at the start | 5.48 (5.4 to 5.57); n=3804 | 5.73 (5.59 to 5.88); n=923 | strong lower |
| open squares at the stand | 5.5 (5.39 to 5.58); n=3500 | 5.65 (5.51 to 5.82); n=768 | NOT DIFFERENT |
| fewest open squares reached in the crowd | 5.01 (4.91 to 5.1); n=3804 | 5.43 (5.28 to 5.6); n=923 | strong lower |

### Outcome by stand square class (pooled over stage; see the stage-controlled table below)

| cohort | stand square | crowds | minimum HP fraction, mean | hero kills per crowd | died within 50 turns % | cleared % | left level % |
|---|---|---|---|---|---|---|---|
| strong | cave level | 514 | 0.84 (0.82 to 0.87); n=514 | 3.65 (3.22 to 4.09); n=514 | 2.5 (1.2 to 4.4); n=514 | 1.9 (1.0 to 3.0); n=514 | 3.3 (2.0 to 4.7); n=514 |
| strong | stairs | 77 | 0.72 (0.66 to 0.78); n=77 | 3.22 (2.58 to 3.89); n=77 | 3.9 (1.0 to 8.2); n=77 | 2.6 (0.0 to 5.5); n=77 | 44.2 (36.1 to 52.4); n=77 |
| strong | next to stairs | 60 | 0.85 (0.81 to 0.9); n=60 | 2.67 (2.29 to 3.1); n=60 | 0.0 (0.0 to 0.0); n=60 | 6.7 (1.7 to 12.3); n=60 | 23.3 (15.9 to 29.9); n=60 |
| strong | doorway | 839 | 0.85 (0.82 to 0.87); n=839 | 5.12 (4.48 to 5.64); n=839 | 0.7 (0.3 to 1.4); n=839 | 2.3 (1.6 to 3.0); n=839 | 1.4 (0.8 to 2.4); n=839 |
| strong | room next to doorway | 627 | 0.86 (0.83 to 0.88); n=627 | 5.2 (4.62 to 5.67); n=627 | 1.3 (0.5 to 2.3); n=627 | 2.2 (1.2 to 3.9); n=627 | 2.2 (1.3 to 3.5); n=627 |
| strong | corridor next to opening | 9 | 0.93 (0.88 to 0.98); n=9 | 2.44 (1.67 to 3.0); n=9 | 0.0 (0.0 to 0.0); n=9 | 0.0 (0.0 to 0.0); n=9 | 0.0 (0.0 to 0.0); n=9 |
| strong | room corner | 34 | 0.71 (0.6 to 0.82); n=34 | 3.53 (2.73 to 4.2); n=34 | 5.9 (0.0 to 16.2); n=34 | 5.9 (0.0 to 11.8); n=34 | 0.0 (0.0 to 0.0); n=34 |
| strong | room wall | 464 | 0.86 (0.84 to 0.88); n=464 | 4.76 (4.31 to 5.34); n=464 | 1.3 (0.5 to 2.5); n=464 | 4.3 (2.4 to 6.5); n=464 | 3.4 (2.3 to 4.6); n=464 |
| strong | room open floor | 793 | 0.87 (0.84 to 0.88); n=793 | 3.93 (3.55 to 4.28); n=793 | 1.6 (0.9 to 2.4); n=793 | 2.6 (1.5 to 3.5); n=793 | 6.1 (4.5 to 8.0); n=793 |
| strong | corridor dead end | 1 | 0.87 (n=1) | 2.0 (n=1) | 100.0 (n=1) | 0.0 (n=1) | 0.0 (n=1) |
| strong | corridor straight | 11 | 0.78 (0.6 to 0.91); n=11 | 3.82 (2.54 to 5.5); n=11 | 0.0 (0.0 to 0.0); n=11 | 9.1 (0.0 to 27.3); n=11 | 0.0 (0.0 to 0.0); n=11 |
| strong | corridor bend | 7 | 0.57 (0.27 to 0.82); n=7 | 5.14 (2.8 to 6.56); n=7 | 0.0 (0.0 to 0.0); n=7 | 14.3 (0.0 to 33.3); n=7 | 0.0 (0.0 to 0.0); n=7 |
| strong | corridor junction | 64 | 0.88 (0.85 to 0.91); n=64 | 4.23 (3.21 to 5.01); n=64 | 1.6 (0.0 to 5.0); n=64 | 3.1 (0.0 to 6.8); n=64 | 1.6 (0.0 to 4.5); n=64 |
| strong | no attack made | 304 | 0.83 (0.8 to 0.86); n=304 | 0.49 (0.36 to 0.63); n=304 | 3.6 (1.9 to 5.7); n=304 | 2.3 (0.4 to 4.2); n=304 | 13.2 (9.6 to 17.4); n=304 |
| ordinary | cave level | 104 | 0.72 (0.68 to 0.75); n=104 | 2.14 (1.84 to 2.42); n=104 | 3.8 (1.2 to 6.7); n=104 | 0.0 (0.0 to 0.0); n=104 | 3.8 (1.2 to 6.6); n=104 |
| ordinary | stairs | 51 | 0.48 (0.38 to 0.6); n=51 | 1.76 (1.14 to 2.54); n=51 | 5.9 (2.0 to 10.4); n=51 | 0.0 (0.0 to 0.0); n=51 | 76.5 (64.3 to 85.9); n=51 |
| ordinary | next to stairs | 23 | 0.73 (0.63 to 0.82); n=23 | 2.26 (1.79 to 2.82); n=23 | 4.3 (0.0 to 11.1); n=23 | 0.0 (0.0 to 0.0); n=23 | 13.0 (3.7 to 26.3); n=23 |
| ordinary | doorway | 161 | 0.74 (0.7 to 0.76); n=161 | 2.86 (2.39 to 3.46); n=161 | 8.1 (4.3 to 12.8); n=161 | 2.5 (0.6 to 4.8); n=161 | 0.6 (0.0 to 1.8); n=161 |
| ordinary | room next to doorway | 137 | 0.71 (0.67 to 0.76); n=137 | 2.58 (2.21 to 2.95); n=137 | 5.1 (2.4 to 7.9); n=137 | 6.6 (3.2 to 10.4); n=137 | 2.2 (0.6 to 4.4); n=137 |
| ordinary | corridor next to opening | 6 | 0.76 (0.49 to 0.94); n=6 | 2.0 (1.2 to 2.57); n=6 | 0.0 (0.0 to 0.0); n=6 | 16.7 (0.0 to 42.9); n=6 | 0.0 (0.0 to 0.0); n=6 |
| ordinary | room corner | 7 | 0.59 (0.4 to 0.74); n=7 | 2.57 (0.99 to 4.67); n=7 | 0.0 (0.0 to 0.0); n=7 | 0.0 (0.0 to 0.0); n=7 | 0.0 (0.0 to 0.0); n=7 |
| ordinary | room wall | 102 | 0.72 (0.67 to 0.76); n=102 | 1.99 (1.69 to 2.24); n=102 | 5.9 (2.9 to 10.3); n=102 | 3.9 (0.9 to 7.8); n=102 | 5.9 (0.0 to 15.8); n=102 |
| ordinary | room open floor | 138 | 0.74 (0.7 to 0.78); n=138 | 2.48 (2.17 to 2.77); n=138 | 4.3 (2.0 to 7.4); n=138 | 1.4 (0.0 to 3.1); n=138 | 6.5 (3.3 to 10.7); n=138 |
| ordinary | corridor dead end | 0 | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) |
| ordinary | corridor straight | 3 | 0.79 (0.76 to 0.84); n=3 | 2.67 (2.33 to 3.0); n=3 | 0.0 (0.0 to 0.0); n=3 | 0.0 (0.0 to 0.0); n=3 | 0.0 (0.0 to 0.0); n=3 |
| ordinary | corridor bend | 2 | 0.78 (0.6 to 0.96); n=2 | 3.5 (3.0 to 4.0); n=2 | 0.0 (0.0 to 0.0); n=2 | 0.0 (0.0 to 0.0); n=2 | 0.0 (0.0 to 0.0); n=2 |
| ordinary | corridor junction | 34 | 0.78 (0.71 to 0.85); n=34 | 1.97 (1.58 to 2.46); n=34 | 5.9 (0.0 to 13.3); n=34 | 5.9 (0.0 to 13.9); n=34 | 0.0 (0.0 to 0.0); n=34 |
| ordinary | no attack made | 155 | 0.72 (0.68 to 0.76); n=155 | 0.35 (0.27 to 0.44); n=155 | 3.2 (1.4 to 5.3); n=155 | 1.3 (0.0 to 3.2); n=155 | 13.5 (8.9 to 18.4); n=155 |

### Moving to a stand square against staying put

For each crowd where the hero moved and then stood at a square: its minimum HP fraction and death rate minus the mean of crowds where the hero never moved from a square of the same class as this crowd's starting square, same stage (stayer groups of 5 or more). This is where the hero would have fought had they stayed, estimated from other crowds. Selection caveat in the caveats section.

| cohort | stand square reached | moved crowds | min HP fraction minus stayers (mean) | death within 50 turns minus stayers (mean) |
|---|---|---|---|---|
| strong | cave level | 209 | 0.005 (-0.026 to 0.03); n=209 | -0.013 (-0.03 to 0.012); n=209 |
| strong | stairs | 25 | -0.138 (-0.243 to -0.008); n=25 | 0.042 (-0.036 to 0.129); n=25 |
| strong | next to stairs | 29 | 0.025 (-0.042 to 0.099); n=29 | -0.028 (-0.037 to -0.02); n=29 |
| strong | doorway | 342 | -0.026 (-0.063 to -0.005); n=342 | -0.011 (-0.016 to -0.002); n=342 |
| strong | room next to doorway | 329 | -0.005 (-0.032 to 0.017); n=329 | -0.007 (-0.016 to 0.003); n=329 |
| strong | corridor next to opening | 2 | 0.149 (0.135 to 0.163); n=2 | -0.01 (-0.013 to -0.006); n=2 |
| strong | room corner | 13 | -0.165 (-0.297 to -0.042); n=13 | -0.027 (-0.044 to -0.017); n=13 |
| strong | room wall | 226 | 0.004 (-0.022 to 0.028); n=226 | -0.021 (-0.03 to -0.009); n=226 |
| strong | room open floor | 407 | 0.016 (-0.012 to 0.038); n=407 | -0.016 (-0.024 to -0.003); n=407 |
| strong | corridor straight | 3 | -0.277 (-0.43 to -0.123); n=3 | -0.018 (-0.025 to -0.01); n=3 |
| strong | corridor bend | 3 | -0.233 (-0.856 to 0.079); n=3 | -0.034 (-0.036 to -0.031); n=3 |
| strong | corridor junction | 21 | 0.027 (-0.023 to 0.08); n=21 | -0.034 (-0.043 to -0.025); n=21 |
| strong | ALL | 1609 | -0.005 (-0.027 to 0.011); n=1609 | -0.013 (-0.018 to -0.007); n=1609 |
| ordinary | cave level | 24 | -0.135 (-0.219 to -0.045); n=24 | 0.062 (-0.019 to 0.144); n=24 |
| ordinary | stairs | 9 | -0.078 (-0.183 to 0.037); n=9 | -0.047 (-0.056 to -0.039); n=9 |
| ordinary | next to stairs | 3 | -0.207 (-0.425 to 0.011); n=3 | -0.02 (-0.036 to -0.004); n=3 |
| ordinary | doorway | 46 | -0.176 (-0.235 to -0.12); n=46 | 0.132 (0.028 to 0.252); n=46 |
| ordinary | room next to doorway | 47 | -0.102 (-0.168 to -0.019); n=47 | 0.073 (0.014 to 0.13); n=47 |
| ordinary | corridor next to opening | 2 | -0.181 (-0.57 to 0.208); n=2 | -0.008 (-0.016 to 0.0); n=2 |
| ordinary | room corner | 2 | -0.183 (n=2) | -0.006 (n=2) |
| ordinary | room wall | 29 | -0.114 (-0.215 to -0.015); n=29 | 0.092 (0.02 to 0.205); n=29 |
| ordinary | room open floor | 47 | -0.145 (-0.243 to -0.074); n=47 | 0.07 (0.011 to 0.153); n=47 |
| ordinary | corridor junction | 9 | -0.036 (-0.214 to 0.117); n=9 | -0.059 (-0.073 to -0.045); n=9 |
| ordinary | ALL | 218 | -0.131 (-0.166 to -0.099); n=218 | 0.073 (0.039 to 0.108); n=218 |

### Stand square by stage (strong / ordinary, %; "(strong higher/lower)" marks non-overlapping intervals)

| stage | crowds s/o | corridor | doorway | stairs or next | room wall or corner | room open floor | room next to doorway | open squares at stand | never moved | min HP fraction | died in 50 turns |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dlvl 1-4 | 220 / 341 | 3.6 / 9.7  | 20.5 / 23.1  | 6.2 / 11.2  | 16.9 / 14.1  | 23.6 / 12.6 (strong higher) | 14.9 / 14.1  | 5.6 / 5.22  | 68.2 / 70.4  | 0.82 / 0.72 (strong higher) | 0.0 / 0.05 (strong lower) |
| Dlvl 5-9 | 600 / 460 | 4.8 / 4.1  | 19.1 / 21.6  | 4.6 / 5.7  | 14.9 / 13.9  | 27.9 / 20.6  | 18.7 / 21.6  | 6.0 / 5.79  | 63.2 / 68.3  | 0.85 / 0.74 (strong higher) | 0.0 / 0.04 (strong lower) |
| Dlvl 10+ | 2984 / 122 | 2.2 / 1.9  | 25.1 / 12.6 (strong higher) | 3.6 / 20.4 (strong lower) | 13.9 / 15.5  | 21.6 / 22.3  | 18.0 / 13.6  | 5.39 / 6.33 (strong lower) | 51.7 / 74.6 (strong lower) | 0.85 / 0.6 (strong higher) | 0.02 / 0.1 (strong lower) |

### Stand square by monster group (strong / ordinary, %; "(strong higher/lower)" marks non-overlapping intervals)

| monster group | crowds s/o | corridor | doorway | stairs or next | room wall or corner | room open floor | room next to doorway | open squares at stand | never moved | min HP fraction | died in 50 turns |
|---|---|---|---|---|---|---|---|---|---|---|---|
| jackal | 47 / 90 | 4.5 / 7.0  | 27.3 / 36.6  | 9.1 / 8.5  | 15.9 / 15.5  | 25.0 / 11.3  | 9.1 / 11.3  | 5.59 / 5.1  | 70.2 / 74.4  | 0.84 / 0.78  | 0.0 / 0.02  |
| gnome/dwarf/orc pack | 417 / 335 | 4.2 / 3.2  | 16.4 / 13.3  | 6.0 / 12.3  | 14.0 / 11.2  | 24.7 / 18.6  | 20.0 / 17.2  | 6.03 / 6.04  | 63.8 / 73.4 (strong lower) | 0.82 / 0.71 (strong higher) | 0.01 / 0.02  |
| soldier ant | 156 / 11 | 0.0 / 0.0  | 29.1 / 18.2  | 0.7 / 0.0  | 9.3 / 0.0 (strong higher) | 31.8 / 36.4  | 15.9 / 36.4  | 5.32 / 6.45  | 39.1 / 36.4  | 0.79 / 0.15 (strong higher) | 0.01 / 0.82 (strong lower) |
| killer bee | 209 / 31 | 3.5 / 3.8  | 26.6 / 30.8  | 1.0 / 11.5 (strong lower) | 14.6 / 11.5  | 23.1 / 15.4  | 21.6 / 19.2  | 5.67 / 5.46  | 38.8 / 71.0 (strong lower) | 0.89 / 0.79 (strong higher) | 0.01 / 0.06  |
| giant beetle | 91 / 10 | 0.0 / 0.0  | 39.3 / 50.0  | 0.0 / 0.0  | 6.0 / 0.0 (strong higher) | 21.4 / 30.0  | 22.6 / 10.0  | 4.96 / 5.3  | 37.4 / 90.0 (strong lower) | 0.84 / 0.79  | 0.02 / 0.0  |
| zombie | 548 / 45 | 1.7 / 2.9  | 29.0 / 34.3  | 1.5 / 0.0 (strong higher) | 17.8 / 22.9  | 13.1 / 11.4  | 25.8 / 17.1  | 5.23 / 5.26  | 47.4 / 66.7 (strong lower) | 0.9 / 0.71 (strong higher) | 0.0 / 0.02  |
| werecreature | 70 / 68 | 9.1 / 19.0  | 19.7 / 23.8  | 3.0 / 7.9  | 21.2 / 11.1  | 28.8 / 11.1 (strong higher) | 7.6 / 19.0  | 5.33 / 4.89  | 57.1 / 66.2  | 0.78 / 0.67  | 0.0 / 0.06 (strong lower) |
| soldier | 342 / 4 | 5.2 / 0.0 (strong higher) | 33.0 / 25.0  | 3.6 / 25.0  | 10.4 / 25.0  | 18.4 / 0.0 (strong higher) | 14.6 / 25.0  | 4.88 / 4.25  | 43.6 / 0.0 (strong higher) | 0.77 / 0.45 (strong higher) | 0.04 / 0.25  |
| other | 1924 / 329 | 2.1 / 6.5 (strong lower) | 21.1 / 20.5  | 5.0 / 9.1  | 14.4 / 17.9  | 24.8 / 20.9  | 15.8 / 19.4  | 5.59 / 5.65  | 59.7 / 67.5  | 0.86 / 0.72 (strong higher) | 0.02 / 0.07 (strong lower) |

### Stand square in single-monster fights with 4 or more adjacent screens

| stand square | strong % | ordinary % | verdict |
|---|---|---|---|
| cave level | 16.8 (14.8 to 18.7); n=9077 | 11.1 (9.1 to 12.9); n=7635 | strong higher |
| stairs | 2.0 (1.6 to 2.4); n=9077 | 2.1 (1.5 to 2.7); n=7635 | NOT DIFFERENT |
| next to stairs | 2.5 (2.3 to 2.9); n=9077 | 3.4 (2.9 to 3.8); n=7635 | strong lower |
| doorway | 15.5 (14.0 to 16.9); n=9077 | 12.0 (10.8 to 13.2); n=7635 | strong higher |
| room next to doorway | 18.2 (16.9 to 19.8); n=9077 | 19.8 (18.3 to 21.5); n=7635 | NOT DIFFERENT |
| corridor next to opening | 1.7 (1.3 to 2.0); n=9077 | 2.4 (2.1 to 2.8); n=7635 | strong lower |
| room corner | 1.1 (0.9 to 1.3); n=9077 | 1.3 (1.1 to 1.5); n=7635 | NOT DIFFERENT |
| room wall | 12.8 (11.8 to 14.0); n=9077 | 12.3 (11.3 to 13.3); n=7635 | NOT DIFFERENT |
| room open floor | 19.9 (18.8 to 20.9); n=9077 | 19.6 (18.2 to 20.7); n=7635 | NOT DIFFERENT |
| corridor dead end | 0.2 (0.1 to 0.3); n=9077 | 0.2 (0.1 to 0.3); n=7635 | NOT DIFFERENT |
| corridor straight | 2.5 (2.1 to 3.0); n=9077 | 5.2 (4.5 to 5.8); n=7635 | strong lower |
| corridor bend | 0.6 (0.5 to 0.9); n=9077 | 1.5 (1.2 to 1.8); n=7635 | strong lower |
| corridor junction | 6.1 (5.2 to 6.9); n=9077 | 9.0 (8.0 to 10.0); n=7635 | strong lower |
| mean open squares at stand | 5.11 (5.0 to 5.22); n=9077 | 4.93 (4.86 to 5.01); n=7635 | NOT DIFFERENT |
| never moved | 30.3 (27.0 to 33.2); n=9482 | 43.7 (41.5 to 45.7); n=7934 | strong lower |

### Stand square in serious single fights (HP fell to 1/2 or below)

| stand square | strong % | ordinary % | verdict |
|---|---|---|---|
| cave level | 14.2 (11.5 to 17.4); n=865 | 12.7 (10.1 to 15.0); n=1646 | NOT DIFFERENT |
| stairs | 3.9 (2.4 to 5.8); n=865 | 3.6 (2.1 to 5.3); n=1646 | NOT DIFFERENT |
| next to stairs | 4.2 (2.7 to 5.8); n=865 | 3.6 (2.9 to 4.3); n=1646 | NOT DIFFERENT |
| doorway | 15.0 (11.6 to 18.0); n=865 | 11.1 (9.5 to 12.8); n=1646 | NOT DIFFERENT |
| room next to doorway | 19.8 (16.9 to 23.1); n=865 | 19.0 (16.9 to 21.3); n=1646 | NOT DIFFERENT |
| corridor next to opening | 2.0 (1.3 to 2.9); n=865 | 2.6 (1.7 to 3.6); n=1646 | NOT DIFFERENT |
| room corner | 0.6 (0.2 to 1.1); n=865 | 1.6 (1.0 to 2.4); n=1646 | NOT DIFFERENT |
| room wall | 10.6 (8.9 to 12.6); n=865 | 10.6 (9.4 to 11.9); n=1646 | NOT DIFFERENT |
| room open floor | 15.4 (13.5 to 17.7); n=865 | 19.8 (17.3 to 22.0); n=1646 | NOT DIFFERENT |
| corridor dead end | 0.5 (0.1 to 1.0); n=865 | 0.3 (0.1 to 0.6); n=1646 | NOT DIFFERENT |
| corridor straight | 3.8 (2.6 to 5.0); n=865 | 4.6 (3.5 to 5.7); n=1646 | NOT DIFFERENT |
| corridor bend | 0.6 (0.1 to 1.1); n=865 | 1.9 (1.3 to 2.4); n=1646 | strong lower |
| corridor junction | 9.5 (7.1 to 12.0); n=865 | 8.6 (7.1 to 10.7); n=1646 | NOT DIFFERENT |
| mean open squares at stand | 4.88 (4.7 to 5.08); n=865 | 4.95 (4.84 to 5.09); n=1646 | NOT DIFFERENT |
| never moved | 36.9 (32.4 to 41.4); n=910 | 41.7 (39.0 to 44.4); n=1715 | NOT DIFFERENT |

### What the hero does in a crowd (share of crowds unless stated)

|  | strong | ordinary | verdict |
|---|---|---|---|
| hero at a choke point (2 or fewer open squares) at the start | 7.2 (6.2 to 8.3); n=3804 | 3.3 (2.2 to 4.5); n=923 | strong higher |
| reached a choke point later (start was not one) | 4.9 (4.3 to 5.6); n=3804 | 2.3 (1.5 to 3.3); n=923 | strong higher |
| moved to a square with fewer open squares during the crowd | 26.9 (25.5 to 28.6); n=3804 | 16.6 (14.6 to 18.7); n=923 | strong higher |
| stair use ends the crowd | 4.0 (3.3 to 5.0); n=3804 | 8.7 (5.6 to 11.7); n=923 | strong lower |
| Elbereth engraved | 0.9 (0.4 to 1.4); n=3804 | 3.1 (1.8 to 4.6); n=923 | strong lower |
| first attack ranged | 12.4 (10.0 to 15.5); n=3804 | 14.1 (11.2 to 18.6); n=923 | NOT DIFFERENT |
| any wand zap | 9.6 (8.2 to 11.3); n=3804 | 5.7 (4.4 to 7.6); n=923 | strong higher |
| any scroll read | 2.5 (1.8 to 3.2); n=3804 | 2.2 (1.4 to 3.0); n=923 | NOT DIFFERENT |
| any potion quaffed | 1.8 (1.4 to 2.2); n=3804 | 2.0 (1.2 to 2.7); n=923 | NOT DIFFERENT |
| any spell cast | 10.4 (7.5 to 14.2); n=3804 | 11.7 (7.5 to 17.1); n=923 | NOT DIFFERENT |
| sleep ray message | 1.3 (1.0 to 1.7); n=3804 | 0.8 (0.2 to 1.4); n=923 | NOT DIFFERENT |
| fire, cold, lightning or death ray message | 8.8 (7.2 to 10.1); n=3804 | 1.6 (0.9 to 2.5); n=923 | strong higher |
| scare monster read message | 0.0 (0.0 to 0.0); n=3804 | 0.0 (0.0 to 0.0); n=923 | NOT DIFFERENT |
| prayer | 0.3 (0.2 to 0.5); n=3804 | 1.3 (0.7 to 2.2); n=923 | strong lower |
| pet within 2 squares at the start | 8.1 (6.2 to 11.1); n=3804 | 20.9 (16.6 to 25.7); n=923 | strong lower |
| pet in view (7 squares) at the start | 12.5 (9.6 to 15.7); n=3804 | 27.3 (22.2 to 32.6); n=923 | strong lower |
| hero HP at or below 1/2 at the start | 3.7 (2.7 to 4.8); n=3804 | 7.6 (6.1 to 9.3); n=923 | strong lower |
| HP fraction at the start, mean | 0.91 (0.89 to 0.92); n=3804 | 0.85 (0.84 to 0.86); n=923 | strong higher |
| minimum HP fraction, mean | 0.85 (0.83 to 0.87); n=3804 | 0.71 (0.69 to 0.73); n=923 | strong higher |
| hero kills per crowd | 4.15 (3.78 to 4.48); n=3804 | 2.05 (1.88 to 2.22); n=923 | strong higher |
| monsters within 2 at the start, mean | 3.71 (3.66 to 3.76); n=3804 | 3.35 (3.3 to 3.4); n=923 | strong higher |
| peak monsters within 2, mean | 4.5 (4.42 to 4.57); n=3804 | 3.66 (3.57 to 3.74); n=923 | strong higher |
| turns from first to last crowd screen, mean | 5.47 (5.17 to 5.73); n=3804 | 3.02 (2.79 to 3.3); n=923 | strong higher |
| outcome: cleared | 2.7 (2.2 to 3.2); n=3804 | 2.6 (1.8 to 3.4); n=923 | NOT DIFFERENT |
| outcome: left level | 5.2 (4.4 to 6.3); n=3804 | 9.3 (6.4 to 12.3); n=923 | strong lower |
| outcome: dispersed | 90.5 (88.8 to 91.6); n=3804 | 83.0 (79.4 to 86.2); n=923 | strong higher |
| outcome: died (within 50 turns of the crowd) | 1.7 (1.1 to 2.4); n=3804 | 5.1 (3.8 to 6.4); n=923 | strong lower |

### Monster group by stage (strong / ordinary; cells with fewer than 10 crowds omitted)

| group | stage | crowds s/o | min HP fraction | died within 50 turns | hero kills per crowd | at a choke point at the start |
|---|---|---|---|---|---|---|
| jackal | Dlvl 1-4 | 16 / 58 | 0.8 / 0.78  | 0.0 / 0.03  | 3.19 / 2.38  | 0.19 / 0.02  |
| jackal | Dlvl 5-9 | 23 / 23 | 0.87 / 0.81  | 0.0 / 0.0  | 2.83 / 2.17  | 0.0 / 0.04  |
| jackal | Dlvl 10+ | 8 / 9 | 0.81 / 0.67  | 0.0 / 0.0  | 5.88 / 0.89 (strong higher) | 0.0 / 0.0  |
| gnome/dwarf/orc pack | Dlvl 1-4 | 59 / 94 | 0.79 / 0.7  | 0.0 / 0.03  | 2.66 / 1.97 (strong higher) | 0.03 / 0.04  |
| gnome/dwarf/orc pack | Dlvl 5-9 | 201 / 201 | 0.8 / 0.74  | 0.0 / 0.01  | 3.42 / 2.23 (strong higher) | 0.01 / 0.03  |
| gnome/dwarf/orc pack | Dlvl 10+ | 157 / 40 | 0.87 / 0.62 (strong higher) | 0.01 / 0.0  | 4.41 / 2.65 (strong higher) | 0.03 / 0.0 (strong higher) |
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
| crowd (3+ within 2) | above 2/3 | fight | 59.5 (54.3 to 65.6); n=26112 | 66.1 (61.5 to 69.7); n=1787 | NOT DIFFERENT |
| crowd (3+ within 2) | above 2/3 | flee | 13.6 (12.2 to 15.0); n=26112 | 17.6 (14.7 to 20.9); n=1787 | NOT DIFFERENT |
| crowd (3+ within 2) | 1/3 to 2/3 | fight | 56.3 (51.9 to 59.9); n=5343 | 56.2 (49.5 to 62.0); n=621 | NOT DIFFERENT |
| crowd (3+ within 2) | 1/3 to 2/3 | flee | 19.1 (16.8 to 21.6); n=5343 | 24.0 (20.2 to 28.0); n=621 | NOT DIFFERENT |
| crowd (3+ within 2) | at or below 1/3 | fight | 42.1 (35.2 to 47.7); n=1032 | 29.7 (18.7 to 39.4); n=192 | NOT DIFFERENT |
| crowd (3+ within 2) | at or below 1/3 | flee | 29.7 (26.0 to 34.9); n=1032 | 39.1 (30.3 to 50.8); n=192 | NOT DIFFERENT |
| single monster in view | above 2/3 | fight | 65.9 (63.9 to 67.4); n=85471 | 76.4 (74.6 to 78.2); n=46221 | strong lower |
| single monster in view | above 2/3 | flee | 9.0 (8.2 to 10.1); n=85471 | 9.2 (7.9 to 10.8); n=46221 | NOT DIFFERENT |
| single monster in view | 1/3 to 2/3 | fight | 70.8 (66.4 to 73.4); n=8671 | 71.3 (68.5 to 73.8); n=10533 | NOT DIFFERENT |
| single monster in view | 1/3 to 2/3 | flee | 13.8 (11.7 to 16.4); n=8671 | 16.7 (14.4 to 19.4); n=10533 | NOT DIFFERENT |
| single monster in view | at or below 1/3 | fight | 50.7 (44.2 to 55.4); n=1480 | 47.3 (43.0 to 51.0); n=2644 | NOT DIFFERENT |
| single monster in view | at or below 1/3 | flee | 31.8 (28.3 to 35.6); n=1480 | 36.6 (32.3 to 41.7); n=2644 | NOT DIFFERENT |
| two monsters in view | above 2/3 | fight | 68.5 (66.6 to 70.2); n=23306 | 74.8 (72.3 to 76.8); n=8353 | strong lower |
| two monsters in view | above 2/3 | flee | 11.2 (10.4 to 12.2); n=23306 | 12.0 (10.3 to 14.2); n=8353 | NOT DIFFERENT |
| two monsters in view | 1/3 to 2/3 | fight | 69.4 (65.1 to 72.5); n=2770 | 67.9 (64.1 to 72.2); n=2365 | NOT DIFFERENT |
| two monsters in view | 1/3 to 2/3 | flee | 16.5 (14.5 to 19.1); n=2770 | 20.1 (17.0 to 23.3); n=2365 | NOT DIFFERENT |
| two monsters in view | at or below 1/3 | fight | 52.9 (44.6 to 58.9); n=546 | 48.4 (43.3 to 52.2); n=708 | NOT DIFFERENT |
| two monsters in view | at or below 1/3 | flee | 28.2 (24.2 to 34.4); n=546 | 32.5 (28.9 to 36.7); n=708 | NOT DIFFERENT |

### First 3 turns after the crowd appears: the main tactic (priority: stairs, Elbereth, wand/scroll/potion/spell, prayer, step away, throw or fire, else stand and melee)

Reads actions from the screens and prompts; key presses are not in the recordings.

| tactic | strong % | ordinary % | verdict |
|---|---|---|---|
| stand and melee | 57.4 (54.3 to 60.1); n=3804 | 53.3 (48.7 to 57.3); n=923 | NOT DIFFERENT |
| step away or to fewer open squares | 22.1 (19.7 to 24.7); n=3804 | 19.4 (17.3 to 21.5); n=923 | NOT DIFFERENT |
| throw or fire | 0.9 (0.6 to 1.3); n=3804 | 3.8 (2.1 to 6.5); n=923 | strong lower |
| wand, scroll, potion or spell | 16.2 (13.3 to 19.2); n=3804 | 13.7 (10.1 to 17.9); n=923 | NOT DIFFERENT |
| Elbereth | 0.6 (0.2 to 1.0); n=3804 | 2.3 (1.1 to 3.3); n=923 | strong lower |
| stairs | 2.7 (2.2 to 3.4); n=3804 | 6.8 (4.5 to 9.6); n=923 | strong lower |
| prayer | 0.2 (0.1 to 0.3); n=3804 | 0.8 (0.2 to 1.3); n=923 | NOT DIFFERENT |

### Outcome by first-3-turns tactic, strong and ordinary pooled, controlled for stage, start HP and monster group

"minus melee (control)": the tactic's minimum HP fraction (or death rate) minus the mean of stand-and-melee crowds in the same stratum of the control (strata with at least 5 melee crowds; start HP bands above 2/3, 1/3 to 2/3, at or below 1/3), averaged over the tactic's crowds; interval = account resamples. Death columns are differences in rate (fraction).

| tactic | crowds | start HP fraction mean | start at or below 1/3 % | min HP fraction mean | died in 50 turns % | min HP minus melee (stage) | death rate minus melee (stage) | min HP minus melee (stage x start HP) | death rate minus melee (stage x start HP) | min HP minus melee (stage x monster group) | death rate minus melee (stage x monster group) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| stand and melee | 2676 | 0.9 (0.89 to 0.91); n=2676 | 1.2 (0.8 to 1.8); n=2676 | 0.84 (0.82 to 0.86); n=2676 | 1.9 (1.3 to 2.7); n=2676 | -0.0 (-0.016 to 0.012); n=2676 | 0.0 (-0.006 to 0.007); n=2676 | 0.0 (-0.011 to 0.008); n=2673 | 0.0 (-0.006 to 0.007); n=2673 | -0.0 (-0.016 to 0.012); n=2658 | -0.0 (-0.005 to 0.008); n=2658 |
| step away or to fewer open squares | 1020 | 0.91 (0.89 to 0.92); n=1020 | 1.3 (0.8 to 1.9); n=1020 | 0.85 (0.82 to 0.87); n=1020 | 1.8 (1.0 to 2.9); n=1020 | 0.006 (-0.016 to 0.026); n=1020 | -0.002 (-0.011 to 0.009); n=1020 | -0.0 (-0.015 to 0.012); n=1017 | -0.001 (-0.009 to 0.01); n=1017 | 0.009 (-0.014 to 0.028); n=1007 | -0.003 (-0.01 to 0.006); n=1007 |
| throw or fire | 69 | 0.83 (0.79 to 0.88); n=69 | 4.3 (0.0 to 10.0); n=69 | 0.75 (0.69 to 0.81); n=69 | 1.4 (0.0 to 4.8); n=69 | -0.079 (-0.148 to -0.02); n=69 | -0.002 (-0.018 to 0.022); n=69 | -0.023 (-0.054 to 0.015); n=69 | -0.007 (-0.027 to 0.021); n=69 | -0.068 (-0.131 to -0.012); n=69 | -0.006 (-0.023 to 0.03); n=69 |
| wand, scroll, potion or spell | 741 | 0.89 (0.86 to 0.9); n=741 | 3.4 (2.1 to 4.7); n=741 | 0.8 (0.77 to 0.83); n=741 | 3.1 (1.7 to 4.6); n=741 | -0.04 (-0.07 to -0.018); n=741 | 0.012 (-0.002 to 0.031); n=741 | -0.023 (-0.042 to -0.006); n=741 | 0.009 (-0.003 to 0.025); n=741 | -0.035 (-0.061 to -0.014); n=731 | 0.01 (-0.004 to 0.027); n=731 |
| Elbereth | 43 | 0.72 (0.65 to 0.82); n=43 | 4.7 (0.0 to 10.3); n=43 | 0.5 (0.42 to 0.58); n=43 | 7.0 (1.5 to 16.2); n=43 | -0.324 (-0.393 to -0.248); n=43 | 0.052 (-0.0 to 0.135); n=43 | -0.23 (-0.306 to -0.173); n=43 | 0.049 (-0.007 to 0.14); n=43 | -0.325 (-0.408 to -0.224); n=39 | 0.035 (-0.016 to 0.108); n=39 |
| stairs | 165 | 0.87 (0.85 to 0.9); n=165 | 1.2 (0.0 to 2.8); n=165 | 0.68 (0.62 to 0.74); n=165 | 6.7 (3.8 to 10.1); n=165 | -0.154 (-0.212 to -0.092); n=165 | 0.046 (0.013 to 0.082); n=165 | -0.149 (-0.198 to -0.087); n=163 | 0.048 (0.014 to 0.08); n=163 | -0.153 (-0.217 to -0.082); n=164 | 0.045 (0.011 to 0.08); n=164 |
| prayer | 13 | 0.5 (0.39 to 0.61); n=13 | 30.8 (12.5 to 50.0); n=13 | 0.19 (0.06 to 0.29); n=13 | 23.1 (7.1 to 41.7); n=13 | -0.644 (-0.768 to -0.545); n=13 | 0.215 (0.052 to 0.412); n=13 | -0.337 (-0.498 to -0.216); n=12 | 0.232 (0.061 to 0.433); n=12 | -0.658 (-0.763 to -0.549); n=13 | 0.22 (0.063 to 0.408); n=13 |

Same, by cohort (raw):

| tactic | cohort | crowds | min HP fraction | died in 50 turns % |
|---|---|---|---|---|
| stand and melee | strong | 2184 | 0.86 (0.84 to 0.87); n=2184 | 1.5 (0.9 to 2.3); n=2184 |
| stand and melee | ordinary | 492 | 0.76 (0.74 to 0.78); n=492 | 4.1 (2.6 to 5.4); n=492 |
| step away or to fewer open squares | strong | 841 | 0.86 (0.84 to 0.88); n=841 | 1.2 (0.6 to 2.0); n=841 |
| step away or to fewer open squares | ordinary | 179 | 0.76 (0.73 to 0.79); n=179 | 4.5 (2.1 to 7.6); n=179 |
| throw or fire | strong | 34 | 0.81 (0.72 to 0.88); n=34 | 2.9 (0.0 to 8.8); n=34 |
| throw or fire | ordinary | 35 | 0.69 (0.59 to 0.78); n=35 | 0.0 (0.0 to 0.0); n=35 |
| wand, scroll, potion or spell | strong | 615 | 0.83 (0.8 to 0.86); n=615 | 2.0 (0.8 to 3.4); n=615 |
| wand, scroll, potion or spell | ordinary | 126 | 0.64 (0.59 to 0.69); n=126 | 8.7 (5.0 to 13.6); n=126 |
| Elbereth | strong | 22 | 0.53 (0.43 to 0.6); n=22 | 4.5 (0.0 to 18.2); n=22 |
| Elbereth | ordinary | 21 | 0.46 (0.37 to 0.58); n=21 | 9.5 (0.0 to 25.0); n=21 |
| stairs | strong | 102 | 0.79 (0.75 to 0.84); n=102 | 6.9 (2.2 to 12.5); n=102 |
| stairs | ordinary | 63 | 0.51 (0.44 to 0.61); n=63 | 6.3 (0.0 to 9.6); n=63 |
| prayer | strong | 6 | 0.23 (0.06 to 0.53); n=6 | 16.7 (0.0 to 50.0); n=6 |
| prayer | ordinary | 7 | 0.15 (0.05 to 0.27); n=7 | 28.6 (0.0 to 50.3); n=7 |

### Attacks on monsters the hero cannot see

Per piece sums, ratio of sums with account-resampled intervals. Raw counts are in the json (`unseen_counts`).

|  | strong | ordinary | verdict |
|---|---|---|---|
| melee attacks on an unseen monster ("You hit it") per melee attack | 2.1 (1.6 to 2.7); n=868 | 1.8 (1.4 to 2.4); n=515 | NOT DIFFERENT |
| thrown or fired volleys that are at an unseen target (blind, result names "it", or no monster letter on screen) per volley | 11.1 (9.8 to 12.8); n=868 | 11.2 (9.0 to 13.5); n=515 | NOT DIFFERENT |
|   of volleys: hero Blind | 3.1 (2.1 to 4.1); n=868 | 2.1 (1.5 to 2.7); n=515 | NOT DIFFERENT |
|   of volleys: result names "it" | 3.0 (2.3 to 3.6); n=868 | 2.5 (1.9 to 3.4); n=515 | NOT DIFFERENT |
|   of volleys: no monster letter on screen | 6.2 (5.1 to 7.5); n=868 | 7.5 (5.6 to 9.3); n=515 | NOT DIFFERENT |
| volleys fired from a corridor square per volley | 9.0 (7.3 to 10.9); n=868 | 10.8 (8.5 to 12.7); n=515 | NOT DIFFERENT |
| unseen-target volleys fired from a corridor square per unseen volley | 15.7 (12.7 to 18.7); n=868 | 16.9 (12.8 to 22.1); n=515 | NOT DIFFERENT |
| volleys thrown or fired per 1,000 observed turns | 2.78 (2.07 to 3.55); n=868 | 3.76 (2.77 to 5.03); n=515 | NOT DIFFERENT |
| unseen-target volleys per 1,000 observed turns | 0.31 (0.23 to 0.39); n=868 | 0.42 (0.29 to 0.63); n=515 | NOT DIFFERENT |
| melee attacks on an unseen monster per 1,000 observed turns | 2.12 (1.64 to 2.78); n=868 | 0.88 (0.67 to 1.12); n=515 | strong higher |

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
| all engravings | died within 50 turns | 0.4 (0.2 to 1.7); n=1883 | 1.6 (0.8 to 3.6); n=1805 | NOT DIFFERENT |
| all engravings | engraved again within 30 turns | 67.0 (33.6 to 80.7); n=1883 | 64.6 (40.2 to 79.8); n=1805 | NOT DIFFERENT |
| all engravings | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 27.2 (11.1 to 50.8); n=1883 | 13.7 (7.0 to 24.6); n=1805 | NOT DIFFERENT |
| all engravings | hero stays on the square 5 turns | 47.9 (35.9 to 50.7); n=1883 | 71.3 (50.8 to 83.7); n=1805 | strong lower |
| all engravings | no hostile adjacent 5 turns later (fled or killed) | 89.9 (79.9 to 95.7); n=1883 | 92.5 (85.3 to 96.5); n=1805 | NOT DIFFERENT |
| all engravings | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 1.4 (0.6 to 3.9); n=1883 | 0.3 (0.1 to 0.8); n=1805 | NOT DIFFERENT |
| all engravings | HP fraction 20 turns later minus at engraving, mean | 0.01 (-0.0 to 0.02); n=1607 | 0.02 (0.01 to 0.05); n=1589 | NOT DIFFERENT |
| in a crowd (3+ within 2) | died within 50 turns | 9.8 (2.5 to 23.8); n=51 | 7.1 (0.0 to 19.0); n=28 | NOT DIFFERENT |
| in a crowd (3+ within 2) | engraved again within 30 turns | 52.9 (32.1 to 61.4); n=51 | 50.0 (27.8 to 60.9); n=28 | NOT DIFFERENT |
| in a crowd (3+ within 2) | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 66.7 (57.1 to 80.6); n=51 | 32.1 (19.0 to 47.1); n=28 | strong higher |
| in a crowd (3+ within 2) | hero stays on the square 5 turns | 42.6 (27.3 to 61.3); n=51 | 48.1 (32.0 to 71.4); n=28 | NOT DIFFERENT |
| in a crowd (3+ within 2) | no hostile adjacent 5 turns later (fled or killed) | 31.0 (13.6 to 40.8); n=51 | 60.9 (40.6 to 86.7); n=28 | NOT DIFFERENT |
| in a crowd (3+ within 2) | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 21.6 (9.8 to 43.9); n=51 | 10.7 (2.7 to 26.9); n=28 | NOT DIFFERENT |
| in a crowd (3+ within 2) | HP fraction 20 turns later minus at engraving, mean | 0.05 (-0.02 to 0.27); n=23 | 0.13 (-0.01 to 0.29); n=17 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | died within 50 turns | 0.5 (0.0 to 2.2); n=376 | 3.5 (1.8 to 6.0); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | engraved again within 30 turns | 57.2 (39.8 to 62.6); n=376 | 52.2 (46.0 to 56.1); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 58.0 (30.2 to 68.8); n=376 | 32.1 (21.7 to 41.6); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | hero stays on the square 5 turns | 49.2 (42.0 to 57.0); n=376 | 59.6 (55.3 to 65.1); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | no hostile adjacent 5 turns later (fled or killed) | 75.7 (71.5 to 83.9); n=376 | 75.7 (71.5 to 81.0); n=452 | NOT DIFFERENT |
| in a fight with 1 to 2 within 2 | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 4.0 (1.8 to 7.9); n=376 | 0.7 (0.0 to 1.7); n=452 | strong higher |
| in a fight with 1 to 2 within 2 | HP fraction 20 turns later minus at engraving, mean | 0.01 (-0.0 to 0.06); n=295 | 0.05 (0.02 to 0.08); n=361 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | died within 50 turns | 0.1 (0.0 to 0.4); n=1456 | 0.8 (0.2 to 2.5); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | engraved again within 30 turns | 70.1 (29.9 to 83.0); n=1456 | 69.1 (34.0 to 84.1); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 17.9 (7.9 to 40.1); n=1456 | 7.1 (3.1 to 17.5); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | hero stays on the square 5 turns | 47.7 (31.3 to 51.6); n=1456 | 75.8 (47.3 to 87.8); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | no hostile adjacent 5 turns later (fled or killed) | 95.1 (88.1 to 98.2); n=1456 | 98.3 (95.3 to 99.4); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 0.0 (0.0 to 0.0); n=1456 | 0.0 (0.0 to 0.0); n=1325 | NOT DIFFERENT |
| no engaged hostile within 2 (precaution or rest) | HP fraction 20 turns later minus at engraving, mean | 0.0 (-0.01 to 0.01); n=1289 | 0.01 (0.0 to 0.03); n=1211 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | died within 50 turns | 6.6 (1.7 to 20.7); n=61 | 8.2 (4.7 to 13.8); n=122 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | engraved again within 30 turns | 39.3 (9.8 to 51.9); n=61 | 42.6 (33.6 to 50.6); n=122 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 44.3 (31.0 to 55.6); n=61 | 19.7 (12.4 to 28.0); n=122 | strong higher |
| in a fight (1+ within 2), HP at or below 1/3 | hero stays on the square 5 turns | 58.3 (46.7 to 74.0); n=61 | 66.7 (59.0 to 75.8); n=122 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | no hostile adjacent 5 turns later (fled or killed) | 66.7 (52.9 to 78.6); n=61 | 82.8 (75.7 to 88.8); n=122 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 11.5 (3.6 to 33.3); n=61 | 1.6 (0.0 to 4.1); n=122 | NOT DIFFERENT |
| in a fight (1+ within 2), HP at or below 1/3 | HP fraction 20 turns later minus at engraving, mean | 0.24 (0.17 to 0.32); n=37 | 0.25 (0.19 to 0.33); n=85 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | died within 50 turns | 0.8 (0.2 to 2.8); n=366 | 2.2 (1.0 to 4.6); n=358 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | engraved again within 30 turns | 59.6 (46.9 to 63.5); n=366 | 55.3 (49.6 to 59.2); n=358 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | hero attacks within 10 turns (Elbereth erased by the hero's attack) | 61.5 (36.1 to 72.2); n=366 | 36.3 (23.3 to 46.8); n=358 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | hero stays on the square 5 turns | 46.8 (38.2 to 54.4); n=366 | 56.4 (51.1 to 63.6); n=358 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | no hostile adjacent 5 turns later (fled or killed) | 71.4 (63.6 to 78.7); n=366 | 72.6 (67.4 to 80.1); n=358 | NOT DIFFERENT |
| in a fight (1+ within 2), HP above 1/3 | hostile letter is @ or H (humans and minotaurs ignore it; other H do not) | 5.2 (2.8 to 10.1); n=366 | 1.1 (0.3 to 2.4); n=358 | strong higher |
| in a fight (1+ within 2), HP above 1/3 | HP fraction 20 turns later minus at engraving, mean | -0.02 (-0.03 to 0.03); n=281 | -0.0 (-0.04 to 0.03); n=293 | NOT DIFFERENT |

## Caveats

- Recordings are partial and ascender pieces are weighted toward later play: strong crowds are mostly Dlvl 10+ (2,984 of 3,804), ordinary mostly Dlvl 1-9 (801 of 923), so cohort rows pooled over stage mix depth with skill; the stage rows and the by-group rows are the fair comparison.
- The stand square is the square with most of the hero's attacks in the first 30 turns of the crowd, read from the screen before each key; a hero who moves while fighting has several squares and the mode is taken. The recordings hold output only, so keys are inferred from the next screen (as in the combat analysis).
- Position classes are read from the glyphs the screen shows. A square is closed when blank, wall or boulder; unlit floor never displayed reads as closed, so dark rooms can look narrower, and the ring two squares out (used for "next to a doorway") is not shown in the dark. The glyph under the hero comes from what that square showed earlier on the level (cells within 3 of the hero at every sample); a square first reached by teleport or falling, or one covered by an object, has no known glyph and falls back to geometry (corridor when only # and no floor around). Monsters standing next to the hero hide the terrain under them, so a doorway or wall behind a monster is read as open or not a wall. Doorway = a door glyph under the hero, or walls on two opposite sides with an open square on a third; this also catches gaps in a wall that are not doors.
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
- Doorways and the room squares beside them hold 42% of strong stands and 39% of ordinary stands; corridors hold 3% of strong stands and 6% of ordinary stands.
- Ordinary players stand on or beside stairs in 10% of crowds against 4% for strong players, and 75% of their stair stands end by taking the stairs.
- The square does not decide the outcome inside a cohort: strong crowds bottom out at 85% of HP and ordinary crowds at 71% whether the stand is a doorway, a wall or open floor.
- No opening move beats standing and fighting: stepping away ties it on minimum HP, and Elbereth, stairs, prayer and items all end lower because they are used when the crowd is already winning.
