## Food, corpses and cures

<!-- audit
2026-12-27 new chapter. Sources and checks:
- Kit timing: data/kitmile-summary.md (Kaplan-Meier first turn among ascender games recorded from the start, conditional on ever having the item): unicorn horn median 8,482 (quartiles 6,174 to 11,141; near-ascenders 8,351; 134 games at risk, 56 events), lizard corpse 7,356 (5,094 to 10,719; near 8,321; 58 events), stethoscope 11,034 (4,311 to 15,564; near 7,570; 40 events; Healer starts excluded from timing, kept in the share), eat a giant 21,060 (14,759 to 27,539; near 23,735; 19 events). Shares at the end: unicorn horn 99% of ascenders (dumplog end state), stethoscope 54% (Healers start with one), lizard corpse carried at the end 62% (237 of 383) against 55% of near-ascenders (312 of 571) (data/petsfood-dumplog.json); lizards are eaten or lost, so this undercounts. Eating a giant has no end-state trace; the 70% share is the recording-based figure in kitmile-summary. No timing contrast with near-ascenders on any of the four rows (the confidence intervals overlap), so the text states no difference.
- Weak per Hungry: data/petsfood-analysis.json (hunger), tools/brief_fig_hunger.py -> data/hunger-weak.json, brief/figures/hunger-weak.svg. Weak messages divided by Hungry messages, pooled over recorded pieces in each turn band (tools/petsfood_scan.py reads "You are beginning to feel hungry/weak" and the role variants from replayed screens). Others = near-ascenders + ordinary games pooled. Ascenders to turn 30,000: 89 Weak of 869 Hungry (10%); others 2,003 of 6,318 (32%). Per band the ascender cells come from 12 to 16 accounts before turn 30,000 (ascender recordings before turn 15,000 are few), so the bands are shown as a pattern, not as separate claims. After 30,000: 15% against 25% (64 ascender accounts, 37 with at least one Weak); the ordinary share there is 3 accounts and the near-ascenders carry it. First Hungry median in recordings from the start: 737 (ascenders), 820 (near), 931 (ordinary), data/petsfood-summary.md. Faint messages: 12 in 1,836 late ascender Hungry spells; 0 to 9% of ascender accounts ever faint in a band before 30k against 9 to 28%. Prayer when Weak: 2% of ascender prayers against 13% (data/early-summary.md), left to the prayer chapter.
- Food at the end: data/petsfood-dumplog.json, 383 ascender and 571 near-ascender dumplogs: lembas 99 (26%) against 38 (7%), K-ration 92 (24%) against 53 (9%), food ration 64 (17%) against 137 (24%), tin 41 (11%) against 68 (12%), any food 88% against 78%. Corpse meals: 91% of the ascender accounts in the 30k+ recordings still eat one (petsfood-summary section 3). First corpse eaten (recordings from the start): newt 9, lichen 7, jackal 5 of 31 ascender games (petsfood-analysis first_corpse). Most-eaten corpse by ascenders in turns 0 to 15,000: lichen 596 meals, then newt 90, rothe 84, gnome 78, floating eye 58 (data/early-summary.md).
- Wraith corpses are eaten in 17% of the ascender games observed (near 12%, ordinary 2%), 178 meals by 37 accounts; giants 8 to 15 accounts per species (petsfood-summary section 3). Telepathy at the end: 96% of ascenders, 93% of near-ascenders (data/kitskills-tables.md); the first telepathy comes from a floating eye in 24 of 27 ascender games where the corpse is known (data/kitskills-summary.md), median turn 4,259 in recordings from the start.
- Not measured: how often a given corpse was dangerous to eat, tinning (no detector), strength gains from giants (the "You feel strong!" message is not in any scan). The old opening-chapter sentence on food (brief/old/02-opening.md) is replaced by the Weak figure and the end-of-game food table: "corpses early" holds (newt, lichen, jackal first), "lembas and K-rations later" holds at the end of the game (26% and 24% against 7% and 9%), "rarely let Hungry turn into Weak" holds to turn 30,000 only.
- C source (5.0 eat.c): hunger states newuhs h > 1000 satiated, > 150 not hungry, > 50 Hungry, > 0 Weak, else Fainting (line 3369); start nutrition 900 (u_init), so Hungry near turn 750. Corpse age: eatcorpse rotted = (moves - age) / (10 + rn2(20)), +2 cursed, -2 blessed (line 1887); tainted and deadly when rotted > 5 (line 1895), sick time rn1(10,10) turns (1909); mildly ill when rotted > 5, or > 3 four times in five (1939); so a corpse under 30 turns old is always safe and one of 60 or more can already be tainted. nonrotting_corpse: lizard, lichen, acid blob, the Riders (line 58). Non-corpse food older than 30 turns (50 if blessed), or cursed, is rotten one time in seven, except lembas and cram (lines 3028 to 3031, nonrotting_food line 65). Giants: corpse_intrinsic (line 1337): strength is the only candidate for stone and hill giants and is taken half the time (line 1360); fire, frost and storm giants also offer their resistance; gainstr adds 1 (three times in four) or d6 below 18 (attrib.c line 203). Wraith: pluslvl (line 1142). Cockatrice and chickatrice: cprefx flesh_petrifies, instant stoning unless resistant (line 795); also from a tin (line 1611). Green slime: Slimed in 10 turns (line 851). Human werecreatures: lycanthropy (lines 1143 to 1152). Dogs and cats: aggravate monster (line 811). Death, Pestilence, Famine: instant death (line 829). Acidic corpses: rnd(15) damage unless acid resistant, and cure delayed stoning (lines 1923, 3941); lizard corpse cures stoning, and cuts stun and confusion to 2 turns (lines 827, 1237). Floating eye: telepathy chance 1 in 1 (should_givit line 981: mlevel > rn2(1)).
- Unicorn horn (apply.c use_unicorn_horn line 2259): fixes sickness, blindness, hallucination, vomiting, confusion, stun and deafness (not lost attributes in 5.0); the number fixed is rn2(d(2,2)) uncursed (0 in 35%, 1 in 35%, 2 in 23%, 3 in 6%) and rn2(d(2,4)) blessed, the table in the source comment (line 2336); a cursed horn inflicts one of those troubles (lines 2266 to 2301). Stethoscope (apply.c use_stethoscope line 318): the first use in a turn takes no time (stethoscope_seq, line 340); shows a monster's status line or yours, and finds secret doors by a hollow sound (line 311).
- Tins: tin_variety and make_tin (lines 1443 to 1510): a tin never goes tainted; a cursed tin is always rotten, and homemade tins go bad one time in seven unless blessed; tins of lizard and lichen cannot be rotten.
2026-12-27 groups: the giant sentence said ascenders eat one around turn 21,000 "about when near-ascenders do". The timing is no contrast (21,060, 14,759 to 27,539 against 23,735, overlapping intervals; Kaplan-Meier medians cannot be pooled across groups), so the comparison clause is dropped. The share is a real contrast, not pooled: well-covered recordings give 16 of 20 (cov50) and 10 of 14 (cov80) ascender games against 11 of 45 and 7 of 25 near-ascender games (data/kitmile-summary.json, giant), so "seven in ten" stays ascender-only.
-->

