# Elbereth engraving, rebuilt on the "Elb" prefix

Method: a ttyrec has no keystrokes, but the engrave text prompt ("What do you want to write in the dust here?", also the engrave, burn, melt, scribble and scrawl forms) is followed on screen by the typed letters, echoed one at a time with cursor moves. Strip the separators and the text starts with "Elb" when the hero typed Elbereth or a misspelling of it. The old detector wanted the whole word with no separators, which the replay almost never delivers. Prompts answered with Escape ("Never mind") are dropped. Scripts: `tools/elb2_scan.py`, `elb2_analyze.py`, `elb2_extra.py`, `elb2_fs.py`, `elb2_spot.py`. Raw output on quadro in `~/nao/events/elb2/`. Data: `elb2-analysis.json`, `elb2-extra.json`, `elb2-fromstart.json`, `elb2-spotcheck.txt`.

Cohorts as in the commands work: 124 ascender accounts (637 pieces), 213 near-ascender accounts (555), 244 ordinary accounts (700). 19,244 Elbereth engravings were found. 98.8% show the full word; the rest are prefixes ("Elb", "Elbe", "ELbe").

## Precision and recall

I replayed 14 whole pieces with pyte, read the top screen row, and took the last frame before the prompt cleared as the typed text. In 13 pieces the replay found 115 Elbereth prompts and the prefix detector found 117: agreement within one per piece (4 extra, 2 missing). The 14th piece (a player whose recording has a garbled character set, so the replay screen is unreadable) has 28 detections that I could not check on a frame; the raw text reads "Elbereth" each time. Prompts the replay shows as not Elbereth were empty or cancelled (most), a single "x" (test engravings), or "El" typed and abandoned. Precision about 98%, recall about 99% against the replay, on 115 engravings. Roughly 40 detections with turn and text are listed in `elb2-spotcheck.txt`.

## Old against new (first 15,000 turns, all pieces)

| | Old detector | Elb prefix |
|---|---|---|
| Ascenders (356,144 observed turns) | 208 engravings, 1 account | 3,319 engravings, 12 accounts |
| Ordinary (3,176,875 turns) | 147 engravings, 17 accounts | 8,235 engravings, 117 accounts |
| Per 1,000 turns, ascender / ordinary | 0.58 / 0.046 | 9.3 / 2.6 (ascender trimmed below) |
| Near-ascenders | not scanned | 5,557 engravings, 52 accounts (1.33M turns) |

The old counts were low by a factor of 16 to 56 and found Elbereth users in one account in 18 instead of about half. The old "ascenders engrave more" or "less" readings should be dropped.

## One player dominates the ascender total

Of 4,522 ascender engravings, 4,096 (91%) come from one account; the top three accounts give 95%. Near-ascenders: top account 52%, top three 73%. Ordinary: top 18%, top three 46%. Maximum in one piece: 566 (ascender), 2,089 (near), 1,519 (ordinary): standing on an engraving and rewriting it. So pooled rates are not a rate for ascenders in general. Per 1,000 observed turns over the whole game: pooled 3.11 / 2.95 / 2.49 (ascender / near / ordinary); with the top account removed 0.36 / 1.43 / 2.04. Use the account share and the per-account median below.

## Who engraves it, by stage

Share of accounts with at least one engraving, accounts with 1,000+ observed turns in that stage (n accounts; pooled rate per 1,000 turns, 90% account-resampled interval; per-account median rate). Ascender intervals are wide and dominated by the one account; read the shares.

| Stage | Ascender | Near-ascender | Ordinary |
|---|---|---|---|
| Turns 0-5,000 | 62% (n=16; 9.2, 1.0 to 16.5; median 0.64) | 47% (n=100; 5.5; median 0) | 53% (n=193; 2.6, 1.3 to 4.2; median 0.14) |
| 5,000-10,000 | 64% (n=11; median 0.40) | 52% (n=56; 2.4; median 0.12) | 51% (n=117; 2.8; median 0.17) |
| 10,000-15,000 | 50% (n=10; median 0.10) | 48% (n=33; 2.1) | 40% (n=30; 0.9) |
| 15,000-30,000 | 58% (n=12; median 0.31) | 38% (n=47; 2.0) | 33% (n=21; 0.3) |
| 30,000+ | 18% (n=60; 0.58, 0.08 to 1.4) | 18% (n=80; 0.37, 0.11 to 0.71) | too few |
| Dlvl 1-4 | 31% (n=36) | 38% (n=99) | 43% (n=195) |
| Dlvl 5-9 | 48% (n=21) | 53% (n=81) | 54% (n=160) |
| Dlvl 10-14 | 41% (n=17) | 39% (n=49) | 25% (n=36) |
| Dlvl 15-19 | 36% (n=14) | 32% (n=38) | 3 accounts |
| Dlvl 20-25 | 25% (n=12; 0.23) | 28% (n=50; 2.3) | none |
| Dlvl 26+ | 21% (n=43; 0.65) | 15% (n=52; 0.17) | none |

