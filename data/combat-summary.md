# Combat tactics from recordings: summary

Made by `tools/combat_report.py data/combat-analysis.json data/combat-ybc-p32.json`. The pipeline:
`tools/combat_scan.py` (quadro; native-size pyte replay of each tty recording piece, output in
`~/nao/events/combat/scan2/`, 1,363 pieces: 848 strong (rawN tty) and 515 ordinary) ->
`tools/combat_lib.py` (episodes) -> `tools/combat_analyze.py` (pooled tables, `data/combat-analysis.json`) and
`tools/combat_lowhp.py` (low-HP shares with account-resampled 95% intervals, `data/combat-lowhp.json`).
The ybc column is a 32-game Valkyrie panel (teleport main 2f8c7caf6e, seeds 23005 ... 23182, 30,000-turn
cap), recorded as a terminal stream and scanned by the same code through teleport's
`scripts/ybc-tactics-benchmark.py`; its validation against the game's own truth is in `data/combat-ybc-p32.json`
("validation") and in teleport `ybc/TACTICS_BENCHMARK.md`.

Definitions (see `tools/combat_lib.py`):
- **Episode**: one hostile species engaging the hero. It starts at the first "You hit/miss/kill the X", hero missile
  on X, or X attacking the hero, goes on while the next such message comes within 15 turns, and ends with X's death,
  the 15-turn gap, or a level change. Two monsters of one species at once are one episode.
- **Decision**: a screen where the game waits for a key with an episode monster's letter next to the hero (pets
  drawn underlined or reversed are left out). Its action is read from what follows: a move (step away = the hero
  ends two or more squares from every engaged letter it stood next to; otherwise "move, still adjacent"), stairs,
  an item prompt (potion, scroll, wand, spell, apply), Elbereth (an engrave prompt answered "Elbereth"), prayer,
  a hero attack message (melee), throw or fire, else other (wait, search, an action whose message was not read).
- **Disengage**: the first decision in an episode that is a step away, stairs, Elbereth, prayer or item.
- **HP fraction**: status-line HP over max HP on that screen, before the key.
- **Stage**: Dlvl at the episode's start in depth bands (Mines levels count by depth; the scan has no branch).
- Counts are pooled over pieces. Kills by the pet are the ones the hero saw ("The X is killed!"), a lower bound:
  on ybc the extractor sees 12% of pet kills.

Caveats: recordings are partial (observed turns are listed); ascender pieces are weighted to later play; one
near-ascender account makes 89% of that group's in-combat wield and 98% of its x commands, and 62% of its apply
(`top_account_share_*` in the json), so those rows are not a group property. Human columns mix roles; Valkyrie-only
rows are in the "role" table of `data/combat-analysis.json`.

## Combat tactics from recordings

### All stages

