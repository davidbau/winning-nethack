# Shops and gold without the credit loops: rerun on rawN

Rerun of the group on rawN (data/v2/rawn-MANIFEST.json): 708 games (277 ascender, 431 near-ascender) with at least one native-size tty or curses piece, against 794 (334, 460) before; the 86 games that have only 80x24 legacy pieces are out.  Records are split into one message each.  Detectors that replayed on 80x24 now replay at the recorded size (tty: tools/sizeaudit_extract.Ctx; curses: tools/curses_extract.CCtx) through tools/v2_replay.py.

Chain: shopgold2_extract (708 games, 11,200 shop events), credclone strict list and resale windows (shopgold2_windows), shopgold2_gold (gold ledger with windows relabelled), shopgold2_analyze, shopgold2_report; detail tables are in data/v2/shopgold2-detail.md.  The first paragraph of that file describing loops (11 games, 9 accounts) is the old text; the new counts are in credclone-summary.md.

| ascenders | old | new |
|---|---:|---:|
| ordinary purchases outside windows | 583 | 1265 |
| ordinary sales outside windows | 683 | 946 |
| median purchase price | 67 | 67 |
| median sale price | 23 | 25.0 |
| buys / sells per 1,000 turns, Dlvl 1-4 | 0.56 / 0.65 | 0.83 / 0.62 |
| buys / sells per 1,000 turns, Dlvl 5-9 | 0.64 / 0.82 | 0.94 / 0.78 |
| buys / sells per 1,000 turns, Dlvl 10-14 | 0.11 / 0.07 | 0.26 / 0.06 |
| buys / sells per 1,000 turns, Dlvl 15+ | 0.03 / 0.00 | 0.07 / 0.01 |

Why purchases roughly double: games with a curses piece have 1.98 purchases per 1,000 observed turns against 0.64 for tty-only games (2,601 and 2,039 purchase events).  The tty-only rate matches the old overall rate, so the old rate was low because curses games were not readable, not because messages were lost on tty.  Bag buy-back loops (Lemni: 281 of 308 near-ascender bag purchases) are removed from the tables only where a window covers them.

Windows: clone windows now hold sale gold of 33,449 (ascenders) and 109,022 (near); resale windows 92,724 and 73,374 (old 21,428 and 18,698 in resale).  The resale detector finds 15 ascender games from 9 accounts (old 10 from 7).
