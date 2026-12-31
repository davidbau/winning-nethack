## Shops

<!-- audit
2026-12-26 chart gained zorkmids spent and earned per 1,000 observed turns (buy_gold_per1k, sell_gold_per1k in data/v2/shopgold2-tables.json, loop windows removed; colour scale to 200). Ascenders by Dlvl 2 to 9 spent 170, 97, 65, 62, 141, 97, 38, 42 and earned 195, 94, 65, 48, 184, 111, 5, 0; Dlvl 11 to 14 almost nothing (a few single purchases). Single big purchases make the deeper cells noisy.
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
2026-12-26 v2 refresh (data/v2/shopgold2-summary.md, shopgold2-detail.md, shops-compare.md, armorbuy-summary.md; rawN, legacy 80x24 out, cohort 277 ascender / 431 near games, was 334 / 460): median sale 23 -> 25 (purchase 67 unchanged, near 60 -> 50). Ascender purchase shares potion 21%, tool 18%, scroll 18%, armor 15% (was 9%), food 11% (13%): order "armor and food" swapped. Gems 11% -> 12% of sales and 61% -> 66% of sale gold ("a tenth" -> "an eighth", "well over half" -> "two thirds"). Sales as share of new gold 3.3% -> 4.9% (90% 2.2 to 8.7), of protection money 4.2% -> 6.4%: "3% / 4%" -> "5% / 6%". Armor worn at the end (dumplog, 2,301 pieces unchanged): bought 8 -> 23, pet-stolen 2 -> 3, wished 185. Armor bought 53 in 34 games -> 183 in 51 games, kept 14 -> 22; most of the rise is bag buy-back and shop-trading accounts (Lemni, Katti, Prowler hold a third), so the visible text says "a couple of hundred, a third from three players" and drops median Dlvl 4 / price 67 (not recomputed). Pet theft: ascender games with pet in shop 95, thefts in 27 (28%, unchanged "one in four"; near 36%); theft items now scroll 14, armor 13, food 7, potion 6, spellbook 3, ring 2 of 54 (wand, gem, amulet dropped from the sentence); median XL 2.5; max thefts in one game nine -> ten (LJY0408). Per visit with pet inside, ascenders 7.6/4.5% -> 6.6/2.4% on Dlvl 1-4 / 5-9: "4 to 8%" -> "2 to 7%". Credit loops: strong games (8+ rounds) 5 games/3 accounts -> 10/6, rounds 5-13 -> 8-25, credit 17,000-50,000 -> 6,000-77,000; strict clone games 11 -> 27 (ascender 3 -> 7), still rare. Rates: ascender buys per 1,000 turns Dlvl 1-4 0.56 -> 0.83, sells 0.65 -> 0.62 (buys now exceed sells: sign flip, not in visible text); the buy rise is curses games (1.98 per 1,000 observed turns against 0.64 tty-only), so the rates are curses-weighted. Figure: tables from data/v2/shopgold2-tables.json, scale maxima raised to 2.4 (rates) and 22 (thefts) so that Dlvl 2 cells do not clip; theft counts are upper bounds (curses repaint).
2026-12-27 groups pooled in the shopping heat map: ascenders and near-ascenders differ without a pattern by depth (Dlvl 2 items bought 1.8 against 0.9 per 1,000 turns, Dlvl 4 to 5 0.7 and 0.6 against 1.2 and 1.4; all levels 0.58 [0.38 to 0.74] against 0.84 [0.62 to 1.14] bought and 0.43 against 0.73 sold, intervals overlapping), so the figure shows one group. Counts and observed turns are summed per level before the rate is taken (data/v2/shopgold2-tables.json, 269 + 425 = 694 games, 4.31 million observed turns); pet-theft colour scale doubled to 44. Pooled bands, items per 1,000 turns bought and sold: Dlvl 1 to 4 0.86 and 0.84, 5 to 9 1.10 and 0.99, 10 to 14 0.58 and 0.05, 15 and deeper 0.13 and 0.01. The nearest thing to a contrast is buying on Dlvl 10 to 14 (ascenders 0.26 [0.05 to 0.42], near-ascenders 0.86 [0.32 to 1.69], overlapping), which is why the body now says "buy only now and then" there instead of "rarely". Pet thefts on Dlvl 2: 21 + 26 = 47.
2026-12-27 ordinary comparison (data/ordinary-summary.md section 2, data/ordinary-shops.json; tools/ordinary_shops.py, ordinary_run.sh): second panel of the figure = 656 ordinary games (233 accounts; 5,000+ turns, ended above Dlvl 20, no Gehennom) with the same extractor, observed-turn rule and counting; Dlvl 2 to 14, items per 1,000 observed turns, account-resampled 90% intervals: bought 1.01 (0.81 to 1.22) strong against 0.64 (0.54 to 0.74) ordinary, sold 0.87 (0.66 to 1.13) against 1.10 (0.85 to 1.39), zorkmids spent 85 against 46, earned 70 against 45. By band, bought at Dlvl 5 to 9: 1.10 (0.89 to 1.32) against 0.64 (0.55 to 0.74). New sentence: "one and a half times" = 1.58, "about twice the gold" = 1.85; sales intervals overlap so "about the same". Pet thefts and credit-clone windows were not measured for ordinary games (the pet-shop screen replay was not run), so the theft row appears in the strong panel only; the strong panel keeps its clone windows, the ordinary panel only the resale windows (11 games). Cells under 5,000 observed turns are blank in both panels.
-->