| | Ascenders | Near-ascenders | Ordinary | ybc |
|---|---|---|---|---|
| **Size** | | | | |
| episodes | 65,841 | 57,448 | 51,745 | 7,002 |
| recordings (games) | 383 | 393 | 514 | 32 |
| accounts | 80 | 161 | 186 | 32 |
| observed turns | 1,379,232 | 1,793,512 | 2,582,129 | 398,481 |
| episodes per 1,000 turns | 47.7 | 32.0 | 20.0 | 17.6 |
| combat actions per 1,000 turns | 114.8 | 72.2 | 45.0 | 32.7 |
| **Disengaging (first step away, stairs, escape item, Elbereth or prayer with the monster adjacent)** | | | | |
| HP fraction at disengage, median | 0.95 | 0.91 | 0.83 | 0.97 |
| HP fraction at disengage, lower quartile | 0.79 | 0.68 | 0.57 | 0.81 |
| share of disengages at or below 1/3 HP | 0.02 | 0.07 | 0.11 | 0.03 |
| share of adjacent episodes never disengaged | 0.73 | 0.79 | 0.80 | 0.76 |
| disengage by stepping away | 0.56 | 0.57 | 0.48 | 0.73 |
| by stairs | 0.01 | 0.03 | 0.03 | 0.01 |
| by Elbereth | 0.00 | 0.01 | 0.03 | 0.20 |
| by prayer | 0.00 | 0.01 | 0.02 | 0.01 |
| by potion | 0.01 | 0.02 | 0.01 | 0.01 |
| by scroll | 0.01 | 0.01 | 0.00 | 0.00 |
| by wand | 0.08 | 0.06 | 0.03 | 0.03 |
| **At 1/3 HP or below with the monster adjacent: share of decisions** | | | | |
| decisions | 2,630 | 5,908 | 4,845 | 153 |
| melee | 0.40 | 0.49 | 0.45 | 0.12 |
| thrown or fired | 0.00 | 0.00 | 0.01 | 0.00 |
| step away | 0.10 | 0.07 | 0.14 | 0.23 |
| move, still adjacent | 0.22 | 0.11 | 0.04 | 0.14 |
| stairs | 0.01 | 0.01 | 0.02 | 0.01 |
| Elbereth | 0.00 | 0.01 | 0.02 | 0.20 |
| pray | 0.01 | 0.01 | 0.04 | 0.03 |
| potion, scroll, wand, spell, tool | 0.17 | 0.14 | 0.12 | 0.07 |
| other (wait, search, eat, unread) | 0.08 | 0.14 | 0.16 | 0.22 |
| **Same, above 2/3 HP (for contrast)** | | | | |
| melee | 0.56 | 0.63 | 0.73 | 0.70 |
| step away | 0.09 | 0.07 | 0.05 | 0.12 |
| Elbereth | 0.00 | 0.00 | 0.00 | 0.02 |
| **Episodes that reach 1/3 HP with the monster adjacent** | | | | |
| episodes | 696 | 1,772 | 1,862 | 58 |
| first action melee (fights on) | 0.41 | 0.53 | 0.48 | 0.10 |
| first action step away | 0.10 | 0.07 | 0.12 | 0.19 |
| first action Elbereth | 0.01 | 0.01 | 0.03 | 0.26 |
| first action pray | 0.01 | 0.02 | 0.04 | 0.02 |
| first action item | 0.22 | 0.15 | 0.15 | 0.15 |
| first action stairs | 0.01 | 0.02 | 0.05 | 0.02 |
| outcome: monster killed | 0.66 | 0.60 | 0.69 | 0.19 |
| outcome: separated (gap or level change) | 0.28 | 0.23 | 0.24 | 0.55 |
| outcome: hero died | 0.04 | 0.16 | 0.07 | 0.26 |
| **Melee** | | | | |
| hero hits per hero kill | 2.13 | 1.95 | 1.63 | 1.56 |
| misses per hero kill | 0.08 | 0.18 | 0.44 | 0.31 |
| hit rate | 0.96 | 0.92 | 0.79 | 0.84 |
| hits per melee kill, median | 2.00 | 1 | 1.00 | 1 |
| **Ranged and magic** | | | | |
| kills by melee | 0.89 | 0.89 | 0.86 | 0.84 |
| kills by thrown or fired | 0.02 | 0.03 | 0.04 | 0.15 |
| kills by wand | 0.03 | 0.02 | 0.01 | 0.01 |
| kills by spell | 0.06 | 0.06 | 0.09 | 0.00 |
| ranged actions per 100 episodes | 44.0 | 33.6 | 34.1 | 39.8 |
| zap per 100 episodes | 10.1 | 10.6 | 2.20 | 1.70 |
| cast per 100 episodes | 28.0 | 15.9 | 16.2 | 0.00 |
| read per 100 episodes | 2.40 | 1.60 | 0.30 | 0.40 |
| quaff per 100 episodes | 1.30 | 1.30 | 0.60 | 0.50 |
| elbereth per 100 episodes | 0.10 | 0.70 | 1.00 | 6.70 |
| pray per 100 episodes | 0.00 | 0.30 | 0.50 | 0.60 |
| apply per 100 episodes | 22.6 | 24.6 | 2.60 | 0.30 |
| wield per 100 episodes | 2.70 | 48.2 | 5.90 | 0.50 |
| xswap per 100 episodes | 1.10 | 44.6 | 0.60 | 0.00 |
| **Moving away** | | | | |
| adjacent episodes with a step away | 0.17 | 0.13 | 0.11 | 0.18 |
| step aways per 100 adjacent decisions | 9.30 | 6.90 | 6.10 | 12.4 |
| step aways into a corridor | 0.08 | 0.12 | 0.24 | 0.28 |
| step aways into a doorway | 0.01 | 0.01 | 0.01 | 0.00 |
| **Stairs** | | | | |
| episodes ended by stairs | 0.01 | 0.01 | 0.01 | 0.00 |
| of those, back within 100 turns | 0.28 | 0.40 | 0.29 | 0.56 |
| **Pet and risk** | | | | |
| visible kills made by others (pet), lower bound | 0.04 | 0.02 | 0.04 | 0.02 |
| pet strikes per hero melee attack | 0.04 | 0.04 | 0.09 | 0.05 |
| episodes below 1/2 HP | 0.04 | 0.08 | 0.09 | 0.02 |
| episodes below 1/3 HP | 0.01 | 0.03 | 0.04 | 0.01 |
| hero deaths per 1,000 episodes | 0.70 | 7.80 | 4.80 | 4.70 |
| monster attacks on the hero per episode | 2.08 | 1.93 | 1.45 | 1.20 |
| HP fraction at prayer, median | 1.00 | 1.00 | 0.97 | 1.00 |
| HP fraction at prayer in combat, median | 0.17 | 0.13 | 0.12 | 0.88 |

### Dlvl 1-4

