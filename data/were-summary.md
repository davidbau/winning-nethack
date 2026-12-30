# Werecreatures in the early game: werejackal, wererat, werewolf, strong against ordinary players

Tool: `tools/were_scan.py` (scan on quadro from the combat scan pieces in `~/nao/events/combat/scan2/`, raw output `data/were-scan.json`; `analyze` here, analysis in `tools/were_analysis.py`). Cohorts as `tools/theft_scan.py`: strong = ascended and near-ascended games of 1,000+ turns, ordinary = the ordinary cohort, accounts over the book caps left out, tty recordings only (the only ones the combat scan replays), pieces of one game merged in time order. Recordings are partial, so every count is a lower bound. The early game is Dlvl 1 to 10 and XL 1 to 9 at the first line that names the werecreature. Intervals are 5th to 95th percentile of account resamples; NOT DIFFERENT where they overlap. The prose sections (findings, caveats, book sentences) are written by hand from the tables; the tables regenerate with `python3 tools/were_scan.py analyze data/were-scan.json data/were-summary.json data/were-summary.md` (it writes the tables to `data/were-summary.md.tables`).

- strong: 342 games, 156 accounts, 1,879,318 recorded turns (769,645 early), median game 44,888 turns; 175 early encounters, 460 decision screens
- ordinary: 229 games, 137 accounts, 1,002,698 recorded turns (952,951 early), median game 7,794 turns; 211 early encounters, 816 decision screens

Definitions. Encounter: top-line messages naming a werejackal, wererat or werewolf (corpse, farlook and "howling at the moon" lines excluded) with gaps of at most 30 turns; both forms carry the same name. Form: "bites!" and "changes into a jackal, rat or wolf" are the animal form (only the animal attack is AD_WERE); "hits!", "swings", "throws", "wields", "opens a door", "changes into a human" are the @ form; on a decision screen an '@' next to the hero means the @ form, otherwise a 'd' or 'r' next to the hero means the animal form; for a kill the nearest engaged letter before the kill. Decision screen: the game waits for a key with an engaged letter next to the hero (a highlighted pet is left out); the action is read from the next screen as in `tools/combat_lib.py`: melee, step away (every engaged letter two or more squares off), move but still adjacent, stairs or fall, Elbereth, prayer, zap or cast, quaff, read or apply, throw or fire, stethoscope ("Status of" line: a free action), close a door, other (wait, search, unread). Summons: "The X summons help!" and "You feel hemmed in." Infection: "You feel feverish."; cure: "You feel purified." (method read from the lines before it: prayer, holy water, wolfsbane) or "Your affinity to ... disappears!". Confined: at most 2 of the 8 neighbouring squares open (floor, corridor, doorway, stairs or an occupied square). Killer check: a death counts for an encounter only when the game's death line names a werecreature, jackal, rat, wolf, warg, coyote or fox.

## Findings

1. Strong players meet werecreatures as often as ordinary players do: 2.3 early encounters per 10,000 recorded early turns for both. Species mix is the same: wererat 49% and 40%, werejackal 39% and 44%, werewolf 12% and 17% of encounters.
2. The kills are about the same: the hero kills the werecreature in 68% (strong) and 69% (ordinary) of early encounters; a pet or another monster kills it in 15% and 8%. Strong players kill it in melee in 57% of encounters (ordinary 48%), with a missile, wand or spell in 11% (21%).
3. The cost differs. Strong players take 0.43 bites per encounter and ordinary players 0.94; an encounter has a bite in 23% against 37%; "You feel feverish." ends 5% of early encounters against 10%, and 3.2% of strong games contain a fever line against 8.7% of ordinary games. No strong hero died in an early encounter; 3 of 211 ordinary heroes did (1.4%), and 3 ordinary games (1.3%) end "killed by a werecreature".
4. Strong players kill it in the @ form more often: 64% of known-form kills against 49%. The @ form hits with a weapon and cannot infect; the animal form bites. Strong players also spend fewer decision screens next to it per encounter (3.7 against 5.1).
5. The animal form is the cost. Encounters whose first line shows the animal form average 1.47 bites and end feverish 16% of the time; those that open in the @ form average 0.41 bites and 4.4% (both cohorts pooled, 137 and 180 encounters). Each bite that hit infected in 13% (strong) and 12% (ordinary) of the clean-bite cases; C allows 25% before magic cancellation.
6. Most decisions are the same: attack on the first screen next to it 60% and 55%; step away at least once in 26% and 26%; take stairs in 2 of 126 and 1 of 159 encounters; close a door in 3 of 175 and 3 of 211; engrave Elbereth in 6% and 4%, and when the form was known 5 of 6 strong engravings were made with the @ form next to the hero, which ignores it.
7. Summoning: the hero meets a summons line in 8% of strong encounters and 18% of ordinary ones (5.2 and 7.8 per 100 werecreature attack lines; C allows 10 per 100 attack turns). Nobody retreats: on the next screens after a first summons 0 of 14 strong and 0 of 36 ordinary heroes stepped away or took stairs; 64% and 67% attacked, they killed 1.2 and 1.1 pack members in 40 turns, and 64% and 54% killed the werecreature afterwards. HP fell below 1/3 in 21% and 24% of encounters with a summons, 4% and 8% without one.
8. The cure is prayer. All 12 strong infections were cured later in the recording (10 by prayer, 2 by wolfsbane) in a median of 10 turns (IQR 4 to 142); 19 of 24 ordinary infections were (17 by prayer, 1 holy water, 1 wolfsbane) in a median of 27 turns. 25% of strong infections and 54% of ordinary ones turned the hero into the beast before the cure (NOT DIFFERENT).
9. Position does not separate the cohorts: 12% of strong decision screens and 20% of ordinary ones are confined (NOT DIFFERENT); the same measure over every early fight is 10.6% and 13.6%. Strong players do not seek corridors or doorways for this fight. Among their encounters whose first screen next to it was confined (n 21) the bites per encounter were 0.19 against 0.63 in the open (n 105); too few for an interval.
10. Silver, missiles and items are rare early: a silver weapon sears it in 4% of strong and 1% of ordinary encounters with a melee attack (5 and 2 encounters); strong players use a missile, wand or spell before it is adjacent in 9% of encounters (ordinary 17%, NOT DIFFERENT); when they do, bites per encounter drop to 0.06 (n 16; ordinary and strong pooled 0.26 against 0.78, n 51 and 335). Ordinary players cast spells in 28% of encounters, strong players in 8% (wizards are 35% of ordinary early encounters, 17% of strong).
11. A pet that joins the fight halves the bites (0.51 against 0.80 per encounter, pooled) and the hero lands the kill less often (47% against 78%).