{{figure:shops-by-dlvl}}

*Strong players shop on Dlvl 2 to 8 and hardly sell at all from Dlvl 9 down. They buy more per turn than ordinary players and sell about as much; pet thefts, counted for strong players only, pile up on Dlvl 2.*

The cheapest way to shop is to stand outside the door and let your pet go in alone.

Shops matter in the first third of the game and hardly at all after it. Strong players buy and sell on Dlvl 2 to 8, buy only now and then on Dlvl 9 to 14, and almost never shop deeper. What a shop gives you is price information, a few cheap tools, a place to turn Mines junk and identified gems into gold, and, on Dlvl 2 or 3, a chance that your pet steals something. Strong players buy about one and a half times as many items per turn as ordinary players and spend about twice the gold. They sell about the same.

### What strong players buy and sell {#buying-and-selling}

A typical visit is small: one item bought, two sold. The median purchase costs 67 zorkmids, the median sale pays 25. General stores are the most common place to buy.

**Buy food before you’re hungry.** The shop doubles a ration’s base price when you’re Hungry and triples it when you’re Weak. The surcharge depends on how hungry you are when you pick it up.

<!-- Mechanic check, 2026-12-27. NetHack 5.0.1, 08eef34d84.
shk.c getprice, FOOD_CLASS, multiplies the food component by u.uhs only when the shop sells. include/hack.h sets HUNGRY to 2 and WEAK to 3. addtobill and add_one_tobill use get_cost on pickup. Other price adjustments can round the final quote.
Cross-check: Companion 3b089ac, Provisions and Dining, lines 6217–6222. -->

