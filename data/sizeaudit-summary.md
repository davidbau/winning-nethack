# Terminal size audit: how much do 80x24 replays contaminate the tables?

Cache: 10,559 ttyrec pieces (10,435 plain, 124 bz2). The book's extractor (`tools/events_extract.py`) replays every piece on an 80x24 screen and reads the top row as the message line and rows 22 and 23 as the status. Everything below was measured with `tools/sizeaudit_*.py`; raw outputs are in `~/nao/events/sizeaudit/` on quadro and the small result tables are in `data/sizeaudit-*.json`.

## 1. What the terminals are

Size is a lower bound inferred from cursor addressing and text written there (a tall terminal shows its extra rows only when a menu is long enough to use them). A piece "exceeds 80x24" if content reaches past row 24 or column 80.

| | pieces | share |
|---|---|---|
| fit in 80x24 | 241 | 2.3% |
| tall only (rows > 24, cols <= 80) | 121 | 1.1% |
| wide only (cols > 80, rows <= 24) | 1,992 | 18.9% |
| tall and wide | 8,205 | 77.7% |
| exceed 80x24 in some way | 10,318 | 97.7% |

Width buckets: 80 or less 3.4%, 81 to 100 27.8%, 101 to 140 31.0%, 141 to 180 26.4%, over 180 11.4%. The sample of 600 pieces that started this (18% fit) undercounted: the first 3 MB of a piece often has no long menu.

Interface (from the screen row the status line is drawn on, `Dlvl:` or an end-game name):

| layout | all pieces | cohort recording pieces (1,192) | ascender pieces (637) | near-ascender (555) | ordinary (700) |
|---|---|---|---|---|---|
| tty, status on rows 23 and 24 | 72.4% | 70.2% | 64.7% | 76.6% | 72% |
| curses (bordered windows, status away from the bottom row) | 21.3% | 19.2% | 21.5% | 16.6% | 21% |
| tty with three status lines | 0.9% | 0.8% | 0.5% | 1.1% | 1% |
| short terminal (under 24 rows) | 2.8% | 0.2% | 0.2% | 0.2% | 4% |
| no status line text found (end-game pieces and very short pieces) | 2.7% | 9.6% | 13.2% | 5.6% | 2% |

Weighted by observed turns (the quantity rates are divided by), curses is **32% of ascender turns, 17% of near-ascender turns and 21% of ordinary turns** (`data/sizeaudit-exposure.json`). Ascenders play curses more, so errors in curses pieces do not cancel between groups.

## 2. What the 80x24 replay gets wrong

128 pieces (stratified by layout and width, 60 to 4,000 KB) replayed both ways. `--std` reproduces the original extractor exactly: 6 of 6 pieces produced identical record lists.

**tty layouts (97 pieces).**
- Status: T, HP, AC and gold parse the same in both replays (99.8%). On tty the status stays on rows 22 and 23 even in a tall terminal.
- Messages: a wide terminal packs several messages on the top line. Share of native message records longer than 80 columns, by width: 0% (80 or less), 1.9% (81 to 120), 9.3% (121 to 160), 12.7% (161 and wider). The 80-column replay keeps the first 80 columns of such a line, so a message that sits beyond column 80 is lost. Only 88% of the message texts match between the two replays. Weighted by the cohort's turns, 7.3% of ascender, 6.5% of near-ascender and 5.7% of ordinary top-line records carry text past column 80.
- Menus: menu titles and "(end)" lines are placed at the terminal's right edge. In the 80-column replay: pickup menus 2,126 against 2,453 native (13% missed), drop menus 463 against 609 (24% missed), menu ends 8,040 against 11,783. Prompts on the top line are unaffected: travel 1,533 against 1,537, farlook 709 against 724, engrave prompts 296 against 296, "Elb" 343 against 345.
- Downstream phrase counts per record, same 90 cohort pieces, old raw against native (`data/sizeaudit-downstream.json`): sold 206/204, bought 140/121, offers 258/258, kills 8,581/8,166, pickup lines 11,443/9,917, prayers 87/58, engraving 248/270. Records are lines, not messages; native lines hold more messages, so a per-record count moves by minus 33% to plus 9% either way. Count phrase occurrences per message, not records.

**Short terminals and three-line status.** The extractor reads rows 22 and 23, so it finds no status at all on a terminal under 24 rows: T parsed in 18% of records against 99.5% native, last_T wrong in 14 of 17 pieces. With three status lines, gold parsed in 66% of records (native 99.7%). These are 3.7% of all pieces and 1.0% of cohort pieces: small.

**curses (11 pieces).**
- Status values parse (99%) but are often wrong: last_T differs from the native replay in 5 of 11 pieces, more than 10 times too large in 3.
- Messages: 68 to 83% of the top-row records contain window-border characters. Some real messages reach row 0 only because the clamped screen scrolls them up, so what is recorded is partial and out of order. The native replay is worse (row 0 is a border, 100% border text). Curses needs its own reader.
- Hero position and map windows (`win`, `nb`, altar and vault detection) assume map rows 1 to 21 and the left 80 columns: wrong for curses windows.
- The 1,192 cohort pieces all have a last_T within 1.5 times their game's turns, so the cohort builder cleaned the turn values (how was not checked); the message counts in curses pieces are still unreliable.

