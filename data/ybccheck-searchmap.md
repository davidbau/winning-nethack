# Where players search: map context of counted-search spots (YBC check, search map)

Method: tools/ybccheck_searchmap_scan.py (pyte replay of the ttyrecs, map at the first "Count: N" prompt of each spot), tools/ybccheck_searchmap.py (this file). Cohorts and spot definition as in data/ybccheck-search.md: 546 strong games (ascended + near) and 298 ordinary games. Only counted searches ("Count: N" then a message from the same square) are seen; plain `s` presses print nothing, so these are the counted-search spots, not all searching. Curses-layout recordings are not replayed (the map is offset and framed), so the spots below are the tty-layout ones.

## Coverage

| cohort | band | spots | mapped (tty) | share mapped |
|---|---|---|---|---|
| strong | Dlvl 3+ | 2586 | 1768 | 68.4% |
| strong | Dlvl 1-2 | 269 | 180 | 66.9% |
| ordinary | Dlvl 3+ | 1538 | 1305 | 84.9% |
| ordinary | Dlvl 1-2 | 304 | 273 | 89.8% |

Bias check: do the mapped spots look like the unmapped (curses) ones? Found-rate and median counted turns (high estimate), Dlvl 3+.

| cohort | mapped: spots, found, median effort | unmapped: spots, found, median effort |
|---|---|---|
| strong | 1768, 30.9%, 15.0 | 818, 27.1%, 10.0 |
| ordinary | 1305, 28.0%, 18 | 233, 18.9%, 20 |

## Dlvl 3 and deeper (main panels)

Share of mapped search spots in each context, with the success rate per context (found = a hidden door or passage was reported from that square by the end of the stay; within 15 / 30 = found and at most that many counted turns spent there, as a share of all spots in the row). The 95% interval on the strong minus ordinary difference in share is an account-clustered bootstrap (1,000 resamples).

| context | strong spots | strong share | ordinary spots | ordinary share | share diff (95% CI), points | strong found | ordinary found | strong found in 15 / 30 | ordinary found in 15 / 30 | strong effort median (q1-q3) | ordinary effort median (q1-q3) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dead end | 211 | 11.9% | 165 | 12.6% | -0.7 (-5.1 to 4.0) | 78.7% | 79.4% | 75.8% / 78.7% | 69.7% / 78.2% | 3 (1.0-9.0) | 7 (3.0-14.0) |
| bend / fork | 278 | 15.7% | 195 | 14.9% | +0.8 (-5.9 to 8.8) | 52.5% | 37.4% | 51.4% / 52.2% | 33.8% / 36.4% | 7.0 (3.0-20.0) | 17 (6.0-38.0) |
| corridor | 12 | 0.7% | 19 | 1.5% | -0.8 (-2.1 to 0.3) | 8.3% | 0.0% | 8.3% / 8.3% | 0.0% / 0.0% | 15.0 (9.0-86.5) | 20 (10.0-51.0) |
| doorway | 136 | 7.7% | 118 | 9.0% | -1.3 (-5.2 to 2.5) | 38.2% | 50.8% | 36.0% / 38.2% | 47.5% / 50.0% | 10.0 (3.0-40.0) | 10.0 (4.0-21.75) |
| room wall | 744 | 42.1% | 587 | 45.0% | -2.9 (-15.5 to 8.4) | 19.4% | 12.9% | 17.5% / 18.5% | 12.3% / 12.6% | 20.0 (6.75-73.25) | 20 (9.0-61.5) |
| room interior | 355 | 20.1% | 198 | 15.2% | +4.9 (-5.8 to 16.9) | 7.3% | 7.6% | 5.9% / 6.8% | 7.6% / 7.6% | 45 (13.0-113.5) | 20.0 (11.0-57.75) |
| enclosed | 32 | 1.8% | 23 | 1.8% | +0.0 (-2.0 to 2.2) | 34.4% | 43.5% | 21.9% / 25.0% | 21.7% / 26.1% | 27.0 (11.25-123.5) | 38 (6.5-111.5) |
| ALL | 1768 | 100.0% | 1305 | 100.0% | - | 30.9% | 28.0% | 28.9% / 30.2% | 25.2% / 27.1% | 15.0 (4.0-57.25) | 18 (7.0-45.0) |