| | Ascenders | Near-ascenders | Ordinary | ybc |
|---|---|---|---|---|
| **Size** | | | | |
| episodes | 12,004 | 11,238 | 27,043 | 3,250 |
| recordings (games) | 256 | 226 | 479 | 32 |
| accounts | 78 | 102 | 172 | 32 |
| observed turns | 363,468 | 514,140 | 1,543,941 | 204,119 |
| episodes per 1,000 turns | 33.0 | 21.9 | 17.5 | 15.9 |
| combat actions per 1,000 turns | 76.3 | 44.8 | 37.2 | 25.5 |
| **Disengaging (first step away, stairs, escape item, Elbereth or prayer with the monster adjacent)** | | | | |
| HP fraction at disengage, median | 0.93 | 0.90 | 0.85 | 0.99 |
| HP fraction at disengage, lower quartile | 0.75 | 0.74 | 0.61 | 0.88 |
| share of disengages at or below 1/3 HP | 0.01 | 0.07 | 0.10 | 0.01 |
| share of adjacent episodes never disengaged | 0.64 | 0.78 | 0.81 | 0.78 |
| disengage by stepping away | 0.73 | 0.58 | 0.49 | 0.71 |
| by stairs | 0.00 | 0.02 | 0.02 | 0.01 |
| by Elbereth | 0.00 | 0.01 | 0.02 | 0.24 |
| by prayer | 0.00 | 0.01 | 0.02 | 0.02 |
| by potion | 0.01 | 0.01 | 0.01 | 0.00 |
| by scroll | 0.01 | 0.01 | 0.00 | 0.00 |
| by wand | 0.05 | 0.05 | 0.02 | 0.02 |
| **At 1/3 HP or below with the monster adjacent: share of decisions** | | | | |
| decisions | 252 | 1,337 | 2,017 | 27 |
| melee | 0.29 | 0.57 | 0.49 | 0.15 |
| thrown or fired | 0.01 | 0.00 | 0.02 | 0.00 |
| step away | 0.19 | 0.06 | 0.14 | 0.18 |
| move, still adjacent | 0.19 | 0.08 | 0.03 | 0.15 |
| stairs | 0.02 | 0.00 | 0.02 | 0.04 |
| Elbereth | 0.01 | 0.01 | 0.03 | 0.26 |
| pray | 0.02 | 0.02 | 0.04 | 0.00 |
| potion, scroll, wand, spell, tool | 0.14 | 0.11 | 0.11 | 0.22 |
| other (wait, search, eat, unread) | 0.14 | 0.15 | 0.14 | 0.00 |
| **Same, above 2/3 HP (for contrast)** | | | | |
| melee | 0.42 | 0.62 | 0.74 | 0.70 |
| step away | 0.18 | 0.10 | 0.05 | 0.13 |
| Elbereth | 0.00 | 0.00 | 0.00 | 0.04 |
| **Episodes that reach 1/3 HP with the monster adjacent** | | | | |
| episodes | 118 | 364 | 809 | 12 |
| first action melee (fights on) | 0.32 | 0.61 | 0.51 | 0.00 |
| first action step away | 0.21 | 0.07 | 0.12 | 0.00 |
| first action Elbereth | 0.02 | 0.01 | 0.02 | 0.25 |
| first action pray | 0.02 | 0.02 | 0.05 | 0.00 |
| first action item | 0.17 | 0.12 | 0.14 | 0.50 |
| first action stairs | 0.02 | 0.01 | 0.04 | 0.08 |
| outcome: monster killed | 0.63 | 0.69 | 0.75 | 0.17 |
| outcome: separated (gap or level change) | 0.36 | 0.14 | 0.20 | 0.50 |
| outcome: hero died | 0.00 | 0.16 | 0.05 | 0.33 |
| **Melee** | | | | |
| hero hits per hero kill | 2.21 | 1.60 | 1.45 | 1.22 |
| misses per hero kill | 0.21 | 0.37 | 0.50 | 0.34 |
| hit rate | 0.91 | 0.81 | 0.74 | 0.78 |
| hits per melee kill, median | 1.00 | 1 | 1.00 | 1 |
| **Ranged and magic** | | | | |
| kills by melee | 0.90 | 0.87 | 0.87 | 0.83 |
| kills by thrown or fired | 0.03 | 0.03 | 0.04 | 0.17 |
| kills by wand | 0.03 | 0.02 | 0.00 | 0.00 |
| kills by spell | 0.05 | 0.07 | 0.09 | 0.00 |
| ranged actions per 100 episodes | 26.7 | 27.3 | 30.3 | 39.6 |
| zap per 100 episodes | 7.70 | 5.60 | 1.30 | 0.70 |
| cast per 100 episodes | 10.4 | 12.1 | 14.7 | 0.00 |
| read per 100 episodes | 2.10 | 1.00 | 0.30 | 0.20 |
| quaff per 100 episodes | 1.90 | 0.80 | 0.40 | 0.40 |
| elbereth per 100 episodes | 0.20 | 0.70 | 0.70 | 5.90 |
| pray per 100 episodes | 0.10 | 0.40 | 0.40 | 0.60 |
| apply per 100 episodes | 22.1 | 7.10 | 1.50 | 0.30 |
| wield per 100 episodes | 2.00 | 6.40 | 5.50 | 0.20 |
| xswap per 100 episodes | 1.00 | 0.80 | 0.50 | 0.00 |
| **Moving away** | | | | |
| adjacent episodes with a step away | 0.28 | 0.14 | 0.10 | 0.16 |
| step aways per 100 adjacent decisions | 18.0 | 9.50 | 5.90 | 13.1 |
| step aways into a corridor | 0.15 | 0.18 | 0.30 | 0.32 |
| step aways into a doorway | 0.00 | 0.00 | 0.01 | 0.00 |
| **Stairs** | | | | |
| episodes ended by stairs | 0.00 | 0.00 | 0.00 | 0.00 |
| of those, back within 100 turns | 0.60 | 0.32 | 0.27 | 0.62 |
| **Pet and risk** | | | | |
| visible kills made by others (pet), lower bound | 0.05 | 0.04 | 0.04 | 0.02 |
| pet strikes per hero melee attack | 0.08 | 0.08 | 0.09 | 0.07 |
| episodes below 1/2 HP | 0.04 | 0.07 | 0.08 | 0.01 |
| episodes below 1/3 HP | 0.01 | 0.04 | 0.03 | 0.00 |
| hero deaths per 1,000 episodes | 0.10 | 6.80 | 2.50 | 1.80 |
| monster attacks on the hero per episode | 2.02 | 1.41 | 1.23 | 0.86 |
| HP fraction at prayer, median | - | - | - | - |
| HP fraction at prayer in combat, median | - | - | - | - |

