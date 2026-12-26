## Your character {#your-character}

<!-- audit
2026-12-26 sources and checks:
- Cohort for every role number and the figure (tools/brief_fig_02.py, tools/cohort_util.py, data/xlogfile.nh500): games that reached turn 1,000, by accounts with at most 100 such games: 17,558 games, 1,410 accounts. Not the 100-turn cohort: with a 100-turn floor the share of Wizards, Priests and Tourists rises sharply (all 146,517 xlog rows: Wizard 39.3%, Priest 20.4%, Tourist 15.0%, Archeologist 5.1%, Valkyrie 5.1%) because many short games are abandoned starts. Use the 1,000-turn cohort so the three columns share one denominator.
- Share of games by role (cohort): Wizard 27.6, Valkyrie 18.2, Archeologist 8.2, Barbarian 6.6, Rogue 5.9, Tourist 5.7, Priest 5.2, Knight 5.1, Samurai 4.5, Monk 4.2, Healer 3.5, Ranger 3.3, Caveman 1.8. Race: human 62.2, elf 13.6, dwarf 12.7, gnome 6.8, orc 4.8. Starting alignment: neutral 34.7, lawful 34.5, chaotic 30.9.
- Early death = dead (not quit, not ascended, not escaped) before turn 2,000, of games that reached turn 1,000 (5,416 of 17,558, 31%; the 394 quits are in the denominator). By role: Monk 23.8, Barbarian 23.9, Valkyrie 26.2, Samurai 29.9, Wizard 31.1, Tourist 31.9, Archeologist 33.2, Ranger 33.3, Rogue 35.0, Caveman 36.3, Priest 36.4, Knight 36.4, Healer 40.3.
- Ascended, same denominator (335 of 17,558, 1.9%; n ascended / games): Wizard 54/4,853 1.11%, Valkyrie 43/3,199 1.34, Archeologist 18/1,434 1.26, Barbarian 30/1,165 2.58, Rogue 25/1,041 2.40, Tourist 37/995 3.72, Priest 24/920 2.61, Knight 19/900 2.11, Samurai 24/792 3.03, Monk 17/744 2.28, Healer 13/618 2.10, Ranger 15/580 2.59, Caveman 16/317 5.05 (Wilson 95% about 3.1 to 8.0: the visible text says "highest, on few games" only through the figure's interval bar). The cohort excludes accounts with more than 100 such games, the book's standard cohort.
- Players choose roles, so rates mix who picks a role with the role. Caveman and Samurai look strong, but ascension counts are small (16 and 24).
- Growth table (turn 2,000/5,000/10,000/15,000; ascenders / ordinary; median XL, max HP, AC): data/v2/analysis-compare.md and data/early-summary.md, v2 refresh of 2026-12-26: 2,000 4/35/3 vs 4/35/6 (n 113 / 467); 5,000 7/53.5/-1 vs 7/53/2; 10,000 9/75/-6 vs 8.5/66.5/-0.5; 15,000 10/88.5/-6.5 vs 9/66.5/0.5. Ordinary = games of 5,000+ turns that ended above Dlvl 20 without Gehennom; those who last to 10,000 and 15,000 are 31% and 10% of them, so the later rows compare ascenders with the strongest of the rest. Weak-from-hunger ratio ascender/ordinary 0.43 (0.21 to 0.81) per observed turn in the first 5,000 turns, Faint 0.09.
- Early killers (xlogfile, dead before turn 2,000, 5,416 games): giant bat 295, dwarf 291, gnome 214, gnome lord 204, small mimic 193, rothe 161, hobbit 135, giant ant 118, little dog 118, kitten 118.
- Food: no number in visible text. "Rarely let Hungry become Weak" follows the Weak ratio above (they are Weak less than half as often); the corpse and lembas/K-ration habits are from the old opening chapter (data/events-progression.md, data/early-summary.md), not re-derived here.
- 2026-12-26 new chapter, split from the old "opening: Dlvl 1 to 4" chapter (brief/old/02-opening.md): added the three-panel role figure, role popularity, race and alignment shares and ascension rate for every role; kept the pace table and the early killers; dropped the early-death lead sentence about "three in ten" in favour of the role table.
-->

Roles are very unevenly played. Wizards are more than a quarter of all games that last past turn 1,000 and Valkyries nearly a fifth; together that is almost half. Archeologists come next at one in twelve, then Barbarians, Rogues, Tourists, Priests and Knights at five to seven percent each. Cavemen are the rarest, under two percent. Race is lopsided too: humans are 62%, then elves, dwarves, gnomes and orcs. Alignment is split almost evenly in thirds.

{{html:role-stats}}

*Click a column heading to sort. Games that reached turn 1,000; "survives to" is the share still alive at that turn.*

### Which role is hardest

The roles that survive the first 2,000 turns best are Monks and Barbarians (24% die early) and Valkyries (26%). Wizards (31%), Tourists (32%) and Archeologists (33%) are in the middle. Healers are worst at 40%, with Priests and Knights close behind at 36%. Across all roles 31% of characters that reach turn 1,000 are dead before turn 2,000.

Early death does not predict winning. Tourists die early about as often as Wizards but ascend three times as often: 3.7% against 1.1%. Valkyries, the safest of the common roles, ascend 1.3% of the time, and so do Archeologists. Barbarians, Priests and Rangers ascend about 2.6%, Samurai 3.0%, and Cavemen top the list at 5%, on far fewer games.

Players choose their roles, so these rates mix skill with role: pick the role you enjoy and use the early-death figures only to know how careful to be in the first 2,000 turns. A Healer, Priest or Knight has the most to fear early; a Monk or Barbarian forgives more.

### How fast the character grows

By turn 2,000 a strong player has the same level and hit points as an ordinary one, but about three points better armor class, and is Weak from hunger less than half as often. The hit point lead opens after turn 5,000. These are typical values to measure yourself against:

| Turn | | XL | Max HP | AC |
|---|---|---|---|---|
| 2,000 | ascenders | 4 | 35 | 3 |
| | ordinary | 4 | 35 | 6 |
| 5,000 | ascenders | 7 | 53.5 | -1 |
| | ordinary | 7 | 53 | 2 |
| 10,000 | ascenders | 9 | 75 | -6 |
| | ordinary | 8.5 | 66.5 | -0.5 |
| 15,000 | ascenders | 10 | 88.5 | -6.5 |
| | ordinary | 9 | 66.5 | 0.5 |

*Typical character at each turn. Ordinary players who last to 10,000 turns are a third of their group, so the later rows compare ascenders with the strongest of the rest.*

If your armor class is still 6 or worse at turn 2,000, that is the thing to fix first.

Strong players rarely let Hungry turn into Weak. Early on they eat the corpses of what they kill (newts, lichens, jackals); later they carry light food, lembas wafers and K-rations, instead of heavy food rations.

### What kills early characters

Giant bats, dwarves, gnomes, gnome lords, small mimics, rothes and hobbits, in that order of toll.
