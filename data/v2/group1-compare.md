# Group 1 rerun on rawN: comparison with the old numbers

Group: events_*, firsts_*, pipelines_*, extras_* (farms), altar_*, altar2_*, late1_*, late2_*, gold_* (ledger, audit).
Chapters in scope: 00, 02, 06-10, 14-20.
Old = data/*.json from the 80x24 extraction (794 games). New = rawN, tty + curses pieces, legacy-80x24 pieces excluded (708 games).
Nothing outside data/v2/ and tools/v2_* was written. The full new outputs are in data/v2/group1/ (old file names; tty/ and raw/ hold side variants), because several old names in data/v2/ (gold-summary.json, gold-audit.json, firsts-summary.json) already belong to another group's run.

## Read this first: three variants, and why "dd" is the headline

- **dd** (the column "new"): tty pieces as extracted, curses pieces after tools/v2_dedupe.py.
- **tty**: tty pieces only (848 pieces, native size). This is the clean control: no curses re-emission, no legacy pieces.
- **raw**: tty + curses with no dedupe.

The curses reader re-emits old message-window lines when the window repaints. Evidence: "Welcome to experience level N." should occur about once per level. The ratio of welcome messages to distinct levels is exactly 1.00 in every tty piece, but median 3.4 (p90 10.7) in raw curses pieces. Raw curses rates per 1,000 turns are 5-9x the tty rates (near group: kills 183 vs 30, pickups 327 vs 36). So any count or rate that sums curses messages ("events", "offers", "kills", "episodes") is inflated in raw, and only partly repaired by dedupe (after dedupe the median welcome ratio is 1.00, p90 2.5, 28% of curses pieces still above 1.5). First-time medians are not affected by re-emission (a copy only adds later copies), so firsts are identical in dd and raw. Ratios that divide ascenders by near-ascenders are mostly safe because both sides get the same inflation, but the ascender share of curses pieces differs, so compare dd to tty before trusting a move.

Rule used for the flags below: a move above 10% in dd versus old is flagged ">10%". A "SIGN" flag means a depth-matched ratio crossed 1. Where dd and tty disagree by more than the interval width, treat the dd move as partly an artefact and say less in the chapter.

Other facts that change numbers:
- Legacy-80x24 pieces (121, mostly late-game ascender pieces) are excluded because their turn counter is unreliable. This lowers games (794 to 708) and the well-covered ascender games (32 to 20), so every "X of 32 ascender games" denominator changes.
- The old pipeline counted one record per top line; the new one counts one record per message (a top line is split on two or more spaces). Two cross-message regexes had to be rewritten: life_saving_used (old pattern spanned "But wait... Your medallion", now matches the second message) and nurse_round (now matches "(I hope you don't mind.)"). Without that fix life_saving_used had 0 events.
- Old detectors that used the nonexistent field `killed_medusa` for the cohort are replaced by the rawN rule (defeated_medusa), as in tools/rawn.py.
- Size effect is real and independent of curses: tty-only conversion tries are 68 (ascender) and 88 (near) against 30 and 47 before, because the old 80x24 replay lost messages on large terminals.

## Table of headline numbers

Columns: key, chapters that use it, old, new (dd), relative change, tty-only, raw (no dedupe), n old > n new (games or events, where the script stores one), flags. Rows: 527; flagged: 293.
Ratios are ascender/near depth-matched Mantel-Haenszel; interval ends are separate rows (matched_ci = low, matched_ci_hi = high).

| key | ch | old | new (dd) | change | tty | raw | n old > new | flag |
|---|---|---|---|---|---|---|---|---|
| firsts / asc / hw_made / fromstart | 00,08,10,14 | 6765 | 6257 | -8% | 4458 | 6257 | 27 > 45 |  |
| firsts / asc / hw_made / all | 00,08,10,14 | 40906 | 29771 | -27% | 33421 | 29771 | 73 > 96 | >10% |
| firsts / asc / marker / fromstart | 00,08,10,14 | 9906 | 12233 | +23% | 9654 | 12233 | 15 > 23 | >10% |
| firsts / asc / marker / all | 00,08,10,14 | 48814 | 44910 | -8% | 44532 | 44710 | 82 > 92 |  |
| firsts / asc / polypile / fromstart | 00,08,10,14 | 16129 | 16458 | +2% | 15529 | 14929 | 13 > 22 |  |
| firsts / asc / polypile / all | 00,08,10,14 | 53986 | 47234 | -13% | 49968 | 47762 | 76 > 82 | >10% |
| firsts / asc / polyhard / fromstart | 00,08,10,14 | 22356 | 20228 | -10% | 17316 | 20228 | 9 > 10 |  |
| firsts / asc / polyhard / all | 00,08,10,14 | 54898 | 53373 | -3% | 54898 | 53373 | 40 > 43 |  |
| firstscov / asc / hw_made | 00,08,10,14 | 20 | 18 | -10% | 10 | 18 | 32 > 20 |  |
| firstscov / asc / marker | 00,08,10,14 | 14 | 18 | +29% | 10 | 18 | 32 > 20 | >10% |
| firstscov / asc / polypile | 00,08,10,14 | 16 | 17 | +6% | 9 | 17 | 32 > 20 |  |
| firstscov / asc / polyhard | 00,08,10,14 | 12 | 11 | -8% | 7 | 11 | 32 > 20 |  |
| firsts / near / hw_made / fromstart | 00,08,10,14 | 4590 | 4896 | +7% | 4272 | 4896 | 48 > 62 |  |
| firsts / near / hw_made / all | 00,08,10,14 | 9791 | 9893 | +1% | 8075 | 9893 | 73 > 96 |  |
| firsts / near / marker / fromstart | 00,08,10,14 | 8055 | 7138 | -11% | 7138 | 7138 | 20 > 22 | >10% |
| firsts / near / marker / all | 00,08,10,14 | 35707 | 32995 | -8% | 33947 | 34899 | 47 > 53 |  |
| firsts / near / polypile / fromstart | 00,08,10,14 | 10627 | 4730 | -55% | 4664 | 4730 | 17 > 17 | >10% |
| firsts / near / polypile / all | 00,08,10,14 | 40086 | 36266 | -10% | 36266 | 36266 | 54 > 53 |  |
| firsts / near / polyhard / fromstart | 00,08,10,14 | 37514 | 18355 | -51% | 14384 | 18355 | 8 > 8 | >10% |
| firsts / near / polyhard / all | 00,08,10,14 | 41534 | 39412 | -5% | 41366 | 39412 | 31 > 30 |  |
| firstscov / near / hw_made | 00,08,10,14 | 25 | 31 | +24% | 28 | 31 | 63 > 45 | >10% |
| firstscov / near / marker | 00,08,10,14 | 16 | 16 | +0% | 15 | 16 | 63 > 45 |  |
| firstscov / near / polypile | 00,08,10,14 | 12 | 11 | -8% | 10 | 12 | 63 > 45 |  |
| firstscov / near / polyhard | 00,08,10,14 | 7 | 7 | +0% | 6 | 7 | 63 > 45 |  |
| pace / asc / 2000 / xl | 02 | 4 | 4 | +0% | 4 | 4 | 90 > 114 |  |
| pace / asc / 2000 / mhp | 02 | 34 | 35 | +3% | 36 | 35 | 90 > 114 |  |
| pace / asc / 2000 / ac | 02 | 4 | 3 | -25% | 3.5 | 3 | 90 > 114 | >10% |
| pace / near / 2000 / xl | 02 | 5 | 5 | +0% | 5 | 5 | 162 > 177 |  |
| pace / near / 2000 / mhp | 02 | 44 | 44 | +0% | 44 | 44 | 162 > 177 |  |
| pace / near / 2000 / ac | 02 | 3 | 3 | +0% | 3 | 3 | 162 > 177 |  |
| pace / asc / 5000 / xl | 02 | 7 | 7 | +0% | 7 | 7 | 58 > 81 |  |
| pace / asc / 5000 / mhp | 02 | 51.5 | 53 | +3% | 54.5 | 53 | 58 > 81 |  |
| pace / asc / 5000 / ac | 02 | -0.5 | -2 | -300% | 0 | -2 | 58 > 81 | >10% |
| pace / near / 5000 / xl | 02 | 7 | 7 | +0% | 7 | 7 | 100 > 114 |  |
| pace / near / 5000 / mhp | 02 | 68 | 66.5 | -2% | 67.5 | 66.5 | 100 > 114 |  |
| pace / near / 5000 / ac | 02 | -2 | -2 | +0% | -2 | -2 | 100 > 114 |  |
| pace / asc / 10000 / xl | 02 | 8.5 | 9 | +6% | 9 | 9 | 30 > 41 |  |
| pace / asc / 10000 / mhp | 02 | 73 | 73 | +0% | 75 | 73 | 30 > 41 |  |
| pace / asc / 10000 / ac | 02 | -6 | -6 | +0% | -6 | -6 | 30 > 41 |  |
| pace / near / 10000 / xl | 02 | 9.5 | 9 | -5% | 10 | 9 | 44 > 45 |  |
| pace / near / 10000 / mhp | 02 | 88.5 | 85 | -4% | 92 | 85 | 44 > 45 |  |
| pace / near / 10000 / ac | 02 | -5 | -5 | +0% | -5 | -5 | 44 > 45 |  |
| pace / asc / 15000 / xl | 02 | 10 | 10 | +0% | 10 | 10 | 17 > 23 |  |
| pace / asc / 15000 / mhp | 02 | 94 | 88 | -6% | 90 | 88 | 17 > 23 |  |
| pace / asc / 15000 / ac | 02 | -7 | -7 | +0% | -7 | -7 | 17 > 23 |  |
| pace / near / 15000 / xl | 02 | 11 | 11 | +0% | 11 | 11 | 22 > 22 |  |
| pace / near / 15000 / mhp | 02 | 90.5 | 90.5 | +0% | 90 | 90.5 | 22 > 22 |  |
| pace / near / 15000 / ac | 02 | -8 | -8 | +0% | -8 | -8 | 22 > 22 |  |
| first_from_start / shop_bought / asc | 00,02,06,07,16 | 1567 | 1167 | -26% | 1118 | 1167 | 71 > 75 | >10% |
| first_from_start / shop_bought / near | 00,02,06,07,16 | 1544 | 1399 | -9% | 1396 | 1399 | 126 > 143 |  |
| first_from_start / shop_sold / asc | 00,02,06,07,16 | 1892 | 1860 | -2% | 1595 | 1860 | 71 > 72 |  |
| first_from_start / shop_sold / near | 00,02,06,07,16 | 1161 | 1199 | +3% | 1114 | 1199 | 129 > 141 |  |
| first_from_start / elbereth / asc | 00,02,06,07,16 | 1190 | 1092 | -8% | 1090 | 1092 | 52 > 56 |  |
| first_from_start / elbereth / near | 00,02,06,07,16 | 1345 | 1345 | +0% | 1345 | 1345 | 69 > 83 |  |
| first_from_start / prayer / asc | 00,02,06,07,16 | 1985 | 2132 | +7% | 1867 | 2132 | 51 > 57 |  |
| first_from_start / prayer / near | 00,02,06,07,16 | 2095 | 2115 | +1% | 2115 | 2115 | 111 > 124 |  |
| first_from_start / priest_protection / asc | 00,02,06,07,16 | 13245 | 11904 | -10% | 11904 | 11904 | 12 > 23 | >10% |
| first_from_start / priest_protection / near | 00,02,06,07,16 | 4703 | 4785 | +2% | 5069 | 4785 | 17 > 40 |  |
| first_from_start / altar_converted / asc | 00,02,06,07,16 | 4166 | 4844 | +16% | 4166 | 4844 | 15 > 31 | >10% |
| first_from_start / altar_converted / near | 00,02,06,07,16 | 7003 | 5030 | -28% | 5925 | 5030 | 27 > 45 | >10% |
| first_from_start / wish_prompt / asc | 00,02,06,07,16 | 6326 | 6419 | +1% | 6326 | 6419 | 28 > 30 |  |
| first_from_start / wish_prompt / near | 00,02,06,07,16 | 3969 | 3969 | +0% | 3934 | 3969 | 46 > 50 |  |
| first_from_start / genocide_prompt / asc | 00,02,06,07,16 | 18747 | 18747 | +0% | 18579 | 18747 | 15 > 15 |  |
| first_from_start / genocide_prompt / near | 00,02,06,07,16 | 10260 | 8304 | -19% | 10260 | 8304 | 24 > 25 | >10% |
| first_from_start / write_prompt / asc | 00,02,06,07,16 | 9651 | 9651 | +0% | 8090 | 9651 | 17 > 17 |  |
| first_from_start / write_prompt / near | 00,02,06,07,16 | 7090 | 7090 | +0% | 7090 | 7090 | 23 > 25 |  |
| first_from_start / holy_water_made / asc | 00,02,06,07,16 | 6765 | 6354 | -6% | 5160 | 6354 | 20 > 29 |  |
| first_from_start / holy_water_made / near | 00,02,06,07,16 | 4800 | 4800 | +0% | 4272 | 4800 | 41 > 56 |  |
| matched / write_prompt | 10,16 | 3.17 | 3.75 | +18% | 3.71 | 3.75 | 1158/352 > 1474/371 | >10% |
| matched_ci / write_prompt | 10,16 | 1.64 | 2.33 | +42% | 2.13 | 2.36 | 1158/352 > 1474/371 | >10% |
| matched_ci_hi / write_prompt | 10,16 | 6.18 | 6.74 | +9% | 6.53 | 6.4 | 1158/352 > 1474/371 |  |
| matched / marker_dry | 10 | 3.79 | 4.38 | +15% | 3.91 | 4.68 | 43/12 > 57/13 | >10% |
| matched_ci / marker_dry | 10 | 1.69 | 2.71 | +60% | 2.01 | 2.98 | 43/12 > 57/13 | >10% |
| matched_ci_hi / marker_dry | 10 | 9.32 | 8.55 | -8% | 8.23 | 9.31 | 43/12 > 57/13 |  |
| matched / genocide_prompt | 16 | 3.15 | 2.89 | -8% | 3.85 | 2.42 | 339/108 > 417/135 |  |
| matched_ci / genocide_prompt | 16 | 1.18 | 1.55 | +31% | 1.76 | 1.35 | 339/108 > 417/135 | >10% |
| matched_ci_hi / genocide_prompt | 16 | 5.95 | 5.09 | -14% | 6.66 | 4.43 | 339/108 > 417/135 | >10% |
| matched / wish_prompt | 16 | 1.05 | 1.4 | +33% | 1.25 | 1.51 | 469/374 > 768/448 | >10% |
| matched_ci / wish_prompt | 16 | 0.472 | 0.683 | +45% | 0.672 | 0.722 | 469/374 > 768/448 | >10% |
| matched_ci_hi / wish_prompt | 16 | 2.63 | 3.05 | +16% | 3.29 | 3.15 | 469/374 > 768/448 | >10% |
| matched / holy_water_made | 08 | 1.9 | 1.8 | -5% | 2.32 | 1.45 | 90/58 > 143/87 |  |
| matched_ci / holy_water_made | 08 | 0.693 | 0.823 | +19% | 0.822 | 0.653 | 90/58 > 143/87 | >10% |
| matched_ci_hi / holy_water_made | 08 | 4.03 | 3.48 | -14% | 4.67 | 2.84 | 90/58 > 143/87 | >10% |
| matched / dip_uncurse | 08 | 1.5 | 1.38 | -8% | 1.78 | 1.22 | 151/93 > 182/117 |  |
| matched_ci / dip_uncurse | 08 | 0.906 | 0.872 | -4% | 1.17 | 0.749 | 151/93 > 182/117 |  |
| matched_ci_hi / dip_uncurse | 08 | 2.34 | 2.18 | -7% | 2.63 | 1.98 | 151/93 > 182/117 |  |
| matched / prayer | 02,19 | 0.666 | 0.666 | +0% | 0.828 | 0.625 | 248/443 > 304/496 |  |
| matched_ci / prayer | 02,19 | 0.315 | 0.384 | +22% | 0.426 | 0.393 | 248/443 > 304/496 | >10% |
| matched_ci_hi / prayer | 02,19 | 1.24 | 1.17 | -6% | 1.33 | 1.06 | 248/443 > 304/496 |  |
| matched / elbereth | 02,14 | 0.438 | 0.623 | +42% | 0.523 | 0.553 | 307/799 > 569/968 | >10% |
| matched_ci / elbereth | 02,14 | 0.189 | 0.251 | +33% | 0.202 | 0.191 | 307/799 > 569/968 | >10% |
| matched_ci_hi / elbereth | 02,14 | 1.22 | 1.4 | +14% | 1.52 | 1.22 | 307/799 > 569/968 | >10% |
| matched / life_saving_used | 19 | 0.126 | 0.168 | +33% | 0.234 | 0.168 | 6/30 > 10/35 | >10% |
| matched_ci / life_saving_used | 19 | 0.02 | 0.048 | +140% | 0.076 | 0.048 | 6/30 > 10/35 | >10% |
| matched_ci_hi / life_saving_used | 19 | 0.384 | 0.442 | +15% | 0.564 | 0.441 | 6/30 > 10/35 | >10% |
| matched / magic_mapping | 19 | 0.973 | 1.17 | +20% | 1.13 | 1.31 | 241/156 > 332/172 | >10% SIGN |
| matched_ci / magic_mapping | 19 | 0.473 | 0.665 | +41% | 0.57 | 0.716 | 241/156 > 332/172 | >10% |
| matched_ci_hi / magic_mapping | 19 | 2.23 | 2.23 | -0% | 2.76 | 2.47 | 241/156 > 332/172 |  |
| matched / cure_stun | 12 | 1.67 | 1.69 | +1% | 1.79 | 1.63 | 1133/622 > 1547/785 |  |
| matched_ci / cure_stun | 12 | 1.16 | 1.26 | +9% | 1.39 | 1.18 | 1133/622 > 1547/785 |  |
| matched_ci_hi / cure_stun | 12 | 2.44 | 2.24 | -8% | 2.28 | 2.21 | 1133/622 > 1547/785 |  |
| matched / cure_confusion | 12 | 1.55 | 1.65 | +7% | 1.76 | 1.62 | 1128/676 > 1624/853 |  |
| matched_ci / cure_confusion | 12 | 1.04 | 1.29 | +24% | 1.42 | 1.22 | 1128/676 > 1624/853 | >10% |
| matched_ci_hi / cure_confusion | 12 | 2.25 | 2.06 | -9% | 2.25 | 2.19 | 1128/676 > 1624/853 |  |
| matched / priest_protection | 07 | 0.921 | 1.32 | +44% | 1.35 | 1.1 | 35/42 > 104/88 | >10% SIGN |
| matched_ci / priest_protection | 07 | 0.321 | 0.848 | +164% | 0.836 | 0.603 | 35/42 > 104/88 | >10% |
| matched_ci_hi / priest_protection | 07 | 2.08 | 1.85 | -11% | 2.27 | 1.69 | 35/42 > 104/88 | >10% |
| matched / shop_bought | 03,07 | 0.719 | 0.809 | +13% | 0.914 | 0.7 | 454/740 > 707/944 | >10% |
| matched_ci / shop_bought | 03,07 | 0.419 | 0.541 | +29% | 0.539 | 0.45 | 454/740 > 707/944 | >10% |
| matched_ci_hi / shop_bought | 03,07 | 1.21 | 1.27 | +5% | 1.52 | 1.1 | 454/740 > 707/944 |  |
| matched / shop_sold | 03,07 | 0.706 | 0.712 | +1% | 0.925 | 0.654 | 519/837 > 684/1020 |  |
| matched_ci / shop_sold | 03,07 | 0.311 | 0.376 | +21% | 0.401 | 0.366 | 519/837 > 684/1020 | >10% |
| matched_ci_hi / shop_sold | 03,07 | 1.54 | 1.34 | -13% | 1.78 | 1.18 | 519/837 > 684/1020 | >10% |
| matched / ench_armor_read | 11 | 1.34 | 1.59 | +19% | 1.46 | 1.66 | 77/65 > 293/190 | >10% |
| matched_ci / ench_armor_read | 11 | 0.553 | 1.19 | +115% | 0.985 | 1.16 | 77/65 > 293/190 | >10% |
| matched_ci_hi / ench_armor_read | 11 | 3.6 | 2.16 | -40% | 2.03 | 2.31 | 77/65 > 293/190 | >10% |
| matched / troll_revive | 14 | 1.34 | 1.2 | -10% | 1.38 | 1.09 | 255/174 > 389/288 | >10% |
| matched_ci / troll_revive | 14 | 0.767 | 0.815 | +6% | 0.777 | 0.753 | 255/174 > 389/288 |  |
| matched_ci_hi / troll_revive | 14 | 2.31 | 1.86 | -19% | 2.18 | 1.61 | 255/174 > 389/288 | >10% |
| matched / wand_wrest | 18 | 1.74 | 1.66 | -4% | 2.15 | 1.79 | 30/17 > 41/23 |  |
| matched_ci / wand_wrest | 18 | 0.635 | 0.822 | +29% | 1.01 | 0.906 | 30/17 > 41/23 | >10% |
| matched_ci_hi / wand_wrest | 18 | 5.22 | 4.53 | -13% | 4.73 | 4.8 | 30/17 > 41/23 | >10% |
| matched / unicorn_gift | 14 | 2.05 | 1.45 | -29% | 1.77 | 1.52 | 21/12 > 57/39 | >10% |
| matched_ci / unicorn_gift | 14 | 0.54 | 0.873 | +62% | 0.722 | 0.84 | 21/12 > 57/39 | >10% |
| matched_ci_hi / unicorn_gift | 14 | 9.06 | 2.9 | -68% | 3.16 | 2.87 | 21/12 > 57/39 | >10% |
| matched / altar_converted | 06 | 0.679 | 0.843 | +24% | 1.06 | 0.832 | 21/40 > 52/69 | >10% |
| matched_ci / altar_converted | 06 | 0.311 | 0.59 | +90% | 0.689 | 0.572 | 21/40 > 52/69 | >10% |
| matched_ci_hi / altar_converted | 06 | 1.44 | 1.15 | -20% | 1.59 | 1.17 | 21/40 > 52/69 | >10% |
| matched / scroll_earth | 09 | 0.616 | 0.912 | +48% | 0.695 | 0.983 | 29/42 > 43/43 | >10% |
| matched_ci / scroll_earth | 09 | 0.193 | 0.383 | +98% | 0.213 | 0.407 | 29/42 > 43/43 | >10% |
| matched_ci_hi / scroll_earth | 09 | 1.3 | 1.69 | +30% | 1.38 | 1.87 | 29/42 > 43/43 | >10% |
| matched / stoning_start | 19 | n/a | 0.401 |  | n/a | 0.352 |  > 10/23 |  |
| matched_ci / stoning_start | 19 | n/a | 0.069 |  | n/a | 0.063 |  > 10/23 |  |
| matched_ci_hi / stoning_start | 19 | n/a | 0.899 |  | n/a | 0.833 |  > 10/23 |  |
| matched / intrinsic_sleep_res | 12 | 1.21 | 1.16 | -4% | 1.61 | 0.943 | 19/15 > 49/44 |  |
| matched_ci / intrinsic_sleep_res | 12 | 0.454 | 0.768 | +69% | 0.928 | 0.565 | 19/15 > 49/44 | >10% |
| matched_ci_hi / intrinsic_sleep_res | 12 | 2.94 | 1.85 | -37% | 3.08 | 1.6 | 19/15 > 49/44 | >10% |
| matched / pet_death | 02 | 0.672 | 1.13 | +69% | 1.15 | 1.07 | 23/26 > 55/35 | >10% SIGN |
| matched_ci / pet_death | 02 | 0.283 | 0.508 | +80% | 0.48 | 0.511 | 23/26 > 55/35 | >10% |
| matched_ci_hi / pet_death | 02 | 1.75 | 2.59 | +48% | 2.66 | 2.13 | 23/26 > 55/35 | >10% |
| matched / gray_stone_pickup | 02 | 0.784 | 1.14 | +45% | 1.22 | 1.08 | 83/120 > 200/185 | >10% SIGN |
| matched_ci / gray_stone_pickup | 02 | 0.335 | 0.738 | +120% | 0.751 | 0.525 | 83/120 > 200/185 | >10% |
| matched_ci_hi / gray_stone_pickup | 02 | 1.42 | 1.53 | +8% | 1.79 | 1.7 | 83/120 > 200/185 |  |
| matched / bag_of_tricks_bite | 14 | 0.757 | 1.12 | +48% | 0.847 | 1.04 | 16/24 > 33/30 | >10% SIGN |
| matched_ci / bag_of_tricks_bite | 14 | 0.363 | 0.68 | +87% | 0.347 | 0.436 | 16/24 > 33/30 | >10% |
| matched_ci_hi / bag_of_tricks_bite | 14 | 1.69 | 1.75 | +3% | 1.55 | 1.83 | 16/24 > 33/30 |  |
| matched / medusa_level | 17 | 0.53 | 0.697 | +32% | 0.603 | 0.687 | 25/53 > 43/58 | >10% |
| matched_ci / medusa_level | 17 | 0.261 | 0.496 | +90% | 0.403 | 0.487 | 25/53 > 43/58 | >10% |
| matched_ci_hi / medusa_level | 17 | 0.845 | 1.03 | +22% | 0.936 | 1.02 | 25/53 > 43/58 | >10% |
| report / altar_conversion / asc / converted | 00,06 | 22 | 53 | +141% | 37 | 69 |  >  | >10% |
| report / altar_conversion / asc / failed | 00,06 | 28 | 39 | +39% | 31 | 40 |  >  | >10% |
| report / altar_conversion / asc / games | 00,06 | 17 | 40 | +135% | 27 | 40 |  >  | >10% |
| report / altar_conversion / asc / median_xl | 00,06 | 7 | 8 | +14% | 8 | 8 |  >  | >10% |
| report / altar_conversion / asc / median_turn | 00,06 | 5960 | 8652 | +45% | 8029 | 8029 |  >  | >10% |
| report / altar_conversion / asc / median_dlvl | 00,06 | 5 | 6 | +20% | 6 | 4 |  >  | >10% |
| report / vault / asc / games | 05 | 5 | 8 | +60% | 5 | 8 |  >  | >10% |
| report / vault / asc / visits | 05 | 7 | 12 | +71% | 7 | 12 |  >  | >10% |
| report / vault / asc / caught | 05 | 2 | 2 | +0% | 2 | 2 |  >  |  |
| report / medusa / asc / games | 17 | 25 | 43 | +72% | 25 | 43 |  >  | >10% |
| report / medusa / asc / levitating or flying | 17 | 20 | 32 | +60% | 20 | 33 |  >  | >10% |
| report / medusa / asc / dug down | 17 | 1 | 1 | +0% | n/a | 1 |  >  |  |
| report / medusa / asc / no sign (water walking, other) | 17 | 4 | 10 | +150% | 5 | 9 |  >  | >10% |
| report / troll / asc / revived_events | 14 | 286 | 420 | +47% | 300 | 529 |  >  | >10% |
| report / troll / asc / eaten_events | 14 | 103 | 173 | +68% | 96 | 228 |  >  | >10% |
| report / troll / asc / games_revive | 14 | 62 | 83 | +34% | 52 | 83 |  >  | >10% |
| report / troll / asc / games_eat | 14 | 45 | 61 | +36% | 39 | 61 |  >  | >10% |
| story / vault_games / asc | 05 | 18 | 32 | +78% | 12 | 37 |  >  | >10% |
| story / prayer_lt_third / asc | 02,09 | 0.129 | 0.123 | -5% | 0.142 | 0.109 | 364 > 317 |  |
| story / write_n / asc | 10 | 1092 | 1363 | +25% | 964 | 1825 |  >  | >10% |
| story / wish_n / asc | 16 | 441 | 704 | +60% | 375 | 826 |  >  | >10% |
| story / genocide_n / asc | 16 | 369 | 417 | +13% | 320 | 488 |  >  | >10% |
| story / shop_sold / asc | 03 | 1122 | 1387 | +24% | 1046 | 1553 |  >  | >10% |
| story / shop_bought / asc | 03 | 840 | 1409 | +68% | 865 | 1682 |  >  | >10% |
| story / write_type / asc / enchant armor | 10 | 0.305 | 0.302 | -1% | 0.282 | 0.339 | 1092 > 1363 |  |
| story / write_type / asc / charging | 10 | 0.168 | 0.149 | -12% | 0.159 | 0.147 | 1092 > 1363 | >10% |
| story / write_type / asc / genocide | 10 | 0.0952 | 0.0873 | -8% | 0.102 | 0.0816 | 1092 > 1363 |  |
| story / write_type / asc / identify | 10 | 0.0778 | 0.101 | +29% | 0.0861 | 0.0827 | 1092 > 1363 | >10% |
| story / write_type / asc / gold detection | 10 | 0.0714 | 0.069 | -3% | 0.0716 | 0.0893 | 1092 > 1363 |  |
| story / write_type / asc / magic mapping | 10 | 0.0375 | 0.0418 | +11% | 0.0425 | 0.0597 | 1092 > 1363 | >10% |
| report / altar_conversion / near / converted | 00,06 | 43 | 71 | +65% | 56 | 97 |  >  | >10% |
| report / altar_conversion / near / failed | 00,06 | 22 | 36 | +64% | 33 | 42 |  >  | >10% |
| report / altar_conversion / near / games | 00,06 | 32 | 52 | +62% | 45 | 52 |  >  | >10% |
| report / altar_conversion / near / median_xl | 00,06 | 9 | 9 | +0% | 9 | 8 |  >  |  |
| report / altar_conversion / near / median_turn | 00,06 | 9973 | 7003 | -30% | 7788 | 7060 |  >  | >10% |
| report / altar_conversion / near / median_dlvl | 00,06 | 7 | 7 | +0% | 7 | 6 |  >  |  |
| report / vault / near / games | 05 | 18 | 21 | +17% | 19 | 21 |  >  | >10% |
| report / vault / near / visits | 05 | 18 | 21 | +17% | 19 | 21 |  >  | >10% |
| report / vault / near / caught | 05 | 3 | 4 | +33% | 3 | 4 |  >  | >10% |
| report / medusa / near / games | 17 | 52 | 56 | +8% | 45 | 56 |  >  |  |
| report / medusa / near / levitating or flying | 17 | 31 | 33 | +6% | 27 | 33 |  >  |  |
| report / medusa / near / dug down | 17 | 7 | 8 | +14% | 6 | 8 |  >  | >10% |
| report / medusa / near / no sign (water walking, other) | 17 | 14 | 15 | +7% | 12 | 15 |  >  |  |
| report / troll / near / revived_events | 14 | 198 | 301 | +52% | 234 | 439 |  >  | >10% |
| report / troll / near / eaten_events | 14 | 97 | 135 | +39% | 85 | 231 |  >  | >10% |
| report / troll / near / games_revive | 14 | 66 | 82 | +24% | 66 | 82 |  >  | >10% |
| report / troll / near / games_eat | 14 | 63 | 74 | +17% | 56 | 74 |  >  | >10% |
| story / vault_games / near | 05 | 27 | 33 | +22% | 27 | 40 |  >  | >10% |
| story / prayer_lt_third / near | 02,09 | 0.277 | 0.24 | -14% | 0.24 | 0.212 | 606 > 513 | >10% |
| story / write_n / near | 10 | 329 | 344 | +5% | 312 | 457 |  >  |  |
| story / wish_n / near | 16 | 347 | 411 | +18% | 345 | 442 |  >  | >10% |
| story / genocide_n / near | 16 | 135 | 135 | +0% | 106 | 179 |  >  |  |
| story / shop_sold / near | 03 | 2450 | 2591 | +6% | 2087 | 3551 |  >  |  |
| story / shop_bought / near | 03 | 1395 | 1830 | +31% | 1409 | 3483 |  >  | >10% |
| story / write_type / near / enchant armor | 10 | 0.331 | 0.317 | -4% | 0.295 | 0.435 | 329 > 344 |  |
| story / write_type / near / charging | 10 | 0.0881 | 0.0872 | -1% | 0.0929 | 0.0788 | 329 > 344 |  |
| story / write_type / near / genocide | 10 | 0.0638 | 0.0698 | +9% | 0.0705 | 0.07 | 329 > 344 |  |
| story / write_type / near / identify | 10 | 0.137 | 0.148 | +8% | 0.144 | 0.12 | 329 > 344 |  |
| story / write_type / near / gold detection | 10 | 0.0122 | 0.0116 | -4% | 0.0128 | 0.00875 | 329 > 344 |  |
| story / write_type / near / magic mapping | 10 | 0.0182 | 0.0203 | +12% | 0.0192 | 0.0263 | 329 > 344 | >10% |
| altar / overall / asc / games | 06 | 323 | 277 | -14% | 196 | 277 |  >  | >10% |
| altar / overall / asc / games_with_offer | 06 | 103 | 117 | +14% | 88 | 117 |  >  | >10% |
| altar / overall / asc / offers | 06 | 1595 | 1758 | +10% | 1543 | 1955 |  >  | >10% |
| altar / overall / asc / per_game_median | 06 | 4 | 5 | +25% | 5 | 6 |  >  | >10% |
| altar / first / asc / km_median_turn | 00,06 | 7243 | 5980 | -17% | 4272 | 5980 |  >  | >10% |
| altar / first / asc / start_covered_games | 00,06 | 142 | 149 | +5% | 104 | 149 |  >  |  |
| altar / first / asc / observed | 00,06 | 61 | 73 | +20% | 50 | 73 |  >  | >10% |
| altar / first / asc / xl_median | 00,06 | 5 | 6 | +20% | 4.5 | 6 |  >  | >10% |
| altar / first / asc / dlvl_median_obs | 00,06 | 4 | 4 | +0% | 4 | 4 |  >  |  |
| altar / streaks / asc / streaks | 06 | 464 | 527 | +14% | 435 | 530 |  >  | >10% |
| altar / streaks / asc / len_median | 06 | 2 | 2 | +0% | 2 | 2 |  >  |  |
| altar / streaks / asc / share_ge4 | 06 | 0.252 | 0.233 | -8% | 0.253 | 0.26 |  >  |  |
| altar / streaks / asc / share_ge10 | 06 | 0.078 | 0.074 | -5% | 0.083 | 0.081 |  >  |  |
| altar / streaks / asc / kill_within_5 | 06 | 0.505 | 0.522 | +3% | 0.546 | 0.56 |  >  |  |
| altar / gifts / asc / dumplog_games | 00,06 | 312 | 266 | -15% | 188 | 266 |  >  | >10% |
| altar / gifts / asc / games_with_gift | 00,06 | 277 | 234 | -16% | 173 | 234 |  >  | >10% |
| altar / gifts / asc / share | 00,06 | 0.888 | 0.88 | -1% | 0.92 | 0.88 |  >  |  |
| altar / gifts / asc / gifts_per_game_mean | 00,06 | 2.2 | 2.21 | +0% | 2.49 | 2.21 |  >  |  |
| altar / gifts / asc / first_gift_turn_median | 00,06 | 12815 | 13118 | +2% | 13162 | 13118 |  >  |  |
| altar2 / B_games_offering / asc | 06 | 103 | 117 | +14% | 88 | 117 |  >  | >10% |
| altar2 / B_games_ge4 / asc | 06 | 49 | 63 | +29% | 48 | 67 |  >  | >10% |
| altar2 / B_games_ge10 / asc | 06 | 31 | 37 | +19% | 31 | 42 |  >  | >10% |
| altar2 / B_altars_ge4 / asc | 06 | 60 | 76 | +27% | 57 | 87 |  >  | >10% |
| altar2 / B_cls / asc / Main altar | 06 | 40 | 50 | +25% | 37 | 55 |  >  | >10% |
| altar2 / B_cls / asc / Minetown temple | 06 | 11 | 16 | +45% | 11 | 17 |  >  | >10% |
| altar2 / B_cls / asc / Main temple | 06 | 4 | 5 | +25% | 4 | 8 |  >  | >10% |
| altar2 / B_cls / asc / unresolved | 06 | 5 | 5 | +0% | 5 | 7 |  >  |  |
| altar2 / B_den / asc / Main | 06 | 35 | 46 | +31% | 36 | 48 | 93 > 115 | >10% |
| altar2 / B_den / asc / Mines | 06 | 11 | 16 | +45% | 11 | 17 | 71 > 93 | >10% |
| altar2 / C / asc / attempts | 06 | 30 | 91 | +203% | 68 | 110 |  >  | >10% |
| altar2 / C / asc / games | 06 | 18 | 49 | +172% | 35 | 49 |  >  | >10% |
| altar2 / C / asc / success | 06 | 15 | 53 | +253% | 37 | 68 |  >  | >10% |
| altar2 / C / asc / failure | 06 | 13 | 38 | +192% | 31 | 39 |  >  | >10% |
| altar2 / C / asc / games_with_success | 06 | 10 | 39 | +290% | 27 | 40 |  >  | >10% |
| altar2 / C / asc / median_xl | 06 | 8 | 8 | +0% | 8 | 8 |  >  |  |
| altar2 / C / asc / median_turn | 06 | 8008 | 7988 | -0% | 6454 | 8291 |  >  |  |
| altar2 / C / asc / median_dlvl | 06 | 5.5 | 5 | -9% | 5 | 5 |  >  |  |
| altar2 / C_obs / asc | 06 | 0.536 | 0.582 | +9% | 0.544 | 0.636 | 28 > 91 |  |
| altar2 / C_exp / asc | 06 | 0.572 | 0.58 | +2% | 0.562 | 0.584 | 28 > 91 |  |
| altar2 / Cden / asc / games_all_pieces | 06 | 322 | 276 | -14% | 195 | 276 |  >  | >10% |
| altar2 / Cden / asc / games_cross_aligned_altar_seen | 06 | 162 | 196 | +21% | 134 | 197 |  >  | >10% |
| altar2 / Cden / asc / games_attempt | 06 | 18 | 49 | +172% | 35 | 49 |  >  | >10% |
| altar2 / Cden / asc / games_success | 06 | 10 | 39 | +290% | 27 | 40 |  >  | >10% |
| altar2 / Cden / asc / share_attempt | 06 | 0.111 | 0.25 | +125% | 0.261 | 0.249 |  >  | >10% |
| altar2 / Cden / asc / share_success | 06 | 0.0617 | 0.199 | +222% | 0.201 | 0.203 |  >  | >10% |
| altar / overall / near / games | 06 | 449 | 431 | -4% | 357 | 431 |  >  |  |
| altar / overall / near / games_with_offer | 06 | 153 | 154 | +1% | 128 | 154 |  >  |  |
| altar / overall / near / offers | 06 | 2213 | 2303 | +4% | 2109 | 2826 |  >  |  |
| altar / overall / near / per_game_median | 06 | 5 | 5 | +0% | 5 | 6.5 |  >  |  |
| altar / first / near / km_median_turn | 00,06 | 6045 | 5870 | -3% | 4586 | 5870 |  >  |  |
| altar / first / near / start_covered_games | 00,06 | 207 | 213 | +3% | 180 | 213 |  >  |  |
| altar / first / near / observed | 00,06 | 98 | 100 | +2% | 88 | 100 |  >  |  |
| altar / first / near / xl_median | 00,06 | 6 | 6 | +0% | 6 | 6 |  >  |  |
| altar / first / near / dlvl_median_obs | 00,06 | 5 | 5 | +0% | 5 | 5 |  >  |  |
| altar / streaks / near / streaks | 06 | 660 | 683 | +3% | 601 | 706 |  >  |  |
| altar / streaks / near / len_median | 06 | 2 | 2 | +0% | 2 | 2 |  >  |  |
| altar / streaks / near / share_ge4 | 06 | 0.28 | 0.287 | +2% | 0.303 | 0.326 |  >  |  |
| altar / streaks / near / share_ge10 | 06 | 0.068 | 0.066 | -3% | 0.072 | 0.086 |  >  |  |
| altar / streaks / near / kill_within_5 | 06 | 0.593 | 0.601 | +1% | 0.612 | 0.634 |  >  |  |
| altar / gifts / near / dumplog_games | 00,06 | 250 | 238 | -5% | 197 | 238 |  >  |  |
| altar / gifts / near / games_with_gift | 00,06 | 207 | 194 | -6% | 161 | 194 |  >  |  |
| altar / gifts / near / share | 00,06 | 0.828 | 0.815 | -2% | 0.817 | 0.815 |  >  |  |
| altar / gifts / near / gifts_per_game_mean | 00,06 | 1.88 | 1.84 | -2% | 1.84 | 1.84 |  >  |  |
| altar / gifts / near / first_gift_turn_median | 00,06 | 9379 | 9188 | -2% | 8920 | 9188 |  >  |  |
| altar2 / B_games_offering / near | 06 | 153 | 154 | +1% | 128 | 154 |  >  |  |
| altar2 / B_games_ge4 / near | 06 | 75 | 84 | +12% | 73 | 90 |  >  | >10% |
| altar2 / B_games_ge10 / near | 06 | 35 | 39 | +11% | 35 | 45 |  >  | >10% |
| altar2 / B_altars_ge4 / near | 06 | 101 | 112 | +11% | 98 | 140 |  >  | >10% |
| altar2 / B_cls / near / Main altar | 06 | 35 | 39 | +11% | 35 | 41 |  >  | >10% |
| altar2 / B_cls / near / Minetown temple | 06 | 18 | 20 | +11% | 18 | 24 |  >  | >10% |
| altar2 / B_cls / near / Main temple | 06 | 2 | 5 | +150% | 2 | 15 |  >  | >10% |
| altar2 / B_cls / near / unresolved | 06 | 41 | 44 | +7% | 39 | 55 |  >  |  |
| altar2 / B_den / near / Main | 06 | 25 | 31 | +24% | 26 | 32 | 67 > 75 | >10% |
| altar2 / B_den / near / Mines | 06 | 18 | 19 | +6% | 18 | 21 | 108 > 120 |  |
| altar2 / C / near / attempts | 06 | 47 | 102 | +117% | 88 | 126 |  >  | >10% |
| altar2 / C / near / games | 06 | 27 | 60 | +122% | 52 | 60 |  >  | >10% |
| altar2 / C / near / success | 06 | 29 | 67 | +131% | 56 | 85 |  >  | >10% |
| altar2 / C / near / failure | 06 | 15 | 34 | +127% | 32 | 37 |  >  | >10% |
| altar2 / C / near / games_with_success | 06 | 20 | 52 | +160% | 45 | 52 |  >  | >10% |
| altar2 / C / near / median_xl | 06 | 9 | 8 | -11% | 9 | 8 |  >  | >10% |
| altar2 / C / near / median_turn | 06 | 10212 | 6014 | -41% | 6298 | 6298 |  >  | >10% |
| altar2 / C / near / median_dlvl | 06 | 7 | 6 | -14% | 7 | 6 |  >  | >10% |
| altar2 / C_obs / near | 06 | 0.659 | 0.663 | +1% | 0.636 | 0.697 | 44 > 101 |  |
| altar2 / C_exp / near | 06 | 0.61 | 0.593 | -3% | 0.591 | 0.597 | 44 > 101 |  |
| altar2 / Cden / near / games_all_pieces | 06 | 449 | 431 | -4% | 357 | 431 |  >  |  |
| altar2 / Cden / near / games_cross_aligned_altar_seen | 06 | 138 | 183 | +33% | 140 | 183 |  >  | >10% |
| altar2 / Cden / near / games_attempt | 06 | 27 | 60 | +122% | 52 | 60 |  >  | >10% |
| altar2 / Cden / near / games_success | 06 | 20 | 52 | +160% | 45 | 52 |  >  | >10% |
| altar2 / Cden / near / share_attempt | 06 | 0.196 | 0.328 | +68% | 0.371 | 0.328 |  >  | >10% |
| altar2 / Cden / near / share_success | 06 | 0.145 | 0.284 | +96% | 0.321 | 0.284 |  >  | >10% |
| pipes / dilute_potions / asc | 14 | 57 | 77 | +35% | 43 | 79 | 214 > 231 | >10% |
| pipes / dilute_potions / near | 14 | 60 | 73 | +22% | 57 | 77 | 308 > 323 | >10% |
| pipes / dilute_potions / ratio | 14 | 1.66 | 1.56 | -6% | 1.69 | 1.64 |  >  |  |
| pipes / blank_scrolls / asc | 14 | 17 | 22 | +29% | 14 | 24 | 214 > 231 | >10% |
| pipes / blank_scrolls / near | 14 | 6 | 9 | +50% | 6 | 10 | 308 > 323 | >10% |
| pipes / blank_scrolls / ratio | 14 | 3.74 | 3.22 | -14% | 3.77 | 3.15 |  >  | >10% |
| pipes / holy_water_batches / asc | 14 | 15 | 14 | -7% | 12 | 18 | 214 > 231 |  |
| pipes / holy_water_batches / near | 14 | 11 | 6 | -45% | 5 | 11 | 308 > 323 | >10% |
| pipes / holy_water_batches / ratio | 14 | 2.78 | 3.45 | +24% | 5.16 | 1.91 |  >  | >10% |
| pipes / protection_buys / asc | 14 | 7 | 16 | +129% | 12 | 26 | 214 > 231 | >10% |
| pipes / protection_buys / near | 14 | 12 | 22 | +83% | 17 | 29 | 308 > 323 | >10% |
| pipes / protection_buys / ratio | 14 | 0.793 | 0.892 | +12% | 1.19 | 0.999 |  >  | >10% |
| pipes / altar_sacrifice / asc | 14 | 42 | 47 | +12% | 38 | 52 | 214 > 231 | >10% |
| pipes / altar_sacrifice / near | 14 | 55 | 49 | -11% | 44 | 63 | 308 > 323 | >10% |
| pipes / altar_sacrifice / ratio | 14 | 0.915 | 0.806 | -12% | 1.07 | 0.775 |  >  | >10% |
| pipes / wraith_xp / asc | 14 | 13 | 15 | +15% | 7 | 24 | 214 > 231 | >10% |
| pipes / wraith_xp / near | 14 | 8 | 11 | +38% | 8 | 13 | 308 > 323 | >10% |
| pipes / wraith_xp / ratio | 14 | 1.01 | 0.963 | -4% | 0.668 | 0.967 |  >  | SIGN |
| pipes / troll_farm / asc | 14 | 14 | 18 | +29% | 14 | 26 | 214 > 231 | >10% |
| pipes / troll_farm / near | 14 | 11 | 19 | +73% | 15 | 29 | 308 > 323 | >10% |
| pipes / troll_farm / ratio | 14 | 1.19 | 1.06 | -11% | 1.12 | 0.88 |  >  | >10% |
| pipes / marker_writing / asc | 14 | 32 | 42 | +31% | 29 | 44 | 214 > 231 | >10% |
| pipes / marker_writing / near | 14 | 8 | 9 | +12% | 9 | 13 | 308 > 323 | >10% |
| pipes / marker_writing / ratio | 14 | 7.15 | 7.5 | +5% | 6.84 | 5.63 |  >  |  |
| pipes / charging_loop / asc | 14 | 5 | 3 | -40% | 2 | 6 | 214 > 231 | >10% |
| pipes / charging_loop / near | 14 | 0 | 0 |  | 0 | 0 | 308 > 323 |  |
| pipes / charging_loop / ratio | 14 | n/a | n/a |  | n/a | n/a |  >  |  |
| pipes / elbereth_camp / asc | 14 | 32 | 55 | +72% | 30 | 58 | 214 > 231 | >10% |
| pipes / elbereth_camp / near | 14 | 62 | 72 | +16% | 56 | 85 | 308 > 323 | >10% |
| pipes / elbereth_camp / ratio | 14 | 0.478 | 0.632 | +32% | 0.561 | 0.651 |  >  | >10% |
| pipes / unicorn_gems / asc | 14 | 3 | 9 | +200% | 6 | 15 | 214 > 231 | >10% |
| pipes / unicorn_gems / near | 14 | 2 | 8 | +300% | 5 | 11 | 308 > 323 | >10% |
| pipes / unicorn_gems / ratio | 14 | 1.79 | 1.33 | -26% | 2.05 | 1.57 |  >  | >10% |
| pipes / pudding_farm / asc | 14 | 1 | 0 | -100% | 0 | 3 | 214 > 231 | >10% |
| pipes / pudding_farm / near | 14 | 0 | 0 |  | 0 | 5 | 308 > 323 |  |
| pipes / pudding_farm / ratio | 14 | n/a | n/a |  | n/a | 0.673 |  >  |  |
| pipes / camps / asc | 14 | 62 | 81 | +31% | 41 | 81 |  >  | >10% |
| pipes / games1000 / asc | 14 | 214 | 231 | +8% | 156 | 231 |  >  |  |
| pipes / obs / asc | 14 | 1812674 | 2278879 | +26% | 1385638 | 2278884 |  >  | >10% |
| pipes / camps / near | 14 | 55 | 59 | +7% | 53 | 59 |  >  |  |
| pipes / games1000 / near | 14 | 308 | 323 | +5% | 258 | 323 |  >  |  |
| pipes / obs / near | 14 | 2016323 | 2186764 | +8% | 1803873 | 2186766 |  >  |  |
| late1 / quest_arrival / asc / xl | 15 | 15 | 14 | -7% | 14 | 14 | 22 > 31 |  |
| late1 / quest_arrival / asc / ac | 15 | -21.5 | -18 | +16% | -21 | -18 | 22 > 31 | >10% |
| late1 / quest_arrival / asc / maxhp | 15 | 146 | 139 | -4% | 143 | 139 | 22 > 31 |  |
| late1 / quest_arrival / asc / n | 15 | 22 | 31 | +41% | 17 | 31 |  >  | >10% |
| late1 / medusa_arrival / asc / xl | 17 | 15.5 | 15 | -3% | 17 | 15 | 26 > 27 |  |
| late1 / medusa_arrival / asc / ac | 17 | -26.5 | -23 | +13% | -23 | -22.5 | 26 > 27 | >10% |
| late1 / medusa_arrival / asc / maxhp | 17 | 184 | 174 | -6% | 174 | 172 | 26 > 27 |  |
| late1 / medusa_arrival / asc / n | 17 | 26 | 27 | +4% | 17 | 26 |  >  |  |
| late1 / castle_arrival / asc / xl | 18 | 21 | 20 | -5% | 21 | 20 | 91 > 98 |  |
| late1 / castle_arrival / asc / ac | 18 | -36 | -35.5 | +1% | -35 | -35.5 | 91 > 98 |  |
| late1 / castle_arrival / asc / maxhp | 18 | 273 | 272 | -0% | 268 | 272 | 91 > 98 |  |
| late1 / castle_arrival / asc / n | 18 | 91 | 98 | +8% | 64 | 98 |  >  |  |
| late1 / coverage / asc / quest_observed | 15,17,18 | 28 | 32 | +14% | 18 | 32 |  >  | >10% |
| late1 / coverage / asc / quest_entry_arrival_seen | 15,17,18 | 22 | 31 | +41% | 17 | 31 |  >  | >10% |
| late1 / coverage / asc / medusa_level_observed>=30msgs | 15,17,18 | 23 | 24 | +4% | 15 | 25 |  >  |  |
| late1 / coverage / asc / castle_level_observed | 15,17,18 | 79 | 102 | +29% | 68 | 102 |  >  | >10% |
| late1 / coverage / asc / castle_level_observed>=300turns | 15,17,18 | 18 | 22 | +22% | 13 | 22 |  >  | >10% |
| late1 / medusa_games / asc | 17 | 21 | 24 | +14% | 15 | 25 |  >  | >10% |
| late1 / medusa_turns / asc | 17 | 194 | 194 | -0% | 194 | 193 | 21 > 24 |  |
| late1 / medusa_minhp / asc | 17 | 0.87 | 0.86 | -1% | 0.87 | 0.87 | 21 > 24 |  |
| late1 / medusa_below3 / asc | 17 | 2 | 3 | +50% | 1 | 3 | 21 > 24 | >10% |
| late1 / medusa_method / asc / levitation | 17 | 13 | 14 | +8% | 8 | 14 | 23 > 24 |  |
| late1 / medusa_method / asc / flying | 17 | 4 | 2 | -50% | 2 | 3 | 23 > 24 | >10% |
| late1 / medusa_method / asc / levitation+flying | 17 | 2 | 4 | +100% | 2 | 4 | 23 > 24 | >10% |
| late1 / medusa_method / asc / dig down | 17 | 2 | 2 | +0% | 2 | 2 | 23 > 24 |  |
| late1 / medusa_method / asc / no crossing evidence seen | 17 | 2 | 2 | +0% | 1 | 2 | 23 > 24 |  |
| late1 / castle_turns / asc | 18 | 85 | 76 | -11% | 76 | 76.5 | 79 > 102 | >10% |
| late1 / castle / asc / bridge_down_seen | 18 | 2 | 3 | +50% | 2 | 3 | 79 > 102 | >10% |
| late1 / castle / asc / tune_hints | 18 | 0 | 1 |  | 0 | 1 | 79 > 102 | >10% |
| late1 / castle / asc / instrument_played | 18 | 1 | 2 | +100% | 1 | 2 | 79 > 102 | >10% |
| late1 / castle / asc / bridge_destroyed | 18 | 5 | 7 | +40% | 5 | 7 | 79 > 102 | >10% |
| late1 / castle / asc / wish_prompt_at_castle | 18 | 6 | 7 | +17% | 6 | 7 | 79 > 102 | >10% |
| late1 / castle_soldiers / asc | 18 | 246 | 429 | +74% | 231 | 440 |  >  | >10% |
| late1 / castle_trapdoor / asc | 18 | 21 | 30 | +43% | 20 | 28 | 22 > 30 | >10% |
| late1 / quest_level5_below3 / asc | 15 | 1 | 1 | +0% | 1 | 1 | 16 > 21 |  |
| late1 / quest_level6_below3 / asc | 15 | 0 | 0 |  | 0 | 0 | 10 > 10 |  |
| late2 / entry / entered_gehennom / asc / hp | 19,20 | 156 | 144 | -8% | 171 | 144 | 14 > 15 |  |
| late2 / entry / entered_gehennom / asc / ac | 19,20 | -21 | -21 | +0% | -21 | -21 | 14 > 15 |  |
| late2 / entry / entered_gehennom / asc / xl | 19,20 | 15 | 15 | +0% | 17 | 15 | 14 > 15 |  |
| late2 / entry / invocation / asc / hp | 19,20 | 303 | 296 | -2% | 296 | 296 | 62 > 68 |  |
| late2 / entry / invocation / asc / ac | 19,20 | -38 | -37 | +3% | -38 | -37 | 62 > 68 |  |
| late2 / entry / invocation / asc / xl | 19,20 | 20 | 20 | +0% | 20 | 20 | 62 > 68 |  |
| late2 / entry / astral / asc / hp | 19,20 | 277 | 296 | +7% | 296 | 296 | 155 > 124 |  |
| late2 / entry / astral / asc / ac | 19,20 | -38 | -38 | +0% | -37 | -38 | 155 > 124 |  |
| late2 / entry / astral / asc / xl | 19,20 | 24 | 23 | -4% | 23 | 23 | 155 > 124 |  |
| late1 / quest_arrival / near / xl | 15 | 13 | 13 | +0% | 12 | 13 | 49 > 51 |  |
| late1 / quest_arrival / near / ac | 15 | -10 | -10 | +0% | -9 | -10 | 49 > 51 |  |
| late1 / quest_arrival / near / maxhp | 15 | 116 | 116 | +0% | 116 | 116 | 49 > 51 |  |
| late1 / quest_arrival / near / n | 15 | 49 | 51 | +4% | 40 | 51 |  >  |  |
| late1 / medusa_arrival / near / xl | 17 | 13 | 13.5 | +4% | 13.5 | 14 | 45 > 48 |  |
| late1 / medusa_arrival / near / ac | 17 | -15 | -14 | +7% | -14 | -14 | 45 > 48 |  |
| late1 / medusa_arrival / near / maxhp | 17 | 117 | 118 | +1% | 120 | 119 | 45 > 48 |  |
| late1 / medusa_arrival / near / n | 17 | 45 | 48 | +7% | 38 | 47 |  >  |  |
| late1 / castle_arrival / near / xl | 18 | 15 | 15.5 | +3% | 15 | 15.5 | 57 > 60 |  |
| late1 / castle_arrival / near / ac | 18 | -20 | -19.5 | +2% | -18.5 | -19.5 | 57 > 60 |  |
| late1 / castle_arrival / near / maxhp | 18 | 148 | 146 | -1% | 146 | 146 | 57 > 60 |  |
| late1 / castle_arrival / near / n | 18 | 57 | 60 | +5% | 48 | 60 |  >  |  |
| late1 / coverage / near / quest_observed | 15,17,18 | 59 | 53 | -10% | 41 | 53 |  >  | >10% |
| late1 / coverage / near / quest_entry_arrival_seen | 15,17,18 | 51 | 52 | +2% | 40 | 52 |  >  |  |
| late1 / coverage / near / medusa_level_observed>=30msgs | 15,17,18 | 44 | 48 | +9% | 39 | 48 |  >  |  |
| late1 / coverage / near / castle_level_observed | 15,17,18 | 57 | 64 | +12% | 52 | 64 |  >  | >10% |
| late1 / coverage / near / castle_level_observed>=300turns | 15,17,18 | 19 | 20 | +5% | 17 | 20 |  >  |  |
| late1 / medusa_games / near | 17 | 44 | 48 | +9% | 39 | 48 |  >  |  |
| late1 / medusa_turns / near | 17 | 270 | 240 | -11% | 241 | 240 | 44 > 48 | >10% |
| late1 / medusa_minhp / near | 17 | 0.62 | 0.58 | -6% | 0.59 | 0.58 | 44 > 48 |  |
| late1 / medusa_below3 / near | 17 | 16 | 20 | +25% | 16 | 20 | 44 > 48 | >10% |
| late1 / medusa_method / near / levitation | 17 | 17 | 22 | +29% | 17 | 22 | 44 > 48 | >10% |
| late1 / medusa_method / near / flying | 17 | 8 | 6 | -25% | 6 | 6 | 44 > 48 | >10% |
| late1 / medusa_method / near / levitation+flying | 17 | 0 | 0 |  | 0 | 0 | 44 > 48 |  |
| late1 / medusa_method / near / dig down | 17 | 9 | 10 | +11% | 8 | 11 | 44 > 48 | >10% |
| late1 / medusa_method / near / no crossing evidence seen | 17 | 10 | 10 | +0% | 8 | 9 | 44 > 48 |  |
| late1 / castle_turns / near | 18 | 126 | 98 | -22% | 118 | 98 | 57 > 64 | >10% |
| late1 / castle / near / bridge_down_seen | 18 | 7 | 10 | +43% | 8 | 10 | 57 > 64 | >10% |
| late1 / castle / near / tune_hints | 18 | 4 | 7 | +75% | 5 | 7 | 57 > 64 | >10% |
| late1 / castle / near / instrument_played | 18 | 8 | 9 | +12% | 7 | 9 | 57 > 64 | >10% |
| late1 / castle / near / bridge_destroyed | 18 | 2 | 3 | +50% | 2 | 3 | 57 > 64 | >10% |
| late1 / castle / near / wish_prompt_at_castle | 18 | 5 | 5 | +0% | 5 | 5 | 57 > 64 |  |
| late1 / castle_soldiers / near | 18 | 293 | 313 | +7% | 274 | 401 |  >  |  |
| late1 / castle_trapdoor / near | 18 | 26 | 29 | +12% | 23 | 27 | 27 > 29 | >10% |
| late1 / quest_level5_below3 / near | 15 | 10 | 4 | -60% | 3 | 4 | 31 > 24 | >10% |
| late1 / quest_level6_below3 / near | 15 | 9 | 6 | -33% | 4 | 6 | 11 > 9 | >10% |
| late2 / entry / entered_gehennom / near / hp | 19,20 | 129 | 133 | +3% | 129 | 133 | 13 > 14 |  |
| late2 / entry / entered_gehennom / near / ac | 19,20 | -18 | -17 | +6% | -18 | -17 | 13 > 14 |  |
| late2 / entry / entered_gehennom / near / xl | 19,20 | 15 | 15 | +0% | 15 | 15 | 13 > 14 |  |
| late2 / entry / invocation / near / hp | 19,20 | 229 | 241 | +5% | 229 | 241 | 13 > 14 |  |
| late2 / entry / invocation / near / ac | 19,20 | -31 | -31 | +0% | -29 | -31 | 13 > 14 |  |
| late2 / entry / invocation / near / xl | 19,20 | 19 | 19 | +0% | 21 | 19 | 13 > 14 |  |
| late2 / entry / astral / near / hp | 19,20 | 166 | 174 | +5% | 174 | 174 | 17 > 11 |  |
| late2 / entry / astral / near / ac | 19,20 | -32 | -32 | +0% | -31 | -32 | 17 > 11 |  |
| late2 / entry / astral / near / xl | 19,20 | 20 | 20 | +0% | 20 | 20 | 17 > 11 |  |
| late2 / matched / engrave_prompt | 19,20 | 0.33 | 0.57 | +73% | 0.37 | 0.65 |  >  | >10% |
| late2 / matched / elbereth_read | 19,20 | 2.3 | 0.14 | -94% | 0 | 0.17 |  >  | >10% SIGN |
| late2 / matched / magic_mapping | 19,20 | 1.52 | 1.54 | +1% | 1.37 | 1.79 |  >  |  |
| late2 / matched / trapdoor | 19,20 | 0.49 | 0.68 | +39% | 0.67 | 0.39 |  >  | >10% |
| late2 / matched / dig_hole | 19,20 | 1.38 | 1.31 | -5% | 0.91 | 3.14 |  >  |  |
| late2 / matched / levelport_trap | 19,20 | 0.93 | 0.91 | -2% | 1.02 | 0.82 |  >  |  |
| late2 / matched / conflict_on | 19,20 | 1.06 | 1.44 | +36% | 1.3 | 1.83 |  >  | >10% |
| late2 / matched / wiz_revive_taunt | 19,20 | 1.51 | 1.42 | -6% | 1.22 | 1.89 |  >  |  |
| late2 / matched / wiz_curse_glow | 19,20 | 1.38 | 1.24 | -10% | 1.37 | 1.61 |  >  | >10% |
| late2 / matched / wiz_nervous | 19,20 | 1.54 | 1.5 | -3% | 1.38 | 2.37 |  >  |  |
| late2 / matched / fire_trap | 19,20 | 1.27 | 1.25 | -2% | 1.4 | 1.37 |  >  |  |
| late2 / matched / protection_reward | 19,20 | 1.93 | 6.14 | +218% | 5.36 | 6.11 |  >  | >10% |
| late2 / matched / boulder_lava | 19,20 | 0.48 | 0.61 | +27% | 0.47 | 0.73 |  >  | >10% |
| late2 / matched / lava_freezes | 19,20 | 1.22 | 1.61 | +32% | 1.35 | 1.29 |  >  | >10% |
| late2 / matched / death_touch | 19,20 | 0.76 | 0.7 | -8% | 0.5 | 0.88 |  >  |  |
| late2 / matched / pestilence_touch | 19,20 | 0.4 | 0.87 | +117% | 1.52 | 0.72 |  >  | >10% |
| late2 / matched / elemental_killed | 19,20 | 1.27 | 1.25 | -2% | 1.3 | 1.42 |  >  |  |
| late2 / matched / portal_activated | 19,20 | 1.57 | 1.29 | -18% | 1.31 | 1.5 |  >  | >10% |
| late2 / matched / moloch_donation | 19,20 | 2.41 | 0.73 | -70% | 0.55 | 0.87 |  >  | >10% SIGN |
| late2 / rate / geh / ratio | 19 | 1.47 | 1.36 | -7% | 1.32 | 1.61 |  >  |  |
| gold / protection / asc / purchases_confirmed | 00,07 | 36 | 142 | +294% | 89 | 198 |  >  | >10% |
| gold / protection / asc / purchases_confirmed_or_probable | 00,07 | 108 | 155 | +44% | 89 | 207 |  >  | >10% |
| gold / protection / asc / games_with_purchase | 00,07 | 37 | 47 | +27% | 27 | 47 |  >  | >10% |
| gold / protection / asc / median_offer | 00,07 | 6132 | 5456 | -11% | 6000 | 5678 |  >  | >10% |
| gold / protection / asc / median_xl | 00,07 | 14 | 12 | -14% | 13 | 13 |  >  | >10% |
| gold / protection / asc / median_turn | 00,07 | 27831 | 23714 | -15% | 25383 | 25106 |  >  | >10% |
| gold / protection / asc / median_dlvl | 00,07 | 12 | 7.5 | -38% | 14.5 | 7 |  >  | >10% |
| gold / protection / asc / share_gold_before_covers_offer | 00,07 | 0.704 | 0.871 | +24% | 0.831 | 0.739 |  >  | >10% |
| gold / protection / asc / purchases_per_game_median | 00,07 | 2 | 2 | +0% | 2 | 3 |  >  |  |
| gold / protection / asc / median_turns_between_purchases | 00,07 | 4731 | 4587 | -3% | 3514 | 3244 |  >  |  |
| gold / protection / asc / container | 07 | 0.828 | 0.813 | -2% | 0.923 | 0.825 |  >  |  |
| gaudit / protection / asc / all / purchases | 07 | 108 | 155 | +44% | 89 | 207 | 22 > 23 | >10% |
| gaudit / protection / asc / all / monster_drop | 07 | 0.173 | 0.267 | +54% | 0.209 | 0.349 | 108 > 155 | >10% |
| gaudit / protection / asc / all / vault | 07 | 0.149 | 0.125 | -16% | 0.164 | 0.092 | 108 > 155 | >10% |
| gaudit / protection / asc / all / ludios | 07 | 0.138 | 0.107 | -22% | 0.168 | 0.078 | 108 > 155 | >10% |
| gaudit / protection / asc / all / floor_pile_1000plus | 07 | 0.13 | 0.123 | -5% | 0.148 | 0.142 | 108 > 155 |  |
| gaudit / protection / asc / all / sale | 07 | 0.079 | 0.121 | +53% | 0.095 | 0.093 | 108 > 155 | >10% |
| gaudit / protection / asc / all / credit | 07 | 0.002 | 0.001 | -50% | 0.001 | 0.001 | 108 > 155 | >10% |
| gaudit / protection / asc / all / unexplained_plain | 07 | 0.085 | 0.033 | -61% | 0.018 | 0.042 | 108 > 155 | >10% |
| gaudit / protection / asc / all / unexplained_menu | 07 | 0.044 | 0.034 | -23% | 0.037 | 0.025 | 108 > 155 | >10% |
| gaudit / protection / asc / from_game_start / purchases | 07 | 29 | 31 | +7% | 28 | 46 | 10 > 10 |  |
| gaudit / protection / asc / from_game_start / monster_drop | 07 | 0.171 | 0.187 | +9% | 0.188 | 0.203 | 29 > 31 |  |
| gaudit / protection / asc / from_game_start / vault | 07 | 0.164 | 0.161 | -2% | 0.166 | 0.142 | 29 > 31 |  |
| gaudit / protection / asc / from_game_start / ludios | 07 | 0 | 0 |  | 0 | 0 | 29 > 31 |  |
| gaudit / protection / asc / from_game_start / floor_pile_1000plus | 07 | 0.031 | 0.06 | +94% | 0.062 | 0.053 | 29 > 31 | >10% |
| gaudit / protection / asc / from_game_start / sale | 07 | 0.389 | 0.396 | +2% | 0.393 | 0.388 | 29 > 31 |  |
| gaudit / protection / asc / from_game_start / credit | 07 | 0.014 | 0.008 | -43% | 0.008 | 0.007 | 29 > 31 | >10% |
| gaudit / protection / asc / from_game_start / unexplained_plain | 07 | 0.102 | 0.017 | -83% | 0.016 | 0.044 | 29 > 31 | >10% |
| gaudit / protection / asc / from_game_start / unexplained_menu | 07 | 0 | 0.016 |  | 0.016 | 0.014 | 29 > 31 | >10% |
| gaudit / vault / asc / visits | 05 | 49 | 60 | +22% | 49 | 60 |  >  | >10% |
| gaudit / vault / asc / games_with_visit | 05 | 16 | 20 | +25% | 16 | 20 |  >  | >10% |
| gaudit / vault / asc / strict_2x2_visits | 05 | 7 | 12 | +71% | 7 | 12 |  >  | >10% |
| gaudit / vault / asc / visits_with_opening_message | 05 | 14 | 25 | +79% | 24 | 25 |  >  | >10% |
| gaudit / vault / asc / visits_with_guard_message | 05 | 2 | 2 | +0% | 2 | 2 |  >  |  |
| gold / protection / near / purchases_confirmed | 00,07 | 58 | 118 | +103% | 95 | 209 |  >  | >10% |
| gold / protection / near / purchases_confirmed_or_probable | 00,07 | 107 | 150 | +40% | 95 | 211 |  >  | >10% |
| gold / protection / near / games_with_purchase | 00,07 | 45 | 53 | +18% | 40 | 52 |  >  | >10% |
| gold / protection / near / median_offer | 00,07 | 3600 | 2669 | -26% | 3543 | 2410 |  >  | >10% |
| gold / protection / near / median_xl | 00,07 | 9 | 6 | -33% | 8 | 5 |  >  | >10% |
| gold / protection / near / median_turn | 00,07 | 7561 | 5108 | -32% | 7077 | 4806 |  >  | >10% |
| gold / protection / near / median_dlvl | 00,07 | 7 | 7 | +0% | 7 | 7 |  >  |  |
| gold / protection / near / share_gold_before_covers_offer | 00,07 | 0.916 | 0.953 | +4% | 0.989 | 0.858 |  >  |  |
| gold / protection / near / purchases_per_game_median | 00,07 | 2 | 2 | +0% | 2 | 2 |  >  |  |
| gold / protection / near / median_turns_between_purchases | 00,07 | 1074 | 1124 | +5% | 1124 | 343 |  >  |  |
| gold / protection / near / container | 07 | 0.662 | 0.737 | +11% | 0.766 | 0.705 |  >  | >10% |
| gaudit / protection / near / all / purchases | 07 | 107 | 150 | +40% | 95 | 211 | 31 > 38 | >10% |
| gaudit / protection / near / all / monster_drop | 07 | 0.141 | 0.19 | +35% | 0.172 | 0.284 | 107 > 150 | >10% |
| gaudit / protection / near / all / vault | 07 | 0.229 | 0.174 | -24% | 0.212 | 0.128 | 107 > 150 | >10% |
| gaudit / protection / near / all / ludios | 07 | 0.09 | 0.097 | +8% | 0.106 | 0.074 | 107 > 150 |  |
| gaudit / protection / near / all / floor_pile_1000plus | 07 | 0.11 | 0.123 | +12% | 0.118 | 0.113 | 107 > 150 | >10% |
| gaudit / protection / near / all / sale | 07 | 0.106 | 0.111 | +5% | 0.138 | 0.091 | 107 > 150 |  |
| gaudit / protection / near / all / credit | 07 | 0.002 | 0.031 | +1450% | 0.004 | 0.055 | 107 > 150 | >10% |
| gaudit / protection / near / all / unexplained_plain | 07 | 0.081 | 0.043 | -47% | 0.039 | 0.07 | 107 > 150 | >10% |
| gaudit / protection / near / all / unexplained_menu | 07 | 0.055 | 0.007 | -87% | 0.009 | 0.005 | 107 > 150 | >10% |
| gaudit / protection / near / from_game_start / purchases | 07 | 74 | 107 | +45% | 68 | 161 | 21 > 25 | >10% |
| gaudit / protection / near / from_game_start / monster_drop | 07 | 0.158 | 0.174 | +10% | 0.199 | 0.279 | 74 > 107 | >10% |
| gaudit / protection / near / from_game_start / vault | 07 | 0.134 | 0.127 | -5% | 0.132 | 0.081 | 74 > 107 |  |
| gaudit / protection / near / from_game_start / ludios | 07 | 0 | 0 |  | 0 | 0 | 74 > 107 |  |
| gaudit / protection / near / from_game_start / floor_pile_1000plus | 07 | 0.113 | 0.132 | +17% | 0.114 | 0.124 | 74 > 107 | >10% |
| gaudit / protection / near / from_game_start / sale | 07 | 0.204 | 0.233 | +14% | 0.26 | 0.163 | 74 > 107 | >10% |
| gaudit / protection / near / from_game_start / credit | 07 | 0 | 0.052 |  | 0.008 | 0.093 | 74 > 107 | >10% |
| gaudit / protection / near / from_game_start / unexplained_plain | 07 | 0.116 | 0.067 | -42% | 0.051 | 0.097 | 74 > 107 | >10% |
| gaudit / protection / near / from_game_start / unexplained_menu | 07 | 0.079 | 0.013 | -84% | 0.016 | 0.009 | 74 > 107 | >10% |
| gaudit / vault / near / visits | 05 | 94 | 107 | +14% | 96 | 105 |  >  | >10% |
| gaudit / vault / near / games_with_visit | 05 | 33 | 43 | +30% | 34 | 41 |  >  | >10% |
| gaudit / vault / near / strict_2x2_visits | 05 | 23 | 27 | +17% | 24 | 27 |  >  | >10% |
| gaudit / vault / near / visits_with_opening_message | 05 | 34 | 64 | +88% | 59 | 65 |  >  | >10% |
| gaudit / vault / near / visits_with_guard_message | 05 | 4 | 4 | +0% | 4 | 4 |  >  |  |
| farms / nurse_eps / asc | 14 | 40 | 40 | +0% | 40 | 41 |  >  |  |
| farms / nurse_accts / asc | 14 | 7 | 7 | +0% | 7 | 8 |  >  |  |
| farms / were_summon_games / asc | 14 | 12 | 27 | +125% | 13 | 27 | 217 > 232 | >10% |
| farms / unicorn_games / asc | 14 | 7 | 28 | +300% | 16 | 28 | 217 > 232 | >10% |
| farms / nurse_eps / near | 14 | 17 | 26 | +53% | 17 | 26 |  >  | >10% |
| farms / nurse_accts / near | 14 | 7 | 10 | +43% | 7 | 10 |  >  | >10% |
| farms / were_summon_games / near | 14 | 25 | 34 | +36% | 30 | 34 | 308 > 323 | >10% |
| farms / unicorn_games / near | 14 | 8 | 26 | +225% | 19 | 26 | 308 > 323 | >10% |

## Sign changes in ascender-vs-near comparisons

Depth-matched ratios whose point estimate crossed 1 (all intervals still include 1 except where noted):
- priest_protection 0.92 (0.32-2.08) -> 1.32 (0.85-1.85); tty 1.35 (0.84-2.27). Direction flipped, interval still includes 1 (just). The ch07 line "ascenders buy protection at the same rate as near-ascenders" still holds; the pipeline ratio 0.79 -> 0.89 (tty 1.19) agrees.
- pet_death 0.67 -> 1.13 (0.51-2.59).
- gray_stone_pickup 0.78 -> 1.14 (0.74-1.53).
- bag_of_tricks_bite 0.76 -> 1.12 (0.68-1.75).
- magic_mapping 0.97 -> 1.17 (0.67-2.23).
- late2 elbereth_read 2.3 -> 0.14 (0.08-0.73); this interval excludes 1 now, but tty-only has zero events, so it is dominated by curses re-emission of the same line. Do not use.
- late2 moloch_donation 2.41 -> 0.73 (0.24-9.5); tty 0.55. Interval wide in both.
- late2 protection_reward 1.93 (0.2-6.7) -> 6.14 (2.15-17.9); tty 5.36 (1.5-16.2). Same sign, now excludes 1 in both dd and tty, so this is a real move (the Gehennom "protection reward" detector gains events at the larger terminal size).
No ratio that excluded 1 before has lost that: write_prompt 3.17 -> 3.75 (2.33-6.74), marker_dry 3.79 -> 4.38 (2.71-8.55), genocide_prompt 3.15 -> 2.89 (1.55-5.09), cure_stun 1.67 -> 1.69 (1.26-2.24), cure_confusion 1.55 -> 1.65 (1.29-2.06); marker pipeline 7.15 -> 7.5; blank scrolls 3.74 -> 3.22; life_saving_used 0.126 -> 0.168 (0.048-0.442). medusa_level 0.53 (0.26-0.85) -> 0.70 (0.50-1.03): the interval now includes 1, so the old "ascenders cross Medusa's level at a lower rate" is no longer shown.

## Chapter sentences that must be revised

Numbers are dd unless noted. "tty" is the control. Where the new number is inside the old interval, the sentence is only a refresh; those are marked (refresh).

### ch00 (timeline table and notes)
- `| First holy water (Dlvl 5, XL 8) | 6,800 (3,900 to 11,800) | 27 |` -> 6,350 from-start median (tty 5,160); IQR and n must be re-read from data/v2/group1/firsts-summary.json. (refresh)
- `| First marker scroll written (Dlvl 6, XL 9) | 9,900 (5,200 to 15,100) | 15 |` -> 12,200 (tty 9,650); +23%. Rewrite with the tty value in mind: the dd value includes later curses first sightings.
- `| First polypile by zapping (Dlvl 10, XL 12) | 22,400 (16,100 to 33,000) | 9 |` -> hard evidence 20,200 (tty 17,300); union 16,500.
- `| First altar offering (Dlvl 4, XL 5) | 7,200 | 61 |` -> Kaplan-Meier from-start median 5,980 (tty 4,270), 73 observed games.
- "shop purchase 1,570 and sale 1,900, Elbereth 1,200 ... altar conversion 5,960, n=17" -> purchase 1,170 (-26%), sale 1,860, Elbereth 1,090, conversion from-start median 4,840 (the events table median over all conversions is now 8,650, n=40 games, up from 5,960, n=17).
- "Protection: first purchase in recordings that start the game is 13,200 (12 games)" -> 11,900 (tty 11,900). "All purchases ... median 27,831 at XL 14, Dlvl 12, median offer 6,133" -> 23,714, XL 12, Dlvl 7.5, offer 5,456 (confirmed purchases 36 -> 142).
- Near-ascender first protection 4,700 -> 4,785 (stable).

### ch02 (opening)
- The pace table (XL/HP/AC at 2,000/5,000/10,000/15,000) is stable: ascender XL 4/7/9/10, near 5/7/9/11 (old 4/7/8.5/10 and 5/7/9.5/11); max HP at 15,000 for ascenders 94 -> 88; AC unchanged. No sentence needs a number change. The ascender rows that name 5/45/2 come from the early_* group, not this one.

### ch06 (altars)
- "offerings in at least 103 of 334 ascender games and 153 of 460 near-ascender games" -> 117 of 277 (the denominator drops because 57 legacy-only games are out) and 154 of 431.
- "the first offering comes at median turn 7,200 for ascenders (Dlvl 4, XL 5; 61 of 142 games) and 6,000 for near-ascenders (Dlvl 5, XL 6; 98 of 207)" -> 5,980 (Dlvl 4, XL 6; 73 of 149) and 5,870 (Dlvl 5, XL 6; 100 of 213). tty 4,270 / 4,590.
- "464 ascender streaks in 103 games" -> 527 in 117; the shares (median 2, a quarter reach 4, one in twelve reaches 10) are stable (23%, 7%).
- "49 of 103 for ascenders, 75 of 153 for near-ascenders ... 31 ascender games have one with 10 or more" -> 63 of 117, 84 of 154, 37.
- Heavy altars "60 / 101" -> 76 / 112; Main altar 40 -> 50, Minetown temple 11 -> 16.
- Conversion: "18 games / 30 tries", "15 of 28 clear tries" -> 49 games / 91 tries, 53 of 91 (tty 68 tries, 37 successes). Observed success rate on clear tries: ascender 0.536 -> 0.582, near 0.659 -> 0.663; expected rates 0.57 / 0.61 -> 0.58 / 0.59. The claim that conversion success matches chance is unchanged.
- Shares "11% / 20% ... 6% / 14%" -> attempt share 25% / 33%, success share 20% / 28% (tty 26% / 37% and 20% / 32%). The ascender attempt share more than doubles, so the sentence that ascenders try conversion half as often as near-ascenders no longer holds (25% against 33%).
- "35 of 93 and 11 of 71" camped-at-altar -> 46 and 16 (denominators in data/v2/group1/altar2-analysis.json).
- Gift share 88.8% -> 88.0% and 82.8% -> 81.5% (refresh).

### ch07 (Mines and Minetown)
- "ratio 0.92, interval 0.32 to 2.08" -> 1.32 (0.85 to 1.85); the direction has flipped. "buy protection at the same rate" still reads true; do not write "slightly less".
- "13,200 on Dlvl 8 for ascenders (12 games) and 4,700 on Dlvl 7" -> 11,900 and 4,800.
- "62 ascender camps, 55 near-ascender camps" (ch13 also) -> 81 and 59 (tty 41 and 53).
- gold ledger protection rows (median offer 6,133 ascender): 5,456; near 3,600 -> 2,669 (tty 3,543). Near median XL at purchase 9 -> 6, which is mostly curses; use the tty row (XL 8, turn 7,077).
- Traceback of protection gold (gold-audit): monster drops 17% -> 27% (tty 21%) for ascenders; vault 15% -> 13%; unexplained 13% -> 7%.

### ch08 (holy water)
- "around turn 6,800 at Dlvl 5" -> 6,350 (tty 5,160). near 4,600 -> 4,800.
- "20 of 32 ascender, 25 of 63 near" well-covered games with holy water -> 18 of 20 and 31 of 45.
- ratio 1.9 (0.7 to 4.0) -> 1.80 (0.82 to 3.48) (refresh).
- "batches 15 of 214 and 11 of 308" -> 14 of 231 and 6 of 323; ratio 2.78 -> 3.45 (tty 5.16 with 12 and 5 games). The ascender excess in batches is larger than the chapter says.

### ch10 (marker)
- "median turn 9,900 on Dlvl 6 at experience level 9, from 15 ascenders" -> 12,200 (tty 9,650). "Near-ascenders ... 8,100 (20 games)" -> 7,140. "so nothing separates the first scroll" still holds.
- "ratio 3.2 (1.6 to 6.2)" -> 3.75 (2.33 to 6.74); marker_dry "3.8 (1.7 to 9.3)" -> 4.38 (2.71 to 8.55).
- "14 of 32 vs 16 of 63" -> 18 of 20 and 16 of 45. "95 vs 58 games" -> read from events-story data.
- "32 of 214 vs 8 of 308, ratio 7.2 (2.9 to 19.4)" -> 42 of 231 vs 9 of 323, 7.5 (see pipelines-summary.json for the interval).
- "blank 17/6 ratio 3.7 (1.1 to 21.6)" -> 22/9, 3.22.

### ch14 (polypiling and pipelines)
- "22,400 on Dlvl 10 XL 12 from 9 games" -> 20,200 (tty 17,300); "12 of 32 vs 7 of 63" -> 11 of 20 vs 7 of 45.
- near-ascender hard-evidence median 37,500 -> 18,400 (-51%), union 10,600 -> 4,730 (-55%). The old near median was a thin-recording artefact; the sentence that near-ascenders polypile later must be dropped. tty confirms (14,400 hard, 4,660 union).
- Pipeline line: dilute 57/60 ratio 1.7 -> 77/73, 1.56; blank 3.22; holy water 3.45; protection 16/22, 0.89; sacrifice 47/49, 0.81; wraith 15/11, 0.96; troll 18/19, 1.06; marker 7.5; Elbereth 55/72, 0.63; unicorn gems 9/8; charging 3/0. "games of 1,000+ observed turns: 214 ascender, 308 near" -> 231 and 323.
- "40 of the 57 nurse episodes" -> 40 of 66 (ascender 40 episodes / 7 accounts unchanged; near 17 -> 26). tty-only is 40 and 17, so the near increase is curses re-emission; keep "40 of 57" if the sentence uses the tty control. Near unicorn-gift games 8 -> 26 and werebeast-summon games 12 -> 27 (ascender) are probably re-emission as well; tty values 19 and 13.
- "Pudding farming (1 ascender game)" -> 0 in the new data.

### ch17 (Medusa)
- "194 turns ... 270 turns" -> 194 and 240 (tty 241).
- "2 of 21 ascender games (10%) and 16 of 44 near-ascender games (36%)" -> 3 of 24 (12.5%) and 20 of 48 (42%).
- "87% / 62%" -> 86% and 58%.
- "26 and 45 arrivals, 23 and 44 games" -> 27 and 48 arrivals, 24 and 48 games.
- Crossing method (ascender): levitation 13, flying 4, both 2, dig 2, none 2 -> 14, 2, 4, 2, 2; near levitation 17 -> 22, flying 8 -> 6, dig 9 -> 10, none 10 -> 10.
- Events table (events-progression): ascender medusa games 25 -> 43, levitating or flying 20 -> 32, no sign 4 -> 10 (blindfold counts are in the story table).
- Arrival kit: ascender median AC -26.5 -> -23, near -15 -> -14; XL 15.5 -> 15 and 13 -> 13.5.
- Depth-matched rate of crossing: 0.53 (0.26 to 0.85) -> 0.70 (0.50 to 1.03); remove "lower rate" if the chapter says so.

### ch15 (Quest)
- Quest arrival ascender: n 22 -> 31, XL 15 -> 14, AC -21.5 -> -18, turn 35,500 -> 26,800. Near unchanged (13, -10, n 49 -> 51).
- Quest-level HP: near games below a third of HP on level 5: 10 of 31 -> 4 of 24, level 6: 9 of 11 -> 6 of 9. Rewrite any sentence that quotes "10 of 31" or "9 of 11". (tty 3 and 4.)

### ch18 (Castle)
- "Soldiers ... (246 by ascenders, 293 by near-ascenders)" -> 429 and 313 (tty 231 and 274). The ascender jump is re-emission from curses pieces; use the tty values or drop the comparison.
- "median ascender spent 85 turns ... near-ascender 126" -> 76 and 98 (tty 76 and 118).
- "21 of 22 ascender exits and 26 of 27 near-ascender" -> 30 of 30 and 29 of 29 in the dd table (tty 20 of 20, 23 of 23); the sentence "almost always" can become "every exit seen".
- "In 79 ascender and 57 near-ascender games, bridge seen coming down 2 and 7, instrument played 1 and 8, tune hints 0 and 4, bridge destroyed 5 and 2, wish prompt 6 and 5" -> in 102 and 64 games: 3 and 10, 2 and 9, 1 and 7, 7 and 3, 7 and 5.
- Death lists (37 near deaths at the Castle; 155 in the wider band) come from the dumplog, not from rawN: unchanged.

### ch19, ch20 (Gehennom, invocation, planes)
- The counts 759 / 511 / 489 / 476 / 382 ascenders / 377 near-ascenders, deaths by level and killer lists are dumplog-based: unchanged.
- "Ascenders' rate of lava burns was 0.08 of the near-ascenders' (0.02 to 0.38)" -> 0.16 (0.05 to 0.46); tty 0.12 (0.03 to 0.47). Events 3 vs 18 -> 5 vs 14. Still well below 1, so the sentence stands with the new number. Fire-trap rate ratio 1.42 -> 1.34 (refresh), lava freezes 1.37 -> 1.58 (refresh).
- Arrival kit at the Valley, invocation, Astral (hp, ac, xl medians): within 8% everywhere except ascender HP at entering Gehennom 156 -> 144 and near HP at the invocation 229 -> 241 (n 13-14 each, no change in the sentences).
- Wizard messages (revive taunt, curse glow, nervous): ratios 1.5, 1.4, 1.5 -> 1.4, 1.2, 1.5 (refresh).
- protection_reward (ch19 prayer boon rows, if quoted): 1.93 -> 6.14 (2.15 to 17.9). Revise.

## Detectors that cannot be rerun, and why

- extras_extract and extras_elbereth: both rely on a pyte replay at 80x24 with radius-3 hostile counts (n3, letters3). rawN stores only the radius-1 neighbours, and a faithful rerun needs a native-size replay of 1,000+ pieces, which was not done. The old extras Elbereth numbers stay as they are; the events-table Elbereth first time (1,190 -> 1,092) and pipeline Elbereth-camp counts were rerun.
- late1 and late2 sections computed from dumplogs (stages, quest_livelog, wishes_livelog): the input is the same dumplogs, so they are unchanged by construction.
- The 121 legacy-80x24 pieces: not rerun at all, they are not part of rawN's native-size data.
- Residual curses re-emission after dedupe: any dd count that sums messages (events, kills, episodes) is an upper bound. The tty column is the lower bound with fewer ascender turns (1.39M against 2.28M observed turns).

## Spot-checks on replayed native-size frames

Tool: tools/v2_spot.py (ttyrec replayed with pyte at the inferred size plus margin; curses pieces through tools/curses_replay.py). Chosen from detections present in the dd tables and absent from the old tables. Full screen text: quadro ~/nao/events/v2/spot_out.txt and spot_out2.txt.

| # | detection | layout | piece, turn | result |
|---|---|---|---|---|
| 1 | protection purchase | tty | iwantmorepies-1795518965, 38346 | on screen: You give the priestess of Moloch 7600 zorkmids. "Thou hast been rewarded for thy devotion." (174x40) |
| 2 | protection purchase | curses | Rohain-1788836085, 2395 | on screen in the message window (226x78): You give the priest of Athena 972 zorkmids. "Thou hast been rewarded for thy devotion." |
| 3 | altar conversion | tty | pugman-1780512000, 681 | on screen: You sense a conflict between The Lady and Blind Io. You feel the power of The Lady increase. (233x62) |
| 4 | holy water made | tty | rschaff-1783466588, 59304 | on screen at 59307: You begin praying ... The potions on the altar glow light blue for a moment. (184x38) |
| 5 | life saving used | tty | KnightLite-1783995100, 44840 | on screen: Your medallion begins to glow! You feel much better! (121x34). This is the repaired regex; the old table had 0 events. |
| 6 | polypile shudder | tty | cwong33-1782751263, 64392 | on screen at 64393: Some paper objects meld, and a paper golem arises from the pile! You feel shuddering vibrations. (158x51) |
| 7 | wish prompt | tty | Jamcb-1792767447, 64113 | on screen: You wrest one last charge from the worn-out wand. For what do you wish? (123x31) |
| 8 | sacrifice consumed | tty | yasdy-1795264539, 4474 | on screen: Your sacrifice is consumed in a plume of smoke! (96x27) |
| 9 | marker write prompt | tty | Jamiro-1795802618, 76845 | NOT FOUND in turns 76843-76851. The prompt may be a menu or --More-- frame that the top-line search does not see; treat this one detection as unconfirmed. |
| 10 | dedupe-dropped lines | curses | first 60 curses pieces in rawN | 358 dropped "Welcome to experience level N." lines; none carries a level above the highest level already kept in that piece, so every dropped line is a repeat and none is a first sighting. |

Result: 8 of 9 replayed detections confirmed (1 of 1 curses on frame, 7 of 8 tty), plus the dropped-line test. Six further curses frame checks (altar conversion, holy water, life saving, shudder, wish, sacrifice, marker in curses pieces) were queued but the curses replay at 80+ extra columns is slow (one piece ran over 12 minutes) and was stopped. For those kinds the curses detections are supported only by the repeat-line test (#10) and by the tty-only control column.