### Dlvl 5-9

| | Ascenders | Near-ascenders | Ordinary | ybc |
|---|---|---|---|---|
| **Size** | | | | |
| episodes | 9,642 | 15,442 | 20,683 | 3,360 |
| recordings (games) | 232 | 206 | 375 | 30 |
| accounts | 64 | 96 | 153 | 30 |
| observed turns | 391,466 | 632,199 | 911,199 | 175,246 |
| episodes per 1,000 turns | 24.6 | 24.4 | 22.7 | 19.2 |
| combat actions per 1,000 turns | 50.7 | 51.7 | 55.1 | 40.5 |
| **Disengaging (first step away, stairs, escape item, Elbereth or prayer with the monster adjacent)** | | | | |
| HP fraction at disengage, median | 0.96 | 0.94 | 0.82 | 0.96 |
| HP fraction at disengage, lower quartile | 0.79 | 0.71 | 0.54 | 0.73 |
| share of disengages at or below 1/3 HP | 0.06 | 0.06 | 0.11 | 0.04 |
| share of adjacent episodes never disengaged | 0.82 | 0.83 | 0.77 | 0.74 |
| disengage by stepping away | 0.61 | 0.68 | 0.47 | 0.74 |
| by stairs | 0.02 | 0.02 | 0.02 | 0.01 |
| by Elbereth | 0.02 | 0.02 | 0.03 | 0.18 |
| by prayer | 0.01 | 0.01 | 0.02 | 0.00 |
| by potion | 0.01 | 0.02 | 0.01 | 0.02 |
| by scroll | 0.01 | 0.00 | 0.01 | 0.00 |
| by wand | 0.04 | 0.03 | 0.04 | 0.03 |
| **At 1/3 HP or below with the monster adjacent: share of decisions** | | | | |
| decisions | 359 | 716 | 2,327 | 115 |
| melee | 0.41 | 0.47 | 0.43 | 0.10 |
| thrown or fired | 0.01 | 0.00 | 0.01 | 0.00 |
| step away | 0.18 | 0.19 | 0.15 | 0.23 |
| move, still adjacent | 0.07 | 0.06 | 0.04 | 0.15 |
| stairs | 0.02 | 0.01 | 0.02 | 0.00 |
| Elbereth | 0.02 | 0.01 | 0.03 | 0.19 |
| pray | 0.04 | 0.03 | 0.04 | 0.04 |
| potion, scroll, wand, spell, tool | 0.10 | 0.07 | 0.12 | 0.01 |
| other (wait, search, eat, unread) | 0.15 | 0.14 | 0.17 | 0.30 |
| **Same, above 2/3 HP (for contrast)** | | | | |
| melee | 0.58 | 0.69 | 0.73 | 0.72 |
| step away | 0.06 | 0.06 | 0.05 | 0.12 |
| Elbereth | 0.00 | 0.00 | 0.00 | 0.01 |
| **Episodes that reach 1/3 HP with the monster adjacent** | | | | |
| episodes | 132 | 275 | 865 | 41 |
| first action melee (fights on) | 0.41 | 0.52 | 0.46 | 0.15 |
| first action step away | 0.20 | 0.17 | 0.12 | 0.24 |
| first action Elbereth | 0.02 | 0.03 | 0.03 | 0.27 |
| first action pray | 0.02 | 0.03 | 0.03 | 0.02 |
| first action item | 0.14 | 0.10 | 0.17 | 0.00 |
| first action stairs | 0.04 | 0.01 | 0.03 | 0.00 |
| outcome: monster killed | 0.66 | 0.68 | 0.67 | 0.20 |
| outcome: separated (gap or level change) | 0.34 | 0.32 | 0.25 | 0.61 |
| outcome: hero died | 0.00 | 0.01 | 0.08 | 0.20 |
| **Melee** | | | | |
| hero hits per hero kill | 1.73 | 1.77 | 1.81 | 1.86 |
| misses per hero kill | 0.24 | 0.28 | 0.41 | 0.29 |
| hit rate | 0.88 | 0.86 | 0.82 | 0.87 |
| hits per melee kill, median | 1 | 1.00 | 1 | 2.00 |
| **Ranged and magic** | | | | |
| kills by melee | 0.89 | 0.91 | 0.83 | 0.85 |
| kills by thrown or fired | 0.04 | 0.04 | 0.06 | 0.14 |
| kills by wand | 0.01 | 0.01 | 0.01 | 0.01 |
| kills by spell | 0.06 | 0.04 | 0.10 | 0.00 |
| ranged actions per 100 episodes | 27.5 | 23.4 | 41.7 | 42.5 |
| zap per 100 episodes | 3.10 | 3.50 | 3.30 | 2.40 |
| cast per 100 episodes | 12.3 | 8.90 | 19.8 | 0.00 |
| read per 100 episodes | 0.80 | 0.40 | 0.30 | 0.40 |
| quaff per 100 episodes | 0.40 | 0.80 | 0.70 | 0.50 |
| elbereth per 100 episodes | 0.30 | 1.00 | 1.30 | 7.40 |
| pray per 100 episodes | 0.20 | 0.20 | 0.70 | 0.70 |
| apply per 100 episodes | 8.50 | 3.90 | 3.70 | 0.20 |
| wield per 100 episodes | 1.80 | 8.00 | 5.30 | 0.70 |
| xswap per 100 episodes | 1.50 | 1.00 | 0.80 | 0.00 |
| **Moving away** | | | | |
| adjacent episodes with a step away | 0.12 | 0.12 | 0.12 | 0.19 |
| step aways per 100 adjacent decisions | 6.70 | 6.60 | 6.30 | 11.8 |
| step aways into a corridor | 0.16 | 0.14 | 0.18 | 0.26 |
| step aways into a doorway | 0.01 | 0.01 | 0.01 | 0.00 |
| **Stairs** | | | | |
| episodes ended by stairs | 0.00 | 0.00 | 0.01 | 0.00 |
| of those, back within 100 turns | 0.28 | 0.27 | 0.27 | 0.44 |
| **Pet and risk** | | | | |
| visible kills made by others (pet), lower bound | 0.04 | 0.03 | 0.04 | 0.01 |
| pet strikes per hero melee attack | 0.09 | 0.06 | 0.10 | 0.04 |
| episodes below 1/2 HP | 0.04 | 0.06 | 0.11 | 0.04 |
| episodes below 1/3 HP | 0.01 | 0.02 | 0.05 | 0.02 |
| hero deaths per 1,000 episodes | 0.00 | 0.30 | 5.90 | 6.80 |
| monster attacks on the hero per episode | 1.65 | 1.45 | 1.68 | 1.48 |
| HP fraction at prayer, median | - | - | - | - |
| HP fraction at prayer in combat, median | - | - | - | - |

