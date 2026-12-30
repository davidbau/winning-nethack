# First strike: does waiting give strong players the first blow?

Made by `tools/firststrike_scan.py` (quadro scan of `~/nao/events/combat/scan3`, then `analyze`); validation on the 32-game ybc panel (exact keys and engine messages). Cohorts as in `data/combat-summary.md`: strong = ascended and near-ascended pieces (848 pieces, 203 accounts), ordinary = the ordinary cohort (515 pieces, 186 accounts); 1,000+ turn games, capped accounts excluded; intervals are 5th to 95th percentile over account resamples (2,000, fixed seed); "NOT DIFFERENT" means the strong and ordinary intervals overlap. Counts: 46,405 single-species episodes (25,676 strong, 20,729 ordinary), 118,009 episodes with other fights nearby, 5110 crowds (4088 fresh with a seen first contact).

## Findings

1. **The hypothesis is not supported as stated.** Strong players do not wait more and do not strike first more often against single monsters: the hero strikes first in 67% [65%-68%] of single-species episodes for strong players against 69% [67%-70%] for ordinary (NOT DIFFERENT), and the splits by monster speed, stage and experience level are NOT DIFFERENT. Only crowds show a difference: 63% [61%-65%] against 55% [51%-59%] (strong higher), a gap of +13.0 points [+4.3, +20.4] with stage, monster group and hero speed held fixed (raw +7.6); that gap does not come from waiting (finding 2).

2. **Waiting before the first contact is rare for both groups and no more common among strong players.** The last thing the hero did before the monster arrived next to it was a wait in 7% [5%-10%] of strong first contacts and 9% [7%-10%] of ordinary (NOT DIFFERENT); a step into the square next to the monster in 27% [25%-29%] and 23% [22%-25%] (NOT DIFFERENT); in 38% and 39% the monster appeared with no earlier sighting (NOT DIFFERENT). Across all decisions between first sighting and arrival, waits are 26% [22%-31%] against 34% [29%-38%] (NOT DIFFERENT) and steps toward the monster 33% [30%-36%] against 31% [29%-33%] (NOT DIFFERENT). In crowds the first contact follows a wait in 8% [7%-9%] of strong crowds against 14% [11%-16%] of ordinary (strong lower).

3. **The mechanism is real: a wait gives the hero the first blow far more often than a step into contact, for both groups.** After a wait the hero strikes first in 66% (strong) and 72% (ordinary); after a step into the adjacent square, 60% and 57%. Against monsters of speed 12 (hero at 12): after a wait 67% and 73%, after a step into contact 30% and 15%; against slower monsters 74% and 81% after a wait. On the ybc panel, where the typed key is known, the hero strikes first after a typed wait 91% and after a move or fight key 72%.

4. **Waiting does not guarantee the first blow.** Against monsters faster than the hero a wait gives the first blow in 51% (strong) and 60% (ordinary); by monster speed: 13 to 16 53% and 71%, 18 47% and 65%, 20 and above 50% and 42% (a monster with 12 movement left after closing attacks in the same turn; see the mechanics section). Against slow monsters a wait gives 72% and 76% (speed 6 to 9) and 88% and 90% (speed 1 to 5), not 100%: the hero must also attack on the next command, and monsters with weapons, breath, spit, gaze or spells strike from range. The labelled waits are also only 80% precise.

5. **Striking first lowers the cost, mostly by arithmetic.** Over the first 5 turns the hero loses 2.0 HP when it strikes first and 4.5 when the monster does (raw difference -2.91 HP [-3.22, -2.63]; held to monster species, stage and starting HP band -2.55 [-2.82, -2.33]); the monster is dead within 5 turns in 90% against 78%. The effect has the same size for strong and ordinary players. A hero that strikes first and kills in one blow takes no monster attack at all; a monster-first episode contains at least one monster attack by definition. This is selection plus mechanics, not a measure of what an extra blow is worth.

6. **Waiting costs no less HP than stepping up; the data show the opposite, and that is selection.** Among seen arrivals, with species, stage and starting HP band held fixed, the first 5 turns after a wait cost +0.66 HP [+0.29, +1.18] more than after a step into contact (strong +1.50 [+0.81, +2.65], ordinary -0.36 [-0.61, -0.05]). Players wait for fast and dangerous monsters and when something else is going on; the labels are also 80% precise (validation). The data cannot say what waiting would cost the same fight if the hero had stepped up.

7. **First strike and approach explain almost none of the strong-versus-ordinary gap in crowds.** On all crowds strong players have a minimum HP fraction of 0.83 against 0.71 and death within 50 turns of 2.2% against 5.2%. On fresh crowds with a seen first contact the min-HP gap is +0.117 [+0.090, +0.148]; conditioning on who struck first leaves +0.113 [+0.087, +0.141] (3% of the gap goes away [0% to 7%]), on the approach type +0.115 [+0.090, +0.144] (1%), on both +0.111 [+0.087, +0.136] (5%). For deaths within 50 turns (gap -0.027 [-0.041, -0.011]) first strike alone removes 9% [2% to 24%]. Holding stage and starting HP band fixed first makes the gap larger (+0.156 [+0.073, +0.230]: the strong meet harder crowds); adding first strike and approach then brings it to +0.105 [+0.062, +0.139], which removes 33% [-1% to 51%] of the controlled gap and 10% of the raw gap.

