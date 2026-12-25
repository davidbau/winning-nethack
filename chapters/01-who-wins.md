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

Raw rates would mislead here, because the role is chosen by the player. Valkyrie is the role beginners pick and Caveman is rarely a beginner's choice, so a role's raw rate partly measures who plays it. The two plots below take the player out. Each fits the role together with the player's own skill and how many games they have played, and shows what a typical player of this pool would achieve with that role. The hollow circle is the raw rate for comparison.

{{figure:roles-medusa}}

{{figure:roles-ascend}}

According to our models, Samurai and Barbarian make slightly easier games than Valkyrie: 7.1% and 6.5% of their games kill Medusa, against 5.2%, and 2.7% and 2.3% ascend, against 1.9%. The intervals overlap, so this is a lean, not a ranking. All three are tanky fighters, and the edges are small. The Samurai is Fast from turn 1 and has a bow with a stack of ya. The Barbarian starts poison resistant, which takes the poison instadeath out of the early dungeon. The Valkyrie gets cold resistance and stealth by experience level 3 but no speed until level 7, and she is the role most beginners pick.

Contrary to popular belief, the Tourist is not the hardest ascension. By our calculations that honor belongs to the Archeologist, who ascends in under 1% of games, last of the 13 roles. The Tourist's hard part is the midgame, and 64% of Tourists die before turn 5,000. A Tourist who survives has gold for early protection from a Minetown priest, and later the Platinum Yendorian Express Card, which gives magic resistance and can recharge wands. Those serve it well in the endgame, and Tourists convert Medusa kills into ascensions better than any role but Caveman. The Archeologist starts weak and stays weak: 37% die on Dlvl 1 to 4, and its knowledge of scrolls and gems does not turn into strength later.

The most popular character, the Wizard, is also one of the hardest to play well. Only 14% of Wizards reach Sokoban and 3% get the Mines' End luckstone. The 54 who ascended all reached Minetown and a temple, 98% entered Sokoban, 91% took its prize and 93% brought home the luckstone. Almost all of them (61 of 66 in the dumplogs) ended with Magicbane, and they used more wishes than any other role to build the character, 8.1 on average against 4.4 to 5.9. A Wizard who does the whole early route is a different player from the other 99% of Wizards.

### Race

Human characters kill Medusa in 4.5% of games, against 2.9% to 4.0% for the other races. The clearest case is the Valkyrie: human Valkyries killed Medusa in 5.4% of 1,563 games and ascended 28 times, and dwarvish Valkyries in 2.5% of 1,636 games and ascended 15 times. If you are choosing for a first ascension, take the human Valkyrie.

Alignment and gender make no measurable difference: lawful 4.2%, neutral 3.8% and chaotic 3.8% killed Medusa, and female 4.2% against male 3.8%.
