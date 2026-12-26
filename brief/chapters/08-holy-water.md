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
-->

{{figure:holy-water-firsts}}

*Holy water first shows up in ascenders' games around turn 6,800 at Dlvl 5, near the time of the first altar offering. They spend it on potions and scrolls, and 98% carry some at the end. These are first sightings: some may be unholy water, or water used rather than made.*

Holy water costs one safe prayer and a handful of junk potions, and it blesses and uncurses most of what you own. Ascenders have it early, in small batches, and spend it for the rest of the game.

### When and how much

The detector reads message text and has not been replayed on screens. It also cannot tell making holy water from using it, and the black glow of unholy water is counted in the batch numbers. Treat the figures as first sightings. In games recorded from the start, the first holy water of an ascender appears at median turn 6,800 (quartiles 3,900 and 11,800), on Dlvl 5, at XL 8 (27 games). Near-ascenders make theirs at 4,600 (2,800 to 9,700), Dlvl 5, XL 7 (48 games). Of the games recorded for at least half their turns, 20 of 32 ascender games show some made (62%) and 25 of 63 near-ascender ones (40%). At the end, 98% of ascenders carry some holy water, against 74% of the others.

Matched by depth, ascenders make it 1.9 times as often as near-ascenders, but the interval (0.7 to 4.0) includes 1: the data do not separate the groups, and nearly all ascenders end up with some.

Batches are few and small: repeated altar blessing (two or more prayers within 3,000 turns, counting some unholy water) shows in 15 of 214 ascender games and 11 of 308 near-ascender games. Each batch costs a prayer.

### What it is used on

Ascenders log 1,374 holy water dips in 133 games, about ten a game. The targets: potions 35%, other scrolls 17%, weapons and similar 9%, rings and amulets 8%, tools and scrolls of remove curse 5% each, then enchant scrolls, stones and gems, and containers. The first uncursing dip comes at turn 10,400 on Dlvl 6 (24 games), later than near-ascenders' 6,400.

Before an enchant armor scroll is read, the stack was known blessed in 48 of 51 reads where its state was known for ascenders (94%) and 34 of 42 for near-ascenders (81%), from about 31 games: small numbers, not evidence of more care. Only 36 of 116 ascender reads follow a dip in the previous 600 turns, so most of the blessing was done in bulk well before the read.

### Making it

Plain water comes from diluting potions twice. Holy water comes from an altar prayer or from dipping plain water into holy water. Below: how to make water, how to make it holy, and how to multiply holy water.

**Dilute twice.** Dip any potion into a fountain (or a pool) and it dilutes. Dip it again and it becomes plain water, with no curse or blessing left. A dip works on the whole stack at once, and only identical potions form a stack: twelve potions of one kind are a stack and take two dips; twelve different potions are twelve stacks and about twenty-four dips. Dilute the biggest stacks first. Potions of acid are destroyed instead, any scroll or spellbook you dip fades to blank (which is how the [marker](#the-marker) gets its paper) and iron items rust. Dip the potions and nothing else, and not in Minetown (see [the Mines and Minetown](#the-mines-and-minetown)).

At a fountain the first prompt is "Dip it into the fountain?" Answer no to pick a potion to dip into, or prefix the dip command with m to skip the prompt. A dip also rolls a fountain effect: about one dip in twenty summons a water demon, nymph or snakes, and a dip dries the fountain between one time in six and one in three. A fountain therefore lasts several dips, and each stack takes two. See [Fountains and sinks](#fountains-and-sinks).

**Bless it at an altar.** Drop the water on a co-aligned altar, stand on the altar and pray. If the prayer is safe, every potion of water on the square turns holy and you get the usual benefits of a good prayer. A prayer that is not safe does not do it, and has its usual costs. The altar only blesses water: other potions on it are left alone. The batch can be any size. What limits you is the prayer itself, which resets the timeout to a few hundred turns, so you make holy water when you would otherwise waste a quiet prayer.

On a cross-aligned altar the water goes the other way. It turns unholy, and if the prayer would have been safe anywhere else, the god is displeased by the attempt: Luck drops by 3, your prayer timeout goes up and the god is angered. Check the altar's alignment (farlook it) before you carry the potions in.

**Multiply it.** One holy water dipped into a stack of plain water blesses the whole stack and is the only potion used up. A Priest starts with 4 holy waters, enough to bless stacks of water without an altar.

### Using it

Dip into holy water and a cursed item becomes uncursed (an amber glow), and an uncursed one becomes blessed (a light blue aura). A cursed item takes two dips to bless. The whole stack changes, so one dip blesses all your daggers or a stack of identical scrolls. It uses one holy water, whatever the stack size.

Do not dip into water whose state you do not know. If it is uncursed water, your scroll fades, your potion dilutes and your sword rusts, with no luck save. Drop the potion on any altar first: an amber flash is holy, black is unholy, and "lands on the altar" means plain water you would be dipping into.

Drinking holy water cures sickness (food poisoning and illness) and lycanthropy. It is the one use that depends on your god: chaotic heroes, and anyone undead or a demon, take 2d6 damage from it and get no cure for sickness (lycanthropy is still cured).

### What to do

Make your first batch once you have a co-aligned altar, a safe prayer by the numbers (timeout expired, Luck 0 or better) and a few potions of water. The data's median is XL 8, Dlvl 5, turn 6,800; you can dilute potions much earlier, and the bottleneck is the prayer. The batch uses the prayer, so pick a time when you will not need an emergency heal for the next thousand turns. After that, hold two or three back for the cases that need it: uncursing a cursed levitation item or amulet, or blessing a luckstone.

Bless things in bulk. Pile your unwanted potions into stacks of identical ones, dilute each stack twice at one fountain (not in Minetown), drop the water on the altar, pray, and then dip your scrolls and armor in one sitting. Bless a scroll of enchant armor stack before you read it. See [Armor and enchantment](#armor-and-enchantment).

Check the altar's alignment first. A prayer on the wrong altar costs more than the batch is worth.

<!-- TODO-data: where the 98% end-state holy water comes from when only 20 of 32 well-covered ascender games show a making event (found, bought, or made in unrecorded stretches); stack sizes of the water blessed; whether "potion" dips were water. -->
