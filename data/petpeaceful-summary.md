# Pets that kill peaceful monsters, and what the hero picks up: strong against ordinary players

Tool: `tools/petpeaceful_scan.py` (scan on quadro, `analyze` here; analysis in `tools/petpeaceful_analysis.py` and `tools/petpeaceful_md.py`). Numbers: `data/petpeaceful-summary.json`. Intervals are 5th to 95th percentiles of account resamples; "NOT DIFFERENT" means the intervals overlap.

## Findings

1. The question has a clear answer in the source and a thin one in the recordings. A pet attacks a peaceful monster freely. dogmove.c:1121-1127 skips only a target of too high a level, another pet, a target whose passive damage could kill it, and a peaceful target when the pet is under 25% HP or the target is a quest leader or guardian; shopkeepers, priests and watchmen are not exempt. Its kill goes through `mattackm` and `monkilled` (mhitm.c:1088, mon.c:3377) with no `adjalign`, `change_luck` or `mpeaceful` test anywhere in mhitm.c. The hero killing the same monster takes -5 alignment (mon.c:3722), Luck -1 half the time (mon.c:3664-3665) and the monster's negative `malign` (mon.c:3725), and "You murderer!" for a peaceful human (mon.c:3647-3661). The -5 Luck and the "shrieks" messages of older versions are not in 5.0.1. A monster the hero angered first is no longer peaceful for these tests, but its `malign` stays negative (mon.c:4296 does not call `set_malign`), so the hero still pays that part if he kills it himself.
2. A pet kill is a minor part of what a hero sees die: 9.6% of the kills on screen are the pet's for strong players against 14.6% for ordinary players (strong lower). Per 1,000 observed turns the rate is 3.1 against 3.0 (NOT DIFFERENT); per 1,000 turns with a highlighted pet in view it is 19.0 against 7.4 (strong higher), because strong players have the pet in view 16% of the time against 42% (strong lower).
3. Few of those kills are peaceful ones. Of the pet kills, 4.0% of the strong players' and 8.3% of the ordinary players' are peaceful by evidence or rule (NOT DIFFERENT), 0.24% and 0.03% more are of a monster the hero angered 60 turns or less before (strong higher), and 85% and 85% are hostile by evidence or rule. 9% and 6% stay unknown (strong higher), mostly co-aligned species whose peacefulness depends on the roll at creation. The peaceful ones are mostly the Mines: 58% of the strong players' peaceful kills are gnomes, dwarves and gnome lords that a gnomish or dwarvish hero's race keeps peaceful, and pets also killed 55 watchmen and watch captains (hostile ones included).
4. After a pet kills a peaceful monster the hero usually goes to the square and sometimes loots it. Within 20 turns the strong hero stands on the square after 52% of located peaceful kills (ordinary 46%, NOT DIFFERENT) and picks something up after 20% (ordinary 14%, NOT DIFFERENT), against 8% and 9% after hostile kills on Dlvl 1 to 9 (the chance level). The median visit is turn 2 after the kill and the median first pickup turn 4. What is taken: armor 39%, weapons 25%, tools 9%, gold 6% of the pickup events (strong events: 6 dwarvish iron helms, 3 pick-axes, 2 mithril coats; ordinary events: 1 pick-axes, 0 mithril coats).
5. The kill-then-loot pattern (a pet kills a peaceful monster or one the hero angered, and the hero picks up at the square within 20 turns) happens 0.019 times per 1,000 observed turns for strong players and 0.025 for ordinary players (NOT DIFFERENT), and in 7.9% of strong games and 8.3% of ordinary games (NOT DIFFERENT). Per 1,000 turns with the pet in view it is 0.119 against 0.064 (NOT DIFFERENT). It is not an expert hallmark: it needs a Mines level with a peaceful dwarf or gnome and a pet that is near, which an ordinary game has as often. Without gnomish and dwarvish heroes the rate is 0.010 against 0.014 (NOT DIFFERENT).
6. The hero's own route is no more common. A hero kill of a monster he angered within 60 turns before happens 0.097 times per 1,000 observed turns for strong players and 0.028 for ordinary players (NOT DIFFERENT); "You murderer!" is seen in 2.0% of strong games and 0.4% of ordinary games (NOT DIFFERENT); killing his own pet ("rumble of distant thunder") in 7.0% and 3.1% (NOT DIFFERENT). Across the strong games the hero made 255 such kills and pets made 346 peaceful or angered kills.
7. Account concentration and stage: the 49 strong pattern events come from 21 accounts, the top account 12.2%, the top three 34.7%; 7 accounts have three or more; the ordinary 25 events come from 16 accounts, top account 20.0%. The strong pattern rate falls from 0.059 per 1,000 turns before turn 2,000 to 0.001 after turn 30,000 because the Mines and Minetown are early (peaceful or angered kills are 14% of the strong players' pet kills at Dlvl 5-9 and 1% at Dlvl 25 and deeper). Selection: strong players have a highlighted pet in 82% of their recorded games against 88%, keep it in view 16% of the time against 42%, and the pet takes 10% of their kills against 15%.
8. What the recordings cannot show: whether the pet was moved toward the peaceful on purpose (a pet next to a monster the hero had swapped with lasts three turns or more in 11% of strong games and 6% of ordinary games, NOT DIFFERENT; no key log separates a deliberate wait from a pause), whether the hero would have been refused or punished for the kill himself, the identity of a victim that was never swapped with, and every kill out of the hero's sight (the game prints no line then).

## Mechanics checked in the 5.0.1 source (`nethack-c/upstream/src`)

| question | where | what the code does |
|---|---|---|
| a) which monsters a pet attacks | mon.c:2081 (`mon_allowflags`), dogmove.c:1102-1128 | a tame monster gets `ALLOW_M`, so every adjacent monster is a candidate. It skips a target when the target's level is at least `balk` = pet level + 5*HP/maxHP - 2 (a full-HP pet attacks up to level +2 above its own), another pet (unless Conflict), a target whose passive damage could kill it, and peacefuls only when the pet is under 25% HP or the target is a quest leader or guardian (`msound` MS_LEADER, MS_GUARDIAN). Nothing excludes shopkeepers, priests or watchmen; Conflict removes the pet and guardian tests. Floating eyes, gelatinous cubes and cockatrices are avoided by a roll (dogmove.c:1130-1139). |
| a) ranged and breath targets | dogmove.c:742-806 (`score_targ`) | a peaceful target is scored 10 below a hostile one (`!mtarg->mpeaceful` adds 10); leaders and guardians are never targeted (-5000). |
| a) the attack itself | dogmove.c:1151, mhitm.c:1088 | `mattackm(pet, target)`; on a kill `monkilled(mdef, "", adtyp)`. mhitm.c has no `adjalign`, `change_luck`, `setmangry` or `mpeaceful` reference, so the hero is not charged. |
| b) the hero kills a peaceful | mon.c:3477 (`xkilled`), 3647-3661, 3664-3665, 3722, 3725 | "You murderer!" and Luck -2 only for a human that is not always hostile, with `malign <= 0`, hero not chaotic; Luck -1 half the time for a peaceful (always for a tame monster); alignment -5 for a peaceful, -15 and the thunder message for a pet, `adjalign(malign)` for every kill (negative for a peaceful: -3*max(3,|alignment|) when co-aligned, -3*max(5,|alignment|) when always peaceful, makemon.c:2321-2365). Quest leader: -(record+ALIGNLIM/2), Luck -20. |
| b) the monster was angered first | mon.c:4296-4303 (`setmangry`) | `mpeaceful = 0`, alignment -1 (priests -5 if co-aligned), "The X gets angry!" or a growl; `set_malign` is not called, so `malign` stays as it was. |
| b) hero sees a pet die | mon.c:3100, 3386 | "You have a sad feeling for a moment" when the pet dies out of sight; "The X is killed!" or "is destroyed!" when the square is seen. There is no "shrieks of anguish" string in 5.0.1. |
| c) telling a monster is peaceful | pager.c:437-442, hack.c:2169-2176, hack.c:1175, uhitm.c:308-320, uhitm.c:462-495 | farlook and autodescribe print "peaceful X"; with `safe_pet` on (the default) walking into a visible peaceful swaps places and prints "You swap places with the peaceful X." (or "You stop.  X doesn't want to swap places." for a shopkeeper, priest, quest leader or unsafe square, 1 in 7 "You stop.  X is in the way!"); the "Really attack the X?" prompt appears only when the swap is off the table (F-fight, confusion excepted) and names no "peaceful". Behavior alone (a monster that stands next to the hero and does not attack) is no sign. |
| c) pet kill message | mhitm.c (`hitmm`), mon.c:3386 | "The little dog bites the gnome." then "The gnome is killed!" (or "destroyed" for the nonliving). No "by the", no "peaceful" in either line. Printed only when the square is seen. |

