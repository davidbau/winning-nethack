# Firsts: holy water made, marker scroll written, polypile

Source: raw message tables (794 games: 334 ascended, 460 near). Detectors in tools/firsts_scan.py, stats in tools/firsts_analyze.py, per-game rows in data/firsts-summary.json.
All counts are lower bounds. "From start" = first recorded piece begins by turn 300. "All" = earliest observed, so an upper bound on the true first.

| first | from-start median turn (IQR), Dlvl, XL, n | all-pieces median turn |
|---|---|---|
| holy water by altar prayer or dip-water (ascenders) | 6,800 (3,900-11,800), Dlvl 5, XL 8, n=27 | 40,900, n=73 |
| holy water (near) | 4,600, Dlvl 5, XL 7, n=48 | 9,800, n=73 |
| marker scroll (ascenders) | 9,900 (5,200-15,100), Dlvl 6, XL 9, n=15 | 48,800, n=82 |
| marker scroll (near) | 8,100, Dlvl 7, XL 9, n=20 | 35,700, n=47 |
| polypile, union (ascenders) | 16,100 (10,200-19,600), Dlvl 5, XL 11, n=13 | 54,000, n=76 |
| polypile, hard evidence only (ascenders) | 22,400, Dlvl 10, XL 12, n=9 | 54,900, n=40 |
| polypile, union (near) | 10,600, Dlvl 6, XL 10, n=17 | 40,100, n=54 |

Share of well-covered games (>=50% of turns recorded) with the event: ascenders holy water 20/32, marker 14/32, polypile 16/32 (hard 12/32); near 25/63, 16/63, 12/63 (hard 7/63).
Polypile detector: "You feel shuddering vibrations" (zap.c zapwrapup, a destroyed floor object) only (dips, polymorph traps and self-polymorph are excluded; the dip pattern matched 0 games anyway); union adds zap prompts after >=4 drops. Only 242 of 437 drop-zaps are confirmed by a shudder or "Pick up what" within a few turns, so the union overcounts (about 55% precision).
Not done: pyte frame replays; only message-text context was inspected.