### 1. Encounters in the early game (Dlvl 1 to 10, XL 1 to 9)

Encounter = werecreature-naming messages with gaps of at most 30 turns. Games with 1,000+ recorded early turns for the share row.

| | strong | ordinary | verdict |
|---|---|---|---|
| games | 342 (156 accounts) | 229 (137 accounts) |  |
| recorded early turns | 769645 | 952951 |  |
| early encounters | 175 | 211 |  |
| games (1,000+ early turns) with an early encounter | 57.2% (50.4 to 65.3); 79 of 138 | 51.1% (45.6 to 56.7); 97 of 190 | NOT DIFFERENT |
| early encounters per 10,000 recorded early turns [point, lo, hi] | [2.27, 1.94, 2.63] | [2.21, 1.94, 2.51] | NOT DIFFERENT |
| species: werejackal | 39.4% (32.9 to 46.4); 69 of 175 | 43.6% (37.3 to 50.0); 92 of 211 | NOT DIFFERENT |
| species: wererat | 48.6% (42.7 to 54.6); 85 of 175 | 39.8% (33.8 to 46.0); 84 of 211 | NOT DIFFERENT |
| species: werewolf | 12.0% (7.4 to 16.6); 21 of 175 | 16.6% (12.4 to 20.8); 35 of 211 | NOT DIFFERENT |
| first seen: median Dlvl (first encounter in the recording, any depth) | 5.0 (IQR 4.0 to 11.0); n 118 | 5 (IQR 3.0 to 6.0); n 107 |  |
| first seen: median XL | 7 (IQR 4.0 to 12.0); n 123 | 5 (IQR 4.0 to 7.0); n 107 |  |
| first seen at XL 4 or lower | 32.5% (25.6 to 40.2); 40 of 123 | 40.2% (32.1 to 47.6); 43 of 107 | NOT DIFFERENT |
| first seen at Dlvl 4 or higher up (Dlvl 1 to 4) | 41.5% (35.1 to 48.5); 49 of 118 | 47.7% (40.4 to 54.4); 51 of 107 | NOT DIFFERENT |
| first line shows the animal form | 36.6% (28.8 to 43.2); 52 of 142 | 48.6% (42.3 to 55.1); 85 of 175 | NOT DIFFERENT |

### 2. How early encounters end and what they cost

| | strong | ordinary | verdict |
|---|---|---|---|
| hero killed it | 68.0% (59.7 to 75.4); 119 of 175 | 69.2% (63.0 to 76.1); 146 of 211 | NOT DIFFERENT |
|   by melee | 57.1% (46.7 to 66.2); 100 of 175 | 48.3% (39.8 to 57.4); 102 of 211 | NOT DIFFERENT |
|   by missile, wand or spell | 10.9% (6.3 to 16.4); 19 of 175 | 20.9% (14.4 to 27.3); 44 of 211 | NOT DIFFERENT |
| killed by a pet or another monster | 14.9% (9.5 to 21.4); 26 of 175 | 8.1% (4.4 to 12.3); 17 of 211 | NOT DIFFERENT |
| no kill seen | 17.1% (11.9 to 22.8); 30 of 175 | 22.7% (16.3 to 28.6); 48 of 211 | NOT DIFFERENT |
| level changed within the encounter | 4.6% (1.9 to 7.2); 8 of 175 | 1.9% (0.4 to 3.8); 4 of 211 | NOT DIFFERENT |
| hero died within 30 turns of the last line, killed by a werecreature or its pack | 0.0% (0.0 to 0.0); 0 of 175 | 1.4% (0.4 to 2.9); 3 of 211 | strong lower |
| a pet or ally attacks it | 33.7% (27.0 to 41.2); 59 of 175 | 28.4% (21.6 to 36.3); 60 of 211 | NOT DIFFERENT |
| HP fell below 1/2 | 11.4% (7.6 to 16.1); 20 of 175 | 17.1% (12.5 to 22.4); 36 of 211 | NOT DIFFERENT |
| HP fell below 1/3 | 5.7% (2.8 to 8.8); 10 of 175 | 10.9% (6.7 to 15.8); 23 of 211 | NOT DIFFERENT |
| HP below 1/2 at the first line | 4.6% (2.1 to 8.1); 8 of 175 | 4.3% (2.1 to 6.9); 9 of 211 | NOT DIFFERENT |
| HP fraction at the first line (median) | 1.0 (IQR 0.87 to 1.0); n 175 | 1.0 (IQR 0.9 to 1.0); n 211 |  |
| HP fraction at the last line (median) | 0.92 (IQR 0.7 to 1.0); n 175 | 0.92 (IQR 0.72 to 1.0); n 211 |  |
| lowest HP fraction in the encounter (median) | 0.89 (IQR 0.67 to 1.0); n 175 | 0.88 (IQR 0.65 to 1.0); n 211 |  |
| hero melee hits per melee kill (mean) | 2.04 [1.763, 2.333]; 100 kills | 2.255 [1.934, 2.616]; 102 kills |  |
| games ending killed by a werecreature (all depths) | 0.0% (0.0 to 0.0); 0 of 342 | 1.3% (0.4 to 2.6); 3 of 229 | strong lower |
| games ending killed by a jackal, rat, wolf, warg, coyote or fox of any origin (all depths) | 0.3% (0.0 to 0.9); 1 of 342 | 4.8% (2.7 to 7.2); 11 of 229 | strong lower |

### 3. Form when the hero kills it

The form is read from the nearest engaged letter before the kill (an @ is the human form), else from the last bite or weapon line.

| | strong | ordinary | verdict |
|---|---|---|---|
| kills with the form known | 114 | 142 |  |
| killed in the @ form | 64.0% (57.8 to 70.8); 73 of 114 | 48.6% (41.8 to 56.3); 69 of 142 | strong higher |
| killed in the animal form | 36.0% (29.2 to 42.2); 41 of 114 | 51.4% (43.7 to 58.2); 73 of 142 | strong lower |
| decision screens with the animal form next to the hero | 45.9% (35.8 to 55.2); 211 of 460 | 55.1% (48.7 to 61.5); 450 of 816 | NOT DIFFERENT |

