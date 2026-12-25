## Identification without scrolls of identify

<!-- audit
2026-12-25: re-read in the 5.0 source (shk.c, objects.h, engrave.c, mkobj.c, zap.c, read.c, potion.c, do.c, do_wear.c, dogmove.c, spell.c, weapon.c). Carried over from the Companion and re-checked:
- Altar: do.c doaltarobj flashes amber (blessed) or black (cursed) and says "land on the altar" for uncursed; it sets bknown either way. Any altar, whatever its alignment. [Companion audit 2026-05-18.]
- Pets: dogmove.c dog_move skips squares with a cursed object unless it has no other choice (1 in 13*uncursed squares), and prints "<pet> steps reluctantly onto <object>" when it does step on one (cursemsg). Food it likes overrides the test. A pet that walks around proves little; the message proves cursed. [Companion 2026-05-18; the message wording and the 1/(13n) chance are new here.]
- Prices: shk.c get_cost multiplies in order: unidentified surcharge 4/3 for oid%4 == 0 (oid_price_adjustment; not for glass gems), dunce cap OR (Tourist below XL 15) OR any worn shirt with no body armor or cloak, 4/3 once, then Charisma (>18 1/2, 18 2/3, 16-17 3/4, 11-15 1, 8-10 4/3, 6-7 3/2, <=5 2), rounded as (x*10/div+5)/10. getprice: weapon and armor add 10 per positive spe; wand with spe -1 is 0 (quoted as 5); uncursed plain water 0 (quoted as 5). set_cost (selling): 1/2, or 1/3 under the dunce/Tourist/shirt condition, and 3/4 of that on unidentified goods from a shopkeeper whose id is a multiple of 4. [Companion 2026-05-18 and 2026-07-30 audits, confirmed. The Companion's "angry shopkeeper keeps a 1/3 surcharge" is not repeated here.]
- Base prices were generated from objects.h, not copied: scrolls, potions, rings, wands as in the lists below. Every non-Yendor amulet is 150. Spellbooks cost 100 per level. Potion of healing is 20 here (11.5% of potions); the wand of stasis (150) is in this version.
- Engrave-test: engrave.c doengrave_sfx_item_WAN. Wand of digging, fire, lightning identify themselves; light, secret door detection, create monster, enlightenment and wishing run their normal zap effect. No message: nothing, opening, locking, probing, undead turning, stasis. "Bugs stop moving": sleep or death. "Bugs speed up/slow down", "riddled by bullet holes", "ice cubes", "fights your attempt to write" (striking). Cancellation, make invisible and teleportation make an existing engraving vanish (cold only a burned one); polymorph changes it. A cursed wand blows up 1 time in 100 (WAND_BACKFIRE_CHANCE). Cancelled wand turns to dust; a wand with 0 charges "is too worn out to engrave". Escaping at the text prompt wastes the message ("glows then fades"). [Companion 2026-05-18 and 2026-12-03.]
- COMPANION CORRECTION: it says a wand of make invisible zapped at an object hides it. In 5.0 zap.c bhito, make invisible does nothing to objects. Telling the three "vanishes" wands apart: price ($150 against $200) and then teleportation (the object moves) against cancellation (no visible change).
- Wand of wishing engraved: zapnodir makewish, with the Luck test (zap.c).
- Rings: mkobj.c: teleportation, polymorph, aggravate monster and hunger are generated cursed 9 times in 10; any other uncharged ring 1 in 10 of the time; chargeable rings are cursed with a negative spe about 4 times in 5. Amulets of strangulation, change and restful sleep are cursed 9 times in 10. Sink messages in do.c dosinkring. [Companion 2026-05-18.]
- Helm of opposite alignment and dunce cap curse themselves when worn (do_wear.c Helmet_on).
- Scroll of amnesia in 5.0 (read.c forget, spell.c losespells, weapon.c drain_weapon_skill): it does NOT erase the map or your discoveries. It makes 0 to all of your spells unreadable (unless the scroll is blessed) and drains rnd(5) skill advancements (rnd(3) blessed), refunding the slots. The Companion's old description in scroll lists should be checked against this.
- Potion of sickness: -3 to -6 in one random attribute (-1 with poison resistance) plus rnd(10) HP (+5 cursed); Healers immune (potion.c peffect_sickness).
- some_armor (do_wear.c): destroy armor hits the cloak first, else body armor, else shirt, and each worn helmet, glove, boot and shield replaces that choice with probability 1/4.
-->

Four tests settle most of what you pick up: an altar for blessed and cursed, the shop for the price, the floor for engraving with wands, and your pet for a cheap second opinion. The scroll of identify is what you use on what is left. This chapter is about doing those four well and not hurting yourself while you do.

### Find out cursed before anything else

Every sensible test starts with BUC. An unknown ring that is not cursed is mostly harmless to try. The same ring cursed may weld itself to your finger.

**An altar** is free and exact. Drop the item on any altar, of any alignment: an amber flash is blessed, a black flash is cursed, and no flash is uncursed. Do the whole pack at once.

**Your pet** is the second choice. A pet will not step on a cursed object if it has anywhere else to go. Drop the thing in a corridor or doorway the pet has to cross. If it crosses and the game says "steps reluctantly onto", the object is cursed. If it walks around in a room, that is a hint; if it walks across without a message, that proves little, because food the pet likes overrides the test.

The tests have a gap. A helm of opposite alignment or a dunce cap tests uncursed and curses itself when you put it on. Half of the etched, crested and visored $50 helmets are the opposite-alignment kind, so leave them in the pack.

Priests see BUC on everything without testing. If you play one, skip this section.

### Read the price tag

Every object has a fixed base price, and that price survives the shuffling of appearances. In a shop you get it for free: stand on an item and look (`:`), or pick it up, and the game names a price ("for sale, 133 zorkmids"). You can also drop your own item and decline when the shopkeeper makes an offer. Do both and you can read the base price almost exactly.

The numbers you see are the base price times some factors:

- **Charisma, for buying.** At 11 to 15, you pay the base price. At 16 or 17 it is 3/4, at 18 2/3, at 19 and up 1/2. At 8 to 10 it is 4/3, at 6 or 7 3/2, at 5 and below double. Charisma does not change what shopkeepers offer you.
- **The Tourist markup.** A dunce cap, being a Tourist below XL 15, or any visible shirt with no body armor or cloak over it adds one third to buying prices and cuts the sell offer from half to a third. They don't stack with each other. Put a cloak over the Hawaiian shirt.
- **The one-in-four surcharge.** About one unidentified object in four carries a permanent extra third on its buying price. It depends on the object itself, so two stacks of the same potion can quote differently, and one object quotes the same every time you ask. It disappears when you identify the type. Glass gems don't get it.
- **The shopkeeper.** About one shopkeeper in four offers only three quarters of the usual sell offer on unidentified goods, every time. If your offers come out odd, calibrate on something with a known price.

For an ordinary buyer (Charisma 11 to 15, no Tourist markup), what you see for each base price:

| Base | Sell offer | Buy quote | Buy, surcharged | Buy at Cha 8-10 | at Cha 8-10, surcharged |
|---:|---:|---:|---:|---:|---:|
| 20 | 10 | 20 | 27 | 27 | 36 |
| 50 | 25 | 50 | 67 | 67 | 89 |
| 60 | 30 | 60 | 80 | 80 | 107 |
| 80 | 40 | 80 | 107 | 107 | 142 |
| 100 | 50 | 100 | 133 | 133 | 178 |
| 150 | 75 | 150 | 200 | 200 | 267 |
| 200 | 100 | 200 | 267 | 267 | 356 |
| 300 | 150 | 300 | 400 | 400 | 533 |
| 500 | 250 | 500 | 667 | 667 | 889 |

(Rounded; you can compute any other row.) Note that the same quote can mean different things: 133 is a base-100 object with the surcharge at average Charisma, or a base-100 object with no surcharge at Charisma 8 to 10. The sell offer settles it. Selling offers ignore Charisma and the surcharge, so twice the offer is the base price when the usual half applies; if it comes out as a third or three eighths of base, you have a Tourist condition or a stingy shopkeeper.

Enchantment shows in the price too: each point of positive enchantment adds 10 to a weapon or piece of armor. A $18 pair of boots is +1 elven or kicking boots, and a $60 helmet is a +1 fancy one.

### Price groups that matter

**Scrolls.** These are where the price does the most work.

- $20 is identify. Read it.
- $50 is light. Ignore.
- $60 is enchant weapon, or blank paper if the label is "unlabeled". Read it with the weapon you want enchanted in hand.
- $80 is enchant armor or remove curse, about half each. Read it wearing only armor you want enchanted.
- $100 is the dangerous group: destroy armor (14%), fire, scare monster, teleportation, confuse monster, magic mapping, gold detection and food detection. Destroy armor takes the cloak first, then body armor, then the shirt, and each helmet, glove, boot or shield you wear has a one-in-four chance to take the hit instead. So strip to a junk cloak and nothing else of value, and read these on a level you've cleared.
- $200 is create monster, taming, amnesia or earth. In 5.0, amnesia no longer wipes your map or your discoveries. It makes some or all of your spells unreadable and takes one to five advancements off your skills. If you cast, don't read $200 scrolls until you have to; a blessed one is milder.
- $300 is genocide, punishment, charging or stinking cloud, equally likely. Learn the BUC first: a cursed scroll of genocide creates the monster you name around you. If you read an unknown $300 scroll and it asks what to charge, pick your best wand.

**Potions.**

- $20 is healing, and only healing. Drink it when hurt.
- $50 is see invisible, booze, fruit juice or sickness. A quarter of these are sickness, which takes 3 to 6 points off a random attribute. Don't drink-test them. Dip an arrow or a dart: if it comes out poisoned, it was sickness.
- $100 includes water. A "clear" potion is water, and plain water costs 5, so a clear potion quoted at $100 is holy or unholy. The rest is restore ability, confusion, hallucination, extra healing and sleeping. Drink the others behind a closed door, with no monsters about.
- $150 includes blindness, 250 to 450 turns of it. Have a unicorn horn or a safe place before you drink.
- $200 is speed, levitation, enlightenment, full healing or polymorph. Test them before you wear anything you'd be sorry to burst.
- $250 is oil (apply it: it lights) or acid.
- $300 is gain ability, paralysis (40% of them) or gain level. Paralysis can kill you if anything walks in. Know the BUC, lock the door, and be at full hit points.

**Rings.** The bad ones are hunger, aggravate monster, teleportation, polymorph and levitation. The first four are generated cursed nine times in ten. A ring that tests uncursed or blessed is therefore almost never one of them, and you can put it on and take it off again.

- $100: adornment, protection, stealth, sustain ability, hunger, warning, protection from shape changers.
- $150: gain strength or constitution, increase accuracy or damage, aggravate monster, three resistances, invisibility, see invisible.
- $200: regeneration, searching, levitation, fire resistance, free action, slow digestion, teleportation.
- $300: conflict, teleport control, polymorph, polymorph control.

The enchanted ones (gain strength, constitution, accuracy, damage, protection) can be negative: watch your stats when you put one on, and take it off if they drop.

**Amulets** are all $150, so price tells you nothing. The three bad ones (strangulation, change, restful sleep) are cursed nine times in ten, so an uncursed amulet is almost always safe to try. Strangulation kills in six turns; take it off at once. If it is cursed and stuck, pray: strangulation is a major trouble.

**Wands** are mostly sorted by the engrave test, not by price.

- $100: light or nothing.
- $150: striking, digging, magic missile, make invisible, slow or speed monster, undead turning, opening, locking, probing, secret door detection, enlightenment, stasis.
- $175: fire, cold, sleep or lightning.
- $200: create monster, polymorph, teleportation or cancellation.
- $500: wishing or death.

### Engrave-test every wand

You need a floor you can write on, the wand, and a spare turn. First write something in the dust with your finger (`E`, `-`), then engrave with the wand (`E`, the wand), and when it asks what to write, type a letter. Do not press Escape: the charge is already spent, and escaping loses the message.

Check the wand's BUC first. A cursed wand blows up one time in a hundred when engraved.

What you see:

| You see | It is |
|---|---|
| "This is a wand of digging!" (also fire, lightning) | digging with gravel flying up; fire with flames; lightning with an arc, and it blinds you |
| The wand simply takes effect: a lit room, a new monster, a flash of self-knowledge, a wish prompt | light, create monster (one, sometimes a crowd), enlightenment, wishing, and secret door detection |
| "The bugs on the ground speed up" or "slow down" | speed monster, slow monster |
| "The bugs stop moving!" | sleep or death ($175 or $500) |
| "A few ice cubes drop" | cold |
| "Riddled by bullet holes" | magic missile |
| "The wand unsuccessfully fights your attempt to write" | striking |
| The existing writing changes | polymorph |
| The existing writing vanishes | cancellation, make invisible or teleportation |
| Nothing | nothing, opening, locking, probing, undead turning, stasis |

For the "vanishes" wands, price splits make invisible ($150) from the others ($200). Zap one at a dagger on the floor: teleportation sends it away, cancellation leaves it where it is. For the silent group, zap at a closed door or chest (opening, locking), at a monster (probing), at a fresh corpse (undead turning), and accept that the last few can stay unnamed. A wand of create monster is a real monster: engrave with your weapon wielded.

A wand of wishing asks for the wish at the engrave prompt, and uses its charge. If Luck is negative the wish can fail and the charge goes anyway (see [the chapter on wishes](#wishes)).

### Armor by price

Price sorts the shuffled armor well, and it is the one test that works on things you must not wear to find out. $30 boots are fumbling or levitation, and both are usually cursed: leave them. $50 boots are speed, water walking or jumping: wear them once the BUC is clear. A $60 cloak is invisibility or magic resistance, and a $50 cloak is protection or displacement: wear either. $8 boots are elven or kicking; $8 gloves are plain leather; $50 gloves are fumbling, power or dexterity, and only a test can separate them.

Don't try on or use up shop goods to learn what they are. A cursed piece of armor you can't take off is still on your bill, and anything you read or drink in the shop is yours to pay for.

### The sink, and why not to bother

Dropping a ring down a sink gives a message for every ring type, but the messages overlap ("the sink glows" for both protection and warning, for example) and the ring is usually gone. Only searching and slow digestion come back. Pouring a potion into a sink hints at a few (oil, acid, levitation, polymorph) and uses it up. Do it only with a spare, and only when you have nothing better.

### A worked quote

A shopkeeper quotes an unidentified potion at 133. You have Charisma 12 and no shirt showing. Drop it and decline the offer: they offer 50, so the base price is 100, and the 133 is the one-in-four surcharge. A $100 potion that isn't clear is restore ability, confusion, hallucination, extra healing or sleeping. A second potion of the same kind may quote 100, because the surcharge belongs to the object. That is not a different potion.

### Where the scrolls of identify go

Don't read them on things the price already sorts. Use them on amulets, which cost the same whatever they are, on a ring you must wear in a hurry (a $200 one that could be teleportation or free action), on a bag you suspect, and on a wand that stays silent when you engrave it. Everything else has a cheaper test.

### Name what you learn

Call the type by what you saw: `#name`, then the object type, and a short note. I call scroll types by their price ("80") and wands by their engrave message ("bugs stop"). Next time you find the same appearance the note is there. The game also asks you to name an item type after an effect it can't identify. Answer it.

### What to ignore

Don't spend turns on what can't help or hurt. The $50 scroll is light. A wand of nothing is a wand of nothing. Booze and fruit juice only feed you. Spellbooks are priced at 100 times their level, so the price is the level. [The chapter on skills and spells](#skills-attributes-and-spells) says which ones are worth reading.