Ascenders do not eat better than other players in any obvious way. What separates them is that they rarely let hunger get past Hungry.

### Eat before Weakness {#hungry-and-weak}

With 900 nutrition at the start and about one spent per turn, you can expect to be Hungry around turn 750. That leaves about a hundred turns until Weak. In the first 30,000 turns, ascenders let one bout of hunger in ten get that far. Other players let one in three.

{{figure:hunger-weak}}

*Share of Hungry spells that run on into Weak, by turn band.*

If you’re Weak and out of food, check [when you last prayed](#prayer-and-elbereth) before you count on divine help.

<!-- 2026-12-29 K-ration (objects.h FOOD: prob 0, delay 1, weight 10, nutrition 400; apples, candy bar, C-ration 300 etc. also delay 1; food ration delay 5, lembas 2; makemon.c m_initinv: soldiers get a K-ration with chance 1/3 and C-ration 1/2). mkmaze.c also lists K-/C-rations among items it can deliver by special arrival: not described in prose. -->

### Carry lembas or K-rations {#what-they-carry}

More than half of winners finish with lembas and just over half with K-rations. About a quarter keep each kind outside the bag. A lembas wafer feeds as well as a food ration (800 nutrition) at a quarter of the weight, and lembas and cram never go rotten. A K-ration is 400 nutrition in a single turn, the most any food gives that fast (a food ration takes five turns, lembas two), at weight 10. When winners have K-rations outside the bag, the usual stack is three. One soldier in three carries a K-ration. Fort Ludios and the Castle barracks are real ration farms: they supply well over half of what ascenders pick up from dead soldiers.

<!-- 2026-12-30 data/soldier-summary.md (tools/soldier_scan.py; 463 strong games, 279 ordinary): ascender K-/C-ration pickups after soldier kills 58% at Ludios or the Castle, 13% Gehennom, 17% elsewhere. Strong players do not seek soldiers out beyond those fixed garrisons (barracks entered in the main dungeon in 4% of strong games). -->

### Eat corpses within 30 turns {#corpses}

Freshness will not save you from poison or petrification. For an otherwise safe corpse, eat within 30 turns of the kill. By about 60 turns it can be tainted. The resulting food poisoning kills in 10 to 19 turns. [Apply a non-cursed unicorn horn](#cures) at once. Lizards, lichens and acid blobs never rot. Never eat cockatrices (stoned on the first bite), green slime, werecreatures in human form, or dogs and cats.

The corpses ascenders eat on purpose:

- Floating eye, for telepathy. Eat one, then put on a blindfold. You can sense monsters with minds all over the level, even through walls. Take it off and the effect goes away until you’re blind again.
- Quivering blob for poison resistance, fire ant for fire, winter wolf for cold. You may need several meals.
- Giants, for strength. About half of stone and hill giant corpses give a point or more. Seven in ten ascenders eat one, typically around turn 21,000.
- Wraiths, for a level. Ascenders eat them in 17% of their games, against 2% of ordinary games.
- Lizard, when stunned or confused: it cuts either to 2 turns.

Monks lose a point of alignment for every meat meal ("You feel guilty."). Strong Monks pay it for the floating eye and the wraith: 38% of their games show the message, usually three times.

<!-- 2026-12-30 data/luckevents-summary.md (tools/luckevents_scan.py): Monk "You feel guilty." = adjalign(-1) in eat.c violated_vegetarian, an alignment cost not a Luck cost; 9 of 24 strong Monk games (38%), median 3 times among those; ordinary 1 of 10 (10%), 5 of 23 (22%) with capped accounts, intervals overlap, so no claim that strong Monks differ. The strong ones eat floating eye and wraith corpses on purpose. -->

### Cure sickness with a unicorn horn {#cures}

**Apply a non-cursed unicorn horn with `a`. Check what’s still wrong.** One use can cure blindness and leave you sick. If you’re still sick, try again immediately. An uncursed horn cures nothing about a third of the time, a blessed one about a quarter. A cursed horn can make you worse.

The horn can also clear hallucination, vomiting, confusion, stun and deafness. Of 383 winners, 381 finished with a horn outside the bag. A blessed horn turned up in 93% of winners’ packs, against 58% of near-ascenders’.

**Keep a lizard corpse handy.** If a cockatrice starts turning you to stone, eat the lizard at once. A lizard corpse never rots. Nearly nine winners in ten finished with one. Two thirds of those who kept one outside the bag had a spare inside.

**Try a stethoscope before you swing.** Apply it with `a` and give the direction of an adjacent monster to see its HP and AC. Use `.` to check yourself. The first use each turn is free. Healers start with one.

Strong players use a stethoscope twelve times as often per fight. They make three quarters of their checks in the first three turns. Ordinary players make just over a third that early.

<!-- 2026-12-27 revision: Safety and sequence review against NetHack 5.0. See data/field-notes.md for source checks. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: include/display.h tp_sensemon, youprop.h, monsters.h, eat.c corpse_intrinsic. Blind telepathy and elemental resistances. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: include/monsters.h quivering blob, eat.c givit. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: tools/kit_access.py, 383 ascended and 571 near-ascended final inventories, including container contents. Lizard 331 total, 237 loose, 156 both. Horn 381 loose, blessed anywhere 357 vs 330. Lembas 221 total, K-rations 200. data/combat-actions-summary.md §§2–3, 4.36 vs 0.37 per 100 episodes, 76% vs 36% in first three turns, 2317 vs 136 checks. -->