### 4a. Decision screens: all decision screens

Screens where the game waits for a key with an engaged letter next to the hero; the action is what the next screen shows.

| | strong | ordinary | verdict |
|---|---|---|---|
| screens | 460 | 816 |  |
| melee | 47.4% (35.0 to 59.3); 218 of 460 | 46.3% (39.1 to 54.7); 378 of 816 | NOT DIFFERENT |
| step away (all engaged letters 2+ squares off) | 15.2% (8.4 to 22.5); 70 of 460 | 14.3% (9.7 to 19.1); 117 of 816 | NOT DIFFERENT |
| move, still next to it | 8.3% (5.9 to 11.5); 38 of 460 | 5.9% (3.8 to 7.7); 48 of 816 | NOT DIFFERENT |
| stairs or fall | 0.4% (0.0 to 0.9); 2 of 460 | 0.1% (0.0 to 0.4); 1 of 816 | NOT DIFFERENT |
| Elbereth | 0.2% (0.0 to 0.6); 1 of 460 | 1.0% (0.4 to 1.7); 8 of 816 | NOT DIFFERENT |
| pray | 0.4% (0.0 to 0.9); 2 of 460 | 0.6% (0.1 to 1.3); 5 of 816 | NOT DIFFERENT |
| zap a wand or cast a spell | 3.9% (1.8 to 6.7); 18 of 460 | 8.6% (5.2 to 12.5); 70 of 816 | NOT DIFFERENT |
| quaff, read or apply | 0.9% (0.2 to 1.8); 4 of 460 | 1.8% (1.0 to 2.8); 15 of 816 | NOT DIFFERENT |
| throw or fire | 0.0% (0.0 to 0.0); 0 of 460 | 0.1% (0.0 to 0.4); 1 of 816 | NOT DIFFERENT |
| stethoscope (free action) | 1.7% (0.0 to 4.4); 8 of 460 | 0.2% (0.0 to 0.7); 2 of 816 | NOT DIFFERENT |
| close a door | 0.0% (0.0 to 0.0); 0 of 460 | 0.0% (0.0 to 0.0); 0 of 816 | NOT DIFFERENT |
| other (wait, search, unread) | 21.5% (15.4 to 28.9); 99 of 460 | 21.0% (16.2 to 26.1); 171 of 816 | NOT DIFFERENT |

### 4b. Decision screens: the @ form next to the hero

Screens where the game waits for a key with an engaged letter next to the hero; the action is what the next screen shows.

| | strong | ordinary | verdict |
|---|---|---|---|
| screens | 249 | 366 |  |
| melee | 42.2% (30.4 to 56.5); 105 of 249 | 43.4% (34.4 to 53.2); 159 of 366 | NOT DIFFERENT |
| step away (all engaged letters 2+ squares off) | 15.7% (5.9 to 25.9); 39 of 249 | 12.3% (8.0 to 17.5); 45 of 366 | NOT DIFFERENT |
| move, still next to it | 10.4% (7.0 to 14.7); 26 of 249 | 8.2% (4.7 to 11.1); 30 of 366 | NOT DIFFERENT |
| stairs or fall | 0.4% (0.0 to 1.0); 1 of 249 | 0.0% (0.0 to 0.0); 0 of 366 | NOT DIFFERENT |
| Elbereth | 0.0% (0.0 to 0.0); 0 of 249 | 0.3% (0.0 to 0.8); 1 of 366 | NOT DIFFERENT |
| pray | 0.8% (0.0 to 1.5); 2 of 249 | 1.4% (0.2 to 2.9); 5 of 366 | NOT DIFFERENT |
| zap a wand or cast a spell | 6.0% (2.9 to 10.5); 15 of 249 | 9.6% (5.1 to 15.5); 35 of 366 | NOT DIFFERENT |
| quaff, read or apply | 0.8% (0.0 to 1.8); 2 of 249 | 2.5% (1.3 to 3.7); 9 of 366 | NOT DIFFERENT |
| throw or fire | 0.0% (0.0 to 0.0); 0 of 249 | 0.3% (0.0 to 0.8); 1 of 366 | NOT DIFFERENT |
| stethoscope (free action) | 1.2% (0.0 to 3.4); 3 of 249 | 0.0% (0.0 to 0.0); 0 of 366 | NOT DIFFERENT |
| close a door | 0.0% (0.0 to 0.0); 0 of 249 | 0.0% (0.0 to 0.0); 0 of 366 | NOT DIFFERENT |
| other (wait, search, unread) | 22.5% (13.2 to 31.8); 56 of 249 | 22.1% (13.4 to 31.7); 81 of 366 | NOT DIFFERENT |

### 4c. Decision screens: only the animal form (no @) next to the hero

Screens where the game waits for a key with an engaged letter next to the hero; the action is what the next screen shows.

| | strong | ordinary | verdict |
|---|---|---|---|
| screens | 211 | 450 |  |
| melee | 53.6% (38.6 to 65.7); 113 of 211 | 48.7% (38.5 to 58.9); 219 of 450 | NOT DIFFERENT |
| step away (all engaged letters 2+ squares off) | 14.7% (9.1 to 22.5); 31 of 211 | 16.0% (8.9 to 23.3); 72 of 450 | NOT DIFFERENT |
| move, still next to it | 5.7% (3.3 to 9.0); 12 of 211 | 4.0% (1.9 to 6.0); 18 of 450 | NOT DIFFERENT |
| stairs or fall | 0.5% (0.0 to 1.4); 1 of 211 | 0.2% (0.0 to 0.6); 1 of 450 | NOT DIFFERENT |
| Elbereth | 0.5% (0.0 to 1.3); 1 of 211 | 1.6% (0.7 to 2.5); 7 of 450 | NOT DIFFERENT |
| pray | 0.0% (0.0 to 0.0); 0 of 211 | 0.0% (0.0 to 0.0); 0 of 450 | NOT DIFFERENT |
| zap a wand or cast a spell | 1.4% (0.0 to 4.2); 3 of 211 | 7.8% (4.6 to 12.1); 35 of 450 | strong lower |
| quaff, read or apply | 0.9% (0.0 to 2.3); 2 of 211 | 1.3% (0.5 to 2.3); 6 of 450 | NOT DIFFERENT |
| throw or fire | 0.0% (0.0 to 0.0); 0 of 211 | 0.0% (0.0 to 0.0); 0 of 450 | NOT DIFFERENT |
| stethoscope (free action) | 2.4% (0.0 to 5.9); 5 of 211 | 0.4% (0.0 to 1.3); 2 of 450 | NOT DIFFERENT |
| close a door | 0.0% (0.0 to 0.0); 0 of 211 | 0.0% (0.0 to 0.0); 0 of 450 | NOT DIFFERENT |
| other (wait, search, unread) | 20.4% (14.2 to 27.6); 43 of 211 | 20.0% (16.1 to 23.9); 90 of 450 | NOT DIFFERENT |