Flags (not exclusive):

| flag | strong spots | strong share | strong found | ordinary spots | ordinary share | ordinary found | share diff (95% CI), points | strong effort median | ordinary effort median |
|---|---|---|---|---|---|---|---|---|---|
| next to stairs (within 2) | 117 | 6.6% | 17.1% | 109 | 8.4% | 14.7% | -1.7 (-4.0 to 0.8) | 22 | 19 |
| facing a large blank region (>= 150 cells) | 754 | 42.6% | 55.4% | 630 | 48.3% | 45.7% | -5.6 (-16.0 to 5.4) | 7.0 | 11.0 |
| facing a very large blank region (>= 300 cells) | 499 | 28.2% | 60.9% | 419 | 32.1% | 54.4% | -3.9 (-12.1 to 4.8) | 5 | 10 |
| closet-like pocket (walkable area <= 8 squares) | 42 | 2.4% | 31.0% | 31 | 2.4% | 41.9% | +0.0 (-2.7 to 2.7) | 27.0 | 31 |
| dead end AND large blank region | 191 | 10.8% | 80.1% | 147 | 11.3% | 82.3% | -0.5 (-4.8 to 4.1) | 3 | 6 |
| no blank region (< 60 cells) and not a dead end | 669 | 37.8% | 7.2% | 438 | 33.6% | 6.4% | +4.3 (-5.3 to 14.2) | 32 | 24.0 |

Success and persistence by context group (difference = strong minus ordinary, 95% account-clustered bootstrap CI; effort-weighted share = share of all counted search turns, high estimate):

| group | strong found | ordinary found | found diff, points (CI) | strong found in 15 | ordinary found in 15 | found-in-15 diff (CI) | effort-weighted share strong / ordinary | median turns when not found, strong / ordinary |
|---|---|---|---|---|---|---|---|---|
| corridor spots (dead end, bend / fork, straight) | 62.5% (501) | 53.8% (379) | +8.7 (-4.1 to 22.6) | 60.7% | 47.8% | +12.9 (0.0 to 26.0) | 9.4% / 27.4% | 20.0 / 22 |
| dead end | 78.7% (211) | 79.4% (165) | -0.7 (-7.7 to 7.9) | 75.8% | 69.7% | +6.1 (-4.0 to 16.1) | 1.3% / 2.6% | 16 / 20.0 |
| bend / fork | 52.5% (278) | 37.4% (195) | +15.1 (-2.6 to 30.6) | 51.4% | 33.8% | +17.6 (0.8 to 34.2) | 7.6% / 23.9% | 20.0 / 23.5 |
| doorway | 38.2% (136) | 50.8% (118) | -12.6 (-31.6 to 7.5) | 36.0% | 47.5% | -11.5 (-29.0 to 7.0) | 5.2% / 4.8% | 28.0 / 21.0 |
| room wall | 19.4% (744) | 12.9% (587) | +6.5 (-3.5 to 18.3) | 17.5% | 12.3% | +5.2 (-5.0 to 16.1) | 57.5% / 50.9% | 30.0 / 22 |
| room interior | 7.3% (355) | 7.6% (198) | -0.3 (-9.2 to 7.7) | 5.9% | 7.6% | -1.7 (-10.1 to 6.4) | 26.1% / 14.6% | 51 / 23 |
| room spots (doorway, wall, interior) | 18.0% (1235) | 16.7% (903) | +1.3 (-6.6 to 10.2) | 16.2% | 15.8% | +0.4 (-7.5 to 9.1) | 88.9% / 70.4% | 33 / 22.0 |

Overall found share, strong minus ordinary: +2.9 points (95% CI -7.0 to 12.6); found within 15 counted turns: +3.7 (-6.0 to 13.6).

Where the finds were (share of all found spots in the band):

