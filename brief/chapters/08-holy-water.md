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
-->
<!-- 2026-12-26 rewritten for readers: cut detector caveats, ratios, batch counts, quartiles; 62% (20 of 32 well-covered ascender games) is the recorded-evidence making share, 98% carrying at the end is stated separately and not equated with making. -->

{{figure:holy-water-firsts}}

*Holy water first shows up in ascenders' games around turn 6,300 at Dlvl 5, near the time of the first altar offering. They spend it on potions and scrolls, and 98% carry some at the end.*

Almost every ascender ends the game with holy water, and most of them are seen making it. It costs one safe prayer and a handful of junk potions, and it blesses and uncurses most of what you own.

### When and how much

Ascenders make their first holy water around turn 6,300, on Dlvl 5, at XL 7. Batches are few and small: each costs a prayer, so repeated altar blessing is uncommon. They then spend it for the rest of the game. Targets: potions a third, other scrolls 14%, weapons 12%, rings and amulets 11%, tools 5%, then enchant scrolls, remove curse, stones and gems, wands and containers.

Before reading enchant armor, ascenders nearly always know the stack is blessed (90% of reads where the state was known). Most of that blessing was done in bulk well before the read, not just before it.

### Making it

Plain water comes from diluting potions twice. Holy water comes from an altar prayer or from dipping plain water into holy water.

**Dilute twice.** Dip any potion into a fountain (or a pool) and it dilutes. Dip it again and it becomes plain water, with no curse or blessing left. A dip works on the whole stack at once, and only identical potions form a stack: twelve potions of one kind are a stack and take two dips; twelve different potions are twelve stacks and about twenty-four dips. Dilute the biggest stacks first. Potions of acid are destroyed instead, any scroll or spellbook you dip fades to blank (which is how the [marker](#the-marker) gets its paper) and iron items rust. Dip the potions and nothing else, and not in Minetown (see [the Mines and Minetown](#the-mines-and-minetown)).

At a fountain the first prompt is "Dip it into the fountain?" Answer no to pick a potion to dip into, or prefix the dip command with m to skip the prompt. A dip also rolls a fountain effect: about one dip in twenty summons a water demon, nymph or snakes, and a dip dries the fountain between one time in six and one in three. A fountain therefore lasts several dips, and each stack takes two. See [Fountains and sinks](#fountains-and-sinks).

**Bless it at an altar.** Drop the water on a co-aligned altar, stand on the altar and pray. If the prayer is safe, every potion of water on the square turns holy and you get the usual benefits of a good prayer. A prayer that is not safe does not do it, and has its usual costs. The altar only blesses water: other potions on it are left alone. The batch can be any size. What limits you is the prayer itself, which resets the timeout to a few hundred turns.

On a cross-aligned altar the water goes the other way. It turns unholy, and if the prayer would have been safe anywhere else, the god is displeased by the attempt: Luck drops by 3, your prayer timeout goes up and the god is angered. Farlook the altar before you carry the potions in.

**Multiply it.** One holy water dipped into a stack of plain water blesses the whole stack and is the only potion used up. A Priest starts with 4 holy waters, enough to bless stacks of water without an altar.

### Using it

Dip into holy water and a cursed item becomes uncursed (an amber glow), and an uncursed one becomes blessed (a light blue aura). A cursed item takes two dips to bless. The whole stack changes, so one dip blesses all your daggers or a stack of identical scrolls. It uses one holy water, whatever the stack size.

Do not dip into water whose state you do not know. If it is uncursed water, your scroll fades, your potion dilutes and your sword rusts, with no luck save. Drop the potion on any altar first: an amber flash is holy, black is unholy, and "lands on the altar" means plain water you would be dipping into.

Drinking holy water cures sickness (food poisoning and illness) and lycanthropy. It is the one use that depends on your god: chaotic heroes, and anyone undead or a demon, take 2d6 damage from it and get no cure for sickness (lycanthropy is still cured).

### What to do

- Make your first batch once you have a co-aligned altar, a safe prayer (timeout expired, Luck 0 or better) and a few potions of water. You can dilute potions much earlier; the prayer is the bottleneck.
- Pick a time when you will not need an emergency heal for the next thousand turns.
- Hold two or three back for uncursing a cursed levitation item or amulet, or blessing a luckstone.
- Bless in bulk. Pile unwanted potions into stacks of identical ones, dilute each stack twice at one fountain (not in Minetown), drop the water on the altar, pray, then dip your scrolls and armor in one sitting. Bless an enchant armor stack before you read it. See [Armor and enchantment](#armor-and-enchantment).
- Check the altar's alignment first. A prayer on the wrong altar costs more than the batch is worth.

<!-- TODO-data: where the 98% end-state holy water comes from when only 20 of 32 well-covered ascender games show a making event (found, bought, or made in unrecorded stretches); stack sizes of the water blessed; whether "potion" dips were water. -->

### On screen

{{scene:holy-water-altar}}
