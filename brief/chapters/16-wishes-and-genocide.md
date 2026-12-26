## Wishes and genocide {#wishes-and-genocide}

<!-- audit
2026-12-26 data: data/late2-timeline.json (per-game livelog events: 954 games, 383 ascenders and 571 near-ascenders; every wish and genocide line with its turn and text), data/late1-summary.json wishes_livelog (first-wish placement against Medusa and Gehennom entry, wishes per window), data/events-progression.md (78% against 21% wish prompts at Dlvl 30 and deeper, from partial recordings). All shares and counts in the figure and text were computed from the timeline file by tools/brief_fig_16.py; intervals on shares are 90% Wilson over games, not resampled by account.
2026-12-26 caveats: the livelog line holds both the request and what came back ("wished for X, got Y", Y in the unidentified description, e.g. "a greased ornamental cope"), but I counted requests only, so "wished for a magic marker" or "dragon scale mail" is a count of requests that named those words, not of what was received. A first wish for "scale mail" in the text above means any dragon scale mail (silver 22%, gray 15%, other colors 5% of ascender first wishes; 24, 23 and 5% for near-ascenders). Genocide lines come in two forms ("performed his first genocide (class L)" then "genocided class ;") and I counted a game once per class. Wish numbers from late1 (median 5, quartiles 4 to 7) and from the timeline file agree. The first-wish turn in data/events-progression.md (25,400 for ascenders) is a different, smaller reading; I use the timeline value, 23,700. The late1 screen detectors were not involved in this chapter.
2026-12-26 C source (nethack-c/upstream/src), re-read for this chapter:
- mkobj.c: a wand of wishing is created with spe 1. read.c recharge: for a wand of wishing lim is 1, the recharge count must be 0 or the wand explodes (n > 0 and WAN_WISHING); n = 1 whether blessed or not; "if spe < n spe = n else spe++", so a wand charged before its first zap ends with 2; a cursed scroll strips the charge instead; the unreachable check at spe above 3 says wands cannot give more than three wishes.
- zap.c zappable: at spe 0 the zap works only if rn2(121) is 0 (WAND_WREST_CHANCE in hack.h), message "You wrest one last charge from the worn-out wand"; spe goes to -1 and dozap then prints "turns to dust" and removes the wand. zap.c WAN_WISHING in zapnodir: if Luck + rn2(5) < 0, "Unfortunately, nothing happens" (the charge is already used). makewish ends with u.ublesscnt += rn1(100, 50).
- allmain.c: first pickup of the Amulet of Yendor calls makewish once (u.uevent.amulet_wish).
- objnam.c readobjnam: with Luck below 0 a "blessed" request becomes cursed and "uncursed" becomes cursed.
- read.c seffect_genocide: blessed runs do_class_genocide, otherwise do_genocide((!cursed) | 2 * confused). In do_genocide the PLAYER bit (value 2) kills the hero's own role. Cursed (how 0) creates the monsters instead (rndmonst). Both prompts give up after 5 tries ("That's enough tries!") and the scroll is used up. do_class_genocide: the class is matched by symbol or name; a class containing the hero's own role or race kills the hero. monsters.h: dwarf is in class h, so a dwarvish hero who genocides h dies. The four liches are class L; master lich and arch-lich are G_HELL (Gehennom only). giant eel, electric eel and kraken are class ; and carry the wrap attack; dat/water.lua puts 8 giant eels, 8 electric eels, 9 krakens, 4 sharks and 4 jellyfish on the Plane of Water (corrected on recheck; an earlier draft said 3 krakens).
- write.c cost: scroll of genocide base 30, actual cost rn1(15, 15) = 15 to 29 charges; a scroll type is written without risk if its name is known or, when written by label, if its type has been encountered (oc_encountered); otherwise only if rnl(15) is 0 (rnl(5) for a Wizard).
LEFT OUT as unverified: what each wish returned beyond the livelog's description (the "got" text is in the log but not used here); who drowned at the Plane of Water because sea monsters were not genocided (no death table by plane); whether a blessed scroll of genocide found loose or one written is more common (the log does not say where the scroll came from).
2026-12-26 recheck (second pass), reviewer findings handled: (1) krakens: 9 not 3, plus 4 sharks (water.lua 57 to 69). (2) writing by label works for a scroll type you have seen (write.c, by_descr and oc_encountered); text changed. (3) the median of five is not the Castle: 219 of 348 placed first wishes are before Medusa dies, so the text lists the sources the C code has (wand, magic lamp or bottle djinni, fountain water demon, throne, Amulet) and says the log does not say which. (4) genocide: do_class_genocide kills the hero if the class contains the hero's role or race (read.c 2699 to 2733, 2904), so class @ is fatal to every hero and the race symbol to that race; a monster name typed at the class prompt becomes its class (read.c 2687). (5) the 63% became "two thirds" (66% in events-progression.md; 224 of 337 recomputed by the reviewer). (6) near-ascender wishes come earlier because their games end earlier; text says so. (7) the whole-game dragon scale mail share is 49% against 47%: equal; the figure dropped that row. NOT adopted: the reviewer's "+3 request comes out +2 one in five": objnam.c 5102 sets the enchantment to 0 when the request exceeds rnd(5) and exceeds the object's own, so +3 gives +3 (3 in 5) or +0 (2 in 5), +2 gives +2 (4 in 5) or +0 (1 in 5), +1 never fails; text uses that. Wish sources checked: fountain water demon grants a wish when rnd(100) > 80 + level difficulty (fountain.c), so it is gone by Dlvl 20; throne: one sit in three has an effect and the wish is 1 of 13 effects, refused when Luck + rn2(5) is negative (sit.c case 6); bottle djinni: blessed 4 in 5, uncursed 1 in 5, cursed 1 in 20 (potion.c); the Vlad's Tower throne is a special case, not read. Role groups (data/rolegroups-summary.md section 8): mean wishes of ascenders by group Casters 7.6, Fighters 5.3, Weak starts 5.0, Skirmishers 4.5 (318 dumplog ascenders); one sentence. This chapter uses whole-game livelogs, so detector precision does not apply.
TODO-data: the source of each wish (lamp, throne, fountain, wand) is not in the livelog or any data file.
2026-12-26 rewritten for readers: cut sample sizes, group ratios, recording caveats and death tables from the visible text; kept in the audit above.
2026-12-26 v2 rerun: no visible change. Wish and genocide shares, counts and first-wish timing come from the dumplog livelogs (data/late2-timeline.json, identical in the native-size rerun), so figure and text are unchanged. Screen-detected wish prompts: depth-matched ratio 1.05 (0.47-2.63) -> 1.40 (0.68-3.05), still includes 1 (not quoted); genocide_prompt 3.15 -> 2.89 (1.55-5.09), still excludes 1 and agrees with the text 'genocide liches and sea monsters far more often'. Wish prompts 441 -> 704 (asc), 347 -> 411 (near); genocide prompts 369 -> 417 / 135 (upper bounds, curses repeats).
-->

