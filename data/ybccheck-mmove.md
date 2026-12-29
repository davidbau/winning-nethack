# Do ascenders use the m prefix while hallucinating? (candidate 2 follow-up)

Tool: `tools/ybccheck_mmove.py` (scan on minisforum, `analyze` here). Cohorts as `data/ybccheck-pets.md`: strong = ascended and near-ascended games of 1,000+ turns, accounts over the book caps left out; ordinary = the 656 games of `data/ordinary-summary.md`. Message counts come from partial recordings (lower bounds); curses re-displays within 30 turns are dropped.

## Verdict

**The m prefix itself CANNOT BE MEASURED.** The recordings are ttyrec output only; no keystroke is stored in the raw tables (`data/cmds-summary.md`: "keys are not recorded"), and `m` prints no echo. Only the bump message it leaves behind, and the swap message a plain step leaves, are visible. See the counts below for what those messages show.

## Counts by status line state

"state" is the status line at the message (Hallu, Conf, Stun may overlap; "any" is any of the three). sentences = recorded message sentences, a denominator for exposure.

| cohort | games | accounts | sentences sober | sentences Hallu | Conf | Stun |
|---|---|---|---|---|---|---|
| ascended | 281 | 104 | 2149114 | 1556 | 18080 | 14157 |
| near-ascended | 265 | 155 | 852876 | 1296 | 6432 | 6344 |
| ordinary | 656 | 233 | 1465052 | 5502 | 3862 | 2365 |

| cohort | message | sober (games) | Hallu (games) | Conf (games) | Stun (games) |
|---|---|---|---|---|---|
| ascended | "You move right into ..." (m-prefix bump) | 22 (17) | 2 (1) | 1 (1) | 4 (1) |
| ascended | "Pardon me, ..." (m into a peaceful, sober) | 130 (61) | 0 (0) | 1 (1) | 1 (1) |
| ascended | "You swap places with / frighten ..." (plain step, sober only) | 11722 (236) | 0 (0) | 0 (0) | 6 (5) |
| ascended | "You stop. ... doesn't want to swap places" etc. | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| ascended | travel prompt "Where do you want to travel to?" | 16389 (171) | 3 (3) | 18 (14) | 5 (5) |
| ascended | "You hit/miss/kill ..." (any target) | 189417 (268) | 96 (25) | 608 (90) | 255 (76) |
| ascended | "You kill the poor ..." (pet kill) | 17 (14) | 0 (0) | 2 (2) | 5 (4) |
| near-ascended | "You move right into ..." (m-prefix bump) | 15 (8) | 1 (1) | 0 (0) | 0 (0) |
| near-ascended | "Pardon me, ..." (m into a peaceful, sober) | 98 (28) | 0 (0) | 0 (0) | 0 (0) |
| near-ascended | "You swap places with / frighten ..." (plain step, sober only) | 6760 (198) | 0 (0) | 1 (1) | 3 (1) |
| near-ascended | "You stop. ... doesn't want to swap places" etc. | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| near-ascended | travel prompt "Where do you want to travel to?" | 5769 (124) | 7 (3) | 19 (10) | 9 (5) |
| near-ascended | "You hit/miss/kill ..." (any target) | 73305 (258) | 123 (19) | 315 (53) | 157 (43) |
| near-ascended | "You kill the poor ..." (pet kill) | 12 (8) | 0 (0) | 1 (1) | 4 (4) |
| ordinary | "You move right into ..." (m-prefix bump) | 10 (10) | 5 (3) | 0 (0) | 0 (0) |
| ordinary | "Pardon me, ..." (m into a peaceful, sober) | 217 (66) | 0 (0) | 1 (1) | 0 (0) |
| ordinary | "You swap places with / frighten ..." (plain step, sober only) | 24649 (590) | 0 (0) | 3 (3) | 0 (0) |
| ordinary | "You stop. ... doesn't want to swap places" etc. | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| ordinary | travel prompt "Where do you want to travel to?" | 8471 (332) | 19 (9) | 22 (16) | 4 (2) |
| ordinary | "You hit/miss/kill ..." (any target) | 129949 (651) | 632 (58) | 149 (81) | 189 (105) |
| ordinary | "You kill the poor ..." (pet kill) | 12 (11) | 1 (1) | 0 (0) | 1 (1) |

## Reading

A bump message is the only visible trace of an m-prefix step (any visible monster; while hallucinating the name is random, so it cannot tell a pet from a hostile). A swap message while Hallu/Conf/Stun should not happen in C; the ones seen sit right after a magic-portal prompt and are status-line lag around the level change, so read them as noise.

- **ascended**: bump messages: 22 sober, 2 while Hallu, 7 while Hallu/Conf/Stun in total (per 10,000 sentences: sober 0.10, Hallu 12.85). Pet swaps (sober plain steps): 11722; swaps while Hallu/Conf/Stun: 6 (C allows none: a swap needs is_safemon()). Pet-kill messages while Hallu/Conf/Stun: 6.
- **near-ascended**: bump messages: 15 sober, 1 while Hallu, 1 while Hallu/Conf/Stun in total (per 10,000 sentences: sober 0.18, Hallu 7.72). Pet swaps (sober plain steps): 6760; swaps while Hallu/Conf/Stun: 4 (C allows none: a swap needs is_safemon()). Pet-kill messages while Hallu/Conf/Stun: 5.
- **ordinary**: bump messages: 10 sober, 5 while Hallu, 5 while Hallu/Conf/Stun in total (per 10,000 sentences: sober 0.07, Hallu 9.09). Pet swaps (sober plain steps): 24649; swaps while Hallu/Conf/Stun: 3 (C allows none: a swap needs is_safemon()). Pet-kill messages while Hallu/Conf/Stun: 2.

