# Part One: The Numbers

## Who wins

Every player has a favorite role, and every guide has a ranking. This one has the records: 146,517 games played on NAO since 5.0 went up, of which 17,558 lasted at least 1,000 turns and came from accounts that played no more than a hundred such games. Those are the games counted here. They contain 335 ascensions, 696 Medusa kills, and enough of every role to say something about each.

<!-- audit
2026-12-25: data source is the public NAO 5.0 xlogfile (alt.org/nethack/xlogfile.nh500, downloaded 2026-12-25, 146,517 rows, versions 5.0.0 and 5.0.1). Cohort and queries are in tools/analyze.py.
- "committed" = turns >= 1000. Shorter games are mostly quits and tests: 36,677 of 146,517 games reached 1,000 turns.
- accounts with more than 100 committed games (78 of them, 19,119 games) are dropped. They are one-role grinders and bots: the top account is 772 Tourists, the next 762 Rangers. With them in, Wizards are 57,594 of 146,517 games.
- "killed Medusa" is the achievement "defeated_medusa" in the achieveX field (topten.c, ACH_MEDU). Ascension is death == "ascended".
- intervals are 95% Wilson intervals.
-->

A warning first. These are NAO players, not a random sample of everyone who might play, and the character is picked by the player. A role that looks strong may be strong, or may be chosen by strong players. Where I can separate the two, I do.

### Medusa is the best single measure

An ascension is rare enough (1.9% of games here) that a role with a few hundred games has a very wide range of plausible rates. Killing Medusa is twice as common, and Medusa sits about halfway down the dungeon, past the point where a character has to be properly equipped. If you want to compare roles, this is the number with enough data behind it.

{{figure:roles-medusa}}

*Roles by the share of games that kill Medusa. Lines are 95% intervals; they overlap widely in the middle.*

The ends are clear and the middle is not. Monk, Samurai, Caveman and Barbarian kill Medusa in 6% to 7% of their games. Wizard (2.5%) and Archeologist (2.7%) manage fewer than half of that, and their intervals don't reach the leaders'. Everything between, from Healer to Tourist, runs 3.7% to 5.0%, and I would not rank one of those above another on this evidence.

The most-played role is not a good guide. Valkyrie, the usual recommendation for a first game, was 28% of the games from accounts with five or fewer committed games, so the Valkyrie numbers lean toward newer players.

### Experience is mixed into every role

Accounts with at least six committed games should be a better look at what a role can do. Taking only those, the order barely changes: Monk 7.2%, Samurai 7.1%, Caveman 6.8%, Barbarian 6.5% at the top, then Tourist, Knight and Ranger near 5%, then a bunch near 4%, and Wizard last at 2.5% with 4,531 games behind it. A weak role that attracts beginners would have risen when beginners were removed. Wizard and Archeologist did not.

Ascensions per game show the same ends but are noisier.

{{figure:roles-ascend}}

*Roles by the share of games that end in ascension. Caveman's wide interval comes from only 317 games.*

### Where roles differ is after Medusa

Of the 696 games that killed Medusa, 335 went on to ascend: 48%. The rate by role is more spread than anything before Medusa.

| Role | Killed Medusa | Went on to ascend |
|---|---:|---:|
| Caveman | 20 | 80% |
| Tourist | 49 | 76% |
| Priest | 37 | 65% |
| Rogue | 41 | 61% |
| Ranger | 25 | 60% |
| Healer | 23 | 57% |
| Archeologist | 39 | 46% |
| Samurai | 52 | 46% |
| Wizard | 119 | 44% |
| Barbarian | 70 | 43% |
| Knight | 45 | 42% |
| Monk | 51 | 33% |
| Valkyrie | 125 | 34% |

The samples are small (20 to 125), so single rows can move a lot. What stands out is the spread. Caveman, Tourist and Priest convert about two thirds of the time or better, while Monk and Valkyrie convert a third. Part of that is who plays those roles: a player who finishes a Tourist game has shown some care. The rest is a warning that killing Medusa is no proof of readiness for what follows. A character that gets this far on hit points alone still has to be built for the Castle and the Valley. The [deep chapters](#medusa-the-castle-and-the-way-down) are about that.

### Races: human, and not much else

Human characters kill Medusa in 4.5% of games, against 2.9% to 4.0% for the other races. Humans are also most of the sample (10,917 of 17,558), and most players who choose human choose it on purpose.

The clearest case is the Valkyrie, who can be human or dwarvish. Human Valkyries killed Medusa in 5.4% of 1,563 games and ascended 28 times. Dwarvish Valkyries killed Medusa in 2.5% of 1,636 games and ascended 15 times. The Wizard splits the same way between human (2.6%), elf (2.5%), gnome (1.9%) and orc (2.0%), but there the gaps are small.

I can't say from the data why the dwarvish Valkyrie does worse. Players may choose dwarves for reasons that correlate with skill, and the data doesn't separate that out. If you are choosing for a first ascension, I would pick human for a Valkyrie and take the extra Medusa chances.

### Alignment and gender don't matter

Lawful games killed Medusa in 4.2% of cases, neutral 3.8% and chaotic 3.8%. Female characters did 4.2% and male 3.8%. Those differences are within the intervals. Some roles are tied to an alignment or a gender anyway, and the rest is not a strategy question.

### What to do with this

- If this is your first ascension attempt, pick **Samurai, Barbarian or a human Valkyrie**. They give you strong fighting from turn one, and the numbers say they get to Medusa about twice as often as Wizards do.
- If you are experienced and want a challenge, a **Tourist or Caveman** who survives the early game converts to ascensions better than any other role in these records.
- The weakest results belong to **Wizard and Archeologist**. That is not a reason to avoid them, but a reason to expect a longer, more careful opening.

All of these are tendencies in a sample of players. The rest of this book is about what a character of any role needs to survive each stage.
