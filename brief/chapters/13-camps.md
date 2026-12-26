## Camps and long stays

<!-- audit
2026-12-26 second pass: artifact.c mk_artifact and pray.c bestow_artifact rechecked: the sacrifice value is passed as max_giftvalue and an artifact whose gift_value (minimum sacrifice value, include/artilist.h: Grayswandir 10, Stormbringer 9, Magicbane 7, Giantslayer 4) is above it cannot be chosen unless it is the role's own (5.0 change); a gift sets the timeout to rnz(300 + 50 x artifacts in existence) (not the 350 of a prayer); sacrifice_value reduces a partly eaten corpse and always counts an acid blob; each offering cuts the timeout by value*300/24 (500 for chaotics) = 12.5 or 20.8 per point; 'hopeful feeling' also adds one Luck when it is negative, 'reconciliation' sets negative Luck to 0 (pray.c dosacrifice). onscary: a blind or peaceful monster also ignores Elbereth, and the scroll of scare monster (see the Sokoban chapter) is a different case. Camps: the six longest camps are four from one near-ascender account plus one each from two ascender accounts (pipelines-summary.json camps_longest, all Mines); camps_by_account_top gives 16 for that near account and 12 and 5 for two accounts whose games are nearly all ascensions (xlog: 29 of 33 and 6 of 41), so the ascender camps are a few players' habits too. Altar-use dates and the 'ten or more offerings' medians (25,356 and 10,233) and episode medians (33,000, XL 17-18) are dropped: cumulative counts start when a recording starts and ascender recordings are mostly late pieces, so they date the recordings. data/elb2-summary.md (Elbereth rebuilt on the 'Elb' prompt prefix): one ascender account supplies 91% of 4,522 screen-counted ascender engravings; first Elbereth median turn 893 (n=31 pieces, 19 accounts, Wizard-heavy) against 1,342 near; per-stage shares similar between groups; engraving is mostly routine at full HP. Used with those caveats only.
2026-12-26 numbers: data/pipelines-summary.md and pipelines-summary.json: camps = 2,500 or more turns on one level inside one recording piece; 62 ascender camps (21 accounts), 55 near-ascender camps (26 accounts); classified 92% and 98%; main label counts ascender: Sokoban puzzle work 21, altar or temple work 18, heavy fighting 7, buying protection 4, shop trading 2, quiet 2, dilute/blank 1, searching 1, Elbereth rest 1, unexplained 5; near: altar 28, Sokoban 14, fighting 6, dilute/blank 3, shop 2, protection 1, unexplained 1. Branch: ascender Sokoban 20, Mines 20, main Dlvl 1-9 8, main 10-25 5, Castle/Valley 5, Gehennom 3, unknown 1; near Mines 28, Sokoban 14, main 1-9 7, 10-25 4, Castle/Valley 1, Quest 1. Busiest account has 16 of the 117 camps (near-ascender). Pipeline ratios (altar sacrifice run 42 of 214 against 55 of 308, ratio 0.9 with interval 0.3 to 2.9; Elbereth cluster 32 against 62, 0.5, 0.3 to 0.9; episode median turn and XL: sacrifice 33,130 / 17.5 against 9,062 / 9). data/altar-summary.md: first offering median turn 7,243 (ascenders, 61 of 142 games seen) against 6,045; streak median 2, 25% reach 4+, max 41; altar with 10+ offerings: 33% of ascender offering games at median turn 25,356, XL 14, against 27% at 10,233, XL 9; gifts: 277 of 312 ascender dumplogs, mean 2.2, first at median turn 12,815 (near 9,379). data/extras-summary.md: Elbereth episodes 306 ascender (26 accounts), 634 near (50); purpose escape 0.46 against 0.63, work-camp 0.17 against 0.07, median stay 5 to 6 turns, only 10% and 13% start below half HP, heal 3 episodes in all, no ascender episode over 5 engravings.
2026-12-26 checked in upstream src (pray.c, monmove.c, mon.c):
- Sacrifice value is the corpse's monster difficulty + 1, and counts only if the corpse is no more than 50 turns old (sacrifice_value). Each offering at a co-aligned altar with prayer timeout above zero cuts the timeout by value*300/24 (500 for chaotics); "hopeful feeling" = still above zero, "feeling of reconciliation" = reached zero.
- With the timeout at zero (and no anger), an artifact gift is possible when XL > 2 and Luck >= 0, with chance 1 in 6 + 2*gifts*(artifacts in existence); otherwise Luck rises by value*10/48, capped by the value and by current Luck ("four-leaf clover").
- A successful prayer resets the timeout to rnz(350), plus rnz(1000) more each for being a demigod or Hand of Elbereth.
- Elbereth (onscary): ignored by humans (@), unique monsters, minotaurs, shopkeepers in shop, guards, priests in temple, blind or peaceful monsters, and not in Gehennom or the endgame; Angels, lawful minions, the Wizard and Riders are never scared. Attacking with a melee or other attack while standing on it erases it (setmangry: "You feel like a hypocrite", -5 alignment, "The engraving beneath you fades"). A scared monster flees for rnd(10), one time in 7 rnd(100) turns.
Left out: why near-ascenders camp more in the Mines (a few accounts); reasons for the deep camps below Dlvl 25 (labels not in the summary); median camp length by group.
2026-12-26 rewritten for readers: cut from visible text: camp counts, account counts, label shares, ratios, intervals, first-offering and first-Elbereth dates, recording caveats, near-ascender comparisons, 12.8k gift date.. Heading ids unchanged.
-->