### Dlvl 10-14

| | Ascenders | Near-ascenders | Ordinary | ybc |
|---|---|---|---|---|
| **Size** | | | | |
| episodes | 3,932 | 5,928 | 3,749 | 382 |
| recordings (games) | 169 | 139 | 99 | 7 |
| accounts | 50 | 66 | 58 | 7 |
| observed turns | 117,206 | 182,870 | 120,757 | 18,389 |
| episodes per 1,000 turns | 33.5 | 32.4 | 31.0 | 20.8 |
| combat actions per 1,000 turns | 67.9 | 67.8 | 66.0 | 38.2 |
| **Disengaging (first step away, stairs, escape item, Elbereth or prayer with the monster adjacent)** | | | | |
| HP fraction at disengage, median | 0.98 | 0.93 | 0.75 | 0.94 |
| HP fraction at disengage, lower quartile | 0.83 | 0.74 | 0.46 | 0.78 |
| share of disengages at or below 1/3 HP | 0.03 | 0.05 | 0.15 | 0.02 |
| share of adjacent episodes never disengaged | 0.82 | 0.86 | 0.81 | 0.68 |
| disengage by stepping away | 0.49 | 0.67 | 0.49 | 0.72 |
| by stairs | 0.04 | 0.06 | 0.15 | 0.00 |
| by Elbereth | 0.01 | 0.01 | 0.05 | 0.17 |
| by prayer | 0.00 | 0.01 | 0.02 | 0.00 |
| by potion | 0.00 | 0.01 | 0.01 | 0.04 |
| by scroll | 0.01 | 0.01 | 0.01 | 0.02 |
| by wand | 0.13 | 0.04 | 0.07 | 0.04 |
| **At 1/3 HP or below with the monster adjacent: share of decisions** | | | | |
| decisions | 99 | 345 | 471 | 11 |
| melee | 0.37 | 0.50 | 0.43 | 0.27 |
| thrown or fired | 0.00 | 0.00 | 0.00 | 0.00 |
| step away | 0.23 | 0.06 | 0.17 | 0.36 |
| move, still adjacent | 0.04 | 0.09 | 0.04 | 0.00 |
| stairs | 0.05 | 0.00 | 0.09 | 0.00 |
| Elbereth | 0.00 | 0.01 | 0.01 | 0.09 |
| pray | 0.01 | 0.02 | 0.03 | 0.00 |
| potion, scroll, wand, spell, tool | 0.09 | 0.03 | 0.08 | 0.27 |
| other (wait, search, eat, unread) | 0.20 | 0.29 | 0.15 | 0.00 |
| **Same, above 2/3 HP (for contrast)** | | | | |
| melee | 0.69 | 0.69 | 0.71 | 0.62 |
| step away | 0.05 | 0.05 | 0.05 | 0.14 |
| Elbereth | 0.00 | 0.00 | 0.00 | 0.01 |
| **Episodes that reach 1/3 HP with the monster adjacent** | | | | |
| episodes | 39 | 109 | 181 | 5 |
| first action melee (fights on) | 0.46 | 0.60 | 0.44 | 0.00 |
| first action step away | 0.18 | 0.06 | 0.09 | 0.20 |
| first action Elbereth | 0.00 | 0.01 | 0.01 | 0.20 |
| first action pray | 0.00 | 0.02 | 0.02 | 0.00 |
| first action item | 0.08 | 0.05 | 0.09 | 0.60 |
| first action stairs | 0.03 | 0.01 | 0.20 | 0.00 |
| outcome: monster killed | 0.69 | 0.72 | 0.51 | 0.20 |
| outcome: separated (gap or level change) | 0.31 | 0.19 | 0.35 | 0.20 |
| outcome: hero died | 0.00 | 0.08 | 0.12 | 0.60 |
| **Melee** | | | | |
| hero hits per hero kill | 1.83 | 1.94 | 2.05 | 1.82 |
| misses per hero kill | 0.07 | 0.15 | 0.20 | 0.18 |
| hit rate | 0.96 | 0.93 | 0.91 | 0.91 |
| hits per melee kill, median | 1.00 | 1 | 1 | 1.00 |
| **Ranged and magic** | | | | |
| kills by melee | 0.87 | 0.94 | 0.93 | 0.91 |
| kills by thrown or fired | 0.03 | 0.02 | 0.03 | 0.07 |
| kills by wand | 0.07 | 0.01 | 0.01 | 0.02 |
| kills by spell | 0.04 | 0.03 | 0.02 | 0.00 |
| ranged actions per 100 episodes | 27.8 | 16.8 | 20.9 | 19.9 |
| zap per 100 episodes | 12.7 | 3.40 | 3.30 | 3.10 |
| cast per 100 episodes | 7.90 | 7.40 | 7.30 | 0.00 |
| read per 100 episodes | 0.80 | 1.00 | 0.60 | 1.30 |
| quaff per 100 episodes | 0.70 | 0.50 | 1.40 | 1.30 |
| elbereth per 100 episodes | 0.60 | 0.30 | 1.20 | 7.30 |
| pray per 100 episodes | 0.10 | 0.20 | 0.60 | 0.00 |
| apply per 100 episodes | 9.60 | 6.30 | 4.30 | 1.00 |
| wield per 100 episodes | 2.30 | 5.20 | 12.6 | 1.00 |
| xswap per 100 episodes | 1.40 | 0.80 | 0.50 | 0.00 |
| **Moving away** | | | | |
| adjacent episodes with a step away | 0.09 | 0.09 | 0.10 | 0.23 |
| step aways per 100 adjacent decisions | 5.90 | 5.10 | 6.40 | 14.0 |
| step aways into a corridor | 0.13 | 0.21 | 0.20 | 0.22 |
| step aways into a doorway | 0.01 | 0.00 | 0.01 | 0.00 |
| **Stairs** | | | | |
| episodes ended by stairs | 0.01 | 0.01 | 0.02 | 0.00 |
| of those, back within 100 turns | 0.32 | 0.41 | 0.37 | 1.00 |
| **Pet and risk** | | | | |
| visible kills made by others (pet), lower bound | 0.02 | 0.01 | 0.02 | 0.01 |
| pet strikes per hero melee attack | 0.04 | 0.03 | 0.06 | 0.00 |
| episodes below 1/2 HP | 0.04 | 0.06 | 0.15 | 0.03 |
| episodes below 1/3 HP | 0.01 | 0.02 | 0.07 | 0.02 |
| hero deaths per 1,000 episodes | 0.00 | 2.40 | 13.9 | 10.5 |
| monster attacks on the hero per episode | 1.46 | 1.84 | 1.74 | 1.53 |
| HP fraction at prayer, median | - | - | - | - |
| HP fraction at prayer in combat, median | - | - | - | - |