| context | strong finds | strong share of finds | ordinary finds | ordinary share of finds |
|---|---|---|---|---|
| dead end | 166 | 30.4% | 131 | 35.9% |
| bend / fork | 146 | 26.7% | 73 | 20.0% |
| corridor | 1 | 0.2% | 0 | 0.0% |
| doorway | 52 | 9.5% | 60 | 16.4% |
| room wall | 144 | 26.4% | 76 | 20.8% |
| room interior | 26 | 4.8% | 15 | 4.1% |
| enclosed | 11 | 2.0% | 10 | 2.7% |

Large-blank-region threshold, share of spots (strong / ordinary): >= 60: 62.0% / 66.3%; >= 100: 49.3% / 56.2%; >= 150: 42.6% / 48.3%; >= 200: 36.9% / 41.1%; >= 300: 28.2% / 32.1%; >= 400: 21.7% / 25.3%.

## Dlvl 1-2 (nothing on the way between the stairs is hidden)

Share of mapped search spots in each context, with the success rate per context (found = a hidden door or passage was reported from that square by the end of the stay; within 15 / 30 = found and at most that many counted turns spent there, as a share of all spots in the row). The 95% interval on the strong minus ordinary difference in share is an account-clustered bootstrap (1,000 resamples).

| context | strong spots | strong share | ordinary spots | ordinary share | share diff (95% CI), points | strong found | ordinary found | strong found in 15 / 30 | ordinary found in 15 / 30 | strong effort median (q1-q3) | ordinary effort median (q1-q3) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dead end | 13 | 7.2% | 18 | 6.6% | +0.6 (-5.4 to 7.4) | 0.0% | 0.0% | 0.0% / 0.0% | 0.0% / 0.0% | 20 (20.0-28.0) | 20.0 (20.0-22.0) |
| bend / fork | 31 | 17.2% | 32 | 11.7% | +5.5 (-3.3 to 16.4) | 9.7% | 0.0% | 9.7% / 9.7% | 0.0% / 0.0% | 20 (10.0-40.0) | 20.0 (11.75-65.0) |
| corridor | 2 | 1.1% | 3 | 1.1% | +0.0 (-1.7 to 2.2) | 0.0% | 0.0% | 0.0% / 0.0% | 0.0% / 0.0% | 18.5 (15.25-21.75) | 32 (17.5-46.0) |
| doorway | 19 | 10.6% | 36 | 13.2% | -2.6 (-10.2 to 3.8) | 0.0% | 0.0% | 0.0% / 0.0% | 0.0% / 0.0% | 19 (10.0-80.5) | 35.5 (15.75-60.0) |
| room wall | 80 | 44.4% | 120 | 44.0% | +0.5 (-12.1 to 11.4) | 5.0% | 4.2% | 3.8% / 5.0% | 2.5% / 3.3% | 20.0 (10.0-59.25) | 33.0 (14.75-76.25) |
| room interior | 33 | 18.3% | 63 | 23.1% | -4.7 (-17.6 to 6.3) | 0.0% | 0.0% | 0.0% / 0.0% | 0.0% / 0.0% | 44 (13.0-87.0) | 50 (23.5-139.0) |
| enclosed | 2 | 1.1% | 1 | 0.4% | +0.7 (-0.8 to 3.1) | 0.0% | 0.0% | 0.0% / 0.0% | 0.0% / 0.0% | 30.5 (26.25-34.75) | 87 (87-87) |
| ALL | 180 | 100.0% | 273 | 100.0% | - | 3.9% | 1.8% | 3.3% / 3.9% | 1.1% / 1.5% | 20.0 (10.0-57.25) | 36 (17.0-82.0) |

Flags (not exclusive):

