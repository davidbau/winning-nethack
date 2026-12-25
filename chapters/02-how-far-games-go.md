## How far games go

Most games end early, and they end the same way. Of the 17,558 games in the data that lasted a thousand turns, half were over by turn 2,800, and a quarter of them by 1,700. The median game ends on Dlvl 5.

<!-- audit
2026-12-25: turns, maxlvl, achievements from the NAO 5.0 xlogfile (cohort in tools/analyze.py).
- "reach depth N" counts maxlvl, the deepest level number reached in any branch (the Mines and Sokoban count by their depth, so a Mines' End visit counts as Dlvl 10-13).
- "Bigroom" appears in only some dungeons (dungeon.lua gives it a probability), so its percentage is not a share of all games that could have visited it.
- "killed Medusa", the Bell, Candelabrum, Book, invocation and Amulet are achievements recorded when first obtained (topten.c).
-->

{{figure:depth-reached}}

*Share of games that reach each depth. The Mines and Sokoban count by their level numbers.*

Three games in five reach Dlvl 6, one in three reaches Dlvl 8, and one in six reaches Dlvl 10. After that the curve flattens: of the games that make it past 12, about four in ten go on to Dlvl 25 or deeper. The dungeon above Dlvl 10 is where nearly everything is decided.

### The funnel

The game records the milestones a character reaches, which lets us follow a typical run from the top.

{{figure:funnel}}

*Share of games that reach each milestone. Bigroom exists in only some dungeons.*

Seventy-six percent of games enter the Gnomish Mines, and only 36% reach Minetown. Nineteen percent enter Sokoban and 6% take its prize. Four percent kill Medusa. Two percent ascend.

Two parts of this deserve a closer look.

**Between the milestones there is almost no further loss at the top.** Of the 696 games that killed Medusa, 565 entered Gehennom (81%). Of the 575 that entered Gehennom, 420 performed the invocation, and of those, 335 ascended. The early part of the funnel loses the most games by far, and nothing in the late part is as steep.

**The ascenders did the optional things.** All 335 ascenders entered the Mines. Of them, 297 (89%) took the Sokoban prize and 296 (88%) got the Mines' End luckstone. Among all games, those two milestones are 6% and 7%. Every one of the 696 Medusa-killers reached Minetown, and 99% of them entered a temple. A player who does the whole early route is a different player from one who skips it, and I can't say how much of the difference is the route and how much is the care it shows. But nobody on these records got to the end by skipping all of it.

### A successful game and an unsuccessful one

The game's own milestone list has no turn counts, so for timing I used the dumplogs of 954 games that got deep: 383 ascensions, and 571 that killed Medusa, entered Gehennom or reached Dlvl 20 and did not ascend. Each dumplog lists the turn of every major event.

{{figure:ascension-timeline}}

A typical ascension takes about 56,000 turns, and the middle half run from 45,000 to 69,000. The median ascender enters the Mines at turn 1,200, reaches Minetown at 3,500, enters Sokoban at 9,500, finishes it at 14,800, kills Medusa at 31,800 and enters Gehennom at 37,300. Half the game is over before Medusa.

The unsuccessful games are faster at every milestone from Sokoban on, by 1,300 to 3,800 turns, and they end sooner: a median of 40,000 turns against 56,000. The two groups look the same through the Mines. They move through Sokoban, the Quest and Medusa a little quicker and then die, and the ones that ascend take their time.

The right side of the plot asks whether pace matters. For each milestone I sorted all the games by when they got there: faster than the quickest quarter of ascenders, in the middle half, or slower than the slowest quarter. Each box is the share of the games in that group that went on to ascend. At Medusa, for example, 30% of the games that killed her before turn 26,000 ascended, 44% of those between 26,000 and 40,000, and 53% of those after 40,000. Across all these games 40% ascended.

From Sokoban on, the slower a game reached a milestone, the more often it ascended. This is not a recommendation to stall. The games that reached Medusa quickly had skipped more on the way: 76% of them had taken the Sokoban prize first, against 92% of the slow ones, and 65% had entered the Quest, against 88%. The extra turns went into that preparation. The plot only includes games that got deep, so it cannot show how many fast games died earlier, which would make rushing look worse still. It also cannot show that slowing down a particular player would help: careful players may simply be both slower and better.

Fort Ludios has no achievement, so the only count comes from the same dumplogs: 183 of the 383 ascensions (48%) visited it, against 191 of the 571 deep games that did not ascend (33%).

### Where games end

Not counting quits, 16,326 of the games here ended in death, and 12,114 of those deaths came before turn 5,000. There are 5,773 deaths on Dlvl 1 to 4 and 8,172 on Dlvl 5 to 8, which together are 86% of every death in the data. Below Dlvl 12 there are only 754 deaths.

No single monster is to blame. The most common killer on Dlvl 1 to 4 is the giant bat, at 5.6% of deaths on those levels, and on Dlvl 5 to 8 it is the rothe at 4.0%. The dwarf is close behind in both. The rest of the top ten is gnome lords, soldier ants, hill orcs, mimics: the ordinary population of the early dungeon. The [chapter on early killers](#what-actually-kills-characters-early) looks at why these particular monsters win.

The pattern changes as you go down. On Dlvl 9 to 12 the leading killers are leocrottas, owlbears, soldier ants and mumakil. On Dlvl 13 to 24 they are rock trolls, cockatrices and lieutenants, and each is under 5%. Past Dlvl 25 the minotaur takes 11% of all deaths, and the Castle's collapsing drawbridge and lava each take several more.

### How the 696 Medusa-killers fell short

Of the 696 games that killed Medusa, 131 (19%) never entered Gehennom. They died between Dlvl 18 and 29, mostly on 25 to 29: the maze levels above the Castle and the Castle itself. The leading causes were minotaurs (21), the Castle's collapsing drawbridge (11), rock trolls and giant eels. Reaching Medusa and crossing the Castle are two different skills. The [chapter on the Castle](#medusa-the-castle-and-the-way-down) covers what is needed.

### The last gate

Of the 407 games that obtained the Amulet of Yendor, 335 ascended: 82%. The 72 that didn't mostly died on the last level of the endgame. Thirty-three were killed there by one of the Riders (Death, Famine or Pestilence), 11 by the priests and Angels of Moloch, and five left the dungeon without ascending. That is a small number of games, but nearly all of them died to the same things that the endgame chapter explains how to avoid.