8. **Strong players attack stationary (asleep, unaware, waiting or statue) monsters at the same rate and throw or zap at them less.** A monster stood still for 2 or more turns before first contact in 13% [12%-14%] of strong single-species episodes and 15% [14%-16%] of ordinary (NOT DIFFERENT). When it did, the hero struck first in melee 73% [71%-76%] against 67% [64%-71%] (NOT DIFFERENT), with a missile, wand or spell 12% [10%-14%] against 21% [17%-25%] (strong lower), and the monster struck first 15% [13%-17%] against 12% [11%-13%] (strong higher). How often a hero walks past a stationary monster without any fight cannot be read from the screens: pets drawn without highlight, statues drawn as monster letters and peacefuls dominate the stationary letters the hero comes next to (table Q5).

9. **Speed matters more than skill.** The hero strikes first in 73% of episodes against slower monsters, 54% against equal and 51% against faster ones (strong, hero at 12; ordinary 74%, 56%, 54%; every pair NOT DIFFERENT). Strong players are more often fast themselves (45% of their episodes at hero speed above 12 against 29%), which the table by monster speed holds constant.

10. **What the data cannot show:** keys, intent, and what a wait would have cost the same fight (section Q6 below). The expert habit the hypothesis describes may exist in a way the screens cannot see (waiting at a doorway, fighting from a corridor, letting the pet engage first); crowds already show that strong players choose their stand square differently (`data/crowds-summary.md`), and this analysis finds that choice is not the same thing as the first blow.

Verdict: not supported. The first-blow mechanism works as the C source says (a wait gives the first blow where a step into contact gives it away), but strong and ordinary players wait equally rarely and strike first equally often against single monsters; their crowd advantage in first strikes is real but does not come from waiting, and it explains almost none of their lower crowd risk.

## Mechanics in the C source (nethack-c/upstream/src)

- Turn order (`allmain.c` moveloop_core): the hero acts, `u.umovement -= NORMAL_SPEED`, then `movemon()` runs every monster that has 12 or more movement, repeated while any monster can still move and the hero has less than 12. At each new turn (`mcalcmove` for monsters, `u_calc_moveamt` for the hero) everyone is given movement: the hero 12 (Fast: +12 on 1/3 of turns; Very Fast: +12 on 2/3), monsters their table speed. So within a turn the hero moves first and monsters answer.
- `mcalcmove` (mon.c): monster speed is randomly rounded to a multiple of 12 each turn: speed 6 moves on a random half of turns (12 or 0), speed 18 gets 12 or 24 (24 half the time), speed 24 always two moves; slowed and hasted monsters are scaled first. A hero at speed 12 cannot be outrun by a speed-12 monster and cannot predict a free turn against any monster whose speed is not a multiple of 12.
- `dochug` (monmove.c): a monster that moves (`m_move` returns MMOVE_MOVED) does not melee in that same move: after the move it returns 0 unless it is not next to the hero and has a ranged attack, a weapon attack or an offensive item ("Monsters can move and then shoot on same turn; our hero can't"). So a speed-12 monster that closes the distance spends its move arriving and the hero strikes first. A faster monster with a second move left in the same `movemon` pass arrives and attacks before the hero acts: the chance is (speed - 12)/12 per turn for speeds between 12 and 24, and 1 at speed 24.
- A monster that starts its move next to the hero attacks (`mattacku`) unless it is fleeing, confused, stunned, an invisible one that skips 1/3 of its moves, blind (1/4), a wanderer (1/4), a leprechaun without gold to take, peaceful or scared (`onscary`, Elbereth). So the hero who steps into the square next to an awake hostile of speed 12 or more gives it the first attack: it is adjacent at the start of its move.
- Ranged attackers (`ranged_attk_available`, AT_WEAP with a missile, breath, spit, gaze, spells, wands) attack from distance in the same move in which they close. Waiting does not give the first blow against them, and in a straight line they strike first.
- Sleeping monsters (`msleeping`) skip their whole move unless `disturb()` wakes them: hero in line of sight and within 10 squares, no Stealth (Valkyries, Elves in cloaks, and others have it), and the monster is a dog or human letter, or (1 in 7 and not mimicking). Waiting gives nothing against a sleeper; walking up wakes it 1 time in 7 per monster move when the hero is not stealthy, so walking up to and striking a sleeper first is almost always the hero's blow. Peacefuls never start an episode.
- Counted waits (`n20s`) are interrupted by `monster_nearby()` when a hostile comes next to the hero and by `dochugw` when one comes into view, so the hero regains the first command on arrival; a hero who waits adjacent to a monster that has not yet attacked loses the advantage on the next turn.
- When waiting guarantees the first blow: awake hostile, no ranged or weapon attack, speed at most the hero's (12 for most), closing from 2 or more squares with a clear path. It fails against speed above 12 (partly), against ranged attackers, against monsters that do not approach (fleeing, wandering, waiting for the hero: `STRAT_WAITFORU`), against monsters that cannot see the hero (they approach less) and in the hero's Fast turns only in the hero's favour.

## Tables

### Q1. Who strikes first

| hero strikes first | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| single-species episodes | 67% [65%-68%] | 69% [67%-70%] | 25,676 / 20,729 | NOT DIFFERENT |
| episodes with other fights nearby | 63% [62%-65%] | 67% [66%-68%] | 87,191 / 30,818 | strong lower |
| all episodes | 64% [63%-66%] | 68% [67%-69%] | 112,867 / 51,547 | strong lower |

| single-species episodes: hero strikes first | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| contact by melee (hero melee or monster melee) | 66% [64%-68%] | 66% [65%-68%] | 22,783 / 17,728 | NOT DIFFERENT |
| monster seen before contact (not "appeared") | 68% [66%-69%] | 70% [69%-72%] | 16,014 / 12,569 | NOT DIFFERENT |
| monster seen and next to the hero by arrival | 65% [62%-66%] | 66% [65%-67%] | 12,130 / 9,344 | NOT DIFFERENT |
| "appeared" (no sighting before contact) | 65% [63%-67%] | 66% [64%-68%] | 9,662 / 8,160 | NOT DIFFERENT |
| contact at range | 77% [74%-80%] | 82% [79%-86%] | 3,884 / 3,225 | NOT DIFFERENT |