### 4d. Decision screens: HP at or below 1/3

Screens where the game waits for a key with an engaged letter next to the hero; the action is what the next screen shows.

| | strong | ordinary | verdict |
|---|---|---|---|
| screens | 14 | 53 |  |
| melee | 28.6% (0.0 to 57.1); 4 of 14 | 28.3% (17.7 to 42.6); 15 of 53 | NOT DIFFERENT |
| step away (all engaged letters 2+ squares off) | 21.4% (0.0 to 50.0); 3 of 14 | 20.8% (8.8 to 28.8); 11 of 53 | NOT DIFFERENT |
| move, still next to it | 0.0% (0.0 to 0.0); 0 of 14 | 3.8% (0.0 to 9.1); 2 of 53 | NOT DIFFERENT |
| stairs or fall | 7.1% (0.0 to 18.8); 1 of 14 | 1.9% (0.0 to 6.5); 1 of 53 | NOT DIFFERENT |
| Elbereth | 0.0% (0.0 to 0.0); 0 of 14 | 1.9% (0.0 to 6.1); 1 of 53 | NOT DIFFERENT |
| pray | 14.3% (0.0 to 30.0); 2 of 14 | 7.5% (0.0 to 16.7); 4 of 53 | NOT DIFFERENT |
| zap a wand or cast a spell | 7.1% (0.0 to 15.8); 1 of 14 | 5.7% (0.0 to 15.2); 3 of 53 | NOT DIFFERENT |
| quaff, read or apply | 0.0% (0.0 to 0.0); 0 of 14 | 7.5% (2.5 to 15.0); 4 of 53 | strong lower |
| throw or fire | 0.0% (0.0 to 0.0); 0 of 14 | 0.0% (0.0 to 0.0); 0 of 53 | NOT DIFFERENT |
| stethoscope (free action) | 0.0% (0.0 to 0.0); 0 of 14 | 0.0% (0.0 to 0.0); 0 of 53 | NOT DIFFERENT |
| close a door | 0.0% (0.0 to 0.0); 0 of 14 | 0.0% (0.0 to 0.0); 0 of 53 | NOT DIFFERENT |
| other (wait, search, unread) | 21.4% (7.1 to 35.7); 3 of 14 | 22.6% (15.0 to 29.5); 12 of 53 | NOT DIFFERENT |

### 4e. Decision screens: HP above 1/3

Screens where the game waits for a key with an engaged letter next to the hero; the action is what the next screen shows.

| | strong | ordinary | verdict |
|---|---|---|---|
| screens | 446 | 763 |  |
| melee | 48.0% (35.7 to 60.0); 214 of 446 | 47.6% (40.0 to 57.4); 363 of 763 | NOT DIFFERENT |
| step away (all engaged letters 2+ squares off) | 15.0% (8.2 to 22.5); 67 of 446 | 13.9% (9.0 to 18.7); 106 of 763 | NOT DIFFERENT |
| move, still next to it | 8.5% (6.1 to 11.7); 38 of 446 | 6.0% (3.8 to 7.9); 46 of 763 | NOT DIFFERENT |
| stairs or fall | 0.2% (0.0 to 0.5); 1 of 446 | 0.0% (0.0 to 0.0); 0 of 763 | NOT DIFFERENT |
| Elbereth | 0.2% (0.0 to 0.6); 1 of 446 | 0.9% (0.3 to 1.6); 7 of 763 | NOT DIFFERENT |
| pray | 0.0% (0.0 to 0.0); 0 of 446 | 0.1% (0.0 to 0.4); 1 of 763 | NOT DIFFERENT |
| zap a wand or cast a spell | 3.8% (1.6 to 6.7); 17 of 446 | 8.8% (5.1 to 13.2); 67 of 763 | NOT DIFFERENT |
| quaff, read or apply | 0.9% (0.2 to 1.9); 4 of 446 | 1.4% (0.6 to 2.4); 11 of 763 | NOT DIFFERENT |
| throw or fire | 0.0% (0.0 to 0.0); 0 of 446 | 0.1% (0.0 to 0.4); 1 of 763 | NOT DIFFERENT |
| stethoscope (free action) | 1.8% (0.0 to 4.6); 8 of 446 | 0.3% (0.0 to 0.7); 2 of 763 | NOT DIFFERENT |
| close a door | 0.0% (0.0 to 0.0); 0 of 446 | 0.0% (0.0 to 0.0); 0 of 763 | NOT DIFFERENT |
| other (wait, search, unread) | 21.5% (15.3 to 28.9); 96 of 446 | 20.8% (15.3 to 26.3); 159 of 763 | NOT DIFFERENT |

### 5. Fight or flee, per encounter with the werecreature next to the hero

