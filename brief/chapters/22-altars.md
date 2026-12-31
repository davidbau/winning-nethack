## Altars

<!-- audit
2026-12-26 data: data/altar-summary.md (first offerings, streaks, gifts), data/altar2-summary.md and data/altar2-analysis.json (altar classes, heavy altars, conversion attempts and denominators), data/pipelines-summary.md (altar sacrifice episodes), data/events-progression.md (gift timing on 383 dumplogs).
2026-12-26 caveats carried into the text: recordings are partial, so every count is a floor. Offering detector spot-checked on replayed screens (12 of 12, data/altar-spotcheck.txt, data/altar-summary.md). ALTAR IDENTITIES ARE NOT YET SPOT-CHECKED: the class of each altar (Minetown temple, main altar, main temple, quest) comes from the dumplog dungeon overview, an Izchak cue and the status line, and offerings with no dumplog (343 ascender, 689 near-ascender) stay "unresolved". The alignment label at offering time was visible in only 3 of 12 spot-checked frames. The Dlvl 15 to 21 temples are the least certain rows.
2026-12-26 C source (nethack-c/upstream/src), all re-read for this chapter:
- pray.c offer_different_alignment_altar: success is rn2(8 + XL) > 5, so (XL+2) in (XL+8); success Luck +1, failure Luck -1; the corpse is consumed either way; a minion can come only if rnl(XL) > 6 and the alignment record is high (3/4 of the limit on success, 7/8 on failure); on success a priest who is not co-aligned with the hero is angered (angry_priest). The altar glows white (lawful), black (chaotic) or gray (neutral).
- priest.c angry_priest: when the altar was converted the priest stops being tied to the shrine and roams as a minion. priest.c intemple: "forbidding feeling" if there is no shrine, the priest is not co-aligned, or the alignment record is at or below the sinned limit; "sense of peace" otherwise.
- do.c doaltarobj: a dropped item flashes amber if blessed, black if cursed, otherwise "lands on the altar"; any altar, not when blind; coins have their BUC cleared.
- pray.c bestow_artifact: needs XL above 2 and Luck 0 or more, then 1 in (6 + 2 x gifts x artifacts in existence); sets the prayer timeout to rnz(300 + 50 x artifacts). dosacrifice: confused or stunned heroes cannot sacrifice; only corpses and amulets do anything.
- pray.c eval_offering, offer_corpse, sacrifice_value: value is monster difficulty + 1 if killed within 50 turns; angry god first, then alignment, then timeout (value x 300 / 24, 500 for chaotics), then at timeout 0 the gift, then Luck up by value x 10 / 48 capped at the value; a hopeful or reconciliation feeling and +1 Luck when Luck was negative.
- pray.c water_prayer and can_pray: see the holy water chapter.
2026-12-26 (second pass) rechecked after review: pray.c offer_different_alignment_altar read again. A NEGATIVE alignment record (ugod_is_angry) takes the other branch: the first time (alignment base unchanged) it converts the HERO (Luck -3, prayer timeout +300); if the hero has already converted once, or the altar is Moloch's in Gehennom, it rejects (anger +3, alignment -5, Wis -2, Luck -5, angrygods). A non-negative record gets the altar-conversion rite. quest.c is_pure: a changed alignment base gives purity -1, so the Quest leader refuses for good (ch15). Minion: rnl(XL) > 6 needs XL 8 or more; also record above 3/4 (success) or 7/8 (failure) of ALIGNLIM (10 + turn/200). pray.c sacrifice_your_race, offer_corpse (pet: alignment -3, permanent aggravate), eval_offering (unicorn of the altar's alignment: Wis -1, god upset) read for the offering warnings. do.c drop and D read for the BUC test. Numbers rechecked against data/altar2-analysis.json: 60 and 101 heavy altars, 35 of 93 and 11 of 71 (ascenders), 25 of 67 and 18 of 108 (near-ascenders) camping at main-dungeon and Mines altars, max offerings 70 (placed), 240 (unplaced), 283 (near-ascender plain altar), conversions 18 games, 30 tries, 10 games succeeded, 15 of 28 clear tries, median turn 8,009, XL 8; 0 hero conversions found; 0 priest attacks after 5 ascender and 4 near-ascender temple tries. The strip in ch00 uses events-progression (17 games, turn 5,960, 22 of 50 tries): a different detector; the chapter keeps the altar2 counts and says so. Gift counts: altar2/altar-summary 277 of 312 (89%), first at turn 12,815; ch00 uses the dumplog stage 13,100 (92%, 383 games). early-summary.md: holy-altar use in turns 5,000 to 10,000 is 24 times as frequent for ascenders (interval 2.2 to 132, account-resampled) but rests on 156 against 47 events; not used in the text beyond the first-offering line.
LEFT OUT as unverified: (1) whether priests turn hostile after the 6 recorded temple conversions: the detector found no priest attack, but I cannot tell if it could (TODO-data below); (2) any reading of "kill within 5 turns" as "killed at the altar": the data only say a kill preceded the offering by 5 turns or less, and the summary does not say whether the share is per streak or per offering (I wrote per streak); (3) heavy-altar rates by role.
2026-12-26 v2 refresh (data/v2/group1/altar2-analysis.json, altar-summary.json, group1-compare.md ch06; rawN, legacy 80x24 out, 277 ascender / 431 near games; dd variant): games with an offering 103 of 334 -> 117 of 277, near 153 -> 154 of 431; first offering KM median 7,243 -> 5,980 (Dlvl 4, XL 5 -> 6, 73 observed; tty 4,270), near 6,045 -> 5,870: visible "around turn 7,000 ... XL 5" -> "around turn 6,000 ... XL 6". Streaks 464 -> 527; len median 2, share of 4+ 25% -> 23%, 10+ 7.8% -> 7.4%, kill within 5 turns 50% -> 52% (visible "a quarter", "half" hold). Games with one altar of 4+ offerings 49 -> 63 of 117 (54%), 10+ 31 -> 37 (32%): "half" and "a third" hold. Heavy altars 60 -> 76 (near 101 -> 112): Main altar 40 -> 50, Minetown 11 -> 16, Main temple 4 -> 5. Class detail: Main altar median 11 offerings, start turn 22,224, XL 10.5 (was about 12, 22,300); Minetown temple median 9.5 offerings, start 4,615, XL 7, span 4,433 turns (was about 12, 6,000, 3,800). Camped at a main-dungeon altar 35 of 93 -> 46 of 115 (40%), at a Mines altar 11 of 71 -> 16 of 93 (17%). Gifts: share 88.8% -> 88.0%, 2.2 per game, first gift median 12,815 -> 13,118. Conversion (figure panel B, not in visible text): tries 30 -> 91 in 49 games, 53 of 91 tries worked (obs 0.582 vs expected 0.58; near 0.663 vs 0.593), share of games with a cross-aligned altar that tried 11% -> 25% (near 20% -> 33%), converted 6% -> 20% (near 15% -> 28%); tty 26%/20% and 37%/32%. The ascender attempt share more than doubles, so any "ascenders try conversion half as often as near-ascenders" line would no longer hold (none in visible text). Figure regenerated from the v2 file; altar classes still come from dumplog overviews as before. Offering counts from curses pieces are upper bounds.
2026-12-27 groups pooled in the altar figure: heavy altars (4 or more offerings) sit at the same depth for both groups (median Dlvl 7), and of games that met a cross-aligned altar 25.0% of ascenders tried to convert it (196 games) against 32.8% of near-ascenders (183), 19.9% against 28.4% converted, with overlapping 90% intervals. Pooled: 188 heavy altars (76 + 112), median 9 offerings (ascenders 11, near-ascenders 7; 44 near-ascender altars are unresolved for lack of a dumplog); main altar median 10, Minetown temple 8; tried 109 of 379 games (28.8%), converted 91 of 379 (24.0%); tries that worked 120 of 192 (62.5%) against 58.7% expected at their levels. The bullets below (main altar about 11 offerings, Minetown about 10) are the ascender-only class medians and are unchanged.
2026-12-27 ordinary comparison (data/ordinary-summary.md section 4, data/ordinary-altars.json; tools/altar2_extract.py with ALTAR2_ORDINARY, altar2_analyze.py with ALTAR2_KINDS): same extractor and analysis on 656 ordinary games, no dumplogs (so no altar classes: 23 of 121 heavy altars are recognised as Minetown by Izchak, the rest unplaced). Panel B: games that met a cross-aligned altar 260 (131 accounts) against 379; tried 104 = 40.0% (33.2 to 46.1) against 109 = 28.8% (24.3 to 32.8); converted 84 = 32.3% (25.7 to 38.2) against 91 = 24.0% (19.9 to 27.9); tries that worked 97 of 191 = 50.8% (expected from XL 50.1%) against 120 of 192 = 62.5% (expected 58.7%); median XL at the try 4 against 8 (ascender 8, near 8). "Win half of their tries" = 50.8%, "six in ten" = 62.5%. Panel A is not redrawn for ordinary players (121 heavy altars, 36 of them on Dlvl 1, 10 of those from one account, would need a second strip as tall as the first); the figure carries a text line instead: 121 altars with 4+ offerings in 108 of 656 games (strong 188 in 147 of 708), median 7 offerings (strong 9), median Dlvl 3 (strong 7). Not measured: ordinary altar classes (Main temple, Main altar, Mines altar). Strong rows rerun identical to data/v2/group1/altar2-analysis.json except bootstrap ends in the third digit.
-->
<!-- 2026-12-26 rewritten for readers: cut placement caveats, sample counts, per-near-ascender figures, heavy-altar table (now bullets), streak statistics; kept all mechanics and the C-source audit. -->

