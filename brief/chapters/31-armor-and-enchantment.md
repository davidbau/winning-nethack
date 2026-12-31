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
2026-12-26 rewritten for readers: cut from visible text: sample sizes, recording counts, strip-habit and read counts, slot-by-slot shares, buy/sell counts, put-on counts. Dropped the 43% at +7 weapon figure from visible text and the "likely reason" hedges.. Heading ids unchanged.
2026-12-26 v2 rerun (native-size tty + curses; data/v2/armor-summary.md, armorbuy-summary.md; the end-of-game slot tables and the figure are dumplog based and unchanged): CAVEAT on reads: enchant armor reads seen, ascenders 116 in 31 games -> 721 in 78 games (261 games with snapshots, median 64 snapshots per game against 30), near 403 in 91; more than half of the ascender reads come from four accounts (Prowler 195, antsy 97) and curses pieces repeat message lines, so read counts are upper bounds and are no longer quoted or used for 'ascenders read more' beyond the direction (reads per game still higher). Confused (proofing) reads 54 in 22 games vs 11 in 9 -> 132 in 36 vs 73 in 17 (count gap 5x -> 1.8x): visible 'Ascenders do it more' dropped. Armor-purchase CAVEAT: bought pieces 53 in 34 games, 14 kept, 169 sold -> 183 in 51 games, 22 kept, 268 sold (near 426 / 61 / 551); the rise is bag buy-back loops and shop-trading accounts (Lemni, Katti, Prowler; three accounts hold a third), not typical play, so the visible text keeps no purchase counts and the 'cheap boots and cloaks on Dlvl 4' detail (median Dlvl 4, price 67 from the old run) is dropped. 'Steps reluctantly onto': 28 episodes with 0 worn afterward -> 70 dungeon episodes with 2 worn afterward: sentence 'none of those pieces was worn afterward' dropped. Cursed among worn pieces with a recorded pickup: untested 11/395 -> 11/506 (ascender), 12/382 -> 16/509 (near); altar-tested 1/117 -> 2/254 (asc), 3/174 -> 7/265 (near); 'about 3% against about 1%' -> 2% against 1% for ascenders and 3% against 3% for near, so the altar advantage is not visible among near-ascenders: the comparison is dropped. Matched-by-depth ench_armor_read ratio 1.34 (0.55-3.6) -> 1.59 (1.19-2.16). Mithril to silver dragon scale mail swaps 10 / 0 unchanged.
-->

{{figure:armor-ladder}}

*Ascenders finish with most pieces at +4, near-ascenders with most below it.*

You are wearing mithril over a Hawaiian shirt. Which piece deserves your first scroll of enchant armor?

<!-- 2026-12-28 Tourist shirts: end-of-game dumplog worn lines of the 44 Tourist ascensions with a dumplog (xlog role Tou, version 5.0): 35 wear a Hawaiian shirt (80%), 41 wear a Hawaiian or T-shirt, 40 of those 41 at +4 or better (91% of 44 ascenders). Hawaiian at the end is taken to be the starting shirt (Tourists start with one; found ones are rare). Other roles' ascenders end in a Hawaiian shirt in 230 of 364 games (63%) and a T-shirt in 97 (27%), so a Hawaiian shirt at the end does not prove it was the starting one; 34 of the 35 Tourist Hawaiian shirts are +4 or better, 30 shown blessed. 23 Tourist near-ascenders: 17 in a Hawaiian shirt, 14 at +4 or better. -->

### The case for the shirt {#dragon-scale-mail-is-the-body-armor}

Every other piece of starting armor gets replaced sooner or later: leather gives way to mithril, and mithril to dragon scales. A Tourist's Hawaiian shirt is never replaced, because it can be worn underneath any other armor. Most Tourists ascend in a Hawaiian shirt at +4 or better.

**Enchant the shirt.** Each +1 lowers your AC by one, just as it would on the mail. A T-shirt works just as well.

The scroll picks a piece you’re wearing. It can’t reach the shirt under your mithril, and even with the mithril off it might pick your boots. Get somewhere safe, strip down to the shirt and read the scroll.

Of 54 scrolls winners read on body armor, 53 went to dragon scale mail. The exception? Cursed banded mail. The scroll let the wearer take it off.

A +4 helm of brilliance gives you four points of Intelligence **and** four of Wisdom while you wear it, up to 25 in each. Gauntlets of dexterity do the same for Dexterity. Speed boots and a cloak of magic resistance are good early investments too.