### Dlvl 15-24

| | Ascenders | Near-ascenders | Ordinary | ybc |
|---|---|---|---|---|
| **Size** | | | | |
| episodes | 3,866 | 6,857 | 87 | 9 |
| recordings (games) | 144 | 133 | 6 | 1 |
| accounts | 43 | 82 | 6 | 1 |
| observed turns | 109,151 | 226,334 | 2,613 | 723 |
| episodes per 1,000 turns | 35.4 | 30.3 | 33.3 | 12.4 |
| combat actions per 1,000 turns | 83.1 | 67.3 | 69.3 | 38.7 |
| **Disengaging (first step away, stairs, escape item, Elbereth or prayer with the monster adjacent)** | | | | |
| HP fraction at disengage, median | 1.00 | 0.93 | 0.86 | 1.00 |
| HP fraction at disengage, lower quartile | 0.95 | 0.68 | 0.54 | - |
| share of disengages at or below 1/3 HP | 0.00 | 0.08 | 0.11 | 0.00 |
| share of adjacent episodes never disengaged | 0.79 | 0.82 | 0.86 | 0.75 |
| disengage by stepping away | 0.62 | 0.57 | 0.78 | 1.00 |
| by stairs | 0.01 | 0.03 | 0.00 | 0.00 |
| by Elbereth | 0.00 | 0.02 | 0.00 | 0.00 |
| by prayer | 0.00 | 0.02 | 0.00 | 0.00 |
| by potion | 0.00 | 0.01 | 0.00 | 0.00 |
| by scroll | 0.00 | 0.01 | 0.00 | 0.00 |
| by wand | 0.08 | 0.06 | 0.00 | 0.00 |
| **At 1/3 HP or below with the monster adjacent: share of decisions** | | | | |
| decisions | 3 | 597 | 20 | 0 |
| melee | 0.33 | 0.55 | 0.35 | - |
| thrown or fired | 0.00 | 0.00 | 0.00 | - |
| step away | 0.00 | 0.09 | 0.00 | - |
| move, still adjacent | 0.00 | 0.09 | 0.05 | - |
| stairs | 0.00 | 0.01 | 0.00 | - |
| Elbereth | 0.00 | 0.00 | 0.00 | - |
| pray | 0.00 | 0.02 | 0.00 | - |
| potion, scroll, wand, spell, tool | 0.33 | 0.07 | 0.55 | - |
| other (wait, search, eat, unread) | 0.33 | 0.15 | 0.05 | - |
| **Same, above 2/3 HP (for contrast)** | | | | |
| melee | 0.56 | 0.67 | 0.68 | 0.84 |
| step away | 0.10 | 0.05 | 0.09 | 0.16 |
| Elbereth | 0.00 | 0.00 | 0.00 | 0.00 |
| **Episodes that reach 1/3 HP with the monster adjacent** | | | | |
| episodes | 2 | 262 | 4 | 0 |
| first action melee (fights on) | 0.50 | 0.61 | 0.75 | - |
| first action step away | 0.00 | 0.07 | 0.00 | - |
| first action Elbereth | 0.00 | 0.00 | 0.00 | - |
| first action pray | 0.00 | 0.03 | 0.00 | - |
| first action item | 0.00 | 0.07 | 0.00 | - |
| first action stairs | 0.00 | 0.01 | 0.00 | - |
| outcome: monster killed | 1.00 | 0.75 | 0.25 | - |
| outcome: separated (gap or level change) | 0.00 | 0.17 | 0.00 | - |
| outcome: hero died | 0.00 | 0.08 | 0.75 | - |
| **Melee** | | | | |
| hero hits per hero kill | 2.18 | 2.07 | 1.75 | 2.89 |
| misses per hero kill | 0.01 | 0.07 | 0.26 | 0.22 |
| hit rate | 1.00 | 0.97 | 0.87 | 0.93 |
| hits per melee kill, median | 2 | 1 | 1 | 2 |
| **Ranged and magic** | | | | |
| kills by melee | 0.90 | 0.92 | 0.96 | 1.00 |
| kills by thrown or fired | 0.03 | 0.02 | 0.03 | 0.00 |
| kills by wand | 0.03 | 0.02 | 0.00 | 0.00 |
| kills by spell | 0.05 | 0.05 | 0.01 | 0.00 |
| ranged actions per 100 episodes | 36.3 | 23.2 | 28.7 | 0.00 |
| zap per 100 episodes | 15.5 | 6.60 | 1.10 | 0.00 |
| cast per 100 episodes | 11.4 | 12.8 | 16.1 | 0.00 |
| read per 100 episodes | 17.9 | 0.60 | 0.00 | 0.00 |
| quaff per 100 episodes | 2.50 | 0.40 | 0.00 | 0.00 |
| elbereth per 100 episodes | 0.00 | 1.20 | 0.00 | 0.00 |
| pray per 100 episodes | 0.00 | 0.30 | 1.10 | 0.00 |
| apply per 100 episodes | 44.3 | 8.30 | 0.00 | 0.00 |
| wield per 100 episodes | 2.70 | 4.60 | 4.60 | 0.00 |
| xswap per 100 episodes | 1.00 | 0.70 | 0.00 | 0.00 |
| **Moving away** | | | | |
| adjacent episodes with a step away | 0.14 | 0.11 | 0.12 | 0.25 |
| step aways per 100 adjacent decisions | 10.2 | 5.30 | 5.90 | 15.8 |
| step aways into a corridor | 0.23 | 0.27 | 0.25 | 1.00 |
| step aways into a doorway | 0.01 | 0.01 | 0.00 | 0.00 |
| **Stairs** | | | | |
| episodes ended by stairs | 0.01 | 0.01 | 0.00 | 0.00 |
| of those, back within 100 turns | 0.12 | 0.22 | - | - |
| **Pet and risk** | | | | |
| visible kills made by others (pet), lower bound | 0.01 | 0.01 | 0.00 | 0.00 |
| pet strikes per hero melee attack | 0.01 | 0.02 | 0.07 | 0.00 |
| episodes below 1/2 HP | 0.01 | 0.09 | 0.26 | 0.00 |
| episodes below 1/3 HP | 0.00 | 0.04 | 0.07 | 0.00 |
| hero deaths per 1,000 episodes | 0.00 | 5.70 | 46.0 | 0.00 |
| monster attacks on the hero per episode | 1.77 | 1.85 | 2.91 | 3.67 |
| HP fraction at prayer, median | - | - | - | - |
| HP fraction at prayer in combat, median | - | - | - | - |