## Tables

### Cohorts

| | strong | ordinary |
|---|---|---|
| games | 342 | 229 |
| accounts | 156 | 137 |
| observed turns | 2,635,163 | 1,018,212 |
| median game turns | 44,887.5 | 7,794 |
| games with a highlighted pet seen | 279 | 202 |
| turns with a highlighted pet in view | 410,534 | 393,111 |
| pet kills (seen) | 8,175 | 3,042 |
| hero kills | 77,345 | 17,773 |
| pet kills with the victim located | 4,329 | 2,266 |
| pet kills with the attacker named as a known pet | 3,250 | 2,518 |

Ordinary with the capped accounts (sensitivity): 515 games, 186 accounts, 5570 pet kills. Excluded while building the cohorts: {'strong capped account': 318, 'strong failed status piece': 27, 'strong not tty': 288, 'strong under 1000 turns': 1, 'strong no xlog row': 181, 'ordinary not tty': 141}; 79 capped accounts.

With the capped ordinary accounts the kill-then-loot pattern is 0.015 per 1,000 observed turns and 5.8% of games (39 events, 23 accounts), against 0.025 and 8.3% for the headline ordinary cohort.

### Pet kills and their classes

| measure | strong | ordinary | verdict |
|---|---|---|---|
| pet kills per 1,000 observed turns | 3.10 (1.87 to 4.97) | 2.99 (2.50 to 3.52) | NOT DIFFERENT |
| pet kills per 1,000 turns with the pet in view | 19.0 (15.3 to 23.2) | 7.4 (6.6 to 8.1) | strong higher |
| hero kills per 1,000 observed turns | 29.4 (18.2 to 43.4) | 17.5 (16.1 to 18.8) | NOT DIFFERENT |
| pet kills as % of all kills seen | 9.6 (7.8 to 11.9) | 14.6 (12.0 to 17.6) | strong lower |
| % of observed time with a highlighted pet in view | 16.2 (9.8 to 26.6) | 42.1 (37.2 to 46.7) | strong lower |
| % of games with a pet kill | 77.5 (72.5 to 81.9) | 87.8 (83.5 to 91.7) | strong lower |
| peaceful pet kills per 1,000 turns (by evidence or rule) | 0.124 (0.066 to 0.236) | 0.248 (0.152 to 0.371) | NOT DIFFERENT |
| peaceful or likely peaceful per 1,000 turns | 0.155 (0.087 to 0.281) | 0.265 (0.167 to 0.390) | NOT DIFFERENT |
| angered-then-killed per 1,000 turns | 0.008 (0.003 to 0.014) | 0.001 (0.000 to 0.003) | NOT DIFFERENT |
| % of games with a peaceful pet kill | 20.2 (16.4 to 24.1) | 23.6 (17.8 to 29.5) | NOT DIFFERENT |
| % of games with an angered-then-killed | 3.8 (2.1 to 5.6) | 0.4 (0.0 to 1.3) | strong higher |
| % of pet kills classified | 90.5 (89.7 to 91.4) | 93.7 (92.6 to 94.9) | strong lower |
| % unknown | 9.5 (8.6 to 10.3) | 6.3 (5.2 to 7.4) | strong higher |

