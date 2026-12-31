## Your pet {#your-pet}

<!-- audit
2026-12-26 intro rewritten with the chart's own numbers (any pet along, Dlvl 1 69.3%, Dlvl 5 44.2%, Dlvl 10 25.7% so 74% without; the first draft's 'most bring a pet to Dlvl 5' is not what the chart shows). End-of-game estimate: PET_END=1 run of tools/pet_accompany.py (data/pet-accompany-ends.json): last descent of each game had a pet along in 114 of 612 games (18.6%; recordings that stop early inflate this), 29 of 372 (7.8%) of games that went down from Dlvl 10 or deeper, 14 of 272 (5.1%) of games that went down from Dlvl 20 or deeper (2 with the original pet), 6 of 159 (3.8%) from Dlvl 30, 4 of 122 (3.3%) from Dlvl 40. It is the last trip down, not the last moment of the game.
2026-12-26 Dlvl 20 and deeper pooled into one row (272 games went down from some level 20+; 2 with the original pet, 41 with a new one = 15.8%; data/pet-accompany-raw-by-level.json keeps every level to 50). 2026-12-26 chart is now one count per game and level (1 if any descent from that level had a pet along; original beats new; PET_ANY=1): Dlvl 1 68.4+0.8, 5 30.1+14.0, 10 7.1+18.6, 20 1.7+12.4, 30 0+10.6, 40 0+9.2 (n 358 games at Dlvl 1, 183 at Dlvl 10, 121 at 20, 85 at 30, 87 at 40); the every-descent version is data/pet-accompany-raw-every-descent.json. Before that the chart also counted games where the pet is not drawn highlighted: a following monster counts if the game has a pet-only message of its species (Your X ..., swap places with your X) and no attack by that letter within 8 turns, or if a magic whistle message came within 20 turns; validated on the 230 highlighted games (matches to Dlvl 10); hand check of deep descents showed real tamed pets with a whistle (e.g. an angel and a dwarf queen at Dlvl 41), 274 of 405 deep non-highlight descents come from games using a whistle; highlighted-only version in data/pet-accompany-raw-highlighted.json. Pooled result, orig+new: Dlvl 1 37.8+2.1, 5 10.0+9.4, 10 3.2+9.7, 14 1.2+6.5, 20+ 0.1+6.5 (n 4,958 descents). Before that the chart pooled ascenders and near-ascenders (708 games, 230 with highlighted pet; the ascender-only version is data/pet-accompany-raw-ascenders.json, same shape: Dlvl 1 44.6+3.9, 5 12.0+13.4, 10 6.9+10.6); pooled: Dlvl 1 49.1+3.1, 5 14.7+12.6, 10 4.9+11.8, 14 1.6+6.4, 15-19 at most 3.4, 20+ rare. 2026-12-26 chart redone to count every descent (first or later), not only the first from each level: Dlvl 1 44.6% original + 3.9% new, Dlvl 5 12.0 + 13.4, Dlvl 10 6.9 + 10.6, Dlvl 14 1.3 + 10.5, 15+ at most 5.6 (data/pet-accompany.md; the first-descent version is data/pet-accompany-raw-first.json). New pets appear as the original is lost. 2026-12-26 new chapter. Sources: data/pet-accompany.json and data/pet-accompany.md (tools/pet_accompany.py on quadro over rawN level records, figure tools/brief_fig_pet.py); data/events-progression.json report.pet_trip_h and tools/events_fix.py (pet_trip_h); brief/old/02-opening.md section "The pet follows only if it is adjacent" and its audit line; data/v2/petsfood-summary.md; chapter 03 (pet theft, curse detector).
Chart definition: 277 ascender games in rawN (tty and curses pieces, legacy 80x24 excluded), 105 of them with the pet drawn highlighted (the only games where a flagged adjacent cell identifies the pet, including a new pet of any letter); 72 of those recorded from the start. Unit: the first descent from each Dlvl N to a deeper level, one per game. Accompanied: a highlighted monster adjacent when the hero leaves and a highlighted monster within 4 squares on arrival, the pet_trip_h test (so the figure is share of all descents, the pet_trip_h 94-96% is share of descents with a pet adjacent). Original pet: letter lineage of the starting pet (Cav, Ran, Sam d; Wiz f; Kni u per 5.0 role.c petnum; other roles the first highlighted d or f seen on Dlvl 1-4), counted while no death message (sad feeling, "Your X is killed/destroyed", shrieks of anguish, murderer) has been seen since it was last with the hero and while it was with the hero or left on the level being departed. Any other accompanying pet, including a second dog after the first was lost, is new; a new d/f/u cannot be told from the original once the original is lost without a message. Games not recorded from the start assume the first starting-lineage pet seen is the original (from-start-only counts are in the json). Bars with fewer than 15 descents are left out (Dlvl 18 and deeper); n per bar is in the json: 105, 104, 100, 96, 91, 75, 64, 54, 49, 41, 32, 21, 19, 17, 15, 15, 15 for Dlvl 1 to 17. Numbers: Dlvl 1 63% original, 0 new; Dlvl 5 26% + 11%; Dlvl 10 7% + 15%; Dlvl 15 on 0 to 7%.
Mechanics checked in nethack-c/upstream/src: dog.c keepdogs (pet must be monnear and levl_follower; stays behind if helpless (asleep, paralyzed), meating ("is still eating"), mtrapped ("is still trapped"), or carrying the Amulet; STRAT_WAITFORU monsters do not follow); mondata.c levl_follower (mtame follows); dogmove.c dog_move (cursemsg set for a square holding a cursed object; skipped with probability 1 - 1/(13 x uncursed squares) unless leashed or no uncursed square; a square with food the pet likes overrides, cursemsg false, so food is no test; message is "<pet> steps reluctantly onto <top item of pile>" (flyers: "over"), shown only if you see the pet; the old note "moves only reluctantly" is not the 5.0 text); dogmove.c dog_invent (pet picks up only if !obj->cursed, so a carried item is not cursed); dogmove.c dog_goal (pet does not go for items on squares with cursed objects). Tameness loss from separation (1 per 150 turns after 75, start 10) is from the old chapter audit (dog.c mon_catchup_elapsed_time), not rechecked here.
Scenes (ttyrec pieces on quadro, built with tools/scene_build.py range mode; finders tools/pet_wait_find.py, tools/pet_dump.py): pet-wait Nestorix-1785227214 records 788-808, Dlvl 1 to 2 at T 386; pet-buc Dragonsploder-1792816315 records 235-257 (T 121-133, chain mail dropped in a doorway, "steps reluctantly onto a chain mail" at T 132) and 357-365 (T 180-185, the dog picks up and drops a crystal helmet); pet-steal LJY0408-1780209713 records 511-532 (T 517-538; the old static pet-theft scene of chapter 3 is the same moment and is kept as is: the new animation has its own name pet-steal so chapter 3 is unchanged); pet-between Arakanox-1794332898 records 1404-1432 (T 605-616, "You swap places with Sirius", wood nymphs). The reluctant step is a single episode, not a rate. No scene shows a pet left behind.
2026-12-26 written for readers: visible text only gives the chart takeaway (rounded from data/pet-accompany.json), the 95% adjacent-trip figure (pet_trip_h), and verified mechanics; cohort sizes, definitions and cut-offs are in the audit comment above.
-->