<!-- 2026-12-28 armor that ends up enchanted: tools/brief_fig_armor_enchanted.py reads data/armor-worn-lines.txt (end-of-game worn lines from 1,001 dumplogs, 408 of the 410 ascensions on the server list on 2026-12-28 plus near-ascenders) and data/armor-ledger.json (worn pieces seen in recordings); 1,139 games, data/armor-enchanted.json. Per game and armor type: worn = in the end inventory or a kept piece in the ledger; enchanted = +2 or better at the end or at last sight, or seen rising in one wearing. A +1 test would count found armor (about one piece in ten is generated enchanted). Types with 15+ games and 25%+ enchanted are drawn (4+ before 2026-12-28 evening; dropped for thin evidence: dented pot, banded mail). Shuffled appearances (padded gloves, fencing gloves, combat boots, hiking, snow, mud, buckled and riding boots, plumed, etched, crested and visored helmets, old and riding gloves) are dropped; fixed unidentified names are merged (leather hat to elven leather helm, hard shoes to iron shoes, jackboots to high boots, iron skull cap to orcish helm, hard hat to dwarvish iron helm, walking shoes to low boots). The ledger lumps both mithril coats, so mithril comes from dumplogs only. Games with a ledger and no dumplog, and dumplog games with no ledger, each contribute what they have. Below the line (4+ games): kicking boots 24%, helmet 22%, leather armor 21%, dwarvish mithril-coat 15%, iron shoes 11%. Dented pot (6 games) is a real helm. -->

### Armor that strong players enchant

::: print-only
{{figure:armor-enchanted}}

*Share of games in which each piece ended at +2 or better, among strong players who wore it.*
:::

{{html:armor-enchanted}}


Players enchant the armor they know they will keep. That is why the T-shirt and the Hawaiian shirt share the top of the chart with silver and gray dragon scale mail. The other reason is armor whose plus turns into attributes. Each point on a helm of brilliance or gauntlets of dexterity is a point of Intelligence and Wisdom, or of Dexterity, so both end up enchanted about 90% of the time.


### How strong players reach +4

**At +3, read a blessed scroll. At +4, stop.** Reading again at +4 destroys the piece three times in four. Elven armor and a Wizard’s cornuthaum are safe to enchant starting as high as +5.

Why bless it? At +3 a pair of speed boots has only one chance in three of gaining a point from an uncursed scroll. A blessed scroll takes it to +4 every time. That’s true of most magical armor, including dragon scale mail.

Plain armor gets a bonus. A blessed scroll can take a +2 shirt straight to +5. That’s how you get past +4 without risking the shirt.

For [weapons](#the-weapon) the last safe starting point is +5.

Wear dragon scales alone and read a non-cursed scroll of enchant armor to turn them into mail. A blessed scroll adds a point too.

To rustproof armor, read a non-cursed scroll of enchant armor while confused, or a cursed scroll of destroy armor while confused. The game picks one worn piece at random, so take off everything else first if you care which one it is.

<!-- 2026-12-29 read.c seffect_enchant_armor (confused: new_erodeproof = !scursed) and seffect_destroy_armor (confused: new_erodeproof = scursed), both on otmp = some_armor(): outermost of cloak/body armor/shirt, each of helmet, gloves, boots, shield replaces it 1 time in 4 (do_wear.c some_armor). A non-cursed destroy armor or a cursed enchant armor, read confused, removes the protection. -->

### Test cheap armor before you wear it

<!-- 2026-12-29 replaced 'About 2 to 3% of untested pieces ... turned out cursed': that figure (11 of 506, 16 of 509) counted only pieces whose curse had already shown in the log. mkobj.c: about 15.6% of random armor generated cursed (12.3% ordinary types, about 90% fumble boots, levitation boots, gauntlets of fumbling, helm of opposite alignment); random boots 27%; 74% of cursed pieces also have a minus sign. Untested pieces showed a minus on 3.0% (ascenders) and 5.5% (near-ascenders): data/ybccheck-items.md. The agent figure of about 10% (173 of 1,735) sits between. -->
About one piece of armor in six is cursed. For unidentified boots the odds are one in four. Drop the piece on an altar or watch your pet walk over it. “Steps reluctantly” warns of a curse.

**Leave your armor on.** An uncursed scroll of remove curse frees everything you’re wearing. Strong players used remove curse 429 times. Only ten times had they taken off three or more pieces in the previous 20 turns.

<!-- 2026-12-29 data/uncurse-summary.md (tools/uncurse_scan.py; 463 strong games, 298 ordinary): remove curse read in 33% of strong games vs 7%; scroll dipped to bless first 11%; armor dipped for uncurse 3% vs 2%, to bless 7%; take-off within 20 turns of a read 9% of reads, AC under 10 at 428 of 429 unconfused strong reads; first cure after a curse was found: 18 plain read, 14 holy water dip, 6 prayer, 4 blessed-first read. read.c seffect_remove_curse: uncursed scroll uncurses worn and wielded items, blessed the whole pack. -->

<!-- 2026-12-27 revision: New dip, request and equipment signals supersede the old grouped target counts. See data/field-notes.md. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: do_wear.c some_armor and find_ac, read.c seffect_enchant_armor. Covered shirts cannot be selected. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: data/uncurse-summary.md §3. 10/429 unconfused noncursed reads with at least three take-off messages in the preceding 20 turns. An earlier dip need not have blessed this scroll. -->
