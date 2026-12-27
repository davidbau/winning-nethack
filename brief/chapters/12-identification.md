## Prices, stones and wands

<!-- audit
2026-12-26 second pass (dokick.c, shk.c, engrave.c, objects.h, minend-1.lua rechecked): kick range = Str/2 - weight/40 (loadstone 500 gives 12), plus rnd(3) for martial arts, plus rnd(3) on ice or if greased; range forced to 1 if the square beyond is a wall, closed door or otherwise not passable, so a luckstone kicked at a wall also says 'Thump!'; range below 2 prints Thump. A loadstone moves only for a martial artist with Str 24-25 (range 0 + rnd(3) with Str 25), or on ice. Gray stones are GEM_CLASS but material mineral, so the unidentified-gem 3-to-8 rule in set_cost and the glass rule in get_cost do not apply: buying an unidentified stone costs base, or base x 4/3 when the object id is a multiple of 4 (luckstone 60 or 80, touchstone 45 or 60, loadstone and flint 1), selling offers half base with no one-in-four three-quarters cut (that cut is in the non-gem else branch). Ring base prices (objects.h): 100 adornment, protection, stealth, sustain ability, hunger, warning, protection from shape changers; 150 gain strength, gain constitution, increase accuracy, increase damage, aggravate monster, poison/cold/shock resistance, invisibility, see invisible; 200 regeneration, searching, levitation, fire resistance, free action, slow digestion, teleportation; 300 conflict, teleport control, polymorph, polymorph control; every amulet costs 150. Mimic of the Mines (minend-1.lua): four mimics posing as luckstone, loadstone, flint and touchstone, one real loadstone and the real luckstone. Engraving with lightning blinds you for rnd(50) turns unless blind-resistant (engrave.c doblind); each engrave test uses a charge, a 0-charge wand can be wrested (engrave.c). Sinks: numbers dropped here, see the Fountains and sinks chapter (5 of 58 games that saw one). Early-game naming by turn is not in data/early-summary.md, so it stays unreported.
2026-12-26 numbers: data/cmds-summary.md (text scan of recording pieces for the prompt each command prints: 637 ascender pieces from 124 accounts, 555 near from 213, 700 ordinary games from 244; per 1,000 observed turns, median per account, share of accounts in brackets: #name/#call 0.29 (88%) / 0.12 (56%) / 0.05 (54%); farlook at a floor object 2.4 / 0.75 / 0.34; any farlook 4.3 / 1.4 / 0.8; travel 13.3 / 3.0 / 1.7; ascender pieces are mostly late-game so band-by-band rates are noisy). data/events-progression.md: gray stones, 83 pickups and 18 kicks by ascenders against 120 and 31 by others; two near-ascenders stuck with a cursed loadstone, no ascender. data/extras-farms2.json: sink kicks 141 events in 6 of 217 ascender games, 71 in 6 of 308 near.
2026-12-26 checked in upstream src:
- shk.c get_cost(): quote = base x (4/3 if the item is not both seen and formally identified and its object id is a multiple of 4; gems of glass are quoted as a real gem) x (4/3 for dunce cap, Tourist below XL 15 or a visible Hawaiian shirt) x Charisma factor (>18 1/2, 18 2/3, 16-17 3/4, 11-15 1, 8-10 4/3, 6-7 3/2, <=5 2), rounded; artifacts x4; angry shk +1/3.
- shk.c set_cost(): offer = base/2 (base/3 with dunce cap, low-level Tourist or touristy shirt); for an unidentified non-gem with value > 1, a shopkeeper whose monster id is a multiple of 4 offers 3/4 of that; unidentified gems (real or glass) are offered a pseudo-random 3 to 8 gold per gem regardless of value.
- objects.h scroll base prices: identify 20; enchant weapon 60; blank paper 60; light 50; enchant armor, remove curse 80; 100: destroy armor, confuse monster, scare monster, teleportation, gold detection, food detection, magic mapping, fire; 200: create monster, taming, amnesia, earth; 300: genocide, punishment, charging, stinking cloud.
- objects.h gray stones: luckstone wt 10 price 60; loadstone wt 500 price 1; touchstone wt 10 price 45; flint wt 10 price 1. mkobj.c: a loadstone is always generated cursed; do.c: a cursed loadstone cannot be dropped or thrown. dokick.c: range = Str/2 - weight/40; below 2 prints "Thump!" and the object does not move; for a loadstone that is true at any strength.
- engrave.c: engraving with a wand uses a charge; a cursed wand explodes 1 time in 100; light, secret door detection, create monster, enlightenment, stasis and wishing are zapped as if read (zapnodir); slow monster and speed monster: "The bugs on the <floor> slow down / speed up"; sleep and death: bugs "stop moving"; striking: "wand unsuccessfully fights your attempt to write"; magic missile: "floor is riddled by bullet holes"; cold: "A few ice cubes drop from the wand"; digging, fire, lightning: engrave deeper and name themselves; cancellation, make invisible, teleportation: "The engraving on the floor vanishes" and polymorph rewrites it, but only if an engraving is already there; opening, locking, probing, undead turning, nothing: no message.
Not verified, left out: gem identification by unicorn or touchstone; how many price quotes players actually read (the text scan cannot tell reading from looking).
2026-12-26 rewritten for readers: cut from visible text: account/accounts shares, per-1,000-turn rates, pickup/kick counts, hedging. Link #sinks changed to #fountains-and-sinks.. Heading ids unchanged.
2026-12-26 v2 rerun (native-size tty + curses, per-account medians per 1,000 turns, 72 / 106 / 169 accounts; data/v2/cmds-summary.md): #name/#call 0.29 / 0.12 / 0.05 -> 0.19 / 0.15 / 0.02, share of accounts 88 / 56 / 54% -> 72 / 56 / 52%; farlook at a floor object 2.4 / 0.75 / 0.34 -> 1.48 / 0.72 / 0.47; any farlook 4.3 / 1.4 / 0.8 -> 2.2 / 1.2 / 0.6; travel 13.3 / 3.0 / 1.7 -> 9.4 / 3.2 / 1.5 (tty only 4.9 / 0.27 / 0.30; the ascender excess holds in every variant, its size does not). The near-ascender naming gap closes (0.19 against 0.15): 'far more than other players' now holds against ordinary players only; the visible sentence says 'more'. 'Three times as often' at floor objects now holds against ordinary players only (two times near). Gray stones (events-matched, dd): kicks 18 / 31 -> 28 / 40, pickups 83 / 120 -> 200 / 185, so kicked-first share 18% / 21% -> 12% / 18% (shares overlap; counts are upper bounds because curses repeats lines); kick ratio asc/near 0.71 (0.47-1.04). loadstone_stuck 4 events in 2 ascender games vs 2 in 2 near games (old 4 / 2 and 2 / 2, unchanged): the visible claim 'two near-ascenders got stuck, no ascender' is dropped because the event table shows ascender games too. Price/engrave/ring sections unchanged (source rules). Matched cure_stun 1.67 -> 1.69, cure_confusion 1.55 -> 1.65 unchanged in meaning.
2026-12-27 price tool: replaced the static price lists in "Read prices before you read scrolls" with the interactive tool brief/interactive/price-id.html (built by tools/price_id_build.py from the NetHack 5.0 source: tools/price_id_core.js, tools/price_id_template.html; data/price-id-data.json; print table between the price-table markers is generated). Mechanics (src/shk.c get_cost 2877, set_cost 3148, getprice 4319, oid_price_adjustment 2864; o_init.c setgemprobs; mkobj.c mkobjprobs): quote = base x (4/3 if the object is not both seen and formally identified and its object id is a multiple of 4; worthless glass is quoted as the real gem its colour is mapped to and gets no id surcharge) x (4/3 once for a dunce cap, a Tourist below XL 15 (MAXULEV/2), or a shirt worn with no body armor or cloak: not a Hawaiian shirt in particular, and no Archeologist or other role malus exists) x Charisma factor (above 18: 1/2; 18: 2/3; 16-17: 3/4; 11-15: 1; 8-10: 4/3; 6-7: 3/2; 5 or less: 2), computed as one product with rounding tmp = (tmp x 10 / divisor + 5) / 10, minimum 1; uncursed water has price 0 and is quoted as 5; armor and weapon enchantment adds 10 per plus before the multipliers; artifacts x4 not handled. Offers: base/2 (base/3 for the dunce cap, Tourist or shirt cases) of the stack total; for an unidentified non-gem with total above 1, 3/4 of that when the SHOPKEEPER's monster id is a multiple of 4 (a fixed property of the shopkeeper, not a per-sale roll: older versions rolled one in three); unidentified gems and glass: ((otyp - first real gem) % (6 - m_id % 3) + 3) each, no division; gray stones take the half-price path with no 3/4 cut; a shopkeeper short of gold offers what he has ("offers only"), with none he offers credit at 9/10. Gem probabilities in the tool follow setgemprobs (the first 9 - level/3 real gems have probability 0 at the shop's level); the class mix for "Any" is mkobjprobs (general store). Probability shown for an item = its generation probability within the class x 1/4 or 3/4 for the id-surcharge or lowball state that makes the price fit (x 1/2 for each of the two real gems a glass colour may be mapped to), normalised over everything that fits; rows that need an unknown map (specialty shops stock a narrower mix) are not adjusted.
Validation (tools/price_id_scan.py and price_id_scan_sell.py on rawN, tools/price_id_validate.mjs, tools/price_id_check.mjs): (1) 14 hand-worked examples in the header of tools/price_id_core.js hold (identify 20 -> 27, teleportation 100 Tourist Cha 8 -> 178 or 237, gain ability 300 Cha 18 -> 200 or 267, digging 150 Cha 25 -> 75 or 100, selling enchant armor 80 -> 40, 30, 27 or 20, ruby/diamond/sapphire gem offers). (2) Buying: 88 shop price quotes ('L - a <appearance> (unpaid, N zorkmids)') for unidentified objects whose true type later appeared under the same inventory letter, in 60 games (40 of them confirmed by a later 'You bought ... for N gold pieces'; potion 1, amulet 15, spellbook 3, armor 69; no scroll, wand or ring quote was linkable: link by letter within 5,000 turns, armor also by slot; it is the only link the messages give). The true base price (and type) is among the tool candidates for some Charisma class and extra-third setting in 88 of 88. Charisma at the time of purchase is not in the recordings: with the final Charisma from the dumplog (56 of the quotes) the tool fits 34 of 88 (39%; 43% allowing the extra third), the misses are quotes made at a different Charisma than the final one (it rises during a game); with Charisma inferred from known-type quotes within 2,000 turns (those carry no id surcharge; 52 quotes have one) the true type is among the candidates in 52 of 52 (19 of 19 confirmed purchases); chance level (a different type of the same class would also fit) 56%, because armor prices cluster at 50. Few scrolls and potions are in the link sample, so the high-spread classes are tested thinly. (3) Selling: 1,493 offers for single objects of a type known by name: 1,493 match half base (a third for Tourists below XL 15), enchantment of 0 to +8 allowed on armor and weapons; 2,039 offers for unidentified scrolls (649), potions (591), spellbooks (448), rings (269), wands (78) and amulets (4): all 2,039 are among the offers the tool lists for the class, 348 of them only as the three-quarters offer. Not validated: price of stacks, shirt or dunce cap cases, the per-shopkeeper stability of the three-quarters rule (no shopkeeper id in the recordings), gem quotes, tool and weapon classes.
-->

