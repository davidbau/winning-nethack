# Elbereth purpose and extra farming counts

Method: ttyrec pieces with an Elbereth prompt (406) replayed with pyte (tools/extras_extract.py, tools/extras_elbereth.py); farming detectors on the raw event logs (tools/extras_farms.py, tools/extras_farms2.py). Observed turns: 2.48M ascender (217 games), 2.62M near-ascender (308 games). Results are in ~/nao/events/extras/ on quadro.

Elbereth episodes (same square, gaps <=150 turns): 306 ascender (26 accounts), 634 near (50 accounts).
Purpose (share, account-resampled 90% interval): escape (hostile within 3 squares at start) asc 0.46 (0.29-0.58), near 0.63 (0.51-0.74); fight-from asc 0.15, near 0.18; work-camp (read/write/cast while standing) asc 0.17, near 0.07; rest/wait 0.03/0.02; heal 0.00 (3 episodes in all); unknown 0.18/0.10.
Median start HP 100% (asc) / 96% (near); only 10% / 13% start below half HP. Median stay 5-6 turns, median 1 engraving.
One near-ascender account (vikingjs) has the 84-engraving episode and several of 20-35; no ascender episode exceeds 5 engravings.
