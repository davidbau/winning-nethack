# Winning NetHack {#part-intro .intro-part}

## The path to winning {#timeline}

<!-- audit
2026-12-26 sources and checks:
- Dots and bars: Mines, Minetown, Sokoban, luckstone, prize, Quest portal level, Medusa, Gehennom come from data/events-progression.json (stages: dumplog median and quartiles, 382 of 383 ascensions; near = the deep non-ascenders, median only). First wish, first genocide, Bell, Vlad, Wizard, invocation and Astral are recomputed from data/late2-timeline.json (livelog, first event per game; tools/brief_fig_00.py). Leader grants access: data/late1-summary.json (ascenders 32,440, quartiles 26,836 to 40,015, n=381; near 29,241, n=410). Holy water, marker and polypile (hard evidence) are from data/firsts-summary.json, "from start" rows (recordings that begin the game: n=27, 15, 9). 20, 14 and 12 of 32 well-covered games show holy water, marker and polypile (firsts-summary.md): lower bounds, so they are shown as counts in their own column.
- Rechecked 2026-12-26: the figure now has a separate column for the lower-bound counts and one for n; first prayer is from data/early-summary.md (median 2,271, quartiles 1,484 to 4,266, 23 ascender games recorded from the start; ordinary games 2,234, n=320) in place of the earlier "about 2,000" from events-story.md.
- Median-only rows (hollow dots): shop purchase 1,570 and sale 1,900, Elbereth 1,200 (events-progression.md, events-story.md: first-time medians "from games with the start recorded", 128 ascender and 201 near-ascender games begin at turn 1, per-event n not stored); altar conversion 5,960, n=17 games (events-progression.json altar_conversion); first altar offering 7,243, Kaplan-Meier over 61 of 142 start-covered games (altar-summary.json); first artifact 11,300 and first gift 13,100 (events-progression.md; the dumplog first gift is 12,815 in altar-summary, which chapters on altars use); first protection 13,200, 12 games (events-progression.md; events-story.md gives the same median for 22 games, a looser filter).
- First wish: the livelog gives 23,736 (351 ascender games, quartiles 9,218 and 36,582; near 13,210 from 429 games). events-progression.md says 25,400 from the dumplog wish lines; the visible text uses only 23,700 (the audit comment of the earlier draft wrongly said it gave both).
- Protection: first purchase in recordings that start the game is 13,200 (12 games). All purchases, ascenders, median 27,831 at XL 14, Dlvl 12, median offer 6,133 (gold-summary.md): a median over repeat purchases, mostly from late recordings, so it is not compared with the first-purchase figure in the text.
- Amulet row: data/late2-timeline.json, first 'acquired The Amulet of Yendor' per game, 383 games, median 53,179 (quartiles 43,257 and 66,494); invocation to Amulet median 355 (200 to 534), Amulet to Astral median 2,096 (1,724 to 2,514). The Bell row is now labelled 'defeat Quest nemesis' (the nemesis carries the Bell in 5.0, makemon.c).
- Invocation to Astral recomputed per game from late2-timeline.json: 382 games, median 2,412 (quartiles 2,025 and 3,076).
- Gehennom stay recomputed per game from data/late2-timeline.json: end turn minus first "entered Gehennom" turn, 382 ascender games median 17,400 (quartiles 12,400 and 24,800) and 377 near-ascender games median 10,636 (3,447 and 18,558). The earlier 19,000 and 5,700 were differences of medians over different populations; dropped.
- Near-ascender medians come from different subsets at each stage (571 games for the Mines, 377 for Gehennom, 77 for the Astral Plane); the near first-polypile diamond is 37,500 from 8 games (the union reading gives 10,600, n=17), not comparable.
- Mechanical claim: the Quest portal level can be entered at any level; the leader turns you away below experience level 14 (quest.h MIN_QUEST_LEVEL 14, quest.c: ulevel < MIN_QUEST_LEVEL). The data agrees: access is granted at XL 14 (late1-summary.md); entry to access has a median gap of 7,312 turns.
- Left out as unverifiable: any "turn limit" or pace rule; none exists in the source and the data cannot show one. Minimum safe XL or HP at each gate (Sokoban, Mines' End, Quest, Medusa) is not in the data; the XL at Quest access (14) is the only gate measured.
-->
<!-- TODO-data: IQR and n for the shop, Elbereth, artifact and gift medians; share of ascenders who make an altar offering (first-offering counts only games recorded from the start); Dlvl and XL at each milestone (only XL at the Quest gate is in the data). -->

<!-- 2026-12-29 win rates by player: data/winrate-by-player.json (tools/winrate_by_player.py; cohort_util: 17,558 games of 1,000+ turns, 335 ascensions = 1.9%; 1,410 accounts, 114 with a win). After their first/second/third win, share of later games ascended: 11.1% (114 accounts, 1,986 games), 17.5% (55, 950), 23.1% (31, 585). Accounts with 10 or more wins (6 accounts, 256 games): 44.5% of all their games, a selected group so biased upward; two accounts have ascended about nine games in ten (13 of 14, 29 of 32): not stated in prose. -->
Of games that last past turn 100, half are over by turn 1,800. Half the winners play more than 56,000 turns. What do they do with all that time?

::: {.timeline-plate}
{{figure:timeline-strip}}

*Above, the share of games still going. Below, when winners reached each milestone. The filled part of a circle shows how many did it. A bar spans the middle half of the times.*
:::

Winning is rare: 1.9% of games that last past turn 1,000 end in an ascension. But the strongest players win far more often. Once a player has won, 11% of their later games are wins. After a second win it is 17%, and after a third, 23%. The handful with ten or more wins have won more than four of every ten games they played.

This book explains the strategies used by the strongest players through all three phases of NetHack. [Early game tactics](#part-early) covers staying alive while you meet the Mines, Sokoban, shops and altars. [Midgame strategy](#part-mid) builds the hero: armor, weapons, identification, holy water, the marker, polypiling and wishes. [Endgame wisdom](#part-end) takes the gates in order, from the Quest to the invocation.

But before starting a game, let’s begin by covering basic options and commands used by the strongest players.

<!-- 2026-12-27 revision: Median 56,381 turns from the 383 winners in data/late2-timeline.json. Pies use fill, not area. -->
