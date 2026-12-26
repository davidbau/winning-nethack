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
2026-12-26 cohort also leaves out accounts with more than 500 games of 100+ turns (one account, 1,935 short games, 1,475 of them 'slipped while mounting a saddled pony' by Knights: with it Knights looked 77% dead early; without, 46%; the same account moved the timeline's median from 1,777 to 1,600 and 10,000-turn survival from 8.3% to 7.7%). Numbers after exclusion (25,548 games): Wizard 29.4% of games, Valkyrie 15.9, Tourist 8.9, Archeologist 7.3, Barbarian 5.9, Rogue 5.9, Priest 5.3, Knight 4.8, Samurai 4.3, Monk 3.9, Healer 3.5, Ranger 3.2, Caveman 1.7; early death Healer 53.9, Priest 51.9, Rogue 51.5, Wizard 48.3, Caveman 49.5, Ranger 46.9, Knight 45.8, Tourist 44.1, Archeologist 44.7, Samurai 43.0, Monk 37.2, Valkyrie 35.8, Barbarian 35.7, all 44.7; ascended Caveman 3.65, Samurai 2.18, Barbarian 1.99, Ranger 1.86, Priest 1.77, Monk 1.71, Rogue 1.66, Tourist 1.62, Knight 1.55, Healer 1.46, Valkyrie 1.06, Archeologist 0.97, Wizard 0.72, all 1.3. Earlier cohort change from games of 1,000+ turns to games of 100+ turns (27,483 games; accounts still screened by their count of 1,000+ turn games): the 1,000-turn cutoff hid early deaths (Knight dead before 2,000: 36% -> 77%; games 900 -> 2,875). Role stats chart is interactive (tools/role_stats_template.html, built by tools/brief_fig_02.py): survives to turn 2,000/5,000/10,000/30,000 and reaches Dlvl 5/10/20 (xlog maxlvl; XL is not in the xlog). New shares: Wizard 28.2, Valkyrie 14.8, Knight 10.5, Tourist 8.3, Archeologist 6.8, Barbarian 5.5, Rogue 5.5, Priest 4.9, Samurai 4.0, Monk 3.6, Healer 3.4, Ranger 2.9, Caveman 1.6. Early death: Knight 76.9, Healer 56.6, Priest 51.9, Rogue 51.5, Wizard 49.9, Caveman 49.5, Ranger 46.9, Archeologist 44.7, Tourist 44.1, Samurai 43.0, Monk 37.2, Valkyrie 35.8, Barbarian 35.7; all 48.6. Ascended: Caveman 3.65, Samurai 2.18, Barbarian 1.99, Ranger 1.86, Priest 1.77, Monk 1.71, Rogue 1.66, Tourist 1.62, Healer 1.37, Valkyrie 1.06, Archeologist 0.97, Wizard 0.70, Knight 0.66; all 1.2.
-->

Roles are very unevenly played. Wizards are more than a quarter of all games that last past turn 100 and Valkyries about one in six; together that is over 45%. Tourists and Archeologists come next at seven to nine percent, then Barbarians, Rogues, Priests, Knights and Samurai at four to six percent each. Cavemen are the rarest, under two percent. Race is lopsided too: humans are 62%, then elves, dwarves, gnomes and orcs. Alignment is split almost evenly in thirds.

{{html:role-stats}}

*Click a column heading to sort, or a role to split it by race. Games that lasted past turn 100. "Survives to" is the share still alive at that turn, and the dropdown also offers the depth reached.*

### Which role is hardest

Nearly half of all characters are dead before turn 2,000. Healers (54%), Priests (52%) and Rogues (52%) do worst, Wizards (48%) are a little above average, and Barbarians, Valkyries and Monks do best, at about 36%. Knights, Samurai, Tourists and Archeologists fall in between.

Early death does not decide who wins. Cavemen ascend most often (3.7%), then Samurai (2.2%), Barbarians (2.0%) and Rangers (1.9%). Wizards (0.7%) and Archeologists (1.0%) ascend least, and Valkyries, the safest of the common roles, only 1.1%. Overall 1.3% of games that last past turn 100 end in an ascension.

Players choose their roles, so these rates mix skill with role: pick the role you enjoy and use the early-death figures only to know how careful to be in the first 2,000 turns.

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
