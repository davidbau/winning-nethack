# Farlook (`;`) and travel (`_`) cursor keys, inferred from NAO ttyrecs

## Summary

Keystrokes are not in a ttyrec, so each cursor path was replayed through a terminal emulator and the keys that could have produced it were worked out with the getpos rules of NetHack 5.0 (`nethack-c/upstream/src/getpos.c`), picking the sequence with the fewest key changes and hjkl on ties, as specified. 7410 farlook prompts (`;`) from 194 accounts were analysed: ascended 3897 (35 accounts), near-ascended 1900 (69), other 1613 (90). Only tty-layout recordings are used (curses and unreadable sizes are skipped), and accounts over the book cohort caps are left out.

**Short answer.** Neither `;mmm` nor `;ooo` is common. About nine farlooks in ten, for ascenders and others alike, walk the cursor with hjkl/yubn and read the autodescribe text. Where a hotkey is needed, ascenders use m more than o (about 2.5 to 1) while others use them about equally; but that is mostly a late-game effect (monster crowds), and the main difference between ascenders and others is that ascenders farlook about 3 to 5 times as often per turn (pooled rate 2.8 times, ratio of account means 4.7).

Findings, strongest first:

1. **Almost everyone farlooks by walking the cursor with hjkl/yubn and reading the autodescribe line, not with the hotkeys.** Plain-key walks with no hotkey make up 90.1% of ascender farlooks, 90.5% of near-ascender and 88.2% of other farlooks (pooled counts; account medians 90.5%, 92.8%, 90.9%). Most end with Escape (85.0%, 83.0%, 75.9% of farlooks): what they read is the top-line autodescribe text. The full description (`.` or `,`) is taken on only 15.0%, 17.0%, 24.1% of farlooks, and when it is, it names an object in 1209 of 1232 cases against 22 monsters.
2. **`;mmm` versus `;ooo`.** Where a hotkey is forced by the cursor path (it cannot be explained by plain moves: a jump to a non-adjacent monster or object, or a chain of list steps), ascenders use **m/M in 1.8% of farlooks (70) and o/O in 0.7% (28)**: m is about 2.5 times as common as o. Near-ascenders: m 1.8% (34), o 1.5% (29). Other players: m 1.3% (21), o 1.7% (27). Runs of the same key: `mm` or longer 59 times for m versus 22 for o among ascenders; `mmm` or longer 18 versus `ooo` or longer 2. Per 1,000 observed turns (pooled) ascenders use m/M in 0.079 farlooks and o/O in 0.032; near-ascenders 0.033 and 0.044; others 0.022 and 0.022.

3. **The difference between ascenders and others is how often they farlook, not which keys they use.** Ascenders farlook 4.7 times as often per 1,000 observed turns as other players (ratio of account means, 90% interval 2.5 to 7.4); their hotkey share per farlook is the same as the others' (any list hotkey, forced: 2.8% ascended, 3.7% near, 3.5% other). Because they farlook so much more, they use m (ratio of account-mean rates 7.3, 90% interval 3.2 to 18.9) and o (2.6, 0.8 to 6.9) more often per 1,000 turns, but the o interval includes 1. Against near-ascenders the ratios are 2.9 for any farlook, 5.5 for m and 1.3 for o (the o interval, 0.4 to 3.2, includes 1).

4. **m versus o depends on how far into the game the farlook happens, more than on who the player is.** Before turn 3,000 o is the commoner hotkey (ordinary players 15 o versus 1 m of 635 farlooks; near 11 versus 4 of 430). From turn 10,000 on m is: ascended 69 m versus 25 o of 3520 farlooks, near 26 versus 6 of 935. Ascender farlooks are mostly late (3520 of 3897 at turn 10,000 or later), other players' mostly early (only 120 of 1613), so the pooled m-over-o excess for ascenders is mostly a stage-of-game effect, shared with near-ascenders at the same stage (a plausible cause is crowds of monsters late in the game, which I did not test).

5. **Hotkeys are used by a minority of accounts; forced m is commoner among ascender accounts, forced o is not.** Among accounts with at least 20 farlooks, 15 of 25 ascenders ever have a forced m/M and 10 of 25 a forced o/O (near-ascenders 7 of 22 and 11 of 22; others 9 of 21 and 9 of 21).

**Explained share.** Of farlook paths with at least one cursor move, 99.6% (ascended), 99.6% (near), 99.5% (other) are explained completely (every move matched by one key, or by two keys in one ttyrec record); 99.3%, 99.1%, 99.2% with single keys only. Unexplained steps are 25 of 18179 (ascended), 66 of 8711 (near), 7 of 7616 (other). Travel (`_`) is explained less well: 92.4%, 91.9%, 95.7% of paths, with 88.4%, 87.8%, 91.1% single-key only.

**The main limit is that this is inference, not observation.** A plain step onto an adjacent monster or object is the same cursor move as `m` or `o` when that thing is the next one in the list, and the specified tie rule calls it `hjkl`. The numbers above are therefore close to lower bounds (a hotkey is counted only when the path needs one). The opposite rule, counting a hotkey whenever the path allows one at the same number of key changes, gives m/M in 28%, 29%, 23% and o/O in 12%, 17%, 18% of farlooks (ascended, near, other); the truth lies between. Both rules give o/O fewer uses than m/M for ascenders (m to o ratio 2.5 under the specified rule, 2.4 under the opposite one) and in both of them other players have the lowest m share. Other caveats are in the last section.

## Sample

| | ascended | near | other |
|---|---|---|---|
| tty pieces scanned | 371 | 213 | 243 |
| games | 164 | 194 | 243 |
| accounts (after cohort caps) | 70 | 118 | 141 |
| observed turns | 887,302 | 693,154 | 1,016,920 |
| farlook prompts (select or escape) | 3,897 | 1,900 | 1,613 |
| accounts with a farlook | 35 | 69 | 90 |
| farlooks with at least one cursor move | 3,728 | 1,837 | 1,524 |
|   of which explained completely | 3,714 | 1,829 | 1,517 |
|   of which explained with single keys only | 3,702 | 1,821 | 1,512 |
| farlook cursor moves (steps) | 18,179 | 8,711 | 7,616 |
|   steps no key explains | 25 | 66 | 7 |
|   steps explained by two keys in one record | 18 | 29 | 6 |
| travel prompts (confirmed or escaped) | 9,949 | 3,607 | 2,665 |
| travel with at least one cursor move | 8,092 | 3,093 | 2,246 |
|   explained completely | 7,476 | 2,842 | 2,149 |
|   explained with single keys only | 7,156 | 2,715 | 2,047 |

