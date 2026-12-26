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
-->

### Gray stones: kick first, and not at a wall

Most players pick up a gray stone without testing it, ascenders included. Kick first.

A loadstone is always created cursed, and a cursed loadstone cannot be dropped. It weighs 500, so for almost everyone a kick moves it nowhere and prints "Thump!". A luckstone, a touchstone or a flint weighs 10 and flies. So kick every gray stone once before you pick it up, toward open floor: a luckstone kicked at a wall or a closed door also says "Thump!". A martial artist with very high Strength can shift a loadstone, so for them "it moved" is not proof. A pet is a second test: it walks over an uncursed stone and avoids a cursed one, and every loadstone is cursed.

The price tells these apart too. An unidentified luckstone is quoted at 60 (or 80 on one stone in four), a touchstone at 45 (or 60), a loadstone or a flint at 1 (Charisma 11 to 15). A shopkeeper buys gray stones at half base.

At Mines' End in the Mimic of the Mines, four of the gray stones are mimics and one is a real loadstone, besides the luckstone. Kick before you pick up ([The Mines and Minetown](#the-mines-and-minetown)).

### Read prices before you read scrolls

The quote starts at the base price. It is a third higher if you are a Tourist below level 15, wear a dunce cap or show a Hawaiian shirt. It is a third higher again for one object in four if you have not identified the object type. That is fixed per object, not a roll each time you ask. Charisma then scales the lot: double at 5 or less, one and a half at 6 or 7, a third more at 8 to 10, unchanged at 11 to 15, three quarters at 16 or 17, two thirds at 18 and half above that. Selling gets half the base price (a third in the unlucky cases above), and one shopkeeper in four offers only three quarters of that for unidentified goods.

So work back from the quote. At Charisma 11 to 15 a scroll quoted at 20 or 27 is an identify scroll, which is the commonest scroll in the game and the only one with base price 20. Quotes of 80 or 107 are enchant armor or remove curse. At 300 you have genocide, charging, punishment or stinking cloud. The 100 group is the biggest: teleportation, magic mapping, scare monster, fire and more. Selling quotes halve the same numbers.

Rings sort the same way. A ring at 300 is conflict, teleport control, polymorph or polymorph control; at 200, one of regeneration, searching, levitation, fire resistance, free action, slow digestion or teleportation; at 150 and 100, the stat rings, resistances, invisibility and the rest. Every amulet costs 150, so price tells you nothing there.

Gems are the exception. A shopkeeper quotes worthless glass at the price of a real gem, and offers a few gold pieces for any gem you have not identified, real or not. Price does not tell glass from jewels.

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

### What to do

- Kick gray stones toward open floor before you pick them up.
- Engrave-test every wand in a safe place.
- Read the quote against the base price before you read an unknown scroll, and do not price-check gems.
- Drop rings down a sink if you can spare them.
- Keep an identify scroll for amulets, which have no cheap test.
