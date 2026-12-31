## Potions and polypiling {#polypiling-and-the-other-pipelines}

<!-- audit
2026-12-26 second pass (zap.c obj_shudders, do_osshock, create_polymon, bhito; uhitm.c mhitm_ad_heal; exper.c): shudder odds per zap: wands 1/3, cursed 1/3, blessed 1/12, otherwise 1/8, and for a stack of more than 4 the odds are halved by integer division (cursed 3/2 = 1, so a cursed stack of 5+ is always destroyed; uncursed 1/4, blessed 1/6). Golems: each object destroyed has a 1 in (Luck + 45) chance to set the pile's golem material (do_osshock); after the zap create_polymon makes a golem of that material from what is left, unless only one object remains (iron golem for iron, metal, mithril; stone or clay for copper, silver, gems, minerals; flesh for food; wood, leather, rope, gold, glass, paper, straw otherwise; bone gives a skeleton) and polyuse eats matching pile objects. Nurse: no wielded weapon or weptool, no armor at all; each hit heals rnd(7) and cures sickness; one hit in 7 adds a point of maximum HP while maximum HP is below 5*XL + d(2*XL,10), and then one in 13 she leaves; one hit in 33 she teleports away and flees. A non-weapon item in hand (not a weapon or weptool) does not stop it. Trolls: revive 1/37 per turn for 50 turns (about 74% if not eaten, tinned or iced); exper.c halves the experience for revived or cloned monsters beyond the 20th kill of the kind, then further. Wand of polymorph at the Castle: the 26-pickup count is a pickup list for the whole level (late1-summary.md), not use, so it is dropped. The outline's '203 of 383 carry a wand of polymorph at the end' is in no data file; the dumplog end-state table (data/rolegroups-summary.md section 6, 318 and 358 dumplogs) gives 49% (38-59) of ascenders and 46% (40-50) of near-ascenders carrying one, no difference, and that replaces it. Holy water paragraph shortened to a link: early-water advice is mechanical (blesses scrolls, uncurses armor); near-ascenders make theirs earlier (4,600 against 6,800) and the depth-matched batches ratio is 2.8 (0.3 to 8.9). Pipeline dates (dilution median 36,189 / XL 15, wraith 46,243) are dropped: ascender recordings are mostly late-game pieces, so they date the recordings. The 'loose reading' polypile timing (16,100) is dropped from text and figure: about half its hits were real. Ratio note: the 7.2 for marker-writing runs counts games with a run of four or more writes in short gaps; the marker chapter's 3.2 is writes per turn at matched depth; different measures. Elbereth: 32 against 62 games; ascender recordings are few and one ascender account supplies most of the screen-counted engravings (data/elb2-summary.md), so the 0.5 rests on few players, and near-ascenders are in more trouble by design.
2026-12-26 numbers: data/firsts-summary.md (first times from recordings that start by turn 300, lower bounds on how often; holy water ascenders median 6,800, IQR 3,900-11,800, Dlvl 5, XL 8, n=27, near 4,600 n=48; polypile hard evidence (the shudder message only) ascenders 22,400, Dlvl 10, XL 12, n=9; union reading ascenders 16,100 IQR 10,200-19,600, n=13, near 10,600, n=17; share of well-covered games (50%+ of turns recorded) with the event: polypile hard 12 of 32 / 7 of 63, loose 16 of 32 / 12 of 63; the loose reading is about 55% precise (242 of 437 drop-zaps confirmed), so only the hard row is used for timing).
data/xlogfile.nh500 cohort (same definitions as the Sokoban chapter): conduct token "polyless" absent = at least one object polymorphed by a wand or spell zap or by a dip into a potion of polymorph (zap.c 2198, potion.c 2476; topten.c 594): 280 of 335 ascenders (84%), 274 of 607 near-ascenders (45%).
data/pipelines-summary.md (games of 1,000+ observed turns: 214 ascender, 308 near): dilute 57/60 games, ratio 1.7 (0.9 to 3.1); blank scrolls 17/6, 3.7 (1.1 to 21.6); holy-water batches 15/11, 2.8 (0.3 to 8.9); protection 7/12, 0.8 (0.1 to 2.9); sacrifice 42/55, 0.9 (0.3 to 2.9); wraith 13/8, 1.0 (0.3 to 4.2); troll 14/11, 1.2 (0.3 to 4.1); marker 32/8, 7.2 (2.9 to 19.4); charging loop 5/0; Elbereth 32/62, 0.5 (0.3 to 0.9). Run medians: dilute turn 36,189 (XL 15) against 8,551 (XL 9); wraith 46,243 (XL 18). data/extras-farms.json: nurse dancing 40 ascender episodes in 7 accounts (turns 33,869 to 56,650) and 17 near in 7. 2026-12-26 checked in upstream src:
- zap.c bhito: a polymorph zap on an object does nothing if it is unpolyable (wand, spellbook or potion of polymorph, amulet of unchanging, the Amulet, Bell, Candelabrum, Book, a Rider corpse) or resists (obj_resists: 5% of ordinary objects, 95% of artifacts). It counts toward the conduct before the shudder roll. Zapping an immediate-type wand up or down hits the pile on your square (weffects, zap_updown, bhitpile); with no direction (self) it polymorphs you (zapyourself, polyself).
- obj_shudders: destroyed outright with chance 1/3 for wands and cursed objects, 1/12 blessed, 1/8 otherwise; the odds are halved (twice the chance) for a stack over 4. One message after the zap: "You feel shuddering vibrations." do_osshock destroys part of a stack and may leave a golem (poly_zapped).
- poly_obj: new object is a random one of the same class (three tries to match the magic or non-magic status of the old); quantity, blessed/cursed state and, for wands, weapons and armor, the enchantment or charges carry over; wands never become wishing or polymorph and their recharge count may go up; potions never become polymorph.
- trap.c water_damage / potion.c: a potion dipped in a fountain or uncursed water is diluted; a diluted one becomes uncursed water; dipping into holy water blesses a non-blessed item or uncurses a cursed one (not both). pray.c: on a co-aligned altar a successful prayer blesses water lying on it (water_prayer(TRUE)); on a cross-aligned altar the same prayer curses the water and calls gods_upset (Luck -3, prayer timeout up, god angry).
- eat.c: wraith corpse gives pluslvl. hack.h/mkobj.c: troll corpses revive with chance 1/37 per turn for 50 turns, about 75%.
- uhitm.c mhitm_ad_heal: a nurse heals only if you wield nothing weapon-like and wear no armor; each hit heals d7; one in seven adds a point of maximum HP while it is under 5*XL + 2*XL d10; then one in 13 the nurse leaves.
Left out: wand of polymorph at the end; polymorph traps (they do not polymorph objects); pudding farming (1 ascender game); item yields per pile (not in the data).
2026-12-26 polypile: data/polypile2-summary.md: the old 84% is the polyless conduct (upper bound); deliberate pile zaps about 50% of ascenders (range 35-70), first pile zap median 20,200, median 23 stacks, 3 zaps per game.
2026-12-26 rewritten for readers: cut sample sizes, group ratios, recording caveats and death tables from the visible text; kept in the audit above.
2026-12-26 v2 rerun (native-size, dd; games with 1,000+ observed turns 214 / 308 -> 231 / 323, counts of games with a run are upper bounds because curses pieces repeat lines; tty-only in brackets): first pile zap by hard evidence 22,400 (Dlvl 10, XL 12, 9 games) -> 20,228 (tty 17,316; Dlvl 5, XL 13, n 10; IQR 15,122 to 31,606), union 16,458; 12 of 32 / 7 of 63 -> 11 of 20 / 7 of 45 well-covered games. Near-ascender hard-evidence median 37,514 -> 18,355 and union 10,627 -> 4,730 (thin-recording artefact): any 'near-ascenders polypile later' claim is dropped (none was in the visible text); figure shows no near bar. Run counts (asc of 231 / near of 323): marker 32/8 -> 42/9 ratio 7.5 (3.99-15.95); blank 17/6 -> 22/9, 3.22; dilute 57/60 -> 77/73, 1.56 (0.98-2.57); holy water 15/11 -> 14/6, 3.45 (0.83-10.5; tty 5.16, 12 vs 5), interval includes 1 so holy water is dropped from the 'about as much' list (it is not claimed either way); altar 42/55 -> 47/49, 0.81; troll 14/11 -> 18/19, 1.06; wraith 13/8 -> 15/11, 0.96; protection 7/12 -> 16/22, 0.89; Elbereth clusters 32/62 -> 55/72, ratio 0.48 (0.3-0.9) -> 0.63 (0.35-1.14): includes 1, so the visible sentence 'they engrave Elbereth less often, partly because they are in less trouble' is deleted and nothing replaces it; figure note about the Elbereth gap removed. Marker first scroll 9,900 -> 12,233, holy water first made 6,800 -> 6,257 (n 45, tty 4,458); figure panel C updated. Nurse episodes 40 of 57 -> 40 of 66 (near increase is curses re-emission; tty 40 / 17); near unicorn-gift games 8 -> 26 and werebeast-summon games 12 -> 27 are probably re-emission (tty 19 and 13); pudding farm 1 -> 0. None of those counts is in the visible text. Pile size ('20 or more stacks') and repeat counts are from the polypile scan and were not rerun.
-->

