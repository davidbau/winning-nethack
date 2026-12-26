## Your pet {#your-pet}

<!-- audit
2026-12-26 chart now pools ascenders and near-ascenders (708 games, 230 with highlighted pet; the ascender-only version is data/pet-accompany-raw-ascenders.json, same shape: Dlvl 1 44.6+3.9, 5 12.0+13.4, 10 6.9+10.6); pooled: Dlvl 1 49.1+3.1, 5 14.7+12.6, 10 4.9+11.8, 14 1.6+6.4, 15-19 at most 3.4, 20+ rare. 2026-12-26 chart redone to count every descent (first or later), not only the first from each level: Dlvl 1 44.6% original + 3.9% new, Dlvl 5 12.0 + 13.4, Dlvl 10 6.9 + 10.6, Dlvl 14 1.3 + 10.5, 15+ at most 5.6 (data/pet-accompany.md; the first-descent version is data/pet-accompany-raw-first.json). New pets appear as the original is lost. 2026-12-26 new chapter. Sources: data/pet-accompany.json and data/pet-accompany.md (tools/pet_accompany.py on quadro over rawN level records, figure tools/brief_fig_pet.py); data/events-progression.json report.pet_trip_h and tools/events_fix.py (pet_trip_h); brief/old/02-opening.md section "The pet follows only if it is adjacent" and its audit line; data/v2/petsfood-summary.md; chapter 03 (pet theft, curse detector).
Chart definition: 277 ascender games in rawN (tty and curses pieces, legacy 80x24 excluded), 105 of them with the pet drawn highlighted (the only games where a flagged adjacent cell identifies the pet, including a new pet of any letter); 72 of those recorded from the start. Unit: the first descent from each Dlvl N to a deeper level, one per game. Accompanied: a highlighted monster adjacent when the hero leaves and a highlighted monster within 4 squares on arrival, the pet_trip_h test (so the figure is share of all descents, the pet_trip_h 94-96% is share of descents with a pet adjacent). Original pet: letter lineage of the starting pet (Cav, Ran, Sam d; Wiz f; Kni u per 5.0 role.c petnum; other roles the first highlighted d or f seen on Dlvl 1-4), counted while no death message (sad feeling, "Your X is killed/destroyed", shrieks of anguish, murderer) has been seen since it was last with the hero and while it was with the hero or left on the level being departed. Any other accompanying pet, including a second dog after the first was lost, is new; a new d/f/u cannot be told from the original once the original is lost without a message. Games not recorded from the start assume the first starting-lineage pet seen is the original (from-start-only counts are in the json). Bars with fewer than 15 descents are left out (Dlvl 18 and deeper); n per bar is in the json: 105, 104, 100, 96, 91, 75, 64, 54, 49, 41, 32, 21, 19, 17, 15, 15, 15 for Dlvl 1 to 17. Numbers: Dlvl 1 63% original, 0 new; Dlvl 5 26% + 11%; Dlvl 10 7% + 15%; Dlvl 15 on 0 to 7%.
Mechanics checked in nethack-c/upstream/src: dog.c keepdogs (pet must be monnear and levl_follower; stays behind if helpless (asleep, paralyzed), meating ("is still eating"), mtrapped ("is still trapped"), or carrying the Amulet; STRAT_WAITFORU monsters do not follow); mondata.c levl_follower (mtame follows); dogmove.c dog_move (cursemsg set for a square holding a cursed object; skipped with probability 1 - 1/(13 x uncursed squares) unless leashed or no uncursed square; a square with food the pet likes overrides, cursemsg false, so food is no test; message is "<pet> steps reluctantly onto <top item of pile>" (flyers: "over"), shown only if you see the pet; the old note "moves only reluctantly" is not the 5.0 text); dogmove.c dog_invent (pet picks up only if !obj->cursed, so a carried item is not cursed); dogmove.c dog_goal (pet does not go for items on squares with cursed objects). Tameness loss from separation (1 per 150 turns after 75, start 10) is from the old chapter audit (dog.c mon_catchup_elapsed_time), not rechecked here.
Scenes (ttyrec pieces on quadro, built with tools/scene_build.py range mode; finders tools/pet_wait_find.py, tools/pet_dump.py): pet-wait Nestorix-1785227214 records 788-808, Dlvl 1 to 2 at T 386; pet-buc Dragonsploder-1792816315 records 235-257 (T 121-133, chain mail dropped in a doorway, "steps reluctantly onto a chain mail" at T 132) and 357-365 (T 180-185, the dog picks up and drops a crystal helmet); pet-steal LJY0408-1780209713 records 511-532 (T 517-538; the old static pet-theft scene of chapter 3 is the same moment and is kept as is: the new animation has its own name pet-steal so chapter 3 is unchanged); pet-between Arakanox-1794332898 records 1404-1432 (T 605-616, "You swap places with Sirius", wood nymphs). The reluctant step is a single episode, not a rate. No scene shows a pet left behind.
2026-12-26 written for readers: visible text only gives the chart takeaway (rounded from data/pet-accompany.json), the 95% adjacent-trip figure (pet_trip_h), and verified mechanics; cohort sizes, definitions and cut-offs are in the audit comment above.
-->

A pet fights beside you in the early levels, and most players have lost theirs by Dlvl 10.

{{figure:pet-accompany}}

*Half of descents from Dlvl 1 have the original pet along, about a quarter of those from Dlvl 5 have a pet, and one in six from Dlvl 10. Past Dlvl 15 it is rare, and below Dlvl 20 it is about 1 descent in 70.* The pet is not lost at the stairs: when it is beside you as you go down, it comes along about 95 times in 100. It is lost because you did not wait for it.

### Wait for the pet at the stairs

A pet follows only if it is next to you when you press `>`. It stays behind if it is eating, trapped, asleep or paralyzed. If you can see it, wait a turn or two with `s` until it steps beside you. A pet you leave for more than about a thousand turns goes wild.

### Use the pet to test for curses

A pet avoids squares that hold a cursed item. When it has no better square it steps on one anyway and you see "steps reluctantly onto". If it walks over an item with no message, nothing on that square is cursed. A pet also never picks up a cursed item, so anything it carries to you is safe. This does not work on food the pet likes, and a pet that stays away tells you nothing.

### Use the pet to steal from a shop

A pet in a shop picks things up and carries them out, most readily when you stand outside the door. Details and odds are in [Shops](#the-pet-walks-out-with-it). Treat it as a bonus.

### Put the pet between you and a monster you do not want to fight

Walk into your pet to swap places with it. Do this when the next monster is one whose touch costs you: a nymph steals an item, a werecreature in animal form can give you lycanthropy. In a corridor the pet then has to deal with it first.

- Wait on the stairs until the pet is adjacent, then descend.
- Drop an unknown armor piece or weapon where the pet must cross, and read its steps.
- Back into a corridor and swap with the pet before a nymph reaches you.

{{scenegroup:pet-wait,pet-buc,pet-steal,pet-between}}