## Verbatim examples (bump, pardon, swap and pet-kill lines in a Hallu/Conf/Stun state, plus bumps)

- ascended, Ba..., state Conf+Stun, turn 6170: `You kill the poor little dog!` (previous message: `The little dog growls!`)
- ascended, Ch..., state Stun, turn 37312: `You swap places with Doggie from another mother.` (previous message: `Really step into that magic portal? [yn] (n)`)
- ascended, Dr..., state Conf+Stun, turn 1219: `Pardon me, Slasher.` (previous message: `You feel less confused now.`)
- ascended, Ma..., state Stun, turn 5645: `You move right into the orc shaman.` (previous message: `Use 'm' prefix to force another search.`)
- ascended, Ma..., state Stun, turn 5649: `You move right into the orc shaman.` (previous message: `Bowser II misses the gray unicorn.`)
- ascended, Ma..., state Stun, turn 5654: `You move right into the orc shaman.` (previous message: `The gray unicorn kicks!`)
- ascended, Ma..., state Stun, turn 5659: `You move right into the orc shaman.` (previous message: `You hear a mumbled curse.`)
- ascended, Mr..., state Stun, turn 26486: `You swap places with invisible Muttley.` (previous message: `Really step into that magic portal? [yes|no] yes`)
- ascended, Sp..., state Stun, turn 64715: `You swap places with your purple worm.` (previous message: `Really step into that magic portal? [yn] (n)`)
- ascended, Sp..., state Stun, turn 87035: `You swap places with invisible Shai Hulud.` (previous message: `Really step into that magic portal? [yn] (n)`)
- ascended, Sp..., state Stun, turn 87132: `You swap places with invisible Cinereus.` (previous message: `Really float into that magic portal? [yn] (n)`)
- ascended, Yu..., state Stun, turn 23659: `You kill poor invisible Flump!` (previous message: `The invisible Flump yowls!`)
- ascended, be..., state Conf, turn 61246: `You kill the poor giant beetle!` (previous message: `Lightning strikes the giant beetle!`)
- ascended, bo..., state Stun, turn 669: `You kill the poor little dog!` (previous message: `The little dog yelps!`)
- ascended, pu..., state Hallu, turn 5608: `You move right into the kobold lady.` (previous message: `('$')`)
- ascended, pu..., state Hallu, turn 5609: `You move right into the kitten.` (previous message: `You move right into the kobold lady.`)
- near-ascended, Ou..., state Hallu, turn 4798: `You move right into the fir elemental.` (previous message: `You kill the boor wight!`)
- ordinary, Ar..., state Hallu, turn 6326: `You move right into the Angel.` (previous message: `You see here a worm tooth.`)
- ordinary, Da..., state Hallu, turn 3389: `You move right into the brown mold.` (previous message: `Use 'm' prefix to force a no-op (to rest).`)
- ordinary, me..., state Hallu, turn 3799: `You move right into the flesh golem.` (previous message: `Use 'm' prefix to force a no-op (to rest).`)
- ordinary, me..., state Hallu, turn 3802: `You move right into the hobgoblin.` (previous message: `You move right into the flesh golem.`)
- ordinary, me..., state Hallu, turn 3804: `You move right into the seesawing sphere.` (previous message: `You move right into the hobgoblin.`)
- ordinary, mo..., state Hallu, turn 3389: `You kill the poor Totoro!` (previous message: `The rock troll oinks!`)

## Other proxies tried

1. Keystroke tables: none exist. `data/cmds-summary.md` states keys are not recorded; the rawN message tables hold message text, status flags (`cd`), hero position and neighbour glyphs only. Hero position is logged once per message, too sparse to tell a step from a bump.
2. Bump message (above): 3 of 546 strong games show an m-bump while the status line says Hallu (2 ascended-game bumps in a row at turns 5608 and 5609 in one game; 1 near-ascended), against 37 sober bumps. The ordinary cohort has 5 in 3 of 656 games. Bumps are too few to give a share of movement.
3. Waiting, travel and running while hallucinating: travel prompt shown while Hallu 3 (ascended), 7 (near), 19 (ordinary) times, against 16,389, 5,769 and 8,471 sober. Hallucination exposure is tiny in the strong recordings (1,556 and 1,296 sentences against about 3 million sober), so even a large share would rest on a few games. Waiting (`s`) and run keys leave no message.
4. Pet swap while Hallu: 0 in all cohorts. A plain step into a pet while hallucinating attacks it, so no swap line is expected; zero is consistent with either no pet contact or avoidance, which the text cannot separate.
5. Pet kills while Hallu: 0 strong, 1 ordinary (`You kill the poor Totoro!`); while Conf/Stun: 11 strong (6 ascended-side, 5 near).

Conclusion: the data cannot say how often ascenders use `m` while hallucinating. Only 'a handful of m-bumps seen while Hallu, in 3 strong games' can be stated.
