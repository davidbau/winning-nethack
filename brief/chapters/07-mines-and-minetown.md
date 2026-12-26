## The Mines and Minetown

<!-- audit
2026-12-26 data: data/events-progression.md and .json (stage medians and quartiles: Mines, Minetown, luckstone, first protection from start), data/gold-audit.md and gold-audit-protection-rows.json (every protection purchase: offer, XL, Dlvl, turn), data/gold-summary.md (protection table: median offer, XL, turn, share covered by carried gold, purchases per game), data/shopgold2-summary.md (CORRECTED traceback of protection money; the earlier shopbag and gold tables are not used), data/pipelines-summary.md (camps), data/altar2-analysis.json (Minetown altar camps).
2026-12-26 caveats: recordings are partial, so counts are floors. Dlvl 5 to 8 is where Minetown can be, but the same depths can hold a main-dungeon temple, and the purchase rows carry no branch; "Dlvl 5 to 8" is therefore a hint of Minetown, not proof. The purchase rows' "game" field is an account name; I do not quote game counts from it. The 108 purchases are "confirmed or probable" (36 confirmed by the priest's reply).
2026-12-26 C source (nethack-c/upstream):
- priest.c priest_talk: suggested = u.ulevelpeak x rn1(101, 150 + 40 x cheapskate_count), i.e. 150 to 250 per level reached at most; quan = carried gold / (3 x suggested), at least 1; the prompt quotes suggested x quan and twice that; an offer of at least 2 x suggested x quan and under 3 x suggested x quan gives one pass of the protection loop per 2 x suggested; the first pass sets protection to 2 to 4 (rn1(3,2)) if there is none, later passes add 1 (always below 9, then 1 in the current value, to 20); a smaller offer than suggested x quan is "Cheapskate" (count +1, so +40 per level next time) if you could afford twice the offer, otherwise a thank-you; offering 0 costs 1 alignment if co-aligned. money_cnt (hack.c) counts only the loose gold in the main inventory: gold in a bag is not counted.
- pray.c angrygods: sets u.ublessed = 0 first (all divine protection lost on any angry-god result).
- dat/dungeon.lua: Minetown is Mines level 3 or 4 (base 3, range 2) with 7 variants; dat/minetn-1.lua is Orcish Town (shopkeeper corpses, iron bars, orcs, an aligned-cleric corpse instead of a priest, altar commented "defiled; useful for BUC but never coaligned"); minetn-2 to 7 place a temple altar with align[1] of a list shuffled in dat/nhlib.lua (law, neutral, chaos): one in three for a given hero.
- fountain.c dipfountain and dryup: a dip of a non-Excalibur item calls water_damage (force); if it did something there is a 1 in 2 chance of stopping there; otherwise rnd(30) picks an effect (21 water demon, 22 water nymph, 23 water moccasins, 28 gold loss); after those dryup runs: a 1 in 3 chance of drying (always once warned); so a dip that did something dries it 1 in 6 of the time, one that did nothing 1 in 3. In a town (in_town) the first time it would dry, a peaceful watchman in line of sight yells "Hey, stop using that fountain!" and the fountain is marked warned (if none sees you, "The flow reduces to a trickle"); after that it dries on the next dryup and angry_guards runs. A successful Excalibur dip in town also angers the guards.
- priest.c priest_talk: the protection branch does not test the priest's alignment; a cross-aligned temple priest sells it too (he must be peaceful and in his temple).
2026-12-26 (second pass) rechecked after review. priest.c priest_talk read again: the cheapskate count is kept per priest (EPRI); offer 0 or Escape (bribe returns 0) adds 1 and costs 1 alignment if co-aligned; an offer below suggested x quan adds 1 only if gold carried exceeds twice the offer; protection needs an offer of at least twice the first quoted number and less than three times it, so 500 per level in loose gold gives quan 1 but the buyer must still type the second quoted number (an offer of three times the first number or more buys nothing); an offer at or above the gold carried is capped to all gold. Clairvoyance is HClairvoyant incremented by 500 x offer / suggested up to double: a temporary intrinsic, not a spell. In the stage rows "others" are the 571 near-ascender dumplogs; the purchase rows (108 and 107 purchases, 37 and 45 games) come from 22 and 31 accounts. shopgold2-summary.md: honest sales 15% (29 purchases, 10 games) and 12% (74, 21 games) of early protection money, trick 25% and 9% (mostly three or four accounts). events-progression matched: priest protection ratio 0.92 (0.32 to 2.08), no depth difference. Median purchase Dlvl 12; 43 of 104 with a known level at Dlvl 5 to 8; rows carry no branch, so a trip back to Minetown is not shown. Mines content from C: makemon.c m_initweap (dwarf: 3 in 4 get no weapon-and-shield set, of which 1 in 3 gets a pick-axe = 1 in 4 of all dwarves; mattock 1 in 4 x 1 in 2 = 1 in 8), role.c (gnome and dwarf heroes: gnomes and dwarves are "lovers", mostly peaceful), dig.c watch_dig (one warning, then arrest; walls, doors, fountains, trees in town; zapped digging arrests at once), dat/minend-1/2/3.lua (seven niches and a shuffled place list; treasure chamber at x 69-70, y 4-5; three corner spots with level teleporters at two of them), dat/minetn-1.lua Orcish Town. Not verified in this pass: how many Catacombs undead there are (left out).
LEFT OUT as unverified: purchase timing relative to the first visit of a given game (rows do not carry visit order); how many ascenders enter the temple on first arrival; shop behaviour in Minetown specifically.
2026-12-26 v2 refresh (data/v2/group1-compare.md ch07, shops-compare.md, gold-audit.md, group1/events-matched.json; rawN, legacy 80x24 out; dd variant): depth-matched protection ratio 0.92 (0.32 to 2.08) -> 1.32 (0.85 to 1.85), tty 1.35: direction flipped, interval includes 1, "buy at the same rate" still the only reading and no sentence in the text rests on it. First priest protection in games recorded from the start: ascender 13,245 (12 games, Dlvl 8) -> 11,904 (23 games, Dlvl 6), near 4,703 -> 4,785 (40 games): updated in the figure only; the visible 17,600 first purchase (protbuy, dumplog end state) is not a rerun output and stays. Protection purchases (all, confirmed or probable) ascender 108 -> 155 (raw 207), median offer 6,132 -> 5,456, median XL 14 -> 12, turn 27,831 -> 23,714, Dlvl 12 -> 7.5; near median offer 3,600 -> 2,669 (tty 3,543; the XL 9 -> 6 change is curses). Visible "XL 12 to 14" kept (12 is inside). Traceback of ascender protection money: monster drops 17% -> 27% (tty 21%), vault 15% -> 13%, Ludios 14% -> 11%, unexplained 13% -> 7%: the visible "floor gold, kill drops, vaults and Fort Ludios" still holds, now with kill drops largest. Protection rows in the figure: 207 and 211 raw rows reduced to 159 and 141 by removing repeats of the same game, offer, level and Dlvl within 300 turns (curses repaint); 125 of 159 ascender rows inside 300 to 500 gold per level. Accounts with a purchase 22 / 31 -> 23 / 37. Camps (pipelines): ascender 62 -> 81 camps, near 55 -> 59 (tty 41 and 53), not quoted in the visible text. Stage medians (Mines 1,160, Minetown 3,500, luckstone 13,800) are dumplog-based and unchanged.
-->
<!-- 2026-12-26 rewritten for readers: protection rewritten from data/protbuy-summary.md (87% of ascenders hold priest points; first purchase median turn 17,600, middle half 11,900 to 21,300; typical final 9 points; any priest sells it: 112 of 135 purchases with known mood were at a forbidding-feeling temple). Dropped the old 13,200 first-purchase figure (wrong, early-biased), the XL 14 / turn 27,800 all-purchase medians, gold-source percentages, Dlvl 5 to 8 purchase counts, camp counts and stage quartiles. -->