| single-species episodes: first strike is | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| hero melee | 59% [57%-61%] | 57% [54%-59%] | 25,676 / 20,729 | NOT DIFFERENT |
| hero missile, ray or spell | 8% [6%-10%] | 12% [10%-14%] | 25,676 / 20,729 | NOT DIFFERENT |
| monster melee | 30% [28%-32%] | 29% [27%-30%] | 25,676 / 20,729 | NOT DIFFERENT |
| monster at range (breath, spit, gaze, spell, or no letter next to the hero) | 3% [2%-5%] | 3% [2%-4%] | 25,676 / 20,729 | NOT DIFFERENT |

| monster speed against a hero at speed 12 (single-species) | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| slower | 73% [71%-74%] | 74% [73%-75%] | 8,562 / 10,218 | NOT DIFFERENT |
| equal | 54% [51%-57%] | 56% [53%-58%] | 3,031 / 2,681 | NOT DIFFERENT |
| faster | 51% [48%-53%] | 54% [51%-56%] | 2,634 / 1,816 | NOT DIFFERENT |

| monster speed (hero 12, single-species) | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| speed 1-5 | 89% [88%-90%] | 91% [90%-92%] | 2,695 / 3,488 | NOT DIFFERENT |
| speed 6-9 | 65% [63%-67%] | 66% [64%-67%] | 5,265 / 6,294 | NOT DIFFERENT |
| speed 10-11 | 63% [60%-67%] | 67% [63%-70%] | 602 / 436 | NOT DIFFERENT |
| speed 12 | 54% [51%-57%] | 56% [53%-58%] | 3,031 / 2,681 | NOT DIFFERENT |
| speed 13-16 | 56% [52%-59%] | 63% [60%-66%] | 1,361 / 912 | strong lower |
| speed 18 | 51% [48%-54%] | 58% [53%-62%] | 622 / 414 | NOT DIFFERENT |
| speed 20+ | 40% [36%-43%] | 34% [30%-38%] | 651 / 490 | NOT DIFFERENT |

| stage (Dlvl at start) | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| Dlvl 1-4 | 67% [64%-70%] | 69% [67%-70%] | 6,492 / 12,133 | NOT DIFFERENT |
| Dlvl 5-9 | 69% [67%-71%] | 69% [67%-70%] | 8,642 / 7,481 | NOT DIFFERENT |
| Dlvl 10+ | 64% [62%-66%] | 66% [63%-69%] | 9,954 / 1,088 | NOT DIFFERENT |

| experience level | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| XL 1-5 | 65% [61%-68%] | 68% [66%-70%] | 5,589 / 11,079 | NOT DIFFERENT |
| XL 6-9 | 70% [68%-72%] | 69% [68%-70%] | 7,408 / 8,565 | NOT DIFFERENT |
| XL 10-13 | 66% [64%-68%] | 65% [63%-68%] | 5,579 / 1,052 | NOT DIFFERENT |
| XL 14+ | 65% [61%-67%] | 76% [75%-100%] | 7,100 / 33 | strong lower |

| stage and speed class (hero 12) | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| Dlvl 1-4, slower | 74% [71%-76%] | 74% [73%-76%] | 3,105 / 6,468 | NOT DIFFERENT |
| Dlvl 1-4, equal | 50% [46%-53%] | 55% [52%-58%] | 948 / 1,829 | NOT DIFFERENT |
| Dlvl 1-4, faster | 51% [46%-56%] | 54% [50%-57%] | 457 / 783 | NOT DIFFERENT |
| Dlvl 5-9, slower | 74% [71%-76%] | 75% [73%-76%] | 2,879 / 3,457 | NOT DIFFERENT |
| Dlvl 5-9, equal | 59% [53%-63%] | 58% [54%-61%] | 825 / 773 | NOT DIFFERENT |
| Dlvl 5-9, faster | 52% [48%-56%] | 54% [51%-58%] | 887 / 909 | NOT DIFFERENT |
| Dlvl 10+, slower | 70% [68%-72%] | 71% [66%-76%] | 2,500 / 290 | NOT DIFFERENT |
| Dlvl 10+, equal | 53% [49%-56%] | 56% [43%-68%] | 1,164 / 77 | NOT DIFFERENT |
| Dlvl 10+, faster | 49% [46%-52%] | 47% [38%-55%] | 1,206 / 103 | NOT DIFFERENT |

| crowds: hero strikes first | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| crowds, first contact seen (all) | 62% [60%-64%] | 55% [51%-59%] | 3,931 / 860 | strong higher |
| crowds starting fresh (no earlier fight with these species) | 63% [61%-65%] | 55% [51%-59%] | 3,320 / 768 | strong higher |
| fresh crowds, Dlvl 1-4 | 63% [57%-68%] | 53% [47%-59%] | 204 / 285 | NOT DIFFERENT |
| fresh crowds, Dlvl 5-9 | 62% [58%-67%] | 59% [54%-63%] | 520 / 365 | NOT DIFFERENT |
| fresh crowds, Dlvl 10+ | 63% [60%-66%] | 48% [36%-61%] | 2,081 / 112 | NOT DIFFERENT |
| fresh crowds, hero at speed 12 | 59% [56%-62%] | 53% [49%-58%] | 1,655 / 501 | NOT DIFFERENT |
| fresh crowds, hero faster than 12 | 67% [65%-69%] | 58% [52%-65%] | 1,665 / 267 | NOT DIFFERENT |

### Q2. The approach

