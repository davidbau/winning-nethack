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
2026-12-27 groups pooled: the vault figure showed ascenders 26.4% (21 to 34, 284 levels) and near-ascenders 33.1% (27 to 39, 396 levels) of decidable levels pursued, and the 90% intervals overlap in every depth band, so it shows one group, "strong players". Pooled k/n: 75 + 131 = 206 of 680 levels (30.3%, 90% 26 to 35; bands 22.8, 36.5, 38.6, 30.8, 40.0%); heist only 34 + 72 = 106 of 680 (data/v2/optional-summary.md). Caption counts updated to the pooled 206 of 680 and 106.
2026-12-27 ordinary comparison (data/ordinary-summary.md section 3, data/ordinary-vaults.json; tools/ordinary_vault.py): the figure now reads both groups with one detector. Same definition as before (vault sound heard; pursued = gold taken or an opening made in the wall within 6,000 turns of the first sound; decidable = pursued or 300+ observed turns on the level afterwards; levels robbed before the first sound dropped), but the gold taken is found with the raw detector (3+ pickups of 51+ gold within 15 turns in one 2x2 block) for both groups, because the gold ledger exists only for the strong players. Check: on the same 1,225 strong levels (same first-sound turn, Dlvl and observed turns as data/v2/optional-vault-rows.json) the raw detector changes 14 outcomes; strong all levels 205 of 679 = 30.2% (25.5 to 35.4) against the ledger-based 206 of 680 = 30.3% used in the first caption; gold taken 107 against 106. Ordinary 167 of 676 = 24.7% (20.2 to 29.2), gold taken 71 (10.5%, 7.8 to 13.5) against 107 (15.8%, 10.8 to 21.3). Bands: Dlvl 1-4 strong 22.5% (16.2 to 29.9) n=306 against 25.5% (20.5 to 30.3) n=482; 5-9 36.5% (29.1 to 43.0) n=178 against 22.7% (17.0 to 28.9) n=176; 10+ strong 36.4% (28.5 to 45.3) n=195 against ordinary 22.2% (4.8 to 43.8) n=18, too few to read (ordinary games rarely get below Dlvl 10), shown in the figure with its wide bar. The old figure's rows 10-14, 15-19 and 20+ for strong players are merged into 10 and deeper for that reason (strong 38.7%, 32.3%, 38.2%). Sentence: "more than one in three" = 36.5%, "fewer than one in four" = 22.7% (intervals 29.1 and 28.9 do not overlap). The earlier per-level heist rate of vaultheist-summary.md section 4 (ascender 8.3%, ordinary 9.2%) is a different measure (heists only, no on-level observation test); gold taken only is 15.8% against 10.5% here.
-->

<!-- TODO-data: how the hero got into the vault (pick-axe, wand, teleport) per visit; turns spent inside per visit; early-summary.md was not present -->

{{figure:vaults-robbed}}

*Shallow vaults interest strong players a little less than ordinary players: on Dlvl 1 to 4 they go for the vault after 23% of sounds, against 26%. Deeper vaults capture more of their attention: 37% on Dlvl 5 to 9, against 23% for ordinary players, and 36% on Dlvl 10 and deeper.*

A vault deep in the dungeon may also hold the way to [Fort Ludios](#fort-ludios).

Hear “someone counting gold coins”? Get out your pick-axe. Strong players are especially attracted to vaults deeper than Dlvl 5, where the amounts of gold rise, averaging 1,200 or more. On Dlvl 5 to 9 they go for more than one vault in three and ordinary players for fewer than one in four. About a tenth of the gold ascenders paid priests came from vaults. Shop sales contributed less.

### A vault holds 1,200 to 3,200 gold {#how-much-it-pays}

Look for a blank patch of map big enough to hide a two-by-two room with walls all around it. Dig in from a nearby corridor. Four squares, four piles. Expect about 1,200 gold on Dlvl 5 and 3,200 on Dlvl 15. Even 3,000 gold weighs just 30.

### Vault signs and sounds {#hearing-the-vault}

Every turn on a level with a vault there is a one in two hundred chance of a vault sound, but only if you are outside the vault and no guard is on the level. Half the sounds are footsteps of a guard on patrol, which tell you only that a vault exists. The other half tell you about the gold: "someone counting gold coins" means gold is lying on the vault floor, and "someone searching" means no gold is lying there now. A monster may have carried it off, or you may have.

A dust engraving "ad aerarium" ("to the treasury") on a room floor marks a closet with a vault teleporter. Search the wall beside the engraving for a hidden door. Behind it is one more hidden square holding a one-use teleportation trap that drops you inside the vault. This is the way in when you have no digging tool.

{{scene:vault-closet}}

### The guard: leave within 30 turns, or say Croesus {#the-guard-and-why-a-heist-skips-him}

**Get out before turn 30.** The clock starts when you step inside and resets when you step out. Dig your way in, scoop up the four piles and leave by the same hole.

When the guard asks your name, give your real name if you need a way out. The guard tells you to drop the gold and follow him, then digs you a corridor.

**Have a pick-axe or a wand of digging?** Give the name `Croesus`, the owner of the gold. The guard apologizes and leaves. You keep the gold and dig your own way out. (Lawful heroes lose a point of alignment for lying. If you’ve killed Croesus, the guard turns hostile.)

### Fort Ludios {#fort-ludios}

Nearly half the winners visited Fort Ludios. Of those, 95% killed Croesus. Come for the gold and take the soldiers’ rations on your way out.

The way in is a vault. On the main dungeon levels from Dlvl 11 down to just above Medusa, a closed vault has a one in three chance of holding a magic portal. You cannot tell which vault it is, so get into every closed vault you can reach on those levels, by digging or by teleporting, and step onto the portal if there is one. A vault on Dlvl 10 or shallower never has it, so an early heist is only for the gold.

How strong should you be? The heroes who arrived were around XL 16 with AC −19. Most came before Medusa. About a third came back up from Gehennom.

The fort allows no teleporting and no digging. You arrive in a small chamber on the west side. The fort itself is a ring of moat with no drawbridge, and its walls have secret doors: search for the door, then cross the water by levitating, flying, pushing a boulder in, or freezing it. Giant eels live in the moat, so do not stand next to it.

{{html:ludios-map}}

Inside are about 45,000 gold in the treasury, with a third of the squares trapped and some of those land mines. Croesus sits on a throne in the middle. Four dragons, sleeping monsters near the arrival chamber and a barracks of about 37 soldiers fill the rest. Each soldier carries a K-ration one time in three and a C-ration one time in two, so killing the barracks gives you a dozen K-rations and a score of C-rations. The Castle has a lot too.

<!-- 2026-12-31 Reader pass, NetHack 5.0: vault.c, dat/knox.lua. Croesus and vault entry. -->
