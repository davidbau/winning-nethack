# Review: chapters 03 Shops, 04 Fountains and sinks, 05 Vaults

Method: numbers checked against data/shopgold2-summary.md, petshop-summary.md, armorbuy-summary.md, credclone-summary.md, loopwatch-rounds.md, optional-summary.md, gold-audit.md, brief/figures/fountain-dip-classes.json and (recomputed) data/optional-fs-units.json. Mechanics checked in nethack-c/upstream/src (shk.c, dogmove.c, fountain.c, trap.c, dokick.c, do.c, vault.c, sounds.c, sp_lev.c). Figures rendered and viewed. All anchors resolved against brief/brief.md.

Overall: numbers are mostly faithful (about 45 of 50 spot checks match exactly). The mechanics are mostly right. The problems are a few conclusions that are stronger than the data, one arithmetic error that contradicts other chapters, a misread rate in the shops advice, and some omissions that matter in play.

## BLOCKER

### B1. Shops "What to do": a per-visit chance stated as 1 in 4
Quoted: "when it goes in, it brings something out about one time in four."
The 28% is the share of ascender games with the pet seen in a shop in which at least one theft occurred (16 of 57). Per visit with the pet inside it is 7.6% (Dlvl 1-4) and 4.5% (Dlvl 5-9), as the chapter itself says. The advice overstates the payoff by 3 to 6 times.
Replace: "When the pet goes in, about one game in four ends with something stolen, but any one visit pays off only 4 to 8% of the time. Treat it as a bonus, not a plan."

### B2. Fountains, Excalibur odds contradict the chapter's own mechanics and chapter 07/10
Quoted: "With the fountain drying up a third of the time per dip, a non-Knight's chance of getting Excalibur from one fountain is roughly one in ten; a Knight's is about one in three."
A dip of an iron sword that rusts counts as "changed", and half of those dips stop before the dry-up roll (dipfountain: `er != ER_NOTHING && !rn2(2)` returns early). Chapters 07 and 10 say about 1 in 6 per dip. A sword has three rust levels, so for the first three misses the dry-up chance is 1/6, then 1/3. Recomputed: non-Knight about 13% (one in eight), Knight about 49% (one in two).
Replace: "A non-Knight who keeps dipping at one fountain gets Excalibur about one time in eight; a Knight about one time in two."
(Also drop the premise "drying up a third of the time per dip", see M4.)

## MAJOR

### M1. Vaults lead: "They go in by digging"
Quoted: "They go in by digging, take the gold and leave before the guard has time to turn up."
The data do not say how they got in; the chapter's own TODO says so. The gold audit shows an opening message on 14 of 49 ascender visits (29%), and only 7 of 49 visits pass the intact-walls test. The rest could be teleport, dig down, wand, or an opening message that was missed. "No guard message in 96% of visits" is also a floor on silence: a guard message missed by a partial recording counts as none.
Replace: "When an ascender hears a vault, about one time in five they get in and out with the gold. Digging in is the usual method we can see: 14 of 49 visits show an opening made in a wall. How the others got in is not recorded."

### M2. Vaults: role pattern is cherry-picked
Quoted: "Archeologists got in on 13 of 19 decidable levels, Valkyries on 12 of 36, and Tourists, Rangers and Knights on none of 23, 14 and 12."
Near-ascenders (optional-summary.md): Valkyrie 5 of 71 (7%), Knight 4 of 13 (31%), Samurai 12 of 30, Priest 9 of 18; Archeologist 26 of 38 (68%, same as ascenders); Ranger 0 of 11, Tourist 1 of 11. Only Archeologist (starts with a pick-axe) and probably Ranger/Tourist replicate. The Valkyrie 33% vs 7% shows the noise.
Replace the sentence with: "The one role that stands out is the Archeologist, who starts with a pick-axe: 13 of 19 levels for ascenders and 26 of 38 for near-ascenders. Other roles swing between cohorts (Valkyries 12 of 36 and 5 of 71), so I read them as noise."