| what the hero did just before the monster arrived next to it (share of single-species first contacts) | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| wait | 7% [5%-10%] | 9% [7%-10%] | 25,676 / 20,729 | NOT DIFFERENT |
| step to adjacent | 27% [25%-29%] | 23% [22%-25%] | 25,676 / 20,729 | NOT DIFFERENT |
| step toward (monster closes) | 7% [6%-8%] | 7% [6%-8%] | 25,676 / 20,729 | NOT DIFFERENT |
| sidestep or step away | 2% [2%-3%] | 3% [3%-3%] | 25,676 / 20,729 | NOT DIFFERENT |
| throw, zap or cast | 1% [1%-1%] | 1% [1%-1%] | 25,676 / 20,729 | NOT DIFFERENT |
| item or prayer | 1% [1%-2%] | 1% [1%-2%] | 25,676 / 20,729 | NOT DIFFERENT |
| fighting something else | 1% [1%-1%] | 1% [0%-1%] | 25,676 / 20,729 | strong higher |
| appeared (not seen before) | 38% [35%-40%] | 39% [38%-41%] | 25,676 / 20,729 | NOT DIFFERENT |
| contact at range | 15% [12%-19%] | 16% [13%-18%] | 25,676 / 20,729 | NOT DIFFERENT |

| same, among monsters seen before arriving next to the hero | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| wait | 16% [11%-21%] | 19% [16%-22%] | 12,130 / 9,344 | NOT DIFFERENT |
| step to adjacent | 58% [53%-61%] | 52% [50%-55%] | 12,130 / 9,344 | NOT DIFFERENT |
| step toward (monster closes) | 15% [13%-16%] | 16% [15%-18%] | 12,130 / 9,344 | NOT DIFFERENT |
| sidestep or step away | 5% [4%-5%] | 6% [5%-7%] | 12,130 / 9,344 | NOT DIFFERENT |
| throw, zap or cast | 2% [2%-2%] | 2% [2%-3%] | 12,130 / 9,344 | NOT DIFFERENT |
| item or prayer | 3% [2%-4%] | 2% [1%-4%] | 12,130 / 9,344 | NOT DIFFERENT |
| fighting something else | 2% [2%-3%] | 1% [1%-2%] | 12,130 / 9,344 | strong higher |

| hero strikes first, by approach | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| wait | 66% [62%-71%] | 72% [67%-78%] | 1,885 / 1,801 | NOT DIFFERENT |
| step to adjacent | 60% [58%-61%] | 57% [56%-59%] | 6,984 / 4,871 | NOT DIFFERENT |
| step toward (monster closes) | 76% [73%-78%] | 83% [81%-85%] | 1,788 / 1,517 | strong lower |
| sidestep or step away | 67% [63%-70%] | 66% [62%-70%] | 601 / 571 | NOT DIFFERENT |
| throw, zap or cast | 81% [76%-86%] | 88% [84%-92%] | 227 / 233 | NOT DIFFERENT |
| item or prayer | 64% [60%-67%] | 71% [63%-75%] | 373 / 231 | NOT DIFFERENT |
| fighting something else | 81% [74%-86%] | 69% [59%-78%] | 272 / 120 | NOT DIFFERENT |
| appeared (not seen before) | 65% [63%-67%] | 66% [64%-68%] | 9,662 / 8,160 | NOT DIFFERENT |
| contact at range | 77% [74%-80%] | 82% [79%-86%] | 3,884 / 3,225 | NOT DIFFERENT |

| hero strikes first, approach by monster speed | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| wait, monster slower | 74% [70%-78%] | 81% [77%-84%] | 432 / 691 | NOT DIFFERENT |
| wait, monster equal | 67% [61%-72%] | 73% [67%-78%] | 227 / 239 | NOT DIFFERENT |
| wait, monster faster | 51% [42%-59%] | 60% [55%-66%] | 190 / 194 | NOT DIFFERENT |
| step to adjacent, monster slower | 68% [66%-70%] | 65% [64%-67%] | 2,633 / 2,694 | NOT DIFFERENT |
| step to adjacent, monster equal | 30% [26%-33%] | 15% [12%-18%] | 671 / 480 | strong higher |
| step to adjacent, monster faster | 36% [32%-40%] | 35% [29%-40%] | 576 / 291 | NOT DIFFERENT |
| step toward (monster closes), monster slower | 84% [81%-86%] | 90% [87%-92%] | 470 / 634 | strong lower |
| step toward (monster closes), monster equal | 70% [64%-75%] | 82% [78%-85%] | 302 / 262 | strong lower |
| step toward (monster closes), monster faster | 59% [52%-65%] | 59% [52%-64%] | 268 / 180 | NOT DIFFERENT |

| after a wait: hero strikes first, by monster speed (hero 12) | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| speed 1-5 | 88% [80%-94%] | 90% [85%-94%] | 74 / 171 | NOT DIFFERENT |
| speed 6-9 | 72% [67%-77%] | 76% [71%-81%] | 315 / 470 | NOT DIFFERENT |
| speed 10-11 | 67% [57%-78%] | 90% [81%-97%] | 43 / 50 | strong lower |
| speed 12 | 67% [61%-72%] | 73% [67%-78%] | 227 / 239 | NOT DIFFERENT |
| speed 13-16 | 53% [42%-63%] | 71% [62%-79%] | 91 / 75 | NOT DIFFERENT |
| speed 18 | 47% [33%-62%] | 65% [54%-74%] | 53 / 62 | NOT DIFFERENT |
| speed 20+ | 50% [36%-63%] | 42% [32%-53%] | 46 / 57 | NOT DIFFERENT |

