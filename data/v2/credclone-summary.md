# Credit cloning: rerun on rawN

Rerun of the group on rawN (data/v2/rawn-MANIFEST.json): 708 games (277 ascender, 431 near-ascender) with at least one native-size tty or curses piece, against 794 (334, 460) before; the 86 games that have only 80x24 legacy pieces are out.  Records are split into one message each.  Detectors that replayed on 80x24 now replay at the recorded size (tty: tools/sizeaudit_extract.Ctx; curses: tools/curses_extract.CCtx) through tools/v2_replay.py.

Detector: tools/v2_credclone_detect.py (the old detector with one change: the "You drop a bag" or "You put N gold into" message is now a separate record from the "N zorkmids added to your credit" message, so the drop is looked up in the previous two records of the same turn) on the replay records of tools/v2_shop_replay.py.
The strict list (credclone-games.json) uses the old rule, checked against the old data: rounds with outcome CLONE, CLONE_INFERRED or CLONE_UNRESOLVED and a known source (via not "?"); the rule reproduces the old 11 games exactly.

| | old | new |
|---|---:|---:|
| games with credit pieces | 162 | 347 |
| strict clone games | 11 | 27 |
| accounts | 9 | 14 |
| ascender games / accounts | 3 / 2 | 7 / 4 |
| strong games (8 or more strict rounds) | 5 | 10 |
| strict rounds | 68 | 168 |
| most rounds in one game | 13 | 25 |

New strict games: Eesui|1778725712 (3 rounds, ascended), Lemni|1784240799 (8 rounds, near), Lemni|1784357888 (9 rounds, near), MrPeanut|1792208573 (2 rounds, near), choedev|1783835354 (5 rounds, near), choedev|1787121186 (9 rounds, near), choedev|1795878313 (1 rounds, near), choedev|1796539601 (1 rounds, near), choedev|1797420135 (2 rounds, near), efot|1779716713 (1 rounds, ascended), efot|1780185659 (3 rounds, ascended), efot|1781393377 (1 rounds, ascended), efot|1784196324 (1 rounds, near), efot|1791633985 (2 rounds, near), efot|1791729823 (3 rounds, near), nnnet|1785161421 (1 rounds, near).
Lemni has three games with 8, 9 and 25 rounds on curses pieces that the 80x24 replay could not read; the 25-round game is the largest loop seen.
Check on the old ground-truth numbers: beginnerplayer|1787381954 T3603 still shows credit 8,613 after a drop, earlier credit 4,372, bag 4,241 gold (data/v2/credclone-all-games.json).