**Byte-stream scanners** (cmds, early, elb2, petsfood, prayer, coverage: regexes over the raw stream, no screen). Message text is found regardless of size or interface. Their turn counter is not: `T:(\d+)` over the bytes goes wrong where a redraw rewrites only changed digits. Pieces flagged unreliable (under 20 T matches per MB, any jump over 500 or more than two backwards steps): tty 2.0%, curses 47.7% (ascender curses 65%, near-ascender 42%, ordinary 73%), no-status pieces 20%. Rates per 1,000 turns and Dlvl or early-window assignment are wrong for those pieces; event counts are fine.

## 3. Which numbers are at risk

Ranked by how much the brief leans on them.

1. **Every rate per 1,000 observed turns from a raw-table tool** (shop buy, sell and theft rates by Dlvl, vault and fountain use, camps, the shops heat strip, role-group event rates): the numerator misses messages on curses pieces and past column 80, the denominator counts the pieces' turns. Understatement is bounded by the curses share of turns: up to 32% for ascenders against 17% for near-ascenders and 21% for ordinary, so ascender/near ratios are biased by up to a factor 0.82. Fix first: `shopgold2_*`, `petshop_*`, `optional_*`, `pipelines_scan`, `extras_*`, `rolegroups_*`.
2. **First-time medians and shares from raw tables** (holy water, marker, polypile in `firsts_*`; first purchase, first sale, protection; altar offerings in `altar2_*`): events missed on curses pieces make a first time later and a share lower. Ascender shares are the more understated. The from-start games are unaffected only if their pieces are tty.
3. **Altar, vault and shop placement from the map window** (`altar2_extract`, `optional_vault`, hero-adjacent neighbours in the level records): invalid on curses.
4. **HP, AC and XL pace** (`early_scan`, byte regexes): fine on tty; unreliable on the 48% of curses pieces whose turn counter is wrong.
5. **Command rates** (`cmds_scan`, `early_scan`): message and prompt text is robust; per-turn rates inherit the byte-T problem on curses pieces. Menu-based detectors by screen scan (pickup menu counted from a replayed screen) are undercounted 13 to 24% on wide terminals; the byte-regex versions are not.
6. **Elbereth prompt counts** (`elb2_*`): prompt text and counts match (343 against 345): fine.
7. **Gold ledger purse reads** (`gold_*`): status parse is fine on tty; on curses the purse values are unreliable.

Not at risk: the dumplog tables (turn medians of milestones from dumplogs, kit at death, role tables, adjusted ascension rates), which do not use screens.

## 4. Recommended plan

1. **Label every piece with its layout** (`data/sizeaudit-layouts.json`: file -> [layout, rows, cols] for all 10,559 pieces) and rerun the headline raw-table analyses on tty pieces only, dividing by turns from the same pieces. No re-extraction; costs ascender sample (tty is 65% of ascender pieces, 68% of their turns).
2. **Re-extract tty pieces at native size** with `tools/sizeaudit_extract.py` (848 cohort pieces: tty, tty3 and short; about 70% of the cohort's 4.8 GB). The 196-piece sample (614 MB replayed in both modes) took 6 minutes on 3 processes, so native-only for about 3.4 GB is about 35 to 45 minutes on 3 processes, 15 minutes on 8. Then point the raw-table tools at `raw2/` and recount per message, not per record.
3. **Write a curses reader** (229 cohort pieces, 137 of them ascender): find the message window box, track its lines, read the map and status windows at their own offsets, recover the turn from the status window. Estimate one to two days, mostly layout variety (message window on top or left, status on top or bottom). Until then report curses pieces separately or exclude them.
4. **Replace byte-regex turn counts** in the scanners with the T from a native replay, or drop the pieces flagged unreliable.

## Files

- `tools/sizeaudit_size.py` (`infer_size(path)`), `sizeaudit_dist.py`, `sizeaudit_exposure.py`, `sizeaudit_compare.py`, `sizeaudit_xtab.py`, `sizeaudit_tcheck.py`, `sizeaudit_tscan.py`, `sizeaudit_tscan_report.py`, `sizeaudit_downstream.py`, `sizeaudit_equiv.py`, `sizeaudit_select_raw2.py`.
- `tools/sizeaudit_extract.py`: drop-in extractor, native size, status row found from the status text, header gains `cols`, `rows`, `size`, `iface`, `pat`, `long_msgs`, `dlvl_rows`. No curses message reader: curses pieces are labelled `iface` and their `m` records are not valid.
- `data/sizeaudit-dist4.json`, `-exposure.json`, `-compare.json`, `-xtab4.json`, `-downstream.json`, `-tcheck4.json`, `-tscan_report.json`.
- quadro `~/nao/events/raw2/`: 196 cohort recording pieces re-extracted at native size (90 tty, 60 curses, 39 no-status, 6 tty3, 1 short); `raw/` untouched.
