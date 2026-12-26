# Review: chapters 06 Altars, 07 Mines and Minetown, 08 Holy water

Method: numbers checked against data/altar2-analysis.json, altar-summary.md, events-progression.{md,json}, gold-audit-protection-rows.json, gold-summary.md, shopgold2-summary.md, pipelines-summary.json, firsts-summary.md, armor-summary.md. Mechanics checked in nethack-c/upstream/src (pray.c, priest.c, potion.c, trap.c, fountain.c, do.c, u_init.c). Figures rendered with rsvg-convert and viewed. Assembled book re-run to get heading ids. Voice: no em-dashes, no source identifiers, no account names in visible prose (clean).

## BLOCKER

B1. ch07, "The first purchase is bought with early sales; the rest with deep gold."
Data: shopgold2-summary says honest sales are 15% (ascenders) and 12% (near) of early protection money, plus a credit trick 25% and 9%, from 29 and 74 purchases in 10 and 21 games. Sales are a minority of the first purchase and the trick figure rests on 3 or 4 accounts. The sentence contradicts the paragraph above it.
Replace: "In games recorded from turn 1, honest sales pay 15% of early protection money for ascenders (12% for near-ascenders); a credit trick pays another 25% (9%), mostly from three or four players. Most early money is floor gold."

B2. ch06 lead caption: "mostly at Minetown early or at a plain altar later" and What-to-do "Camp at the Minetown altar if it is yours".
Data (altar2-analysis): of 60 heavy ascender altars 40 are plain main-dungeon altars and 11 Minetown. Of ascender games that saw an altar, 35 of 93 (38%) camped at a main-dungeon altar against 11 of 71 (15%) in the Mines. Near-ascenders camp in Minetown more (18 altars, 75 games) than ascenders do, and nothing links Minetown camping to winning. The advice runs against the chapter's own table.
Replace caption: "Ascenders camp at one altar for a dozen offerings, usually a plain altar they return to late, sometimes Minetown's early; ..." Replace the advice with: "Sacrifice wherever you have a co-aligned altar. Minetown's is early and convenient (ascenders who camped there started near turn 6,000, XL 7), but most heavy camps are elsewhere and the data show no benefit to either."