Class of each pet kill (share of pet kills, pooled over accounts):

| class | strong | ordinary | strong n | ordinary n |
|---|---|---|---|---|
| peaceful: swapped with that monster before | 1.12 (0.79 to 1.52) | 1.71 (1.16 to 2.36) | 92 | 52 |
| peaceful: always-peaceful species (watchmen, priests, shopkeepers) | 0.55 (0.29 to 0.85) | 1.12 (0.76 to 1.49) | 45 | 34 |
| peaceful: species the hero's race keeps peaceful | 2.31 (1.15 to 3.90) | 5.49 (2.85 to 8.38) | 189 | 167 |
| likely peaceful: that species seen peaceful on the level within 150 turns | 1.01 (0.49 to 1.77) | 0.56 (0.33 to 0.80) | 83 | 17 |
| angered by the hero 60 turns or less before | 0.24 (0.12 to 0.38) | 0.03 (0.00 to 0.09) | 20 | 1 |
| hostile: attacked the hero, or the hero attacked it | 13.63 (11.31 to 16.25) | 26.59 (23.51 to 29.88) | 1114 | 809 |
| hostile: angered earlier | 0.02 (0.00 to 0.07) | 0.03 (0.00 to 0.10) | 2 | 1 |
| hostile by rule (other alignment, always hostile, race hostile) | 71.64 (67.98 to 74.79) | 58.12 (54.86 to 61.64) | 5857 | 1768 |
| unknown | 9.46 (8.58 to 10.34) | 6.34 (5.15 to 7.43) | 773 | 193 |

