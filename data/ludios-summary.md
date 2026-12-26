# Fort Ludios: who goes, when, how, what they get

Cohorts as elsewhere: 383 ascensions and 571 near-ascender dumplogs (population rates); recording pieces from the ttyrec cache for what happens inside (stays on tape). "Ordinary" has no dumplogs, so it appears only on tape. All tape numbers are lower bounds from partial recordings.

## What the C source says (checked 2026-12-26 in nethack-c/upstream)

- The portal is only ever made in a vault in the main dungeon: deeper than depth 10, above Medusa, not on the Quest-entry level or a level already holding a branch. Each qualifying vault has a 1 in 3 chance (mklev.c, mk_knox_portal). The portal sits at the vault's edge, so the way in is the vault: dig in or be teleported there, as for any vault.
- Fort Ludios is one level, no-teleport and non-diggable (knox.lua). You arrive in a small chamber on the west side. The fort is a ring of moat with secret doors in its walls ("the moat must be manually circumvented"; the comment says there is no drawbridge): find the secret door, cross the water (levitate, fly, push the boulder in, freeze it).
- Contents: a treasury of 15 by 4 squares, each with 600 to 900 gold (about 45,000 in all), a third of the squares trapped (one in nine a spiked pit, two in nine a land mine); Croesus on a throne in the middle; four dragons, four giant eels in the moat; a zoo of sleepers by the arrival chamber (gold under each); 16 soldiers and a lieutenant placed around; a barracks of 20 squares filled with soldiers, sergeants, lieutenants and captains (weights 80, 15, 4, 1); corner rooms holding 3 diamonds, 3 emeralds, 3 rubies and 3 amethysts.
- Soldiers and their officers each carry a K-ration with chance 1 in 3 and a C-ration with chance 1 in 2 (makemon.c). About 37 soldiers in the fort gives about 12 K-rations and 18 C-rations. The Castle has two more barracks (20 squares each) and about 16 placed soldiers, so the Castle yields about as many: every ascender passes it, which is why K-rations are not a Ludios thing alone.

## How many go (dumplogs)

| | Ascenders | Near-ascenders |
|---|---|---|
| Games | 383 | 571 |
| Visited Fort Ludios (overview lists the level) | 183 (48%) | 191 (33%) |
| Killed Croesus (of visitors) | 174 (95%) | 150 (79%) |
| Median portal level | 17 (range 11 to 26) | 15 (11 to 25) |
| Median turn of the Croesus kill | 35,448 (quartiles 26,007 to 44,245; n=163) | 31,860 (26,042 to 38,618; n=140) |

- By role, ascenders who visited: Knight 13 of 22, Samurai 15 of 26, Caveman 10 of 17, Monk 10 of 19, Barbarian 14 of 27, Wizard 37 of 66 (56%), Valkyrie 25 of 50, Archeologist 16 of 34, Healer 9 of 22, Tourist 15 of 40, Ranger 5 of 14, Rogue 7 of 23, Priest 7 of 23.
- Order against Medusa (visitors with a Croesus turn and a Medusa kill, ascenders): 98 of 163 killed Croesus before killing Medusa, 64 after; 31 of 163 went after entering Gehennom, so they climbed back up from the Valley (near-ascenders: 89 before, 49 after; 21 of 119 after entering Gehennom).
- Deaths in Ludios in the 954 dumplogs: 2, both near-ascenders at XL 15 and 17, "petrified by a soldier" (the mechanism is not shown in the log).
- Soldiers, sergeants, lieutenants and captains killed over the whole game (vanquished list, soldier ants excluded), median: ascenders who visited 160 (quartiles 152, 169), who did not 82 (71, 110); near-ascenders 151 against 59.
- K-rations at the end are not explained by Ludios: 36 of 183 visitors (20%) hold some against 56 of 200 non-visitors (28%) among ascenders; among near-ascenders 12 of 191 against 41 of 379. Counted rations eaten or used before the end are unknown.

## On tape: inside the fort

Pieces replayed at their real terminal size (a 200 by 60 virtual screen, as the scene tools do); a stay starts when the status line's location reads Fort Ludios and ends when it reads Dlvl again. An earlier scan of the 80 by 24 message tables found many false stays (the overview screen puts the words "Fort Ludios" in the bottom rows of a large terminal) and was not used.

