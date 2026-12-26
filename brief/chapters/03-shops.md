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
-->

{{figure:shops-by-dlvl}}

*Ascenders shop on Dlvl 2 to 8 and hardly at all below 10; pet thefts pile up on Dlvl 2. A few shops drive single cells: Dlvl 7 has 156 sales, Dlvl 8 has 7.*

Shops matter in the first third of the game and almost not at all after it. Ascenders buy about 0.7 items and sell about 0.8 per 1,000 observed turns on Dlvl 2 to 9 (Dlvl 1 has no shops), 0.1 on Dlvl 10 to 14, and next to nothing deeper. The recordings do not cover every turn, so these rates are lower bounds. In turns 5,000 to 10,000 ascenders bought five times as many items per turn as ordinary games did (12 ascender accounts against 145, interval 1.4 to 10.5): a small sample, but the direction is clear. What the shops give you is information (what an item costs), a few cheap tools, a place to turn Mines junk and identified gems into gold, and, on Dlvl 2 or 3, a chance that your pet walks out with something.

### Buying and selling

Across 262 ascender games with shop turns on record there are 583 ordinary purchases by 40 players and 683 sales by 44. A typical visit is small: one item bought, two sold. The median purchase costs 67 zorkmids, the median sale pays 23. More than two in five purchases (254) are in general stores.

Bought, by count: potions 23%, tools 19%, scrolls 19%, food 13%, armor 9%, spellbooks 4%. By gold the potions are 30% and the scrolls 20%. The common items are unglamorous: food rations (30), lamps (20), keys (14), scrolls of identify (14), blindfolds (10), eight magic markers and eight scrolls of magic mapping. Sixteen of the purchases were clear potions, which is water. Near-ascenders buy much the same, with more food and identify scrolls.

Sold, by count: weapons 23%, armor 19%, spellbooks 12%, gems 10%. The armor is the Mines harvest: 28 orcish helms, 26 pairs of iron shoes, 19 dwarvish cloaks. Those sell for pocket change. The gold is in gems: 10% of the sales are gems, and they are 61% of all sale gold, mostly rubies and diamonds. A shopkeeper pays half the base price for something you have identified. For a gem you have not identified he pays 3 to 8 zorkmids whatever it is, so identify first, or keep it. Other unidentified goods fetch three quarters of the usual offer from one shopkeeper in four, so a low first offer may be the shopkeeper, not the item. He also pays only what he has: a shopkeeper short of cash offers only what is left, and one with none offers credit at nine tenths of the price. Sell big items to a rich shop, or take the credit and spend it there.

### Shops are not where the money comes from

Honest sales are 3.3% of all the new gold an ascender ever picks up (interval 1.7 to 5.2%), and 4% of the money that ends up in a temple priest's hands (near-ascenders 6%). In the 10 games recorded from turn 1, sales are 15% of the money for protection purchases (29 purchases), a small sample. Shops are also a small recorded route to the final kit: of 2,301 armor pieces worn at the end, 8 were bought and 2 were pet thefts, against 185 wished for; the other 2,018 were found where the recordings do not reach. The big sources are vaults, Fort Ludios, floor piles and monster drops: see [Vaults](#vaults).

### The pet walks out with it

In 57 of 99 ascender games with a recorded shop visit, the pet was seen inside a shop. In 16 of those games it carried goods out at least once: 28% of games (20 to 37%), and near-ascenders look the same, 27 of 89 (30%). That is 30 thefts by ascenders' pets and 41 by near-ascenders'. For ascenders 22 happened on Dlvl 1 to 4 and 18 on Dlvl 2 alone; for near-ascenders 26 of 41 were on Dlvl 2 or 3. The median hero was experience level 2 or 3. Per visit with the pet inside, the chance of a theft is 7.6% on Dlvl 1 to 4 and 4.5% on Dlvl 5 to 9.