Unknown kills with a monster table entry: expected peaceful by the creation rule (`peace_minded`, makemon.c:2268, alignment record taken as 10): strong 307.1 of 443, ordinary 87.1 of 143; this is an estimate, not an observation.

### After the kill: the hero and the square (victim located; window 20 turns)

| victim class | cohort | kills | located | stands on the square | picks something up | picks up (not gold) | pickup given a visit | median turn of visit | median first pickup | sees objects there |
|---|---|---|---|---|---|---|---|---|---|---|
| peaceful (evidence or rule) | strong | 326 | 237 | 52 (47 to 59) | 20 (14 to 26) | 19 (14 to 26) | 38 (28 to 47) | 2.0 | 4 | 51 (42 to 60) |
| peaceful (evidence or rule) | ordinary | 253 | 173 | 46 (40 to 54) | 14 (10 to 20) | 14 (10 to 19) | 32 (24 to 41) | 2 | 4 | 43 (36 to 51) |
| peaceful or likely | strong | 409 | 270 | 50 (45 to 55) | 20 (15 to 25) | 19 (14 to 24) | 40 (31 to 48) | 2.0 | 4.0 | 51 (42 to 60) |
| peaceful or likely | ordinary | 270 | 184 | 44 (39 to 50) | 14 (10 to 19) | 13 (9 to 18) | 31 (23 to 39) | 2 | 4 | 43 (36 to 51) |
| angered by the hero | strong | 20 | 6 | 100 (100 to 100) | 33 (0 to 60) | 17 (0 to 40) | 33 (0 to 60) | 2.0 | 2.0 | 50 (0 to 86) |
| angered by the hero | ordinary | 1 | 1 | 100 (100 to 100) | 0 (0 to 0) | 0 (0 to 0) | 0 (0 to 0) | 4 | None | 100 (100 to 100) |
| hostile (control, all levels) | strong | 6973 | 3830 | 34 (30 to 38) | 7 (5 to 8) | 6 (5 to 8) | 20 (17 to 22) | 3.0 | 4.0 | 38 (35 to 41) |
| hostile (control, all levels) | ordinary | 2578 | 1989 | 48 (45 to 50) | 9 (8 to 10) | 8 (7 to 9) | 18 (16 to 21) | 2 | 4.0 | 37 (35 to 40) |
| hostile (control, Dlvl 1-9) | strong | 4364 | 2552 | 37 (32 to 41) | 8 (7 to 10) | 8 (6 to 9) | 23 (20 to 25) | 2.0 | 4.0 | 38 (34 to 42) |
| hostile (control, Dlvl 1-9) | ordinary | 2530 | 1952 | 48 (45 to 51) | 9 (8 to 10) | 8 (7 to 9) | 18 (16 to 21) | 2.0 | 4 | 37 (34 to 39) |
| unknown | strong | 773 | 223 | 35 (28 to 42) | 13 (9 to 17) | 12 (8 to 16) | 37 (28 to 47) | 4 | 6 | 41 (33 to 47) |
| unknown | ordinary | 193 | 92 | 37 (29 to 46) | 5 (1 to 12) | 5 (1 to 12) | 15 (3 to 31) | 2.5 | 10 | 32 (18 to 47) |

Verdicts strong against ordinary: peaceful visited NOT DIFFERENT, peaceful picked up NOT DIFFERENT, angered picked up NOT DIFFERENT. A pickup is a line "x - item" printed with the hero on the death square after the kill, leaving out his own quiver and wielded gear.