The labels file of the cmds scan has 637 ascended, 555 near and 700 other pieces. Only tty-layout pieces of at least 24 rows can be replayed (415, 431, 515); curses pieces (137, 92, 146) and unreadable or small sizes (85, 32, 39) are skipped, so the ascender sample leaves out about a third of the pieces. Accounts over the cohort caps (more than 100 games of 1,000+ turns or more than 500 of 100+ turns) are then dropped, as in the pace scan, which leaves the piece counts above. Pieces start anywhere in a game; there is no restriction to recordings from the start. Of the accounts with at least 3,000 observed turns, 86%, 72% and 74% have at least one farlook ( 29, 50, 90 accounts); autodescribe text is on screen in 99% of the farlooks that move the cursor.

## Method

- `tools/farlook_keys_scan.py` replays every piece through `pyte` (VT100 emulator, full replay of each piece; DEC line-drawing bytes are translated first, otherwise walls look like monster letters). It starts an episode at a record whose top line begins "Pick a monster, object or location." (`;`), "Please move the cursor to a monster, object or location" (`/`) or "Where do you want to travel to?" (`_`), stores the map at that moment (characters and colours), and logs the cursor cell and the top line after each record that moves the cursor inside the map. An episode ends when the top line becomes a description line (glyph then eight spaces: a selection), when it is cleared (Escape), or for travel when the turn counter moves (hero started walking). One key normally gives one record that moves the cursor (verified on examples; a key often gives two or three records, only the first moves the cursor).
- First-use tip pop-ups put the cursor on their text, so episodes that show one are dropped. For travel the tail where the hero starts moving is cut. Farlook starts on the hero in 99.7% of episodes (11,765 of 11,804 with a known start), which also checks the hero-position tracking.
- `tools/farlook_keys_infer.py` rebuilds the gather lists exactly as `gather_locs` does: lists are built on the first use of a key class within the getpos call and sorted by Chebyshev distance from the hero, then y, then x; index 0 is the hero. `m M o O d D x X a A z Z` each advance or retreat their own index (kept between uses, whatever else happens in between); `@` resets all indices; `hjklyubn` move 1 and `HJKLYUBN` 8 cells with the C truncation at the map edge; `< > _ { ^ \` jump to the next such symbol in row-major order after the cursor (wrapping). Keys the main loop checks first (`. , ; :` select, `# $ " ! ? * @`) are not cursor moves except `@`.
- Cell classes from the screen (the C code uses glyphs, the recording has characters and colours): monster = ASCII letter or `@ & ' ; :` (not `I`); object = `) [ ( % ? / = ! * " $` and `+` in a non-brown colour (boulders and `0` excluded from `o` as in C); door/doorway = `+`, `▒` or an open-door wall character in brown, or a floor dot flanked by walls on both sides (this covers doorways, not broken-wall cases); interesting (`a`/`z`) = anything not blank, wall, floor dot, corridor or water that is not a door; `x`/`X` (unexplored-adjacent locations) is **not modelled** (the screen cannot tell unexplored from seen stone): its list holds only the hero, so a real `x` press shows up as an unexplained step (the share of unexplained steps, given above, bounds how often that happens).
- Dynamic program over the observed cells: a state is the vector of the six list indices plus the previous key; a step costs (unexplained, two-key merge, key change, non-plain key). The first term and the second are minimised first, so every move that one key explains stays single-key; then fewest key changes; then fewest hotkeys (variant "a", the specified rule: hjkl in a tie). Variant "b" prefers hotkeys in the last tie and is the upper bound shown above. A step with no single-key explanation is tried as two keys in one record, then marked unexplained.
- Statistics: per account first (accounts over the caps removed), then medians and means across accounts; pooled counts are given too. Rates are per 1,000 observed turns (T: in the status line, monotone within +3,000, end-of-game disclosure cut), accounts with at least 3,000 observed turns; shares need at least 5 farlooks per account. Intervals are 90% account-resampling bootstrap (300 to 400 draws). Because the median account uses a hotkey in none of its farlooks, account medians of m and o shares are 0.0 for all groups and the pooled share and account mean are more informative; both are shown.

## Farlook (`;`): first key and key use, per farlook

Denominator: farlook prompts that ended by selection or Escape (including those with no cursor move). Account columns: mean and median across accounts with at least 5 farlooks, number of accounts. Variant a (hjkl in a tie; hotkeys only when the path needs them).

### First key

