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

When the game asks what you wish for, you can name the exact piece of armor you want, right down to its enchantment. Ninety percent of ascenders make at least one wish, and the median makes five.

### Five wishes, dragon scale mail first {#how-many-what-for}

The first wish comes around turn 23,700. A typical winner makes one wish before Medusa dies, one between Medusa and the Valley and three more in Gehennom.

Dragon scale mail accounts for 42% of first wishes. Choose gray if you lack magic resistance, silver if you lack reflection.

By the fifth wish, the [magic marker](#the-marker) has taken over. It accounts for just 7% of first wishes and 39% of fifth wishes. Nearly two thirds of winners ask for one eventually.

### Ask for blessed fixed greased +2 {#how-to-ask}

For example, type `blessed fixed greased +2 gray dragon scale mail`. “Fixed” asks for protection against erosion, such as rust. Grease can make an eel lose its grip. Even +2 can come out +0 one time in five. Each point above +2 adds another chance in five of getting zero. Check [Luck](#knowing-your-luck) first. At negative Luck the item can come out cursed and the wand can waste a charge. Every wish also adds 50 to 149 turns to your prayer timeout.

### Wish sources: lamp, throne, fountain, wand {#where-wishes-come-from}

About two thirds of winners made their first wish before Medusa died.

- **Magic lamp or smoky potion.** Bless it first. Use `#rub` on the lamp or drink the potion. If a djinni appears, the chance of a wish is four in five for a blessed item, one in five uncursed and one in twenty cursed.
- **Throne.** Sitting has an effect one time in three. A wish is one of thirteen possible effects.
- **Fountain.** A water demon can grant a wish. On Dlvl 5 the chance is about 15%. At level difficulty 20 it’s zero.
- **Wand of wishing.** There’s one in the Castle.
- **Amulet of Yendor.** The first time you pick it up, you get a wish.

### The Castle wand gives three wishes {#the-castle-wand-and-the-amulet}

The wand in [the Castle](#castle) starts with one charge and can give you **three wishes**. Uncurse it if necessary. Bad Luck can waste a wish. Once you’ve used the first charge, look at the two numbers on the identified wand.

- **`(0:0)`** means empty, never recharged. Read a blessed or uncursed scroll of charging to get one more wish. A cursed scroll wastes your one safe recharge.
- **`(1:0)`** means empty, already recharged. A second recharge blows it up. Find a quiet spot and keep zapping. Each try costs a turn and has a 1 in 121 chance of giving you the last wish. The wand turns to dust when you succeed.

<!-- Mechanic check, 2026-12-27. NetHack 5.0.1, 08eef34d84.
mkobj.c initializes spe to 1. objnam.c prints recharged:spe. read.c recharge counts even a cursed attempt and always explodes a second time. Charging before the first use also works (1 becomes 2). zap.c zappable, dozap and zapnodir, include/hack.h WAND_WREST_CHANCE. A cursed wand can backfire and Luck + rn2(5) < 0 wastes the charge.
Cross-check: Companion 3b089ac, lines 6763–6766 and 6884–6899. -->

### Genocide liches first, then sea monsters {#genocide-liches-then-sea-monsters-then-h}

A scroll of genocide wipes out a species for the rest of the game. Bless the scroll and you can wipe out a whole class of monsters at once. The class is the symbol you see on the map. I’d start with `L` to get rid of liches before one can cast the touch of death.

**Dwarves, never genocide the class `h`.** It includes you. To get rid of mind flayers, read an uncursed scroll while clearheaded and name one species. Whatever you play, check your race and role before choosing a class.

Nine winners in ten use genocide, typically four times. Two thirds start with liches, usually around the time they kill Medusa. Here’s what winners wipe out over a whole game.

- Liches, 85% of ascenders.
- Sea monsters (`;`), 58% of winners and 13% of weaker players.
- Mind flayers, by class h or by name, 58%.
- Rust monsters and disenchanters (class R), 47%.

The class `;` includes giant eels, electric eels and krakens.

**Read it clearheaded.** In confusion an uncursed scroll genocides you. A cursed scroll summons the monsters instead.

<!-- 2026-12-27 revision: Safety and sequence review against NetHack 5.0. See data/field-notes.md for source checks. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: apply.c dorub, potion.c, objnam.c wish modifiers, mhitu.c slippery armor, read.c genocide, zap.c death. -->