| | Games with a stay on tape | Stays | Stays of 100+ turns | Games with Ludios among those with pieces |
|---|---|---|---|---|
| Ascenders | 11 (7 accounts for the long ones) | 27 | 12 | 11 of 281 |
| Near-ascenders | 9 | 21 | 9 | 9 of 265 |
| Ordinary (5,000+ turns, died or quit above Dlvl 20) | 4 | 8 | 0 | 4 of 498 with depth 11 or more |

Long stays by ascenders (12 stays, 10 games):
- Entry turn median 37,157 (range 24,791 to 61,403); XL median 16 (14 to 30); max HP median 214 (138 to 385); AC median -17.5 (-42 to -13).
- Duration median 819 turns (116 to 1,350). They leave by the portal and arrive on the portal level (median Dlvl 15, range 11 to 22), in the vault.
- Soldiers: kill messages in 10 of 12 stays (counts of messages are inflated by repeated lines and are not given).
- Rations picked up: 9 of 12 stays show a ration pickup, 7 show K-rations. Stacks seen: 34 K-rations (Valkyrie), 36 K and 27 C (Barbarian), 11 K and 9 C (Wizard), several singles. Two of 12 stays show 30 or more K-rations in a stack.
- Gold: carried in median 0 (up to 7,972) and carried out 0 in all 11 stays that were seen to the exit (it ends up in a bag or on the floor before leaving; one Valkyrie left with 5,621). Rises in the purse total up to about 104,000 in a stay but include gold taken out of bags again, so they overstate income; the treasury holds about 45,000 plus the zoo's gold. Three stays (one player's) record 90,000 or more of rises.
- Entry: the fort's secret doors are found ("You find a hidden door/passage") in 11 of 12 stays. Lev or Fly shows in the status line in 5 of 12 (near-ascenders 5 of 9); push-the-boulder-into-the-moat messages appear in 2 stays; one stay fell into the water. The rest crossed some way the log does not show.
- Land mines in the treasury: "KAABLAMM" in 3 of 12 stays (and 16 times in one Wizard's stay).
- Short stays: 7 ascender stays under 30 turns (a Wizard stepped in and out of the portal seven times in 18,000 turns; a Valkyrie and a Monk popped in for 1 to 3 turns and left).

Near-ascender long stays (9): XL median 13 (13 to 17), HP median 125, AC median -14, duration median 377 turns, entry median turn 35,495; 7 of 9 killed soldiers, 7 picked up rations (5 with K-rations: a Valkyrie's stacks of 34 K and 55 C, a Wizard's 10 K and 13 C, a Monk's 15 K in a stay that ran past the end of the piece); one fell in the water.

Ordinary games on tape: four games, all at XL 10 to 12 around turns 16,000 to 20,000, with 8 stays of 9 to 52 turns: they look in and leave. One Barbarian (XL 12, AC 0) fought soldiers at the arrival chamber in three short trips and picked up 11 K-rations and 28 C-rations.

## Spot check

Six entries and six exits replayed at native size from four pieces (a Samurai, a Valkyrie, a Caveman, a Ranger) all show the status line changing between "Fort Ludios $:..." and "Dlvl:NN" at the stated turns; two entries show "You have penetrated a high security area!" (one also "An alarm sounds!"). In the three ascender examples the hero enters carrying 4,000 to 8,000 gold and leaves with $0.

## Caveats

- Only 11 ascender games show a stay on tape out of 183 visits in the dumplogs, so the inside of the fort rests on a handful of players (one player supplies about a third of the long stays and most of the large gold rises).
- Dumplog rates are population rates; tape rates are not, because recordings cover only part of each game.
- Message counts are over-counts (repeated top lines); only presence is used.
- The "Stun" token in the status line of these pieces appears constantly and is ignored.
- No rate is available for ordinary players: they have no dumplogs.

## Files

`tools/ludios_dumplog.py`, `ludios_order.py`, `ludios_vanq.py` (dumplog tallies), `ludios_pieces.py`, `ludios_spot.py`, `ludios_analyze.py` (tape), `ludios_scan.py` (the discarded message-table scan). Outputs: `data/ludios-stays.json`, `data/ludios-stays-report.txt`, `data/ludios-dumplog.json`. Raw copies in `~/nao/events/ludios/` on quadro.