Item classes picked up after peaceful, likely peaceful and angered pet kills (kills with at least one such item): strong {'armor': 43, 'weapon': 28, 'tool': 10, 'gold': 7, 'other': 5, 'food': 5, 'gem': 4, 'scroll': 4, 'wand': 3, 'potion': 1}; ordinary {'armor': 20, 'weapon': 7, 'tool': 6, 'gem': 2, 'wand': 1, 'other': 1, 'food': 1, 'potion': 1, 'gold': 1}.

### The kill-then-loot pattern

| definition | cohort | events | accounts | per 1,000 observed turns | per 1,000 turns pet in view | % of games | top account % | top 3 % | rate without the top account | accounts with 3+ |
|---|---|---|---|---|---|---|---|---|---|---|
| peaceful (evidence or rule) | strong | 47 | 19 | 0.018 (0.009 to 0.034) | 0.114 (0.077 to 0.155) | 7.3 (4.7 to 10.5) | 12.8 | 36.2 | 0.016 (0.008 to 0.032) | 7 |
| peaceful (evidence or rule) | ordinary | 25 | 16 | 0.025 (0.014 to 0.037) | 0.064 (0.037 to 0.092) | 8.3 (5.0 to 11.8) | 20.0 | 40.0 | 0.020 (0.012 to 0.029) | 2 |
| peaceful or angered | strong | 49 | 21 | 0.019 (0.010 to 0.034) | 0.119 (0.084 to 0.160) | 7.9 (5.2 to 10.8) | 12.2 | 34.7 | 0.017 (0.009 to 0.033) | 7 |
| peaceful or angered | ordinary | 25 | 16 | 0.025 (0.014 to 0.037) | 0.064 (0.037 to 0.092) | 8.3 (5.0 to 11.8) | 20.0 | 40.0 | 0.020 (0.012 to 0.029) | 2 |
| peaceful or likely | strong | 54 | 22 | 0.020 (0.011 to 0.039) | 0.132 (0.092 to 0.173) | 8.2 (5.5 to 11.3) | 13.0 | 35.2 | 0.018 (0.010 to 0.036) | 7 |
| peaceful or likely | ordinary | 25 | 16 | 0.025 (0.014 to 0.037) | 0.064 (0.037 to 0.092) | 8.3 (5.0 to 11.8) | 20.0 | 40.0 | 0.020 (0.012 to 0.029) | 2 |
| peaceful, likely or angered | strong | 56 | 24 | 0.021 (0.011 to 0.039) | 0.136 (0.099 to 0.176) | 8.8 (6.2 to 11.8) | 12.5 | 33.9 | 0.019 (0.010 to 0.037) | 7 |
| peaceful, likely or angered | ordinary | 25 | 16 | 0.025 (0.014 to 0.037) | 0.064 (0.037 to 0.092) | 8.3 (5.0 to 11.8) | 20.0 | 40.0 | 0.020 (0.012 to 0.029) | 2 |

Verdicts (strong against ordinary): peaceful or angered: per 1,000 observed turns NOT DIFFERENT, per 1,000 turns with pet in view NOT DIFFERENT, share of games NOT DIFFERENT. Peaceful, likely or angered: per 1,000 turns with pet in view strong higher.

Without gnomish and dwarvish heroes (the Mines inhabitants are peaceful to them by race):

| measure | strong | ordinary | verdict |
|---|---|---|---|
| games | 291 | 194 | |
| peaceful pet kills per 1,000 turns | 0.044 (0.024 to 0.085) | 0.075 (0.051 to 0.104) | NOT DIFFERENT |
| peaceful or angered per 1,000 turns | 0.051 (0.029 to 0.094) | 0.075 (0.051 to 0.104) | NOT DIFFERENT |
| kill-then-loot per 1,000 turns | 0.010 (0.005 to 0.022) | 0.014 (0.007 to 0.024) | NOT DIFFERENT |
| % of games with the pattern | 5.2 (2.9 to 7.8) | 5.2 (2.6 to 8.1) | NOT DIFFERENT |

### The hero's own kills of peacefuls

