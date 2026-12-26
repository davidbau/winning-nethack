# Curses reader, final coverage (all 229 cohort curses pieces)

Run date 2026-12-26. Outputs on quadro: `~/nao/events/raw3/` (first run, untouched), `~/nao/events/v2/raw3fixed/` (re-extraction of the 43 pieces that failed, 37 now clean), `~/nao/events/v2/raw3final/` (symlinks: raw3 with those 43 replaced), `curses-report-final.json`, `curses-validate-final.json` (copies in `data/v2/`).

## Coverage

First run: 186 of 229 pieces clean (layout found, T parsed on at least 95% of messages), 43 failures. Failures were over the 10-piece limit, so I fixed the detector (below) and re-extracted only those 43. Final: **223 of 229 clean, 6 failures** (all ascender pieces).

Usable share of observed turns (turns from the T values of the new reader, steps over 1,000 ignored; the 6 failed pieces count with the turns the cohort builder had, 7 k in total):

| group | curses pieces | clean | usable share of observed turns, first run | final |
|---|---|---|---|---|
| ascender | 137 | 131 | 94.6% (116 pieces) | **99.2%** |
| near-ascender | 92 | 92 | 86.2% (70 pieces) | **100%** |
| ordinary | not run: the 700 ordinary pieces are not in the cohort files and the reader was not run on them | | | |

(The first-run shares use the cmds-scan weights, which lack some pieces; the final shares use the rawN manifest turns. The 6 failed pieces are 0.8% of ascender curses turns, an upper bound because four of them have no known turn count.)

Failures (layout not handled): MrSnide-1783779138 pieces 06_50_52, 07_00_04, 12_50_36 (borders repaint partly, top and bottom border rows of the message window missing in almost every frame); androo-1778003710 (bz2, 71 records, no whole frame); npexception-1780985182 and -1781904747 (bz2, the same broken-border state as MrSnide).

## What was wrong in the first run and what changed (tools/curses_layout.py, curses_extract.py)

1. **Canvas too small (about 20 pieces).** The terminal size inferred from the ttyrec is a lower bound and for curses pieces with a wide inventory panel it was short by up to 40 columns and 40 rows; pyte then wrapped lines and no frame had clean borders. `CX_MARGIN=80,40` (columns, rows added to the inferred size) fixes it; default stays 8,2.
2. **Status in a vertical column on the right** (`statuslines` off; Smello, Silvie, Katti, OutpostOmega, about a dozen pieces): new `detect_vertical` and `vertical_status()`, which rewrites "Hitpoints : 410 (486)", "Time : 66554", "Location : Dlvl:14" ... to the tty status text the existing parser reads.
3. **Status window first** (status, message, map stacked top to bottom; mcowper): roles now assigned by content (the window with `HP:` or `Dlvl:` is the status, the taller of the others the map).
4. **No borders at all** (windowborders off; asylum, Jamcb): `detect_borderless` finds the `[Name the Title  St:..` row; the map is the 21 rows next to the status lines and the message window the rest. Menus drawn over the message window cannot be recognised without box characters, so these pieces can carry a few menu lines as messages.
5. **Short pieces** (under 3,000 records) were sampled every 120 records and needed 4 agreeing frames; now every 20 and 2 frames.

## Validation against dumplogs (all 229 pieces, final run)

- Rank-up turns ("Welcome to experience level N" against the dumplog "attained the rank" turn): 192 pairs, exact in 150 (78%), within 2 turns in 189 (98.4%); first run: 164 pairs, 134 exact, 162 within 2.
- Location events (Home 1, Fort Ludios, Astral Plane against the status location change): 50 of 50 within 3 turns.
- 83 pieces hold the end of their game; last_T within 3 turns of the xlog turn count.
- Message-window heights 1 to 53 lines (22 is the most common, 25 pieces); inventory panel on the right in 204 pieces; one piece changes layout mid-way.

## Caveats

- Message-count ratio, new reader over old raw/ record count: curses pooled 4.27x (median 2.96, 10th to 90th percentile 1.35 to 8.3); the old reader saw only the top row of a multi-line message window. tty pooled 0.98 (median 1.0): records are lines, one per top line.
- The reader's messages are window lines, not split messages: several messages on one line are still joined with two spaces; split them the way `tools/rx2_messages.py` does.
- The hero-position and map-window helpers (altar, vault, `nb`) work on the map window rectangle, so they are valid for curses pieces now; they were not re-validated beyond the dumplog checks above.