### M3. Vaults: protection and "early vault" numbers come from a different vintage and a small sample
"15% of what they pay priests" and "23%" come from gold-audit.md; the shops chapter and chapter 07/book line 460 use shopgold2 (vault 16%, near 24%). "about four times what shop sales gave" mixes the two sources. Also: "In games recorded from the start, vault gold was 22% of the money for the first protection purchase, so early vaults are worth the dig" rests on 29 purchases in 10 games (gold-audit says 16%, shopgold2 22%), they are all protection purchases not "the first", and the chapter does not give the n it demands in chapter 03. 
Replace: use 16% and 24% throughout (shopgold2), say "about four times honest shop sales (4% and 6%)", and "in the 10 games recorded from turn 1 (29 purchases) vault gold was about a fifth of the money, a small sample".
Also "On 130 of the 142 levels where a vault was robbed" is ascenders and near-ascenders combined (49+94 visits); say so.

### M4. Shops: pet BUC test, the "converse" is wrong and the ascender evidence is overread
Chapter: "The converse is weak. A pet that walks over an item without comment has told you nothing unless it picks it up."
dog_move sets the reluctant flag for any square holding a cursed object (the test is on the true BUC) and prints the message whenever you can see the pet. So a pet you watched step onto a non-food item with no message means nothing there is cursed. Two corrections: (a) the pet steps onto a cursed square anyway with chance 1/(13 x number of free squares), not only "unless every other square is worse"; (b) the message names the top item of the pile, not the cursed one. 
Replace the paragraph's second half: "If you watch the pet step onto an item and there is no message, nothing on that square is cursed; the message itself means something there is, though it names the top item of the pile. A pet that stays away tells you nothing." 
Also "Ascenders respect it: of 28 pieces ... none were worn afterward": the data count 28 episodes, not pieces; the hero picked up 4; never wearing a cursed-flagged item is also what you would expect from any player. Say "of 28 episodes, none of the items was worn afterward (4 were picked up)".

### M5. Shops: credit trick omits the debt trap and overstates its size
(a) Picking the bag up after the credit was spent does not just "take the credit away": gold that exceeds your remaining credit becomes a debt ("You owe..."), and walking out is shoplifting. Add: "Pick the bag up only while the credit covers its gold, or you will owe the difference."
(b) "mint 17,000 to 50,000 credit in a game" is the range of the five strong clone games only; the full table runs from 10 to 49,819 and six of the eleven games are listed as candidates. "Eleven games by nine players show the pet version" should read "five clear cases and six candidates". 
(c) "For the heaviest users it was 44 to 62%": that range mixes ascender (beginnerplayer 61%, efot 44%) and near-ascender (bobapplepie 62%) accounts; say "three accounts".
(d) The no-pet loop nets about 100 gold a round only by draining an existing credit of about 400 a round (loopwatch-rounds.md); say so, otherwise it reads as free money.

### M6. Fountains: Minetown is not mentioned
The watch warns once and turns hostile when the fountain dries, and a successful Excalibur dip in town also angers the watch (dipfountain: `if (in_town(...)) angry_guards`). The chapter's advice "If you are a Knight with a long sword ... dip it until Excalibur comes" and "try the first fountain that comes along" could send a reader to a Minetown fountain. Chapter 07 covers the dip warning but not Excalibur, and chapter 04 has no pointer. Add one sentence: "Not in Minetown: the first dry-up warns the watch and the next one, or an Excalibur dip, turns them hostile" and link [The Mines and Minetown](#the-mines-and-minetown).

### M7. Broken cross-link into this chapter
Chapter 08 links `[Fountains](#fountains)`, but the heading "Fountains and sinks" auto-ids as `fountains-and-sinks`. Fix: put `{#fountains}` on the chapter 04 heading (other chapters then resolve). All other links from these three chapters resolve: `#vaults`, `#holy-water`, `#the-marker`; and `#shops`, `#vaults` from other chapters resolve.

### M8. Fountains: advice rests on timing, not benefit
"Do it before the Quest: that is when ascenders do." Use declines from XL 13-17 (21%) to XL 18+ (3%), not at the Quest, and these are levels seen at that XL, not a reason. Also "Fountain business is done before the Quest" is stronger than the data. Replace with "Ascenders do nearly all of it before XL 13, which is also when the potions and scrolls are worth the most."  Remove "Do it before the Quest" as an instruction or give its real reason (potion stacks and blank paper are needed before the marker and holy water chapters).

## MINOR

