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
2026-12-26 v2 rerun (native-size tty + curses; camps are 2,500+ turns on one level, so they are not message counts, but curses pieces add camps: tty-only 41 ascender, 53 near): ascender camps 62 (21 accounts) -> 81 (24), near 55 (26 accounts) -> 59 (27). Main labels ascender: Sokoban puzzle work 21 -> 40, altar or temple 18 -> 25, fighting 7 -> 2, protection 4 -> 2, shop trading 2 -> 8, unexplained 5 -> 0; near: altar 28 -> 30, Sokoban 14, fighting 6 -> 5. Branch ascender: Sokoban 20 -> 39, Mines 20 -> 30, main 1-9 8, main 10-25 5 -> 2, Castle/Valley 5 -> 1, Gehennom 3 -> 1; near Mines 28 -> 34, Sokoban 14. Visible: 'a third each' -> Sokoban about half (49%), altar a third (31%), Mines 37%. The old 'five camps at the Castle or in the Valley, three in Gehennom' (not in the visible text) no longer holds (one and one). Busiest account is now an ascender (29 of 81 ascender camps; 15 of the 41 Sokoban work camps are one player's), near choedev 16; six longest camps still Mines. Elbereth-cluster ratio 0.48 (0.3-0.9) -> 0.63 (0.35-1.14), now includes 1, so no 'half as often' claim (none was in the visible text; also removed from ch14). Altar sacrifice runs 0.92 -> 0.81 (0.30-2.78); Elbereth runs of five or more 42 of 214 / 55 of 308 -> 52 of 231 / 63 of 323, ratio 0.78 (0.34-2.09): still equal. Resting or searching camps: 4 of 62 -> 2 of 81 (Elbereth rest). Extras-based Elbereth stay lengths and the 5-in-a-row limit (visible) could not be rerun (needs a native-size 3-square replay of 1,000+ pieces) and are unchanged.
-->

{{figure:camps}}

*Where do winners spend 2,500 turns or more on one level? About half of those stays are in Sokoban and a third in the Mines.*

Leave your books and spare supplies near a coaligned altar. Come back with blank paper, potions to bless and equipment to sort. You’ll have something to do between offerings.

### Winners stay in Sokoban and Minetown {#where-the-stays-are}

In [Sokoban](#sokoban) you can spend thousands of turns on one puzzle. In the Mines, a temple gives you a reason to stay.

### Offer fresh kills, and wait for the timer to clear {#an-altar-camp-is-a-timeout-drain-then-a-gift-roll}

Winners usually make just two offerings in a row. The longest single run was 42, with no gap over 200 turns. You need not wait for a gift every time you visit.

Bring fresh kills to a coaligned altar. Most corpses count for 50 turns. Acid blobs keep. A stronger monster is worth more, and taking a bite first lowers the value. Watch for [the two messages that tell you how soon you can pray](#making-it). A hopeful feeling also repairs one point of negative Luck. Reconciliation clears the whole deficit.

When the timer clears, offer your best fresh kill. From XL 3 with nonnegative Luck, your first gift roll has one chance in six. A weak corpse can waste it. Most artifacts have a minimum sacrifice value. Each gift starts another wait and makes the next gift harder to get.

If you’re hoping for an artifact and can spare the water, keep offering. Praying for water now starts the wait all over again.

### Use Elbereth for a five-turn pause {#elbereth-is-for-pausing}

Winners typically spent five or six turns on [Elbereth](#attacking-from-elbereth-erases-it). Few were below half health when they started. That’s time to read a scroll, write one or heal yourself. Check the floor with `:` to see if the word is still intact.

Most monsters that walk will flee from Elbereth. Humans, minotaurs, shopkeepers, guards and blind or peaceful monsters ignore it. In Gehennom the word has no power. Wait for a gap and step away before you attack.

<!-- 2026-12-27 revision: New dip, request and equipment signals supersede the old grouped target counts. See data/field-notes.md. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: monmove.c onscary, see prayer chapter. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: mon.c setmangry. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: allmain.c u_wipe_engr. -->
