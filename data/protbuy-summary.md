# Priest protection: who buys it, when, how much

Sources: 1,007 recording pieces from the merged native-size tables (rawN, tty and curses, usable turn counter): 266 ascender games and 421 near-ascender games with at least one piece. Dumplogs for end states (383 ascenders, 570 near-ascenders). C source `priest.c` priest_talk and `insight.c` (final attributes). Scripts: `tools/protbuy_scan.py`, `tools/protbuy_analyze.py` (run on quadro in `~/nao/events/protbuy/`; events in `events.json`). Spot check: `data/protbuy-spotcheck.txt`.

## Correction: the earlier dumplog floor was wrong

`data/shares-summary.md` counted "You were protected." in the final attributes as priest protection (7% floor, 11% estimate). That line is magic cancellation level 3 (`mc_types` in insight.c: warded, guarded, protected). Priest protection appears as "You had a [small|moderate|large] defense bonus (+N)", where N is worn rings of protection (their enchantment), plus 2 for a worn amulet of guarding, plus the priest points (u.ublessed). Subtracting rings and amulet from N gives the priest points per game.

| | Ascenders | Near-ascenders |
|---|---|---|
| Dumplogs with attributes | 383 | 570 |
| Priest protection points at the end (>= 1) | 333 = 87% (90% interval 82% to 91%) | 399 = 70% (65% to 75%) |
| Median points among holders | 9 (middle half 9 to 10, max 19) | 9 (max 19) |
| Holders with 3 or more points | 329 | 391 |
| Recorded confirmed buyers who show points | 39 of 42 | 26 of 29 |

Validation: 39 of 42 recorded ascender buyers (26 of 29 near) show points at the end, so the line measures what we want. Stacking with a worn cloak of protection is common: 63 of 74 cloak wearers also have priest points (85%), against 270 of 309 others (87%). The 50 ascenders with none: Wizard 21 of 66, Valkyrie 6 of 50, Samurai 5 of 26, Archeologist 5 of 34, Tourist 4 of 40, Knight 3 of 22, Monk 2 of 19; the other roles 0 or 1 each.

## Share who buy (recordings agree with the dumplog)

| Ascenders | k / n | share (90% interval) |
|---|---|---|
| Any recorded purchase, all recorded games (lower bound) | 47 / 266 | 18% (10% to 26%) |
| Games observed for at least 30% of their turns | 29 / 38 | 76% (57% to 89%) |
| ... at least 50% | 18 / 20 | 90% (73% to 100%) |
| ... at least 80% | 12 / 14 | 86% (67% to 100%) |
| Recorded from start to (near) the end | 10 / 11 | 91% (70% to 100%) |
| Kaplan-Meier plateau over 134 start-recorded games | | 92% |

Near-ascenders: lower bound 12%; 80% coverage 13 of 25 (52%); complete games 10 of 18; Kaplan-Meier plateau 63%; dumplog 70%.

The lower bound (18%) is low because most recordings are partial; among games recorded most of the way, 86 to 91% buy. The dumplog (87%) and the recordings agree.

## When

Kaplan-Meier over games recorded from the start (ascenders, n = 134; players still at risk at turn 5,000, 10,000, 20,000, 40,000: 78, 46, 20, 10):

| By turn | Ascenders bought (90% interval) | Near-ascenders |
|---|---|---|
| 5,000 | 7% (3% to 11%) | 15% |
| 10,000 | 21% (13% to 30%) | 27% |
| 20,000 | 67% (40% to 80%) | 56% |
| 40,000 | 84% (51% to 97%) | 63% |

First purchase, ascenders, Kaplan-Meier: median turn 17,626 (interval 14,913 to 21,329), middle half 11,904 to 21,329. Raw first purchases among start-recorded buyers (33 games, biased early because late buyers are not observed): median 11,904 (6,075 to 17,626), Dlvl 6, XL 9, offer 3,806. Near-ascenders: Kaplan-Meier median 18,942; raw median 4,697, XL 6. All recorded ascender purchases (205): median turn 24,663, Dlvl 7, XL 12, offer 5,678 (3,672 to 8,560). The earlier 13,200 (12 games) was a smaller, earlier-biased sample; the old 27,831 is all purchases, a different thing.

## How many

Per buyer with a recording: median 3 purchases, mean 4.36, max 17 (47 games; recordings are partial). Priest points: the first grant is 2 to 4 (mean 3), each later one adds 1 up to 9, then each purchase adds 1 with probability 1 in the current points. Final points among holders: median 9, so a typical ascender buys roughly 6 to 7 times; the recorded median (3 purchases, about 5 points) undercounts because of partial coverage.

Offers by outcome (ascender games): 196 rewarded, 80 in the window with no gain ("selfless generosity": at 9 or more points the chance falls), 92 at one to two times the suggested amount (clairvoyance blessing), 11 thanks, 1 cheapskate. Near-ascenders: 195 rewarded, 105 no gain, 86 pious.

## Temple visits without buying

A visit is a run of temple messages (enter, mood, ask, offer) on one level with gaps of 500 turns or less. Ascenders: 725 visits; bought 103 (14%), tried without gain 18, no try with gold on the status line below about 300 per level 601 (83%), no try with enough gold 3. Median status-line gold on a no-try visit: 0. Caveat: ascenders keep their gold in a bag and take it out at the altar (the spot check shows "You have a little trouble removing 17202 gold pieces" just before a donation at 79 gold on the status line), so most "poor" visits are visits to a temple passed through without the stored gold. Priests are not picky: of 135 purchases with a temple mood known, 112 were in a temple with a "forbidding feeling" (other god, or a poor alignment record) and 23 in a "sense of peace" temple. Protection does not need a co-aligned priest.

## Spot check

15 random detected purchases printed with the surrounding messages in `data/protbuy-spotcheck.txt`: 12 show the "rewarded for thy devotion" reply within the printed lines, 2 more are classed confirmed from the reply in the full record (outside the 10-line print), 1 is "probable" (offer inside the window, reply not shown). Precision of the confirmed class: 14 of 14 checked; recall not measured (the "probable" class adds 9 ascender offers).

## Recommended for the chart

- Pie "priest protection": **87%** of ascenders (82 to 91%); dumplog end state, with the recordings agreeing (86 to 91%).
- Median first purchase: **turn 17,600** (middle half 11,900 to 21,300), Kaplan-Meier over 134 start-recorded games, wide at the late end (20 games at risk at turn 20,000).
- Near-ascenders: 70% hold priest points at the end.
