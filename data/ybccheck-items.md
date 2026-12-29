# YBC check, items group: leprechaun gold, floor-armor cursed rate, were-creatures and prayer

Made by `tools/ybccheck_items_scan.py` (message tables, run on minisforum) and `tools/ybccheck_items.py` (this analysis). Numbers: `data/ybccheck-items.json`.

## Cohorts

Strong = ascenders and near-ascenders (rawNs native-size pieces); ordinary = the ordinary cohort (rawOrd, rawOrdC). Games of 1,000+ turns, accounts over the caps left out (more than 100 games of 1,000+ turns or more than 500 of 100+ turns), legacy 80x24 pieces left out. Recordings are partial, so every count is a lower bound.

| group | games | accounts | median game turns |
|---|---:|---:|---:|
| ascended | 231 | 93 | 57555 |
| near | 232 | 144 | 32625.5 |
| strong (both) | 463 | 200 | 46907 |
| ordinary | 298 | 178 | 7882.0 |

## Candidate 5: leprechauns and gold in a container

**C check (steal.c stealgold, 5.0.1).** The theft takes gold from two places only: a gold stack lying on the hero's own square (taken when it is larger than the carried stack or on a 1 in 5 roll; message "quickly snatches some gold from between your feet"), and the top-level gold stack in the inventory chain (`findgold(gi.invent)`: "Your purse feels lighter", `somegold()` of it, then the leprechaun teleports and flees). `findgold` does not open containers, whatever its comment says. Gold inside a sack, bag or box is safe. The agent's claim is verified.

A "hit" is the message "The leprechaun hits!". A theft is "Your purse feels lighter." (or the snatch message) within a turn after a hit while the status line showed gold. Loss = status-line gold before minus the first reading a turn or more later.

| | ascended | near | ordinary |
|---|---:|---:|---:|
| games | 231 | 232 | 298 |
| games with a leprechaun hit | 53 (22.9%) | 43 (18.5%) | 66 (22.1%) |
| games that entered a leprechaun hall | 15 | 13 | 5 |
| hits | 187 | 138 | 229 |
| hits per game with a hit (Q1, median, Q3) | [1.0, 2.0, 5.0] | [1.0, 2.0, 3.5] | [1.0, 2.0, 3.0] |
| hits while carrying gold | 104 (55.6%) | 86 (62.3%) | 110 (48.0%) |
| thefts (of hits while carrying gold) | 99 (95.2%) | 81 (94.2%) | 106 (96.4%) |
| games with a theft | 43 | 33 | 57 |
| thefts per theft game (Q1, median, Q3) | [1.0, 1.0, 3.0] | [1.0, 2.0, 3.0] | [1.0, 1.0, 3.0] |
| gold carried at a theft (Q1, median, Q3) | [88.8, 292.0, 735.8] | [98.8, 263.5, 943.0] | [72.5, 258.5, 553.5] |
| gold lost per theft (Q1, median, Q3) | [44.8, 116.0, 498.5] | [40.0, 146.0, 591.0] | [45.0, 121.0, 267.0] |
| share of carried gold lost per theft (Q1, median, Q3) | [0.4, 0.6, 0.9] | [0.3, 0.6, 0.8] | [0.4, 0.6, 0.9] |
| gold lost per theft game (Q1, median, Q3) | [67.5, 229.0, 888.0] | [74.0, 305.0, 1047.0] | [69.0, 183.0, 472.0] |
| games that ever put gold into a container | 128 (55.4%) | 103 (44.4%) | 87 (29.2%) |
| hit games with a container stash before the first hit | 28 of 53 | 17 of 43 | 8 of 66 |

By stash state at the time of the hit (stash = the hero had already put gold into a container earlier in the game; later in the game is confounded with depth):