| after a wait, monster speed 12 or less (hero 12): hero strikes first, by monster attack kind | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| no ranged attack or weapon | 70% [65%-75%] | 78% [74%-81%] | 456 / 662 | NOT DIFFERENT |
| weapon user (may throw or fire) | 73% [67%-79%] | 79% [74%-83%] | 175 / 248 | NOT DIFFERENT |
| breath, spit, gaze or spell | 89% [76%-98%] | 100% [100%-100%] | 28 / 20 | strong lower |

| share of decisions from first sighting to arrival (single-species, monster seen at 2+ squares) | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| wait | 26% [22%-31%] | 34% [29%-38%] | 50,129 / 35,081 | NOT DIFFERENT |
| step toward | 33% [30%-36%] | 31% [29%-33%] | 50,129 / 35,081 | NOT DIFFERENT |
| step to adjacent | 15% [14%-16%] | 14% [13%-15%] | 50,129 / 35,081 | NOT DIFFERENT |
| sidestep | 13% [11%-14%] | 9% [8%-11%] | 50,129 / 35,081 | strong higher |
| step away | 7% [6%-7%] | 6% [5%-7%] | 50,129 / 35,081 | NOT DIFFERENT |
| ranged | 2% [2%-2%] | 2% [2%-2%] | 50,129 / 35,081 | NOT DIFFERENT |
| item | 3% [3%-4%] | 3% [2%-4%] | 50,129 / 35,081 | NOT DIFFERENT |
| attack other | 1% [1%-2%] | 1% [1%-1%] | 50,129 / 35,081 | NOT DIFFERENT |

| all episodes (single and multi), hero strikes first | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| wait | 65% [62%-68%] | 71% [68%-75%] | 8,287 / 4,767 | strong lower |
| step to adjacent | 56% [55%-58%] | 57% [55%-58%] | 27,010 / 11,450 | NOT DIFFERENT |
| step toward (monster closes) | 74% [72%-75%] | 81% [79%-82%] | 5,640 / 3,332 | strong lower |

Share of single-species episodes with at least one wait between first sighting and arrival: strong 42% [38%-46%], ordinary 45% [43%-48%] (NOT DIFFERENT). Share first sighted at 4 or more squares: strong 47% [45%-50%], ordinary 48% [46%-49%] (NOT DIFFERENT).

### Q3. Cost of the first blow

Arm 1 minus arm 0 (hero first minus monster first; for the last arm, wait minus step into contact). "raw" pools the arms; "held fixed" is the mean over strata of species (or monster level band), stage and starting HP band, weighted by stratum size, in strata with 5 or more episodes in each arm; "coverage" is the share of episodes in those strata. Intervals: 5th to 95th percentile over account resamples.

| comparison | accounts | n arm1 / arm0 | coverage | HP lost 5 turns raw | held fixed | dead in 5 turns raw | held fixed | total HP lost raw | held fixed | 5-turn loss % max HP raw | held fixed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| hero first vs monster first (all single-species episodes) | pooled | 30,910 / 14,879 | 97% | -2.91 [-3.22, -2.63] | -2.55 [-2.82, -2.33] | +0.12 [+0.11, +0.13] | +0.12 [+0.11, +0.13] | -3.24 [-3.57, -2.94] | -2.85 [-3.13, -2.62] | -6.07 [-6.69, -5.50] | -5.39 [-5.73, -5.09] |
| hero first vs monster first (all single-species episodes) | strong | 16,720 / 8,368 | 95% | -2.66 [-3.14, -2.25] | -2.32 [-2.73, -1.98] | +0.13 [+0.11, +0.15] | +0.12 [+0.11, +0.14] | -2.97 [-3.47, -2.53] | -2.60 [-3.01, -2.25] | -4.27 [-4.81, -3.79] | -3.75 [-4.14, -3.43] |
| hero first vs monster first (all single-species episodes) | ordinary | 14,190 / 6,511 | 93% | -3.21 [-3.51, -2.93] | -2.82 [-3.08, -2.57] | +0.11 [+0.09, +0.12] | +0.12 [+0.10, +0.13] | -3.58 [-3.89, -3.29] | -3.15 [-3.42, -2.89] | -8.46 [-9.27, -7.63] | -7.29 [-7.79, -6.76] |
| hero first vs monster first, melee contact only | pooled | 26,513 / 13,432 | 98% | -2.69 [-3.01, -2.41] | -2.28 [-2.57, -2.06] | +0.12 [+0.11, +0.13] | +0.12 [+0.10, +0.13] | -3.01 [-3.35, -2.71] | -2.57 [-2.87, -2.34] | -5.97 [-6.61, -5.39] | -4.93 [-5.24, -4.68] |
| hero first vs monster first, melee contact only | strong | 14,758 / 7,487 | 96% | -2.42 [-2.91, -2.00] | -2.05 [-2.47, -1.73] | +0.13 [+0.11, +0.15] | +0.12 [+0.10, +0.14] | -2.72 [-3.24, -2.27] | -2.32 [-2.75, -1.97] | -4.15 [-4.74, -3.65] | -3.48 [-3.85, -3.19] |
| hero first vs monster first, melee contact only | ordinary | 11,755 / 5,945 | 95% | -3.02 [-3.28, -2.79] | -2.56 [-2.79, -2.34] | +0.11 [+0.09, +0.13] | +0.11 [+0.09, +0.12] | -3.38 [-3.65, -3.14] | -2.87 [-3.11, -2.64] | -8.26 [-8.98, -7.56] | -6.70 [-7.14, -6.24] |
| hero first vs monster first, monster seen before arriving | pooled | 13,775 / 7,351 | 94% | -2.87 [-3.21, -2.56] | -2.46 [-2.76, -2.22] | +0.10 [+0.09, +0.12] | +0.11 [+0.09, +0.12] | -3.21 [-3.59, -2.88] | -2.78 [-3.11, -2.53] | -5.66 [-6.35, -5.05] | -4.89 [-5.28, -4.56] |
| hero first vs monster first, monster seen before arriving | strong | 7,617 / 4,181 | 91% | -2.66 [-3.17, -2.22] | -2.28 [-2.69, -1.91] | +0.12 [+0.10, +0.15] | +0.11 [+0.10, +0.14] | -3.05 [-3.61, -2.55] | -2.62 [-3.07, -2.22] | -3.97 [-4.60, -3.43] | -3.38 [-3.84, -2.99] |
| hero first vs monster first, monster seen before arriving | ordinary | 6,158 / 3,170 | 89% | -3.13 [-3.50, -2.80] | -2.77 [-3.07, -2.51] | +0.08 [+0.06, +0.10] | +0.09 [+0.07, +0.11] | -3.43 [-3.82, -3.09] | -3.06 [-3.35, -2.80] | -7.95 [-8.86, -7.10] | -6.85 [-7.41, -6.30] |
| wait vs step to adjacent (seen arrivals) | pooled | 3,658 / 11,648 | 92% | +0.61 [+0.19, +1.12] | +0.66 [+0.29, +1.18] | -0.04 [-0.08, -0.02] | -0.02 [-0.04, -0.01] | +0.92 [+0.41, +1.54] | +1.07 [+0.64, +1.74] | +1.03 [+0.13, +2.13] | +0.03 [-0.35, +0.66] |
| wait vs step to adjacent (seen arrivals) | strong | 1,859 / 6,788 | 81% | +0.75 [+0.04, +1.90] | +1.50 [+0.81, +2.65] | -0.03 [-0.08, +0.00] | -0.02 [-0.06, -0.00] | +1.17 [+0.28, +2.58] | +2.22 [+1.34, +3.63] | +1.27 [+0.27, +2.84] | +0.89 [+0.27, +2.12] |
| wait vs step to adjacent (seen arrivals) | ordinary | 1,799 / 4,860 | 82% | +0.46 [+0.18, +0.78] | -0.36 [-0.61, -0.05] | -0.05 [-0.09, -0.02] | -0.02 [-0.04, -0.01] | +0.63 [+0.34, +0.96] | -0.27 [-0.53, +0.09] | +0.27 [-0.57, +1.36] | -1.21 [-1.71, -0.56] |