| | strong | ordinary | verdict |
|---|---|---|---|
| encounters with a decision screen next to the hero | 126 | 159 |  |
| first screen next to it: attacks | 59.5% (52.5 to 66.4); 75 of 126 | 54.7% (47.4 to 61.8); 87 of 159 | NOT DIFFERENT |
| first screen next to it: steps away | 7.9% (4.2 to 11.7); 10 of 126 | 11.3% (7.6 to 14.9); 18 of 159 | NOT DIFFERENT |
| steps away at least once | 26.2% (18.7 to 34.4); 33 of 126 | 26.4% (20.4 to 32.2); 42 of 159 | NOT DIFFERENT |
| takes stairs (or falls) at least once | 1.6% (0.0 to 3.4); 2 of 126 | 0.6% (0.0 to 1.9); 1 of 159 | NOT DIFFERENT |
| quaffs, reads or applies something at least once | 3.2% (0.6 to 6.7); 4 of 126 | 8.8% (4.7 to 13.5); 14 of 159 | NOT DIFFERENT |
| zaps a wand or casts a spell at least once | 8.7% (4.6 to 13.5); 11 of 126 | 23.3% (16.0 to 30.8); 37 of 159 | strong lower |
| prays at least once | 1.6% (0.0 to 3.4); 2 of 126 | 1.9% (0.5 to 3.6); 3 of 159 | NOT DIFFERENT |
| engraves Elbereth (whole encounter) | 6.3% (2.2 to 10.5); 11 of 175 | 3.8% (1.9 to 6.0); 8 of 211 | NOT DIFFERENT |
| checks it with a stethoscope or probing ("Status of" line) | 2.3% (0.0 to 5.3); 4 of 175 | 0.0% (0.0 to 0.0); 0 of 211 | NOT DIFFERENT |
| closes a door ("The door closes.") | 1.7% (0.5 to 3.4); 3 of 175 | 1.4% (0.0 to 3.4); 3 of 211 | NOT DIFFERENT |
| "turns to flee" line | 5.7% (2.5 to 9.3); 10 of 175 | 11.8% (7.1 to 17.1); 25 of 211 | NOT DIFFERENT |
| Elbereth engravings: while the @ form was next to the hero / animal form / form unknown | 5 / 1 / 9 | 2 / 3 / 5 |  |
| steps away that land on a corridor square (of steps away) | 17.1% (8.7 to 25.5); 12 of 70 | 38.5% (20.9 to 54.8); 45 of 117 | NOT DIFFERENT |
| steps away that land on a doorway (of steps away) | 1.4% (0.0 to 5.0); 1 of 70 | 0.9% (0.0 to 2.6); 1 of 117 | NOT DIFFERENT |
| HP fraction at the first screen next to it (median) | 0.99 (IQR 0.81 to 1.0); n 126 | 1.0 (IQR 0.88 to 1.0); n 159 |  |
| decision screens next to it per encounter (mean) | 3.651 [3.026, 4.361] | 5.132 [4.302, 6.11] |  |

### 6. Summoned help

C: each attack turn next to the hero, 1 in 10 (see c_facts). Lines counted: "summons help!" and "You feel hemmed in."

| | strong | ordinary | verdict |
|---|---|---|---|
| encounters with a summoning line | 8.0% (4.7 to 11.5); 14 of 175 | 17.5% (13.1 to 22.2); 37 of 211 | strong lower |
| summoning lines per 100 werecreature attack lines | 5.243 [3.279, 7.075]; 14 lines of 267 | 7.788 [6.032, 9.899]; 44 lines of 565 |  |
| after the first summons (5 turns): attacks | 64.3% (40.0 to 85.7); 9 of 14 | 66.7% (52.9 to 79.5); 24 of 36 | NOT DIFFERENT |
| after the first summons: steps away or takes stairs | 0.0% (0.0 to 0.0); 0 of 14 | 0.0% (0.0 to 0.0); 0 of 36 | NOT DIFFERENT |
| after the first summons: level changes within 30 turns | 7.1% (0.0 to 21.4); 1 of 14 | 16.2% (2.8 to 29.7); 6 of 37 | NOT DIFFERENT |
| after the first summons: pack kills by the hero within 40 turns (mean per summons) | 1.214 [0.692, 1.714]; n 14 | 1.054 [0.725, 1.432]; n 37 |  |
| after the first summons: hero kills the werecreature later | 64.3% (46.2 to 83.3); 9 of 14 | 54.1% (38.9 to 71.1); 20 of 37 | NOT DIFFERENT |
| HP fraction at the next line after the first summons (median) | 0.79 (IQR 0.67 to 0.95); n 14 | 0.92 (IQR 0.73 to 1.0); n 37 |  |
| lowest HP fraction in 40 turns after the first summons (median) | 0.51 (IQR 0.23 to 0.77); n 14 | 0.61 (IQR 0.28 to 0.83); n 37 |  |
| hero died within 60 turns of the first summons | 0.0% (0.0 to 0.0); 0 of 14 | 5.4% (0.0 to 11.9); 2 of 37 | NOT DIFFERENT |
| HP fell below 1/3: encounters with a summons | 21.4% (6.7 to 41.7); 3 of 14 | 24.3% (8.6 to 40.0); 9 of 37 | NOT DIFFERENT |
| HP fell below 1/3: encounters without one | 4.3% (1.4 to 7.8); 7 of 161 | 8.0% (4.6 to 11.8); 14 of 174 | NOT DIFFERENT |

### 7. Lycanthropy ("You feel feverish.")

Rate per clean bite = fever lines per "The X bites!" line while the hero was not already infected in the recording (all depths; C: 1 in 4 before magic cancellation).

| | strong | ordinary | verdict |
|---|---|---|---|
| bites per early encounter (mean) | 0.434 [0.274, 0.626] | 0.943 [0.722, 1.179] |  |
| early encounters with at least one bite | 22.9% (16.8 to 28.9); 40 of 175 | 37.0% (31.1 to 43.2); 78 of 211 | strong lower |
| early encounters ending in "You feel feverish." | 5.1% (2.4 to 7.7); 9 of 175 | 10.0% (6.6 to 13.5); 21 of 211 | NOT DIFFERENT |
| fever lines per 100 clean bites [point, lo, hi]; bites | [13.48, 8.82, 18.09]; 89 bites, 12 fevers | [11.54, 7.73, 16.92]; 208 bites, 24 fevers |  |
| games with any fever line (all depths) | 3.2% (1.8 to 4.7); 11 of 342 | 8.7% (5.9 to 11.7); 20 of 229 | strong lower |
| infections by species | {'werejackal': 5, 'wererat': 6, 'werewolf': 1} | {'werejackal': 8, 'wererat': 7, 'werewolf': 6, None: 3} |  |
| infections: median Dlvl / XL | 4.5 / 3.5 | 5.0 / 6.0 |  |
| infections with a cure line later in the recording | 100.0% (100.0 to 100.0); 12 of 12 | 79.2% (66.7 to 91.3); 19 of 24 | strong higher |
| cured within 1,000 turns (infections cured, or with 1,000+ recorded turns after) | 100.0% (100.0 to 100.0); 12 of 12 | 94.7% (84.2 to 100.0); 18 of 19 | NOT DIFFERENT |
| turns from fever to cure (median) | 10.0 (IQR 4.0 to 142.25); n 12 | 27 (IQR 8.0 to 192.0); n 19 |  |
| cure method (cured infections) | {'wolfsbane': 2, 'prayer': 10} | {'prayer': 17, 'holy water': 1, 'wolfsbane': 1} |  |
| "You turn into a were..." before the cure | 25.0% (7.1 to 45.5); 3 of 12 | 54.2% (39.1 to 69.2); 13 of 24 | NOT DIFFERENT |

