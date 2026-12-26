## Shops

<!-- audit
2026-12-26 numbers from data/shopgold2-summary.md and shopgold2-tables.json (credit-loop windows removed, the corrected tables; the earlier shopbag and gold tables are superseded), data/petshop-summary.md, data/armorbuy-summary.md, data/credclone-summary.md, data/loopwatch-rounds.md. Cohort: 334 ascender and 460 near-ascender recorded games; rates are per 1,000 observed turns (turns where the recording shows the purse), so counts are lower bounds; intervals are 90%, resampling accounts.
2026-12-26 mechanics checked in nethack-c/upstream/src:
- shk.c sellobj: gold lying inside a container dropped in a shop goes through donate_gold and becomes credit whether or not the shopkeeper buys anything; a shopkeeper with no cash offers credit at 90% of the price (offer*9/10).
- shk.c addtobill (hero picks the container up, billable() is called with the hero's current shop room): costly_gold removes the credit for gold inside. billable() returns false when the hero is not in a shop room, so picking the container up outside the door removes no credit.
- steal.c mpickobj (pet picking up) has only the subfrombill path for unpaid goods; nothing touches credit. So a pet carrying a bag out keeps the credit.
- shk.c get_cost / set_cost: neither reads credit. Selling pays half of base price, a third with a dunce cap, a Tourist under XL 15 or a visible Hawaiian shirt; unidentified gems are priced as a few zorkmids each.
- dogmove.c dog_invent: pet picks up if rn2(20) < apport+3 and (rn2(udist) || !rn2(apport)); drops if (!rn2(udist+1) || !rn2(apport)) and rn2(10) < apport. udist is a squared distance; apport starts at the hero's Charisma (dog.c). Pets never pick up cursed objects (!obj->cursed) and ignore iron balls, chains and rocks.
- dogmove.c dog_move: pets avoid squares with cursed objects unless they have no uncursed square; when they step on one anyway the message is "steps reluctantly onto".
2026-12-26 rechecked by the revision pass: sellobj (shkmoney == 0 offers credit at offer*9/10; offer > shkmoney pays only what he has, "offers only"); set_cost (unidentified gems (otyp - first gem) % (6 - m_id % 3) + 3 zm each; other unidentified goods 3/4 of the offer when m_id % 4 == 0; Tourist threshold XL 15); costly_gold (credit smaller than the gold in a bag picked up in the shop becomes debit and loan, "You owe"); dog_move (cursed square avoided unless rn2(13 x uncursed squares) is 0; message names the top item of the pile; cursed food is not "reluctant"). Rate per Dlvl 2 to 9 recomputed from the per-Dlvl table: 547 bought and 670 sold in 798,636 turns = 0.68 and 0.84 per 1,000. Armor sold: 28/26/19 are the loop-free counts (armorbuy-summary has 47/28/24 with loops). Credit games: 5 clear cases and 6 candidates (credclone table). Early-summary: bought 5.1x ordinary in turns 5,000 to 10,000 (12 ascender accounts, 145 ordinary).
Left out as unverified: that a shopkeeper charges nothing for goods a pet carries (the recordings show items outside with no unpaid tag; I did not trace the code path); protection prices (not this chapter).
2026-12-26 rewritten for readers: cut from the visible text the cohort sizes, per-1,000-turn rates, intervals, per-depth and per-category counts, the 10-game early sample, credit-loop case counts and shares, the no-pet credit loop, armor-pieces-sold counts, reluctant-step episode counts and the altar-test count; dropped the early-summary 5.1x claim and the 90%-share-of-gold statements that rest on few games.
-->

{{figure:shops-by-dlvl}}

*Ascenders shop on Dlvl 2 to 8 and hardly at all below 10; pet thefts pile up on Dlvl 2.*

Your pet will sometimes walk out of a shop with goods, and that is the cheapest thing a shop will ever give you. Stand outside the door and let the pet shop alone.

Shops matter in the first third of the game and hardly at all after it. Strong players buy and sell on Dlvl 2 to 9, rarely on Dlvl 10 to 14, and almost never deeper. What a shop gives you is price information, a few cheap tools, a place to turn Mines junk and identified gems into gold, and, on Dlvl 2 or 3, a chance that your pet steals something.

### Buying and selling

A typical visit is small: one item bought, two sold. The median purchase costs 67 zorkmids, the median sale pays 23. General stores are the most common place to buy.

Potions, tools and scrolls are each about a fifth of what players buy, then food and armor. The items are unglamorous: food rations, lamps, keys, scrolls of identify, blindfolds, the odd magic marker or scroll of magic mapping. Clear potions are water, and worth buying.

What players sell is weapons, armor, spellbooks and gems. The armor is the Mines harvest: orcish helms, iron shoes, dwarvish cloaks. Those sell for pocket change. The gold is in gems, which are a tenth of the sales and well over half of the sale gold, mostly rubies and diamonds.

A shopkeeper pays half the base price for something you have identified. For a gem you have not identified he pays 3 to 8 zorkmids whatever it is, so identify first, or keep it. Other unidentified goods fetch three quarters of the usual offer from one shopkeeper in four, so a low first offer may be the shopkeeper, not the item. He also pays only what he has: a shopkeeper short of cash offers what is left, and one with none offers credit at nine tenths of the price. Sell big items to a rich shop, or take the credit and spend it there.

### Shops are not where the money comes from

Honest sales are about 3% of the new gold a strong player picks up, and 4% of what ends up with a temple priest. Shops are a small route to the final kit too: of 2,301 armor pieces worn at the end, 8 were bought and 2 were pet thefts, against 185 wished for. The big sources are vaults, Fort Ludios, floor piles and monster drops: see [Vaults](#vaults).

### The pet walks out with it

About one game in four where the pet goes into a shop ends with it carrying something out. Most thefts are on Dlvl 2 to 4, at experience level 2 or 3. The loot is mostly scrolls, then armor and spellbooks, occasionally a wand, gem or amulet. One player pulled it off nine times in one game.

Almost none of it is staged. In most thefts the hero was standing at the door or outside when the pet picked the item up. That fits how a pet decides: it picks things up more readily when you are far away and drops them more readily when you are close. A pet in the shop with you adjacent mostly leaves things alone. A pet left inside while you wait just outside carries items to you.

Any one visit pays off only 4 to 8% of the time, so treat it as a bonus. I could not confirm how a shopkeeper treats goods a pet carries out, so do not count on them being free.

### The credit trick

A few players use something stronger. If you drop a bag with gold in it inside a shop, the shopkeeper counts that gold as credit, even if you refuse to sell the rest. Credit pays for anything in that shop at the normal price. Picking the bag up inside the shop takes the credit away again, and if you have spent some of it, the gold left in the bag beyond your remaining credit becomes a debt: walking out is shoplifting. Pick the bag up only while the credit still covers its gold.

The pet version cheats the pick-up. Drop the full bag in the shop, let the pet carry it out through the door, pick it up outside, walk back in and drop it again. The first credit was never taken back, so each round adds another bag's worth. In one game the credit read 8,613 after a drop, when the earlier credit was 4,372 and the bag held 4,241 gold. Players who do this run 5 to 13 rounds early in the game, around Dlvl 2 to 7, and mint 17,000 to 50,000 credit.

It is rare among winners, and it takes dozens of turns of the same keystrokes. Do not plan an early game around it.

### Armor, and the pet as a curse detector

Strong players bought about fifty armor pieces in all, at median Dlvl 4 and a median price of 67. Pets supplied a few more, including gauntlets of power, speed boots and a cloak of displacement.

The better use of a pet is as a curse detector. A pet will not pick up a cursed object, so an item your pet carries is not cursed. A pet also avoids stepping on squares with cursed items, and steps onto one anyway only about once in 13 times the number of uncursed squares around it. So if the pet steps onto an item with no message, nothing on that square is cursed. The message "steps reluctantly" means something there is, though it names the top item of the pile. A pet that stays away tells you nothing. For armor, the altar is still the main test.

### What to do

- Visit every shop on Dlvl 2 to 8 with the pet at your heels and your gold in your pack.
- Price-identify what you find, and sell the Mines helmets and cloaks on the way out.
- Keep gems until you can name them, then sell.
- Buy a lamp, a few identify scrolls and any water you can find cheaply.
- Stand at the door and let the pet shop.
- Below Dlvl 10, do not go out of your way for a shop.

### On screen

{{scene:pet-theft}}

{{scene:credit-cloning}}
