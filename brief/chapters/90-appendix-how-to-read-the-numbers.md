# Appendices {#part-appendix}

How the numbers were counted, and what the game’s messages mean.

## How to read the numbers {#how-to-read-the-numbers}

<!-- audit
2026-12-26 sources and checks:
- Counts: 954 dumplogs, 383 ascended and 571 near (data/late2-summary.md, events-progression.md); 1,192 recording pieces from 794 of those games, 334 ascended and 460 near (events-progression.md, pipelines-summary.md); 128 ascender and 201 near-ascender games have their first turn recorded, 8 and 18 are whole (events-story.md); 807,000 observed ascender turns in the first 10,000 turns against 208,000 at 20,000 to 30,000 (events-story.md).
- xlog cohort recomputed from data/xlogfile.nh500 with tools/cohort_util.py: 17,558 games of 1,000+ turns by accounts with at most 100 such games; 335 ascensions; 607 near-ascenders (maxlvl 20 or more, or killed Medusa, or entered Gehennom, and not ascended).
- Ordinary games: 5,000+ turns, ended above Dlvl 20 without Gehennom; 244 accounts, 700 pieces (cmds-summary.md); early-summary.md uses 240 accounts with a piece that starts before turn 15,000.
- Intervals: events-progression.md resamples accounts; the early and commands data use 90% (early-summary.md says 5th to 95th percentile). A good-recording game has at least half its turns recorded (firsts-summary.md: 32 ascender and 63 near-ascender games).
- Chapter-to-cohort table from each chapter's own audit comment; checked again at the time of writing. Median per game, not mean, except where a chapter says mean.
- Not claimed: that the groups differ in skill only by what is measured here; the book reports what ascenders do, not proven causes.
2026-12-27 "strong players" defined as ascenders and near-ascenders pooled (k/n over games, not an average of percentages) wherever the two groups show no real contrast: the fountain, vault, altar, holy-water-first and shopping figures, and the sentences on polymorphing yourself, the Medusa crossing and holy-water timing. Where the contrast is real (luck, armor, kit properties and tools, marker, pipelines, camps, identification habits, Sokoban, wishes and genocide, the Quest, the Castle, Gehennom demons) both groups stay. Cohort table unchanged.
-->

The numbers in this book come from NetHack 5.0 games on one public server. The players are experienced, and ascenders more than most. Read each number as "what winners did", not as a proven cause.

### Who is counted

An **ascender** won the game. A **near-ascender** killed Medusa, entered Gehennom or reached Dlvl 20 and did not win. An **ordinary** game lasted 5,000 turns or more and ended above Dlvl 20 without Gehennom. There are three cohorts, and their sizes differ. Where ascenders and near-ascenders differ little, the book pools them as **strong players**.

| Cohort | What it is | Ascenders | Near-ascenders |
|---|---|---|---|
| Dumplogs | the end-of-game file: final pack, a dated list of major events, so whole games | 383 | 571 |
| Recordings | pieces of screen recordings from 794 of those games, read for messages | 334 | 460 |
| Server records | games of 1,000 or more turns by accounts with at most 100 such games | 335 | 607 |

Why 383 wins in one chart and 334 in another? We can count the weapons all 383 winners carried at the end. For 334 of them we can also watch some of the play. The ordinary games we watched came from 244 accounts.

### Depth-matched ratio

A player who is deeper does different things, so a raw rate says little. The ratio compares uses per 1,000 observed turns at the same depth, band by band (Dlvl 1 to 4, 5 to 9, 10 to 14 and so on), then pools the bands. A ratio of 2 means ascenders do it twice as often at the same depth.

### Use medians: a few long games distort averages {#medians-only-and-one-more-caution}

One long game can pull up the average. A median is the middle observation. Treat the middle half of nine games as a rough guide.

### Which cohort each chapter uses

| Chapter | Cohort |
|---|---|
| The path to winning | dumplogs and their dated events; recordings for the first-time rows |
| The nethackrc | recordings (45, 104 and 170 accounts), rc files, dumplog end states |
| Character, pet, prayer and dungeon | server records for early deaths, recordings for pace and habits, ordinary games |
| Shops, Fountains, Vaults, Holy water, The marker, Identification, Camps | recordings, with the smaller samples below for the expandable charts |
| Equipment, spells and potions at the end | inventories and spell lists from 383 wins and 571 deep losses |
| Drinking, mixing and casting in the expandable charts | recorded portions of 277 wins |
| Scroll writing, scroll blessings and enchantments | separate counts from recorded prompts and messages |
| Altars, The Mines and Minetown, Armor | recordings and dumplogs |
| Sokoban, Polypiling | server records (335 and 607) with recordings |
| The Quest, Wishes, Medusa, The Castle, Gehennom, The invocation | dumplogs and dated events (383 and 571), recordings for detail |

<!-- 2026-12-27 revision: See data/field-notes.md for chart definitions and limitations. -->

### Inside the expandable charts

Switch the [marker chart](#wn-ink) from Events to Games and the winner changes. Players asked for enchant armor 286 times in 48 wins. They asked for charging only 203 times, but in 62 wins. A request can fail. Switch to Accounts to count each player just once, even if they won twenty times.

Read the [silver saber chart](#wn-saber) from the top down. Of 147 heroes who finished wielding two weapons, 107 had a silver saber in the off hand. In the main hand, Grayswandir leads with 28.

The [spell chart](#wn-spell) separates the spells in the final list from the ones winners learned, reread or cast.