| measure | strong | ordinary | verdict |
|---|---|---|---|
| hero kills of a monster angered 60 turns or less before, per 1,000 turns | 0.097 (0.032 to 0.197) | 0.028 (0.015 to 0.043) | NOT DIFFERENT |
| % of hero kills that are of an angered monster | 0.33 (0.14 to 0.59) | 0.16 (0.09 to 0.24) | NOT DIFFERENT |
| % of games with such a kill | 12.3 (8.4 to 16.4) | 6.5 (3.9 to 9.2) | NOT DIFFERENT |
| "You murderer!" per 1,000 turns | 0.006 (0.002 to 0.013) | 0.005 (0.000 to 0.014) | NOT DIFFERENT |
| % of games with "You murderer!" | 2.0 (1.0 to 3.2) | 0.4 (0.0 to 1.2) | NOT DIFFERENT |
| "rumble of distant thunder" (hero killed his pet) per 1,000 turns | 0.013 (0.007 to 0.025) | 0.007 (0.002 to 0.013) | NOT DIFFERENT |
| % of games with it | 7.0 (4.8 to 9.5) | 3.1 (0.9 to 5.7) | NOT DIFFERENT |
| "You feel like a hypocrite" (attacking from Elbereth) per 1,000 turns | 0.012 (0.004 to 0.026) | 0.050 (0.005 to 0.129) |  |

Counts: angered kills by the hero strong 255, ordinary 29; "You murderer!" strong 16, ordinary 5; thunder strong 34, ordinary 7. "Really attack?" was not found as a line in either cohort: with `safe_pet` on the game swaps instead of asking (uhitm.c:462-495).

### Splits (strong players first, then ordinary; the cell is peaceful-or-angered pet kills per 1,000 turns and, in brackets, kill-then-loot events)

By turn of the kill:

| band | strong kills/1,000 turns | strong accounts | ordinary kills/1,000 turns | ordinary accounts |
|---|---|---|---|---|
| 0-2k | 0.371 (0.211 to 0.550) [pattern 0.059] | 86 | 0.199 (0.086 to 0.328) [pattern 0.018] | 114 |
| 2-5k | 0.422 (0.221 to 0.686) [pattern 0.064] | 65 | 0.280 (0.119 to 0.483) [pattern 0.023] | 97 |
| 5-15k | 0.208 (0.107 to 0.325) [pattern 0.028] | 46 | 0.302 (0.180 to 0.448) [pattern 0.037] | 88 |
| 15-30k | 0.040 (0.012 to 0.071) [pattern 0.014] | 40 | 0.025 (0.000 to 0.075) [pattern 0.000] | 12 |
| 30k+ | 0.033 (0.013 to 0.085) [pattern 0.001] | 92 | 0.000 (0.000 to 0.000) [pattern 0.000] | 1 |

By dungeon level of the kill (counts):

| band | strong pet kills | strong peaceful or angered | strong pattern | ordinary pet kills | ordinary peaceful or angered | ordinary pattern |
|---|---|---|---|---|---|---|
| Dlvl 1-4 | 1857 | 80 | 11 | 1676 | 77 | 8 |
| Dlvl 5-9 | 1547 | 213 | 38 | 1308 | 174 | 17 |
| Dlvl 10-24 | 480 | 28 | 0 | 58 | 3 | 0 |
| Dlvl 25+ | 2400 | 13 | 0 | 0 | 0 | 0 |

By hero race (peaceful: confident peaceful pet kills; pattern: kill-then-loot events):

| race | cohort | games | accounts | pet kills | peaceful | pattern | pattern per 1,000 turns |
|---|---|---|---|---|---|---|---|
| Hum | strong | 245 | 115 | 4957 | 78 | 19 | 0.009 (0.004 to 0.020) |
| Elf | strong | 34 | 27 | 595 | 16 | 1 | 0.008 (0.000 to 0.022) |
| Dwa | strong | 31 | 25 | 589 | 155 | 12 | 0.066 (0.032 to 0.121) |
| Gno | strong | 20 | 15 | 703 | 65 | 12 | 0.216 (0.049 to 0.340) |
| Orc | strong | 12 | 10 | 1331 | 12 | 5 | 0.030 (0.000 to 0.083) |
| Hum | ordinary | 141 | 90 | 1805 | 42 | 9 | 0.015 (0.005 to 0.026) |
| Elf | ordinary | 42 | 29 | 345 | 12 | 2 | 0.012 (0.000 to 0.027) |
| Dwa | ordinary | 26 | 18 | 509 | 156 | 9 | 0.071 (0.014 to 0.137) |
| Orc | ordinary | 11 | 7 | 87 | 8 | 1 | 0.020 (0.000 to 0.069) |
| Gno | ordinary | 9 | 6 | 296 | 35 | 4 | 0.065 (0.020 to 0.124) |