Crowds (fresh, first contact seen), hero first minus monster first, strata stage, starting HP band, monster group: first 5 turns HP lost raw -4.84 [-6.18, -3.69], held fixed -4.68 [-6.01, -3.45]; HP lost as % of max HP -5.22 [-6.72, -3.93] raw, -4.53 [-5.97, -3.27] held fixed; death within 50 turns raw -0.025 [-0.037, -0.015], held fixed -0.022 [-0.034, -0.012]; coverage 97%.

Selection, stated plainly: (1) who strikes first is not assigned: heroes strike first at monsters they can kill quickly and are struck first by fast, ranged and hidden ones, so species, stage and HP band are held fixed but speed, ranged attacks, weapon, armour and the hero's intent are not; (2) a monster-first episode has a monster attack in it by definition, while a hero-first episode can end with no attack against the hero; (3) waiting is chosen for particular monsters and moments, so the wait-versus-step contrast carries that choice; (4) HP lost is the lowest HP reading from the first strike to 5 turns later (or to the episode end) and includes damage from other monsters and any healing; (5) episodes where the HP reading is missing are left out.

### Q4. Does the strong-versus-ordinary gap shrink?

Crowds, fresh with a seen first contact (stage and starting HP band "base"; the second block adds monster group, which leaves fewer comparable crowds). Gap = strong minus ordinary: minimum HP fraction in the first 30 turns (strong higher is better) and death within 50 turns of the crowd start. "Removed" = 1 - gap with the control / gap without any control; "beyond base" = 1 - gap with the extra control / gap with base. Same crowds in every row of one block (kept = crowds in strata with 3 or more of each cohort).

base = stage x starting HP band: 3,360 of 4,088 crowds or episodes kept (2,706 strong, 654 ordinary).

| control | min HP gap | removed | beyond base | death gap | removed | beyond base |
|---|---|---|---|---|---|---|
| no control | +0.117 [+0.090, +0.148] |  |  | -0.027 [-0.041, -0.011] |  |  |
| first strike only | +0.113 [+0.087, +0.141] | 3% [0% to 7%] |  | -0.024 [-0.038, -0.009] | 9% [2% to 24%] |  |
| approach only | +0.115 [+0.090, +0.144] | 1% [-3% to 6%] |  | -0.026 [-0.040, -0.011] | 2% [-8% to 11%] |  |
| first strike and approach only | +0.111 [+0.087, +0.136] | 5% [-2% to 13%] |  | -0.025 [-0.040, -0.010] | 7% [-9% to 23%] |  |
| base | +0.156 [+0.073, +0.230] | -34% [-73% to 27%] |  | -0.048 [-0.073, -0.021] | -81% [-199% to -6%] |  |
| base + first strike | +0.131 [+0.070, +0.173] | -12% [-38% to 31%] | 17% [-0% to 32%] | -0.043 [-0.072, -0.016] | -62% [-178% to 22%] | 11% [-6% to 36%] |
| base + approach | +0.124 [+0.068, +0.168] | -7% [-30% to 33%] | 20% [-1% to 33%] | -0.045 [-0.074, -0.017] | -70% [-215% to 15%] | 6% [-35% to 39%] |
| base + first strike + approach | +0.105 [+0.062, +0.139] | 10% [-15% to 41%] | 33% [-1% to 51%] | -0.044 [-0.075, -0.013] | -64% [-216% to 37%] | 9% [-36% to 52%] |

