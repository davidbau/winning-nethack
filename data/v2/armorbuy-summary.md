# Armor purchases, thefts and the pet as detector: rerun on rawN

Rerun of the group on rawN (data/v2/rawn-MANIFEST.json): 708 games (277 ascender, 431 near-ascender) with at least one native-size tty or curses piece, against 794 (334, 460) before; the 86 games that have only 80x24 legacy pieces are out.  Records are split into one message each.  Detectors that replayed on 80x24 now replay at the recorded size (tty: tools/sizeaudit_extract.Ctx; curses: tools/curses_extract.CCtx) through tools/v2_replay.py.

Chain: v2_armorbuy_extract.py (per-game events from rawNs; two multi-message patterns fixed for one-message records: "You can't." plus "It is cursed", and the sell offer without its "Sell" prompt), then armorbuy_acq, buc, pet and routes2 unchanged.

| ascenders | old | new |
|---|---:|---:|
| armor pieces by route buy (games) | 53 (34) | 183 (51) |
| armor pieces by route theft (games) | 6 (5) | 13 (9) |
| armor pieces by route sell (games) | 169 (40) | 268 (50) |
| bought pieces kept | 14 | 22 |

The 183 ascender purchases include bag buy-back loops and shop-trading accounts; 100 of the 132 games with purchases are not the same as before, and three accounts hold a third of the pieces.  See shops-compare.md for the chapter sentences that change.