By role:

| role | strong games | strong pet kills | strong peaceful or angered | strong pattern | ordinary games | ordinary pet kills | ordinary peaceful or angered | ordinary pattern |
|---|---|---|---|---|---|---|---|---|
| Val | 80 | 1291 | 110 | 14 | 47 | 480 | 115 | 4 |
| Wiz | 59 | 1522 | 44 | 10 | 69 | 924 | 44 | 6 |
| Bar | 30 | 710 | 6 | 1 | 19 | 55 | 5 | 1 |
| Tou | 29 | 618 | 8 | 3 | 18 | 348 | 10 | 5 |
| Sam | 21 | 360 | 6 | 0 | 4 | 41 | 0 | 0 |
| Rog | 19 | 430 | 2 | 0 | 11 | 172 | 5 | 0 |
| Kni | 19 | 537 | 8 | 2 | 4 | 14 | 1 | 1 |
| Arc | 18 | 681 | 75 | 7 | 17 | 478 | 56 | 6 |
| Mon | 17 | 520 | 16 | 0 | 7 | 120 | 3 | 0 |
| Ran | 14 | 602 | 7 | 3 | 10 | 103 | 9 | 1 |
| Pri | 14 | 219 | 3 | 0 | 15 | 145 | 0 | 0 |
| Hea | 13 | 583 | 21 | 4 | 8 | 162 | 6 | 1 |
| Cav | 9 | 102 | 40 | 5 | 0 | 0 | 0 | 0 |

### Which monsters and which items

Pet kills of peaceful, likely peaceful or angered monsters by species (kills; kills followed by a pickup at the square):

| species | strong | ordinary |
|---|---|---|
| gnome | 139; 5 | 121; 3 |
| dwarf | 66; 23 | 27; 8 |
| watchman | 48; 16 | 35; 9 |
| gremlin | 38; 0 | 0 |
| gnome lord | 19; 0 | 25; 0 |
| hobbit | 13; 3 | 9; 3 |
| gnomish wizard | 10; 1 | 6; 0 |
| garter snake | 7; 0 | 2; 0 |
| angel of moloch | 7; 0 | 0 |
| watch captain | 5; 1 | 2; 0 |
| water elemental | 5; 0 | 0 |
| goblin | 5; 3 | 6; 1 |
| bat | 4; 1 | 3; 0 |
| kitten | 4; 1 | 3; 0 |
| horse | 3; 0 | 1; 0 |
| pony | 3; 0 | 0 |
| bugbear | 0 | 4; 0 |
| homunculus | 0 | 4; 0 |

Shopkeepers killed by a pet: strong 0, ordinary 0. Watchmen and watch captains: strong 55, ordinary 42 (many of those are hostile after the hero angered the Watch; the Watch messages "under arrest" and "gets angry" were used to mark them). Temple priests (aligned, high): strong 1, ordinary 0.

Items picked up after a kill-then-loot event (counts of pickup lines): strong top items {'a pair of iron shoes': 7, 'a dwarvish iron helm': 5, 'a dwarvish cloak': 5, 'a whistle called tin': 4, 'a dwarvish short sword': 3, 'a whistle': 3, 'a dented pot': 3, 'a pair of hard shoes': 3, 'a bow': 3, 'a pick-axe': 3, 'an axe': 2, 'a dwarvish roundshield': 2, '3 topaz stones': 2, 'a short sword': 2}; notable: {'gold': 7, 'dwarvish iron helm': 6, 'pick-axe': 3, 'mithril': 2}. Ordinary top items {'a dwarvish cloak': 5, 'a pair of leather gloves': 2, 'a pair of walking shoes': 2, 'a candle': 2, 'a wooden shield': 2, 'a pair of iron shoes': 2, 'a sling': 1, 'a hexagonal wand': 1, 'a crested helmet': 1, '2 uncursed pancakes': 1}; notable: {'pick-axe': 1, 'gold': 1, 'dwarvish mattock': 1}.

### A pet next to a monster the hero swapped with