Potions, tools and scrolls are each about a fifth of what players buy, then armor and food. The items are unglamorous: food rations, lamps, keys, scrolls of identify, blindfolds, the odd magic marker or scroll of magic mapping. Buy clear potions. They’re water, and you can [bless a whole pile](#holy-water) with one prayer.

Check [shop prices](#price-identification-tool) before you sell. Even an offer you turn down can tell you what you’re holding.

Players sell weapons, armor, spellbooks and gems. The armor is the Mines harvest: orcish helms, iron shoes, dwarvish cloaks. Those sell for pocket change. The gold is in identified gems, which are an eighth of the sales and two thirds of the sale gold, mostly rubies and diamonds.

A shopkeeper pays half the base price for something you have identified. For a gem you have not identified he pays 3 to 8 zorkmids whatever it is, so identify first, or keep it. Other unidentified goods fetch three quarters of the usual offer from one shopkeeper in four, so a low first offer may be the shopkeeper, not the item. He also pays only what he has: a shopkeeper short of cash offers what is left, and one with none offers credit at nine tenths of the price. Sell big items to a rich shop, or take the credit and spend it there.

### Shops are not where the money comes from

Honest sales are about 5% of the new gold a strong player picks up, and 6% of what ends up with a temple priest. Nor are shops a major source for the final kit: of 2,301 armor pieces worn at the end, 23 were bought and 3 were pet thefts, against 185 wished for. The big sources of gold are vaults, Fort Ludios, floor piles and monster drops: see [Vaults](#vaults).

A leprechaun hit can empty your wallet. But a leprechaun can only take gold you carry loose, or gold on the square you stand on. Gold inside a sack or bag is safe, and if you have no gold to steal it cannot teleport away. More than half of ascenders stash gold in a container at some point, and more than half of strong players end the game with their gold in one. Put your gold in a container before you tangle with a leprechaun.

<!-- 2026-12-29 steal.c (gold stolen only from your square or from the top-level gold stack in inventory; containers are never opened); data/ybccheck-items.md: 55% of ascender, 44% of near-ascender and 29% of ordinary games ever stash gold in a container; 54% of strong players end with gold in a container; leprechaun hits in about 22% of games; a stash cuts exposure (gold carried in 48% of hits after a stash against 76% before), not the size of a theft. -->

### Pet thefts: one game in four {#the-pet-walks-out-with-it}

About one game in four where the pet goes into a shop ends with it carrying something out. Most thefts are on Dlvl 2 to 4, at experience level 2 or 3. The loot is mostly scrolls and armor, then food, potions and spellbooks. One player pulled it off ten times in one game.

Almost none of these thefts is staged. In most thefts the hero was standing at the door or outside when the pet picked the item up. That fits how a pet decides: it picks things up more readily when you are far away and drops them more readily when you are close. A pet in the shop with you adjacent mostly leaves things alone. A pet left inside while you wait just outside carries items to you.

Expect your pet to bring something out on only 2 to 7 visits in a hundred.

{{scene:pet-theft}}

### Credit default swaps {#the-credit-trick}

A few players use more devious financial thievery. If you drop a bag with gold in it inside a shop, the shopkeeper counts that gold as credit, even if you refuse to sell the rest. Credit pays for anything in that shop at the normal price. Picking the bag up inside the shop takes the credit away again, and if you have spent some of it, the gold left in the bag beyond your remaining credit becomes a debt: walking out is shoplifting. Pick the bag up only while the credit still covers its gold.

The pet version cheats the pick-up. Drop the full bag in the shop, let the pet carry it out through the door, pick it up outside, walk back in and drop it again. The first credit was never taken back, so each round adds another bag's worth. In one game the credit read 8,613 after a drop, when the earlier credit was 4,372 and the bag held 4,241 gold. Players who do this run 8 to 25 rounds early in the game, around Dlvl 2 to 7, and mint 6,000 to 77,000 credit.

(Few winners bother to run up credit this way. Each trip takes time.)

{{scene:credit-cloning}}

### Armor, and the pet as a curse detector

Strong players bought a couple of hundred armor pieces in all. Pets supplied a few more, including gauntlets of power, speed boots and a cloak of displacement.

The better use of a pet is as a curse detector. A pet will not pick up a cursed object, so an item your pet carries is not cursed. A pet also avoids stepping on squares with cursed items, and almost never steps onto one while it has an uncursed square to go to. So if the pet steps onto an item with no message, nothing on that square is cursed. The message "steps reluctantly" means something there is, though the cursed item is not necessarily the item on top of the pile that the pet is seen stepping on. Dropping armor on an altar is a faster test.

<!-- 2026-12-31 Reader pass, NetHack 5.0: shk.c price quotes, potion.c water. -->