### 8. Where the hero stands

Open squares = how many of the 8 neighbours are floor, corridor, doorway, stairs or occupied. Confined = 2 or fewer. Baseline = every screen in the early game with any non-pet letter next to the hero (all fights).

| | strong | ordinary | verdict |
|---|---|---|---|
| decision screens, confined (0 to 2 open) | 12.4% (7.8 to 18.6); 57 of 460 | 19.9% (12.2 to 29.2); 162 of 816 | NOT DIFFERENT |
| decision screens, 3 to 5 open | 42.2% (30.4 to 54.6); 194 of 460 | 44.6% (36.0 to 54.0); 364 of 816 | NOT DIFFERENT |
| decision screens, 6 to 8 open | 45.4% (33.1 to 57.1); 209 of 460 | 35.5% (26.8 to 43.6); 290 of 816 | NOT DIFFERENT |
| baseline: all fights, confined | 10.6% (9.0 to 12.0); 9536 of 90375 | 13.6% (12.1 to 15.4); 16371 of 120612 | strong lower |
| baseline: all fights, 6 to 8 open | 46.0% (43.1 to 50.2); 41565 of 90375 | 40.5% (37.1 to 43.5); 48904 of 120612 | NOT DIFFERENT |
| first screen next to it is confined | 16.7% (11.8 to 21.4); 21 of 126 | 14.5% (10.2 to 19.1); 23 of 159 | NOT DIFFERENT |
| first screen next to it is in the open (6 to 8) | 36.5% (27.4 to 46.0); 46 of 126 | 34.0% (27.2 to 40.9); 54 of 159 | NOT DIFFERENT |
| hero kills it after standing confined at some screen | 19.6% (13.2 to 26.5); 18 of 92 | 20.4% (14.5 to 26.5); 23 of 113 | NOT DIFFERENT |

### 9. Missiles, wands, spells, silver and items

| | strong | ordinary | verdict |
|---|---|---|---|
| any throw, fire, zap or spell prompt in the encounter | 17.1% (11.6 to 23.3); 30 of 175 | 35.1% (26.6 to 43.6); 74 of 211 | strong lower |
| a missile, wand or spell before it is next to the hero | 9.1% (5.2 to 13.5); 16 of 175 | 16.6% (10.5 to 22.3); 35 of 211 | NOT DIFFERENT |
| throw or fire | 4.0% (0.9 to 7.3); 7 of 175 | 4.3% (2.1 to 6.6); 9 of 211 | NOT DIFFERENT |
| zap a wand | 6.9% (2.9 to 11.4); 12 of 175 | 6.2% (3.8 to 9.0); 13 of 211 | NOT DIFFERENT |
| cast a spell | 8.0% (4.3 to 13.3); 14 of 175 | 27.5% (18.6 to 36.4); 58 of 211 | strong lower |
| a silver weapon sears it (of encounters with a melee attack) | 4.1% (0.7 to 8.3); 5 of 123 | 1.4% (0.0 to 4.5); 2 of 141 | NOT DIFFERENT |
| quaff | 2.3% (0.6 to 4.7); 4 of 175 | 2.8% (1.1 to 4.6); 6 of 211 | NOT DIFFERENT |
| read | 1.1% (0.0 to 3.3); 2 of 175 | 1.9% (0.5 to 3.5); 4 of 211 | NOT DIFFERENT |
| apply | 13.1% (9.0 to 17.6); 23 of 175 | 9.5% (4.9 to 14.4); 20 of 211 | NOT DIFFERENT |
| wield or swap weapons | 9.1% (4.9 to 13.9); 16 of 175 | 6.6% (3.8 to 10.3); 14 of 211 | NOT DIFFERENT |
| pray | 2.3% (0.6 to 4.2); 4 of 175 | 4.7% (2.7 to 6.9); 10 of 211 | NOT DIFFERENT |

### 10. What the approaches cost (early encounters, strong and ordinary pooled; cells by cohort in the json)

Not a causal comparison: the choice of approach depends on the situation. Bites = "The X bites!" lines (each can infect); HP lost = HP fraction at the first line minus the lowest.