{{figure:altars-heavy}}

*Strong players camp at one altar for about nine offerings, usually a plain altar they return to late, sometimes Minetown's early. Ordinary players try a cross-aligned altar more often, at a lower level, and win fewer of their tries.*

At an altar of your alignment you can offer fresh corpses to your god. An offering can shorten the wait until your next safe prayer. Once the wait is over, your god may reward you with an artifact weapon.

How long should you stay at an altar? In winning games the first offering comes around turn 6,000. The first artifact gift comes around turn 13,100. You can spend the time between them exploring.

### Start offering on Dlvl 4 at experience level 6 {#who-offers-and-when}

Heroes usually start sacrificing on Dlvl 4 at experience level 6. Don’t wait for the luckstone from Mines’ End. In 107 games by strong players, only five heroes already had it when they made their first offering.

A typical visit lasts two offerings. Only a quarter of visits reach four.

### Camp at one altar for four to ten offerings {#camps}

Those short visits add up. Half the winners who sacrifice make at least four offerings at a single altar over the course of the game. About a third reach ten. The most offerings at one altar over a whole game is 70. Typical heavy camps:

- A plain altar in the main dungeon: most of them, about 11 offerings, begun late (turn 22,200, XL 10 to 11), often on Dlvl 1 to 5 as a return trip.
- The Minetown temple: about 10 offerings, begun early (turn 4,600, XL 7) and finished in about 4,400 turns.
- A temple on Dlvl 15 to 21: a few offerings, begun very late.

