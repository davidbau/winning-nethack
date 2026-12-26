# Pet accompaniment by Dlvl (ascenders)

Ascender and near-ascender games in rawN (PET_GROUPS=ascended,near) (tty and curses layouts): 708; pet drawn highlighted in 230 of them; in the others a pet is a following monster in a game with a pet-only message of its species, or just after a magic whistle (PET_COMBINED=1). Unit: one count per game and level: 1 if any descent from that Dlvl to a deeper level had a pet along, first or later (PET_ANY=1, PET_POOL=20, EVERY=1 in tools/pet_accompany.py; Dlvl 20 and deeper count as one level); original pet counts over new pet. Accompanied: a highlighted adjacent monster at departure and a highlighted monster within 4 squares on arrival (the pet_trip_h test, tools/events_fix.py). Original pet: letter lineage of the starting pet (Cav/Ran/Sam d, Wiz f, Kni u in 5.0 role.c; others the first highlighted d/f seen by Dlvl 4) while no death message (sad feeling, Your X is killed, shrieks of anguish) has been seen and the pet was with the hero or left on the level the hero is leaving. Any other accompanying pet is new. Levels 20 and deeper are one row, 20+.

| Dlvl | n | original | new | no pet | pet adjacent before | % original | % new |
|---|---|---|---|---|---|---|---|
| 1 | 358 | 245 | 3 | 110 | 248 | 68.4 | 0.8 |
| 2 | 363 | 219 | 31 | 113 | 251 | 60.3 | 8.5 |
| 3 | 353 | 175 | 41 | 137 | 217 | 49.6 | 11.6 |
| 4 | 348 | 141 | 49 | 158 | 191 | 40.5 | 14.1 |
| 5 | 335 | 101 | 47 | 187 | 149 | 30.1 | 14.0 |
| 6 | 299 | 65 | 49 | 185 | 116 | 21.7 | 16.4 |
| 7 | 260 | 37 | 48 | 175 | 85 | 14.2 | 18.5 |
| 8 | 231 | 26 | 42 | 163 | 68 | 11.3 | 18.2 |
| 9 | 218 | 20 | 43 | 155 | 63 | 9.2 | 19.7 |
| 10 | 183 | 13 | 34 | 136 | 47 | 7.1 | 18.6 |
| 11 | 164 | 8 | 27 | 129 | 35 | 4.9 | 16.5 |
| 12 | 136 | 4 | 18 | 114 | 22 | 2.9 | 13.2 |
| 13 | 126 | 4 | 17 | 105 | 21 | 3.2 | 13.5 |
| 14 | 128 | 4 | 11 | 113 | 15 | 3.1 | 8.6 |
| 15 | 129 | 3 | 12 | 114 | 16 | 2.3 | 9.3 |
| 16 | 127 | 4 | 14 | 109 | 18 | 3.1 | 11.0 |
| 17 | 132 | 4 | 16 | 112 | 20 | 3.0 | 12.1 |
| 18 | 124 | 4 | 13 | 107 | 17 | 3.2 | 10.5 |
| 19 | 121 | 3 | 14 | 104 | 19 | 2.5 | 11.6 |
| 20+ | 272 | 2 | 41 | 229 | 45 | 0.7 | 15.1 |

Games not recorded from the start assume the first starting-lineage pet seen is the original; the from-start-only counts are in the json.
