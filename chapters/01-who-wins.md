# Part One: The Numbers

## What is the strongest character?

<!-- audit
2026-12-25: data source is the public NAO 5.0 xlogfile (alt.org/nethack/xlogfile.nh500, downloaded 2026-12-25, 146,517 rows, versions 5.0.0 and 5.0.1). Cohort and queries are in tools/analyze.py.
- "committed" = turns >= 1000. Shorter games are mostly quits and tests: 36,677 of 146,517 games reached 1,000 turns.
- accounts with more than 100 committed games (78 of them, 19,119 games) are dropped. They are one-role grinders and bots: the top account is 772 Tourists, the next 762 Rangers. With them in, Wizards are 57,594 of 146,517 games.
- "killed Medusa" is the achievement "defeated_medusa" in the achieveX field (topten.c, ACH_MEDU). Ascension is death == "ascended".
- intervals are 95% Wilson intervals.
-->

Valkyrie and Wizard are by far the most played roles. Of 17,558 games on NAO that lasted at least 1,000 turns, the two make up almost half. Here is how many games each role played, and how many of those games killed Medusa and went on to ascend.

| Role | Games | Killed Medusa | Ascended |
|---|---:|---:|---:|
| Wizard | 4,853 | 119 | 54 |
| Valkyrie | 3,199 | 125 | 43 |
| Archeologist | 1,434 | 39 | 18 |
| Barbarian | 1,165 | 70 | 30 |
| Rogue | 1,041 | 41 | 25 |
| Tourist | 995 | 49 | 37 |
| Priest | 920 | 37 | 24 |
| Knight | 900 | 45 | 19 |
| Samurai | 792 | 52 | 24 |
| Monk | 744 | 51 | 17 |
| Healer | 618 | 23 | 13 |
| Ranger | 580 | 25 | 15 |
| Caveman | 317 | 20 | 16 |
| **All** | **17,558** | **696** | **335** |

Now the other way around: the share of each role's games that reach each milestone, and the share of Medusa killers who finish the game.

| Role | Killed Medusa | Ascended | Of Medusa killers, ascended |
|---|---:|---:|---:|
| Monk | 6.9% | 2.3% | 33% |
| Samurai | 6.6% | 3.0% | 46% |
| Caveman | 6.3% | 5.0% | 80% |
| Barbarian | 6.0% | 2.6% | 43% |
| Knight | 5.0% | 2.1% | 42% |
| Tourist | 4.9% | 3.7% | 76% |
| Ranger | 4.3% | 2.6% | 60% |
| Priest | 4.0% | 2.6% | 65% |
| Valkyrie | 3.9% | 1.3% | 34% |
| Rogue | 3.9% | 2.4% | 61% |
| Healer | 3.7% | 2.1% | 57% |
| Archeologist | 2.7% | 1.3% | 46% |
| Wizard | 2.5% | 1.1% | 45% |
| **All** | **4.0%** | **1.9%** | **48%** |

Monk, Samurai, Caveman and Barbarian reach Medusa most often. Wizard and Archeologist reach her least. The middle of the list is too close to rank. Past Medusa the roles separate: Caveman, Tourist and Priest finish about two thirds of the time or better, Monk and Valkyrie a third. The samples behind those last numbers are small, 20 to 125 Medusa kills per role, so single rows can move a lot.

The most popular roles are not the strongest ones. The two most played also have the lowest ascension rates among the big roles, and Valkyrie is the usual advice to beginners, so her numbers include a lot of first games. These players choose their own character, so a role that does well may be strong or may just attract strong players.

### Race

Human characters kill Medusa in 4.5% of games, against 2.9% to 4.0% for the other races. The clearest case is the Valkyrie: human Valkyries killed Medusa in 5.4% of 1,563 games and ascended 28 times, and dwarvish Valkyries in 2.5% of 1,636 games and ascended 15 times. If you are choosing for a first ascension, take the human Valkyrie.

Alignment and gender make no measurable difference: lawful 4.2%, neutral 3.8% and chaotic 3.8% killed Medusa, and female 4.2% against male 3.8%.
