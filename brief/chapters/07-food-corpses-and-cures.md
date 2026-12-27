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
-->

Ascenders do not eat better than other players in any obvious way. What separates them is that they rarely let hunger get past Hungry.

### Hungry and Weak

You start with 900 nutrition and burn about one a turn, so Hungry shows up near turn 750 whether you are a strong player or not. Weak is about a hundred turns after that. Up to turn 30,000, about one Hungry spell in ten runs on to Weak for an ascender, against about one in three for everyone else.

{{figure:hunger-weak}}

*Share of Hungry spells that run on into Weak, by turn band.*

After turn 30,000 the gap narrows: ascenders let about one spell in seven run on to Weak. When Weak does arrive, a prayer fixes it (see [prayer and Elbereth](#prayer-and-elbereth)).

### What they carry

Early on, ascenders eat what they kill: newts, lichens and jackals are the first corpses. They keep eating corpses to the end of the game. Lichen corpses never rot, so they are safe to carry.

At the end of the game, 26% of ascenders are carrying lembas and 24% K-rations, against 7% and 9% of near-ascenders. Food rations are less common (17% against 24%). A lembas wafer feeds as well as a food ration (800 nutrition) at a quarter of the weight, and lembas and cram never go rotten. Other food older than 30 turns goes rotten one time in seven, for everyone.

### Corpses

Fresh is safe: a corpse under 30 turns old is always fine. By about 60 turns it can be tainted, which kills in 10 to 19 turns unless a unicorn horn, prayer or holy water cures it. Lizards, lichens and acid blobs never rot. Do not eat cockatrices (stoned on the first bite, also from a tin), green slime (slimed in 10 turns), the human form of a werecreature (you catch lycanthropy), or dogs and cats (permanent aggravate monster).

The corpses ascenders eat on purpose:

- Floating eye, for telepathy. It is always granted, and 96% of ascenders end with it. Kill it from a distance, or blind, first.
- Giants, for strength. About half of stone and hill giant corpses give a point or more; fire, frost and storm giants may give their resistance instead. Seven in ten ascenders eat one, typically around turn 21,000, about when near-ascenders do.
- Wraiths, for a level. Ascenders eat them in 17% of their games, against 2% of ordinary games.
- Lizard, when stunned or confused: it cuts either to 2 turns.

### Cures

A unicorn horn is the one cure everybody has: 99% of ascenders end with one, picked up around turn 8,500 like the near-ascenders. Applied, it clears sickness, blindness, hallucination, vomiting, confusion, stun and deafness, but an uncursed horn clears nothing about a third of the time, and a cursed one gives you one of these. Apply it again.

A lizard corpse (around turn 7,400) cures stoning once it has started (from a cockatrice's hissing, say). It never rots. Six in ten ascenders still carry one at the end.

A stethoscope (around turn 11,000; Healers start with one) shows a monster's hit points and armor class and your own status, and the first use each turn is free. Applied toward a wall, it reveals a secret door by its hollow sound.