| | ascended | near | ordinary |
|---|---:|---:|---:|
| hits, no stash yet | 50 | 79 | 200 |
| ... share carrying gold (%) | 76.0 | 64.6 | 51.0 |
| ... gold carried at theft (Q1, median, Q3) | [118.2, 392.0, 755.8] | [126.5, 382.0, 1151.5] | [75.8, 280.0, 553.5] |
| ... gold lost per theft (Q1, median, Q3) | [32.0, 115.5, 333.5] | [37.2, 203.0, 826.0] | [44.2, 121.0, 266.8] |
| hits, after first stash | 137 | 59 | 29 |
| ... share carrying gold (%) | 48.2 | 59.3 | 27.6 |
| ... gold carried at theft (Q1, median, Q3) | [79.0, 274.0, 720.0] | [81.5, 191.0, 414.5] | [43.8, 208.5, 705.2] |
| ... gold lost per theft (Q1, median, Q3) | [52.2, 117.0, 499.5] | [40.5, 81.0, 226.5] | [83.0, 122.0, 1098.5] |

End of game, from dumplogs (strong players; ordinary games have none):

| | ascended | near | both |
|---|---:|---:|---:|
| games with a dumplog | 231 | 143 | 374 |
| a container holds gold (%) | 55.0 | 52.4 | 54.0 |
| containers hold 1,000+ gold (%) | 41.6 | 46.2 | 43.3 |
| gold carried (Q1, median, Q3) | [0.0, 0.0, 28.0] | [0.0, 0.0, 409.0] | [0.0, 0.0, 84.0] |
| gold in containers (Q1, median, Q3) | [0.0, 193.0, 4745.0] | [0.0, 227.0, 5957.0] | [0.0, 205.0, 5055.5] |
| share of final gold in containers (Q1, median, Q3) | [0.9, 1.0, 1.0] | [0.4, 1.0, 1.0] | [0.8, 1.0, 1.0] |
| games ending with gold, all of it in containers (%) | 47.0 | 45.5 | 46.4 |

Verbatim examples:
- ascended: The leprechaun hits! | Your purse feels lighter. (gold 17 then 0, turn 8245)
- ascended: The leprechaun hits! | Your purse feels lighter. (gold 61 then 36, turn 43719)
- near: The leprechaun hits! | Your purse feels lighter. (gold 213 then 33, turn 4056)
- near: The leprechaun hits! | Your purse feels lighter. (gold 33 then 0, turn 4057)
- ordinary: The leprechaun hits! | Your purse feels lighter. (gold 1351 then 189, turn 4718)
- ordinary: The leprechaun hits! | Your purse feels lighter. (gold 231 then 114, turn 5064)

## Contradiction A: cursed share of untested floor armor (chapter 31)

**C check (mkobj.c mksobj, ARMOR_CLASS).** `if (rn2(10) && (fumble boots || levitation boots || helm of opposite alignment || gauntlets of fumbling || !rn2(11))) { curse(); spe = -rne(3); } else if (!rn2(10)) { blessed = rn2(2); spe = rne(3); } else blessorcurse(10);`. `blessorcurse(10)` is a 1 in 10 chance, then cursed or blessed evenly. Monster inventories (`mongets`) and floor objects call the same code; only lawful minions and bones piles differ. With the armor probabilities in objects.h (64 armor types, total 1000):

| | negative (curse branch) | cursed in total |
|---|---:|---:|
| ordinary armor type | 8.2% | 12.3% |
| the four always-bad types | 90.0% | 90.5% |
| all random armor (the four types are 4.2% of armor) | 11.6% | 15.6% |
| random boots only (19% of boots are fumble or levitation) | | 27.0% |

So about one random piece in 6 is cursed, and 74% of the cursed ones also have a minus enchantment (the rest are plain +0 cursed pieces from blessorcurse).

**How the book's 2 to 3% was made** (`tools/armorbuy_buc.py`, `data/v2/armorbuy-summary.md`): worn pieces with a recorded pickup and no recorded test, with the BUC word in the inventory name at the first screen that showed the piece worn. "Cursed" appears in a name only when the hero already knew it: an altar flash, a failed take-off ("You can't. It is cursed."), holy water or a scroll. A cursed piece the hero never tried to take off stays unlabeled. So 11 of 506 (ascenders) and 16 of 509 (near-ascenders) counts pieces whose curse showed in the log, not the cursed share. 192 of the 506 and 310 of the 509 carried no BUC word at all. "Untested" means no altar, pet pick-up or shop try-on was seen in the log; it does not mean nothing was done.

