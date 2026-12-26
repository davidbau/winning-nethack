# Gold audit: rerun on rawN

Rerun of the group on rawN (data/v2/rawn-MANIFEST.json): 708 games (277 ascender, 431 near-ascender) with at least one native-size tty or curses piece, against 794 (334, 460) before; the 86 games that have only 80x24 legacy pieces are out.  Records are split into one message each.  Detectors that replayed on 80x24 now replay at the recorded size (tty: tools/sizeaudit_extract.Ctx; curses: tools/curses_extract.CCtx) through tools/v2_replay.py.

| | ascenders old | ascenders new | near old | near new |
|---|---:|---:|---:|---:|
| games with data | 124 | 112 | 213 | 202 |
| vault share of new gold | 9.5% | 7.6% | 19.0% | 18.6% |
| sale share of new gold | 5.7% | 7.1% | 5.7% | 6.9% |
| vault visits (games) | 49 (16) | 60 (20) | 94 (33) | 105 (41) |
| vault gold | 183619 | 206866 | 433250 | 502784 |

Protection purchases (all): ascenders 207 (old 108), near 211 (old 107).  Vault share of protection money 9% and 13% (old 15% and 23%).