### Gray stones: kick first, and not at a wall

Most players pick up a gray stone without testing it, ascenders included. Kick first.

A loadstone is always created cursed, and a cursed loadstone cannot be dropped. It weighs 500, so for almost everyone a kick moves it nowhere and prints "Thump!". A luckstone, a touchstone or a flint weighs 10 and flies. So kick every gray stone once before you pick it up, toward open floor: a luckstone kicked at a wall or a closed door also says "Thump!". A martial artist with very high Strength can shift a loadstone, so for them "it moved" is not proof. A pet is a second test: it walks over an uncursed stone and avoids a cursed one, and every loadstone is cursed.

The price tells these apart too. An unidentified luckstone is quoted at 60 (or 80 on one stone in four), a touchstone at 45 (or 60), a loadstone or a flint at 1 (Charisma 11 to 15). A shopkeeper buys gray stones at half base.

At Mines' End in the Mimic of the Mines, four of the gray stones are mimics and one is a real loadstone, besides the luckstone. Kick before you pick up ([The Mines and Minetown](#the-mines-and-minetown)).

### Read prices before you read scrolls

Enter a quote, or a shopkeeper's offer, and the tool lists the base prices that fit and the types behind each. At Charisma 11 to 15 a plain quote is the base price. For one object in four the shopkeeper adds a third, and that is fixed by the object: two scrolls with the same label, quoted at 20 and 27, are the same type. A Tourist below level 15, a dunce cap, or a shirt showing with no armor or cloak over it adds a third more. Charisma then scales the lot: double at 5 or less, half above 18.

