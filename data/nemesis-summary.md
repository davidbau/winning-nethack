# Quest nemesis fights: coverage and what the recordings show

Cohort: the 794 recorded games (334 ascenders, 460 near-ascenders: Medusa killed, Gehennom entered or Dlvl 20 reached). The nemesis kill turn comes from the dumplog Major events ("killed <nemesis>", "averted death (killed by ...)"), deaths from the xlog; the fight is read from the per-piece message tables (`~/nao/events/raw`), whose records carry turn, location, XL, HP, AC. Raw rows are in `data/nemesis-fights.json`; scripts are `tools/nemesis_{scan,cov,list,trace,analyze}.py`.

## Do we have ttyrec data on it? Barely.

Dumplogs show the kill in 306 of the 334 recorded ascender games and 160 of 460 near-ascender games. The recordings show the fight itself (recording present at the goal level, nemesis seen, at least 30 records in the stay) in only 11 ascender games and 15 near-ascender games. Most pieces start after the Quest or end before it.

| Role (nemesis) | Asc games | Asc kill in dumplog | Asc fight recorded | Near games | Near kill | Near died to nemesis | Near fight recorded |
|---|---|---|---|---|---|---|---|
| Archeologist (Minion of Huhetotl) | 27 | 27 | 0 | 29 | 12 | 1 | 3 |
| Barbarian (Thoth Amon) | 23 | 21 | 0 | 23 | 8 | 0 | 1 |
| Caveman (Chromatic Dragon) | 15 | 15 | 0 | 12 | 2 | 1 | 1 |
| Healer (Cyclops) | 19 | 12 | 0 | 19 | 7 | 0 | 0 |
| Knight (Ixoth) | 16 | 14 | 1 | 21 | 9 | 0 | 0 |
| Monk (Master Kaen) | 15 | 13 | 0 | 31 | 12 | 2 | 1 |
| Priest (Nalzok) | 21 | 18 | 0 | 25 | 9 | 0 | 0 |
| Ranger (Scorpius) | 13 | 12 | 0 | 15 | 5 | 0 | 0 |
| Rogue (Master Assassin) | 25 | 22 | 2 | 24 | 4 | 0 | 1 |
| Samurai (Ashikaga Takauji) | 22 | 22 | 2 | 40 | 15 | 2 | 4 |
| Tourist (Master of Thieves) | 36 | 34 | 1 | 24 | 9 | 2 | 0 |
| Valkyrie (Lord Surtur) | 48 | 44 | 2 | 111 | 30 | 4 | 2 |
| Wizard (Dark One) | 54 | 52 | 3 | 86 | 38 | 0 | 2 |
| All | 334 | 306 | 11 | 460 | 160 | 12 | 15 |

Samurai: of the 22 recorded Samurai ascensions (26 in the dumplogs), all 22 show the kill, and 2 have the fight on tape (one more shows only the last message). Too few for statistics; below are the case descriptions. The statistics for all roles pooled rest on 11 ascender and 15 near-ascender fights.

## The nemesis (checked in the C source)

Level 15, speed 12, AC 0, magic resistance 40, three attacks of 2d6 (two weapon, one claw). The claw has a 1 in 20 chance per hit to steal a quest artifact, the Amulet or an invocation tool. He wants the quest artifact: if it lies on the floor of the goal level he picks it up and wields it (seen in 4 of the 6 Samurai fights below: "picks up", "wields a long samurai sword named the Tsurugi of Muramasa"; in the other two he was invisible and died as "it"). He wants artifacts the way the Wizard does, so he teleports: "vanishes and reappears next to you / farther away" turn after turn. Each hit with the Tsurugi that rolls a natural 1 (1 in 20) cuts a hero of normal size in half; life saving is the only protection. Negative AC lowers each hit by a random amount up to the hero's AC points (minimum 1 damage).

## Samurai fights on tape (six, from the message tables)

| Game | Result | At arrival: XL, HP, AC | Time at goal level | Notes |
|---|---|---|---|---|
| Ascender A | killed | 15, 178/178, -18 | 138 turns | 44 kills on the way, reflection (ray spells bounce off), never below 163 HP; an escort kunoichi used up her own life saving |
| Ascender B | killed | 17, 176/176, -21 | 92 turns | 35 kills, never below 162 HP; the hero kills "it": Takauji invisible |
| Near C | killed | 14, 128/138, -12 | 146 turns | invisible escorts (wand of make invisible), Takauji arrives, swings the Tsurugi once, killed the same turn |
| Near D | killed | 17, 171/171, -27 | 54 turns | lost about 20 HP in each of two rounds, blindfold put on against a gaze, killed in two blows |
| Near E | hero died | 14, 144/144, -2 | 697 turns | AC -2: Tsurugi rounds took 15 to 27 HP each; died after he teleported in and out four times |
| Near F | hero died | 14, 160/160, -10 | 410 turns | prayed at 13 HP and was healed fully; then at 147/160 "The razor-sharp blade cuts you in half" |

Also in the dumplogs: another Samurai ascender used life saving twice against "invisible Ashikaga Takauji" and killed him afterwards; one near-ascender Samurai averted death at the same fight. Deaths of Samurai at Takauji in the full xlog: 2 of 40 recorded near-ascender Samurai games, 0 of 22 ascender games.

## All roles, recorded fights

| | Ascenders (11 fights) | Near-ascenders (15 fights, 5 hero deaths) |
|---|---|---|
| Arrival XL, median | 15 | 14 |
| Arrival max HP, median | 161 | 157 |
| Arrival AC, median | -21 | -16 |
| Time at goal level, median turns | 162 | 146 |
| Lowest HP reached, share of max (median) | 92% | 75% |

Near-ascenders who died: AC -2 (Samurai), -3 (Archeologist), -10 (Samurai), -15 (Caveman, XL 23, 26 HP left), +5 (Valkyrie, 90 of 159 HP on arrival).

## What this suggests, and what it cannot show

- Ascenders arrive with AC around -21 against -16, and they stay near full HP through the fight. Both Samurai fights at AC -18 and -21 never dropped below 162 HP; the one at AC -2 took 25 HP per round.
- The cut-in-half roll is the part armor does not cover. Two recorded Samurai fights show the nemesis wielding the Tsurugi; one hero died from it at 147 of 160 HP. A life-saving amulet is the only protection, and the dumplogs show ascender Samurai spending one on him.
- Many kills are quick: when the nemesis comes to the hero he is dead in one or two rounds, so the exposure is short.
- It cannot show what the Samurai ascenders did to avoid him in the 20 untaped games (digging down, leaving the artifact picked up before he does, ranged attacks, blindfold); that would need the fights on screen.
- Counts of "escorts killed" mix every kill in the stay. "Time at goal level" is arrival to kill, not the fight with the nemesis alone.
- No frame replay was done: the six Samurai fights were read through the per-piece message tables (each row has the screen's turn, location, HP and AC), which come from the replayed screens.

## Detector notes
- The nemesis kill uses the dumplog line, so the turn is exact when the dumplog exists. A recorded "fight" needs the arrival at the goal level in the same piece.
- Goal level = the highest Quest level seen in the game (Home 5 or 6).
