# Hidden passages and searching (YBC check, search group)

Candidate 1 of the Yendorbound list: none on Dlvl 1-2; 1/7 per adjacent square per search; 15 searches miss 10%, 30 miss 1%; the automated player starved on Dlvl 3 searching one wall about 85 times.

## Mechanics (NetHack 5.0 source)

- `dosearch0` (detect.c) looks at the eight squares around you. For a secret door or secret corridor the test is `rnl(7 - fund)`, found when it returns 0; `fund` is 0 normally, +2 with worn lenses (not blind), plus the enchantment of a wielded artifact with the searching property, capped at 5. For an unseen trap the test is `rnl(8)`: 1/8 at Luck 0, and lenses do not help. Hidden monsters are found by `mfind0`, with no roll there. The 1/7 is per hidden square per search and Luck 0.
- `rnl(x)` with x of 15 or less adjusts the roll by Luck/3 (rounded away from zero): Luck 2 to 4 shifts by 1, 5 to 7 by 2, up to 4 at Luck 11 to 13; the adjustment is skipped 1 time in 37 or more. Positive Luck raises the chance, negative Luck of -2 or worse removes it (Luck -1 changes nothing). A Luck penalty is therefore a serious cost to a search: at Luck -3 each search finds a door about 0.4% of the time.
- Autosearch (the Searching intrinsic: Archeologists and Rangers from XL 1, Monks at XL 9, Rogues and Tourists at XL 10, rings of searching, some artifacts) runs the same routine every turn with the same chance, so an Archeologist or Ranger finds hidden things just by walking past; it never finds hidden monsters. A counted search stops as soon as something is found.
- Generation (`mklev.c`): a room door is secret only when `maybe_sdoor(8)` (depth over 2, then 1 in 8); a corridor square is secret only when `maybe_sdoor(100)` (depth over 2, then 1 in 100). So the doors and corridors that connect the rooms and stairs of Dlvl 1 and 2 are never hidden. Special levels do not use these routines. Dlvl 1 and 2 are ordinary room-and-corridor levels.
- What can still be hidden on Dlvl 1-2: niches (`makeniche`, any depth), a one-square closet above the top wall of an ordinary room. A quarter of ordinary niches have a secret corridor square and a secret door (two things to find); the rest have an open niche square behind a wall that is a secret door 80% of the time and an ordinary door 20% of the time; one niche in seven has no door at all and holds a scroll of teleportation (sometimes bars and a corpse). The closet holds nothing else: the trapdoor niche needs Dlvl 6 or deeper, the level-teleporter niche Dlvl 16 or deeper. A vault gets a teleport-trap closet one time in three (`makevtele`: secret corridor and secret door at any depth). The themed room Mausoleum has an inner closet with a secret door 20% of the time. None of these lies on the way between the stairs.
- Dead ends are common without anything hidden: `join` makes extra corridors with `nxcor` and each corridor step stops with chance 1 in 35, so blind corridors exist on every level (Dlvl 1 and 2 included).
- Kicking: a kicked secret door opens with `rn2(30) < (St+Dx+Cn)/3`, about 50% at 16; a secret corridor the same; a miss costs HP ("That hurts!"). Only one square per kick.

Exact odds per search for one hidden square, computed from the rnl formula (per_search_trap is the unseen-trap test):

| case | per search | trap per search | miss after 15 | miss after 30 | median searches | 90% by | 99% by |
|---|---|---|---|---|---|---|---|
| Luck 0 | 14.3% | 12.5% | 9.9% | 1.0% | 5 | 15 | 30 |
| Luck -1 | 14.3% | 12.5% | 9.9% | 1.0% | 5 | 15 | 30 |
| Luck -2..-4 | 0.4% | 0.3% | 94.5% | 89.3% | 185 | 612 | 1223 |
| Luck +1 | 14.3% | 12.5% | 9.9% | 1.0% | 5 | 15 | 30 |
| Luck +2..+4 | 28.2% | 24.7% | 0.7% | 0.0% | 3 | 7 | 14 |
| Luck +5..+7 | 42.1% | 36.9% | 0.0% | 0.0% | 2 | 5 | 9 |
| Luck +8..+10 | 56.1% | 49.1% | 0.0% | 0.0% | 1 | 3 | 6 |
| Luck +11..+13 | 70.0% | 61.3% | 0.0% | 0.0% | 1 | 2 | 4 |
| lenses, Luck 0 | 20.0% | 12.5% | 3.5% | 0.1% | 4 | 11 | 21 |
| lenses, Luck +3 | 39.5% | 24.7% | 0.1% | 0.0% | 2 | 5 | 10 |
| lenses, Luck -3 | 0.5% | 0.3% | 92.4% | 85.4% | 132 | 437 | 873 |

