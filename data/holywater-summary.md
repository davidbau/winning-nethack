# Holy water, diluted potions and faded scrolls

Source: rawN per-piece message tables (strong players: ascenders and near-ascenders), scanned by `tools/holywater_scan.py`, summarized by `tools/holywater_analyze.py`. Numbers: `data/holywater-summary.json`.

## Cohort and method

* Cohort as the book's other message-table scans (`tools/enchant_armor_plan.py`): games of 1,000+ turns, accounts over the caps left out. **546 games from 212 accounts** (ascended 281 games / 104 accounts, near-ascended 265 / 155). Left out: {'capped account': 318, 'under 1000 turns': 1, 'no xlog row': 181} pieces; 79 accounts capped. Layouts of the pieces: {'tty': 359, 'legacy-80x24': 78, 'curses': 123}.
* Recordings are partial: the median game has 5% of its turns observed, and 19 of 546 games are recorded from the start with 90% or more of the turns. Every count below is therefore a lower bound on what the players did.
* A game is (account, start time); its pieces are merged in time order and messages seen in two pieces at the same turn are counted once. The curses message window shows old lines again for some turns, so in curses pieces a message repeated within 30 turns is counted once; section "Sensitivity" repeats the headline numbers without curses pieces.
* Quartiles are inclusive.

## 1. Holy water per altar prayer

Definition. A prayer that blessed water = the message "The potions on the altar glow light blue for a moment." (pray.c water_prayer). It carries no count, but "The potion ... glows" (singular) means exactly one water changed, "One of the potions" exactly one with other potions present, and "The potions"/"Some of the potions" at least two. The count is recovered from what was dropped on the altar since the last glow ("N uncursed clear potions land on the altar.", "N potions of water land on the altar."; a black flash = cursed water also counts, amber/blessed does not; water picked back up is subtracted; the tally resets when the level changes). When the message is plural and no drops were seen, the count of the blessed water picked up right afterwards ("You have a little trouble lifting k - 5 blessed clear potions.") is used. Prayers where neither is visible have only the lower bound 2 and are left out of the distributions.