Ratios of pooled rates have intervals that include 1 in every stage (for example 0-5k, ascender over ordinary 0.34 to 8.5). The honest reading: roughly half of all accounts engrave Elbereth in the first 15,000 turns, ascenders slightly more often, and use falls to about one account in five from turn 30,000. Ascender accounts are mostly recorded late, which is why the "all game" share (27%) looks low next to ordinary (54%).

## When the first one is engraved (games recorded from the start)

Pieces that begin before turn 300, share with an Elbereth by the cutoff, among pieces observed at least to the cutoff (account-resampled 90% interval):

| By turn | Ascender | Near-ascender | Ordinary |
|---|---|---|---|
| 1,000 | 15 of 37 = 41% (13 to 55%) | 31 of 185 = 17% (11 to 23%) | 79 of 518 = 15% (12 to 19%) |
| 2,000 | 14 of 29 = 48% (32 to 63%) | 48 of 166 = 29% (22 to 37%) | 115 of 463 = 25% (20 to 31%) |
| 5,000 | 19 of 22 = 86% (58 to 97%) | 53 of 108 = 49% (37 to 59%) | 125 of 297 = 42% (34 to 50%) |
| 10,000 | 10 of 11 = 91% (67 to 100%) | 28 of 42 = 67% (49 to 81%) | 27 of 51 = 53% (35 to 72%) |

Median first Elbereth: turn 893 (n=31, quartiles 235 and 2,373) for ascenders, 1,342 (n=91) near, 1,519 (n=212) ordinary. This is the one difference that stands out: ascenders in these 43 pieces start Elbereth earlier and nearly all have used it by turn 5,000. It rests on 43 pieces from 19 accounts and is Wizard-heavy (Wizard 10, Valkyrie 6, Tourist 5, Barbarian 5), so role mix may explain part of it.

## What it is used for

| | Ascender | Near-ascender | Ordinary |
|---|---|---|---|
| Engravings per piece that has any, median (upper quartile) | 6 (30) | 5 (16) | 5 (16) |
| Typed at 1/3 of max HP or less | 4.7% (15 of 321 with HP) | 5.8% (101 of 1,740) | 6.1% (169 of 2,782) |
| Typed at half of max HP or less | 10.9% | 14.7% | 10.6% |
| Median HP fraction at the prompt | 100% | 98% | 100% |
| Median XL, Dlvl at the engraving | 8, 7 | 3, 7 | 4, 5 |
| Dust | 88% | 96% | 94% |
| Burned (fire or lightning wand) | 5.4% | 0.7% | 1.9% |
| Engraved (digging wand, Magicbane or athame, hard gem) | 6.4% | 3.0% | 4.3% |
| Prayer begun within 40 turns after | 0.2% | 1.9% | 6.1% |
| Prayer within 40 turns, among low-HP engravings | 0 of 15 | 2 of 101 | 15 of 169 |
| First engraving came before the first prayer, pieces with both | 32 of 45 | 42 of 82 | 89 of 154 |

Elbereth is mostly a routine action at full HP, not a last-ditch move, and it is seldom followed by a prayer. Permanent versions (burned or engraved with a wand of digging, fire or lightning) are about 12% of ascender engravings and 4 to 6% of the others.

Corroboration only: a "turns to flee" message within 10 turns of an engraving follows 66% (near) and 57% (ordinary) of engravings, against about 6 to 7% of random 10-turn windows (0.6 to 0.7 flee messages per 100 turns), so those detections behave like Elbereth. For ascenders it follows 37% of engravings, but the baseline there is 29% (the one account fills its own baseline), so it adds nothing. The engraving was read back on screen within 5 turns after 26% (ascender), 44% (near) and 46% (ordinary).

## Caveats

- Ascender recordings are few before turn 15,000 (16, 11 and 10 accounts with 1,000+ turns in the three early windows) and one account holds 91% of ascender engravings. The 30,000+ rows are well covered (60 accounts) and show low use.
- A repeated prompt at the same turn (two engravings before the status line updates) is two engravings. Mid-word backspaces, or Escape after typing, are not detected as separate events (a few "Never mind" cases are dropped).
- Dust includes every tool that writes in dust, not only the fingertip. Wand and tool strings are unknown for about 5% of non-dust engravings.
- Elb counts attempts, including misspellings. 98.8% are the full word.
- Medium and HP fraction depend on the status line being visible at the prompt; HP is known for 4,843 of 19,244 engravings.
