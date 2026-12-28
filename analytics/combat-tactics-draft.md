## Fighting at low HP {#fighting-at-low-hp}

<!-- audit
2026-12-28 draft (agent:cleaver, teleport #4179), not yet placed in the book; candidate home: a section of 51-what-kills or 13-prayer-and-elbereth.
Sources: tools/combat_scan.py (native-size replay of 1,363 tty recording pieces: 848 strong from rawN, 515 ordinary from ord_pieces.json; ~/nao/events/combat/scan2), tools/combat_lib.py (episodes and decisions), tools/combat_analyze.py -> data/combat-analysis.json, tools/combat_lowhp.py -> data/combat-lowhp.json (account-resampled 95% intervals, 1,000 resamples), tables in data/combat-summary.md.
Definitions: an episode is one hostile species fighting the hero (attack messages either way, 15-turn gap ends it); a decision is a screen waiting for a key with that monster's letter next to the hero; HP fraction is status HP over max before the key; "disengage" is the first step away, stairs, Elbereth, prayer or item use in an episode.
Numbers used, Dlvl 5-14 pooled (ascenders / near-ascenders / ordinary):
- decisions at or below 1/3 HP: 458 / 1,061 / 2,798. Melee share 0.41 [0.35, 0.47] / 0.48 [0.39, 0.58] / 0.43 [0.38, 0.47]; step away 0.19 / 0.15 / 0.15; items (potion, scroll, wand, spell, apply) 0.10 / 0.06 / 0.12; prayer 0.03 / 0.03 / 0.04; Elbereth 0.013 / 0.011 / 0.023; stairs 0.03 / 0.01 / 0.03.
- episodes reaching 1/3 HP with the monster adjacent: 171 / 384 / 1,046; first action melee 0.42 / 0.54 / 0.45; monster killed 0.67 / 0.69 / 0.64; hero died 0.00 / 0.03 / 0.08.
- disengage HP median 0.97 / 0.94 / 0.81; share of disengages at or below 1/3: 0.05 / 0.06 / 0.12. Adjacent episodes never disengaged (all stages): 0.71 / 0.79 / 0.80.
- Dlvl 5-9 per 100 episodes: Elbereth 0.3 / 1.0 / 1.3; cast 12.3 / 8.9 / 19.8; zap 3.1 / 3.5 / 3.3; apply 8.5 / 3.9 / 3.7. Episodes ended by stairs 0.4% / 0.4% / 0.6%. Hit rate 0.88 / 0.86 / 0.82; hero hits per hero kill 1.73 / 1.77 / 1.81.
- Valkyries only (all stages): first action melee at 1/3 HP 0.55 / 0.51 / 0.48.
Caveats: a player who reaches 1/3 HP in a fight is more often one who expects to win it, so "monster killed" mixes choice with selection; the action shares are the cleaner number. Decisions with a fast hero share a turn number, so a few actions are read from the neighbouring key. On ybc, where the keys are known, the "melee" label is right 90% of the time and "other" is half waiting, half melee whose message was not tied to the key (teleport ybc/TACTICS_BENCHMARK.md).
Mechanics checked (nethack-c/upstream):
- include/monsters.h speeds: giant ant 18, fire ant 18, killer bee 18, leocrotta 18, Woodland-elf 12, Green-elf 12, water demon 12, hill orc 9, Uruk-hai 7; the hero moves at 12.
- src/monmove.c onscary: Elbereth does not scare S_HUMAN monsters (elves are @ in 5.0), minotaurs, shopkeepers, guards, uniques, the Riders; not at all in Gehennom (see 51-what-kills audit for the full list). Attacking while standing on it erases it (13-prayer-and-elbereth).
- Running from a faster monster: each step you take gives a speed-18 monster about one and a half turns of attacks, and a monster at speed 12 matches you step for step.
-->

At a third of your hit points, with a monster next to you, strong players usually keep fighting. Close to half of their moves at that point are another swing, and two fights in three end with the monster dead. Walking away is their third choice, after hitting and after using an item.

### Back off early or not at all

Strong players who leave a fight leave it at full health: half of them step back at 94 to 97% of their hit points, and only one retreat in twenty starts at a third or less. Ordinary players back off later, at about four fifths, and twice as often wait until a third.

Most fights are never left at all: strong players stand their ground in three quarters of them. A retreat is a plan made before the fight, to a corridor or toward the stairs, not a reaction to a bad round.

### At a third, swing or use something

When things have gone wrong, the choices strong players make are, in order: hit again (four times in ten), step away (one in six), drink, zap, read or apply something (one in ten), pray (one in thirty). Elbereth comes almost last, at about one in a hundred.

The reason is speed. A giant ant, soldier ant, fire ant, killer bee or leocrotta moves at 18 against your 12: every step you take away gives it another attack and a half, and it stays beside you. An elf or a water demon keeps pace with you. Walking away from any of them only gives up your own attacks. Elves are `@`, so Elbereth does nothing to them; neither does it stop minotaurs or shopkeepers, or anything in Gehennom. Engraving also costs a move while the monster is still hitting you.

If the monster is badly hurt, or you kill this kind in two blows, finish it. If not, use the item now, not one more round later: a healing potion, an attack wand, a scroll of teleportation, prayer if your prayer timeout allows it. Keep Elbereth for monsters it scares that are slower than you or alone, and only when you mean to stand on it without attacking.

### Stairs are rarely the answer mid-fight

Fewer than one fight in a hundred ends with the hero taking the stairs. Use stairs as a place to fight from, chosen before the monster arrives, not as an exit from a fight already going badly.

### What to do

- Decide before a fight whether you will stand. If you will, stand: keep swinging at a third of your HP against anything fast.
- At a third, use your potion or wand this turn.
- Do not walk away from ants, bees, leocrottas or elves; you cannot outpace them.
- Engrave Elbereth only against monsters it scares, and do not attack from it.