{{html:price-id}}

Some quotes settle the type at once. At Charisma 11 to 15, a scroll at 20 or 27 is identify, the commonest scroll in the game. A clear potion at 5 or 7 is plain water; holy or unholy water costs 100. A conical hat at 1 is a dunce cap; at 80 or 107 it is a cornuthaum. Every amulet costs 150, so price tells you nothing there.

Gems are the exception: worthless glass is quoted as a real gem, and any unidentified gem draws an offer of 3 to 8. Selling pays half the base price, a third in the Tourist and dunce cap cases, whatever your Charisma. One shopkeeper in four pays only three quarters of that for unidentified goods, every time, so a low offer may be the shopkeeper, not the item.

::: print-only
Quote at Charisma 11 to 15 for an ordinary hero. One object in four costs a third more.

<!-- price-table:begin -->
| Class | Base | Types, commonest first (share of the class) |
|:--|--:|:--|
| Scroll | 20 | identify (18%) |
| Scroll | 50 | light (9%) |
| Scroll | 60 | enchant weapon, blank paper (11%) |
| Scroll | 80 | remove curse, enchant armor (13%) |
| Scroll | 100 | teleportation, confuse monster, magic mapping, 5 more (32%) |
| Scroll | 200 | create monster, amnesia, earth, 1 more (11%) |
| Scroll | 300 | stinking cloud, punishment, genocide, 1 more (6%) |
| Potion | 20 | healing (12%) |
| Potion | 50 | sickness, see invisible, fruit juice, 1 more (16%) |
| Potion | 100 | water, extra healing, sleeping, 3 more (28%) |
| Potion | 150 | object detection, monster detection, invisibility, 2 more (19%) |
| Potion | 200 | speed, levitation, enlightenment, 2 more (12%) |
| Potion | 250 | oil, acid (4%) |
| Potion | 300 | paralysis, gain ability, gain level (10%) |
| Wand | 100 | light, nothing (12%) |
| Wand | 150 | undead turning, speed monster, slow monster, 10 more (52%) |
| Wand | 175 | sleep, lightning, fire, 1 more (17%) |
| Wand | 200 | create monster, teleportation, polymorph, 1 more (18%) |
| Wand | 500 | wishing, death (1%) |
| Ring | 100 | warning, sustain ability, stealth, 4 more (25%) |
| Ring | 150 | shock resistance, see invisible, poison resistance, 7 more (36%) |
| Ring | 200 | teleportation, slow digestion, searching, 4 more (25%) |
| Ring | 300 | teleport control, polymorph control, polymorph, 1 more (14%) |
| Amulet | 150 | ESP, amulet versus poison, strangulation, 8 more (100%) |
| Spellbook | 100 to 700 | 100 times the book level |
<!-- price-table:end -->
:::