* Prayers that blessed water: **165 (light blue) in 79 games from 42 accounts**; black (cross-aligned altar): 0. All 165 were light blue, so a blessing prayer was never the cursing kind in this record.
* Waters blessed per prayer (137 prayers with a recovered count, 28 with only "at least 2"): **median 4, quartiles 2 to 8, max 21 (n=137)**. Shares of prayers: 1: 16 (12%), 2-4: 55 (40%), 5-9: 48 (35%), 10+: 18 (13%).
* Count source: {'dropped': 116, 'plural only': 28, 'picked up': 5, 'message': 16}.
* Altar visit = consecutive blessing prayers on one level within 300 turns: 161 visits (prayers per visit {1: 157, 2: 4}). Per visit: **median 4, quartiles 2 to 8, max 21 (n=133)**; shares 1: 14 (10%), 2-4: 55 (41%), 5-9: 45 (34%), 10+: 19 (14%); 28 visits not fully recovered.
* Total waters blessed by altar prayer per game, over games that made any: **median 6, quartiles 3 to 11.5, max 89 (n=79)** (lower bound, 79 games; counting only the 56 games in which every prayer had a recovered count: median 6, quartiles 3 to 11.25, max 89 (n=56)). Games recorded from the start with 90%+ of turns: median 9, quartiles 3.75 to 12.25, max 89 (n=16).
* Blessing prayers per game among games that made any: median 1, quartiles 1 to 2, max 18 (n=79); distribution of games by number of prayers: [(1, 51), (2, 14), (3, 6), (4, 2), (8, 2), (5, 1), (15, 1), (6, 1), (18, 1)].
* Prayers with unblessed water dropped on the altar: 131, of which 2 were followed by no glow within 10 turns (prayer too soon, or the water was on a different square), so the blessing prayer worked in 98.5% of the prayers that were set up for it.
* Validation: where drops and the later pick-up were both visible (113 prayers), they agree exactly in 98; the pick-up is smaller in 10 (part of the stack taken) and larger in 5 (older holy water or an unseen drop). Using the larger of the two moves the median to 4.
* Accounts: the biggest account has 39.4% of the prayers ([('rschaff', 65), ('Prowler', 18), ('KnightLite', 6)]). One value per account (that account's median waters per prayer): median 4, quartiles 2 to 7, max 16 (n=38).
* By group: ascenders median 4, quartiles 2 to 8, max 21 (n=111); near-ascenders median 4.5, quartiles 2.25 to 7, max 11 (n=26).

**The book line "a typical batch is about five bottles".** I could not trace it to `tools/pipelines_scan.py` / `pipelines_analyze.py`. Their "holy water batch" counts glow *events*: an episode is 2 or more glow messages within 3,000 turns on one level, and the episode size they report (median 2, max 5 for ascenders in `data/pipelines-summary.json`) is a number of prayers, never a number of bottles; the scan has no bottle count at all. The only earlier bottle count I find is in `data/field-notes.md` and `data/field/water.json` (frozen, from the native-screen ev_dd recordings): 116 matched altar prayers in 47 games from 20 accounts, median 4.5 bottles per prayer, quartiles 3 to 8, 12 single-bottle prayers, max 36; one account supplied 64 of the 116 prayers, and the median by game was five. That is the likely origin of "about five". The new recovery from the rawN tables agrees on the middle: median 4 per prayer, quartiles 2 to 8, and a median of 6 per game that made any. The spread is wide: a quarter of the prayers blessed 2 or fewer, a quarter 8 or more, and one in eight blessed ten or more.

Examples (verbatim, same game, turns near the prayer):

* IceCreamJones-1783304550 turn 43564: 7 potions of water land on the altar. ... The potions on the altar glow light blue for a moment.>> (count from drops 7, from pick-up 7)
* Katti-1796582249 turn 5388: 2 uncursed clear potions land on the altar. | 3 uncursed clear potions land on the altar. ... The potions on the altar glow light blue for a moment. (count from drops 5, from pick-up 5)
* Kinoko-1794027806 turn 34517: 8 uncursed potions of water land on the altar. ... The potions on the altar glow light blue for a moment. (count from drops 8, from pick-up 8)
* Gadzook-1778554198 turn 4400 (exactly one changed): The potion on the altar glows light blue for a moment.

## 2. Which potions are diluted

Definition. "Your <stack> dilute(s)[ further]." (trap.c water_damage; the whole stack, no count in the text). A dip event = a dilute message right after a dip prompt "Dip N <potions> into the <fountain|pool of water|moat|swamp|shallow sea>?"; the stack size N comes from that prompt. Dilute messages with no dip prompt or with a fall-into-water message nearby (swimming, rust traps) are counted apart. "Potions of water" lines are excluded from the tables (0 such lines). Unidentified = shown by appearance ("sky blue potions") or by a player-given name ("potions called objdet").

* 2228 dilute messages in 114 games from 56 accounts (dips only, water lines excluded): **1992 dip events**, 236 other messages. Dip into: {'fountain': 1131, 'moat': 346, 'pool of water': 283, 'swamp': 187, 'shallow sea': 45}.
* Unidentified: **19.4% of dip events and 21.8% of potions** (appearance only 6.1% of events, player-named 13.3%); the other 80.6% were identified by name. 25 identified potion types appear.
* Potions diluted in these events: 3026 (1521 in first dilutions, 1505 in "dilute further" dips that turn the stack into plain water).
* Stack size N per dip event: **median 1, quartiles 1 to 2, max 15 (n=1992)**; shares 1: 1435 (72%), 2-4: 492 (25%), 5-9: 57 (3%), 10+: 8 (0%). Median first dilution 1, median further 1.
* Diluted twice (becomes water): 1003 first dilutions, of which **925 (92.2%) were followed by a "dilute further" of the same potion on the same level within 300 turns**; 64 "further" dips had no first dip in the record (earlier dip not recorded or on another level).
* Per game with any dilution dip: median 9.5, quartiles 6 to 17.75, max 119 (n=114) dip events; median 15, quartiles 8 to 32.75, max 169 (n=114) potions.

Top types by potions (type, potions, dip events, "further" dips, games, accounts):

* unidentified: 659 potions, 386 events, 191 further, 56 games, 33 accounts
* healing: 290 potions, 143 events, 73 further, 38 games, 21 accounts
* fruit juice: 273 potions, 131 events, 66 further, 33 games, 17 accounts
* object detection: 189 potions, 117 events, 57 further, 31 games, 24 accounts
* invisibility: 161 potions, 129 events, 64 further, 36 games, 21 accounts
* booze: 137 potions, 77 events, 39 further, 22 games, 13 accounts
* monster detection: 132 potions, 106 events, 53 further, 30 games, 19 accounts
* sleeping: 132 potions, 102 events, 51 further, 28 games, 16 accounts
* paralysis: 130 potions, 96 events, 48 further, 31 games, 16 accounts
* oil: 120 potions, 72 events, 38 further, 25 games, 14 accounts
* sickness: 110 potions, 98 events, 49 further, 28 games, 18 accounts
* hallucination: 96 potions, 76 events, 38 further, 21 games, 13 accounts
* see invisible: 91 potions, 72 events, 37 further, 27 games, 15 accounts
* blindness: 90 potions, 80 events, 40 further, 26 games, 17 accounts
* levitation: 89 potions, 70 events, 36 further, 23 games, 14 accounts

Top types by dip events:

* unidentified: 386 events, 659 potions
* healing: 143 events, 290 potions
* fruit juice: 131 events, 273 potions
* invisibility: 129 events, 161 potions
* object detection: 117 events, 189 potions
* monster detection: 106 events, 132 potions
* sleeping: 102 events, 132 potions
* sickness: 98 events, 110 potions
* paralysis: 96 events, 130 potions
* blindness: 80 events, 90 potions
* booze: 77 events, 137 potions
* hallucination: 76 events, 96 potions

Examples (prompt, then message):

* Arakanox-1797819077 turn 19074: "Dip 7 potions called guiness into the fountain? [yn] (n)" then "Your potions called guiness dilute."
* BaeHund-1782153043 turn 4771: "Dip 2 uncursed diluted orange potions into the fountain? [yn] (n)" then "Your diluted orange potions dilute further."
* Burrrrp-1789135928 turn 79331: "Dip 2 diluted potions called juice into the fountain? [yn] (n)" then "Your diluted potions called juice dilute further."

## 3. Which scrolls are faded

Definition. "Your <stack> fade(s)." for a scroll or spellbook (trap.c water_damage). Dip events as above, N from the prompt. "Identified" = shown as "scroll of X"; unidentified = "scroll labeled X" or player-named "scrolls called X".

* 385 fade messages (332 from dips, 53 other) in 49 games from 29 accounts; kinds {'scroll': 322, 'spellbook': 10}; dipped into {'fountain': 153, 'pool of water': 100, 'moat': 60, 'swamp': 19}.
* Scrolls: identified 315, player-named 6, labeled/appearance 1, unlabeled 0 events. Unidentified share: **2.2% of events, 1.9% of scrolls**.
* Stack size of faded scrolls: median 1, quartiles 1 to 2, max 14 (n=322); shares 1: 215 (67%), 2-4: 92 (29%), 5-9: 13 (4%), 10+: 2 (1%).
* Faded scrolls are mostly deliberate: the types that fade most are the cheap or unwanted ones (create monster, light, teleportation, destroy armor, confuse monster, amnesia). Water makes blank paper for the marker (see the blank-scroll pipeline in `data/pipelines-summary.md`).

Top faded types by items (type, items, events, games, accounts):

* scroll of create monster: 153 items, 79 events, 30 games, 17 accounts
* scroll of light: 81 items, 44 events, 25 games, 17 accounts
* scroll of teleportation: 49 items, 17 events, 15 games, 11 accounts
* scroll of destroy armor: 41 items, 22 events, 17 games, 13 accounts
* scroll of confuse monster: 40 items, 26 events, 15 games, 9 accounts
* scroll of amnesia: 38 items, 31 events, 19 games, 11 accounts
* scroll of food detection: 23 items, 18 events, 13 games, 12 accounts
* scroll of fire: 21 items, 15 events, 13 games, 11 accounts
* scroll of stinking cloud: 18 items, 18 events, 12 games, 9 accounts
* scroll of identify: 17 items, 9 events, 8 games, 6 accounts
* scroll of earth: 15 items, 10 events, 9 games, 7 accounts
* scroll (unidentified): 10 items, 7 events, 6 games, 6 accounts
* scroll of punishment: 8 items, 7 events, 6 games, 5 accounts
* scroll of enchant weapon: 8 items, 6 events, 6 games, 4 accounts

Blessed with holy water instead (a dip that ends "Your <scrolls> glow(s) with a light blue aura."): 762 dips, 2264 scrolls/books, 158 games, 80 accounts; scroll stack size median 2, quartiles 1 to 4, max 55 (n=712). Faded by dips 539 scrolls against 2214 blessed: **19.6% of dipped scrolls faded**.

Top blessed types by items:

* scroll of blank paper: 581 items, 47 dips, 29 games
* scroll of identify: 430 items, 184 dips, 75 games
* scroll of enchant weapon: 253 items, 92 dips, 57 games
* scroll of remove curse: 238 items, 90 dips, 58 games
* scroll of enchant armor: 230 items, 95 dips, 63 games
* scroll (unidentified): 129 items, 53 dips, 33 games
* scroll of charging: 100 items, 42 dips, 35 games
* scroll of taming: 82 items, 26 dips, 24 games
* scroll of genocide: 53 items, 41 dips, 35 games
* scroll (blank, unlabeled): 37 items, 7 dips, 7 games
* scroll of scare monster: 32 items, 22 dips, 14 games
* scroll of magic mapping: 27 items, 5 dips, 5 games

Examples:

* BaeHund-1780276322 turn 7114: "Dip 2 uncursed scrolls of teleportation into the fountain? [yn] (n)" then "Your scrolls of teleportation fade."
* Burrrrp-1790612466 turn 39896: "Dip 2 scrolls of create monster into the swamp? [yn] (n)" then "Your scrolls of create monster fade."
* Eol01-1794597557 turn 43820: "Dip 5 uncursed scrolls of light into the fountain? [yn] (n)" then "Your scrolls of light fade."
* Arakanox-1795761802 turn 46122: "What do you want to dip an uncursed scroll called scare into? [dkpT or ?*]" then "Your scroll called scare glows with a light blue aura."
* BaeHund-1780276322 turn 4885: "What do you want to dip a scroll of taming into? [cjmpP or ?*]" then "Your scroll of taming glows with a light blue aura."

## 4. Multiplying holy water by dipping a stack of water

Definition. "Your N potions of water glow with a light blue aura." after "What do you want to dip N uncursed potions of water into?" (potion.c potion_dip / H2Opotion_dip): the whole stack becomes holy water and one holy water is used up, so a dip of N makes N-1 net. Water targets: "potions of water", "clear potions", player-named "potions called water". Other potions blessed the same way are counted apart.

* Water-stack dips: **153 in 92 games from 51 accounts**; blessing other potions: 562 dips in 135 games. Water is 21.4% of all potion blessings by dip.
* Stack size dipped: median 8, quartiles 5 to 13, max 52 (n=153); shares 1: 1 (1%), 2-4: 27 (18%), 5-9: 65 (42%), 10+: 60 (39%).
* Dips per game (games with any): median 1, quartiles 1 to 2, max 10 (n=92); counts [(1, 65), (2, 14), (3, 6), (4, 3), (5, 1), (6, 1), (9, 1), (10, 1)]. Waters blessed by dip per game: median 13, quartiles 7 to 19, max 102 (n=92).
* Production, all games: altar prayers 790 waters (lower bound, 165 prayers) against dips 1597 waters gross (153 holy waters used, 1444 net). **Dipping is 66.9% of waters made holy (gross; 64.6% net)**.
* Games by source (observed): altar only 56, dip only 69, both 23 (of 148 with either). 29.1% of the games with an altar blessing also show a water-stack dip. In the games with both, altar 398 waters and dips 555 waters gross.
* First source in games with both: {'A': 21, 'D': 2}. Most common first steps (A = altar visit, D = dip of a water stack): [('A D D D', 4), ('A D', 4), ('A A A A', 3), ('A A D A', 2), ('A D D', 2), ('A A D D', 2), ('A A A D', 2), ('D A', 1)].

Examples:

* Arakanox-1795761802 turn 45036: "What do you want to dip 7 uncursed potions of water into? [wz or ?*]" then "Your 7 potions of water glow with a light blue aura."
* Burrrrp-1789135928 turn 79364: "What do you want to dip 10 uncursed potions of water into? [BC or ?*]" then "Your 10 potions of water glow with a light blue aura."
* DrabEmordnilap-1783623795 turn 45245: "What do you want to dip 16 uncursed potions of water into? [pCD or ?*]" then "Your 16 potions of water glow with a light blue aura."

## Group comparison (ascended / near-ascended)

* blessing prayers (light blue): ascended 130 in 281 games, near-ascended 35 in 265 games.
* dilute dip events: ascended 1699 in 281 games, near-ascended 293 in 265 games.
* fade dip events: ascended 317 in 281 games, near-ascended 15 in 265 games.
* water-stack dips: ascended 119 in 281 games, near-ascended 34 in 265 games.
* Median waters per prayer: ascended 4, near 4.5. Median total per game: ascended 7.5, near 3.
* Unidentified potions among dilution dips: ascended 15.8%, near 39.9%. Scrolls faded share of dipped scrolls: ascended 21.8%, near 4.9%.

## Sensitivity: curses pieces left out

Same scan with every message from curses-layout pieces removed (546 games kept, fewer events): blessing prayers 128 (median per prayer 4, per game 5); dilute dip events 1340; fade dip events 212; water-stack dips 94 (dipping 59.0% of waters made holy, gross).

## Caveats

* Lower bounds: partial recordings, games with no xlog row (181 pieces) and capped accounts are left out; denominators above are games, not turns.
* Altar counts depend on seeing the drops. Water carried in a bag and dropped from it is seen only if the drop message is on screen; "never recovered" prayers carry only "at least 2".
* Dilution counts include potions that the player may have meant to dilute for water (this is the point of the practice), so "junk" is the book's reading, not the data's: the messages show only which stack was dipped.
* Stack sizes for dilute and fade come from the dip prompt; for dips where the prompt is outside the window they are dropped, not guessed.
* Account concentration: top accounts by blessing prayers [('rschaff', 65), ('Prowler', 18), ('KnightLite', 6)], by dilution dip events [('rschaff', 476), ('Prowler', 216), ('MrSnide', 180)] (of 1992), by water-stack dips [('rschaff', 13), ('zwarf', 13), ('MrSnide', 11)] (of 153). Per-account medians are given for section 1; the other counts are per game and per event.
* Strong players (ascenders and near-ascenders) only; no ordinary-player comparison was run.