## Human data

Method: see tools/ybccheck_search_scan.py. Games of 1,000+ turns, capped accounts left out; strong = ascenders and near-ascenders (message tables rawN), ordinary = the ordinary cohort (5,000+ turn games that ended above Dlvl 20 without Gehennom). A counted search is seen as "Count: N" on the message line followed by a message from the same square. Searches without a count are not visible, so every number is a lower bound on searching and the shares are shares of counted searching.

| group | games | accounts | observed turns |
|---|---|---|---|
| ascended | 281 | 104 | 1,849,409 |
| near | 265 | 155 | 890,853 |
| strong | 546 | 212 | 2,740,262 |
| ordinary | 298 | 178 | 1,183,646 |

### Hidden doors and passages found (messages "You find a hidden door." / "passage.")

| group | band | finds (door/passage) | games with a find | accounts with a find | finds per 1,000 turns |
|---|---|---|---|---|---|
| ascended | Dlvl 1-2 | 77 (63/14) | 14.2% | 24.0% | 0.38 |
| ascended | Dlvl 3-4 | 467 (306/161) | 37.7% | 47.1% | 1.73 |
| ascended | Dlvl 5-9 | 606 (329/277) | 29.2% | 39.4% | 1.06 |
| ascended | Dlvl 10+ | 2602 (2351/251) | 38.4% | 51.9% | 3.23 |
| near | Dlvl 1-2 | 44 (29/15) | 6.0% | 9.0% | 0.48 |
| near | Dlvl 3-4 | 317 (186/131) | 29.8% | 36.8% | 2.31 |
| near | Dlvl 5-9 | 496 (277/219) | 24.5% | 31.6% | 1.77 |
| near | Dlvl 10+ | 1001 (751/250) | 36.6% | 47.1% | 2.62 |
| strong | Dlvl 1-2 | 121 (92/29) | 10.3% | 17.0% | 0.41 |
| strong | Dlvl 3-4 | 784 (492/292) | 33.9% | 45.3% | 1.93 |
| strong | Dlvl 5-9 | 1102 (606/496) | 26.9% | 39.2% | 1.29 |
| strong | Dlvl 10+ | 3603 (3102/501) | 37.5% | 52.8% | 3.03 |
| ordinary | Dlvl 1-2 | 100 (77/23) | 17.1% | 23.0% | 0.34 |
| ordinary | Dlvl 3-4 | 914 (565/349) | 60.7% | 64.0% | 2.37 |
| ordinary | Dlvl 5-9 | 676 (395/281) | 41.9% | 51.1% | 1.48 |
| ordinary | Dlvl 10+ | 110 (76/34) | 7.4% | 11.8% | 2.37 |

Levels visited on Dlvl 1 and 2 where a hidden door or passage was found:

| group | Dlvl 1 | Dlvl 2 |
|---|---|---|
| ascended | 10.5% of 238 | 11.9% of 218 |
| near | 6.1% of 115 | 11.1% of 108 |
| strong | 9.1% of 353 | 11.7% of 326 |
| ordinary | 14.5% of 241 | 9.9% of 232 |

Dlvl 1 and 2 levels with a find, by whether the role searches by itself from XL 1 (Archeologist, Ranger):

| group | Archeologist/Ranger | other roles |
|---|---|---|
| ascended | 26.4% of 53 levels (29 games) | 9.2% of 403 levels (252 games) |
| near | 33.3% of 21 levels (22 games) | 5.9% of 202 levels (243 games) |
| strong | 28.4% of 74 levels (51 games) | 8.1% of 605 levels (495 games) |
| ordinary | 48.1% of 52 levels (33 games) | 7.8% of 421 levels (265 games) |

### Engravings that mark a hidden closet