{{figure:pipelines}}

*About half of winners deliberately polymorphed piles of objects.*

Before you dump the contents of your chest on the floor, sort out the things you can turn into something better without a wand.

### Drink full healing when hurt; keep a bottle outside the bag {#healing-at-camp}

By the time Nowis got back to the Castle, she was a level 29 Tourist. Her Amulet of Yendor was named “rodney.” At her chest, with “Elbereth” burned into the floor, she sorted her potions. A blessed potion of extra healing took her from 297/297 to 302/302. Two blessed full healings took her to 310/310, then 318/318. The three she packed joined five more in her bag.

A blessed potion of full healing can restore up to 400 HP. Drink it at full health and you get eight more points to live on. Wait until you’re hurt and you can get both.

On the Astral Plane, fighting Death and Famine, she watched her maximum fall from 366 to 231. At 48/231, one drink gave her back 183 lost points, eight new ones and her sight. Three turns later she was down to 55. She drank again, killed Famine and drank a third time.

At The Lady’s high altar she tried to drink again.

> You don't have anything to drink.

She still had two blessed potions of full healing. Both were in her bag. She offered the Amulet and ascended.

Nowis had company. Of the 271 winners who finished with full healing, 170 had every bottle in a bag.

**Keep a rescue bottle outside the bag.** When you need it, you may have only one turn. If the healing would take you past your maximum, extra healing raises it by two points uncursed or five blessed. Full healing buys four or eight.

