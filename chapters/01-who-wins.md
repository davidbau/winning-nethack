# Part One: The Numbers

## What is the strongest character?

<!-- audit
2026-12-25: data source is the public NAO 5.0 xlogfile (alt.org/nethack/xlogfile.nh500, downloaded 2026-12-25, 146,517 rows, versions 5.0.0 and 5.0.1). Cohort and queries are in tools/analyze.py.
- "committed" = turns >= 1000. Shorter games are mostly quits and tests: 36,677 of 146,517 games reached 1,000 turns.
- accounts with more than 100 committed games (78 of them, 19,119 games) are dropped. They are one-role grinders and bots: the top account is 772 Tourists, the next 762 Rangers. With them in, Wizards are 57,594 of 146,517 games.
- "killed Medusa" is the achievement "defeated_medusa" in the achieveX field (topten.c, ACH_MEDU). Ascension is death == "ascended".
- intervals are 95% Wilson intervals.
-->

Valkyrie and Wizard are by far the most played roles: 8,052 of the 17,558 games on NAO that lasted at least 1,000 turns. Together they killed Medusa 244 times and ascended 97 times.

{{figure:roles-games}}

Now the other way around: the share of each role's games that kill Medusa, and the share that ascend.

{{figure:roles-medusa}}

{{figure:roles-ascend}}

*Lines are 95% intervals; they overlap widely in the middle.*

Monk, Samurai, Caveman and Barbarian reach Medusa most often. Wizard and Archeologist reach her least. The middle of the list is too close to rank, and the most played roles are not the strongest ones: Valkyrie is the usual advice to beginners, so her numbers include a lot of first games. These players choose their own character, so a role that does well may be strong or may just attract strong players. Caveman's wide interval comes from only 317 games.

Overall 696 games killed Medusa (4.0%) and 335 ascended (1.9%).

### Race

Human characters kill Medusa in 4.5% of games, against 2.9% to 4.0% for the other races. The clearest case is the Valkyrie: human Valkyries killed Medusa in 5.4% of 1,563 games and ascended 28 times, and dwarvish Valkyries in 2.5% of 1,636 games and ascended 15 times. If you are choosing for a first ascension, take the human Valkyrie.

Alignment and gender make no measurable difference: lawful 4.2%, neutral 3.8% and chaotic 3.8% killed Medusa, and female 4.2% against male 3.8%.