A more direct detector: boots, cloak, helm and gloves show their enchantment as soon as they are worn (do_wear.c sets `known` for these four, the status line AC changes), and in the generator every minus piece is cursed. Worn pieces with a recorded pickup, by the first screen that showed them:

| group | piece set | pieces | minus sign shown | labeled cursed | minus or labeled cursed |
|---|---|---:|---:|---:|---:|
| ascended | untested | 404 | 12 (3.0%) | 11 (2.7%) | 19 (4.7%) |
| ascended | tested | 198 | 1 (0.5%) | 2 (1.0%) | 3 (1.5%) |
| ascended | untested, boots | 138 | 4 (2.9%) | 2 (1.4%) | 6 (4.3%) |
| ascended | untested, cloak | 72 | 4 (5.6%) | 2 (2.8%) | 5 (6.9%) |
| ascended | untested, helm | 86 | 2 (2.3%) | 3 (3.5%) | 3 (3.5%) |
| ascended | untested, gloves | 30 | 2 (6.7%) | 3 (10.0%) | 4 (13.3%) |
| ascended | untested, body | 39 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| ascended | untested, shield | 30 | 0 (0.0%) | 1 (3.3%) | 1 (3.3%) |
| near | untested | 384 | 21 (5.5%) | 12 (3.1%) | 26 (6.8%) |
| near | tested | 273 | 3 (1.1%) | 5 (1.8%) | 7 (2.6%) |
| near | untested, boots | 96 | 8 (8.3%) | 1 (1.0%) | 8 (8.3%) |
| near | untested, cloak | 78 | 6 (7.7%) | 3 (3.8%) | 7 (9.0%) |
| near | untested, helm | 62 | 2 (3.2%) | 2 (3.2%) | 3 (4.8%) |
| near | untested, gloves | 43 | 5 (11.6%) | 5 (11.6%) | 7 (16.3%) |
| near | untested, body | 79 | 0 (0.0%) | 1 (1.3%) | 1 (1.3%) |
| near | untested, shield | 22 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

Examples of untested pieces that showed a minus: ascended: a cursed -1 helm of opposite alignment (being worn), an uncursed -2 oilskin cloak (being worn), an uncursed -2 oilskin cloak (being worn); near: a -1 pair of old gloves (being worn), a cursed -1 pair of fencing gloves (being worn), a cursed -2 pair of levitation boots named p164 (being worn)

Games with at least one "You can't." followed by "It is cursed." (a cursed armor piece, ring or amulet that would not come off): ascended 28 of 231 (12.1%), near 22 of 232 (9.5%), strong (both) 50 of 463 (10.8%), ordinary 19 of 298 (6.4%).

**Reading.** The generator makes about 16% of random armor cursed (about 12% for ordinary types) and about 12% minus. Strong players who wore pieces untested showed a minus on 3% (ascenders) and 5% (near-ascenders). That is a quarter to a half of the generated rate, so they did not wear random pieces blindly: price checks, altar drops before the recording began, preferring identified types, and pieces that never reached a worn screen all fit. The book's 2 to 3% is a floor on what a careless wearer faces, not the risk of the piece. The agent's 10% sits between the logged human numbers and the generator.

## Candidate 9, human side: were-creatures and prayer

**C check.** pray.c `can_pray`: p_type 0 (too soon) when the timeout is above 200 with major trouble (lycanthropy is major trouble), above 100 with minor trouble, above 0 with none. Praying too soon (`dopray`): timeout `+= rnz(250)`, Luck -3, then `gods_upset` raises anger by one and calls `angrygods`. There `maxanger = 3*ugangr + (Luck > 0 or alignment >= STRIDENT ? -Luck/3 : -Luck)`, so with anger 1 and Luck -3 it is 4 or 6; `rn2(maxanger)` 0 or 1 gives "You feel that X is displeased.", 2 or 3 gives "Thou art arrogant, mortal." (or "Thou hast strayed from the path" when the alignment record is negative) then "Thou must relearn thy lessons!" (lose a Wisdom point and an experience level), 4 and 5 curse items, 7 and 8 summon a minion, higher is a lightning bolt. The claim holds. A successful cure prayer resets the timeout to `rnz(350)`. Lycanthropy comes from uhitm.c AD_WERE: a were creature in animal form bites, 1 in 4, if you are not already infected: "You feel feverish." Cures: prayer (`you_unwere`, "You feel purified."), holy water for a non-chaotic hero ("You feel full of awe."; chaotic or undead heroes get "This burns like acid" and are still cured), eating a sprig of wolfsbane (eat.c).