| | ascended | near | other |
|---|---|---|---|
| selects at the first cell (;. at once) | 0.9% (34/3897); mean 3.7%, median 0.0%, 31 accts | 0.8% (15/1900); mean 0.8%, median 0.0%, 46 accts | 0.9% (15/1613); mean 1.4%, median 0.0%, 67 accts |
| ends at once with no cursor move (escape) | 3.5% (135/3897); mean 3.1%, median 0.5%, 31 accts | 2.5% (48/1900); mean 2.1%, median 0.0%, 46 accts | 4.6% (74/1613); mean 6.6%, median 0.9%, 67 accts |
| first key m | 0.8% (33/3897); mean 1.2%, median 0.0%, 31 accts | 0.7% (13/1900); mean 0.7%, median 0.0%, 46 accts | 0.4% (6/1613); mean 0.2%, median 0.0%, 67 accts |
| first key M | 0.0% (1/3897); mean 0.0%, median 0.0%, 31 accts | 0.4% (8/1900); mean 0.9%, median 0.0%, 46 accts | 0.1% (2/1613); mean 0.1%, median 0.0%, 67 accts |
| first key o | 0.5% (21/3897); mean 0.4%, median 0.0%, 31 accts | 0.6% (12/1900); mean 0.2%, median 0.0%, 46 accts | 0.3% (5/1613); mean 0.3%, median 0.0%, 67 accts |
| first key O | 0.0% (0/3897); mean 0.0%, median 0.0%, 31 accts | 0.0% (0/1900); mean 0.0%, median 0.0%, 46 accts | 0.0% (0/1613); mean 0.0%, median 0.0%, 67 accts |
| first key d or D | 0.0% (0/3897); mean 0.0%, median 0.0%, 31 accts | 0.0% (0/1900); mean 0.0%, median 0.0%, 46 accts | 0.0% (0/1613); mean 0.0%, median 0.0%, 67 accts |
| first key x or X | 0.0% (0/3897); mean 0.0%, median 0.0%, 31 accts | 0.0% (0/1900); mean 0.0%, median 0.0%, 46 accts | 0.0% (0/1613); mean 0.0%, median 0.0%, 67 accts |
| first key a or A | 0.3% (10/3897); mean 0.1%, median 0.0%, 31 accts | 0.3% (5/1900); mean 0.1%, median 0.0%, 46 accts | 0.2% (4/1613); mean 0.3%, median 0.0%, 67 accts |
| first key plain direction (hjklyubn) | 92.1% (3589/3897); mean 89.8%, median 92.4%, 31 accts | 93.1% (1768/1900); mean 92.9%, median 96.0%, 46 accts | 91.8% (1481/1613); mean 89.8%, median 93.3%, 67 accts |
| first key 8-step (HJKLYUBN) | 1.8% (69/3897); mean 1.7%, median 0.0%, 31 accts | 1.5% (28/1900); mean 2.2%, median 0.0%, 46 accts | 1.5% (24/1613); mean 1.2%, median 0.0%, 67 accts |
| first key @ or a symbol key (< > _ { ^ \) | 0.1% (4/3897); mean 0.0%, median 0.0%, 31 accts | 0.1% (2/1900); mean 0.1%, median 0.0%, 46 accts | 0.1% (1/1613); mean 0.1%, median 0.0%, 67 accts |
| first key unexplained | 0.0% (1/3897); mean 0.1%, median 0.0%, 31 accts | 0.1% (1/1900); mean 0.0%, median 0.0%, 46 accts | 0.1% (1/1613); mean 0.1%, median 0.0%, 67 accts |

"Selects at the first cell" is `;` followed at once by `.` or `,`: the game describes the hero's own square (or, if the hero is not shown there, what is shown). "Ends at once with no cursor move" is `;` then Escape, or then a key that does not move the cursor (for instance `m` when no monster is shown, which leaves the cursor on the hero), then Escape; the two cannot be told apart.

### Key use anywhere in the farlook

| | ascended | near | other |
|---|---|---|---|
| uses m (any m) | 1.6% (63/3897); mean 1.6%, median 0.7%, 31 accts | 1.4% (26/1900); mean 1.3%, median 0.0%, 46 accts | 0.7% (12/1613); mean 0.7%, median 0.0%, 67 accts |
| uses M | 0.3% (13/3897); mean 0.4%, median 0.0%, 31 accts | 0.6% (12/1900); mean 1.4%, median 0.0%, 46 accts | 0.6% (9/1613); mean 0.3%, median 0.0%, 67 accts |
| uses m or M | 1.8% (70/3897); mean 1.6%, median 0.7%, 31 accts | 1.8% (34/1900); mean 2.6%, median 0.0%, 46 accts | 1.3% (21/1613); mean 1.0%, median 0.0%, 67 accts |
| uses o | 0.7% (26/3897); mean 1.0%, median 0.0%, 31 accts | 1.5% (29/1900); mean 0.9%, median 0.0%, 46 accts | 1.5% (24/1613); mean 1.0%, median 0.0%, 67 accts |
| uses O | 0.1% (2/3897); mean 0.1%, median 0.0%, 31 accts | 0.0% (0/1900); mean 0.0%, median 0.0%, 46 accts | 0.2% (4/1613); mean 0.2%, median 0.0%, 67 accts |
| uses o or O | 0.7% (28/3897); mean 1.1%, median 0.0%, 31 accts | 1.5% (29/1900); mean 0.9%, median 0.0%, 46 accts | 1.7% (27/1613); mean 1.2%, median 0.0%, 67 accts |
| uses d or D | 0.0% (0/3897); mean 0.0%, median 0.0%, 31 accts | 0.1% (2/1900); mean 0.3%, median 0.0%, 46 accts | 0.1% (1/1613); mean 0.1%, median 0.0%, 67 accts |
| uses x or X | 0.0% (1/3897); mean 0.0%, median 0.0%, 31 accts | 0.1% (1/1900); mean 0.0%, median 0.0%, 46 accts | 0.1% (2/1613); mean 0.1%, median 0.0%, 67 accts |
| uses a or A | 0.3% (12/3897); mean 0.1%, median 0.0%, 31 accts | 0.4% (7/1900); mean 0.1%, median 0.0%, 46 accts | 0.7% (11/1613); mean 0.5%, median 0.0%, 67 accts |
| uses < > _ { ^ or @ | 0.4% (16/3897); mean 0.3%, median 0.0%, 31 accts | 0.7% (13/1900); mean 1.7%, median 0.0%, 46 accts | 0.9% (14/1613); mean 0.9%, median 0.0%, 67 accts |
| uses any list hotkey (m M o O d D x X a A z Z) | 2.8% (108/3897); mean 2.8%, median 1.6%, 31 accts | 3.7% (70/1900); mean 3.8%, median 0.7%, 46 accts | 3.5% (57/1613); mean 2.7%, median 0.0%, 67 accts |
| uses any hotkey or jump key (list keys, < > _ { ^ \, @) | 3.2% (124/3897); mean 3.1%, median 2.0%, 31 accts | 4.1% (77/1900); mean 4.8%, median 2.0%, 46 accts | 4.1% (66/1613); mean 3.6%, median 0.0%, 67 accts |
| uses an 8-step key (HJKLYUBN) | 2.6% (103/3897); mean 2.1%, median 0.0%, 31 accts | 2.6% (49/1900); mean 3.8%, median 0.0%, 46 accts | 2.2% (36/1613); mean 2.1%, median 0.0%, 67 accts |
| pure plain-key walk (hjklyubn only, >=1 move) | 90.1% (3510/3897); mean 88.2%, median 90.5%, 31 accts | 90.5% (1720/1900); mean 89.6%, median 92.8%, 46 accts | 88.2% (1423/1613); mean 86.5%, median 90.9%, 67 accts |
| two or more moves, all one key class m | 0.5% (20/3897); mean 0.7%, median 0.0%, 31 accts | 0.4% (7/1900); mean 0.3%, median 0.0%, 46 accts | 0.2% (4/1613); mean 0.2%, median 0.0%, 67 accts |
| two or more moves, all one key class o | 0.3% (12/3897); mean 0.3%, median 0.0%, 31 accts | 0.2% (4/1900); mean 0.1%, median 0.0%, 46 accts | 0.0% (0/1613); mean 0.0%, median 0.0%, 67 accts |
| has a run mm or longer | 1.5% (59/3897); mean 1.4%, median 0.0%, 31 accts | 1.1% (20/1900); mean 0.8%, median 0.0%, 46 accts | 0.6% (9/1613); mean 0.6%, median 0.0%, 67 accts |
| has a run oo or longer | 0.6% (22/3897); mean 0.4%, median 0.0%, 31 accts | 1.3% (25/1900); mean 0.6%, median 0.0%, 46 accts | 1.2% (20/1613); mean 0.9%, median 0.0%, 67 accts |
| has a run mmm or longer | 0.5% (18/3897); mean 0.3%, median 0.0%, 31 accts | 0.2% (4/1900); mean 0.1%, median 0.0%, 46 accts | 0.3% (5/1613); mean 0.1%, median 0.0%, 67 accts |
| has a run ooo or longer | 0.1% (2/3897); mean 0.0%, median 0.0%, 31 accts | 0.5% (10/1900); mean 0.3%, median 0.0%, 46 accts | 0.3% (5/1613); mean 0.3%, median 0.0%, 67 accts |

### Same, variant b (a hotkey whenever the path allows one at equal key changes; upper bound)

| | ascended | near | other |
|---|---|---|---|
| first key m | 18.7% (727/3897) | 18.4% (350/1900) | 14.7% (237/1613) |
| first key o | 9.1% (353/3897) | 11.3% (215/1900) | 9.7% (157/1613) |
| uses m or M | 27.8% (1085/3897) | 29.1% (552/1900) | 23.5% (379/1613) |
| uses o or O | 11.8% (461/3897) | 17.2% (326/1900) | 18.0% (290/1613) |
| uses any list hotkey (m M o O d D x X a A z Z) | 42.1% (1642/3897) | 48.2% (915/1900) | 45.2% (729/1613) |
| has a run mmm or longer | 0.5% (20/3897) | 0.3% (5/1900) | 0.4% (6/1613) |
| has a run ooo or longer | 0.2% (7/3897) | 0.8% (15/1900) | 0.6% (9/1613) |

Variant b counts a hotkey whenever it ties with plain moves, for instance a step onto an adjacent monster that is the nearest in the list. It cannot be taken as a measurement of hotkey use; it shows how much of the answer is left open by the tie rule.

### Explained-share check: restrict to farlooks with no unexplained step

| | ascended | near | other |
|---|---|---|---|
| uses m or M | 1.8% (70/3883) | 1.6% (31/1892) | 1.3% (21/1606) |
| uses o or O | 0.7% (27/3883) | 1.5% (28/1892) | 1.6% (26/1606) |
| uses any list hotkey (m M o O d D x X a A z Z) | 2.8% (107/3883) | 3.5% (66/1892) | 3.5% (56/1606) |
| first key m | 0.8% (33/3883) | 0.7% (13/1892) | 0.4% (6/1606) |
| first key o | 0.5% (21/3883) | 0.6% (12/1892) | 0.3% (5/1606) |
| pure plain-key walk (hjklyubn only, >=1 move) | 90.3% (3505/3883) | 90.9% (1719/1892) | 88.5% (1422/1606) |

## Farlook rates per 1,000 observed turns

Accounts with at least 3,000 observed turns (counts in the last column are pooled farlooks). Account median is usually 0 for the hotkey rows, so pooled rate and account mean are shown beside it.

### Rates (variant a)

| | ascended | near | other |
|---|---|---|---|
| any farlook (select or escape) | 4.315 pooled (n=3897); account mean 7.764, median 2.763, 29 accts | 2.467 pooled (n=1900); account mean 2.665, median 0.936, 50 accts | 1.522 pooled (n=1613); account mean 1.669, median 0.592, 90 accts |
| farlook with >=1 cursor move | 4.124 pooled (n=3728); account mean 7.515, median 2.726, 29 accts | 2.392 pooled (n=1837); account mean 2.595, median 0.873, 50 accts | 1.441 pooled (n=1524); account mean 1.585, median 0.551, 90 accts |
| uses m or M | 0.079 pooled (n=70); account mean 0.167, median 0.000, 29 accts | 0.033 pooled (n=34); account mean 0.030, median 0.000, 50 accts | 0.022 pooled (n=21); account mean 0.023, median 0.000, 90 accts |
| uses m | 0.071 pooled (n=63); account mean 0.156, median 0.000, 29 accts | 0.029 pooled (n=26); account mean 0.028, median 0.000, 50 accts | 0.013 pooled (n=12); account mean 0.011, median 0.000, 90 accts |
| uses o or O | 0.032 pooled (n=28); account mean 0.051, median 0.000, 29 accts | 0.044 pooled (n=29); account mean 0.039, median 0.000, 50 accts | 0.022 pooled (n=27); account mean 0.019, median 0.000, 90 accts |
| uses o | 0.030 pooled (n=26); account mean 0.044, median 0.000, 29 accts | 0.044 pooled (n=29); account mean 0.039, median 0.000, 50 accts | 0.019 pooled (n=24); account mean 0.017, median 0.000, 90 accts |
| uses d or D | 0.000 pooled (n=0); account mean 0.000, median 0.000, 29 accts | 0.002 pooled (n=2); account mean 0.000, median 0.000, 50 accts | 0.001 pooled (n=1); account mean 0.002, median 0.000, 90 accts |
| uses a or A | 0.014 pooled (n=12); account mean 0.024, median 0.000, 29 accts | 0.010 pooled (n=7); account mean 0.006, median 0.000, 50 accts | 0.011 pooled (n=11); account mean 0.011, median 0.000, 90 accts |
| uses any list hotkey (m M o O d D x X a A z Z) | 0.123 pooled (n=108); account mean 0.239, median 0.018, 29 accts | 0.087 pooled (n=70); account mean 0.073, median 0.000, 50 accts | 0.054 pooled (n=57); account mean 0.054, median 0.000, 90 accts |
| pure plain-key walk (hjklyubn only, >=1 move) | 3.885 pooled (n=3510); account mean 7.028, median 2.726, 29 accts | 2.247 pooled (n=1720); account mean 2.436, median 0.844, 50 accts | 1.345 pooled (n=1423); account mean 1.489, median 0.428, 90 accts |
| has a run mmm or longer | 0.021 pooled (n=18); account mean 0.057, median 0.000, 29 accts | 0.007 pooled (n=4); account mean 0.002, median 0.000, 50 accts | 0.005 pooled (n=5); account mean 0.004, median 0.000, 90 accts |
| has a run ooo or longer | 0.002 pooled (n=2); account mean 0.001, median 0.000, 29 accts | 0.016 pooled (n=10); account mean 0.012, median 0.000, 50 accts | 0.004 pooled (n=5); account mean 0.004, median 0.000, 90 accts |
| selects at the first cell (;. at once) | 0.038 pooled (n=34); account mean 0.062, median 0.000, 29 accts | 0.021 pooled (n=15); account mean 0.023, median 0.000, 50 accts | 0.015 pooled (n=15); account mean 0.012, median 0.000, 90 accts |

### Ratios, ascended over other and over near (ratio of account-mean rates, 90% bootstrap interval)

| statistic | variant | ascended / other | ascended / near |
|---|---|---|---|
| uses m or M | a | 7.3 (3.2 to 18.9) | 5.5 (2.2 to 20.0) |
| uses o or O | a | 2.6 (0.8 to 6.9) | 1.3 (0.4 to 3.2) |
| any farlook (select or escape) | a | 4.7 (2.5 to 7.4) | 2.9 (1.6 to 5.2) |
| uses any list hotkey (m M o O d D x X a A z Z) | a | 4.5 (2.0 to 8.3) | 3.3 (1.6 to 6.6) |
| uses m or M | b | 5.4 (3.2 to 8.9) | 2.9 (1.6 to 4.7) |
| uses o or O | b | 2.6 (1.2 to 5.9) | 1.7 (0.8 to 3.3) |
| any farlook (select or escape) | b | 4.7 (2.5 to 7.1) | 2.9 (1.7 to 4.7) |
| uses any list hotkey (m M o O d D x X a A z Z) | b | 4.1 (2.3 to 6.5) | 2.4 (1.3 to 4.2) |

Uncapped cohort (all accounts, for comparison): pooled rates per 1,000 turns of forced m/M, o/O and any farlook, ascended / near / other: m 0.075 / 0.021 / 0.012; o 0.030 / 0.041 / 0.027; farlook 4.04 / 2.11 / 1.55 (82 / 162 / 189 accounts).

## Run length of the same hotkey (pooled counts of maximal runs inside a farlook)

| key | group | runs of length 1 | 2 | 3 | 4 | 5 | 6+ | accounts |
|---|---|---|---|---|---|---|---|---|
| m | ascended | 8 | 41 | 15 | 2 | 0 | 1 | 16 |
| m | near | 10 | 16 | 4 | 0 | 0 | 0 | 11 |
| m | other | 4 | 4 | 4 | 1 | 0 | 0 | 7 |
| o | ascended | 5 | 20 | 1 | 1 | 0 | 0 | 10 |
| o | near | 5 | 16 | 9 | 1 | 0 | 0 | 12 |
| o | other | 5 | 16 | 4 | 1 | 0 | 0 | 12 |
| M | ascended | 0 | 12 | 0 | 0 | 1 | 0 | 7 |
| M | near | 4 | 9 | 0 | 0 | 0 | 0 | 9 |
| M | other | 7 | 4 | 1 | 0 | 0 | 0 | 7 |
| O | ascended | 1 | 0 | 0 | 1 | 0 | 0 | 2 |
| O | near | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| O | other | 1 | 2 | 0 | 0 | 1 | 0 | 4 |
| a | ascended | 0 | 9 | 2 | 1 | 0 | 0 | 5 |
| a | near | 1 | 6 | 0 | 0 | 0 | 0 | 5 |
| a | other | 3 | 6 | 3 | 0 | 0 | 0 | 9 |

A run of length 1 means a single m between other keys. Runs of exactly 2 dominate for m and o in every group, which is what a path of two jumps needs in order to be forced; longer runs are rare.

## By role (ascended vs other)

Unit: accounts with at least 5 farlooks in that role; shares are account medians (0.0 means the median account uses none), pooled share in brackets.

| role | ascended farlooks (accts) | m/M | o/O | any list hotkey | other farlooks (accts) | m/M | o/O |
|---|---|---|---|---|---|---|---|
| Arc | 342 (5) | 1.8% [2.6%] | 0.0% [0.9%] | 3.0% | 105 (9) | 0.0% [1.0%] | 0.0% [2.9%] |
| Bar | 77 (3) | 0.0% [0.0%] | 0.0% [1.3%] | 0.0% | 103 (10) | 0.0% [1.0%] | 0.0% [4.9%] |
| Cav | 10 (1) | 0.0% [0.0%] | 0.0% [0.0%] | 0.0% | 0 (0) | - [-] | - [-] |
| Hea | 67 (3) | 1.6% [1.5%] | 0.0% [0.0%] | 1.6% | 27 (4) | 0.0% [3.7%] | 0.0% [0.0%] |
| Kni | 187 (3) | 2.0% [1.6%] | 0.0% [0.5%] | 3.0% | 48 (2) | 0.0% [0.0%] | 2.5% [4.2%] |
| Mon | 284 (3) | 4.3% [3.2%] | 0.0% [0.4%] | 5.4% | 65 (3) | 0.0% [0.0%] | 0.9% [1.5%] |
| Pri | 290 (5) | 0.0% [1.4%] | 0.0% [0.0%] | 0.0% | 30 (6) | 0.0% [0.0%] | 0.0% [0.0%] |
| Ran | 492 (3) | 1.1% [2.0%] | 1.3% [2.4%] | 2.7% | 44 (3) | 0.0% [0.0%] | 0.0% [0.0%] |
| Rog | 337 (5) | 2.3% [2.7%] | 0.0% [0.3%] | 2.8% | 89 (7) | 0.0% [1.1%] | 0.0% [1.1%] |
| Sam | 192 (3) | 0.0% [0.0%] | 0.5% [0.5%] | 0.5% | 63 (2) | 0.0% [0.0%] | 0.9% [1.6%] |
| Tou | 429 (5) | 0.8% [1.4%] | 0.0% [0.2%] | 0.8% | 59 (7) | 0.0% [0.0%] | 0.0% [0.0%] |
| Val | 378 (6) | 0.0% [1.3%] | 0.0% [0.8%] | 2.0% | 291 (21) | 0.0% [1.0%] | 0.0% [1.4%] |
| Wiz | 812 (13) | 1.5% [1.7%] | 0.0% [0.5%] | 1.6% | 689 (28) | 0.0% [2.0%] | 0.0% [1.5%] |

Among the 10 roles with at least 100 ascender farlooks, the pooled m/M share runs from 0.0% (Sam, 192 farlooks) to 3.2% (Mon, 284); no role has more than 5 ascender accounts and most have 3, so there is not enough data to say roles differ (ascender m/M exceeds o/O in 8 of those 10 roles).

## By stage of the game (pooled forced use per farlook; T = turn counter at the prompt)

| turns | group | farlooks | m/M | o/O | any list hotkey |
|---|---|---|---|---|---|
| T<3000 | ascended | 166 | 1 (0.6%) | 1 (0.6%) | 3 (1.8%) |
| T<3000 | near | 430 | 4 (0.9%) | 11 (2.6%) | 16 (3.7%) |
| T<3000 | other | 635 | 1 (0.2%) | 15 (2.4%) | 20 (3.1%) |
| 3000-10000 | ascended | 211 | 0 (0.0%) | 2 (0.9%) | 3 (1.4%) |
| 3000-10000 | near | 535 | 4 (0.7%) | 12 (2.2%) | 19 (3.6%) |
| 3000-10000 | other | 858 | 17 (2.0%) | 9 (1.0%) | 29 (3.4%) |
| 10000+ | ascended | 3520 | 69 (2.0%) | 25 (0.7%) | 102 (2.9%) |
| 10000+ | near | 935 | 26 (2.8%) | 6 (0.6%) | 35 (3.7%) |
| 10000+ | other | 120 | 3 (2.5%) | 3 (2.5%) | 8 (6.7%) |

## Travel (`_`)

Same machinery (starting cell = where the cursor appears, which is the last travel destination, not necessarily the hero). The tail that follows the hero after confirmation is cut with a heuristic, so travel is less well explained than farlook.

| | ascended | near | other |
|---|---|---|---|
| moves the cursor at all | 81.3% (8092/9949); mean 83.6%, 29 accts | 85.7% (3093/3607); mean 84.7%, 35 accts | 84.3% (2246/2665); mean 85.8%, 44 accts |
| first key < | 38.3% (3809/9949); mean 48.0%, 29 accts | 30.0% (1081/3607); mean 32.3%, 35 accts | 22.7% (604/2665); mean 24.2%, 44 accts |
| first key > | 25.2% (2505/9949); mean 15.3%, 29 accts | 31.9% (1152/3607); mean 30.0%, 35 accts | 33.4% (890/2665); mean 34.0%, 44 accts |
| first key _ | 2.1% (211/9949); mean 1.8%, 29 accts | 3.0% (107/3607); mean 3.7%, 35 accts | 5.7% (153/2665); mean 7.5%, 44 accts |
| first key m or M | 0.4% (35/9949); mean 1.2%, 29 accts | 0.1% (4/3607); mean 0.1%, 35 accts | 0.0% (1/2665); mean 0.0%, 44 accts |
| first key o or O | 1.7% (168/9949); mean 1.4%, 29 accts | 1.4% (50/3607); mean 1.5%, 35 accts | 0.8% (22/2665); mean 1.1%, 44 accts |
| first key d or D | 0.1% (8/9949); mean 0.1%, 29 accts | 0.1% (3/3607); mean 0.1%, 35 accts | 0.5% (12/2665); mean 0.6%, 44 accts |
| first key a or A | 5.3% (524/9949); mean 5.6%, 29 accts | 4.0% (144/3607); mean 3.8%, 35 accts | 6.2% (165/2665); mean 5.5%, 44 accts |
| first key @ | 0.7% (72/9949); mean 2.9%, 29 accts | 0.5% (17/3607); mean 0.7%, 35 accts | 0.4% (11/2665); mean 0.6%, 44 accts |
| first key plain direction | 1.3% (133/9949); mean 1.3%, 29 accts | 7.4% (267/3607); mean 6.1%, 35 accts | 7.0% (187/2665); mean 6.0%, 44 accts |
| first key 8-step | 1.5% (148/9949); mean 1.3%, 29 accts | 2.5% (89/3607); mean 1.8%, 35 accts | 5.0% (133/2665); mean 4.4%, 44 accts |
| uses m or M | 0.5% (54/9949); mean 2.7%, 29 accts | 0.2% (9/3607); mean 0.3%, 35 accts | 0.2% (4/2665); mean 0.2%, 44 accts |
| uses o or O | 2.1% (205/9949); mean 2.3%, 29 accts | 1.9% (70/3607); mean 1.9%, 35 accts | 1.0% (27/2665); mean 1.5%, 44 accts |
| uses d or D | 0.4% (36/9949); mean 0.4%, 29 accts | 0.4% (16/3607); mean 0.3%, 35 accts | 0.5% (14/2665); mean 0.7%, 44 accts |
| uses a or A | 5.5% (550/9949); mean 5.8%, 29 accts | 4.1% (149/3607); mean 3.8%, 35 accts | 6.6% (176/2665); mean 6.1%, 44 accts |
| uses < or > | 64.2% (6388/9949); mean 66.2%, 29 accts | 62.6% (2257/3607); mean 63.0%, 35 accts | 57.2% (1524/2665); mean 59.4%, 44 accts |
| uses _ | 2.4% (240/9949); mean 1.9%, 29 accts | 3.3% (118/3607); mean 4.0%, 35 accts | 6.2% (164/2665); mean 7.8%, 44 accts |
| uses any list hotkey (m M o O d D x X a A z Z) | 8.4% (837/9949); mean 11.0%, 29 accts | 6.6% (238/3607); mean 6.2%, 35 accts | 8.2% (218/2665); mean 8.2%, 44 accts |
| pure plain-key walk (hjklyubn only, >=1 move) | 0.9% (88/9949); mean 1.0%, 29 accts | 6.1% (220/3607); mean 5.4%, 35 accts | 6.3% (167/2665); mean 5.6%, 44 accts |
| uses an 8-step key (HJKLYUBN) | 2.4% (241/9949); mean 4.1%, 29 accts | 4.0% (145/3607); mean 2.9%, 35 accts | 6.0% (160/2665); mean 5.0%, 44 accts |

Per 1,000 observed turns:

| | ascended | near | other |
|---|---|---|---|
| any travel prompt (confirmed or escaped) | 11.215 pooled (n=9949); mean 14.399, median 10.012 | 4.691 pooled (n=3607); mean 4.298, median 0.867 | 2.733 pooled (n=2665); mean 2.360, median 0.556 |
| uses m or M | 0.051 pooled (n=54); mean 0.091, median 0.000 | 0.010 pooled (n=9); mean 0.018, median 0.000 | 0.004 pooled (n=4); mean 0.003, median 0.000 |
| uses o or O | 0.226 pooled (n=205); mean 0.294, median 0.130 | 0.087 pooled (n=70); mean 0.069, median 0.000 | 0.027 pooled (n=27); mean 0.032, median 0.000 |
| uses < or > | 7.177 pooled (n=6388); mean 9.144, median 6.780 | 3.127 pooled (n=2257); mean 2.792, median 0.246 | 1.564 pooled (n=1524); mean 1.329, median 0.310 |
| uses _ | 0.275 pooled (n=240); mean 0.245, median 0.000 | 0.172 pooled (n=118); mean 0.192, median 0.000 | 0.168 pooled (n=164); mean 0.185, median 0.000 |

Travel is dominated by `<` and `>`: one of them is used in 64%, 63%, 57% of travel prompts (ascended, near, other). `<` is the first key in 38% of ascender prompts against 23% for others and `>` in 25% against 33%; I did not look for the reason. `_` first is rare (2.1%, 3.0%, 5.7%). m and o are rare in travel too (forced m/M in 0.5%, o/O in 2.1% of ascender prompts); `a` (anything interesting) is the commonest list key there (5.5% of ascender prompts). Plain-key travel paths are 0.9% of ascender prompts and 6.1%, 6.3% of the others. Travel prompts per 1,000 observed turns, account median: 10.0 (ascended), 0.9 (near), 0.6 (other); pooled 11.2, 4.7, 2.7 (the earlier cmds scan found 13.3, 3.0, 1.7).

## Validation

Where the player has autodescribe on (it shows the name of whatever is under the cursor after every key), each step has an independent description of the cell it landed on. Classified into monster / object / terrain by the text (articles and counts mark objects; a fixed list of terrain names marks terrain; the rest are monsters), landing cells by inferred key (single-key steps only):

| inferred key | monster | object | terrain | share on the expected class |
|---|---|---|---|---|
| m | 220 | 7 | 0 | 96.9% |
| M | 59 | 6 | 0 | 90.8% |
| o | 0 | 167 | 0 | 100.0% |
| O | 0 | 15 | 0 | 100.0% |
| d | 0 | 2 | 1 | 33.3% |
| a | 26 | 25 | 13 | - |
| A | 1 | 1 | 1 | - |
| plain | 8800 | 6208 | 18115 | - |
| big | 37 | 7 | 455 | - |

m/M steps land on a monster in 279 of 292 (95.5%) and o/O steps on an object in 182 of 182 (100.0%). The misses are mostly statues, which tty draws as the monster letter. This validates the gather lists and the key model (an m-step lands on something the game calls a monster, o on an object), not the tie choice. For contrast, plain steps land on monsters in 26.6% and on objects in 18.7% of cases, so the m/o agreement is not an artefact of the map. That share is high because many plain steps are the cursor walking over a crowd, and some of them may be `m` presses that look like a one-cell move (the tie rule).

Final description of selections (`.` or `,`) by the last hotkey used (monster/object/terrain by the text): plain only -> obj: 1182; plain only -> mon: 22; o -> obj: 11; m -> obj: 10; M -> obj: 3; a -> obj: 2; plain only -> terr: 1; d -> obj: 1.

## Hand-checked examples (ascender recordings)

Map crops are the screen at the prompt (rows and columns converted to map coordinates, x = screen column + 1, y = screen row - 1).

**mmm.** Three `m` presses in a crowd of monsters: the three cells visited are the three nearest monsters in distance-then-y-then-x order (Angel of Moloch above-right, soldier ant right, giant ant below-right of the hero). Plain keys for the same cells (`u j j`) need one more key change, so `m m m` is chosen.

```
Chickenmagic-1791666111.ttyrec (ascended, Chickenmagic, Kni), episode 84, turn 37482: farlook ended by esc; hero at map (22,11)
inferred keys: m m m
  step 0  cell (22,11)  key (start) top line: Pick a monster, object or location.
  step 1  cell (23,10)  key m       top line: Angel of Moloch
  step 2  cell (23,11)  key m       top line: soldier ant
  step 3  cell (23,12)  key m       top line: giant ant
  map around the path (x 20..25, y 8..14):
      ----
      -a)a
    --.Aaa
    A%@aa@
    --.aaa
       aaa
         -
```

**ooo.** Three `o` presses: slime mold, food ration, fortune cookie, the three nearest objects in list order; the autodescribe text confirms each is an object.

```
Arakanox-1797819077-2026-12-24.07_20_48.983.ttyrec (ascended, Arakanox, Ran), episode 0, turn 54684: farlook ended by esc; hero at map (22,8)
inferred keys: o o o
  step 0  cell (22, 8)  key (start) top line: Pick a monster, object or location.
  step 1  cell (21, 8)  key o       top line: a slime mold
  step 2  cell (21, 9)  key o       top line: a food ration
  step 3  cell (22, 9)  key o       top line: a fortune cookie
  map around the path (x 19..24, y 6..11):
    ......
    ------
    %.%@-.
    %%%%|.
    -----|
    ....^.
```

**Mmix.** A path mixing `m` and `M`: `m` goes to the nearest monster, `M` back to the hero (index 0), `M` again wraps to the farthest monster.

```
cwong33-1782751263-2026-07-09.18_37_38.ttyrec (ascended, cwong33, Wiz), episode 15, turn 66854: farlook ended by esc; hero at map (5,15)
inferred keys: m M M
  step 0  cell ( 5,15)  key (start) top line: Pick a monster, object or location.
  step 1  cell ( 4,15)  key m       top line: tame pyrolisk
  step 2  cell ( 5,15)  key M       top line: invisible elven wizard called cwong33
  step 3  cell ( 5,16)  key M       top line: tame large cat
  map around the path (x 2..7, y 13..18):
    |...|.
    |.--|.
    |.c@|.
    |--f|.
    |.|.|.
    |.|.--
```

**self.** A farlook that selects at the first cell (`;` then `.`): no cursor move at all.

```
susan-1785057301.ttyrec (ascended, susan, Wiz), episode 0, turn 38129: farlook ended by select; hero at map (33,15)
inferred keys: (none)
  step 0  cell (33,15)  key (start) top line: Pick a monster, object or location.
  final description: @        a human or elf (invisible elven wizard called susan)
  map around the path (x 31..35, y 13..17):
    ....-
    ....|
    ..@.+
    ....|
    ....-
```

**walk.** A plain-key walk ended by a selection (`.`): the walk goes to an object, and the full description appears.

```
Burrrrp-1789135928.ttyrec (ascended, Burrrrp, Rog), episode 2, turn 74165: farlook ended by select; hero at map (77,12)
inferred keys: k k k k
  step 0  cell (77,12)  key (start) top line: Pick a monster, object or location.
  step 1  cell (77,11)  key k       top line: floor of a room
  step 2  cell (77,10)  key k       top line: dark part of a room
  step 3  cell (77, 9)  key k       top line: dark part of a room
  step 4  cell (77, 8)  key k       top line: peaceful forest centaur
  final description: C        a centaur (peaceful forest centaur) [seen: infravision]
  map around the path (x 75..79, y 6..14):
    ###| 
    ...| 
    .|C| 
    .|.| 
    .|.| 
    .|.| 
    .#@| 
    h#>| 
    .#.| 
```

**travel.** A travel prompt: `<` jumps the cursor to the up staircase, then `.` confirms (the later cursor cell, next to the hero, is the hero starting to walk and is cut).

```
Burrrrp-1789135928.ttyrec (ascended, Burrrrp, Rog), episode 9, turn 74792: travel ended by tick; hero at map (56,5)
inferred keys: <
  step 0  cell (56, 5)  key (start) top line: Where do you want to travel to?  (For instructions type 
  step 1  cell (20,12)  key <       top line: staircase up
  map around the path (x 18..58, y 3..14):
          .D............    }................
         ...}....>[.....    }$...............
         ...............    }.............@..
        }}}}}}}}}.}.}}}}}}}}}...}}}}}}}}}}}}}
        }.......}...................}...}....
        }.......}.......................}....
        }.......}.....}......^........}.}.*..
    }}}}}...}.}(}}}}}}}}}}}}}}}}}}}}}}}}}...}
    ..}.....}.......}.......}&&&........}..}}
    ..<...E.}.0.....}.......}.&.).......}...}
    ........}%......}....H}.}..}........}...}
    }}}}}}}}}}}}}...}......*}}}}}%..}..O}...}
```

## Caveats

- Inference, not observation: see above. The tie rule moves a lot of weight: forced m/M is 1.8% of ascender farlooks, but a hotkey is possible in 28%. The ordering m over o for ascenders holds under both rules (2.5 and 2.4 to 1); absolute levels do not.
- Sort order and glyph classes are approximations from characters and colours: statues read as monsters (the C lists put them with objects), `x`/`X` and part of `d`/`D` are not modelled, remembered objects under monsters are invisible, warning digits and `I` are skipped as in C, `#` is treated as corridor (sinks and trees are missed from `a`). Symsets differ by player; unicode and DEC graphics symsets are handled, others may not be.
- A key that does not move the cursor produces no record when autodescribe is off and (almost) none when it is on, so extra presses such as `m` with no monster, or a repeated key at the map edge, cannot be seen; a farlook that "ends at once" may have had such a key.
- Two keys inside one ttyrec record (fast typing, or a pasted macro) are possible; they are tried as pairs and counted in "explained by two keys" (53 farlook steps, 824 travel steps).
- Ascender recordings are late-game heavy (3520 of 3897 ascender farlooks are at turn 10,000 or later), other players' early; the stage table above is the fair comparison. Ascenders also play different monsters and levels (Astral, Gehennom crowds).
- The pieces are those in the cmds-scan labels, i.e. the recordings that were cached on quadro (selection by inventory), tty layout only (curses pieces are 22% of ascender pieces and may play differently); 35 of the 70 capped ascender accounts have a farlook in the tty pieces. Accounts over the cohort caps are dropped (the uncapped rates are in the ratio section). Pieces are not whole games; observed turns are the turns seen in the piece.
- Number_pad players would use digits for movement; they are not modelled (the cmds scan found no difference in number_pad between groups), and arrow keys are indistinguishable from hjkl and counted with them. Ctrl-direction and `g`/`G` rush-prefixed moves cannot be told from the 8-step keys and are counted with them.
- First-use tip pop-ups are dropped (90 farlook episodes); `/` (`slash`) farlook prompts are scanned but not analysed; 400-step and "other" endings are dropped.

## Files

- `tools/farlook_keys_scan.py` (emulation, episodes), `tools/farlook_keys_infer.py` (gather lists, key inference), `tools/farlook_keys_report.py` (tables), `tools/farlook_keys_md.py` (this file).
- `data/farlook-keys.json` (all tables), scratch under `data/farlook-scan/` (scan output, inferred keys, labels, layouts; git-ignored).
- Run order: scan on quadro and minisforum (32 shards, about 6 minutes; `minisforum` needs `PYTHONPATH` for pyte), then `farlook_keys_infer.py`, `farlook_keys_report.py`, `farlook_keys_md.py`.