base = stage x starting HP band x monster group: 1,749 of 4,088 crowds or episodes kept (1,374 strong, 375 ordinary).

| control | min HP gap | removed | beyond base | death gap | removed | beyond base |
|---|---|---|---|---|---|---|
| no control | +0.109 [+0.074, +0.154] |  |  | -0.020 [-0.038, +0.001] |  |  |
| first strike only | +0.098 [+0.068, +0.133] | 10% [4% to 17%] |  | -0.015 [-0.034, +0.005] | 22% [-29% to 109%] |  |
| approach only | +0.120 [+0.085, +0.161] | -10% [-19% to -1%] |  | -0.024 [-0.045, -0.002] | -25% [-107% to 24%] |  |
| first strike and approach only | +0.112 [+0.080, +0.147] | -3% [-18% to 12%] |  | -0.024 [-0.045, -0.000] | -20% [-108% to 41%] |  |
| base | +0.191 [+0.078, +0.264] | -76% [-117% to 6%] |  | -0.046 [-0.082, -0.006] | -134% [-622% to 244%] |  |
| base + first strike | +0.120 [+0.059, +0.163] | -10% [-46% to 32%] | 38% [8% to 55%] | -0.021 [-0.053, +0.002] | -6% [-231% to 153%] | 55% [9% to 95%] |
| base + approach | +0.157 [+0.076, +0.210] | -44% [-82% to 12%] | 18% [-9% to 38%] | -0.052 [-0.088, -0.004] | -163% [-783% to 201%] | -12% [-97% to 48%] |
| base + first strike + approach | +0.115 [+0.057, +0.158] | -6% [-47% to 39%] | 40% [4% to 60%] | -0.030 [-0.068, +0.001] | -53% [-428% to 161%] | 35% [-40% to 89%] |

single-species episodes, base = species x stage x starting HP band; metrics: lowest HP fraction in the episode and death in the episode: 41,722 of 46,404 crowds or episodes kept (23,013 strong, 18,709 ordinary).

| control | min HP gap | removed | beyond base | death gap | removed | beyond base |
|---|---|---|---|---|---|---|
| no control | +0.043 [+0.031, +0.055] |  |  | -0.002 [-0.003, -0.001] |  |  |
| first strike only | +0.045 [+0.033, +0.057] | -5% [-9% to -2%] |  | -0.002 [-0.003, -0.001] | -4% [-7% to -2%] |  |
| approach only | +0.042 [+0.030, +0.054] | 1% [-1% to 5%] |  | -0.002 [-0.003, -0.001] | 2% [-2% to 12%] |  |
| first strike and approach only | +0.044 [+0.032, +0.056] | -3% [-7% to 2%] |  | -0.002 [-0.003, -0.001] | -6% [-17% to 5%] |  |
| base | +0.042 [+0.032, +0.054] | 1% [-23% to 17%] |  | -0.005 [-0.008, -0.002] | -143% [-317% to -49%] |  |
| base + first strike | +0.042 [+0.031, +0.054] | 3% [-21% to 19%] | 1% [-2% to 5%] | -0.005 [-0.008, -0.002] | -140% [-314% to -42%] | 2% [-6% to 10%] |
| base + approach | +0.043 [+0.032, +0.054] | 0% [-24% to 17%] | -1% [-6% to 6%] | -0.005 [-0.010, -0.002] | -172% [-401% to -44%] | -12% [-47% to 13%] |
| base + first strike + approach | +0.043 [+0.031, +0.056] | 0% [-28% to 19%] | -1% [-15% to 10%] | -0.006 [-0.014, -0.002] | -228% [-685% to -42%] | -35% [-148% to 18%] |

Crowds: first-contact shares (fresh):

|  | strong | ordinary | verdict |
|---|---|---|---|
| hero strikes first | 63% [61%-65%] | 55% [51%-59%] | strong higher |
| first contact after a wait | 8% [7%-9%] | 14% [11%-16%] | strong lower |
| first contact after a step to adjacent | 27% [25%-29%] | 25% [22%-28%] | NOT DIFFERENT |
| first contact: monster appeared | 35% [33%-38%] | 35% [32%-39%] | NOT DIFFERENT |

Crowds: raw mean minimum HP fraction and death within 50 turns by first contact (fresh):

| first contact | cohort | crowds | mean min HP fraction | death within 50 turns |
|---|---|---|---|---|
| hero struck first | strong | 2088 | 0.86 | 1.1% |
| hero struck first | ordinary | 424 | 0.73 | 4.2% |
| monster struck first | strong | 1232 | 0.81 | 3.4% |
| monster struck first | ordinary | 344 | 0.69 | 6.4% |
| after a wait | strong | 264 | 0.81 | 2.3% |
| after a wait | ordinary | 105 | 0.70 | 3.8% |
| after a step to adjacent | strong | 905 | 0.88 | 0.3% |
| after a step to adjacent | ordinary | 190 | 0.79 | 2.1% |
| monster appeared | strong | 1173 | 0.84 | 3.1% |
| monster appeared | ordinary | 272 | 0.68 | 6.6% |

### Q5. Sleeping and unaware monsters

| stationary monsters (same square in 3+ samples spanning 2+ turns before contact) | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| single-species: monster stationary before first contact | 13% [12%-14%] | 15% [14%-16%] | 25,676 / 20,729 | NOT DIFFERENT |
| all episodes: monster stationary before first contact | 16% [15%-17%] | 15% [15%-16%] | 112,867 / 51,547 | NOT DIFFERENT |
| first strike is hero melee: stationary before it | 17% [15%-18%] | 18% [17%-19%] | 15,104 / 11,776 | NOT DIFFERENT |
| first strike is hero missile or spell: stationary before it | 20% [18%-23%] | 26% [24%-29%] | 2,006 / 2,435 | strong lower |
| first strike is monster melee: stationary before it | 6% [6%-7%] | 6% [5%-7%] | 7,679 / 5,952 | NOT DIFFERENT |
| among stationary monsters: first strike is hero melee | 73% [71%-76%] | 67% [64%-71%] | 3,426 / 3,073 | NOT DIFFERENT |
| among stationary monsters: first strike is hero missile or spell | 12% [10%-14%] | 21% [17%-25%] | 3,426 / 3,073 | strong lower |
| among stationary monsters: first strike is monster first | 15% [13%-17%] | 12% [11%-13%] | 3,426 / 3,073 | strong higher |