| flag | strong spots | strong share | strong found | ordinary spots | ordinary share | ordinary found | share diff (95% CI), points | strong effort median | ordinary effort median |
|---|---|---|---|---|---|---|---|---|---|
| next to stairs (within 2) | 35 | 19.4% | 5.7% | 27 | 9.9% | 0.0% | +9.6 (-3.6 to 19.7) | 40 | 90 |
| facing a large blank region (>= 150 cells) | 69 | 38.3% | 2.9% | 101 | 37.0% | 2.0% | +1.3 (-9.0 to 10.5) | 20 | 20 |
| facing a very large blank region (>= 300 cells) | 29 | 16.1% | 6.9% | 52 | 19.0% | 3.8% | -2.9 (-10.9 to 6.3) | 20 | 20.0 |
| closet-like pocket (walkable area <= 8 squares) | 3 | 1.7% | 0.0% | 5 | 1.8% | 0.0% | -0.2 (-2.8 to 3.2) | 39 | 32 |
| dead end AND large blank region | 11 | 6.1% | 0.0% | 14 | 5.1% | 0.0% | +1.0 (-3.8 to 8.5) | 20 | 20.0 |
| no blank region (< 60 cells) and not a dead end | 66 | 36.7% | 0.0% | 108 | 39.6% | 0.0% | -2.9 (-16.0 to 8.8) | 25.0 | 52.5 |

Success and persistence by context group (difference = strong minus ordinary, 95% account-clustered bootstrap CI; effort-weighted share = share of all counted search turns, high estimate):

| group | strong found | ordinary found | found diff, points (CI) | strong found in 15 | ordinary found in 15 | found-in-15 diff (CI) | effort-weighted share strong / ordinary | median turns when not found, strong / ordinary |
|---|---|---|---|---|---|---|---|---|
| corridor spots (dead end, bend / fork, straight) | 6.5% (46) | 0.0% (53) | +6.5 (0.0 to 14.6) | 6.5% | 0.0% | +6.5 (0.0 to 14.7) | 11.7% / 5.6% | 20 / 20 |
| dead end | 0.0% (13) | 0.0% (18) | +0.0 (0.0 to 0.0) | 0.0% | 0.0% | +0.0 (0.0 to 0.0) | 2.5% / 1.1% | 20 / 20.0 |
| bend / fork | 9.7% (31) | 0.0% (32) | +9.7 (0.0 to 22.2) | 9.7% | 0.0% | +9.7 (0.0 to 22.2) | 9.0% / 4.3% | 25.0 / 20.0 |
| doorway | 0.0% (19) | 0.0% (36) | +0.0 (0.0 to 0.0) | 0.0% | 0.0% | +0.0 (0.0 to 0.0) | 17.6% / 7.0% | 19 / 35.5 |
| room wall | 5.0% (80) | 4.2% (120) | +0.8 (-6.3 to 9.8) | 3.8% | 2.5% | +1.3 (-4.3 to 8.5) | 54.4% / 71.3% | 20.0 / 33 |
| room interior | 0.0% (33) | 0.0% (63) | +0.0 (0.0 to 0.0) | 0.0% | 0.0% | +0.0 (0.0 to 0.0) | 15.9% / 15.9% | 44 / 50 |
| room spots (doorway, wall, interior) | 3.0% (132) | 2.3% (219) | +0.7 (-3.8 to 6.7) | 2.3% | 1.4% | +0.9 (-2.4 to 5.1) | 87.9% / 94.2% | 20.0 / 40.0 |

Overall found share, strong minus ordinary: +2.1 points (95% CI -1.2 to 6.8); found within 15 counted turns: +2.2 (-0.8 to 6.6).

Where the finds were (share of all found spots in the band):

| context | strong finds | strong share of finds | ordinary finds | ordinary share of finds |
|---|---|---|---|---|
| dead end | 0 | 0.0% | 0 | 0.0% |
| bend / fork | 3 | 42.9% | 0 | 0.0% |
| corridor | 0 | 0.0% | 0 | 0.0% |
| doorway | 0 | 0.0% | 0 | 0.0% |
| room wall | 4 | 57.1% | 5 | 100.0% |
| room interior | 0 | 0.0% | 0 | 0.0% |
| enclosed | 0 | 0.0% | 0 | 0.0% |

Large-blank-region threshold, share of spots (strong / ordinary): >= 60: 62.8% / 59.3%; >= 100: 48.3% / 47.6%; >= 150: 38.3% / 37.0%; >= 200: 30.0% / 29.7%; >= 300: 16.1% / 19.0%; >= 400: 11.1% / 12.8%.

## Dlvl 3+, spots begun at full HP only (not resting)

