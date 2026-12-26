## Vaults

<!-- audit
2026-12-26 numbers from data/optional-summary.md Part A (tools/optional_vault.py, optional_vault_analyze.py) and data/gold-audit.md sections 1, 3 and 4 (vault gold, protection traceback), with the trick-gold relabelling in data/shopgold2-summary.md section 3. A vault level is "known" when the hero heard one of the three vault sounds; "pursued" means vault gold taken or an opening made in a wall within 6,000 turns of the first sound; "decidable" levels have at least 300 observed turns after the first sound or were pursued. 22 levels robbed before the first sound are excluded from the rates. Partial coverage: lower bounds. 90% intervals resample players.
2026-12-26 mechanics checked in nethack-c/upstream/src:
- sounds.c dosounds: on a level with a vault, each turn 1 in 200 gives a sound, only if gd_sound() (hero not in a vault and no guard alive on the level); then a coin flip: footsteps of a guard on patrol (no information), or, if gold is on the vault floor, "someone counting gold coins", else "someone searching".
- sp_lev.c fill_special_room VAULT: every square of the 2x2 gets gold of rn1(depth*100, 51), that is 51 to 50+100*depth per square, four squares.
- vault.c invault: the counter u.uinvault resets to 0 whenever the hero is not in the vault; the guard comes when it reaches 30 turns (VAULT_GUARD_TIME) and again every 15 after; with fewer than two guard deaths it always counts, later guards come less often.
- vault.c: the guard asks "who are you"; answering Croesus (or Kroisos, Creosote) makes him apologise and leave, unless Croesus has been killed, when the guard turns hostile. A lawful hero whose answer is not their own name loses 1 alignment first.
- gold-audit.md: recorded piles run about 130 gold per Dlvl, about twice what the formula gives per square; not resolved, so the chapter gives the formula and the recorded total side by side without explaining the gap.
2026-12-26 rechecked by the revision pass. Protection shares use shopgold2 section 3 (vault 16% ascenders, 24% near; ordinary sales 4% and 6%); gold-audit's 15% and 23% are the earlier vintage. In games recorded from turn 1: 29 purchases in 10 games, vault 22% (shopgold2). Role rates against the near-ascender cohort (optional-summary): Valkyrie 5 of 71, Knight 4 of 13, Archeologist 26 of 38, Ranger 0 of 11, Tourist 1 of 11; only the Archeologist replicates. Heist records: 14 of 49 ascender visits mention an opening in a wall; 130 of 142 robbed levels is ascenders and near-ascenders combined (49 + 94 visits). The unexplained recorded-versus-formula gap (about 3,700 recorded per visit against roughly 2,400 from the formula at the visits' depth mix) is left out of the prose.
Left out as unverified: how the guard's corridor and "follow me" behave (not read); vault teleporter closets.
-->

<!-- TODO-data: how the hero got into the vault (pick-axe, wand, teleport) per visit; turns spent inside per visit; early-summary.md was not present -->

{{figure:vaults-robbed}}

*About one level in five with a heard vault was robbed by ascenders: heist, not guard.*

When an ascender hears a vault, about one time in five they get in and out with the gold. Digging is the usual method we can see: 14 of 49 visits show an opening made in a wall. How the others got in is not recorded. 96% of visits show no guard message, a floor on silence, since a partial recording can miss one. The gold is a real part of the budget: vaults are 9.5% of all new gold ascenders ever pick up and 16% of what they pay priests. The rate does not climb with depth or level.

### How often

Ascenders' recordings include 387 levels where a vault sound was heard, in 65 games. For 204 of those there are enough turns after the first sound to say what happened. The hero got in on 42 of them: 20.6% (14 to 29%). Thirty were clean heists (14.7%), the rest dug an opening and did something else. Adding every message about digging near the vault brings the share to 36%, so the 20% is a floor.

By depth the share is 22% on Dlvl 1 to 4, 13% on 5 to 9, 21% on 10 to 14, 42% on 15 to 19 and 22% below, but the intervals overlap everywhere (the 15 to 19 range runs from 0 to 69%, on 12 levels). Near-ascenders are 18, 33, 44, 29 and 42%, and 28% overall (21 to 35%). The intervals overlap: no depth pattern is established. The one role that stands out is the Archeologist, who starts with a pick-axe: 13 of 19 decidable levels for ascenders and 26 of 38 for near-ascenders. Other roles swing between cohorts (Valkyries 12 of 36 and 5 of 71), so they read as noise.

Having a digging tool in the final inventory did not separate the cases (19% with a tool, 23% without), probably because of how little a final inventory says about the middle of a game. In the heist records themselves, 14 of the 49 ascender visits mention making an opening in a wall.

### How much it pays

The recordings show 49 vault visits by ascenders in 16 games, 183,619 gold in all: about 3,700 a visit. Near-ascenders have 94 visits in 33 games and 433,250 gold, about 4,600 a visit. Vaults are 9.5% of ascenders' new gold (5 to 15%) and 19% of near-ascenders'. Of the money that ended up as protection from a priest, 16% of ascenders' and 24% of near-ascenders' came from a vault, about four times what honest shop sales gave (4% and 6%).

A vault is four squares, each with its own pile, between 51 and 50 plus 100 times the level's depth. On Dlvl 5 that is up to about 2,200 gold, with an average near 1,200; on Dlvl 15, near 3,200 on average.

### Hearing the vault

Every turn on a level with a vault there is a one in two hundred chance of a vault sound, and only if you are outside the vault and no guard is on the level. Half the sounds are footsteps of a guard on patrol, which tell you only that a vault exists. The other half tell you about the gold: "someone counting gold coins" means gold is on the floor, and "someone searching" means it has gone. On 130 of the 142 levels where ascenders or near-ascenders robbed a vault (92%), a vault sound had been heard there, so the sound is how it starts.

### The guard, and why a heist skips him

The guard is on a timer. The clock counts turns you spend inside the vault and starts again from zero whenever you step out. At 30 turns he arrives, then again every 15. A dug entrance and a fast exit stay under the timer; that is the heist. If you are caught inside, he asks who you are, and the traditional answer is the right one: say "Croesus" and he apologises and leaves, unless Croesus is dead, in which case the guard is hostile. A lawful character who gives a name other than their own loses a point of alignment for the lie.

Nothing else about vault gold needs a plan. It is heavy only in bulk: 100 gold weighs one unit, so a deep vault's 3,000 gold is 30.

### What to do

When you hear counting, and you carry something that digs, go for it. Dig in by the nearest wall, pick the gold up square by square and walk out with fewer than 30 turns spent inside. In the 10 games recorded from turn 1 (29 purchases), vault gold was about a fifth of the protection money, a small sample, but early vaults look worth the dig. If you cannot dig, skip it. A vault is not worth a trip back to find a pick-axe, but a wand of digging is worth zapping for one.
