# First vault heist per game

Source: 794 recorded games (334 ascenders, 460 near-ascenders: Medusa killed, Gehennom entered or Dlvl 20 reached) from `rawN` (tty and curses pieces only; the 121 legacy 80x24 pieces are left out because their turn counter is unreliable), 608 ordinary games for the comparison. Tools: `tools/vaultheist_scan.py` (run on quadro), `tools/vaultheist_analyze.py`; per-game scan `data/vaultheist-games.json.gz`; first-heist rows `data/vaultheist-rows.json`; numbers `data/vaultheist-summary.json`.

**Definition.** A heist is gold taken inside a closed 2x2 vault: the existing ledger detector (`gold_audit_analyze.vault_visits`, the 2x2 box of pickups with hero positions) for ascenders and near-ascenders, after dropping visits outside the observed turns. For the ordinary games, and for checking, a raw detector (three or more pickups of 51+ gold on one level within 15 turns, hero positions in one 2x2 block). The two agree on 157 levels; the raw one adds 11, the ledger one 7.

## Coverage

| | Games | Recording starts the game (first record by turn 300) | Games with a heist, all recordings | ...of those, start-covered games |
|---|---|---|---|---|
| Ascenders | 334 | 138 | 30 | 26 |
| Near-ascenders | 460 | 201 | 58 | 39 |

Only 14 ascender games are recorded for 80% of their turns, so the share of ascenders who ever heist cannot be read off the recordings directly (lower bound 9%, 30 of 334).

## 1. When (start-covered games, Kaplan-Meier)

Games are followed from turn 1 to the end of their continuous recording; a game with a heist is an event at its first heist, any other game drops out when its recording ends. The share with a first heist by turn X:

| By turn | Ascenders (138 games, 26 heists) | Near-ascenders (201, 39) | Pooled (339, 65) |
|---|---|---|---|
| 5,000 | 12% (5 to 20%) | 13% (8 to 18%) | 13% |
| 10,000 | 17% (9 to 29%) | 27% (19 to 35%) | 23% |
| 20,000 | 39% (25 to 60%) | 51% (35 to 63%) | 45% |
| 40,000 | 64% (34 to 100%) | 69% (42 to 86%) | 68% |

Median first heist: pooled 24,400 (90% interval 18,500 to 42,000), quartiles 12,100 and 42,000; ascenders alone 35,000 (17,500 to beyond range), quartiles 13,200 and 42,000. The median among only the games that show a heist is 4,800 for ascenders (26 games) and is not a median first heist: heists after the recording ends are invisible, so it is biased early. Only 2 ascender games and 1 near-ascender game are observed from the start past turn 40,000, so the 40,000 row is a stretch of the curve.

## 2. All recorded games with a heist

30 ascender and 58 near-ascender games have a heist in their recorded part. First-heist turn, all of them: ascenders median 7,500 (quartiles 2,000 and 17,500); this mixes start-covered and late recordings, so it is the least comparable. Per-game observed share is listed in `vaultheist-summary.json` (`all_with_heist`: turn and share of the game's turns recorded).

## 3. Share who ever heist

Lower bound: ascenders 9% (30 of 334), near-ascenders 13% (58 of 460). Coverage adjusted, three readings for ascenders: games recorded for 80%+ of their turns 10 of 14 = 71% (50 to 93%); Kaplan-Meier at 40,000 64% (34 to 100%); from the per-level rate below, about 8% of heard vault levels times roughly 6 heard vault levels per ascender game gives about 41%. A fair summary: about half to two thirds of ascenders rob a vault in a game, centre 60%. Near-ascenders: 50% (27 to 67%) of 26 well-covered games.

## 4. Against ordinary games, per vault level heard

Raw detector, vault levels where a sound was heard and at least 300 turns observed after (or a heist), heist within 6,000 turns of the first sound, account-resampled 90% intervals:

| Group | Levels | Heists | Rate |
|---|---|---|---|
| Ascenders | 509 | 42 | 8.3% (4.8 to 12.9) |
| Near-ascenders | 673 | 89 | 13.2% (9.6 to 17.0) |
| Ordinary | 828 | 76 | 9.2% (6.7 to 11.9) |

Per vault level, ascenders rob no more often than ordinary players; they hear about six vaults a game because their games are longer.

## 5. How, where, how much (first heist of each game)

| | Ascenders (30) | Near-ascenders (58) |
|---|---|---|
| Opening made in the wall seen | 12 | 33 |
| No opening seen (teleported in, or dug before this piece) | 16 | 24 |
| Recording starts at the heist | 2 | 1 |
| Dlvl 1 to 4 / 5 to 9 / 10 and deeper | 15 / 8 / 6 (median Dlvl 4) | 19 / 19 / 20 (median 7.5) |
| Median XL | 8 | 8 |
| Gold taken, median (quartiles) | 1,713 (926 to 3,032) | 3,016 (1,852 to 5,126) |
| Still carrying at least half of it 400 turns later | 31% | 42% |
| Heist before any vault sound was heard on the level | 3 of 30 | 6 of 58 |

Half of the ascenders' first heists are on Dlvl 1 to 4, which is where the gold is small (a vault holds 51 to 50+100*depth per square). About two thirds of heisters no longer carry half the gold 400 turns later (by this rough test).

## 6. Figure input and checks

For the timeline row, use the pooled Kaplan-Meier: median 24,400, middle half 12,100 to 42,000, 339 start-covered games with 65 heists, pie about 60% (40 to 70%). `figure_input` in the JSON holds the numbers and the reasons.

Spot check, 15 first heists drawn at random: all 15 show several pickups of tens to thousands of gold within a few turns, 8 with a wall opening made in the 300 turns before (an "opening in the wall" message), one right after a "You materialize in a different location" (Brudee), and 6 with no opening message in the recorded part. One looks doubtful (Gadzook, Dlvl 7: pickups of 326, 168 and 255 with a leprechaun corpse on the square; it may be a leprechaun hoard rather than a vault). Precision about 14 of 15. Recall: 10 vault levels drawn at random, sound heard, 1,500+ turns observed, no heist found: in 9 there is no pickup of vault size at all, and in the tenth (rschaff, level 26) four large piles at far-apart positions, which is floor gold. No missed heists. Against the ledger the raw detector misses 7 of 164 (4%).

## Open points

- The method split cannot separate "teleported in" from "dug in before this piece"; a vault dug into from a recording that starts later reads as "no opening seen".
- "Kept the gold" compares carried gold before and 400 to 1,500 turns after; spending in a shop can hide a kept haul.
- The ordinary comparison uses only the raw detector; the ledger pipeline was not run on ordinary games.