A closet with a teleport or trap door trap has a dust engraving on the room square just inside its secret door ("ad aerarium" for teleport and level-teleport, "Vlad was here" for a trap door). Reading it is the cue to search there. Engravings are scuffed by walking, so the matcher takes any read text of the same length with 55% of the letters intact. "Found next to" = a hidden door or passage was reported within one square of the engraving square in the next 400 turns.

| group | engraving | seen | games | found next to it | counted search on the square |
|---|---|---|---|---|---|
| ascended | ad aerarium, Dlvl 1-14 (teleporter closet beside a vault) | 28 | 25 | 71.4% | 10.7% |
| ascended | ad aerarium, Dlvl 15+ (level-teleporter closet) | 27 | 16 | 74.1% | 22.2% |
| ascended | Vlad was here (trap door closet) | 71 | 36 | 45.1% | 16.9% |
| near | ad aerarium, Dlvl 1-14 (teleporter closet beside a vault) | 23 | 17 | 65.2% | 8.7% |
| near | ad aerarium, Dlvl 15+ (level-teleporter closet) | 26 | 18 | 38.5% | 7.7% |
| near | Vlad was here (trap door closet) | 77 | 36 | 31.2% | 0.0% |
| strong | ad aerarium, Dlvl 1-14 (teleporter closet beside a vault) | 51 | 42 | 68.6% | 9.8% |
| strong | ad aerarium, Dlvl 15+ (level-teleporter closet) | 53 | 34 | 56.6% | 15.1% |
| strong | Vlad was here (trap door closet) | 148 | 72 | 37.8% | 8.1% |
| ordinary | ad aerarium, Dlvl 1-14 (teleporter closet beside a vault) | 53 | 46 | 71.7% | 15.1% |
| ordinary | ad aerarium, Dlvl 15+ (level-teleporter closet) | 1 | 1 | 0.0% | 0.0% |
| ordinary | Vlad was here (trap door closet) | 37 | 24 | 37.8% | 2.7% |

### Counted searching (stationary "Count: N" episodes)

| group | counted episodes | stand still | per 1,000 turns | per-account median | typical N | median N (quartiles) | at full HP |
|---|---|---|---|---|---|---|---|
| ascended | 5534 | 4167 (75.3%) | 2.25 | 0.62 (59 accts) | 50:1307, 10:781, 333:510, 100:386, 20:365 | 50 (20.0 to 100.0) | 70.9% |
| near | 2469 | 1975 (80.0%) | 2.22 | 0.82 (66 accts) | 20:651, 50:309, 10:174, 15:141, 100:132 | 20 (20.0 to 66.0) | 46.0% |
| strong | 8003 | 6142 (76.7%) | 2.24 | 0.87 (114 accts) | 50:1616, 20:1016, 10:955, 100:518, 333:510 | 50.0 (20.0 to 99.0) | 62.9% |
| ordinary | 4370 | 3663 (83.8%) | 3.09 | 1.45 (108 accts) | 20:997, 10:411, 50:363, 100:325, 30:248 | 22 (20.0 to 99.0) | 58.0% |

### Search spots (one square, one stay on a level)

Effort = counted search turns at that square, as a range: the low end credits each episode min(N, turns to the next message), the high end credits min(N, turns until the next count, the find, or the hero leaving the square). Found = a hidden door or passage was reported from that square. Dlvl 3 and up mixes the main dungeon with the Mines and other branches (the tables do not record the branch), so unfound spots there include places where nothing could be hidden.