{{figure:mines-minetown}}

*Ascenders reach the Mines and Minetown on the same schedule as everyone else. A typical protection purchase costs 300 to 500 gold for each level you have reached.*

About 87% of ascenders end the game with protection from a temple priest, and the first purchase comes late, around turn 17,600 (middle half 11,900 to 21,300). Save gold for it and keep it in a bag until you are at the priest.

### On the same schedule as everyone else

Ascenders enter the Mines at about turn 1,160 and reach Minetown at about turn 3,500. Almost all go. At Mines' End the luckstone comes around turn 13,800, and 88% of ascenders get it; at the end 90% carry it blessed. See [Holy water](#holy-water).

### Protection from the priest

Most ascenders buy it, and they buy it late and more than once. Protection points at the end of the game for those who have any: usually 9, which is roughly six or seven purchases. Typical purchases cost several thousand gold at XL 12 to 14, because the price follows your highest level. Most offers are 300 to 500 gold per level, one point each time.

Any temple priest will sell it, whatever his god. Of the purchases where the temple's mood was visible, most were in temples with a "forbidding feeling": a priest of another god. The temple does not need to be yours; the priest must be peaceful and in his temple.

Money mostly comes from floor gold, kill drops, vaults and Fort Ludios; honest shop sales are a small share. See [Shops](#shops). Ascenders take the gold out of a bag just before they chat to the priest.

### Camps in the Mines

Some players spend 2,500 or more turns on a Mines level, mostly offering at the temple altar. It is a habit of a few players. See [Altars](#altars).

### How the priest's price works

When you chat to a temple priest and have gold, he quotes two numbers. The first buys a blessing: several hundred turns of clairvoyance. The second, double the first, buys protection. Pay at least the second and less than three times the first; type the larger quoted number.

The quote starts from a base: the highest level you have ever reached, times a number from 150 to 250 drawn afresh at every chat. A level lost to draining does not make it cheaper. One point of protection costs twice the base, 300 to 500 gold per level. The first purchase gives 2 to 4 points of armor class at once, so it is the best value you will get; each further payment of that size adds 1, always until you have 9, then less and less often.

The quote also grows with the gold you carry: for every three bases in your pockets the quote asks for one more. Carry less than three bases and the quote is one base. Carry nine and you must pay for three at once. Gold in a bag does not count, so take only what you mean to spend out of the bag before you chat.

Refusing costs. Offer 0 or press Escape and every later quote from that priest rises by 40 gold per level, and at a priest of your own god you also lose a point of alignment. So does an offer below the first number while you could afford twice the offer ("Cheapskate"). The count is kept per priest, and nothing resets it.

### Which temple you get

One Minetown in seven is Orcish Town: no priest, no shopkeepers, an altar that has been defiled (good for testing curses, never yours) and orcs in the street. In the other six the temple altar is lawful, neutral or chaotic at random, so it is yours one time in three. A priest of another god still sells you protection. Only the altar is not yours; [Altars](#altars) says what that means for sacrifice and conversion.

### The Mines for everyone else

If you are a gnome or a dwarf, most of the Mines' gnomes and dwarves are peaceful; killing a peaceful costs Luck and alignment. If you are another race they are hostile, and the first Mines levels are crowded. About one dwarf in four carries a pick-axe and one in eight a mattock; a pick-axe is the tool that lets you dig down.

Minetown has a watch. A watchman who sees you dig a wall, a door, a tree or a fountain warns you once ("Hey, stop damaging that wall!") and arrests you on the next try; a zapped wand of digging gets no warning. When one watchman turns hostile they all do. Minetown's shops are ordinary shops; [Shops](#shops) covers buying and selling.

Mines' End has three layouts, and the luckstone is in a different place in each:

- Mimic of the Mines: the luckstone is in one of seven niches, some behind locked secret doors, with gems and rubies. Mimics pose as other gray stones in some of the other niches, and one niche holds a loadstone.
- Gnome King's wine cellar: the luckstone is in the treasure chamber at the far east end of the level, under a pile of gems.
- Catacombs: the luckstone is at one of three fixed spots chosen at random; its square, like the flint stone's, holds a level teleporter.

A gray stone you cannot lift is a loadstone: kick it first, and never pick up a gray stone you have not tested.

### Fountains in town

Minetown has fountains, and dipping is how you make water for [holy water](#holy-water). The watch notices. A dip dries the fountain with a chance between 1 in 6 and 1 in 3. The first time that would happen, a watchman who can see you yells "Hey, stop using that fountain!" and the fountain is marked. After that, the next dip that gets that far dries it and the watch turns hostile. Dip somewhere else.

### What to do

- Go through the Mines early, as ascenders do, and test everything unknown on the temple altar.
- Plan to buy protection. Keep gold in a bag. To buy, take out 500 gold for each level you have reached (the dearest the quote can be) and no more, chat, and offer the larger quoted number.
- Never offer 0 and never escape out of the prompt: both raise every later quote from that priest by 40 gold per level.
- Any temple will do, yours or not. Buying earlier is cheaper, since the price follows your highest level, but strong players mostly buy late, so do not scrape for it.
- Do not dip in Minetown fountains. If the altar is yours, sacrifice there; if not, read [Altars](#altars) before you convert it.

<!-- TODO-data: how long ascenders stay on each Mines level, whether they clear Mines level 1 and 2 before Minetown, shop and temple visits on arrival, what is sold off; no recorded counts of pick-axe sourcing from dwarves or hostile gnome fights. The events table has timing but not these behaviours; they need a frame or message-context pass. -->