| approach | n | bites per encounter | feverish | HP below 1/3 | hero kills it | hero died | HP lost (median) | summons |
|---|---|---|---|---|---|---|---|---|
| all early encounters | 386 | 0.712 [0.574, 0.866] | 7.8% (5.5 to 10.0); 30 of 386 | 8.5% (5.9 to 11.6); 33 of 386 | 68.7% (63.2 to 73.9); 265 of 386 | 0.8% (0.2 to 1.6); 3 of 386 | 0.03 | 13.2% (10.4 to 16.4); 51 of 386 |
| first screen next to it: confined | 44 | 0.773 [0.366, 1.279] | 4.5% (0.0 to 9.8); 2 of 44 | 11.4% (4.3 to 19.6); 5 of 44 | 65.9% (53.7 to 77.3); 29 of 44 | 4.5% (0.0 to 10.0); 2 of 44 | 0.05 | 13.6% (6.5 to 22.7); 6 of 44 |
| first screen next to it: open (3+) | 241 | 0.946 [0.751, 1.152] | 11.2% (8.3 to 14.5); 27 of 241 | 10.4% (6.9 to 14.6); 25 of 241 | 73.0% (66.5 to 79.2); 176 of 241 | 0.4% (0.0 to 1.2); 1 of 241 | 0.08 | 18.3% (14.1 to 22.1); 44 of 241 |
| first screen: attacks | 162 | 0.994 [0.756, 1.264] | 9.9% (6.7 to 13.5); 16 of 162 | 11.1% (6.7 to 16.4); 18 of 162 | 80.2% (73.6 to 85.9); 130 of 162 | 0.6% (0.0 to 1.9); 1 of 162 | 0.05 | 18.5% (13.5 to 23.7); 30 of 162 |
| first screen: steps away | 28 | 0.786 [0.333, 1.346] | 3.6% (0.0 to 10.3); 1 of 28 | 17.9% (6.9 to 30.8); 5 of 28 | 46.4% (32.1 to 60.7); 13 of 28 | 3.6% (0.0 to 10.3); 1 of 28 | 0.08 | 14.3% (3.7 to 26.9); 4 of 28 |
| missile, wand or spell before it is adjacent | 51 | 0.255 [0.077, 0.5] | 3.9% (0.0 to 9.3); 2 of 51 | 9.8% (2.2 to 19.0); 5 of 51 | 70.6% (58.0 to 82.7); 36 of 51 | 2.0% (0.0 to 5.8); 1 of 51 | 0.0 | 5.9% (0.0 to 14.0); 3 of 51 |
| no missile before adjacent | 335 | 0.782 [0.616, 0.962] | 8.4% (5.9 to 10.8); 28 of 335 | 8.4% (5.6 to 11.3); 28 of 335 | 68.4% (62.5 to 73.6); 229 of 335 | 0.6% (0.0 to 1.4); 2 of 335 | 0.03 | 14.3% (11.0 to 17.7); 48 of 335 |
| a pet or ally attacks it | 119 | 0.513 [0.356, 0.681] | 6.7% (3.1 to 10.7); 8 of 119 | 6.7% (2.7 to 11.2); 8 of 119 | 47.1% (37.6 to 56.0); 56 of 119 | 0.0% (0.0 to 0.0); 0 of 119 | 0.04 | 10.9% (6.6 to 15.5); 13 of 119 |
| no pet or ally attack seen | 267 | 0.801 [0.614, 1.017] | 8.2% (5.4 to 11.1); 22 of 267 | 9.4% (6.2 to 13.3); 25 of 267 | 78.3% (73.0 to 83.5); 209 of 267 | 1.1% (0.3 to 2.2); 3 of 267 | 0.02 | 14.2% (10.5 to 18.3); 38 of 267 |
| first form: human | 180 | 0.406 [0.268, 0.562] | 4.4% (2.2 to 7.0); 8 of 180 | 10.0% (6.7 to 13.7); 18 of 180 | 67.8% (60.8 to 74.0); 122 of 180 | 0.6% (0.0 to 1.7); 1 of 180 | 0.05 | 14.4% (10.3 to 19.1); 26 of 180 |
| first form: animal | 137 | 1.474 [1.212, 1.775] | 16.1% (11.3 to 20.3); 22 of 137 | 10.2% (5.5 to 15.9); 14 of 137 | 71.5% (64.8 to 78.3); 98 of 137 | 1.5% (0.0 to 3.4); 2 of 137 | 0.08 | 18.2% (12.7 to 23.9); 25 of 137 |

Strong only:

| approach | n | bites per encounter | feverish | HP below 1/3 | hero kills it | hero died |
|---|---|---|---|---|---|---|
| all early encounters | 175 | 0.434 [0.274, 0.626] | 5.1% (2.4 to 7.7); 9 of 175 | 5.7% (2.8 to 8.8); 10 of 175 | 68.0% (59.7 to 75.4); 119 of 175 | 0.0% (0.0 to 0.0); 0 of 175 |
| first screen next to it: confined | 21 | 0.19 [0.048, 0.333] | 0.0% (0.0 to 0.0); 0 of 21 | 4.8% (0.0 to 13.0); 1 of 21 | 76.2% (61.9 to 90.5); 16 of 21 | 0.0% (0.0 to 0.0); 0 of 21 |
| first screen next to it: open (3+) | 105 | 0.629 [0.381, 0.893] | 8.6% (4.4 to 12.7); 9 of 105 | 6.7% (2.8 to 11.0); 7 of 105 | 72.4% (63.0 to 80.5); 76 of 105 | 0.0% (0.0 to 0.0); 0 of 105 |
| first screen: attacks | 75 | 0.6 [0.297, 0.908] | 9.3% (4.1 to 14.3); 7 of 75 | 5.3% (1.4 to 9.7); 4 of 75 | 82.7% (74.6 to 90.5); 62 of 75 | 0.0% (0.0 to 0.0); 0 of 75 |
| first screen: steps away | 10 | 0.3 [0.0, 0.7] | 0.0% (0.0 to 0.0); 0 of 10 | 20.0% (0.0 to 44.4); 2 of 10 | 40.0% (20.0 to 66.7); 4 of 10 | 0.0% (0.0 to 0.0); 0 of 10 |
| missile, wand or spell before it is adjacent | 16 | 0.062 [0.0, 0.15] | 0.0% (0.0 to 0.0); 0 of 16 | 12.5% (0.0 to 25.0); 2 of 16 | 75.0% (53.3 to 92.9); 12 of 16 | 0.0% (0.0 to 0.0); 0 of 16 |
| no missile before adjacent | 159 | 0.472 [0.301, 0.685] | 5.7% (2.8 to 8.9); 9 of 159 | 5.0% (2.3 to 7.8); 8 of 159 | 67.3% (59.1 to 75.0); 107 of 159 | 0.0% (0.0 to 0.0); 0 of 159 |
| a pet or ally attacks it | 59 | 0.288 [0.141, 0.474] | 3.4% (0.0 to 7.8); 2 of 59 | 5.1% (0.0 to 11.9); 3 of 59 | 44.1% (30.5 to 58.1); 26 of 59 | 0.0% (0.0 to 0.0); 0 of 59 |
| no pet or ally attack seen | 116 | 0.509 [0.293, 0.77] | 6.0% (2.6 to 9.8); 7 of 116 | 6.0% (2.8 to 9.5); 7 of 116 | 80.2% (73.2 to 87.1); 93 of 116 | 0.0% (0.0 to 0.0); 0 of 116 |
| first form: human | 90 | 0.233 [0.116, 0.38] | 2.2% (0.0 to 5.1); 2 of 90 | 8.9% (4.4 to 13.5); 8 of 90 | 71.1% (62.6 to 79.5); 64 of 90 | 0.0% (0.0 to 0.0); 0 of 90 |
| first form: animal | 52 | 1.058 [0.66, 1.5] | 13.5% (6.4 to 19.7); 7 of 52 | 3.8% (0.0 to 7.8); 2 of 52 | 69.2% (58.9 to 78.7); 36 of 52 | 0.0% (0.0 to 0.0); 0 of 52 |

## C facts used (verified in nethack-c/upstream; file and line in `data/were-summary.json` under "c_facts")