| | ascended | near | ordinary |
|---|---:|---:|---:|
| games | 231 | 232 | 298 |
| games that fought a were-creature (message seen) | 97 (42.0%) | 90 (38.8%) | 132 (44.3%) |
| games with "You feel feverish." | 12 (5.2%) | 8 (3.4%) | 21 (7.0%) |
| infections (fever episodes) | 13 | 9 | 24 |
| games that turned into an animal form | 5 | 4 | 15 |
| cured by prayer | 12 | 10 | 18 |
| cured by sprig of wolfsbane | 1 | 1 | 1 |
| cured by holy water | 0 | 0 | 1 |
| cured, route not seen | 0 | 0 | 0 |
| infections with no cure message afterward in the recording | 0 | 0 | 6 |
| turns from fever to cure by prayer (Q1, median, Q3) | [7.8, 37.0, 355.8] | [4.0, 6.0, 98.0] | [7.8, 20.5, 85.8] |

Verbatim cure sequences: You feel feverish. / You begin praying to Quetzalcoatl. / You are surrounded by a shimmering light. / You feel that Quetzalcoatl is well-pleased. / You feel purified.; You feel much better. / You turn into a werewolf! / You begin praying to Tyr. / You are surrounded by a shimmering light. / You feel that Tyr is well-pleased. / You feel purified.; You feel feverish. / You turn into a werejackal! / You begin praying to Tyr. / You are surrounded by a shimmering light. / You feel that Tyr is well-pleased. / You feel purified.

The next prayer in the same game after a cure prayer:

| group | game | turns after the cure prayer | outcome of the next prayer |
|---|---|---:|---|
| ascended | BaeHund-1780276322 | 835 | good |
| ascended | Jobair-1781359556 | 2835 | good |
| ascended | MrSnide-1784049158 | 1930 | good |
| ascended | Prowler-1780267208 | 691 | good |
| ascended | Smello-1790478059 | 2140 | good |
| ascended | recuerdo-1780507155 | 1124 | good |
| ascended | relapseVIII-1779642880 | 611 | good |
| ascended | rschaff-1783832013 | 1282 | good |
| near | Foxykid-1789249681 | 804 | good |
| near | Hugbox-1788792950 | 2800 | good |
| near | Rohain-1790636777 | 9075 | good |
| near | mvanity-1785707132 | 904 | good |
| ordinary | Foxykid-1795635393 | 2306 | good |
| ordinary | Marceline-1796768897 | 1696 | no clear message |
| ordinary | TTT5-1793028585 | 1832 | good |
| ordinary | TheGame20-1793069755 | 993 | good |
| ordinary | TheGame20-1793069755 | 1264 | good |
| ordinary | baika-1785374227 | 1395 | good |
| ordinary | badday-1784057369 | 302 | pray_displeased |
| ordinary | emmmm-1788126459 | 5301 | no clear message |
| ordinary | mariposa-1787350456 | 1029 | good |
| ordinary | nh7-1795606254 | 2546 | good |
| ordinary | trythisone-1792274568 | 1735 | good |

All prayers, by turns since the previous prayer in the same game (bad = displeased, arrogant, strayed, relearn, durst or lightning within 15 turns):

| group | prayers | gap under 500 | 500-800 | 800-1200 | 1200 or more | bad messages overall |
|---|---:|---|---|---|---|---|
| ascended | 262 | 0 of 28 | 0 of 12 | 0 of 17 | 2 of 122 | {'pray_displeased': 2} |
| near | 180 | 1 of 23 | 0 of 6 | 0 of 16 | 0 of 49 | {'pray_displeased': 4} |
| ordinary | 289 | 10 of 38 | 0 of 10 | 1 of 26 | 2 of 77 | {'pray_displeased': 12, 'pray_arrogant': 6, 'pray_relearn': 6, 'pray_durst': 2} |