Most heavy camps are not in Minetown. About 40% of ascenders who saw a main-dungeon altar camped at one, against 17% of those who saw a Mines altar.

### Expect about two artifacts a game {#what-it-pays}

Nine in ten winners who made offerings received an artifact. The average was just over two gifts per game.

### Sacrifice well

Look at the altar with `;` to check that it matches your alignment. Stand on it with a fresh corpse, type `#offer` and choose the corpse. You have 50 turns from the kill. Acid blobs keep. You cannot offer while confused or stunned, and only corpses and amulets do anything. What an offering does depends on your state, in this order:

1. It placates an angry god.
2. With a negative alignment record it partly absolves you.
3. It lowers a running prayer timeout, by about 12 turns per point of the monster's difficulty (about 21 for chaotics). A hill orc is worth 5 points, so its corpse takes about 60 turns off the timeout, or about 100 for a chaotic.
4. Only when the timeout is zero do you get the part ascenders camp for: a chance of an artifact, one in six for the first if you are XL 3 or better with Luck 0 or more, and rarer for each later one. A gift puts the timeout back up.

If no gift comes, Luck rises with the value of the kill, never past the value itself, so a kobold earns nothing and a troll earns some. The same offerings repair negative Luck, one point at a time, so a hero with bad Luck sacrifices before praying. The same timeout gates praying for [holy water](#holy-water).

Three offerings go wrong:

- Your own race (a human hero offering a human). A non-chaotic hero angers the god (anger +3, Luck -5, alignment -5) and ruins the altar; a chaotic hero is not punished and summons a demon.
- A former pet's corpse: "So this is how you repay loyalty?", alignment -3 and permanent aggravate monster.
- A unicorn of your own alignment on your own altar: an insult, Wisdom -1 and the god upset. A unicorn of another alignment on your altar is worth extra.

**On another god’s altar, you may be the one who converts.** If your alignment record is negative, you can change gods and lose your [Quest leader’s help](#what-the-leader-wants).

In good standing, you can convert the altar instead. At experience level 8 you have ten chances in sixteen, and every level helps. Win and your god's power increases, Luck rises by one and the altar turns yours; lose and Luck falls by one. The priest of a temple altar you convert turns hostile, so try it on a lone altar, and never on a high altar. Ordinary players try this earlier, at a median experience level of 4 against 8, and win half of their tries. Strong players win six in ten.

{{scene:altar-conversion}}

### Free information from any altar

Drop an item on any altar and watch the landing. An amber flash means blessed, a black flash cursed. If the item just “lands on the altar,” it’s uncursed. (You have to be able to see.) Drop a whole pack with `D` and test everything in one turn.

Walking into a temple is a second test, on alignment. "You have a forbidding feeling" means the priest and shrine are not yours, or your alignment record is bad. "You experience a sense of peace" means the temple is yours and you are in good standing.

<!-- 2026-12-31 Reader pass, NetHack 5.0: pray.c dosacrifice, sacrifice_value and cross-aligned altar conversion. cmd.c offer. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: data/ordering-summary.md, Mines’ End luckstone before first sacrifice in 5/107 decided strong games. -->