| group | band | spots | found | effort when found, median low to high | found within 7 / 15 / 30 turns (high estimate) | effort when not found, median low to high | not-found spots at 15+ / 30+ turns (high estimate) |
|---|---|---|---|---|---|---|---|
| ascended | 1-2 | 198 | 3.0% | 12.5 to 12.5 (quartiles up to 14.0) | 33.3% / 83.3% / 83.3% | 8.0 to 11.5 (quartiles up to 36.25) | 45.3% / 32.3% |
| ascended | 3-4 | 361 | 36.3% | 4 to 4 (quartiles up to 7.0) | 77.1% / 92.4% / 96.2% | 13.5 to 20.0 (quartiles up to 66.75) | 61.3% / 41.3% |
| ascended | 5-9 | 654 | 22.6% | 3.0 to 3.0 (quartiles up to 6.0) | 79.1% / 93.9% / 98.6% | 12.0 to 27.0 (quartiles up to 97.0) | 63.6% / 48.2% |
| ascended | 10+ | 475 | 29.1% | 2.0 to 2.0 (quartiles up to 3.0) | 93.5% / 96.4% / 97.1% | 10 to 17 (quartiles up to 59.0) | 53.1% / 37.1% |
| near | 1-2 | 71 | 2.8% | 10.0 to 10.0 (quartiles up to 14.5) | 50.0% / 50.0% / 100.0% | 16 to 20 (quartiles up to 39.0) | 71.0% / 30.4% |
| near | 3-4 | 212 | 41.0% | 3 to 3 (quartiles up to 6.0) | 81.6% / 95.4% / 100.0% | 18 to 20 (quartiles up to 73.0) | 74.4% / 45.6% |
| near | 5-9 | 353 | 33.7% | 4 to 4 (quartiles up to 7.0) | 80.7% / 93.3% / 98.3% | 16.0 to 22.0 (quartiles up to 61.0) | 69.2% / 45.7% |
| near | 10+ | 531 | 27.3% | 2 to 2 (quartiles up to 5.0) | 84.1% / 94.5% / 97.9% | 17.0 to 22.5 (quartiles up to 77.0) | 66.6% / 45.1% |
| strong | 1-2 | 269 | 3.0% | 12.5 to 12.5 (quartiles up to 15.25) | 37.5% / 75.0% / 87.5% | 10 to 15 (quartiles up to 39.0) | 52.1% / 31.8% |
| strong | 3-4 | 573 | 38.0% | 3.0 to 3.0 (quartiles up to 7.0) | 78.9% / 93.6% / 97.7% | 15 to 20 (quartiles up to 68.0) | 65.9% / 42.8% |
| strong | 5-9 | 1007 | 26.5% | 3 to 3 (quartiles up to 6.0) | 79.8% / 93.6% / 98.5% | 13.0 to 26.0 (quartiles up to 84.25) | 65.4% / 47.4% |
| strong | 10+ | 1006 | 28.1% | 2 to 2 (quartiles up to 4.0) | 88.7% / 95.4% / 97.5% | 14 to 20 (quartiles up to 66.5) | 60.3% / 41.4% |
| ordinary | 1-2 | 304 | 2.0% | 5.5 to 5.5 (quartiles up to 14.0) | 50.0% / 66.7% / 83.3% | 20.0 to 32.5 (quartiles up to 76.0) | 76.8% / 53.4% |
| ordinary | 3-4 | 731 | 30.8% | 4 to 4 (quartiles up to 9.0) | 69.8% / 92.4% / 98.2% | 19.0 to 22.0 (quartiles up to 61.75) | 73.9% / 43.1% |
| ordinary | 5-9 | 706 | 23.2% | 4.0 to 4.0 (quartiles up to 10.0) | 68.3% / 87.8% / 95.1% | 15.0 to 20.0 (quartiles up to 60.75) | 68.3% / 41.7% |
| ordinary | 10+ | 101 | 19.8% | 3.5 to 3.5 (quartiles up to 6.25) | 80.0% / 95.0% / 100.0% | 26 to 42 (quartiles up to 85.0) | 75.3% / 63.0% |

Spots at full HP only (so not resting to heal):

| group | band | spots | found | effort when not found, median (quartiles) |
|---|---|---|---|---|
| ascended | 1-2 | 121 | 4.1% | 8.0 to 14.0 (quartiles up to 36.25) |
| ascended | 3-4 | 261 | 46.0% | 12 to 20 (quartiles up to 78.0) |
| ascended | 5-9 | 400 | 30.5% | 11.5 to 26.5 (quartiles up to 110.0) |
| ascended | 10+ | 260 | 40.0% | 8.0 to 11.0 (quartiles up to 45.5) |
| near | 1-2 | 42 | 4.8% | 16.0 to 20.0 (quartiles up to 20.5) |
| near | 3-4 | 132 | 59.1% | 15.0 to 20.0 (quartiles up to 37.75) |
| near | 5-9 | 188 | 46.8% | 11.0 to 17.0 (quartiles up to 32.25) |
| near | 10+ | 233 | 39.9% | 13.0 to 18.5 (quartiles up to 42.25) |
| strong | 1-2 | 163 | 4.3% | 10.0 to 17.0 (quartiles up to 33.0) |
| strong | 3-4 | 393 | 50.4% | 13 to 20 (quartiles up to 55.5) |
| strong | 5-9 | 588 | 35.7% | 11.0 to 20.0 (quartiles up to 83.5) |
| strong | 10+ | 493 | 40.0% | 10.0 to 15.0 (quartiles up to 43.25) |
| ordinary | 1-2 | 172 | 2.9% | 20 to 22 (quartiles up to 65.5) |
| ordinary | 3-4 | 482 | 40.9% | 17 to 20 (quartiles up to 37.0) |
| ordinary | 5-9 | 352 | 35.2% | 12.5 to 20.0 (quartiles up to 32.0) |
| ordinary | 10+ | 30 | 46.7% | 8.0 to 12.5 (quartiles up to 39.75) |

