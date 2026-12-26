# Pet accompaniment by Dlvl (ascenders)

Ascender and near-ascender games in rawN (PET_GROUPS=ascended,near) (tty and curses layouts): 708; pet drawn highlighted in 230 of them; in the others a pet is a following monster in a game with a pet-only message of its species, or just after a magic whistle (PET_COMBINED=1). Unit: every descent from each Dlvl N to a deeper level, first or later (EVERY=1 in tools/pet_accompany.py). Accompanied: a highlighted adjacent monster at departure and a highlighted monster within 4 squares on arrival (the pet_trip_h test, tools/events_fix.py). Original pet: letter lineage of the starting pet (Cav/Ran/Sam d, Wiz f, Kni u in 5.0 role.c; others the first highlighted d/f seen by Dlvl 4) while no death message (sad feeling, Your X is killed, shrieks of anguish) has been seen and the pet was with the hero or left on the level the hero is leaving. Any other accompanying pet is new. Levels 20 and deeper are pooled into one bar.

| Dlvl | n | original | new | no pet | pet adjacent before | % original | % new |
|---|---|---|---|---|---|---|---|
| 1 | 764 | 289 | 16 | 459 | 312 | 37.8 | 2.1 |
| 2 | 1582 | 399 | 98 | 1085 | 507 | 25.2 | 6.2 |
| 3 | 1908 | 341 | 141 | 1426 | 491 | 17.9 | 7.4 |
| 4 | 1996 | 270 | 161 | 1565 | 449 | 13.5 | 8.1 |
| 5 | 1668 | 167 | 156 | 1345 | 334 | 10.0 | 9.4 |
| 6 | 1426 | 97 | 140 | 1189 | 247 | 6.8 | 9.8 |
| 7 | 1114 | 55 | 119 | 940 | 180 | 4.9 | 10.7 |
| 8 | 868 | 38 | 96 | 734 | 140 | 4.4 | 11.1 |
| 9 | 812 | 25 | 93 | 694 | 122 | 3.1 | 11.5 |
| 10 | 590 | 19 | 57 | 514 | 79 | 3.2 | 9.7 |
| 11 | 500 | 11 | 41 | 448 | 52 | 2.2 | 8.2 |
| 12 | 363 | 4 | 25 | 334 | 33 | 1.1 | 6.9 |
| 13 | 333 | 4 | 25 | 304 | 29 | 1.2 | 7.5 |
| 14 | 322 | 4 | 21 | 297 | 25 | 1.2 | 6.5 |
| 15 | 321 | 3 | 16 | 302 | 20 | 0.9 | 5.0 |
| 16 | 299 | 4 | 18 | 277 | 22 | 1.3 | 6.0 |
| 17 | 295 | 5 | 19 | 271 | 24 | 1.7 | 6.4 |
| 18 | 275 | 5 | 15 | 255 | 21 | 1.8 | 5.5 |
| 19 | 264 | 3 | 17 | 244 | 22 | 1.1 | 6.4 |
| 20+ | 4958 | 7 | 323 | 4628 | 377 | 0.1 | 6.5 |

Games not recorded from the start assume the first starting-lineage pet seen is the original; the from-start-only counts are in the json.
