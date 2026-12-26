## The shape of a winning game {#timeline}

<!-- audit
2026-12-26 sources and checks:
- Dots and bars: Mines, Minetown, Sokoban, luckstone, prize, Quest portal level, Medusa, Gehennom come from data/events-progression.json (stages: dumplog median and quartiles, 382 of 383 ascensions; near = the deep non-ascenders, median only). First wish, first genocide, Bell, Vlad, Wizard, invocation and Astral are recomputed from data/late2-timeline.json (livelog, first event per game; tools/brief_fig_00.py). Leader grants access: data/late1-summary.json (ascenders 32,440, quartiles 26,836 to 40,015, n=381; near 29,241, n=410). Holy water, marker and polypile (hard evidence) are from data/firsts-summary.json, "from start" rows (recordings that begin the game: n=27, 15, 9). 20, 14 and 12 of 32 well-covered games show holy water, marker and polypile (firsts-summary.md): lower bounds, so they are shown as counts in their own column.
- Rechecked 2026-12-26: the figure now has a separate column for the lower-bound counts and one for n; first prayer is from data/early-summary.md (median 2,271, quartiles 1,484 to 4,266, 23 ascender games recorded from the start; ordinary games 2,234, n=320) in place of the earlier "about 2,000" from events-story.md.
- Median-only rows (hollow dots): shop purchase 1,570 and sale 1,900, Elbereth 1,200 (events-progression.md, events-story.md: first-time medians "from games with the start recorded", 128 ascender and 201 near-ascender games begin at turn 1, per-event n not stored); altar conversion 5,960, n=17 games (events-progression.json altar_conversion); first altar offering 7,243, Kaplan-Meier over 61 of 142 start-covered games (altar-summary.json); first artifact 11,300 and first gift 13,100 (events-progression.md; the dumplog first gift is 12,815 in altar-summary, which chapters on altars use); first protection 13,200, 12 games (events-progression.md; events-story.md gives the same median for 22 games, a looser filter).
- First wish: the livelog gives 23,736 (351 ascender games, quartiles 9,218 and 36,582; near 13,210 from 429 games). events-progression.md says 25,400 from the dumplog wish lines; the visible text uses only 23,700 (the audit comment of the earlier draft wrongly said it gave both).
- Protection: first purchase in recordings that start the game is 13,200 (12 games). All purchases, ascenders, median 27,831 at XL 14, Dlvl 12, median offer 6,133 (gold-summary.md): a median over repeat purchases, mostly from late recordings, so it is not compared with the first-purchase figure in the text.
- Invocation to Astral recomputed per game from late2-timeline.json: 382 games, median 2,412 (quartiles 2,025 and 3,076).
- Gehennom stay recomputed per game from data/late2-timeline.json: end turn minus first "entered Gehennom" turn, 382 ascender games median 17,400 (quartiles 12,400 and 24,800) and 377 near-ascender games median 10,636 (3,447 and 18,558). The earlier 19,000 and 5,700 were differences of medians over different populations; dropped.
- Near-ascender medians come from different subsets at each stage (571 games for the Mines, 377 for Gehennom, 77 for the Astral Plane); the near first-polypile diamond is 37,500 from 8 games (the union reading gives 10,600, n=17), not comparable.
- Mechanical claim: the Quest portal level can be entered at any level; the leader turns you away below experience level 14 (quest.h MIN_QUEST_LEVEL 14, quest.c: ulevel < MIN_QUEST_LEVEL). The data agrees: access is granted at XL 14 (late1-summary.md); entry to access has a median gap of 7,312 turns.
- Left out as unverifiable: any "turn limit" or pace rule; none exists in the source and the data cannot show one. Minimum safe XL or HP at each gate (Sokoban, Mines' End, Quest, Medusa) is not in the data; the XL at Quest access (14) is the only gate measured.
-->
<!-- TODO-data: IQR and n for the shop, Elbereth, artifact and gift medians; share of ascenders who make an altar offering (first-offering counts only games recorded from the start); Dlvl and XL at each milestone (only XL at the Quest gate is in the data). -->

{{figure:timeline-strip}}

*Median turn of each milestone for 383 ascensions, with the middle half as a bar, the near-ascender median as a diamond, n at the right, and in the third column the count out of 32 well-recorded games that show the event, a lower bound. Shading marks before turn 10,000, 10,000 to 30,000 and after 30,000.*

This chapter shows the order of work in an ascension, so that each later chapter can say where it belongs. The near-ascenders, players who killed Medusa, entered Gehennom or reached Dlvl 20 and did not win, reached each stage at about the same time as the ascenders or a little sooner. The data shows when they got there, not why they stopped. How the numbers were made is in [the next chapter](#how-to-read-the-numbers).

Turn counts here are the T on the status line. The middle half of any milestone is wide: Gehennom is entered at a median of turn 37,300, but a quarter of ascenders are there before 30,700 and a quarter after 47,000. Read the strip as a sequence, not a schedule.

| Stage | Ascenders: median turn (middle half) | n | Share of all 383 ascenders | Seen in 32 well-recorded games (lower bound) | Near-ascenders: median |
|---|---|---|---|---|---|
| Enter the Mines | 1,160 (720 to 1,880) | 382 | 100% | | 1,200 |
| Reach Minetown | 3,500 (2,460 to 5,120) | 382 | 100% | | 3,270 |
| First holy water (Dlvl 5, XL 8) | 6,800 (3,900 to 11,800) | 27 | | 20 | 4,600 |
| First altar offering (Dlvl 4, XL 5) | 7,200 | 61 | | | 6,050 |
| Enter Sokoban | 9,500 (6,460 to 13,960) | 380 | 99% | | 7,800 |
| First marker scroll written (Dlvl 6, XL 9) | 9,900 (5,200 to 15,100) | 15 | | 14 | 8,100 |
| Mines' End luckstone | 13,800 (9,570 to 19,590) | 338 | 88% | | 12,300 |
| Sokoban prize | 14,800 (11,390 to 21,510) | 336 | 88% | | 13,500 |
| First polypile by zapping (Dlvl 10, XL 12) | 22,400 (16,100 to 33,000) | 9 | | 12 | 37,500 (8 games, not comparable) |
| First wish | 23,700 (9,200 to 36,600) | 351 | 92% | | 13,200 |
| Enter the Quest portal level | 24,100 (17,750 to 32,370) | 382 | 100% | | 20,200 |
| Kill Medusa | 31,800 (26,000 to 40,200) | 379 | 99% | | 29,300 |
| The Quest leader accepts you (XL 14) | 32,400 (26,840 to 40,020) | 381 | 99% | | 29,200 |
| Enter Gehennom | 37,300 (30,700 to 47,000) | 382 | 100% | | 34,500 |
| Invocation | 53,000 (43,100 to 66,100) | 382 | 100% | | 47,100 |
| Astral Plane | 56,200 (45,300 to 68,600) | 383 | 100% | | 50,600 |

The near-ascender column gets thinner as it goes down: of 571 games, 90% enter the Quest, 66% reach Gehennom and 14% reach the Astral Plane, so the late medians belong to the few who got there. Near-ascenders' first wish is 10,000 turns earlier than the ascenders'; the data does not say what gave them those wishes.

### Before turn 10,000: the same opening, then the altar

Near-ascenders play the first 2,000 turns the way ascenders do; ordinary games do not ([the opening](#opening)). Ascenders enter the Mines at about turn 1,160 and reach Minetown at 3,500, within 300 turns of the near-ascenders. The first offerings on an altar come around Dlvl 4 at turn 7,000 or so, and holy water follows at about the same time, in Dlvl 5 at experience level 8. Sokoban is entered at 9,500, 1,700 turns later than the near-ascenders enter it. The marker scroll closes this block: in the 15 games recorded from the start, the first one is written at about turn 9,900.

### Turns 10,000 to 30,000: the long middle

This is the part of the strip that needs the most caution, since recordings of it are the thinnest. The first artifact arrives at about 11,300 and the first sacrifice gift at 13,100. The luckstone and the Sokoban prize come at about 13,800 and 14,800, each in 88% of ascenders against about 80% of the others. Ascenders' first protection purchase from a priest is at about turn 13,200 (12 games recorded from the start; near-ascenders 4,700). Later purchases are bigger and deeper, a median of 6,100 gold at XL 14, but most late recordings come from late games, so that is not a schedule. Polymorph piles start at about 22,400 on strict evidence (9 games); a looser reading puts the first at 16,100. The first wish comes at a median of 23,700, and the middle half runs from turn 9,200 to 36,600. You can enter the Quest portal level at any experience level, at a median of turn 24,100, but the leader will not talk to you below level 14 and sends you back. Ascenders are accepted at about turn 32,400, a median of 7,300 turns after they enter.

### After turn 30,000: Medusa to the ascension

Genocide begins at about 30,200 (88% of ascenders), Medusa dies at 31,800 and the Bell of Opening is in hand at 34,400. Gehennom starts at 37,300. From there an ascender plays a median of 17,400 more turns to the end; the 377 near-ascenders who entered Gehennom lasted a median of 10,600. Vlad falls at 46,500, the Wizard at 52,700, the invocation comes at 53,000 and the Astral Plane at 56,200. Between the invocation and the Astral Plane a game takes a median of 2,400 more turns (middle half 2,000 to 3,100; see [the invocation and the planes](#invocation-and-planes)). The median ascension is turn 56,400, with a middle half of 45,300 to 68,900.

### What to do with this

Use the strip as an order of work. If you are at turn 8,000 with no Sokoban, you are normal; if you are at turn 30,000 with no Quest access, you are also normal, and many winners were. The data shows no deadline. The early, repeatable things come first because the dungeon is still easy: the luckstone and prize from [Sokoban](#sokoban), [holy water](#holy-water) and the [altar](#altars).
