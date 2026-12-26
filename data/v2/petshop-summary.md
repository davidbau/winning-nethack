# Pet shoplifting: rerun on rawN

Rerun of the group on rawN (data/v2/rawn-MANIFEST.json): 708 games (277 ascender, 431 near-ascender) with at least one native-size tty or curses piece, against 794 (334, 460) before; the 86 games that have only 80x24 legacy pieces are out.  Records are split into one message each.  Detectors that replayed on 80x24 now replay at the recorded size (tty: tools/sizeaudit_extract.Ctx; curses: tools/curses_extract.CCtx) through tools/v2_replay.py.

Detector: tools/v2_shop_replay.py (native-size replay with map and pet cells at each shop message; 419 pieces with a shop greeting or credit message) followed by the unchanged petshop_analyze.py and petshop_report.py.

| | Ascenders old | Ascenders new | Near old | Near new |
|---|---:|---:|---:|---:|
| games | 334 | 277 | 460 | 431 |
| games with a shop visit | 99 | 132 | 173 | 213 |
| games with the pet inside a shop | 57 | 95 | 89 | 131 |
| games with a pet theft | 16 | 27 | 27 | 47 |
| games with a door-standing theft | 13 | 19 | 19 | 33 |
| theft share of pet-in-shop games | 28% | 28% | 30% | 36% |
| thefts (distinct items) | 30 | 54 | 41 | 70 |
| thefts with the hero at the door or outside | 23 | 36 | 25 | 44 |
| median XL at the theft | 2.0 | 2.5 | 3 | 3.0 |
| thefts Dlvl 1-4 / 5-9 | 22 / 7 | 43 / 11 | 32 / 8 | 51 / 17 |
| thefts by class (top 4) | scroll 11, armor 6, spellbook 3, tool 2 | scroll 14, armor 13, food 7, potion 6 | scroll 8, armor 7, potion 7, food 6 | armor 11, potion 10, scroll 10, weapon 9 |

Spot checks (data/v2/shops-spot.txt): five new thefts (three tty, two curses) and the Prowler theft were found on the replayed frames as pet pick-up messages; the new ones are mostly on curses pieces, which the 80x24 replay could not read.