| stationary letters the hero came next to (any letter except F) | strong | ordinary | n strong / ordinary | verdict |
|---|---|---|---|---|
| stationary letters the hero came next to: an episode with that letter began (hero attacked, or it woke and attacked) | 6% [4%-12%] | 4% [2%-9%] | 274,887 / 174,273 | NOT DIFFERENT |
| same: no episode began (walked past or left alone) | 94% [88%-96%] | 96% [91%-98%] | 274,887 / 174,273 | NOT DIFFERENT |

## Q6. What the data cannot show

- Keys. The recordings have only output; every action is inferred. A wait is "same square, time passed, no attack or item prompt": it also covers picking something up, opening a door, a failed move and a farlook. The ybc panel measures this (below).
- Whether a monster was awake, asleep, peaceful or a statue. "Stationary" is a screen property: the same square for 2 or more turns. A statue drawn as a monster letter, a peaceful and a sleeper look alike; there is no engine truth for sleep in the ybc logs.
- Intent. A wait because the monster is slow, a wait for the pet, a wait at a door and a wait that is really a search look the same. Strong players may wait for reasons the screen does not distinguish.
- Counterfactuals. A hero that waited was not shown stepping up to the same monster. Every cost comparison is across different fights.
- Monsters never seen striking and never struck: a monster the hero walked past, or one it killed with a ranged attack that printed no message the scan matched, is not an episode. "Walked past" counts are therefore small and mixed with statues and peacefuls.
- The first blow before a recording starts (partial recordings are lower bounds) and attacks that print no matching message (arrow traps, "You are hit by a dagger", unseen attackers "It hits!" with several monsters, passive attacks).
- Hero speed from boots or potions worn before a piece started, and burden. Hero speed comes from the role (Archeologist, Monk, Samurai: Fast), "You speed up" and boots or potion messages.
- Pets and other allies: a pet that engages first (strong crowds have a pet within 2 squares in 8% of crowds against 21%, crowds summary) is not in these counts.

## Audit

Inference. Episodes come from `tools/combat_lib.py` (one hostile species engaging the hero); the first strike is the first hero melee, hero missile or monster attack message of the species at the episode's start turn, in the order the top line printed them, and a miss counts. The hero's action in the interval before arrival is read from the screens on either side (position unchanged and time passed = wait; moved and ended next to where the letter stood = step into contact; and so on); screens are recorded only when a monster letter is within 7 squares or was in the previous recorded screen, so a monster that comes from farther or out of the dark has no earlier screen and is classed "appeared". Hero speed: 12, 15 for Archeologists, Monks and Samurai and after "You speed up", 20 between "You feel yourself speed up" and "slow down" (speed boots, potion); speed tables use hero speed 12 only. Monster speeds and attack types are from `include/monsters.h` (`data/firststrike-monsters.json`, 374 species). Episodes at Dlvl 1-4 with XL 14 or more and elemental plane monsters are dropped as in the crowds analysis (9,905 episodes, 1,330 crowds). Single-species = no other episode within 8 turns before to 2 after (46,405 episodes); the rest are in the "other fights nearby" row. Crowds are the crowds of `tools/crowds_scan.py` (3 or more hostile letters within 2 squares), first contact = the earliest episode inside; "fresh" = no episode of those species already running 8 turns before. Statistics: shares are ratios of pooled counts with 2,000 account resamples (fixed seed); stratified differences average the arm difference over strata weighted by stratum size and drop strata with fewer than 5 episodes (3 crowds) in an arm; share-removed intervals come from the same resamples as the gaps. Validation on the ybc Valkyrie panel (32 games, 6,997 episodes, exact engine messages and typed keys): the inferred first striker agrees with the engine's message order in 99.2% of episodes with a truth label (hero first 79.3% inferred, 79.9% truth); at the arrival decision, a labelled wait was a typed `s` or `.` (counts and farlook skipped) 80% of the time (precision) and 77% of typed waits were labelled waits (recall); a labelled step into contact or toward the monster was a typed move or fight key 88% (precision, 88% recall). On the typed keys, after a wait the hero struck first in 91% of arrivals and after a move or fight key in 72%, against 83% and 63% on the inferred labels. Not validated: stationary (the hindsight log has no sleep flag), walked past, and hero speed (the panel is Valkyries at 12 mostly). The ybc panel is one role with intrinsic Stealth and a bot's play, so it validates the extractor, not the behaviour. Caveats. Recordings are partial and ascender pieces are weighted to later play, so stage and level splits carry different players in the two cohorts (ordinary has 1,088 episodes at Dlvl 10+ and 33 at XL 14+). Several episodes can share one account, and accounts are the resampling unit. Attack messages the extractor does not match (thrown objects, traps, "It hits!" with several unseen attackers) can make a monster-first episode look hero-first; pets that strike first are not counted. Strong players' speed boots worn before a piece starts are unseen, which can move strong episodes into the hero-speed-12 tables and may explain why strong players do better than ordinary after stepping into contact with a speed-12 monster. The wait label has 80% precision on ybc: the 20% that are not waits are mostly fights and moves in place.
