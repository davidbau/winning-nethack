## Holy water

<!-- audit
2026-12-26 data: data/firsts-summary.md and firsts-summary.json (first holy water by altar prayer or dip, games recorded from the start; share of well-covered games), data/pipelines-summary.md and .json (dilution runs, altar-prayer batches, blank scrolls; episode sizes and medians), data/armor-summary.md and armor-summary.json (1,374 and 624 holy water dips by target; enchant-armor stack BUC; dips in the 600 turns before a read), data/events-progression.md and .json (holy water made and dip-to-uncurse: depth-matched ratios; end-state share carrying holy water).
2026-12-26 caveats: all counts are floors (partial recordings). The first-holy-water detector reads message text ("potions on the altar glow light blue", a potion of water "glows with a light blue aura"), checked by message context only, not by replaying frames. The pipelines detector for altar prayers also counts the black glow (unholy water), so the batch counts include some cursed water. The dip-target classes come from the dip prompt and glow message; "a potion" may include potions of water, and the text does not tell. Depth-matched ratios here (1.9, interval 0.7 to 4.0; 1.5, 0.9 to 2.3; 2.8, 0.3 to 8.9) all include 1: no claim that ascenders make more.
2026-12-26 C source (nethack-c/upstream/src):
- pray.c water_prayer: every potion of water on the hero's square that is not already blessed becomes blessed (whole stack) when the hero is ON an altar and the prayer is p_type 3 (which requires the altar to be the hero's own); off an altar nothing happens to the water; message "The/One of the/Some of the potion(s) on the altar glow(s) light blue for a moment" (only if not blind); other potion types are not changed. Called from dopray in the p_type 3 branch (on_altar, after pray_revive). A p_type 0 or 1 prayer on a cross-aligned altar, and p_type 2 (safe prayer on a cross-aligned altar), call water_prayer(FALSE): water becomes cursed (black glow); in the p_type 2 case if any water was changed you also get rnz(250) timeout added, Luck -3 and gods_upset.
- pray.c can_pray: p_type 3 needs: not too soon (timeout 0 with no trouble, 200 or less with major trouble, 100 or less with minor), Luck 0 or more, no angry god, alignment record 0 or more, and the altar (if any) the hero's own. pleased() then resets the timeout to rnz(350).
- potion.c H2Opotion_dip (called first from potion_dip when the dipped-into potion is water): blessed water uncurses a cursed target (amber glow) or blesses a non-blessed one (light blue aura); cursed water unblesses (brown) or curses (black); uncursed water calls water_damage (force) on a carried target. The target is the whole stack; poof() uses up one potion of the water.
- trap.c water_damage: potions: acid is destroyed; a diluted potion becomes water with BUC cleared; other non-water potions become diluted; scrolls and spellbooks become blank; other items erode (rust). With force true there is no Luck-based escape. fountain.c dipfountain calls it with force; so does dipping into a pool. potion.c dodip: at a fountain, pool or sink the first prompt is "Dip it into the fountain?"; the 'm' prefix skips it.
- fountain.c dipfountain: after water_damage, a 1 in 2 chance of stopping if something happened, else rnd(30) (21 water demon, 22 water nymph, 23 water moccasins, 28 gold loss) then dryup 1 in 3.
- potion.c peffect_water: blessed water: "full of awe", cures sickness and lycanthropy; for undead, demons and CHAOTIC heroes blessed water "burns like acid" for 2d6 (and cures lycanthropy), cursed water heals 2d6 ("quite proud of yourself"); a lawful hero drinking cursed water takes 2d6; uncursed: "tastes like water" and rnd(10) nutrition.
- u_init.c: Priests start with 4 blessed potions of water.
2026-12-26 (second pass) rechecked after review: potion.c peffect_water (chaotic heroes and undead or demons take 2d6 from holy water and lose the sickness cure, but blessed water still cures lycanthropy for them: set_ulycn(NON_PM) in that branch); water_prayer and dopray p_type 0 to 3 re-read (water changes only on the hero's square, on a co-aligned altar for holy; a prayer on a cross-aligned altar curses it); stacking: only identical potions (same type, same BUC, same dilution) merge, so each different potion type is its own stack and costs its own two dips; after the second dip every stack is plain water with BUC cleared and they merge. The first-holy-water detector (firsts-summary) reads message text only and has not been replayed on frames; the pipelines altar-prayer counter also catches the black glow of unholy water; "dip-water" in the detector name may mean dipping into holy water rather than making it, so the chapter calls these first sightings. Ratios all include 1. 94% (48 of 51) against 81% (34 of 42) of enchant armor reads with a known stack state come from about 31 games. Minetown fountain warning is in ch07.
LEFT OUT as unverified: the share of holy water that ascenders find ready-made (in shops, bones, random generation) versus make; the stack size they typically bless; whether the 485 "potion" dips were potions of water or other potions.
2026-12-26 v2 refresh (data/v2/group1/firsts-summary.json, group1-compare.md ch08, data/v2/armor-summary.json; rawN, legacy 80x24 out; dd variant, firsts are unaffected by curses re-emission): first holy water, games recorded from the start, ascender median 6,765 -> 6,257 (events table 6,354; tty 5,160), XL 8 -> 7, Dlvl 5, 45 games (was 27); near 4,590 -> 4,896 (events 4,800): "6,800" -> "6,300", "XL 8" -> "XL 7". Depth-matched holy-water ratio 1.9 (0.69 to 4.03) -> 1.80 (0.82 to 3.48), interval still includes 1, no claim made. Well-covered games with holy water: ascender 20 of 32 (62%) -> 18 of 20, near 25 of 63 -> 31 of 45; the denominator is now 20 ascender games, so the visible "about 62% are seen making it" became "most of them" rather than a new percentage. Altar-prayer batches 15 of 214 -> 14 of 231 ascender games, near 11 of 308 -> 6 of 323, ratio 2.78 -> 3.45 (tty 5.16 with 12 and 5 games; raw 1.91): "batches are few and small" holds; the ascender excess is larger than the old text implied but is not in the visible text. Dips into holy water, ascenders: 1,374 in 133 games -> 3,400 in 163 games; counts are inflated by curses repaint and a few heavy accounts, so "about ten dips a game" dropped; shares: potion 35% -> 33%, other scroll 17% -> 14%, weapon or other 9% -> 12%, ring or amulet 8% -> 11%, tool 5% -> 5%, remove curse 5% -> 3%, enchant weapon 4%, enchant armor 4%, stone or gem 3%, wand 3%, container 3% (visible list rewritten; figure panel B top ten now includes wands). Enchant armor reads with a known stack state that were blessed: 94% (48 of 51) -> 90% (189 of 211); dips in the 600 turns before a read 31% -> 39%, "bulk well before" kept. 98% carrying holy water at the end is dumplog based and unchanged. The milestone ticks in panel A (Minetown, Sokoban, Quest medians) are dumplog stages and unchanged.
2026-12-27 groups pooled in the first-holy-water figure: ascender median 6,257 (middle half 3,965 to 9,752, 45 games) against near-ascender 4,896 (2,549 to 9,317, 62 games): the middle halves overlap almost completely. Per-game turns pooled and quartiles recomputed: 107 games, median 5,669 (2,908 to 9,752), median Dlvl 5 and XL 7; 2 games lie past turn 30,000. Caption says "turn 5,700". The end-of-game share stays ascender-only because it is a real contrast (98% of ascenders against 74% of near-ascenders carry holy water at the end, events-progression.md).
-->
<!-- 2026-12-26 rewritten for readers: cut detector caveats, ratios, batch counts, quartiles; 62% (20 of 32 well-covered ascender games) is the recorded-evidence making share, 98% carrying at the end is stated separately and not equated with making. -->

{{figure:holy-water-firsts}}

*Holy water first shows up in strong players' games around turn 5,700 at Dlvl 5, near the time of the first altar offering. Ascenders spend it on potions and scrolls, and 98% carry some at the end.*

Your first bottle is the expensive one. Once you have it, you can make a dozen more without another prayer.

### When and how much

How much water is worth a prayer? A typical batch is about five bottles. If a curse is holding you back, even one will do.

**Bless the blanks before you [write](#the-marker).** Blessing a stack of ten uncursed blanks costs one bottle of holy water. Write ten different scrolls first and blessing them can cost ten bottles. The median stack of blanks winners blessed was ten. For [enchant armor](#armor-and-enchantment) it was two.

{{field:water}}

### Making it

**Dilute twice.** Dip a stack of spare potions into a pool or fountain, then dip the diluted stack again. You get plain water. Twelve identical potions take two dips. Twelve different kinds can take twenty-four. Acid is destroyed. Save healing and speed if you plan to [mix potions](#healing-at-camp). Avoid the Minetown fountains.

At a fountain, answer no to “Dip it into the fountain?” to choose a potion instead. Dipping into the fountain can dry it up or bring out a demon, nymph or snakes. See [Fountains and sinks](#fountains-and-sinks).

**Bless it at an altar.** Check the alignment with `;`. Drop the plain water on your god’s altar, stand on it and [pray when it’s safe](#the-first-prayer-works-earlier-than-you-think). “The potions on the altar glow light blue.” Pick them up.

If you’ve been sacrificing, “You have a hopeful feeling” means the wait got shorter. **Keep offering.** “You have a feeling of reconciliation” clears the timer. Your standing with your god and your [Luck](#knowing-your-luck) still matter.

On a cross-aligned altar the water goes the other way. It turns unholy, and if the prayer would have been safe anywhere else, the god is displeased by the attempt: Luck drops by 3, your prayer timeout goes up and the god is angered. Farlook the altar before you carry the potions in.

**Multiply it.** With `#dip`, choose the stack of plain water first. Dip it into one holy water. You spend that bottle to bless the stack. A Priest starts with four holy waters.

{{scene:holy-water-altar}}

### Using it

One bottle changes a whole stack. An amber glow means you’ve uncursed it. A light blue aura means you’ve blessed it. Starting with a cursed stack? You need two dips.

**Test the bottle on an altar first.** Amber means holy, black means unholy. If it just “lands on the altar,” it’s plain water. Dip a scroll in that and you’ve made blank paper.

Drinking holy water cures sickness (food poisoning and illness) and lycanthropy. It is the one use that depends on your god: chaotic heroes, and anyone undead or a demon, take 2d6 damage from it and get no cure for sickness (lycanthropy is still cured).

<!-- 2026-12-27 revision: New dip, request and equipment signals supersede the old grouped target counts. See data/field-notes.md. -->