Numbers and data
- Shops: "0.6 items bought, 0.7 to 0.8 sold per 1,000 turns on Dlvl 1 to 9" divides by Dlvl 1 turns, where there are no shops (112k of 449k observed turns in the 1-4 band). Dlvl 2 to 4 is higher (1.14/0.66/0.55 buys). Say "Dlvl 2 to 9" or give the range. These are rates over turns when the purse was visible: the audit calls them lower bounds but the prose does not.
- Shops: "sold 28 orcish helms, 26 iron shoes, 19 dwarvish cloaks" (shopgold2, loops removed) but armorbuy-summary.md has 47/28/24 for the same cohort. The chapter's version is the corrected one; just do not cite armorbuy for it.
- Shops: loot list sums to 28 of 30 (tools 2 and food 2 omitted, "one each" of four); add "two tools, two food".
- Shops: "More than two in five purchases are in general stores": 254 of 583 = 44%, ok.
- Shops: "Four pieces were put on before paying, to see the enchantment and whether it sticks" is an inference about intent; say "tried on before paying".
- Shops: the table "armor from shops" omits the most telling number: of 2,301 worn armor pieces at game end, 8 were bought and 2 stolen by pets, 185 wished (armorbuy-summary.md); 2,018 not observed. Shops are a very small recorded route to the final kit. A sentence would stop the reader overvaluing this section.
- Fountains: "a good share of the potions were already diluted" is correct (117 of 272 distinct potion prompts, recomputed), but quote it: "43%".
- Fountains: "the median XL in those games was 12" is for ten games, say so.
- Fountains: "Seven in ten dip prompts are potions" caption ok; figure shows n=383 and 459.
- Fountains: "ring dropped down a sink ... about three times in four for good": 0.95 x 0.8 = 76% used up; the other 19% is buried at the sink and can be dug up (add a clause), 5% comes back.
- Vaults: "The recorded takes run higher than this, and I could not explain why." The formula average is 4 x (50 + 50 x depth), about 200 per Dlvl plus 200; at the visits' depth mix (25 at Dlvl 1-9, 18 at 10-19, 6 at 20+) that is roughly 2,400, against 3,747 recorded per visit. The gap is real but about 1.5x, not the "twice" in the audit note; consider stating the comparison with these numbers, or dropping the sentence since it admits an unexplained discrepancy to the reader.
- Vaults: the ascender and near depth patterns differ in sign at Dlvl 5-9 (13% vs 33%); the chapter says "no depth pattern is established": correct.

Mechanics (all checked in C, these are the only ones needing change)
- Fountains: "A dip always works." Exceptions (greased item, towel, waterproof container, can of grease, acid destroyed rather than diluted). Acid is a trap: the stack is destroyed. Add "except potions of acid, which the water destroys". The word "always" is wrong for a reader with an acid stack.
- Fountains: "About one in eight uncurses a cursed item": 4 in 30 only if the item is cursed, and the other 3 slots of 17-20 give "A feeling of loss". Fine.
- Fountains: not mentioned: 28 (lose 10% of gold) is the only roll that costs gold; a hero with a stack of gold should drop it first? No, only 1 in 30. Fine.
- Vaults: "100 gold weighs one unit" ok ((n+50)/100). The guard arrives at 30, then 45, 60 inside; ok. Only counts while you are in the vault room.

Voice and rules (violations)
- 03: "the study found no sign of players staging it" ("the study" is undefined); "Some players found something stronger" (vague); heading "What ascenders buy and sell" and "Armor from shops: cheap, and a BUC test" are topic headings. 
- 05: "The gold audit counts 49 vault visits" (internal artifact name; say "The recordings show"); "The first figure shows the overlap" (there is one figure).
- 04: heading "How much, and when", "Sinks": topic headings; "Looking at the dip prompts," (ok).
- Chapter 03 has no em-dashes or account names. No source identifiers in prose ("Klunk" and "Flupp" are in-game messages). No hype. 
- First-person singular "I could not explain why" is used once (05); other chapters use "we" or no pronoun. Decide.
- The three chapters run 1,100 to 1,650 words including audit comments (about 350 words each are invisible), i.e. about 800 to 1,300 visible words vs the 2,500 to 3,500 target. Not a defect for terseness, but the omissions below would fit.