B3. ch06, "A negative alignment record changes the rite entirely: the altar converts you, once, at a cost of 3 Luck and 300 turns on your prayer timeout."
Checked in pray.c offer_different_alignment_altar: this is the branch for a cross-aligned altar when alignment record is negative. If you have already changed alignment once (or the altar is Moloch's) it instead rejects you: Luck -5, god anger +3, alignment -5, Wis -2, angrygods. More important: ch15 says a changed alignment closes the Quest for good. ch06 never says so.
Replace: "On another god's altar with a negative alignment record the offering converts you, not the altar: Luck -3, 300 turns on the prayer timeout, and a changed alignment closes the [Quest](#quest) for good. Do it a second time and the altar rejects you instead: Luck -5 and an angry god. Fix your alignment first by killing hostile monsters."

## MAJOR

M1. ch08 "Pile your unwanted potions into stacks, dilute them twice at one fountain".
Only identical potions (same type, same blessed/cursed state) stack; each distinct stack costs two dips, and a fountain dries on 1 in 6 to 1 in 3 of dips. "12 unwanted potions in two dips" is true only of 12 identical ones.
Replace: "Each separate stack takes two dips, so dilute the biggest stacks first. A pile of twelve different potions is twelve stacks and about twenty-four dips."

M2. ch08 "There are two ways to get them, and both are the same trick." Then three methods follow (dilute, altar prayer, multiply with holy water), and dilution only makes plain water. Replace with: "Plain water comes from diluting potions twice. Holy water comes from an altar prayer, or from dipping plain water into holy water."

M3. ch08 first-holy-water figure and text. The detector (firsts-summary) is "holy water by altar prayer or dip-water". It reads message text only, never checked on frames, and the pipelines detector also counts the black glow of unholy water (audit says so; the visible text does not). The lead and figure call it "first holy water made". Say in one line that these are first sightings, counts include some unholy water, and "dip-water" may mean using holy water, not making it.

M4. ch07, "What they do differently is the money: they buy protection from the priest late..." and "The priest is paid late".
events-progression matched: priest protection ratio 0.92 (0.32 to 2.08), no difference by depth. "Late" is in turns, and ascenders spend about 19,000 more turns in the game. The "first purchase" medians are 12 vs 17 games. The purchase table (108 and 107 purchases) comes from about 22 ascender and 31 near-ascender accounts (rows carry "game" = account), which the text does not say. Soften the lead to: "Ascenders buy protection at the same rate by depth as near-ascenders; in turns they buy later because they play longer." Say "about 22 players".

M5. ch07 What-to-do: "Ascenders typically came back at XL 14 with about 6,000 gold, and again a few thousand turns later." The median purchase is Dlvl 12 and 41% (43 of 104) of those with a known level are at Dlvl 5 to 8. "Came back" (to Minetown) is not supported. Replace: "Ascenders typically bought at XL 14 with about 6,000 gold, at median Dlvl 12, and a second time about 4,700 turns later; the rows do not say which temple."

M6. ch07 "Keep your gold in a bag. When you have the second number for your level, take that out and nothing more". The quote is redrawn at every chat (150 to 250 per level, doubled), so carrying "the second number" for 400 a level can fall short. Also asking and then answering 0 or escaping counts as a cheapskate (priest_talk: offer 0 increments the cheapskate count, +40 per level on every later quote); the chapter says only that you lose alignment. Replace the advice: "Take out 500 gold for each level you have reached (the dearest quote) and no more. Do not chat to peek at the price: an offer of 0 or a Cheapskate answer raises every later quote by 40 gold per level."

M7. ch06 omits a risk the audit lists: a successful or failed conversion can summon a hostile minion (rnl(XL) > 6 and a high alignment record: 3/4 of the limit on success, 7/8 on failure). Chance rises with XL, so "do it at XL 8 or more" does not make it safer. Add: "A high alignment record and a high level also raise the chance that your offering brings a hostile minion of the altar's god."

M8. ch06 omits the traps that make sacrifice go wrong: offering your own race (infamous offense, Luck and alignment penalty), a former pet ("So this is how you repay loyalty?", aggravate), a unicorn of your own alignment (-1 Wis, bad Luck), and the stale corpse that does nothing. A reader at an altar needs these three lines more than the table. (Verified in pray.c eval_offering, offer_corpse, sacrifice_your_race.)

M9. ch06 "Near-ascenders ... reach Minetown earlier (median turn 3,900, XL 6 to 7)". The 3,900 is the median first offering at a heavy Minetown altar (altar2 median_t0 3,882), not arrival; the arrival median in ch07 is 3,273 for others. Replace "reach Minetown earlier" with "start offering there earlier".

M10. ch06 "The most at one altar is 70." altar2-analysis: unplaced ascender altars reach 240 offerings, and near-ascender 283. Replace "The most at one altar is 70 at a placed altar; one unplaced altar has 240."

M11. ch06 "Most of the payoff is gifts. ... 277 of 312 (89%) ..." Other chapters/data give 92% ascender and 83% others for "first sacrifice gift" (events-progression, 13,100) and ch00 uses 13,100. ch06 says 12,800. Pick one and explain denominators (383 dumplogs vs 312). "Most of the payoff is gifts" is a claim with no comparison to Luck or timeout: delete or say "The count we can see is gifts". "Ascenders are later and collect more; this is not matched by depth" is unclear: say "not compared at equal depth".

M12. ch06 vs ch00/events-progression: conversion. events-progression.md says 17 ascender games converted an altar at median turn 6,000 (XL 7, Dlvl 5), success 22 of 50 tries; ch06 (altar2) says 18 games tried, 10 succeeded, 15 of 28 clear tries, median turn 8,000, XL 8. ch00 line 6 uses 5,960 and n=17. Two detectors, two answers; the book must pick altar2 and say so, or harmonise ch00.

M13. ch06 "a try works as often as the formula says" with n=28 and 44: the 90% intervals (37 to 71%, 50 to 79%) include almost any rate between 40% and 70%; "as often as the formula says" is too strong. Replace: "Observed rates sit inside the range the formula allows, with wide margins."

M14. Broken anchor, ch08: "[Fountains](#fountains)". The heading is "Fountains and sinks", id fountains-and-sinks. Fix to (#fountains-and-sinks) or add {#fountains}.

M15. ch06 audit says altar identities are not spot-checked, and 343/689 offerings are unplaced; the visible table presents Minetown/plain/temple counts. The phrase "as far as I can place them" is the only warning. Add one sentence: "Placement comes from the dumplog and message cues and has not been checked frame by frame."

M16. Missing: the chapter-6 advice to "use every altar to test curse state... costs no turns worth counting" omits that dropping takes a turn per drop and items can be picked up in one move; plus you can drop a whole pack with D. Minor but the actual non-obvious tip (drop everything with D, pick up all) is missing.

## MINOR

- ch06 "Half the games that offer at all settle at one altar": 49 of 103 and 75 of 153 (altar2) vs altar-summary.md 51 games and 34 games with 10+; chapter uses 31 for ">=10". Two files, two definitions (first-reaching vs max). Fine, but note it.
- ch06 "a kill came within 5 turns of the offering: the corpse is fresh": the data show a kill within 5 turns of an offering, per streak; "so the corpse is fresh" is inference. Say "usually a fresh kill".
- ch06 "the plain altars are mostly return trips ... The data do not say why they return." The return-trip reading itself is a guess (18 of 40 at Dlvl 1 to 5 with late first offering); say "look like return trips".
- ch06 "Ascenders tried to convert one in 11% of those (interval 7 to 16%)": say 90% interval.
- ch06 "Sacrificing well": the order "softens an angry god; lowers a running timeout" skips the alignment step (negative record: "partially absolved"). Chaotic heroes get 2/24 not 3/24 anger reduction and 500 not 300 timeout per value/24. Add "(chaotic heroes: about 21 turns per point)".
- ch06 "only corpses do anything": the Amulet of Yendor and fake amulets also do something (pray.c). Fine to keep, but "only corpses and amulets" is exact.
- ch06 audit says "bestow_artifact: needs XL above 2": the text says "XL 3 or better": correct.
- ch07 "The first buys a blessing (a spell of clairvoyance)": it is a timed clairvoyance intrinsic, not a spell. Replace "a spell of clairvoyance" with "a few hundred turns of clairvoyance".
- ch07 "The median ascender game has 2 purchases (most 11)": "most" = maximum; write "up to 11".
- ch07 "Everyone goes to the Mines": the data show 382 of 383 ascenders; "others" are 569 of 571. Fine.
- ch07 mixes cohorts: "other deep games" (571) in the stage numbers, "near-ascenders" (460 recordings) in purchases. Say so once.
- ch07 "each further payment of that size adds 1, always until you have 9": correct, but also note first payment gives 2 to 4 at once, so the first purchase is best value; the text buries this and its own advice ("buy early") would be stronger with it.
- ch07 "Pay at least the second and less than three times the first": the prompt quotes both values already multiplied by the quantity; say "the larger quoted number".
- ch07 TODO-data list in the body shows missing content (Mines levels, pick-axe, hostile gnomes, Mines' End).
- ch08 drinking: "Drinking holy water cures sickness and lycanthropy ... chaotic heroes take 2d6 instead": a chaotic hero is still cured of lycanthropy (and loses nothing else); only the sickness cure is lost. Correct to: "chaotic heroes, undead and demons take 2d6 and get no cure for sickness".
- ch08 "The first uncursing dip comes at turn 10,400 ... later than near-ascenders' 6,400": the matched ratio of uncursing dips is 1.5 (0.9 to 2.3), includes 1. Fine as stated but the chapter should not suggest ascenders are more careful: "94% vs 81%" is 48/51 vs 34/42 from 31 games.
- ch08 "98% of ascenders carry some at end" is shown in the caption but not the figure.
- ch08 "hold two or three potions back for emergencies": for what? Name the emergencies (uncursing a cursed levitation item, a cursed Amulet, blessing a luckstone) or cut.
- ch08 "dilute twice at one fountain" conflicts in spirit with ch07 "Do not dip in Minetown fountains"; ch08 does not say the Minetown warning. Add "not in Minetown" once.
- ch08 "about ten a game": 1,374 / 133 games = 10.3; fine.

## Numbers spot-checked and found right
ch06: 103/334, 153/460, first offering 7,243 and 6,045 (Dlvl 4, 5; XL 5, 6; 61/142 and 98/207), 464 streaks, 25% >=4, 8% >=10, 50%/59% kill within 5, table 40/11/4/5 and 12.5/12/12/17 and 22,301/6,039/56,865/24,645, near 101 = 35+18+2+41+5, 18 of 40 at Dlvl 1 to 5, 71 and 11, gifts 277/312 and 207/250, 2.2 and 1.9, 162/322 and 138/449, 11%, 6%, 20%, 14%, 15/28, 29/44, expected 57% and 61%, formula percentages (7/13, 10/16, 12/18, 16/22), 25 of 30 outside a temple.
ch07: 1,160 (716 to 1,883; 382), 1,197, 3,502 (2,462 to 5,118), 3,273, 382 of 383, 13,800, 9,600 to 19,600, 12,300, 338 of 383, 13,245/Dlvl 8/12 and 4,703/Dlvl 7/17, 6,133/XL14/27,831/Dlvl12 and 3,600/XL9/7,561/Dlvl7, 83 of 108 and 88 of 107, 43 of 104 (median 16,443) and 65 of 107 (5,093; median offer 2,366), source mix 18/16/14/14/4/4/21, 62/55 camps, 20/28 Mines camps, 18/28 altar camps, choedev 16, 83% and 66% out of a bag.
ch08: 6,765/27 and 4,590/48, 20 of 32 and 25 of 63, 98% vs 74%, ratio 1.896 (0.693 to 4.03), 15 of 214 and 11 of 308, 1,374 in 133 games, 35/17/9/8/5/5, 10,374 (24) and 6,369, 48 of 51 and 34 of 42, 36 of 116.

## Mechanics verified (nethack-c/upstream/src)
Right: conversion odds rn2(8+XL) > 5 and Luck +1/-1, corpse consumed either way, priest angry and made a roaming minion on a converted altar (priest.c angry_priest), temple "forbidding feeling" vs "sense of peace" tests, altar drop flash (do.c; any altar, not blind), gift 1 in 6 + 2 x gifts x artifacts with XL > 2 and Luck >= 0, timeout rnz(300+50 x artifacts), confused or stunned cannot offer, value = difficulty + 1 within 50 turns, timeout cut value x 300/24, Luck gain value x 10/48 capped at the value, protection quote and cheapskate arithmetic, ulevelpeak, money_cnt ignoring bags, fountain dip chain (water_damage with force, half stop, rnd(30) effects, dryup 1 in 3, town warning), double-dilution to water, scroll fade, acid destroyed, H2Opotion_dip colours, holy water on whole stack and one potion used up, water_prayer on co-aligned altar only (p_type 3), cross-aligned altar curses water and p_type 2 gives rnz(250), Luck -3, gods_upset, Priests start with 4 holy waters.
Wrong or misleading: see B3, M6, M7, ch08 drinking (minor).

## Voice and rules
No em-dashes, no source identifiers, no account names, no contest/judge mentions, no (GOOD)/(BAD) in visible text. Phrases to trim: "Prices are tidy", "Two things stand out", "Camps are a minority taste", "The fountains do not forgive" (heading), "Pray only when it is safe." (filler, ch07), "That is early, cheap and the same for both groups" (ch06: the groups differ by 1,200 turns), "this is not a thing that separates them. It is a thing nearly all of them have." (ch08, slightly arch). "unplaced" needs a plain gloss on first use. ch06/ch07 each run about 1,750 words, shorter than the 2,500 target: that is fine, but they spend space on camp statistics instead of mechanics.

## Structure
- ch06 order is stats, mechanics, advice, but mechanics repeat statistics (conversion odds stated twice, once from data and once from the formula). Merge: state the formula first, then the observed rate.
- ch06 repeats ch13 (altar camps: first offering turn, offering counts). Keep the camp numbers in one chapter and link.
- ch07 is half a priest chapter. Missing: Mines for a non-gnome or non-dwarf hero (hostile gnome hordes, how to take a pick-axe from dwarves), the Minetown shops and watch (do not dig walls or doors; do not anger the watch), Mines' End luckstone (three layouts, where it is, how to tell it from the gray stones) since the stage table is there, what Orcish Town does to temple and shops. The ch07 title promises these.
- ch08 is the strongest of the three; "Using it" and "Do not dip into unknown water" are the useful non-obvious parts. Cut "When and how much" paragraph on batches (15 of 214 vs 11 of 308 includes unholy water).
- Advice resting on no-difference data: ch06 Minetown camping, ch07 "buy early", ch08 "make your first batch ... median is XL 8". Each should say the data show no difference between winners and near-winners, only what winners did.
- Partial recordings: ch07 protection table (22 accounts), ch08 reads (31 games), ch06 conversions (18 games) deserve one "from N players" clause each.

## Figures
altars-heavy: legible, honest axes, n=60 and 101 shown. Problems: panel A stacks dots with no count axis, so the 240-offer altar looks like the 4-offer ones: size or label by offering count. Plain altars and temples are not distinguished (only Minetown is coloured). Panel B plots tried/converted but the caption line says tries "work at the formula's rate": show the expected rate as a tick. Add 90% interval wording to the legend (it is in the footnote).
mines-minetown: legible. Panel B has no legend (subtitle carries it), "11 purchases above 20,000 are off the chart" hides the high end of the main claim; use a log axis or a break. The band uses level at purchase while the text says highest level reached: say so in the caption (the footnote does). Panel A has no interval for the protection row (stated in footnote). The chapter's lead caption "pay the priest later and richer" is not what the figure shows for matched depth.
holy-water-firsts: the label "Sokoban in" collides with "first marker scroll" at the top (overlap at about turn 10,000); the marker line is unrelated to holy water. "Sokoban in" should read "Sokoban entry". Vertical lines are not said to be ascender medians. The figure shows first sightings, not "first batch made" (see M3). Panel B: "a potion" may include water; the footnote says so, good.

## Cross-links
Resolve: #altars, #holy-water, #shops, #armor-and-enchantment, #the-marker.
Broken: #fountains (ch08), see M14.
Add: ch06 should link to [Quest](#quest) (B3); ch07 and ch08 should link each other for the Minetown fountain warning; ch06 and ch08 for the prayer timeout (the opening chapter states the numbers).

## What a reader would expect and does not find
Unicorn, same-race and pet offering penalties; how to get the corpse to the altar (kill it on the altar, carry light corpses, ice boxes); how to tell your own god's altar before you step on it (look with ;, or the temple message); what the first gift is (role-specific); that sacrificing resets nothing about Luck timeout without a luckstone; what Orcish Town does; Mines' End luckstone practicalities; unholy water uses (rarely wanted); a short note that dropping items on an altar is the only free BUC test in the game.
