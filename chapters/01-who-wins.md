# Part One: The Numbers

## What is the strongest character?

<!-- audit
2026-12-25: data source is the public NAO 5.0 xlogfile (alt.org/nethack/xlogfile.nh500, downloaded 2026-12-25, 146,517 rows, versions 5.0.0 and 5.0.1). Cohort and queries are in tools/analyze.py.
- "committed" = turns >= 1000. Shorter games are mostly quits and tests: 36,677 of 146,517 games reached 1,000 turns.
- accounts with more than 100 committed games (78 of them, 19,119 games) are dropped. They are one-role grinders and bots: the top account is 772 Tourists, the next 762 Rangers. With them in, Wizards are 57,594 of 146,517 games.
- "killed Medusa" is the achievement "defeated_medusa" in the achieveX field (topten.c, ACH_MEDU). Ascension is death == "ascended".
- intervals are 95% Wilson intervals.
- adjusted plots: tools/adjust.py fits, for each outcome, a logistic model with a role effect, a random intercept per account and the log of the game's number within the account (practice), by variational Bayes (statsmodels BinomialBayesMixedGLM). Each plotted rate is the average over the fitted spread of players, at the pool's average practice; intervals are 400 draws from the fitted posterior of the role effects and the player spread. Output: data/adjusted.json. Player sd on the log-odds scale: 1.63 (Medusa), 2.02 (ascension). Raw rates drawn as hollow circles.
- check: leave-one-role-out ratios against the same players' other roles agree with the fit (Valkyrie 1.9x and 1.5x, Barbarian 1.9x and 1.4x, Caveman 0.9x, Archeologist 0.6x and 0.5x).
-->

Valkyrie and Wizard are by far the most played roles: 8,052 of the 17,558 games on NAO that lasted at least 1,000 turns. Together they killed Medusa 244 times and ascended 97 times. Overall 696 games killed Medusa (4.0%) and 335 ascended (1.9%).

{{figure:roles-games}}

Raw rates would mislead here, because the role is chosen by the player. Valkyrie is the role beginners pick and Caveman is a role experts pick for fun, so a role's raw rate partly measures who plays it. The two plots below take the player out. Each fits the role together with the player's own skill and how many games they have played, and shows what a typical player of this pool would achieve with that role. The hollow circle is the raw rate for comparison.

{{figure:roles-medusa}}

{{figure:roles-ascend}}

Samurai and Barbarian are the best at reaching Medusa, with a human Valkyrie close behind: her raw 3.9% becomes 5.2%, because so many of her games are first games. Wizard, Archeologist and Healer are the weakest. Caveman looks best at ascending in the raw numbers, but nearly all of its ascensions came from players who had ascended other roles; adjusted, it falls into the pack with Tourist, Samurai, Rogue and Barbarian at about 2.3% to 2.7%. Archeologist is last at 0.9%. The intervals overlap through the middle, so I would only separate the top few and the bottom few.

### Race

Human characters kill Medusa in 4.5% of games, against 2.9% to 4.0% for the other races. The clearest case is the Valkyrie: human Valkyries killed Medusa in 5.4% of 1,563 games and ascended 28 times, and dwarvish Valkyries in 2.5% of 1,636 games and ascended 15 times. If you are choosing for a first ascension, take the human Valkyrie.

Alignment and gender make no measurable difference: lawful 4.2%, neutral 3.8% and chaotic 3.8% killed Medusa, and female 4.2% against male 3.8%.