### The engrave test

Engrave with each unknown wand, with a dust engraving already on the floor to read the results. Do it somewhere safe: each test spends a charge, a wand at zero can be wrested for a last one, and lightning blinds you for up to 50 turns. Messages sort the wands into the groups you need:

- digging, fire and lightning name themselves
- "bugs slow down" or "speed up": slow monster or speed monster; "bugs stop moving": sleep or death
- "bullet holes": magic missile; "ice cubes": cold
- "engraving vanishes": cancellation, make invisible or teleportation; the engraving changing: polymorph
- no message: opening, locking, probing, undead turning, nothing

Light, create monster, enlightenment and the others in that group are used up as if you had zapped them, and a wand of wishing would give you a wish. Without an existing engraving you lose the vanishing and polymorph tests, so write one first. A cursed wand explodes one engraving in a hundred.

### Rings: use a sink if there is one

A ring dropped down a sink names many ring types by what the sink does, and costs you the ring (see [Fountains and sinks](#fountains-and-sinks)). Without a sink there is no cheap test: price narrows it, and an identify scroll settles it.

### Looking and naming

{{figure:identify-habits}}

*Ascenders look at and name more things per turn, and more of them do it at all. The two gray-stone shares overlap fully.*

Ascenders use the call and name command and farlook at floor objects more than other players: about twice as often as near-ascenders at the floor objects, and three times as often as ordinary players. Nothing shows that naming makes anyone win, but it is cheap. Name a type once you know it, so the next one is free: call the type by its effect or price, and use #name on a single item for a note on that item.

