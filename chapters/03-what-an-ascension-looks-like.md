## What an ascension looks like

A normal ascension takes about 57,000 game turns. The shortest on record took 21,491, and one in ten took more than 86,000. Played in real time, the median was 24 hours.

<!-- audit
2026-12-25: 335 ascensions in the NAO 5.0 xlogfile cohort (tools/analyze.py).
- turns, realtime (seconds of play recorded by the game), wish_cnt and the conduct list come straight from each xlogfile row.
- wish_cnt is the game's wish conduct counter (u.uconduct.wishes, topten.c): it counts every wish granted; the 208-wish outlier is one game.
- "sokoban" appears in the conduct list only when Sokoban was in play, and means the hero never broke a Sokoban rule (u.uconduct.sokocheat, topten.c); "polyselfless" and "polyless" are the polymorph-self and polypile conducts; "unrerolled" means the game did not use the reroll option.
-->

{{figure:ascension-turns}}

*Game turns of 335 ascensions. The shortest are around 21,000.*

The distribution has a long right tail. Most ascensions are slow and careful: 40,000 to 80,000 turns, with a hump near 50,000. Compare that to the median game, which ends at 2,800 turns. When the data says "a thousand turns" it means a game that got through the first level or two. An ascension is twenty times longer.

That matters for how you spend time. Ascenders aren't racing the clock, because there isn't one apart from hunger, and a character that is speeding to the bottom tends to arrive early and die. The human ascenders in the NAO records studied for the [plan chapter](#a-plan-for-a-first-ascension) spend the first 20,000 to 25,000 turns on Dlvl 1 to 8.

### Wishes are normal

Only 26 of 335 ascensions made no wish. The median was five, and the most common count was five (60 games), then six (52), then four (51).

{{figure:ascension-wishes}}

*Wishes made in each ascension. One game with 208 wishes is left off the right edge.*

That says something about 5.0. A character who ascends isn't relying on one lucky wand: wishes come from several sources, and good players use all of them. The [chapter on wishes](#wishes) covers where they come from and what to ask for.

### The conducts

The game also records the conducts a character kept.

| Conduct | Ascensions | Share |
|---|---:|---:|
| Never rerolled the starting inventory | 325 | 97% |
| Never broke a Sokoban rule | 229 | 68% |
| Never polymorphed yourself | 196 | 59% |
| Never wished for an artifact | 195 | 58% |
| Never polymorphed objects | 55 | 16% |
| Never genocided | 41 | 12% |
| Never wished at all | 26 | 8% |
| Vegetarian | 8 | 2% |
| Atheist | 5 | 1% |

A few of these are interesting. About a third of ascenders broke a Sokoban rule at some point, which says that the Luck penalty for it isn't fatal to a run: the [Sokoban section](#mines-sokoban-and-the-order-to-do-them) says what it costs. Most players polymorph themselves at some point, but a majority of ascenders don't. Almost nobody keeps a food-restricted conduct on the way to an ascension.

The one thing to read from the first row is that the ordinary way to play, with no reroll, is also the way almost everybody ascends. The nethackrc in this book leaves reroll off.