The loot is scrolls (11 of the ascenders' 30), armor (6), spellbooks (3), two tools, two food, and one each of a wand, gem, amulet and weapon. One player pulled it off nine times in one game.

Almost none of it is staged. Of 134 armor pieces an ascender's pet picked up in a shop, 88% had not been dropped by the hero first, and there is no sign of players staging it. Games with a theft do include more visits: a median of 3 against 2. The recordings show the hero standing at the door or outside when the pet picked up in 23 of 30 ascender thefts. That fits how a pet decides. It picks things up more readily when you are farther away, and drops them more readily when you are close, so a pet in the shop with you adjacent mostly leaves things alone, while a pet left inside while you wait just outside the door carries items to you.

### The credit trick

A few players use something stronger. If you drop a bag with gold in it inside a shop, the shopkeeper counts that gold as credit, even if you refuse to sell the rest. Credit pays for anything in that shop, at the normal price: credit does not discount anything and does not raise prices. Picking the bag up inside the shop takes the credit away again, and if you have spent some of it, the gold left in the bag beyond your remaining credit becomes a debt: you owe the difference, and walking out is shoplifting. Pick the bag up only while the credit still covers its gold.

The pet version cheats the pick-up. Drop the full bag in the shop, let the pet carry it out through the door, pick it up outside, walk back in and drop it again. The first credit was never taken back, so each round adds another bag's worth. In one logged game the credit read 8,613 after a drop, when the earlier credit was 4,372 and the bag held 4,241 gold. Each round you also sell the shopkeeper the bag's other contents and take his cash. The no-pet version drops the bag, sells the contents, picks the bag up (credit removed), buys the contents back from the remaining credit and drops it again, every three or four turns, netting a hundred or so gold a round, but only by draining the existing credit by about 400 a round.

How common is it? Rare. Five clear cases and six candidates (11 games, 9 players) show the pet version, and only three are ascender games, from two players. A second, no-pet version of the loop appears in ten ascender games from seven players, but only the largest case was checked frame by frame. Players who do it do it in bursts of 5 to 13 rounds around Dlvl 2 to 7 at XL 1 to 6, between turn 1,900 and 5,600, and the five clear cases mint 17,000 to 50,000 credit in a game (the candidates, 10 to 9,000). Across all ascenders the loops supplied about 3.7% of the gold offered to priests. For the three heaviest accounts it was 44 to 62% of theirs.

Nearly everyone who wins skips it. It works, but it takes dozens of turns of the same keystrokes and rests on three ascender games from two players. Do not plan an early game around it.

### Armor, and the pet as a curse detector

Ascenders bought 53 armor pieces in ordinary purchases, at median Dlvl 4 and XL 4 to 5, median price 67. About half were unidentified appearances when bought; 22 were worn and 14 kept. Four pieces were tried on before paying. Pets supplied six more across five ascender games, including the gauntlets of power, speed boots and cloak of displacement.

The more useful thing to do with a pet is use it as a curse detector. A pet will not pick up a cursed object, so an item your pet carries is not cursed. A pet also avoids stepping on cursed non-food items, and steps onto one anyway only about once in 13 times the number of uncursed squares around it. So if you watch the pet step onto an item and there is no message, nothing on that square is cursed. The message ("steps reluctantly") means something there is, though it names the top item of the pile. A pet that stays away tells you nothing. Of 28 episodes where ascenders' pets stepped reluctantly onto armor, none of the items was worn afterward (the hero picked up 4). For armor, the altar is still the main test: ascenders' recordings hold 938 altar-test events on armor.

### What to do

Visit every shop on Dlvl 2 to 8 with the pet at your heels and your gold in your pack. Price-identify what you find, and sell the Mines helmets and cloaks on the way out. Keep gems until you can name them, then sell. Buy a lamp, a few identify scrolls and any water you can find cheaply. Stand at the door and let the pet shop: about one game in four ends with something stolen, but any one visit pays off only 4 to 8% of the time, so treat it as a bonus, not a plan. The recordings do not show how a shopkeeper treats what a pet carries out, so do not count on it being free. Below Dlvl 10 do not go out of your way for a shop.