### Dlvl 25+

| | Ascenders | Near-ascenders |
|---|---|---|
| **Size** | | |
| episodes | 28,444 | 14,399 |
| recordings (games) | 185 | 138 |
| accounts | 43 | 83 |
| observed turns | 348,290 | 197,156 |
| episodes per 1,000 turns | 81.7 | 73.0 |
| combat actions per 1,000 turns | 224.0 | 191.4 |
| **Disengaging (first step away, stairs, escape item, Elbereth or prayer with the monster adjacent)** | | |
| HP fraction at disengage, median | 0.98 | 0.91 |
| HP fraction at disengage, lower quartile | 0.85 | 0.66 |
| share of disengages at or below 1/3 HP | 0.01 | 0.08 |
| share of adjacent episodes never disengaged | 0.75 | 0.72 |
| disengage by stepping away | 0.50 | 0.50 |
| by stairs | 0.02 | 0.05 |
| by Elbereth | 0.00 | 0.00 |
| by prayer | 0.00 | 0.00 |
| by potion | 0.00 | 0.02 |
| by scroll | 0.00 | 0.01 |
| by wand | 0.06 | 0.07 |
| **At 1/3 HP or below with the monster adjacent: share of decisions** | | |
| decisions | 570 | 2,531 |
| melee | 0.47 | 0.44 |
| thrown or fired | 0.00 | 0.00 |
| step away | 0.08 | 0.04 |
| move, still adjacent | 0.25 | 0.16 |
| stairs | 0.00 | 0.02 |
| Elbereth | 0.00 | 0.01 |
| pray | 0.00 | 0.01 |
| potion, scroll, wand, spell, tool | 0.14 | 0.21 |
| other (wait, search, eat, unread) | 0.06 | 0.13 |
| **Same, above 2/3 HP (for contrast)** | | |
| melee | 0.62 | 0.56 |
| step away | 0.07 | 0.08 |
| Elbereth | 0.00 | 0.00 |
| **Episodes that reach 1/3 HP with the monster adjacent** | | |
| episodes | 120 | 608 |
| first action melee (fights on) | 0.55 | 0.45 |
| first action step away | 0.07 | 0.03 |
| first action Elbereth | 0.00 | 0.00 |
| first action pray | 0.00 | 0.01 |
| first action item | 0.17 | 0.22 |
| first action stairs | 0.00 | 0.04 |
| outcome: monster killed | 0.69 | 0.40 |
| outcome: separated (gap or level change) | 0.31 | 0.30 |
| outcome: hero died | 0.00 | 0.28 |
| **Melee** | | |
| hero hits per hero kill | 2.37 | 2.36 |
| misses per hero kill | 0.00 | 0.01 |
| hit rate | 1.00 | 1.00 |
| hits per melee kill, median | 2 | 2.00 |
| **Ranged and magic** | | |
| kills by melee | 0.91 | 0.87 |
| kills by thrown or fired | 0.01 | 0.03 |
| kills by wand | 0.02 | 0.01 |
| kills by spell | 0.06 | 0.09 |
| ranged actions per 100 episodes | 58.0 | 59.5 |
| zap per 100 episodes | 6.50 | 26.0 |
| cast per 100 episodes | 48.7 | 29.3 |
| read per 100 episodes | 1.30 | 4.30 |
| quaff per 100 episodes | 0.60 | 2.10 |
| elbereth per 100 episodes | 0.00 | 0.40 |
| pray per 100 episodes | 0.00 | 0.30 |
| apply per 100 episodes | 22.3 | 78.0 |
| wield per 100 episodes | 3.70 | 174.0 |
| xswap per 100 episodes | 1.20 | 175.5 |
| **Moving away** | | |
| adjacent episodes with a step away | 0.14 | 0.15 |
| step aways per 100 adjacent decisions | 6.80 | 7.00 |
| step aways into a corridor | 0.01 | 0.01 |
| step aways into a doorway | 0.01 | 0.01 |
| **Stairs** | | |
| episodes ended by stairs | 0.01 | 0.02 |
| of those, back within 100 turns | 0.26 | 0.48 |
| **Pet and risk** | | |
| visible kills made by others (pet), lower bound | 0.03 | 0.01 |
| pet strikes per hero melee attack | 0.01 | 0.01 |
| episodes below 1/2 HP | 0.02 | 0.10 |
| episodes below 1/3 HP | 0.00 | 0.05 |
| hero deaths per 1,000 episodes | 0.00 | 18.4 |
| monster attacks on the hero per episode | 2.26 | 2.87 |
| HP fraction at prayer, median | - | - |
| HP fraction at prayer in combat, median | - | - |