{{figure:camps}}

*Ascenders spend their long stays on Sokoban puzzle work and altar work, about a third each, and a third of them in the Mines.*

Ascenders stay put only when something is being made: Sokoban puzzle work and altar work are most of their long stays. Almost none of them camp to rest or search. Camp where you are producing something, and leave when it stops.

### Where the stays are

Sokoban and the Mines are a third each of ascender long stays. In Sokoban the stay is the puzzle itself: see [Sokoban](#sokoban). In the Mines it is the temple, the altar work below.

### An altar camp is a timeout drain, then a gift roll

A long altar stay is a run of fresh kills carried to the altar. Most runs are short (median 2 offerings, a quarter reach 4 or more); the longest recorded was 41. By the end, 277 of 312 ascenders had an artifact gift, a mean of 2.2.

Bring corpses fresh. Only a corpse up to 50 turns old counts (an acid blob corpse always does), and it is worth the monster's difficulty plus one, less if it is partly eaten. Each offering at a co-aligned altar cuts your prayer timeout by about 12 turns per point (about 20 if you are chaotic). "A hopeful feeling" means the timeout is still above zero; "a feeling of reconciliation" means it just reached zero. Both also repair bad Luck: hopeful adds a point if Luck is negative, reconciliation sets negative Luck to zero. That is the quick way to undo a Sokoban slip. Do this only at an altar of your own alignment: see [Altars](#altars) for what the others do.

Once the timeout is zero, the next offering can bring a gift, but only if you are above level 2 and your Luck is not negative, and the chance is one in (6 + 2 x the gifts you already have x the artifacts in existence). The first is one in six and the odds fall from there. In 5.0 each artifact also has a minimum sacrifice value: the game will not pick one that needs more than the corpse is worth (unless it is your role's own). Bring fresh, difficult corpses for the gift roll, because a cheap corpse can spend the roll on nothing. A gift sets the timeout to a random number near 300 plus 50 per artifact in existence. If there is no gift, Luck rises, never past the value of the corpse.

A successful prayer resets the timeout to a random number around 350, and making holy water on the altar ([Holy water](#holy-water)) needs one successful prayer, so the water and the gift share a timeout. Plan them together. There is no way to read the timeout directly; the offering messages are how you find out.

### Elbereth is for pausing

Ascenders engrave Elbereth to work, not to heal: reading, writing or casting while standing on it, or backing off from something. Stays are short, five or six turns, and few start below half HP. Nobody in the data used more than five engravings in a row.

It stops most things that walk, but not humans, minotaurs, shopkeepers or guards, nor blind or peaceful monsters, and not at all in Gehennom. Attacking while you stand on it erases it and costs you about five alignment. Use it to pause, not to rest.

### What to do

- Camp where something is being made: an altar with fresh corpses, or a level of Sokoban.
- Do not camp to wait or search.
- Plan an altar stay around the prayer timeout and the gift roll, and leave when it stops producing anything.