### Searching where nothing needed to be hidden (Dlvl 1-2)

| group | games with a full-HP counted search spot on Dlvl 1-2 (accounts) | search turns per 1,000 turns at full HP, low estimate: Dlvl 1-2 / 3-4 / 5-9 | per game that did it, median search turns low to high | finds per such level |
|---|---|---|---|---|
| ascended | 20.3% (any HP 25.6%; 31.7% of accounts) | 13.7 / 22.3 / 58.8 | 10 to 12 (quartiles up to 33.0) | 10.5% of Dlvl 1 levels, 11.9% of Dlvl 2 |
| near | 10.6% (any HP 15.5%; 14.2% of accounts) | 10.1 / 11.2 / 9.2 | 20.0 to 20.0 (quartiles up to 48.0) | 6.1% of Dlvl 1 levels, 11.1% of Dlvl 2 |
| strong | 15.6% (any HP 20.7%; 24.5% of accounts) | 12.6 / 18.6 / 42.5 | 14 to 17 (quartiles up to 40.0) | 9.1% of Dlvl 1 levels, 11.7% of Dlvl 2 |
| ordinary | 23.5% (any HP 30.9%; 28.1% of accounts) | 42.4 / 43.5 / 14.2 | 34.0 to 43.0 (quartiles up to 167.25) | 14.5% of Dlvl 1 levels, 9.9% of Dlvl 2 |

### How strong players and ordinary players get out when stuck (Dlvl 3+, stays with 60 or more counted search turns, low estimate)

| group | stays | later found a hidden door/passage | kicked one open | dug through rock or wall | fell through a trap door or hole | kicked a wall and hurt | none of these seen | median search turns (quartiles) | left deeper / shallower |
|---|---|---|---|---|---|---|---|---|---|
| ascended | 190 | 21.1% | 0.0% | 3.7% | 4.2% | 0.0% | 73.7% | 119.0 (81.25 to 238.75) | 72.2% / 27.8% |
| near | 141 | 20.6% | 0.7% | 7.1% | 3.5% | 1.4% | 73.8% | 121 (84.0 to 167.0) | 66.7% / 33.3% |
| strong | 331 | 20.8% | 0.3% | 5.1% | 3.9% | 0.6% | 73.7% | 120 (82.5 to 197.5) | 69.8% / 30.2% |
| ordinary | 223 | 29.6% | 0.4% | 5.4% | 4.0% | 0.4% | 65.9% | 114 (76.0 to 178.0) | 57.7% / 42.3% |

Same, counting only searches that began at full HP: ascended 99 stays, 22.2% later found one, 6.1% dug or fell, 71.7% none seen; near 29 stays, 44.8% later found one, 17.2% dug or fell, 48.3% none seen; strong 128 stays, 27.3% later found one, 8.6% dug or fell, 66.4% none seen; ordinary 73 stays, 52.1% later found one, 6.8% dug or fell, 42.5% none seen.

Kick-opened secret doors/passages over all games (messages "You kick open a secret door/passage!", "Your kick uncovers a secret door!"):

- ascended: 3 messages, 1.1% of games; "That hurts!" 83
- near: 9 messages, 1.5% of games; "That hurts!" 120
- strong: 12 messages, 1.3% of games; "That hurts!" 203
- ordinary: 1 messages, 0.3% of games; "That hurts!" 37

