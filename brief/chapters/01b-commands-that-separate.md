## Commands that separate {#commands-that-separate}

<!-- audit
2026-12-27 new chapter, after 01-nethackrc (which already explains travel, farlook, #overview, #name, x and X; this one says which habits separate and why, and does not repeat the how).
Sources:
- Travel and farlook rates: data/farlook-keys.md (tty ttyrecs only, keys inferred from cursor paths with the getpos rules; ascended 3,897 farlooks from 35 accounts, near 1,900 / 69, other 1,613 / 90; travel prompts 9,949 / 29 accounts, 3,607 / 35, 2,665 / 44). Travel prompts per 1,000 observed turns, account median: 10.0 ascended, 0.9 near, 0.6 other (pooled 11.2, 4.7, 2.7). The all-layout rates in data/v2/cmds-rates-median.json (travel 9.4 / 3.2 / 1.5, chart in chapter 01) are higher for the others; the visible text says "about one" for ordinary players to cover both (0.6 to 1.5). Farlook: ratio of account means 4.7 (90% interval 2.5 to 7.4), pooled ratio 2.8 (so "three to five times"); all-layout medians 2.2 / 1.2 / 0.6 per 1,000 turns (v2). `<` or `>` used in 64.2% of ascender travel prompts (6,388 of 9,949), 62.6% near, 57.2% other.
- Farlook cursor keys: 90.1% of ascender farlooks (88.2% others) are plain hjkl/yubn walks with no hotkey; 85.0% / 83.0% / 75.9% end with Escape (they read the top-line autodescribe text); the full description is taken in 15.0% / 17.0% / 24.1%. Hotkey use is forced-hotkey inference (a lower bound): m/M 1.8% of ascender farlooks (70), o/O 0.7% (28), so about 2.5 to 1; near 34 vs 29, other 21 vs 27. Before turn 3,000 o is commoner (others 15 o vs 1 m of 635 farlooks); from turn 10,000 m is (ascended 69 vs 25 of 3,520). 3,520 of 3,897 ascender farlooks are at turn 10,000 or later, so the m excess is mostly stage of game; the reason (crowds of monsters) was not tested.
- Other commands (data/v2/cmds-rates-median.json, data/v2/cmds-summary.md; median account per 1,000 observed turns, share of accounts using): #call/#name of a monster or object type 0.19 vs 0.02 (72% vs 52% of accounts; near 0.15, 56%); #overview tty-only 0.12 vs 0 (pooled 0.16 vs 0.10, all layouts 45% vs 33% of accounts); swap x 0.55 vs 0.13 (78% vs 59%; pooled 1.7 vs 1.9 because a few ordinary accounts swap constantly); two-weapon begun pooled 0.96 vs 0.01 (47% vs 7% of accounts), two-weapon active at death 38% of 383 ascender dumplogs vs 17% of 571 near-ascenders (role confound: Knights, Samurai, Valkyries, Rogues). Level annotation (#annotate) shows no difference between groups in the v2 data (0 median everywhere, 31% vs 34% of accounts), so the text does not claim it.
- Options: rc files from 27 ascender, 59 near-ascender and 53 other accounts (v2; 136 files in the earlier scan, data/cmds-summary.md): no difference in autopickup (44% / 47% / 42%), autoopen, autodig, pickup_types, showexp, hilite_pet, number_pad; autopickup_exception in 26% of ascender files, 34% to 38% of near-ascenders, 4% to 6% of others. Published rc files are a selected group.
Mechanics checked in 5.0 source:
- Autodescribe is on by default (include/optlist.h autodescribe On); getpos auto_describe prints the description after every cursor key and adds "(no travel path)" in travel mode when no path is known (getpos.c auto_describe).
- Typing a map symbol at a getpos prompt jumps to the next matching glyph scanning from just past the cursor to the lower right and then wrapping (getpos.c, the matching[] loop around lines 1040 to 1110); repeating the symbol cycles through all of them. Walls, floor, corridors and doors are skipped. `<` `>` `_` `{` and `^` all match.
- m/M o/O d/D x/X a/A and z/Z are sorted by distance from the hero (getpos.c gather_locs, cmp_coord_distu); m skips remembered unseen monsters and warning glyphs (gather_locs_interesting GLOC_MONS).
- Travel (cmd.c dotravel, dotravel_target): up to max(COLNO, ROWNO) = 80 moves per command, nopick set so nothing is picked up on the way, interrupted like a run; farlook (pager.c dolook) returns ECMD_OK, so it takes no time.
-->

The settings players publish look much alike. One exception stands out. About a quarter of ascenders’ files list items to pick up or leave behind automatically, compared with 6% of ordinary players’ files. Watch the players at the keyboard and the differences are easier to see.

**Travel.** In 1,000 turns a typical ascender opens the travel prompt about ten times. An ordinary player opens it about once. Both groups reach for `<` or `>` on six trips in ten. If the cursor lands on the wrong staircase, press the same key again.

**Farlook.** Ascenders look around three to five times as often. Try it in a crowded room. Press `;`, then `m` to find the nearest monster. Move the cursor and watch the top line change with every keystroke. Press Escape when you’ve seen enough. You haven’t spent a turn.

**Overview and naming.** Ascenders open `^O` a few times in a game and name things far more: seven in ten ascender accounts call a potion or monster something, against half of ordinary players, and the typical ascender does it ten times as often. See [Naming things](#naming).

**Swapping.** A typical ascender uses `x` four times as often as an ordinary player. See [Weapons, skills and spells](#weapons-skills-and-spells) for fighting with two weapons.

All of it is cheap to copy, and none of it needs a setting.