Structure
- Shops: order stats, then the pet, then credit, then armor, then advice reads well. The credit-trick section is the longest and rests on 3 ascender games from 2 accounts; consider cutting it by a third and moving the hazard (debt) forward. The credit section is also the thing a reader will remember, so the caveat "most winners skip it" should come first.
- Shops: "Shops are not where the money comes from" should come before the pet section only if the lead figure were about gold; keep, but it duplicates book line 460 (chapter 07) almost word for word: cut one.
- Shops: advice "Stand at the door and let the pet shop" is not shown to cause ascension (survivorship: the thefts are a handful of items, 30 across 262 games). Phrase as a free bonus, and add the risk: the shopkeeper does not charge for what a pet carries out, which the audit says it did not verify; do not sell that claim.
- Fountains: lead figure is a dot plot of cell use rates; the strong message ("dilution and blank paper by dipping, Excalibur odds") is not in the figure. The decline with depth (24% to 11%) is the best candidate for a lead figure.
- Vaults: lead figure is honest, intervals shown, n per row, caption matches ("about one level in five") but the caption's "heist, not guard" is not shown in the figure.

Figures
- shops-by-dlvl: legible, n shown, honest; mixing rate rows and a count row in one heat scale is slightly confusing (18 pet thefts dominates the colour). The Dlvl 7 value of 2.1 sales and Dlvl 8's 0.1 are single-shop effects (156 vs 7 sales); a note "a few shops drive single cells" would be honest. Suggest 2 to 9 only plus "10 to 14" pooled.
- fountains-use: legible, intervals and n shown. n repeated five times on the right is clutter; one n per feature is enough. "cell used at all" overlaps visually with "dipped into". Consider ordering by size.
- fountains-dipped: fine; long sword 9% and 15% is sensible; caption "Seven in ten" ok for ascenders only (69% near).
- vaults-robbed: the 15 to 19 interval runs from 0% to 69% with n=12 and visually dominates; ok since honest.

Missing a reader would expect
- Shops: price identification procedure and sell-versus-offer quirks (a quarter of shopkeepers lowball unidentified non-gems; unidentified gems fetch only 3 to 8 zm; shopkeepers run out of cash: a poor shopkeeper offers credit at 90%); Izchak; Minetown shops; the pick-axe rule; the shopkeeper blocking the door when you carry a pick-axe; how to sell big items to a poor keeper. 
- Shops: gems sell only to general stores in practice.
- Fountains: what quaffing actually risks and offers (water demon, snakes, nymph, curse items, wish from a demon at the same odds); fountain dip to uncurse is only 4/30; Minetown; the 5.0 differences (none stated in these three chapters, though the book promises them).
- Vaults: how the guard behaves once he arrives (drop gold, follow through the corridor); repeat entries (leaving resets the timer, so in-and-out trips are free); closet/teleporter vaults ("ad aerarium"); that a wand of digging zapped sideways makes the opening; that vault walls can be reinforced by Croesus-type tricks (not).
- Vaults: no mention that the hero must be outside to hear a sound and that gold stays heavy (done).

## Summary of traceable checks
Numbers verified exactly: 583/683 purchases and sales, 40 and 44 players, medians 67 and 23, class shares, 3.3% (1.7-5.2), 15% (29 in 10 games), 57 of 99, 16 and 28% (20-37), 27 of 89, 30 and 41 thefts, 22 and 18 on Dlvl 2, 26 of 41, 7.6 and 4.5%, 134 pieces 88%, 23 of 30, 938 altar tests, 53 armor pieces, 8,613 = 4,372 + 4,241; 1,524 cells/612 levels/75 games, 34% and 12% and 11.5% and 0.6%, 23 of 75, depth and XL shares, 383 prompts 71/9/9, sinks 3.4% 5 of 58, 10 of 334 and 7 blessed; 387/65/204/42/20.6%/30/14.7%/36%, depth and near-ascender shares, roles, 49 visits 183,619, 94 and 433,250, 9.5%, 130 of 142, 96%.
Mechanics verified in source: fountain dip sequence, Excalibur conditions, water demon wish odds, dryup, sink kick odds, ring down sink, vault sound odds and wording, vault gold formula, guard timer, Croesus answer and alignment loss, credit and costly_gold, pet pick-up and drop odds, set_cost.