| fact | source |
|---|---|
| lycanthropy bite | src/uhitm.c:4265-4290 mhitm_ad_were: only the bite attack (AD_WERE; the animal forms) can infect; 1 in 4 per hit (!rn2(4), line 4279) when u.ulycn is NON_PM, no Protection_from_shape_changers, no weapon that defends against AD_WERE, and magic cancellation does not negate (mhitm_mgc_atk_negated); message "You feel feverish." |
| attack of each form | include/monsters.h:220-228 werejackal d: bite AD_WERE 1d4, level 2; 267-275 werewolf d: bite AD_WERE 2d6, level 5; 911-919 wererat r: bite AD_WERE 1d4, level 2; 2609-2635 the @ forms: weapon attack AD_PHYS 2d4 (levels 2, 2, 5), no lycanthropy; all with M1_REGEN (lines 225, 272, 916, 2614, 2623, 2632) |
| regeneration | src/monmove.c:307-310 mon_regen: a regenerating monster heals 1 hit point every turn (others every 20th turn); src/were.c:127 a form change heals 1/4 of the lost hit points |
| summoning | src/mhitu.c:727-733 summonmu runs when the were creature is adjacent (!range2) and not cancelled; src/mhitu.c:974-1030 either form: 1 in 10 per attack turn (!rn2(10), line 989) "The X summons help!"; "You feel hemmed in." when no helper is seen; src/were.c:142-190 rnd(5) helpers placed next to the hero: wererat sewer rat 2/3, giant rat 2/9, rabid rat 1/9; werejackal jackal 6/7, coyote 2/21, fox 1/21; werewolf wolf 4/5, warg 1/10, winter wolf 1/10 |
| form change | src/mhitu.c:975-984 when adjacent: @ to animal with chance 1 in 5 (1 in 3 at night), animal to @ 1 in 30; src/were.c:9-45 each turn: @ to animal 1 in 50 by day and 1 in 30 at night (full moon 1 in 10 and 1 in 3), animal to @ 1 in 30; the change prints "The X changes into a jackal/rat/wolf/human." (src/were.c:114) |
| Elbereth and scare monster | src/monmove.c:241-262 onscary: magical scaring (a scroll of scare monster or a written Elbereth, which is tested at the end of the function) does not affect a monster whose mlet is S_HUMAN (line 259-260), so the @ forms (monsters.h:2609-2635 are S_HUMAN) ignore it; the animal forms (S_DOG, S_RODENT) respect Elbereth; src/were.c:135-137 a were that turns into an animal next to a scary square flees 2 to 10 turns |
| silver | src/mondata.c:524-529 hates_silver includes is_were (both forms); src/weapon.c:331-332 a silver weapon adds rnd(20) damage; src/uhitm.c:1663-1691 message "Your silver <weapon> sears the X's flesh!"; silver rings and a silver shield of reflection also count (src/uhitm.c:397-413) |
| cures | src/were.c:213-228 you_unwere(TRUE) prints "You feel purified."; callers: prayer fix_worst_trouble TROUBLE_LYCANTHROPE (src/pray.c:84 is a major trouble, priority 6, below stoning, sliming, strangling, lava, sickness, starvation, region danger and low hit points; src/pray.c:2151 safe when the prayer timeout is 200 or less and Luck is not negative; src/pray.c:1126-1157 off an altar action = rn1(Luck+2, 1) capped at 3: action 1 fixes only the worst major trouble, 2 or more fix all major troubles, an alignment record below STRIDENT forces action 1), blessed water quaffed by a hero who is neither chaotic nor undead (src/potion.c:746-754), eating a sprig of wolfsbane (src/eat.c:2513-2516); a chaotic hero quaffing blessed water loses the affinity but takes 2d6 (src/potion.c:725-740) |
| what lycanthropy does | src/allmain.c:326-329 each turn 1 in 80 (1 in 60 at night) the hero turns into the beast form (you_were, src/were.c:192-211; not while a monster is nearby); it gives Drain_resistance (src/attrib.c:885) |
| night | src/calendar.c:215-220 night() is local hours 22 to 5; recordings carry the player real clock, so day or night is not known from the recording |

## Caveats

- Recordings are partial and the 30-turn encounter rule can split or merge fights; every count is a lower bound. The strong early-game counts come from 156 accounts but a few supply many: the largest three supply 14, 10 and 10 of the 175 early encounters (ordinary: 12, 10, 10 of 211).
- Both forms have the same name on screen. The form of a kill or a decision is inferred from the letter next to the hero or from the last bite or weapon line; 5 strong and 4 ordinary kills have no form. A summoned jackal or rat next to the hero can stand in for the animal form when no @ is adjacent.
- Bites are counted from "The X bites!" lines the player saw; an unseen werecreature ("It bites!") is not counted. Infection per bite (13% and 12%) mixes magic cancellation levels and bites taken while already infected without a recorded fever line.
- Cure times run from the fever line to the next "You feel purified." in the recording; infections near the end of a piece have no cure line. The method is read from the 25 turns before the cure line; a prayer that fixed low hit points and lycanthropy together shows as a prayer cure.
- Day or night is unknown (the game uses the player real clock), so the C chances that depend on night() cannot be matched to encounters.
- Role mix differs: wizards are 35% of ordinary early encounters and 17% of strong ones, which drives the spell-casting difference; no role-matched table here.
- Decision screens read "other" in 22% of cases for both cohorts (waits, searches, actions with no message); "melee" is read from the hero attack messages of the following turn.
- The "pet or ally attacks it" and "missile before adjacent" rows are choices that depend on the situation (a pet only helps when it is near; a missile is thrown at range): they show association, not effect. Cells with n under 30 (summons aftermath, fever, confined starts) carry wide intervals.
- Silver use is read only from the "sears" message, which needs a hit with a silver weapon; a hero who carries silver but kills in one hit without a sear line (a miss never prints one) is not counted.
- Closing doors and upstairs retreats are rare enough (single digits) that the tables cannot rank them as tactics.

## Candidate book sentences

1. Strong players take 0.4 bites per werecreature encounter and ordinary players 0.9: 64% of strong kills happen while the monster is still an @, a form that cannot infect, against 49% for ordinary players.
2. The animal form is the whole cost: encounters that open with it average 1.5 bites and end in lycanthropy 16% of the time; encounters that open with the @ form average 0.4 bites and 4%.
3. Nobody runs from a summons: 0 of 50 players stepped away or took the stairs on the next screens; they killed one or two of the pack and fought on, and 57% went on to kill the werecreature.
4. Lycanthropy is cured by prayer: all 12 strong infections were cured, 10 by prayer and 2 by wolfsbane, in a median of 10 turns.