| measure | strong | ordinary | verdict |
|---|---|---|---|
| episodes (a highlighted pet within 1 square of a monster swapped with as peaceful) | 518 | 193 | |
| episodes of 3 turns or more | 63 | 19 | |
| episodes per 1,000 turns | 0.197 (0.115 to 0.338) | 0.190 (0.127 to 0.253) | NOT DIFFERENT |
| episodes of 3 turns or more per 1,000 turns | 0.024 (0.014 to 0.041) | 0.019 (0.011 to 0.028) | NOT DIFFERENT |
| % of games with one | 11.1 (8.3 to 14.1) | 6.1 (3.6 to 8.8) | NOT DIFFERENT |
| share of episode turns with the hero on one square | 77.5% | 81.8% | |
| episodes whose monster was then killed by a pet | 122 | 45 | |

## Audit

Inference. Recordings are NAO ttyrecs without keys; everything is read from screens. The scan is the tty-piece combat scan (`tools/combat_scan.py`, every top-line sentence with turn, status and hero square, and every command wait with the monster letters within 7 squares and their highlight), run over the pieces of the strong cohort (ascended and near-ascended games of 1,000+ turns, accounts over the book caps dropped) and the ordinary cohort (`tools/ordinary_*.py`, same caps; capped accounts kept as a sensitivity row). Curses pieces are left out (different map origin), so 342 strong and 229 ordinary games are the tty part of the cohorts. One game is an account and start time; an event seen in two overlapping pieces counts once. A pet kill is a line "The X is killed!" or "is destroyed!" with no "by" and no "Your": the hero saw a kill he did not make. The attacker line before it names a known pet (swap and "is in the way" lines give the pet names) for 41% of the strong and 88% of the ordinary kills that have an attacker line; the rest are pets not yet named in the piece, tame monsters, unseen allies and conflict. Kills of a pet by something else ("Your X is killed", named pets) are left out. Victims are tracked from the map letters of consecutive command waits (same letter, nearest, at most 3 squares per turn); the victim is the tracked monster of that species that vanishes at the kill, preferably the one nearest a highlighted pet. 4329 of 8175 strong and 2266 of 3042 ordinary kills have the victim located; the loot rates are for those only. A monster is marked peaceful when the hero swapped with it; hostile when it attacked the hero or the hero attacked it while it was the only adjacent letter of its species. A species is peaceful by rule when it is always peaceful (M2_PEACEFUL, quest leaders and guardians) or kept peaceful by the hero's race (xlog race: gnomes and dwarves for dwarvish and gnomish heroes, elves for elves); hostile by rule when it is always hostile, hated by the hero's race, or of a different alignment sign than the hero's starting alignment, none of which `peace_minded` (makemon.c:2268) lets through. Neutral and co-aligned species that are none of these stay unknown unless the hero swapped with that monster (tracked) or the species was seen peaceful on the level within 150 turns (likely). Classification rates: 91% of strong and 94% of ordinary pet kills are classified (peaceful, angered or hostile); 9% and 6% are unknown. The peaceful shares are therefore lower bounds, and the estimate for the unknown ones by the creation rule is in the table above. The hero's attacks and "You murderer!" are read from messages; an angered kill needs a "gets angry" line (humanoids; others only growl). Pickups are "x - item" lines on the death square; autopickup of gold and a pickup of an item the pet carried there cannot be told from taking the victim's drop, and a pickup of the hero's own thrown weapon is left out only when the line names the quiver or wielded slot. Hero position is the position at the message, so a hero standing on the square in the same command as the kill is not counted. The control row (hostile kills on Dlvl 1 to 9) shows how much of a pickup is chance: 8% for strong players against 20% after peaceful kills.

Caveats. Recordings are partial (strong games are recorded for 16% of their turns, ordinary for 46%), so every count is a lower bound, and rates are per observed turn. Strong players keep the pet in view a smaller share of the time (selection, not skill: the earlier finding is a pet within 2 squares in 8% of strong crowds against 21%), so the table gives rates per 1,000 turns with the pet in view as well. Accounts matter: the strong events come from 21 accounts and the ordinary from 16, with a top account of 12.2% and 20.0%. Nothing here tells what the hero intended; "the hero stood on the square and picked something up" is the observable. Kills outside the hero's sight print no line and are missing. Unknown victims whose species is co-aligned would be peaceful at the creation rate shown above, so the true peaceful share is higher than the confident share. Quest leaders, guardians and the Watch were checked by species only. The Watch can turn hostile through events whose lines were not searched, so some watchmen counted as peaceful may not have been.