Finds that came with a counted search from that square: ascended Dlvl 1-2 7.8% of 77, Dlvl 3+ 13.4% of 3675; near Dlvl 1-2 6.8% of 44, Dlvl 3+ 21.7% of 1814; strong Dlvl 1-2 7.4% of 121, Dlvl 3+ 16.2% of 5489; ordinary Dlvl 1-2 6.0% of 100, Dlvl 3+ 26.2% of 1700. The rest were found with uncounted presses, autosearch, or a count whose messages were not seen.

### Example lines

- Dlvl 29 (ascended): `Count: 10` then `You find a hidden door.`
- Dlvl 42 (ascended): `Count: 10` then `You find a hidden door.`
- Dlvl 42 (ascended): `Count: 10` then `You find a hidden door.`
- Dlvl 1 (near), turn 204: `You find a hidden door.`
- Dlvl 2 (near), turn 226: `You find a hidden door.`
- Dlvl 2 (ascended), turn 19245: `You find a hidden door.`
- Kick: `Crash!  You kick open a secret passage!`; scuffed marker: `You read: "ad a?rariur".`; stopped count: `You stop searching.`

## Verdict

**PARTLY SUPPORTED.**

- Supported from the source: 1/7 per search per hidden square at Luck 0 (and at Luck -1 or +1); 15 searches miss 9.9%, 30 miss 1.0%. Luck +2 or better roughly doubles it (28% at +2 to +4, 42% at +5 to +7); Luck -2 or worse takes it to 0.4% per search, so searching is hopeless while Luck is bad; lenses raise it to 1/5 (miss 3.5% after 15). Unseen traps are found at 1/8 (Luck 0) and lenses do not help.
- Not as stated: room doors and corridors that connect the stairs are never hidden on Dlvl 1-2, but hidden closets are not rare there. 9.1% of Dlvl 1 levels and 11.7% of Dlvl 2 levels a strong player visited had a hidden door or passage found (ordinary players 14.5% and 9.9%); for Archeologists and Rangers, who search by themselves, 28.4% of those levels. Nothing on the route between the stairs needs it.
- Human budget: for strong-player counted-search spots at full HP on Dlvl 3-4 that found a hidden thing, 94.4% of the finds came within 15 counted turns and 98.5% within 30 (single square at Luck 0: 90% and 99%). Of counted-search spots that found nothing, 65.9% (Dlvl 3-4) to 65.4% (5-9) ran past 15 turns and 42.8% to 47.4% ran past 30 for strong players: at least a third of the unsuccessful searching went on after the point where a hidden square would have been found with 99% probability.
- Waste on Dlvl 1-2: 15.6% of strong-player games (24.5% of accounts) had a full-HP counted search on Dlvl 1 or 2, 23.5% of ordinary games (28.1% of accounts); 4.3% and 2.9% of those spots found something. Ordinary players put 42.4 search turns per 1,000 turns into Dlvl 1-2 against 12.6 for strong players (low estimate, full HP); strong players search more on Dlvl 5-9 (42.5 per 1,000 turns).
- When stuck (Dlvl 3+, 60 or more counted turns in one stay): strong players later found a hidden door or passage in 20.8% of those stays (ordinary 29.6%), dug through or fell in 9.0% (9.4%), kicked one open in 0.3% of stays; 73.7% (65.9%) show none of these and left another way, mostly deeper (69.8%). Kicking is not a habit: 12 kick-opened secret doors in 546 strong games against 203 "That hurts!" messages.

Caveats: only counted searches are visible; the tables record no branch, so Dlvl 3 and up includes the Mines and other branches where no passage can be hidden; "found" needs the message to appear at the same square as the count; resting with a count looks the same as searching (full-HP rows reduce this); curses re-display filtering can drop a repeated message within 30 turns.

Proposed book text (chapter 16-dungeon.md or 14-luck.md): "Each search finds a hidden door or passage next to you about one time in seven. Fifteen searches in one spot miss it 10% of the time and thirty miss 1%, so if thirty found nothing, go somewhere else. Bad Luck (-2 or worse) makes searching close to useless; worn lenses raise the chance to one in five." and "On Dlvl 1 and 2 the doors and corridors between the stairs are never hidden. Only dead-end closets are, and a scuffed engraving reading 'ad aerarium' marks one with a teleport trap that goes into the vault; search there."