{{field:potion}}

### Mix potions before you dilute them {#before-you-dilute-a-potion}

Use `#dip` and choose the potions in the order shown. Winners made these two mixes most often.

| Dip this | Into this | On success |
|---|---|---|
| healing | speed | extra healing |
| extra healing | gain energy | full healing |

**Mixing can explode.** Check both potions first. A cursed stack dipped into another kind will explode even with the right recipe. For these mixes the usual risk with uncursed ingredients is one in ten. Work at full health and set aside your emergency supply. Large stacks can split. Bless the result afterward.

Save gain ability for a [holy water dip](#holy-water). Uncursed, it can raise one attribute. Blessed, it tries all six. If you need plain water, spare fruit juice and invisibility are common choices for dilution.

### How a polypile works

Drop what you want to change on the floor, stand on it, and zap a wand of polymorph downward. Choose `>` for the pile. Choose `.` and you’re aiming at yourself.

A ring can become another ring, a wand another wand. You can’t get a wand of wishing or polymorph this way. Blessing and curse carry over, but a stack can shrink to one. Most ordinary items have a one in twenty chance of resisting the change.

“You feel shuddering vibrations” means something was destroyed. The risk per stack is one in twelve blessed, one in eight uncursed and one in three cursed. Wands start at one in three whatever their blessing. A stack of five or more is even riskier.

- uncurse the pile first
- keep stacks to four or fewer
- put in nothing you could not stand to lose, and no artifacts
- check the results between zaps

Do not polypile in Sokoban: polymorphing a boulder costs Luck.

Metal and heavy piles carry a risk the message does not mention. Each object lost has about a one in 45 chance of setting a golem material for the pile. A golem of that material then rises from what is left, if more than one object remains: an iron golem from iron, metal or mithril, stone or clay golems from gems and minerals, and so on. The golem appears on or beside your square. Keep clear of other monsters while you zap and leave room to retreat.

{{scene:polypile}}

### Set aside what you want before you zap {#marker-blank-paper-elbereth}

Just before sorting out her healing potions, Nowis dropped potions of hallucination and paralysis on neighboring squares. After the zap she picked up gain energy and blessed it.

Set aside your [blank paper](#the-marker) and the spellbooks you mean to reread. Leave the spare rings, amulets, wands and books in the pile for the zap. Pick out what you want before the next zap.

### Wraiths and nurses make you stronger {#holy-water-wraiths-trolls-and-nurses}

**Wraiths.** Eat the corpse for an experience level.

**Nurse dancing.** With no weapon or weapon-tool in hand and no armor at all, a nurse's hit heals you and now and then raises your maximum HP, until you reach the limit for your level. She can leave: one raise in thirteen sends her away, and one hit in 33 she teleports off.

<!-- 2026-12-28 giants replace trolls: data/kitmile-summary.md (eat a giant: 70% of ascenders, median 21,060, quartiles 14,759 to 27,539), data/petsfood-summary.md (giants by 8 to 15 accounts per species), 15-food chapter audit for the half-give-a-point figure. Troll revival farming dropped: 14 of 214 ascender games against 11 of 308 near-ascender games (data/pipelines-summary.md), same revival rate in both groups (data/events-story.md), so no contrast. Nurse dancing has no detector; the paragraph is mechanics only (data/coverage-audit.md). The section came from the pipeline detectors, which cover wraiths and troll farms but not giant meals; the giant figures were measured for the food chapter only. -->
<!-- 2026-12-27 revision: Updated equipment counts use handedness. Camp episodes, spell sightings and mechanics in data/field-notes.md. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: cmd.c dip and zap, zap.c bhitpile, potion.c mixtype. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: tools/kit_access.py, 383 ascended and 571 near-ascended final inventories, including container contents. Full healing 271 total, 170 packed only. -->