{{figure:wishes-genocide}}

*Ascenders wish more, spend later wishes on the marker, and genocide liches and sea monsters far more often than weaker players do.*

Spend the first wish on armor, ask for "blessed fixed greased +2", and genocide liches and sea monsters. Nine in ten ascenders make at least one wish, and the median makes five.

### How many, what for

The first wish comes at about turn 23,700. A median ascender makes one wish before Medusa dies, one between Medusa and the Valley and three more in Gehennom. Casters (Wizard and Priest) make the most, fighters fewer.

The first wish is most often dragon scale mail: 42% of ascenders' first wishes name it (silver 22%, gray 15%). Ask for gray (magic resistance) or silver (reflection) if you do not have the property. After that the marker takes over: it is 7% of first wishes but 39% of fifth wishes, and 62% of ascenders wish for one at some point. Other repeat requests, in small numbers: speed boots, a bag of holding, gauntlets of power, a cloak of magic resistance. About one ascender in ten spends a wish on life saving.

### How to ask

Ask for "blessed fixed greased +2" plus the item. Anything above +2 is a gamble: the wish comes out +0 with probability 1 in 5 for +2, 2 in 5 for +3, 3 in 5 for +4 and 4 in 5 for +5, and never anything between, so +2 is the safe request. Check your Luck before you wish. At negative Luck a blessed or uncursed request comes out cursed, and zapping the wand fails: at Luck -1 one zap in five, at -3 three in five, at -5 or worse every one, and the charge is gone. Every wish also raises your prayer timeout by 50 to 149 turns.

### Where wishes come from

The game has five sources. The wand of wishing: the Castle holds one, with one charge. The djinni of a magic lamp or smoky potion: 4 times in 5 if blessed, 1 in 5 uncursed, 1 in 20 cursed. A throne: a sit has an effect one time in three, and a wish is one effect in thirteen. A fountain: a water demon grants a wish with a chance of (20 minus the level's difficulty) percent, so only on shallow levels. And the Amulet of Yendor, once, the first time you pick it up.

Most ascenders get their first wish before the Castle: about two thirds before Medusa dies. A median of five wishes is the sum of these sources, not the Castle wand and the Amulet alone.

### The Castle wand and the Amulet

The Castle wand has one charge. A scroll of charging adds one more, so a wand charged before its first zap ends up with two. A second charging always blows it up and a cursed scroll strips it, so you recharge once. Once the wand is at zero each zap has a 1 in 121 chance of wresting a last charge, and the wand turns to dust when it does: stop zapping at zero. See [The Castle](#castle) for where it is.

### Genocide: liches, then sea monsters, then h

Nearly nine in ten ascenders genocide at least once, a median of four times, and the first is usually about when Medusa dies. It is the liches (class L) in two thirds of first genocides. Over a whole game the classes ascenders pick are:

- Liches, 85% of ascenders.
- Sea monsters, 58%, against 13% of weaker players. This is the biggest gap in the chapter.
- Mind flayers, by class h or by name, 58%.
- Rust monsters and disenchanters (class R), 47%.

The reasons are in the game. Master liches and arch-liches are made only in Gehennom, and one blessed scroll naming L removes all four kinds. The class `;` holds the giant eels, electric eels and krakens that drown players at Medusa's island and the Castle moat and that crowd the Plane of Water: eight giant eels, eight electric eels, nine krakens and four sharks are placed there at the start. The reason for h is the mind flayers.

A blessed scroll genocides a class, an uncursed one a single species, and a cursed one makes the monsters instead. Read an uncursed scroll while confused and it genocides you. Type the class as its symbol: five wrong answers use the scroll up.

### What to do

Armor with the first wish. Then the marker, because a marker keeps paying while a wand has two charges; that is my view. See [The marker](#the-marker).

Genocide L before you go down the Castle trap doors, and `;` before Medusa if you can get a scroll that early. Never name @: every player role is in that class, and the scroll kills you. Never name your own race's symbol either (h for a dwarf, G for a gnome, o for an orc, @ for a human or elf). Name mind flayers and master mind flayers one by one with an uncursed scroll: with a blessed one, a monster name typed at the class prompt is turned into its whole class, so "mind flayer" removes every h. A scroll you write comes out blessed only if the marker or the blank scroll is blessed and neither is cursed, so bless one of them first. Write a scroll you have identified or at least seen by its label; for one you have never seen the marker succeeds about 1 time in 15, and the ink and paper are lost. A genocide scroll costs 15 to 29 charges.
