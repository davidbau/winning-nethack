# Pipelines and camps: rerun on rawN

Rerun of the group on rawN (data/v2/rawn-MANIFEST.json): 708 games (277 ascender, 431 near-ascender) with at least one native-size tty or curses piece, against 794 (334, 460) before; the 86 games that have only 80x24 legacy pieces are out.  Records are split into one message each.  Detectors that replayed on 80x24 now replay at the recorded size (tty: tools/sizeaudit_extract.Ctx; curses: tools/curses_extract.CCtx) through tools/v2_replay.py.

| | ascenders old | ascenders new | near old | near new |
|---|---:|---:|---:|---:|
| games | 334 | 277 | 460 | 431 |
| games with 1,000+ observed turns | 214 | 231 | 308 | 323 |
| observed turns | 1812674 | 2278884 | 2016323 | 2186766 |
| camps | 62 | 81 | 55 | 59 |

Camp labels (new): ascended Sokoban puzzle work 41, altar or temple work 25, shop trading 8, Elbereth rest 2, heavy fighting 2, marker writing 1, buying protection 1, digging 1; near altar or temple work 31, Sokoban puzzle work 14, heavy fighting 5, dilute / blank pipeline 4, shop trading 2, digging 1, buying protection 1, unexplained 1
Camp branches (new): ascended Sokoban (boulders) 40, Gnomish Mines (gnomes/dwarves) 29, main dungeon or unlabelled (Dlvl 1-9) 8, main dungeon or unlabelled (Dlvl 10-25) 2, Castle / Valley zone (26-29) 1, Gehennom (Dlvl 30+) 1; near Gnomish Mines (gnomes/dwarves) 34, Sokoban (boulders) 14, main dungeon or unlabelled (Dlvl 1-9) 6, main dungeon or unlabelled (Dlvl 10-25) 4, Castle / Valley zone (26-29) 1
Busiest accounts (new): Prowler 29, choedev 16, beginnerplayer 7, Yurla 6.

| pipeline | ratio asc/near old | new | interval old | interval new |
|---|---:|---:|---|---|
| dilute_or_blank | 1.85 | 1.75 | 0.99 to 3.67 | 1.17 to 2.74 |
| dilute_potions | 1.66 | 1.64 | 0.90 to 3.10 | 1.03 to 2.57 |
| blank_scrolls | 3.74 | 3.15 | 1.05 to 21.60 | 1.42 to 9.93 |
| holy_water_batches | 2.78 | 1.91 | 0.26 to 8.91 | 0.61 to 4.57 |
| protection_buys | 0.79 | 1.00 | 0.10 to 2.85 | 0.49 to 1.82 |
| altar_sacrifice | 0.91 | 0.78 | 0.34 to 2.93 | 0.34 to 2.09 |
| wraith_xp | 1.01 | 0.97 | 0.32 to 4.21 | 0.46 to 2.54 |
| troll_farm | 1.19 | 0.88 | 0.25 to 4.06 | 0.50 to 1.62 |
| marker_writing | 7.15 | 5.63 | 2.85 to 19.40 | 3.10 to 10.48 |
| unicorn_gems | 1.79 | 1.57 | 0.00 to 6.95 | 0.81 to 3.72 |
| elbereth_camp | 0.48 | 0.65 | 0.27 to 0.86 | 0.27 to 1.23 |

Camps: one ascender account (Prowler, curses) supplies 29 of the 81 ascender camps, 15 of them in Sokoban; without that account Sokoban is 26 of 52 ascender camps.