| context | strong spots | strong share | strong found | ordinary spots | ordinary share | ordinary found |
|---|---|---|---|---|---|---|
| dead end | 163 | 16.5% | 77.9% | 133 | 17.4% | 81.2% |
| bend / fork | 159 | 16.1% | 69.8% | 113 | 14.8% | 54.0% |
| corridor | 8 | 0.8% | 12.5% | 11 | 1.4% | 0.0% |
| doorway | 92 | 9.3% | 44.6% | 90 | 11.8% | 55.6% |
| room wall | 383 | 38.8% | 24.5% | 321 | 42.0% | 19.9% |
| room interior | 165 | 16.7% | 12.1% | 80 | 10.5% | 11.2% |
| enclosed | 18 | 1.8% | 55.6% | 16 | 2.1% | 62.5% |
| ALL | 988 | 100.0% | 40.9% | 764 | 100.0% | 39.5% |

## Screen position (hero column and row at search start)

Pooled on the 80x21 map in 4x3-square bins (20 columns by 7 rows); every spot counts once. Maps in data/ybccheck-searchmap.json under "heat". To compare layouts without the effect of how many spots each cohort has, each map is also summarised by simple spread numbers.

| cohort | band | all spots | mean column | mean row | share in outer 8 columns each side | share in top 3 / bottom 3 rows | share in middle 40 columns (20-59) |
|---|---|---|---|---|---|---|---|
| strong | 3+ | all 1768 | 38.1 | 10.3 | 8.8% | 3.3% / 5.1% | 66.0% |
| strong | 3+ | found 546 | 36.9 | 9.8 | 8.6% | 4.2% / 4.0% | 59.2% |
| strong | 1-2 | all 180 | 43.9 | 8.4 | 12.2% | 3.3% / 2.2% | 45.0% |
| strong | 1-2 | found 7 | 37.0 | 9.9 | 14.3% | 14.3% / 0.0% | 57.1% |
| ordinary | 3+ | all 1305 | 38.1 | 9.7 | 9.4% | 4.1% / 3.8% | 59.5% |
| ordinary | 3+ | found 365 | 38.3 | 10.1 | 6.6% | 2.7% / 3.0% | 61.6% |
| ordinary | 1-2 | all 273 | 35.7 | 9.7 | 9.2% | 2.9% / 2.9% | 56.4% |
| ordinary | 1-2 | found 5 | 51.6 | 10.2 | 0.0% | 20.0% / 40.0% | 80.0% |

Cosine similarity of the strong and ordinary position maps (1.0 = same shape): 3+|all 0.872; 3+|found 0.766; 1-2|all 0.417; 1-2|found 0.0; strong split halves|3+|all 0.9; ordinary split halves|3+|all 0.919. A cohort against a random half of itself is the yardstick for sampling noise.

## Verdict

**NO CLEAR DIFFERENCE IN WHERE; a weak hint in outcome and time at corridor bends.** On Dlvl 3+, the context mix of strong and ordinary search spots is the same within noise: dead ends 11% vs 12%, bends and forks 15% vs 14%, room wall 42% vs 44%, room interior 20% vs 15%, next to stairs 6.6% vs 8.4% (every share difference has a bootstrap CI that includes 0). The position maps are as alike as two halves of one cohort (cosine 0.872 between cohorts, 0.9 and 0.919 between random halves). Both cohorts find a hidden door or passage in 30.9% / 28.0% of spots overall, and in about four of five dead-end spots (78.7% / 79.4%). Dlvl 1-2 spots are distributed alike and almost never succeed (3.9% / 1.8%). What differs, weakly, is outcome and time at corridor bends, not placement: at bends and forks strong players found something in 52.5% of spots against 37.4% (CI of the difference -2.6 to 30.6 points, found within 15 turns CI 0.8 to 34.2), and corridor spots took 9.4% of strong counted turns against 27.4% of ordinary ones, while strong players put more of their turns into room spots (88.9% vs 70.4%). This rests on one cohort of tty-layout spots (68.4% of strong and 84.9% of ordinary Dlvl 3+ spots could be mapped) and wide intervals; it does not support a claim that strong players pick better places.