Lost your pet? Throw a tripe ration to a wild dog or housecat to tame it.

About seven in ten ascenders keep a pet with them on the top levels, and more than four in ten still bring one down from dungeon level 5 (Dlvl 5), taming a new pet when the original is lost. Beyond Dlvl 10, three in four ascenders go without a pet, but some keep one to the end: of the games that go below Dlvl 20, about one in twenty still has a pet on the last trip down.

{{figure:pet-accompany}}

Before you press `>`, look beside you. A pet standing next to you comes along 95 times out of 100.

### Wait for the pet at the stairs

If you can see your pet coming, wait on the stairs with `s`. Even a pet beside you can be left behind if it’s eating, trapped, asleep or paralyzed. Leave it for a thousand turns or so and it may go wild.

{{scene:pet-wait}}

While you are hallucinating, confused or stunned, walking into your pet attacks it and nothing asks you first. Wait it out, or step with `m`, which only bumps.

<!-- 2026-12-29 display.h/uhitm.c: hallucination, confusion and stun skip the Really attack prompt; data/ybccheck-pets.md: rare in human games (one melee pet kill while hallucinating in 1,202 games; 7 melee kills while confused or stunned). -->

### Use the pet to test for curses

Before you try on a pair of boots, leave them on the floor and watch your dog. If the boots are cursed, you’ll be wearing them until you break the curse.

A pet avoids squares that hold a cursed item. When it has no better square it steps on one anyway and you see "steps reluctantly onto". If it walks over an item with no message, nothing on that square is cursed. A pet also never picks up a cursed item, so anything it carries to you is safe. This does not work on food the pet likes.

{{scene:pet-buc}}

### Use the pet to steal from a shop

A pet in a shop picks things up and carries them out, most readily when you stand outside the door. Details and odds are in [Shops](#the-pet-walks-out-with-it). Treat it as a bonus.

{{scene:pet-steal}}

### Handling thieves {#thieves}

<!-- 2026-12-30 data/theft-summary.md (tools/theft_scan.py; 463 strong games, 279 ordinary, lower bounds): any thief in 31% of strong games (nymph 19%, monkey 11%, leprechaun 18%); armor 28% of stolen items, cloaks first; nymph dies within 300 turns in 66% of strong thefts (ordinary 36%), the hero kills her in 62% (27%), item recovered in 77% once she dies; nymph killed before any theft in 64% of strong encounters (ordinary 38%), 71% of those kills with no wake-up line; ranged-only recovery 58% and pet-only 60% against 38% with no technique, among chases where she was not hit in melee within 3 turns; technique combinations too few games to say; leprechaun gold recovered in 29% of gold stolen for strong players, flat from 100 to 1,999 gold, so size does not change it. steal.c: the stolen item drops where the nymph dies. -->
Nymphs steal an item and teleport away, monkeys grab one, and leprechauns take gold. About one strong game in three has a theft, and more than a quarter of what goes is armor: cloaks first, then helmets, boots and shields.

Kill the nymph before she wakes. Strong players kill her before she steals in two encounters in three, mostly while she sleeps. One hit or one volley kills a sleeping nymph three times in four, but a hit that does not kill wakes her. When she does steal, chase her. She dies within 300 turns in two thefts in three, usually to the hero, and four in five who kill her get the item back: it drops where she dies. A thrown dagger or your pet gets the item back more often than waiting: about 6 in 10, against 4 in 10.

Gold is different. Strong players get back only about 3 in 10 of the gold a leprechaun takes, however much it was. Keep your gold in a container before you meet one (see [Shops](#shops)).

{{scene:thief-recovery}}

<!-- 2026-12-31 Reader pass, NetHack 5.0: dog.c, dothrow.c thitmonst. Taming with tripe. -->
