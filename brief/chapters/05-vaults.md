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
2026-12-26 rewritten for readers: cut level and visit counts, intervals, depth and role splits other than Archeologist, near-ascender figures, final-inventory digging-tool comparison, the 10-game early sample, the 36% digging-message share, and the 14-of-49 opening count; kept the formula range and guard mechanics.
2026-12-26 added Fort Ludios section from data/ludios-summary.md; checked in nethack-c/upstream: mklev.c mk_knox_portal (depth above 10 excluded, below Medusa, not Quest entry or a level with a branch, 1 in 3, only one portal per game), makemon.c soldiers K-ration 1/3 and C-ration 1/2; knox.lua per the summary. Rates from dumplogs (48% of 383 ascenders visit, 95% of visitors kill Croesus); stay figures from tape are lower bounds on a handful of players.
2026-12-26 v2 refresh (data/v2/optional-summary.md Part A, shops-compare.md ch05 rows, ludios-summary.md, analysis-compare.md; rawN, legacy 80x24 out): pursued share of decidable ascender vault levels 20.6% -> 26.4% (21 to 34, 284 levels, was 204), near 27.6% -> 33.1% (27 to 39, 396); heist only 14.7% -> 12.0%; asc below near order unchanged. Visible "one time in five" / "one level in five" -> "in four"; figure rows replaced with the v2 depth bands (ascender 22/32/29/26/24%, near 23/40/46/33/47%). Heist levels with a sound heard 130 of 142 (92%) -> 148 of 164 (90%): "nine in ten" holds. Vault gold per visit 183,619/49 = 3,747 -> 206,866/60 = 3,448 (near 4,610 -> 4,789): "3,700 to 4,600" -> "3,400 to 4,800". Vault share of all new gold 9.5% -> 7.6% (4.3 to 12.5), near 19% -> 18.6%: "a tenth" -> "about 8%". Vault share of protection money, all purchases: ascender 14.9% -> 9.2%, near 22.9% -> 12.8%; games recorded from turn 1 16.4% -> 14.2% (near 13.4% -> 8.1%): "about a sixth" -> "about a tenth" (all-purchases figure); sales share of protection 4.2% -> 6.4% (near 6.4% -> 4.4%), so the "four times what honest shop sales give" dropped to "more than" (9.2% against 6.4%; new gold 7.6% against 4.9%). Ludios on tape (data/v2/ludios-stays.json, analysis-compare.md): long-stay median duration 819 -> 502 turns, AC -17.5 -> -19, XL 16 unchanged: "about 800 turns" -> "about 500", "-17" -> "-19". Visit and Croesus-kill rates (48%, 95%, kill turn 35,400) are dumplog-based and unchanged. Role rates by Archeologist: 76% pursued (11 games), still the one role standing out.
-->

<!-- TODO-data: how the hero got into the vault (pick-axe, wand, teleport) per visit; turns spent inside per visit; early-summary.md was not present -->

{{figure:vaults-robbed}}

*About one level in four with a heard vault was robbed by ascenders: heist, not guard.*

A vault deep in the dungeon may also hold the way to [Fort Ludios](#fort-ludios).

When you hear "someone counting gold coins" and you can dig, go for it. Strong players get in and out with the gold about one time in four, and vaults are about 8% of all the new gold they ever pick up and about a tenth of what they pay priests for protection. That is more than honest shop sales give.

Digging is the usual way in. The rate does not climb with depth or level. The Archeologist, who starts with a pick-axe, is the one role that does it a lot.

### How much it pays

A vault is four squares, each with its own pile, between 51 and 50 plus 100 times the level's depth. On Dlvl 5 that is up to about 2,200 gold, with an average near 1,200; on Dlvl 15, near 3,200. Strong players' vault visits run around 3,400 to 4,800 gold each. Gold is light: 100 gold weighs one unit, so a deep vault's 3,000 gold is 30.

### Hearing the vault

Every turn on a level with a vault there is a one in two hundred chance of a vault sound, and only if you are outside the vault and no guard is on the level. Half the sounds are footsteps of a guard on patrol, which tell you only that a vault exists. The other half tell you about the gold: "someone counting gold coins" means gold is on the floor, and "someone searching" means it has gone. On nine in ten of the levels where players robbed a vault, they had heard one first, so the sound is how it starts.

### The guard, and why a heist skips him

The guard is on a timer. The clock counts turns you spend inside the vault and starts again from zero whenever you step out. At 30 turns he arrives, then again every 15. A dug entrance and a fast exit stay under the timer; that is the heist. If you are caught inside, he asks who you are, and the traditional answer is the right one: say "Croesus" and he apologises and leaves, unless Croesus is dead, in which case the guard is hostile. A lawful character who gives a name other than their own loses a point of alignment for the lie.

### What to do

- When you hear counting and you carry something that digs, go for it.
- Dig in by the nearest wall, pick the gold up square by square, and walk out with fewer than 30 turns spent inside.
- If the guard comes, answer "Croesus".
- If you cannot dig, skip it. A vault is not worth a trip back for a pick-axe, but a wand of digging is worth zapping for one.

### Fort Ludios {#fort-ludios}

Half of all ascenders visit Fort Ludios, and almost all of them kill Croesus there. Its soldiers carry rations, so go there when you want food as well as gold. Do not go before you are strong.

The way in is a vault. On the main dungeon levels from Dlvl 11 down to just above Medusa, a closed vault has a one in three chance of holding a magic portal. You cannot tell which vault it is, so get into every closed vault you can reach on those levels, by digging or by teleporting, and step onto the portal if there is one. A vault on Dlvl 10 or shallower never has it, so an early heist is only for the gold.

About 48 in 100 ascenders visit, and 95 in 100 of those kill Croesus. The median kill is around turn 35,400, with the middle half between 26,000 and 44,200. Most go before Medusa. About a third go after Gehennom and climb back up from the Valley. They arrive at about experience level 16 and armor class -19, and stay about 500 turns.

The fort allows no teleporting and no digging. You arrive in a small chamber on the west side. The fort itself is a ring of moat with no drawbridge, and its walls have secret doors: search for the door, then cross the water by levitating, flying, pushing a boulder in, or freezing it. Giant eels live in the moat, so do not stand next to it.

Inside are about 45,000 gold in the treasury, with a third of the squares trapped and some of those land mines. Croesus sits on a throne in the middle. Four dragons, sleeping monsters near the arrival chamber and a barracks of about 37 soldiers fill the rest. Each soldier carries a K-ration one time in three and a C-ration one time in two, so killing the barracks gives you a dozen K-rations and a score of C-rations. The Castle has as many, so you will not starve without Ludios.

#### What to do

- Check every closed vault below Dlvl 10 and above Medusa for a magic portal.
- Go in with levitation or another way over water, and with enough armor and hit points for dragons and soldiers.
- Search the fort walls for the secret door, then clear the barracks and take the rations.
- Gold you carry out is yours; expect land mines in the treasury.

### On screen

{{scene:vault-guard}}
