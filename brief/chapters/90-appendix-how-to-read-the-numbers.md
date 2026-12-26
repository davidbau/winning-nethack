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

A recording is not a game. It is a stretch of one, starting and stopping anywhere. Only 8 ascensions and 18 near-ascender games were recorded whole, and 128 and 201 begin at turn 1. Ascender recordings come mostly from the late game: 807,000 observed turns fall in the first 10,000 turns and 208,000 between 20,000 and 30,000. So a "first time" taken from every piece is later than the truth. Where a chapter says games recorded from the start, it uses only pieces that begin by turn 300.

### Lower bound

Events are found by reading screen messages, and a message missed is an event missed. Counts from recordings are therefore at least that many: "at least 63%" means 63% were seen, and the true share is higher. A share out of 32 well-recorded games, ones with half their turns on tape, is a better lower bound than a share of all games.

### Depth-matched ratio

A player who is deeper does different things, so a raw rate says little. The ratio compares uses per 1,000 observed turns at the same depth, band by band (Dlvl 1 to 4, 5 to 9, 10 to 14 and so on), then pools the bands. A ratio of 2 means ascenders do it twice as often at the same depth.

### Interval

An account-resampled interval repeats the comparison many times, each time drawing whole accounts with replacement, so one heavy player cannot pass for many. If the interval includes 1, the difference may be noise; if it excludes 1, it is firm enough to mention. Most intervals here are 90%.

### Medians only, and one more caution

Many figures show a median and no spread, because the recordings were too few for one. Where a row has an n, check it: a middle half from 9 games is a range, not a rule. Medians are used because a few very long or very short games pull a mean; a mean is labelled as one.

### Which cohort each chapter uses

| Chapter | Cohort |
|---|---|
| The shape of a winning game | dumplogs and their dated events; recordings for the first-time rows |
| The nethackrc | recordings (45, 104 and 170 accounts), rc files, dumplog end states |
| The opening | server records for early deaths, recordings for pace and habits, ordinary games |
| Shops, Fountains, Vaults, Holy water, The marker, Identification, Camps | recordings (334 and 460 games) |
| Altars, The Mines and Minetown, Armor | recordings and dumplogs |
| Sokoban, Polypiling | server records (335 and 607) with recordings |
| The Quest, Wishes, Medusa, The Castle, Gehennom, The invocation | dumplogs and dated events (383 and 571), recordings for detail |
