# How often do ascenders polymorph a pile on purpose?

Question: the timeline pie says 83% of ascenders "polypile", but that is the xlog conduct `polyless` (never polymorphed an object): 319 of 383 ascender games broke it. It overstates deliberate piling.

## 1. What breaks `polyless` (5.0 source)

`u.uconduct.polypiles` is incremented in exactly two places, once per object:
- `zap.c bhito`, case WAN_POLYMORPH / SPE_POLYMORPH: any floor object the zap reaches that is not unpolyable. A wand zapped down or up hits the stack under you; a horizontal zap hits every pile along the beam (`bhit` calls `bhitpile` on each square), so a zap at a monster standing on items, or along a corridor with items on it, counts.
- `potion.c dip`: dipping any one object into a potion of polymorph, or dipping a potion of polymorph into an object.

Nothing else counts: polymorph traps, zapping yourself, polymorphed monsters' items and polymorph of the hero do not. So the 83% is "polymorphed at least one object by a zap that happened to reach it, or by one dip". A single stray zap or a single dip breaks it; the number of objects is not recorded (the "polymorphed N items" line shows only in wizard mode). It is an upper bound on deliberate piling.

## 2. Dumplogs (383 ascenders, 571 near-ascenders; `data/polypile2-dumplog.json`)

| | Ascenders | Near-ascenders |
|---|---|---|
| conduct polyless kept | 64 (17%) | 250 (44%) |
| polymorphed at least one object | 319 (83%) | 321 (56%) |
| wand of polymorph in final inventory, with charges shown | 200 (52%) | 264 (46%) |
| of those, 3 or fewer charges left (a new directional wand has 4 to 8: certainly used) | 95 (25% of all ascenders) | 157 (27%) |
| carry a wand that was recharged | 55 | 38 |
| potion of polymorph in final inventory | 12 | 69 |

(Counts including wands named "called polymorph" are higher: 222 ascenders show the words "wand of polymorph" anywhere in the dump.) Of the 319 who broke the conduct, 155 carry no wand of polymorph at the end: they used it up and dropped, sold or lost it, or broke the conduct with one dip or one stray zap. So the dumplogs cannot separate deliberate piling from a single use, but they show a wand of polymorph is held at the end by a bit over half of ascenders and certainly used by at least a quarter.

## 3. Recordings: zaps at piles (`tools/polypile2_scan.py`, raw tables rawN, tty and curses pieces)

A zap is called a polymorph pile zap when a wand zap (a "What do you want to zap?" prompt followed by "In what direction?") is followed within 3 turns by "You feel shuddering vibrations" (printed when a polymorphed object is destroyed; each uncursed object has a 1 in 8 chance, a wand 1 in 3) and 3 or more stacks have been dropped on the hero's square or on a square in a line from the hero within the previous 300 turns and not picked up. No message announces an ordinary polymorph of an object, so zaps with no shudder are missed per zap; for piles of the typical size (median 23 stacks) a shudder is near certain: of 267 zaps with a wand of polymorph at hand and a pile of 3 or more, 210 (79%) show the shudder (a lower bound, since some of the rest zapped a different wand). Spells cannot be told apart from other spells in the message stream, and are not counted. Floor-list "name changed" and "only wand offered is the polymorph wand" evidence fired only 3 and 3 times for ascenders and are left out of the headline numbers.

Spot check of 15 random detections against the raw lines (`data/polypile2-spot.txt` summary below): 11 were `hard` detections and all 11 show a polymorph wand zapped at a dropped pile followed at once by the shudder; two also print "Some lithic objects meld, and a clay/stone golem arises from the pile!" (rings, gems, rocks polymorphed into a statue pile). In two of the 11 the pile count was uncertain (a pile of 3 stacks, and a pile with a djinni carrying items off). The other 4 were weaker evidence (a polymorph wand was among the letters offered but the wand zapped was a cancellation wand, once; floor list unreadable, three times) and were dropped from the headline.

| Games | Ascenders | Near-ascenders |
|---|---|---|
| recorded (tty or curses pieces, status line readable) | 266 (109 accounts) | 421 (201) |
| with any polymorph zap shown (shudder) | 39 | 27 |
| with a shudder-confirmed zap on a pile of 3+ stacks | 36 (13.5% of all recorded; most recordings are partial) | 17 (4%) |
| well covered (at least 50% of the game's turns recorded) | 20 (11 accounts): 11 with a pile zap, 55% (90% account-resampled 26 to 79) | 45 (31): 6, 13% (5 to 24) |
| recorded at 90% or more of the turns | 14 (11 accounts): 7 with a pile zap, 50% (18 to 73; Wilson 27 to 73) | 21: 2, 10% |
| pile zaps per game, median (games that do it) | 3 hard pile zaps (5 shudder zaps of any size) | 2 |
| stacks on or in line with the target, median per zap | 23 | 20 |
| games with a dip into a potion of polymorph | 0 detected | 0 |

Deliberate piling is big piling: half of the pile zaps are at 20+ stacks, and players repeat it (median 3 pile zaps in a game that has one). Among ordinary games the raw tables (rawN) hold no pieces, so no comparison is given.

Near-ascenders pile far less than ascenders (13% against 55% among well-covered games), which is a real contrast and is not explained by role mix in the data.

When: in the 138 ascender games that start recorded, 10 show a pile zap; first zap median turn 20,200 (quartiles 14,800 and 33,000; individual turns 2,100, 12,500, 14,800, 16,100, 17,300, 23,100, 27,500, 33,000, 42,600, 47,100). The earlier strict-evidence median 22,400 (9 games, `data/firsts-summary.md`) still holds within noise; the first detected pile zap in a game recorded in pieces comes later (median 44,900 over all recorded games) because early parts are missing. Near-ascenders: median 22,300 (5 games).

## 4. Recommendation for the timeline pie

- polypile (zap at a pile of 3+ items at least once): **50%** of ascenders (reasonable range 35% to 70%). Basis: 7 of 14 ascender games recorded at 90% or more of their turns show it, 11 of 20 at 50% or more; 52% end the game carrying a wand of polymorph and 25% carry one with 3 or fewer charges. The 83% from the conduct includes single objects.
- Median first turn 20,200 (quartiles 14,800 to 33,000, 10 games recorded from the start); the previous 22,400 stands.

Caveats kept out of the chapter text: spells and zaps without a shudder are missed; "pile size" counts stacks dropped (a polymorph wand along a corridor of items is counted when the items were dropped in a line); the well-covered group is 14 to 20 games from 11 accounts.
