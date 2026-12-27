## How to read the numbers {#how-to-read-the-numbers}

<!-- audit
2026-12-26 sources and checks:
- Counts: 954 dumplogs, 383 ascended and 571 near (data/late2-summary.md, events-progression.md); 1,192 recording pieces from 794 of those games, 334 ascended and 460 near (events-progression.md, pipelines-summary.md); 128 ascender and 201 near-ascender games have their first turn recorded, 8 and 18 are whole (events-story.md); 807,000 observed ascender turns in the first 10,000 turns against 208,000 at 20,000 to 30,000 (events-story.md).
- xlog cohort recomputed from data/xlogfile.nh500 with tools/cohort_util.py: 17,558 games of 1,000+ turns by accounts with at most 100 such games; 335 ascensions; 607 near-ascenders (maxlvl 20 or more, or killed Medusa, or entered Gehennom, and not ascended).
- Ordinary games: 5,000+ turns, ended above Dlvl 20 without Gehennom; 244 accounts, 700 pieces (cmds-summary.md); early-summary.md uses 240 accounts with a piece that starts before turn 15,000.
- Intervals: events-progression.md resamples accounts; the early and commands data use 90% (early-summary.md says 5th to 95th percentile). A good-recording game has at least half its turns recorded (firsts-summary.md: 32 ascender and 63 near-ascender games).
- Chapter-to-cohort table from each chapter's own audit comment; checked again at the time of writing. Median per game, not mean, except where a chapter says mean.
- Not claimed: that the groups differ in skill only by what is measured here; the book reports what ascenders do, not proven causes.
-->

The numbers in this book come from NetHack 5.0 games on one public server. The players are experienced, and ascenders more than most. Read each number as "what winners did", not as a proven cause.

### Who is counted

An **ascender** won the game. A **near-ascender** killed Medusa, entered Gehennom or reached Dlvl 20 and did not win. An **ordinary** game lasted 5,000 turns or more and ended above Dlvl 20 without Gehennom. There are three cohorts, and their sizes differ.

| Cohort | What it is | Ascenders | Near-ascenders |
|---|---|---|---|
| Dumplogs | the end-of-game file: final pack, a dated list of major events, so whole games | 383 | 571 |
| Recordings | pieces of screen recordings from 794 of those games, read for messages | 334 | 460 |
| Server records | games of 1,000 or more turns by accounts with at most 100 such games | 335 | 607 |

Ordinary games come from 244 accounts, in recordings. The sizes differ because each source covers a different set of games: a count of 383 and a count of 334 are not the same thing.

### What a recording piece is

Recordings can start and stop anywhere. In the main recording set, only eight wins and 18 near-ascensions are complete. When we say “recorded from the start,” the first piece began by turn 300. The first action we saw could still be the player’s second.

### Lower bound

If 63% of players were seen doing something, others may have done it off camera. The clearest comparisons use games with at least half the turns recorded. Effects inferred from messages can also be misidentified.

### Depth-matched ratio

A player who is deeper does different things, so a raw rate says little. The ratio compares uses per 1,000 observed turns at the same depth, band by band (Dlvl 1 to 4, 5 to 9, 10 to 14 and so on), then pools the bands. A ratio of 2 means ascenders do it twice as often at the same depth.

### Interval

We resample whole accounts so one prolific player can’t stand in for many. Most intervals cover 90% of these estimates. If a ratio’s interval includes 1, the data are compatible with equal rates.

### Medians only, and one more caution

One long game can pull up the average. A median is the middle observation. Treat the middle half of nine games as a rough guide.

### Which cohort each chapter uses

| Chapter | Cohort |
|---|---|
| The path to winning | dumplogs and their dated events; recordings for the first-time rows |
| The nethackrc | recordings (45, 104 and 170 accounts), rc files, dumplog end states |
| Character, pet, prayer and dungeon | server records for early deaths, recordings for pace and habits, ordinary games |
| Shops, Fountains, Vaults, Holy water, The marker, Identification, Camps | recordings, with the smaller samples below for the expandable charts |
| Equipment, spells and potions at the end | inventories and spell lists from 383 wins and 571 deep losses |
| Expandable charts of recorded actions | available pieces of 277 winning games |
| Altars, The Mines and Minetown, Armor | recordings and dumplogs |
| Sokoban, Polypiling | server records (335 and 607) with recordings |
| The Quest, Wishes, Medusa, The Castle, Gehennom, The invocation | dumplogs and dated events (383 and 571), recordings for detail |

<!-- 2026-12-27 revision: See data/field-notes.md for chart definitions and limitations. -->

### Inside the expandable charts

Try switching the [marker](#wn-ink) from events to games. A player can ask for enchant armor six times in one game. That’s six requests, one game and one account. A request can fail. A stack blessed all at once counts as one dip.

The [spell chart](#wn-spell) separates the spells in the final list from the ones we saw learned, reread or used. A casting prompt followed by a recognizable effect is evidence of use. Silent spells and misses are easy to overlook. More late games were visible than middle games, so compare the kinds of spells within a window rather than totals across windows.

For armor we can tell whether the hero finished in the same *type* of armor. We can’t tell whether it was the very same shirt.
