## Armor and enchantment

<!-- audit
2026-12-26 second pass: read.c seffect_enchant_armor re-read. s = (4 - spe)/2, +1 if the armor is not magical (oc_magic), +1 if elven or a Wizard's cornuthaum, +1 if the scroll is blessed; if s <= 0 the gain is 1 with chance 1/spe (spe > 0), else rnd(s). So magical armor at +3: uncursed s = 0, one in three; blessed s = 1, rnd(1) = always +1 (the first draft said one in three for all scrolls: wrong for blessed). Plain armor at +2: blessed s = 3, rnd(3), so +5 is reachable in one read; at +3 blessed rnd(2). Plain (non-magical) slots: helmet, dwarvish iron helm, elven leather helm, shirts, leather gloves, iron shoes, small shield, mithril coats; magical: speed boots, gauntlets of power, cloak of magic resistance, dragon scale mail, shield of reflection, helm of brilliance. This is a likely reason helms and shirts reach +5 or more, not something the data shows. Strip habit: near-ascender reads show the same (take-off before 93 of 104 reads, exactly one piece worn 59 of 104, 34 of 43 known scrolls blessed, 51 of 104 after a holy-water dip) against ascenders 107/116, 71/116, 48/51, 36/116, so stripping does not separate the groups; reads per game does. Armor-read medians (43,762 against 23,416) are not quoted: recordings of ascenders are mostly late-game pieces. Cursed pickups: ascenders 11 of 395 untested, 1 of 117 altar-tested; near-ascenders 12 of 382 and 3 of 174. Pet reluctance: 0 of 28 worn afterwards (ascenders), 0 of 83 (near). Piece shares from the 272 / 382 recordings are lower bounds: mithril-coat 30 (11%) against 78 (20%); speed boots 101 (37%) / (26%); cloak of magic resistance 68 (25%) / (23%); gauntlets of power 54 (20%) / (21%); helm of brilliance 46 (17%) / (10%); shield of reflection 21 (8%) / (6%). End of game from dumplogs (data/rolegroups-summary.md section 6, 318 and 358 games): speed boots worn 75% against 51%, magic resistance 99% against 73%. Weapons: the old explanation for 43% at +7 or more is dropped (artifacts and wishes start higher; at +6 two reads in three destroy the weapon, chwepon). The TODO-data lines about per-slot counts live in the report, not here.
2026-12-26 numbers: data/armor-summary.md (screen snapshots of 272 ascender and 382 near-ascender recordings; end of game from dumplogs). End state: ascenders wear a piece in 96% (body), 99% (cloak), 90% (shirt), 90% (helm), 98% (gloves), 99% (boots), 32% (shield) of games; shares of worn pieces at +4 or more: body 89%, cloak 80%, shirt 94%, helm 83%, gloves 85%, boots 82%, shield 76% (near-ascenders 41, 35, 77, 41, 36, 32, 23). All worn pieces: ascender mean +3.92, 85% at +4 or more, median total enchantment 24; near-ascender mean +2.39, 39% at +4 or more, median 13; near-ascenders who reached Dlvl 40+ (212 games) +3.32, 63%. Wielded weapon: ascender mean +6.23 (n=337), 95% at +5 or more; near 4.48, 59%. Reads seen: 116 enchant armor in 31 ascender games (lower bound), 71 with exactly one piece worn, 11 with none, take-off within 200 turns before 107, 48 of 51 known-BUC scrolls blessed, 36 holy-water dips in the 600 turns before; median turn 43,762 at Dlvl 11, XL 18 (near 23,416, Dlvl 8, XL 12); 54 confused (proofing) reads in 22 ascender games against 11 in 9. Slot ladder and first-kept times are the "special armor timing" table (games whose recording starts by turn 3,000, small n per piece). Wish share: data/armor-summary.md, "Where final worn armor came from": 163 of 367 end body armors were wished dragon scale mail.
data/armorbuy-summary.md: 53 bought pieces in 34 ascender games, 14 kept; median Dlvl 4, XL 4-5; 169 pieces sold (orcish helm 47, iron shoes 28, dwarvish cloak 24); "steps reluctantly onto" 28 episodes, 0 worn afterward; end-state cursed share of recorded pickups: 11 of 395 untested, 1 of 117 altar-tested. data/shopgold2-summary.md: armor 9% of ascender purchases (corrected table, loops out). data/cmds-summary.md: two-weapon active at death 38% of ascenders, 17% near.
2026-12-26 checked in upstream src (read.c, do_wear.c, wield.c, dogmove.c):
- seffect_enchant_armor: s = current enchantment; if s > 3 (> 5 for elven armor and a Wizard's cornuthaum) and rn2(s) != 0 the piece evaporates. Otherwise gain = rnd((4 - s)/2 + [elven] + [nonmagical] + [blessed scroll]); when that base is <= 0 the gain is 1 with chance 1/spe (when spe > 0), else 0. So a plain piece at +3 gains exactly 1 (blessed: 1 or 2); a magical one at +3 gains 1 one time in three with an uncursed scroll and always with a blessed one. Dragon scales become dragon scale mail when the gain is >= 0 (blessed adds one more).
- some_armor: cloak, else body armor, else shirt; then helm, gloves, boots, shield each replace the pick with chance 1/4 if worn.
- Confused read: proofs (uncursed) or strips proofing (cursed), no enchantment.
- seffect_enchant_weapon / chwepon: gain 1 (uncursed), blessed rnd(3 - spe/3), at spe >= 9 only a 1/spe chance of +1; evaporates with chance 2/3 when spe > 5; spe capped at 99.
- dogmove.c: pets avoid a cursed object's square when another is open and print "steps reluctantly onto" when they take it anyway.
Helm and shirt +5: the scroll rules do explain it (see the second-pass note), but whether that is why is a likely reason, not shown by the data.
-->

{{figure:armor-ladder}}

*Ascenders finish with most pieces at +4, near-ascenders with most below it.*

Four out of five pieces an ascender wears at the end are at +4 or more, against two in five for near-ascenders: mean +3.92 against +2.39, median total 24 against 13. Even near-ascenders who reached Dlvl 40 or deeper (212 games) average only +3.32. Ascenders wield a weapon at +5 or more 95% of the time, near-ascenders 59%. The numbers come from the dumplogs, so there are no intervals; the gaps are large enough not to need them.

### Dragon scale mail is the body armor

Body armor ends as wished dragon scale mail more than anything else: 163 of 367 end-of-game body armors. Before that, about a tenth of ascender games show a mithril-coat (30 of 272 recordings, first kept near turn 2,400, Dlvl 4, XL 5), and a fifth of near-ascender games. The data shows ten swaps from mithril to silver dragon scale mail (five by ascenders) and none the other way, a small count.

The rest of the set is bought, found and wished. The recordings caught speed boots in 37% of ascender games (near-ascenders 26%), a cloak of magic resistance 25% (23%), gauntlets of power 20% (21%), a helm of brilliance 17% (10%) and a shield of reflection 8% (6%). Those are lower bounds: they count games where a screen showed the piece worn. The end-of-game dumplogs give the fuller picture: 75% of ascenders end wearing speed boots against 51%, and 99% have magic resistance against 73%.

One surprise: ascenders wear a shield in only 32% of games, near-ascenders in 38%. At the end 38% of ascenders are fighting with two weapons, against 17%, and a shield rules that out.

### Everyone strips; ascenders read more

Most of the enchanting is late, and the recordings cannot date it: ascender recordings are mostly late-game stretches. What they do show is the habit. In 71 of 116 ascender reads the hero was wearing exactly one piece, and in 11, none. In 107 the hero had taken something off in the 200 turns before. Near-ascenders do the same: take-off before 93 of 104 reads, exactly one piece worn in 59. Of the scrolls whose state was known, 48 of 51 ascender ones were blessed and 34 of 43 near-ascender ones. So stripping and blessing do not separate the groups. The number of scrolls does: the ascender recordings show 116 armor reads in 31 games, a lower bound, and [the marker](#the-marker) is one way to get that many scrolls.

The game picks the piece for you. A scroll goes to your cloak. With no cloak, it goes to the suit, and without that the shirt. Then each of helm, gloves, boots and shield has a one in four chance of taking over. To enchant what you actually want, take off everything else.

### Where the +4 comes from

The rule is that a scroll is safe at +3 or less. Above +3 the piece evaporates unless a roll of one in its enchantment comes up: three times in four at +4. Elven armor and a Wizard's cornuthaum get +5 before that starts.

What the scroll adds depends on the armor and on the scroll. Plain armor at +3 gains one point with an uncursed scroll and one or two with a blessed one. Magical armor (a cloak of magic resistance, speed boots, dragon scale mail) at +3 gains a point from a blessed scroll every time, but from an uncursed one only one time in three. That is a second reason to read blessed. So you read at +3 to reach +4, and that is where ascenders stop: 78 to 88% of their suits, cloaks, gloves and boots sit at exactly +4 and 1 to 5% above it.

Helms and shirts are different: a third are at +5 or more. The likely reason is the plain-armor bonus. Helmets, elven leather helms and shirts are not magical, so a blessed scroll at +2 rolls up to three points and a plain helm can reach +5 in one read. That is a likely reason, not something the data shows.

Weapons are looser. A weapon is safe to read at +5 or lower, so it can reach +6; at +6 or above two scrolls in three destroy it. Ascenders end at +6 on average and 43% are at +7 or more. Artifacts and wished weapons start higher.

Dragon scales are worth a scroll: wear them, take off the cloak, read any non-cursed scroll, and they merge into mail (a blessed scroll adds a point).

A confused read proofs the piece instead of enchanting it (a cursed scroll strips proofing instead). Ascenders proof more: 54 confused reads in 22 games, against 11 in 9 near-ascender games. Do it to the iron you will wear for the rest of the game, before you start enchanting.

### Test cheap armor before you wear it

Of the ascender pieces found on the floor and later worn, 11 of 395 untested ones turned out cursed (3%), against 1 of 117 tested on an altar. Near-ascenders show the same shape: 12 of 382 and 3 of 174. Only pieces that ended up worn are counted, so this understates the risk. Drop it on an altar first, or let the pet walk over it: a pet avoids stepping on a cursed object, and when it does you see "steps reluctantly onto". In 28 such ascender episodes (83 for near-ascenders) none of the pieces was worn afterward. The absence of the message proves less than its presence. To uncurse armor you have, see [Holy water](#holy-water).

Ascenders buy little armor: 9% of their purchases, 53 pieces in 34 games, median price 67 zorkmids, mostly cheap boots and cloaks on Dlvl 4, and only 14 of the 53 were kept. They sell far more (169 pieces: orcish helms, iron shoes, dwarvish cloaks out of the Mines). A try-on is normal. Of 3,182 put-ons recorded for both groups, 918 were off again inside 300 turns. The pieces tried most and not kept were water walking boots (55) and speed boots (52).

### What to do

Strip to the one piece you are enchanting. Read at +3, never above, and read blessed. Put your first wish into dragon scale mail ([Wishes and genocide](#wishes-and-genocide)). Keep the cloak of magic resistance as the outer layer, and take it off when you read.
