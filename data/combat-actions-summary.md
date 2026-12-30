# What strong players do during fights, by item and action

Strong = ascenders plus near-ascenders (203 accounts, 123,289 episodes, 3,172,744 observed turns); ordinary = 186 accounts, 51,745 episodes, 2,582,129 observed turns; ybc = the 32-game Valkyrie panel. Recordings have no keys: every action is read from prompts, messages and the status line. Intervals are 90%, resampled by account; "NOT DIFFERENT" means the strong and ordinary intervals overlap; verdicts compare the per-1,000-turn intervals; a "*" on a top-account share means one account makes at least half of the cell. Rates are "per 100 episodes" (the earlier table's unit: an action inside the window of two overlapping episodes counts in both), "per 1,000 turns" (observed turns, each action once) and "share" (of all in-combat catalogued actions).

## Summary: ten findings

1. Apply in fights is mostly not one thing. Strong players apply 23.5 [14.4-38.9] per 100 episodes against 2.6 [1.8-3.4] for ordinary (3.47 [2.76-4.27] per 1,000 turns against 0.43 [0.29-0.57]). The strong applies are: bag/sack/chest 27%, stethoscope 21%, unicorn horn 20%, whistle 6%, unresolved apply 4%, cancelled 3%.
2. About 55% of strong applies are plausibly about the fight (55% [48%-62%]; 34% if the stethoscope, a free look at the adjacent monster, is not counted) and 32% are incidental (bag, sack, lamp, tinning, keys); 51% have a hostile adjacent at the key, and among those 65% are fight-type applies. Ordinary players: 48% [38%-55%] fight-type, 25% [19%-30%] incidental.
3. The unicorn horn is the largest single fight tool that differs: 3.51 [2.93-4.12] per 100 episodes for strong players against 0.13 [0.03-0.22] for ordinary (strong more), spread over 114 strong accounts (top account 14%). The stethoscope, a free action used on the adjacent monster, is 4.36 [2.31-7.21] against 0.37 [0.13-0.63] per 100 episodes but 37% of it comes from one account.
4. Zapping is 10.3 [7.4-15.1] per 100 episodes for strong against 2.2 [1.8-2.7]. Per 1,000 turns by wand effect, strong vs ordinary: death 0.13 [0.09-0.17] vs 0.00 [0.00-0.01] (strong more); teleportation 0.08 [0.05-0.11] vs 0.00 [0.00-0.00] (strong more); fire 0.06 [0.04-0.08] vs 0.01 [0.00-0.01] (strong more); lightning 0.05 [0.04-0.07] vs 0.01 [0.01-0.02] (strong more); cold 0.04 [0.03-0.06] vs 0.01 [0.01-0.02] (strong more); sleep 0.06 [0.04-0.08] vs 0.03 [0.02-0.05] (NOT DIFFERENT); magic missile 0.12 [0.09-0.16] vs 0.05 [0.04-0.06] (strong more); striking 0.09 [0.06-0.11] vs 0.03 [0.02-0.05] (strong more). Create monster is zapped 0.35 [0.23-0.49] vs 0.04 [0.02-0.07] per 1,000 turns.
5. Healing potions are quaffed 0.87 [0.74-1.05] per 100 episodes by strong players against 0.42 [0.32-0.51] (strong more). Strong players drink them earlier: 42% [34%-51%] of their drinks come at or below 1/3 HP against 71% [61%-80%] for ordinary players.
6. Daggers, darts and arrows: per 100 episodes ordinary players throw and fire more (fired daggers 1.59 [1.00-2.18] vs 4.03 [2.65-5.67], fired darts 0.73 [0.41-1.13] vs 3.43 [1.78-5.43], thrown daggers 0.69 [0.28-1.24] vs 3.41 [0.69-7.96], strong vs ordinary), but per 1,000 turns the intervals overlap (fired daggers 0.52 [0.33-0.74] vs 0.73 [0.47-1.03]: NOT DIFFERENT; fired darts 0.26 [0.15-0.39] vs 0.64 [0.34-1.01]: NOT DIFFERENT; thrown daggers: NOT DIFFERENT), so the lower strong rate per episode is a smaller share of fights and not a lower rate over time. Arrows fired: 0.37 [0.12-0.71] vs 0.25 [0.10-0.44] per 1,000 turns (NOT DIFFERENT).
7. Spell rows follow who casts, not a choice made in fights: magic missile is 9.0 [4.1-16.2] per 100 episodes for strong players against 1.1 [0.6-1.8] for ordinary, force bolt 2.4 [1.2-4.1] against 12.1 [8.3-16.4] and the casts come from a few roles; read them with the role table in data/combat-analysis.json.
8. Elbereth is engraved 0.39 [0.22-0.61] per 100 episodes by strong players and 0.96 [0.58-1.35] by ordinary (NOT DIFFERENT); other engraving 0.63 [0.35-0.99] vs 1.42 [0.78-2.09]. Prayer 0.31 [0.22-0.41] vs 0.94 [0.79-1.11].
9. Lining up: 89% [86%-91%] of strong ranged attacks had a hostile in line against 93% [90%-95%] for ordinary (NOT DIFFERENT); with none adjacent, 80% [75%-84%] against 86% [80%-90%]. The first ranged attack of an episode comes at a median 2 squares for strong players against 1 for ordinary; 48% [45%-50%] of strong first attacks are at an adjacent monster against 53% [50%-56%].
10. With a hostile in view and none in line, strong players melee 37% [34%-39%], step to line one up 24% [23%-25%], step otherwise 19% [17%-20%] and wait or do something else 10% [9%-11%]; ordinary: 36% [33%-39%], 24% [23%-25%], 15% [14%-16%], 18% [16%-20%]. A ranged attack follows within 3 turns of a wait or step 11% [9%-13%] of the time for strong players (66% [59%-72%] of those in line) against 15% [12%-19%] (85% [77%-91%]). With a hostile in line and none adjacent the next key is a ranged attack 16% [12%-20%] of the time for strong players and 28% [24%-32%] for ordinary (strong melee 37% [33%-40%], ordinary 30% [27%-33%]); with nothing in line a ranged attack still follows 7% [5%-11%] and 5% [3%-6%].

Ranked by the difference in actions per 1,000 turns (section 5), strong players use more: spell: magic missile, bag/sack/chest, unicorn horn, stethoscope, extended command, create monster, equipment: put on, equipment: remove, spell: create monster; ordinary players use more: spell: force bolt, pray. Per-1,000-turn intervals that overlap are listed as NOT DIFFERENT in section 5.

## 1. All in-combat actions by verb

"Actions" here are prompts, as in the earlier table: a cancelled prompt ("Never mind") counts, and is shown as its own row in the item tables below. Share = of all in-combat catalogued actions of the group (50,934 strong, 24,851 ordinary).

| verb | strong per 100 ep | strong per 1,000 turns | strong share | strong n | top acct | ordinary per 100 ep | ordinary per 1,000 turns | ordinary share | ordinary n | top acct | verdict (per 1,000 turns) | ascenders per 100 | near per 100 | ybc per 100 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| apply | 23.5 [14.4-38.9] | 3.47 [2.76-4.27] | 22% [18%-25%] | 11018 | 12% | 2.6 [1.8-3.4] | 0.43 [0.29-0.57] | 4% [3%-6%] | 1113 | 24% | strong more | 22.6 | 24.6 | 0.3 |
| zap | 10.3 [7.4-15.1] | 1.66 [1.33-2.03] | 10% [9%-12%] | 5261 | 9% | 2.2 [1.8-2.7] | 0.33 [0.27-0.40] | 3% [3%-4%] | 858 | 9% | strong more | 10.1 | 10.6 | 1.7 |
| cast | 22.4 [11.8-38.7] | 3.25 [2.18-4.56] | 20% [14%-27%] | 10323 | 13% | 16.2 [11.5-21.9] | 2.69 [1.89-3.66] | 28% [20%-37%] | 6957 | 9% | NOT DIFFERENT | 28.0 | 15.9 | 0.0 |
| read | 2.0 [1.0-3.4] | 0.24 [0.20-0.30] | 2% [1%-2%] | 776 | 11% | 0.3 [0.2-0.4] | 0.06 [0.04-0.07] | 1% [0%-1%] | 142 | 17% | strong more | 2.4 | 1.6 | 0.4 |
| quaff | 1.3 [1.1-1.6] | 0.24 [0.20-0.28] | 2% [1%-2%] | 766 | 11% | 0.6 [0.5-0.7] | 0.09 [0.07-0.11] | 1% [1%-1%] | 236 | 9% | strong more | 1.3 | 1.3 | 0.5 |
| throw | 2.2 [1.4-3.2] | 0.76 [0.49-1.09] | 5% [3%-7%] | 2405 | 14% | 6.4 [2.8-11.5] | 1.19 [0.52-2.10] | 12% [5%-21%] | 3073 | 40% | NOT DIFFERENT | 1.5 | 2.9 | 38.2 |
| fire (quiver) | 4.3 [3.1-5.7] | 1.32 [0.93-1.73] | 8% [6%-10%] | 4184 | 15% | 9.2 [6.6-12.2] | 1.69 [1.21-2.24] | 18% [13%-23%] | 4374 | 10% | NOT DIFFERENT | 4.4 | 4.2 | 0.0 |
| wield (w) | 23.9 [2.5-65.3] | 1.24 [0.64-2.00] | 8% [4%-13%] | 3925 | 46% | 5.9 [1.8-11.4] | 1.09 [0.33-2.13] | 11% [3%-21%] | 2818 | 64%* | NOT DIFFERENT | 2.7 | 48.2 | 0.5 |
| swap weapons (x) | 21.4 [0.8-64.6] | 0.35 [0.23-0.50] | 2% [2%-3%] | 1095 | 20% | 0.6 [0.4-0.9] | 0.12 [0.08-0.17] | 1% [1%-2%] | 303 | 12% | strong more | 1.1 | 44.6 | 0.0 |
| engrave Elbereth | 0.4 [0.2-0.6] | 0.12 [0.06-0.19] | 1% [0%-1%] | 372 | 24% | 1.0 [0.6-1.4] | 0.17 [0.10-0.24] | 2% [1%-2%] | 440 | 22% | NOT DIFFERENT | 0.1 | 0.7 | 6.7 |
| engrave other text | 0.6 [0.4-1.0] | 0.19 [0.10-0.32] | 1% [1%-2%] | 609 | 34% | 1.4 [0.8-2.1] | 0.24 [0.13-0.35] | 2% [1%-3%] | 609 | 25% | NOT DIFFERENT | 0.2 | 1.1 | 7.1 |
| pray | 0.3 [0.2-0.4] | 0.08 [0.07-0.10] | 1% [0%-1%] | 266 | 5% | 0.9 [0.8-1.1] | 0.16 [0.13-0.19] | 2% [1%-2%] | 409 | 8% | ordinary more | 0.1 | 0.6 | 1.2 |
| kick | 0.2 [0.1-0.3] | 0.05 [0.02-0.11] | 0% [0%-1%] | 167 | 50% | 0.2 [0.1-0.4] | 0.04 [0.02-0.07] | 0% [0%-1%] | 107 | 36% | NOT DIFFERENT | 0.1 | 0.2 | 0.0 |
| eat | 3.7 [2.6-5.6] | 0.83 [0.72-0.98] | 5% [4%-6%] | 2643 | 10% | 3.3 [2.7-4.0] | 0.62 [0.52-0.74] | 6% [5%-8%] | 1594 | 12% | NOT DIFFERENT | 2.9 | 4.7 | 2.7 |
| wear, take off, put on, remove, drop, dip, rub, ready | 27.1 [6.5-60.7] | 1.54 [1.33-1.81] | 10% [9%-11%] | 4892 | 7% | 2.1 [1.6-2.8] | 0.35 [0.29-0.40] | 4% [3%-4%] | 897 | 11% | strong more | 18.2 | 37.3 | 1.4 |
| extended commands (#...) | 5.7 [2.2-12.4] | 0.70 [0.57-0.85] | 4% [4%-5%] | 2232 | 9% | 2.0 [1.5-2.5] | 0.36 [0.28-0.45] | 4% [3%-5%] | 921 | 10% | strong more | 8.5 | 2.5 | 1.8 |

For scale, the decision mix on screens with a hostile adjacent (strong 303,131 decisions, ordinary 105,370): melee 58% vs 71%, step away 8% vs 6%, move still adjacent 18% vs 7%, apply 2% vs 0%, cast 2% vs 4%, zap 1% vs 0%.

## 2. Catalog by item, per verb

Rows are the item families the messages identify, most frequent first (strong plus ordinary). Cells: per 100 episodes [90%% interval]; per 1,000 turns; n; top-account share. "unresolved" and "effect not shown" rows are kept.

### apply

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bag/sack/chest | 4.24 [3.33-5.22] | 0.92 [0.67-1.19] | 2922 | 23% | 127 | 0.43 [0.23-0.63] | 0.07 [0.04-0.11] | 193 | 33% | strong more | 5.94 | 2.30 | 1 |
| stethoscope | 4.36 [2.31-7.21] | 0.73 [0.35-1.25] | 2317 | 37% | 53 | 0.37 [0.13-0.63] | 0.05 [0.02-0.09] | 136 | 32% | strong more | 5.15 | 3.45 | 0 |
| unicorn horn | 3.51 [2.93-4.12] | 0.71 [0.57-0.87] | 2246 | 14% | 114 | 0.13 [0.03-0.22] | 0.01 [0.00-0.02] | 31 | 45% | strong more | 4.88 | 1.93 | 11 |
| whistle | 2.16 [0.54-5.13] | 0.21 [0.13-0.31] | 675 | 17% | 55 | 0.32 [0.09-0.55] | 0.06 [0.02-0.11] | 150 | 58%* | strong more | 0.93 | 3.57 | 0 |
| unresolved apply | 4.94 [0.45-13.31] | 0.16 [0.12-0.20] | 495 | 10% | 74 | 0.24 [0.15-0.34] | 0.04 [0.03-0.06] | 101 | 14% | strong more | 1.55 | 8.83 | 0 |
| cancelled | 0.70 [0.44-1.15] | 0.11 [0.10-0.13] | 355 | 8% | 82 | 0.17 [0.10-0.26] | 0.03 [0.02-0.05] | 83 | 32% | strong more | 0.52 | 0.91 | 0 |
| instrument | 0.42 [0.18-0.66] | 0.10 [0.04-0.18] | 322 | 48% | 19 | 0.19 [0.07-0.36] | 0.03 [0.01-0.06] | 73 | 51%* | NOT DIFFERENT | 0.47 | 0.36 | 0 |
| lamp/candle | 0.82 [0.35-1.66] | 0.10 [0.08-0.14] | 333 | 21% | 69 | 0.12 [0.08-0.17] | 0.02 [0.01-0.03] | 53 | 21% | strong more | 0.62 | 1.05 | 2 |
| blindfold/towel | 0.29 [0.17-0.43] | 0.09 [0.05-0.13] | 276 | 16% | 22 | 0.07 [0.03-0.14] | 0.01 [0.01-0.02] | 34 | 29% | strong more | 0.34 | 0.23 | 0 |
| polearm | 0.30 [0.10-0.55] | 0.09 [0.03-0.16] | 281 | 25% | 11 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 0.32 | 0.29 | 0 |
| camera | 0.14 [0.08-0.23] | 0.04 [0.02-0.06] | 118 | 25% | 20 | 0.25 [0.06-0.51] | 0.04 [0.01-0.09] | 110 | 51%* | NOT DIFFERENT | 0.19 | 0.09 | 0 |
| digging tool | 0.22 [0.07-0.47] | 0.04 [0.02-0.05] | 112 | 24% | 32 | 0.11 [0.06-0.17] | 0.02 [0.01-0.03] | 49 | 16% | NOT DIFFERENT | 0.31 | 0.12 | 5 |
| nothing happens | 0.18 [0.13-0.22] | 0.05 [0.03-0.06] | 149 | 21% | 44 | 0.02 [0.00-0.03] | 0.00 [0.00-0.00] | 6 | 33% | strong more | 0.19 | 0.17 | 0 |
| key/lock pick | 0.30 [0.08-0.72] | 0.03 [0.02-0.04] | 94 | 16% | 37 | 0.03 [0.01-0.04] | 0.01 [0.00-0.01] | 15 | 27% | strong more | 0.13 | 0.50 | 0 |
| wand (broken) | 0.17 [0.11-0.24] | 0.03 [0.02-0.05] | 98 | 21% | 36 | 0.03 [0.01-0.05] | 0.00 [0.00-0.01] | 9 | 22% | strong more | 0.16 | 0.18 | 0 |
| tinning kit | 0.08 [0.05-0.12] | 0.02 [0.01-0.04] | 76 | 21% | 20 | 0.02 [0.00-0.04] | 0.00 [0.00-0.01] | 11 | 36% | strong more | 0.10 | 0.06 | 0 |

(15 more rows with fewer actions are in the json.)

### zap

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| create monster | 1.19 [0.80-1.58] | 0.35 [0.23-0.49] | 1115 | 15% | 56 | 0.25 [0.11-0.40] | 0.04 [0.02-0.07] | 109 | 26% | strong more | 1.56 | 0.75 | 0 |
| directional | 2.06 [1.41-3.11] | 0.30 [0.23-0.37] | 942 | 10% | 103 | 0.32 [0.24-0.41] | 0.05 [0.04-0.06] | 126 | 10% | strong more | 2.13 | 1.98 | 16 |
| magic missile | 0.60 [0.43-0.82] | 0.12 [0.09-0.16] | 378 | 10% | 71 | 0.39 [0.28-0.53] | 0.05 [0.04-0.06] | 129 | 8% | strong more | 0.54 | 0.67 | 17 |
| death | 0.86 [0.62-1.17] | 0.13 [0.09-0.17] | 403 | 14% | 62 | 0.02 [0.00-0.05] | 0.00 [0.00-0.01] | 9 | 44% | strong more | 1.34 | 0.31 | 0 |
| cancelled | 0.49 [0.34-0.68] | 0.11 [0.07-0.15] | 335 | 17% | 71 | 0.20 [0.14-0.27] | 0.03 [0.02-0.04] | 71 | 8% | strong more | 0.50 | 0.47 | 0 |
| striking | 0.34 [0.24-0.46] | 0.09 [0.06-0.11] | 270 | 12% | 56 | 0.21 [0.13-0.31] | 0.03 [0.02-0.05] | 87 | 15% | strong more | 0.29 | 0.40 | 11 |
| sleep | 0.26 [0.18-0.36] | 0.06 [0.04-0.08] | 178 | 15% | 41 | 0.21 [0.12-0.31] | 0.03 [0.02-0.05] | 84 | 21% | NOT DIFFERENT | 0.19 | 0.33 | 7 |
| nothing | 0.29 [0.23-0.37] | 0.07 [0.05-0.08] | 209 | 7% | 65 | 0.12 [0.08-0.17] | 0.02 [0.01-0.02] | 45 | 9% | strong more | 0.29 | 0.28 | 14 |
| detection | 0.68 [0.38-1.17] | 0.08 [0.06-0.10] | 244 | 11% | 57 | 0.03 [0.01-0.05] | 0.00 [0.00-0.01] | 8 | 25% | strong more | 0.72 | 0.63 | 2 |
| teleportation | 0.47 [0.30-0.68] | 0.08 [0.05-0.11] | 243 | 20% | 45 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 5 | 20% | strong more | 0.65 | 0.26 | 8 |
| lightning | 0.32 [0.20-0.50] | 0.05 [0.04-0.07] | 162 | 11% | 42 | 0.09 [0.05-0.15] | 0.01 [0.01-0.02] | 31 | 19% | strong more | 0.31 | 0.34 | 3 |
| fire | 0.37 [0.24-0.56] | 0.06 [0.04-0.08] | 176 | 9% | 49 | 0.04 [0.02-0.08] | 0.01 [0.00-0.01] | 17 | 29% | strong more | 0.35 | 0.38 | 3 |
| cold | 0.83 [0.18-2.10] | 0.04 [0.03-0.06] | 138 | 10% | 45 | 0.08 [0.04-0.12] | 0.01 [0.01-0.02] | 26 | 19% | strong more | 0.21 | 1.54 | 11 |
| zap, effect not shown | 0.72 [0.19-1.60] | 0.04 [0.03-0.06] | 134 | 12% | 45 | 0.04 [0.02-0.06] | 0.01 [0.00-0.01] | 19 | 21% | strong more | 0.46 | 1.02 | 0 |
| light | 0.11 [0.03-0.19] | 0.03 [0.01-0.05] | 89 | 52%* | 18 | 0.02 [0.01-0.03] | 0.00 [0.00-0.01] | 9 | 11% | strong more | 0.16 | 0.05 | 0 |
| speed monster | 0.09 [0.05-0.14] | 0.02 [0.01-0.03] | 58 | 19% | 23 | 0.02 [0.01-0.03] | 0.00 [0.00-0.01] | 9 | 33% | strong more | 0.11 | 0.07 | 0 |

(26 more rows with fewer actions are in the json.)

### cast

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| spell: force bolt | 2.44 [1.23-4.14] | 0.75 [0.37-1.27] | 2368 | 30% | 50 | 12.05 [8.29-16.45] | 2.04 [1.41-2.79] | 5258 | 10% | ordinary more | 1.08 | 4.01 | 0 |
| spell: magic missile | 9.02 [4.12-16.20] | 1.03 [0.56-1.60] | 3259 | 19% | 51 | 1.13 [0.61-1.77] | 0.17 [0.09-0.26] | 435 | 22% | strong more | 11.66 | 6.00 | 0 |
| cast failed or refused | 2.53 [1.49-4.22] | 0.36 [0.27-0.47] | 1143 | 7% | 83 | 0.91 [0.49-1.53] | 0.15 [0.08-0.25] | 388 | 30% | strong more | 3.76 | 1.13 | 0 |
| spell: level 2, not told apart | 1.80 [0.88-3.08] | 0.26 [0.15-0.40] | 828 | 21% | 44 | 0.37 [0.16-0.64] | 0.06 [0.02-0.10] | 142 | 39% | strong more | 2.29 | 1.25 | 0 |
| spell: create monster | 0.89 [0.20-1.82] | 0.28 [0.06-0.56] | 874 | 42% | 22 | 0.03 [0.00-0.06] | 0.01 [0.00-0.01] | 13 | 62%* | strong more | 1.31 | 0.41 | 0 |
| spell: healing | 0.70 [0.47-1.00] | 0.14 [0.09-0.19] | 430 | 7% | 50 | 0.92 [0.48-1.43] | 0.15 [0.08-0.24] | 399 | 22% | NOT DIFFERENT | 0.56 | 0.86 | 0 |
| cast menu, no cast seen | 0.58 [0.38-0.81] | 0.11 [0.08-0.15] | 353 | 10% | 66 | 0.20 [0.14-0.26] | 0.03 [0.02-0.05] | 89 | 8% | strong more | 0.69 | 0.45 | 0 |
| spell: level 1, not told apart | 0.20 [0.12-0.31] | 0.06 [0.03-0.10] | 199 | 20% | 34 | 0.22 [0.13-0.33] | 0.04 [0.03-0.07] | 110 | 23% | NOT DIFFERENT | 0.20 | 0.21 | 0 |
| spell: level 4, not told apart | 0.40 [0.17-0.71] | 0.04 [0.02-0.08] | 141 | 31% | 19 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 0.52 | 0.27 | 0 |
| spell: level 7, not told apart | 0.15 [0.04-0.30] | 0.03 [0.01-0.06] | 90 | 43% | 7 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 0.10 | 0.21 | 0 |
| spell: level 3, not told apart | 0.70 [0.07-1.98] | 0.03 [0.02-0.04] | 86 | 19% | 29 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 3 | 33% | strong more | 1.23 | 0.09 | 0 |
| cast, spell not identified | 0.69 [0.06-1.95] | 0.02 [0.01-0.04] | 76 | 25% | 22 | 0.02 [0.00-0.03] | 0.00 [0.00-0.01] | 8 | 38% | strong more | 1.20 | 0.10 | 0 |
| spell: sleep ray | 0.07 [0.02-0.15] | 0.02 [0.00-0.04] | 56 | 50%* | 9 | 0.06 [0.02-0.11] | 0.01 [0.00-0.02] | 27 | 37% | NOT DIFFERENT | 0.05 | 0.11 | 0 |
| spell: light | 0.12 [0.06-0.19] | 0.02 [0.01-0.04] | 76 | 24% | 17 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 5 | 40% | strong more | 0.13 | 0.11 | 0 |
| spell: finger of death | 0.98 [0.06-2.75] | 0.02 [0.01-0.04] | 71 | 31% | 9 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 1.64 | 0.22 | 0 |
| spell: level 5, not told apart | 0.54 [0.03-1.56] | 0.02 [0.01-0.03] | 53 | 21% | 11 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 0.94 | 0.08 | 0 |

(25 more rows with fewer actions are in the json.)

### read

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| scroll (effect not shown) | 0.29 [0.17-0.46] | 0.05 [0.03-0.07] | 164 | 17% | 46 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 7 | 43% | strong more | 0.45 | 0.10 | 0 |
| create monster | 0.12 [0.08-0.17] | 0.03 [0.02-0.04] | 99 | 14% | 32 | 0.06 [0.04-0.09] | 0.01 [0.01-0.02] | 27 | 26% | strong more | 0.10 | 0.14 | 7 |
| teleportation | 0.11 [0.08-0.15] | 0.03 [0.02-0.04] | 87 | 16% | 30 | 0.05 [0.03-0.08] | 0.01 [0.00-0.01] | 24 | 29% | strong more | 0.13 | 0.09 | 5 |
| cancelled | 0.07 [0.05-0.09] | 0.02 [0.01-0.03] | 61 | 13% | 31 | 0.03 [0.02-0.04] | 0.01 [0.00-0.01] | 14 | 14% | strong more | 0.07 | 0.06 | 0 |
| genocide | 0.06 [0.04-0.09] | 0.02 [0.01-0.03] | 59 | 27% | 27 | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 1 | 100%* | strong more | 0.08 | 0.04 | 0 |
| spellbook | 0.06 [0.03-0.09] | 0.01 [0.01-0.02] | 45 | 11% | 26 | 0.03 [0.01-0.05] | 0.01 [0.00-0.01] | 14 | 29% | strong more | 0.08 | 0.03 | 0 |
| unresolved read | 0.65 [0.06-1.41] | 0.01 [0.01-0.02] | 45 | 22% | 24 | 0.03 [0.01-0.05] | 0.00 [0.00-0.01] | 11 | 18% | strong more | 0.77 | 0.51 | 0 |
| enchant / confuse | 0.10 [0.04-0.18] | 0.01 [0.01-0.02] | 42 | 12% | 31 | 0.03 [0.01-0.05] | 0.00 [0.00-0.01] | 12 | 42% | strong more | 0.13 | 0.05 | 4 |
| identify | 0.03 [0.01-0.05] | 0.01 [0.00-0.01] | 23 | 22% | 17 | 0.04 [0.02-0.06] | 0.01 [0.00-0.01] | 16 | 19% | NOT DIFFERENT | 0.03 | 0.03 | 4 |
| remove curse | 0.08 [0.02-0.16] | 0.01 [0.01-0.02] | 36 | 42% | 16 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 0.14 | 0.01 | 0 |
| magic mapping | 0.06 [0.01-0.14] | 0.01 [0.00-0.01] | 23 | 13% | 16 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 6 | 17% | strong more | 0.10 | 0.01 | 0 |
| other read | 0.02 [0.01-0.04] | 0.01 [0.00-0.01] | 21 | 38% | 13 | 0.02 [0.00-0.03] | 0.00 [0.00-0.00] | 6 | 33% | NOT DIFFERENT | 0.03 | 0.01 | 0 |
| gold detection | 0.03 [0.01-0.04] | 0.01 [0.00-0.01] | 19 | 21% | 10 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 0.04 | 0.01 | 0 |
| earth | 0.02 [0.01-0.03] | 0.00 [0.00-0.00] | 10 | 30% | 7 | 0.02 [0.00-0.04] | 0.00 [0.00-0.00] | 3 | 33% | NOT DIFFERENT | 0.02 | 0.01 | 1 |
| stinking cloud | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 4 | 50%* | 3 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.00 | 0.00 | 0 |
| food detection | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 4 | 25% | 4 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.00 | 0.01 | 0 |

(20 more rows with fewer actions are in the json.)

### quaff

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| healing | 0.87 [0.74-1.05] | 0.16 [0.13-0.19] | 509 | 11% | 96 | 0.42 [0.32-0.51] | 0.07 [0.05-0.08] | 170 | 11% | strong more | 0.80 | 0.95 | 23 |
| cancelled | 0.09 [0.05-0.13] | 0.02 [0.01-0.03] | 57 | 23% | 26 | 0.06 [0.03-0.09] | 0.01 [0.01-0.02] | 26 | 19% | NOT DIFFERENT | 0.02 | 0.15 | 0 |
| unresolved quaff | 0.09 [0.04-0.17] | 0.01 [0.01-0.01] | 34 | 9% | 26 | 0.04 [0.01-0.08] | 0.01 [0.00-0.01] | 14 | 36% | NOT DIFFERENT | 0.13 | 0.04 | 0 |
| gain level | 0.09 [0.03-0.18] | 0.01 [0.01-0.02] | 38 | 32% | 19 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 0.14 | 0.02 | 1 |
| detection | 0.02 [0.01-0.02] | 0.01 [0.00-0.01] | 19 | 42% | 12 | 0.02 [0.01-0.03] | 0.00 [0.00-0.01] | 9 | 11% | NOT DIFFERENT | 0.02 | 0.01 | 1 |
| gain ability / restore | 0.02 [0.01-0.04] | 0.01 [0.00-0.01] | 21 | 14% | 13 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 0.02 | 0.03 | 0 |
| booze/juice/water | 0.02 [0.01-0.04] | 0.01 [0.00-0.01] | 18 | 50%* | 9 | 0.01 [0.00-0.03] | 0.00 [0.00-0.00] | 3 | 67%* | NOT DIFFERENT | 0.03 | 0.01 | 1 |
| confusion | 0.01 [0.00-0.03] | 0.00 [0.00-0.01] | 11 | 55%* | 5 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 0.03 | 0.00 | 0 |
| gain energy | 0.01 [0.00-0.03] | 0.00 [0.00-0.00] | 6 | 33% | 5 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 3 | 33% | too few | 0.02 | 0.01 | 0 |
| speed | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 5 | 20% | 5 | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 2 | 50%* | too few | 0.01 | 0.01 | 0 |
| levitation | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 2 | 100%* | 1 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 3 | 33% | too few | 0.00 | 0.00 | 0 |
| by inventory: potions of healing | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 3 | 33% | 3 | 0.01 [0.00-0.01] | 0.00 [0.00-0.00] | 2 | 50%* | too few | 0.00 | 0.00 | 0 |
| by inventory: potion of full healing | 0.02 [0.00-0.04] | 0.00 [0.00-0.00] | 4 | 50%* | 3 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 1 | 100%* | too few | 0.03 | 0.00 | 0 |
| by inventory: diluted potions of full healing | 0.01 [0.00-0.03] | 0.00 [0.00-0.00] | 5 | 40% | 4 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.02 | 0.00 | 0 |
| invisibility | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 4 | 25% | 4 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.00 | 0.01 | 0 |
| by inventory: potion of healing | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 4 | 25% | 4 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.00 | 0.01 | 0 |

(19 more rows with fewer actions are in the json.)

### throw

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dagger / knife | 0.69 [0.28-1.24] | 0.23 [0.09-0.41] | 731 | 39% | 41 | 3.41 [0.69-7.96] | 0.62 [0.13-1.43] | 1599 | 68%* | NOT DIFFERENT | 0.69 | 0.68 | 1726 |
| unresolved missile | 0.49 [0.32-0.72] | 0.17 [0.11-0.25] | 549 | 11% | 70 | 1.27 [0.73-1.88] | 0.24 [0.14-0.35] | 614 | 22% | NOT DIFFERENT | 0.29 | 0.72 | 672 |
| dart | 0.55 [0.23-0.96] | 0.20 [0.08-0.34] | 627 | 27% | 21 | 0.80 [0.38-1.29] | 0.15 [0.07-0.24] | 397 | 25% | NOT DIFFERENT | 0.24 | 0.89 | 8 |
| arrow | 0.11 [0.02-0.24] | 0.04 [0.01-0.09] | 135 | 58%* | 12 | 0.31 [0.08-0.58] | 0.06 [0.02-0.11] | 153 | 43% | NOT DIFFERENT | 0.01 | 0.23 | 3 |
| other missile | 0.04 [0.02-0.06] | 0.01 [0.01-0.02] | 42 | 24% | 18 | 0.29 [0.04-0.70] | 0.05 [0.01-0.13] | 140 | 83%* | NOT DIFFERENT | 0.02 | 0.06 | 5 |
| returning (boomerang, aklys) | 0.09 [0.02-0.20] | 0.03 [0.01-0.07] | 101 | 50%* | 8 | 0.13 [0.01-0.27] | 0.02 [0.00-0.05] | 61 | 59%* | NOT DIFFERENT | 0.05 | 0.14 | 0 |
| thrown melee weapon | 0.11 [0.02-0.25] | 0.03 [0.01-0.07] | 102 | 64%* | 15 | 0.04 [0.02-0.07] | 0.01 [0.00-0.01] | 21 | 33% | NOT DIFFERENT | 0.14 | 0.07 | 0 |
| spear / javelin | 0.03 [0.01-0.05] | 0.01 [0.00-0.02] | 35 | 40% | 11 | 0.08 [0.04-0.14] | 0.02 [0.01-0.03] | 40 | 25% | NOT DIFFERENT | 0.00 | 0.06 | 0 |
| food or corpse thrown | 0.02 [0.02-0.03] | 0.01 [0.01-0.01] | 27 | 15% | 22 | 0.03 [0.01-0.05] | 0.01 [0.00-0.01] | 14 | 36% | NOT DIFFERENT | 0.01 | 0.04 | 4 |
| crossbow bolt | 0.02 [0.00-0.05] | 0.01 [0.00-0.02] | 25 | 44% | 5 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 3 | 33% | NOT DIFFERENT | 0.02 | 0.02 | 2 |
| shuriken | 0.01 [0.00-0.02] | 0.00 [0.00-0.01] | 8 | 88%* | 2 | 0.03 [0.00-0.08] | 0.01 [0.00-0.02] | 14 | 100%* | NOT DIFFERENT | 0.00 | 0.01 | 0 |
| potion thrown | 0.02 [0.00-0.04] | 0.00 [0.00-0.01] | 12 | 50%* | 5 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 4 | 25% | NOT DIFFERENT | 0.03 | 0.01 | 0 |
| rock / gem / stone | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 3 | 67%* | 2 | 0.01 [0.00-0.03] | 0.00 [0.00-0.01] | 7 | 57%* | too few | 0.00 | 0.00 | 19 |
| force bolt | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 2 | 100%* | 1 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 5 | 20% | too few | 0.00 | 0.00 | 0 |
| wand, scroll or ring thrown | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 5 | 60%* | 3 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.00 | 0.00 | 0 |
| sleep | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 1 | 100%* | 1 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.00 | 0.00 | 0 |

(1 more rows with fewer actions are in the json.)

### fire (quiver)

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dagger / knife | 1.59 [1.00-2.18] | 0.52 [0.33-0.74] | 1651 | 18% | 47 | 4.03 [2.65-5.67] | 0.73 [0.47-1.03] | 1887 | 15% | NOT DIFFERENT | 1.16 | 2.07 | 0 |
| dart | 0.73 [0.41-1.13] | 0.26 [0.15-0.39] | 824 | 12% | 29 | 3.43 [1.78-5.43] | 0.64 [0.34-1.01] | 1654 | 27% | NOT DIFFERENT | 0.82 | 0.62 | 0 |
| arrow | 1.21 [0.36-2.39] | 0.37 [0.12-0.71] | 1181 | 48% | 16 | 1.39 [0.56-2.44] | 0.25 [0.10-0.44] | 636 | 31% | NOT DIFFERENT | 1.69 | 0.67 | 0 |
| shuriken | 0.17 [0.02-0.33] | 0.05 [0.01-0.11] | 163 | 70%* | 5 | 0.02 [0.00-0.04] | 0.00 [0.00-0.01] | 10 | 60%* | NOT DIFFERENT | 0.29 | 0.02 | 0 |
| rock / gem / stone | 0.08 [0.03-0.16] | 0.03 [0.01-0.06] | 95 | 37% | 7 | 0.15 [0.05-0.31] | 0.03 [0.01-0.06] | 77 | 47% | NOT DIFFERENT | 0.12 | 0.05 | 0 |
| crossbow bolt | 0.10 [0.01-0.26] | 0.03 [0.00-0.07] | 95 | 70%* | 3 | 0.07 [0.02-0.12] | 0.01 [0.00-0.02] | 35 | 26% | NOT DIFFERENT | 0.03 | 0.20 | 0 |
| returning (boomerang, aklys) | 0.08 [0.02-0.15] | 0.03 [0.01-0.06] | 94 | 39% | 8 | 0.04 [0.00-0.12] | 0.01 [0.00-0.02] | 21 | 90%* | NOT DIFFERENT | 0.09 | 0.07 | 0 |
| unresolved missile | 0.09 [0.04-0.17] | 0.01 [0.01-0.02] | 42 | 12% | 25 | 0.07 [0.04-0.10] | 0.01 [0.01-0.02] | 32 | 12% | NOT DIFFERENT | 0.12 | 0.05 | 0 |
| other missile | 0.02 [0.01-0.04] | 0.01 [0.00-0.01] | 21 | 43% | 5 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | strong more | 0.04 | 0.00 | 0 |
| force bolt | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 4 | 50%* | 3 | 0.03 [0.01-0.05] | 0.01 [0.00-0.01] | 13 | 23% | NOT DIFFERENT | 0.00 | 0.00 | 0 |
| magic missile | 0.02 [0.01-0.03] | 0.00 [0.00-0.01] | 9 | 33% | 6 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.02 | 0.01 | 0 |
| food or corpse thrown | 0.20 [0.00-0.63] | 0.00 [0.00-0.00] | 2 | 50%* | 2 | 0.01 [0.00-0.02] | 0.00 [0.00-0.00] | 4 | 25% | too few | 0.00 | 0.43 | 0 |
| sleep | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | 0 | 0.01 [0.00-0.03] | 0.00 [0.00-0.01] | 5 | 100%* | too few | 0.00 | 0.00 | 0 |
| thrown melee weapon | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 1 | 100%* | 1 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.00 | 0.00 | 0 |
| spear / javelin | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 1 | 100%* | 1 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.00 | 0.00 | 0 |
| death | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 1 | 100%* | 1 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.00 | 0.00 | 0 |

### wield (w)

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cancelled | 2.59 [0.64-5.15] | 0.73 [0.16-1.53] | 2308 | 74%* | 64 | 4.57 [0.56-9.99] | 0.84 [0.10-1.87] | 2165 | 82%* | NOT DIFFERENT | 0.70 | 4.75 | 0 |
| wield | 19.19 [1.45-56.54] | 0.47 [0.38-0.58] | 1482 | 8% | 116 | 1.11 [0.83-1.39] | 0.21 [0.16-0.26] | 536 | 15% | strong more | 1.88 | 39.03 | 29 |
| bare hands | 0.47 [0.04-1.31] | 0.02 [0.01-0.03] | 71 | 21% | 19 | 0.18 [0.07-0.28] | 0.03 [0.01-0.05] | 88 | 38% | NOT DIFFERENT | 0.06 | 0.93 | 5 |
| unresolved wield | 1.67 [0.04-5.10] | 0.02 [0.01-0.03] | 64 | 17% | 32 | 0.06 [0.04-0.08] | 0.01 [0.01-0.02] | 29 | 14% | NOT DIFFERENT | 0.05 | 3.52 | 0 |

### swap weapons (x)

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| unresolved wield | 21.07 [0.70-63.91] | 0.31 [0.20-0.46] | 992 | 20% | 71 | 0.57 [0.37-0.81] | 0.11 [0.07-0.15] | 278 | 12% | strong more | 0.95 | 44.13 | 0 |
| wield | 0.31 [0.08-0.72] | 0.03 [0.02-0.04] | 100 | 15% | 30 | 0.05 [0.02-0.07] | 0.01 [0.00-0.01] | 24 | 12% | strong more | 0.14 | 0.49 | 0 |
| bare hands | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 2 | 100%* | 1 | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 1 | 100%* | too few | 0.00 | 0.00 | 0 |
| cancelled | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 1 | 100%* | 1 | 0.00 [0.00-0.00] | 0.00 [0.00-0.00] | 0 | - | too few | 0.00 | 0.00 | 0 |

### engrave Elbereth

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| elbereth | 0.39 [0.22-0.61] | 0.12 [0.06-0.19] | 372 | 24% | 43 | 0.96 [0.58-1.35] | 0.17 [0.10-0.24] | 440 | 22% | NOT DIFFERENT | 0.13 | 0.69 | 397 |

### engrave other text

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| engrave | 0.63 [0.35-0.99] | 0.19 [0.10-0.32] | 609 | 34% | 62 | 1.42 [0.78-2.09] | 0.24 [0.13-0.35] | 609 | 25% | NOT DIFFERENT | 0.24 | 1.08 | 426 |

### pray

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pray | 0.16 [0.12-0.22] | 0.04 [0.03-0.05] | 140 | 10% | 62 | 0.53 [0.45-0.61] | 0.09 [0.08-0.11] | 237 | 12% | ordinary more | 0.05 | 0.30 | 39 |
| extended command | 0.15 [0.11-0.20] | 0.04 [0.03-0.05] | 126 | 5% | 60 | 0.40 [0.30-0.52] | 0.07 [0.05-0.09] | 172 | 10% | NOT DIFFERENT | 0.05 | 0.26 | 35 |

### kick

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kick | 0.15 [0.06-0.31] | 0.05 [0.02-0.10] | 166 | 50%* | 37 | 0.21 [0.10-0.37] | 0.04 [0.02-0.07] | 106 | 37% | NOT DIFFERENT | 0.07 | 0.25 | 0 |
| extended command | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 1 | 100%* | 1 | 0.00 [0.00-0.01] | 0.00 [0.00-0.00] | 1 | 100%* | too few | 0.00 | 0.00 | 0 |

### eat

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| eat | 3.74 [2.59-5.58] | 0.83 [0.72-0.98] | 2643 | 10% | 149 | 3.34 [2.75-4.02] | 0.62 [0.52-0.74] | 1594 | 12% | NOT DIFFERENT | 2.91 | 4.70 | 185 |

### wear, take off, put on, remove, drop, dip, rub, ready

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| equipment: drop | 2.92 [1.07-6.56] | 0.31 [0.25-0.37] | 984 | 13% | 112 | 0.77 [0.55-1.06] | 0.12 [0.10-0.14] | 301 | 8% | strong more | 4.66 | 0.93 | 27 |
| equipment: put on | 8.95 [1.41-23.15] | 0.34 [0.26-0.45] | 1094 | 8% | 101 | 0.23 [0.16-0.33] | 0.04 [0.03-0.05] | 98 | 17% | strong more | 3.47 | 15.24 | 4 |
| equipment: remove | 1.43 [1.10-1.91] | 0.32 [0.24-0.40] | 1001 | 9% | 89 | 0.11 [0.06-0.17] | 0.02 [0.01-0.03] | 51 | 18% | strong more | 1.67 | 1.16 | 1 |
| equipment: wear | 2.47 [0.64-5.88] | 0.21 [0.17-0.27] | 677 | 12% | 84 | 0.43 [0.30-0.61] | 0.07 [0.05-0.08] | 176 | 13% | strong more | 1.12 | 4.01 | 25 |
| equipment: take off | 8.11 [0.37-22.76] | 0.15 [0.10-0.20] | 468 | 14% | 74 | 0.27 [0.18-0.36] | 0.05 [0.03-0.06] | 126 | 24% | strong more | 1.92 | 15.21 | 18 |
| equipment: dip | 2.59 [0.50-6.26] | 0.14 [0.11-0.18] | 444 | 9% | 58 | 0.10 [0.06-0.16] | 0.02 [0.01-0.03] | 53 | 21% | strong more | 4.37 | 0.54 | 18 |
| equipment: ready | 0.41 [0.10-1.01] | 0.05 [0.03-0.07] | 162 | 16% | 38 | 0.15 [0.10-0.21] | 0.03 [0.02-0.04] | 76 | 12% | NOT DIFFERENT | 0.67 | 0.12 | 0 |
| equipment: rub | 0.21 [0.04-0.55] | 0.02 [0.01-0.03] | 62 | 24% | 18 | 0.05 [0.02-0.10] | 0.01 [0.00-0.01] | 16 | 19% | strong more | 0.31 | 0.10 | 0 |

### extended commands (#...)

| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| extended command | 5.68 [2.23-12.41] | 0.70 [0.57-0.85] | 2232 | 9% | 133 | 1.97 [1.52-2.54] | 0.36 [0.28-0.45] | 921 | 10% | strong more | 8.48 | 2.48 | 97 |

### Wield and swap detail: what is wielded

| weapon wielded | strong n | top acct | ordinary n | top acct |
|---|---|---|---|---|
| +6 excalibur | 101 | 57%* | 0 | - |
| cockatrice corpse | 89 | 15% | 3 | 100%* |
| pick-axe | 55 | 82%* | 6 | 33% |
| +7 magicbane | 53 | 42% | 0 | - |
| +6 stormbringer | 49 | 41% | 0 | - |
| +7 grayswandir | 48 | 67%* | 0 | - |
| long sword | 46 | 39% | 19 | 37% |
| +7 mjollnir | 42 | 64%* | 0 | - |
| +0 yumi | 41 | 73%* | 19 | 100%* |
| +6 staff of aesculapius | 38 | 97%* | 0 | - |
| athame | 35 | 37% | 12 | 33% |
| +7 stormbringer | 33 | 48% | 0 | - |

## 3. How much of "apply" is about the fight

Classes: fight = unicorn horn, stethoscope, magic whistle or other whistle, musical instrument, mirror, camera, polearm, whip, leash, bag of tricks, a broken wand, and a digging tool applied downward with a hostile adjacent; ambiguous = blindfold or towel, digging tool otherwise, directional tool with no message; incidental = bag, sack or chest, lamp or candle, tinning kit, key or lock pick, marker, bell, grease, figurine, crystal ball; plus cancelled and unresolved.

| group | applies | fight | ambiguous | incidental | cancelled | unresolved | share with a hostile adjacent | fight share among adjacent applies |
|---|---|---|---|---|---|---|---|---|
| ascended | 7638 | 57% [48%-66%] | 3% [2%-5%] | 34% [24%-42%] | 3% [2%-3%] | 4% [3%-5%] | 54% | 66% |
| near | 3380 | 51% [47%-57%] | 6% [3%-8%] | 28% [24%-31%] | 5% [4%-5%] | 11% [8%-14%] | 44% | 62% |
| strong | 11018 | 55% [48%-62%] | 4% [3%-6%] | 32% [25%-38%] | 3% [3%-4%] | 6% [5%-8%] | 51% | 65% |
| ordinary | 1113 | 48% [38%-55%] | 10% [7%-15%] | 25% [19%-30%] | 8% [6%-9%] | 10% [6%-16%] | 45% | 65% |
| ybc | 19 | 58% [28%-88%] | 26% [0%-53%] | 16% [0%-42%] | 0% [0%-0%] | 0% [0%-0%] | 32% | 100% |

## 4. When in the fight, and what follows (descriptive)

Items are used when a fight is going badly or a special monster appears, so what follows reflects why the item was chosen, not what the item does. "First 3 turns" = the action came within 3 turns of the start of the latest episode it belongs to. HP band is HP over max HP before the key. Crowd = two hostile species engaged or two letters adjacent. "Killed" = that episode's monster died within 5 turns; "left" = the episode ended without a kill, or the hero stepped away or took stairs, within 5 turns; "died" = the hero died within 5 turns; HP change = HP fraction 5 turns on minus HP fraction at the action.

| item | group | n | first 3 turns | HP <=1/3 | HP >2/3 | crowd | hostile adjacent | killed in 5 | left in 5 | hero died in 5 | HP change in 5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| apply: unicorn horn | strong | 2246 | 78% [75%-80%] | 3% [2%-5%] | 81% [78%-84%] | 46% [43%-49%] | 54% [50%-57%] | 55% [50%-60%] | 24% [21%-27%] | 1% [1%-2%] | -0.02 [-0.02--0.01] |
| apply: unicorn horn | ordinary | 31 | 58% [43%-72%] | 16% [0%-27%] | 61% [50%-93%] | 39% [14%-49%] | 45% [32%-57%] | 55% [44%-79%] | 16% [4%-35%] | 10% [0%-16%] | -0.00 [-0.04-0.01] |
| apply: stethoscope | strong | 2317 | 76% [71%-78%] | 2% [2%-4%] | 83% [78%-86%] | 44% [41%-51%] | 79% [67%-85%] | 72% [66%-75%] | 13% [11%-16%] | 0% [0%-0%] | -0.02 [-0.02--0.01] |
| apply: stethoscope | ordinary | 136 | 36% [29%-48%] | 10% [2%-15%] | 71% [56%-87%] | 15% [7%-26%] | 85% [71%-96%] | 49% [41%-59%] | 14% [4%-21%] | 0% [0%-0%] | -0.01 [-0.04-0.01] |
| apply: bag/sack/chest | strong | 2922 | 72% [68%-74%] | 5% [3%-8%] | 82% [78%-85%] | 32% [29%-35%] | 43% [39%-45%] | 61% [55%-64%] | 20% [18%-22%] | 1% [0%-2%] | 0.02 [0.01-0.03] |
| apply: bag/sack/chest | ordinary | 193 | 67% [58%-73%] | 10% [6%-13%] | 78% [73%-85%] | 10% [6%-12%] | 36% [27%-44%] | 64% [55%-71%] | 7% [5%-9%] | 0% [0%-2%] | -0.01 [-0.04-0.01] |
| apply: whistle | strong | 675 | 61% [56%-65%] | 3% [1%-6%] | 86% [81%-90%] | 24% [18%-30%] | 44% [40%-48%] | 52% [48%-56%] | 31% [25%-35%] | 0% [0%-1%] | -0.03 [-0.04--0.01] |
| apply: whistle | ordinary | 150 | 26% [13%-57%] | 2% [0%-7%] | 88% [63%-97%] | 4% [1%-10%] | 20% [10%-46%] | 18% [10%-53%] | 23% [13%-47%] | 0% [0%-0%] | -0.02 [-0.06--0.01] |
| apply: lamp/candle | strong | 333 | 73% [67%-77%] | 1% [0%-2%] | 91% [88%-94%] | 31% [25%-36%] | 35% [28%-41%] | 69% [61%-76%] | 17% [13%-23%] | 0% [0%-0%] | -0.00 [-0.01-0.01] |
| apply: lamp/candle | ordinary | 53 | 87% [77%-93%] | 2% [0%-6%] | 87% [80%-94%] | 11% [5%-22%] | 34% [21%-44%] | 79% [65%-89%] | 9% [4%-18%] | 0% [0%-0%] | -0.04 [-0.07--0.01] |
| apply: polearm | strong | 281 | 82% [70%-91%] | 5% [1%-9%] | 83% [71%-95%] | 18% [7%-30%] | 11% [2%-21%] | 94% [86%-99%] | 1% [0%-2%] | 0% [0%-0%] | -0.01 [-0.03-0.01] |
| apply: digging tool sideways | strong | 110 | 66% [55%-81%] | 3% [0%-9%] | 92% [80%-99%] | 14% [6%-21%] | 46% [31%-57%] | 69% [59%-83%] | 6% [1%-11%] | 0% [0%-0%] | -0.02 [-0.03--0.01] |
| apply: digging tool sideways | ordinary | 42 | 57% [46%-69%] | 2% [0%-7%] | 90% [81%-97%] | 5% [0%-12%] | 17% [2%-36%] | 64% [46%-80%] | 0% [0%-0%] | 0% [0%-0%] | -0.04 [-0.07--0.01] |
| quaff: healing | strong | 509 | 58% [53%-63%] | 42% [34%-51%] | 14% [11%-18%] | 50% [45%-56%] | 58% [52%-64%] | 54% [50%-58%] | 21% [16%-24%] | 1% [0%-2%] | 0.34 [0.32-0.37] |
| quaff: healing | ordinary | 170 | 37% [30%-45%] | 71% [61%-80%] | 8% [3%-14%] | 21% [14%-27%] | 69% [60%-79%] | 52% [44%-62%] | 19% [14%-24%] | 5% [2%-8%] | 0.30 [0.25-0.36] |
| zap: death | strong | 403 | 96% [93%-97%] | 3% [2%-5%] | 84% [78%-88%] | 58% [52%-64%] | 74% [69%-79%] | 84% [80%-89%] | 7% [4%-10%] | 2% [1%-3%] | -0.02 [-0.04--0.01] |
| zap: create monster | strong | 1115 | 98% [96%-98%] | 0% [0%-0%] | 97% [95%-98%] | 22% [17%-29%] | 12% [10%-15%] | 90% [87%-93%] | 4% [3%-6%] | 0% [0%-0%] | -0.01 [-0.01--0.01] |
| zap: create monster | ordinary | 109 | 96% [94%-99%] | 1% [0%-3%] | 85% [72%-94%] | 16% [8%-22%] | 11% [7%-16%] | 89% [84%-95%] | 5% [2%-9%] | 1% [0%-3%] | -0.02 [-0.04--0.01] |
| zap: magic missile | strong | 378 | 82% [77%-86%] | 6% [3%-9%] | 77% [70%-83%] | 42% [36%-48%] | 28% [22%-35%] | 59% [53%-65%] | 21% [17%-26%] | 0% [0%-1%] | -0.03 [-0.04--0.01] |
| zap: magic missile | ordinary | 129 | 70% [62%-79%] | 18% [12%-24%] | 50% [38%-61%] | 33% [23%-44%] | 38% [27%-48%] | 68% [58%-78%] | 13% [8%-19%] | 5% [1%-9%] | -0.04 [-0.07--0.02] |
| zap: sleep | strong | 178 | 78% [73%-84%] | 8% [4%-12%] | 66% [56%-74%] | 40% [33%-49%] | 43% [32%-53%] | 43% [37%-50%] | 24% [17%-31%] | 2% [0%-4%] | -0.01 [-0.02-0.01] |
| zap: sleep | ordinary | 84 | 79% [72%-85%] | 14% [8%-22%] | 64% [56%-73%] | 25% [16%-35%] | 56% [45%-66%] | 46% [37%-61%] | 19% [12%-24%] | 6% [2%-12%] | -0.03 [-0.04--0.01] |
| zap: striking | strong | 270 | 78% [73%-84%] | 4% [2%-7%] | 75% [69%-81%] | 26% [20%-34%] | 31% [24%-39%] | 78% [72%-84%] | 9% [6%-13%] | 0% [0%-1%] | -0.01 [-0.02--0.00] |
| zap: striking | ordinary | 87 | 74% [63%-87%] | 20% [10%-28%] | 48% [37%-61%] | 21% [12%-29%] | 47% [35%-60%] | 75% [66%-82%] | 15% [8%-23%] | 6% [2%-10%] | -0.03 [-0.05--0.00] |
| cast: spell: magic missile | strong | 3259 | 90% [88%-92%] | 1% [0%-2%] | 92% [89%-95%] | 46% [42%-51%] | 48% [44%-52%] | 87% [84%-90%] | 6% [4%-7%] | 0% [0%-0%] | -0.01 [-0.02--0.01] |
| cast: spell: magic missile | ordinary | 435 | 88% [85%-91%] | 6% [4%-8%] | 76% [70%-82%] | 18% [13%-24%] | 51% [44%-56%] | 89% [86%-91%] | 6% [4%-8%] | 1% [0%-2%] | -0.03 [-0.05--0.01] |
| cast: spell: force bolt | strong | 2368 | 85% [83%-89%] | 2% [1%-2%] | 85% [83%-87%] | 15% [12%-20%] | 37% [32%-42%] | 86% [83%-89%] | 6% [4%-7%] | 0% [0%-0%] | -0.02 [-0.02--0.01] |
| cast: spell: force bolt | ordinary | 5258 | 82% [80%-84%] | 4% [3%-5%] | 76% [74%-78%] | 12% [10%-13%] | 52% [49%-56%] | 87% [84%-90%] | 6% [5%-8%] | 0% [0%-1%] | -0.03 [-0.03--0.02] |
| cast: spell: healing | strong | 430 | 53% [48%-58%] | 22% [16%-29%] | 20% [14%-26%] | 39% [32%-46%] | 57% [51%-64%] | 51% [44%-57%] | 18% [13%-23%] | 3% [1%-5%] | 0.21 [0.19-0.23] |
| cast: spell: healing | ordinary | 399 | 36% [32%-39%] | 33% [25%-41%] | 10% [7%-15%] | 17% [10%-28%] | 73% [67%-77%] | 55% [46%-62%] | 15% [9%-22%] | 0% [0%-1%] | 0.22 [0.19-0.27] |
| throw: dagger / knife | strong | 731 | 79% [74%-85%] | 1% [0%-3%] | 91% [83%-95%] | 11% [6%-18%] | 25% [16%-43%] | 68% [56%-74%] | 13% [10%-20%] | 0% [0%-0%] | -0.02 [-0.03--0.01] |
| throw: dagger / knife | ordinary | 1599 | 80% [78%-86%] | 4% [3%-10%] | 81% [78%-84%] | 8% [6%-11%] | 45% [22%-49%] | 76% [49%-81%] | 12% [8%-31%] | 0% [0%-1%] | -0.03 [-0.03--0.01] |
| throw: dart | strong | 627 | 55% [46%-64%] | 1% [0%-2%] | 83% [77%-91%] | 9% [3%-13%] | 43% [32%-53%] | 49% [44%-54%] | 14% [10%-17%] | 0% [0%-0%] | -0.01 [-0.02-0.00] |
| throw: dart | ordinary | 397 | 55% [48%-67%] | 4% [2%-6%] | 76% [61%-89%] | 4% [2%-6%] | 32% [24%-45%] | 46% [41%-53%] | 15% [10%-21%] | 0% [0%-0%] | -0.00 [-0.02-0.01] |
| wield: wield | strong | 1482 | 78% [75%-81%] | 2% [1%-2%] | 90% [88%-92%] | 26% [19%-34%] | 60% [54%-66%] | 74% [68%-78%] | 11% [9%-14%] | 0% [0%-0%] | -0.02 [-0.03--0.01] |
| wield: wield | ordinary | 536 | 72% [67%-76%] | 3% [1%-4%] | 85% [82%-89%] | 7% [5%-9%] | 66% [61%-72%] | 77% [72%-81%] | 6% [4%-8%] | 0% [0%-1%] | -0.07 [-0.08--0.06] |
| elbereth: elbereth | strong | 372 | 57% [46%-67%] | 14% [11%-20%] | 58% [49%-65%] | 20% [16%-26%] | 60% [51%-74%] | 29% [20%-34%] | 33% [29%-37%] | 0% [0%-2%] | -0.02 [-0.04-0.01] |
| elbereth: elbereth | ordinary | 440 | 50% [47%-54%] | 24% [19%-31%] | 45% [37%-52%] | 15% [11%-18%] | 73% [65%-81%] | 16% [12%-19%] | 35% [28%-41%] | 2% [1%-4%] | 0.01 [-0.01-0.03] |
| pray: pray | strong | 140 | 39% [33%-45%] | 74% [67%-81%] | 18% [12%-24%] | 25% [19%-31%] | 71% [63%-79%] | 47% [40%-54%] | 25% [19%-31%] | 9% [6%-14%] | 0.50 [0.44-0.56] |
| pray: pray | ordinary | 237 | 35% [29%-39%] | 82% [78%-86%] | 8% [5%-10%] | 18% [13%-23%] | 83% [78%-86%] | 41% [37%-46%] | 14% [11%-18%] | 6% [3%-9%] | 0.62 [0.57-0.66] |
| ext: extended command | strong | 2232 | 68% [65%-72%] | 2% [2%-4%] | 86% [83%-88%] | 22% [18%-28%] | 35% [31%-39%] | 67% [61%-72%] | 12% [10%-15%] | 0% [0%-1%] | -0.01 [-0.02--0.00] |
| ext: extended command | ordinary | 921 | 62% [56%-67%] | 9% [5%-14%] | 72% [66%-78%] | 9% [7%-11%] | 53% [47%-60%] | 73% [66%-79%] | 10% [7%-15%] | 1% [0%-2%] | -0.00 [-0.03-0.03] |

Stage and XL shares for the same items are in the json under "timing" (D1 = Dlvl 1-4, D2 = 5-9, D3 = 10-14, D4 = 15-24, D5 = 25+; X1 = XL 1-5, X2 = 6-9, X3 = 10-13, X4 = 14+).

## 5. Where strong and ordinary differ, ranked by effect size

Item families with at least 100 actions in either group and non-overlapping per-1,000-turn intervals, ranked by the absolute difference in actions per 1,000 observed turns. Ratio = strong rate over ordinary rate. Cells where one account makes half or more are marked.

| rank | item | strong per 1,000 turns | ordinary per 1,000 turns | difference | ratio | strong n | strong accts | top acct strong | direction |
|---|---|---|---|---|---|---|---|---|---|
| 1 | cast: spell: force bolt | 0.75 [0.37-1.27] | 2.04 [1.41-2.79] | -1.29 | 0.4 | 2368 | 50 | 30% | ordinary more |
| 2 | cast: spell: magic missile | 1.03 [0.56-1.60] | 0.17 [0.09-0.26] | +0.86 | 6.1 | 3259 | 51 | 19% | strong more |
| 3 | apply: bag/sack/chest | 0.92 [0.67-1.19] | 0.07 [0.04-0.11] | +0.85 | 12.3 | 2922 | 127 | 23% | strong more |
| 4 | apply: unicorn horn | 0.71 [0.57-0.87] | 0.01 [0.00-0.02] | +0.70 | 59.0 | 2246 | 114 | 14% | strong more |
| 5 | apply: stethoscope | 0.73 [0.35-1.25] | 0.05 [0.02-0.09] | +0.68 | 13.9 | 2317 | 53 | 37% | strong more |
| 6 | ext: extended command | 0.70 [0.57-0.85] | 0.36 [0.28-0.45] | +0.35 | 2.0 | 2232 | 133 | 9% | strong more |
| 7 | zap: create monster | 0.35 [0.23-0.49] | 0.04 [0.02-0.07] | +0.31 | 8.3 | 1115 | 56 | 15% | strong more |
| 8 | equip: equipment: put on | 0.34 [0.26-0.45] | 0.04 [0.03-0.05] | +0.31 | 9.1 | 1094 | 101 | 8% | strong more |
| 9 | equip: equipment: remove | 0.32 [0.24-0.40] | 0.02 [0.01-0.03] | +0.30 | 15.9 | 1001 | 89 | 9% | strong more |
| 10 | cast: spell: create monster | 0.28 [0.06-0.56] | 0.01 [0.00-0.01] | +0.27 | 55.1 | 874 | 22 | 42% | strong more |
| 11 | wield: wield | 0.47 [0.38-0.58] | 0.21 [0.16-0.26] | +0.26 | 2.2 | 1482 | 116 | 8% | strong more |
| 12 | zap: directional | 0.30 [0.23-0.37] | 0.05 [0.04-0.06] | +0.25 | 6.1 | 942 | 103 | 10% | strong more |
| 13 | cast: cast failed or refused | 0.36 [0.27-0.47] | 0.15 [0.08-0.25] | +0.21 | 2.4 | 1143 | 83 | 7% | strong more |
| 14 | cast: spell: level 2, not told apart | 0.26 [0.15-0.40] | 0.06 [0.02-0.10] | +0.21 | 4.7 | 828 | 44 | 21% | strong more |
| 15 | xswap: unresolved wield | 0.31 [0.20-0.46] | 0.11 [0.07-0.15] | +0.20 | 2.9 | 992 | 71 | 20% | strong more |
| 16 | equip: equipment: drop | 0.31 [0.25-0.37] | 0.12 [0.10-0.14] | +0.19 | 2.7 | 984 | 112 | 13% | strong more |
| 17 | apply: whistle | 0.21 [0.13-0.31] | 0.06 [0.02-0.11] | +0.15 | 3.7 | 675 | 55 | 17% | strong more |
| 18 | equip: equipment: wear | 0.21 [0.17-0.27] | 0.07 [0.05-0.08] | +0.15 | 3.1 | 677 | 84 | 12% | strong more |
| 19 | zap: death | 0.13 [0.09-0.17] | 0.00 [0.00-0.01] | +0.12 | 36.3 | 403 | 62 | 14% | strong more |
| 20 | equip: equipment: dip | 0.14 [0.11-0.18] | 0.02 [0.01-0.03] | +0.12 | 6.8 | 444 | 58 | 9% | strong more |
| 21 | apply: unresolved apply | 0.16 [0.12-0.20] | 0.04 [0.03-0.06] | +0.12 | 4.0 | 495 | 74 | 10% | strong more |
| 22 | equip: equipment: take off | 0.15 [0.10-0.20] | 0.05 [0.03-0.06] | +0.10 | 3.0 | 468 | 74 | 14% | strong more |
| 23 | quaff: healing | 0.16 [0.13-0.19] | 0.07 [0.05-0.08] | +0.09 | 2.4 | 509 | 96 | 11% | strong more |
| 24 | apply: polearm | 0.09 [0.03-0.16] | 0.00 [0.00-0.00] | +0.09 | inf | 281 | 11 | 25% | strong more |
| 25 | apply: lamp/candle | 0.10 [0.08-0.14] | 0.02 [0.01-0.03] | +0.08 | 5.1 | 333 | 69 | 21% | strong more |
| 26 | cast: cast menu, no cast seen | 0.11 [0.08-0.15] | 0.03 [0.02-0.05] | +0.08 | 3.2 | 353 | 66 | 10% | strong more |
| 27 | zap: teleportation | 0.08 [0.05-0.11] | 0.00 [0.00-0.00] | +0.07 | 40.3 | 243 | 45 | 20% | strong more |
| 28 | zap: detection | 0.08 [0.06-0.10] | 0.00 [0.00-0.01] | +0.07 | 24.8 | 244 | 57 | 11% | strong more |
| 29 | apply: blindfold/towel | 0.09 [0.05-0.13] | 0.01 [0.01-0.02] | +0.07 | 6.6 | 276 | 22 | 16% | strong more |
| 30 | zap: magic missile | 0.12 [0.09-0.16] | 0.05 [0.04-0.06] | +0.07 | 2.4 | 378 | 71 | 10% | strong more |
| 31 | zap: striking | 0.09 [0.06-0.11] | 0.03 [0.02-0.05] | +0.05 | 2.5 | 270 | 56 | 12% | strong more |
| 32 | read: scroll (effect not shown) | 0.05 [0.03-0.07] | 0.00 [0.00-0.00] | +0.05 | 19.1 | 164 | 46 | 17% | strong more |

Item families with at least 100 actions where the intervals overlap (NOT DIFFERENT): throw: dagger / knife; fire: dart; eat: eat; fire: dagger / knife; fire: arrow; apply: instrument; throw: unresolved missile; elbereth: elbereth; fire: shuriken; engrave: engrave; throw: dart; throw: other missile; pray: extended command; throw: thrown melee weapon; zap: sleep; equip: equipment: ready; cast: spell: level 1, not told apart; cast: spell: healing; throw: arrow; apply: digging tool; kick: kick; throw: returning (boomerang, aklys); apply: camera.

## 6. Lining up ranged attacks

Method: a hostile letter of an engaged species within 7 squares that is not drawn as a pet. "In line" = same row, column or diagonal as the hero with no other letter on the squares between (walls are not known, so some lines are blocked). A hostile adjacent is always in line. "Ranged option known" = the per-game letter map shows a quiver, throwables, an attack wand or an attack spell. Peaceful and sleeping monsters are not told apart from awake hostiles.

### 6a. Ranged attacks (throw, fire, directional zap or spell): was a hostile in line

| class | group | n | in line | in line when none adjacent | a hostile adjacent |
|---|---|---|---|---|---|
| ALL | strong | 12326 | 89% [86%-91%] | 80% [75%-84%] | 44% [41%-47%] |
| ALL | ordinary | 11860 | 93% [90%-95%] | 86% [80%-90%] | 51% [47%-55%] |
| ALL | ybc | 1673 | 96% [94%-97%] | 95% [94%-96%] | 15% [14%-17%] |
| fired: aklys or boomerang | strong | 82 | 85% [64%-98%] | 83% [54%-98%] | 12% [3%-30%] |
| fired: arrows | strong | 1163 | 92% [88%-97%] | 86% [78%-95%] | 42% [36%-52%] |
| fired: arrows | ordinary | 557 | 96% [94%-98%] | 93% [86%-96%] | 50% [40%-57%] |
| fired: crossbow bolts | strong | 75 | 97% [92%-98%] | 96% [92%-97%] | 33% [0%-40%] |
| fired: daggers and knives | strong | 1416 | 85% [76%-93%] | 80% [64%-90%] | 28% [21%-36%] |
| fired: daggers and knives | ordinary | 1727 | 86% [80%-93%] | 78% [64%-90%] | 38% [27%-47%] |
| fired: darts | strong | 729 | 87% [78%-96%] | 78% [62%-93%] | 41% [30%-50%] |
| fired: darts | ordinary | 1503 | 92% [85%-97%] | 83% [68%-93%] | 56% [36%-68%] |
| fired: rocks, gems, stones | ordinary | 62 | 94% [75%-100%] | 92% [33%-100%] | 24% [5%-74%] |
| fired: shuriken | strong | 161 | 92% [82%-95%] | 89% [78%-92%] | 24% [8%-37%] |
| other thrown | strong | 203 | 85% [79%-89%] | 78% [67%-84%] | 32% [26%-42%] |
| other thrown | ordinary | 186 | 92% [78%-96%] | 85% [61%-92%] | 46% [36%-50%] |
| spell: directional, not a ray (force bolt) | strong | 2048 | 92% [86%-94%] | 86% [77%-90%] | 42% [36%-46%] |
| spell: directional, not a ray (force bolt) | ordinary | 4992 | 95% [93%-96%] | 88% [85%-91%] | 55% [52%-59%] |
| spell: ray (finger of death) | strong | 69 | 77% [62%-93%] | 45% [17%-77%] | 58% [44%-73%] |
| spell: ray (magic missile) | strong | 2956 | 90% [88%-91%] | 78% [74%-82%] | 53% [50%-57%] |
| spell: ray (magic missile) | ordinary | 420 | 97% [95%-98%] | 93% [90%-96%] | 53% [45%-58%] |
| thrown: aklys or boomerang | strong | 101 | 80% [61%-100%] | 76% [42%-100%] | 18% [7%-41%] |
| thrown: arrows | strong | 132 | 98% [98%-100%] | 96% [95%-100%] | 60% [38%-87%] |
| thrown: arrows | ordinary | 152 | 99% [99%-100%] | 98% [97%-100%] | 66% [56%-90%] |
| thrown: daggers and knives | strong | 577 | 95% [92%-98%] | 93% [87%-96%] | 32% [22%-46%] |
| thrown: daggers and knives | ordinary | 1413 | 93% [92%-97%] | 86% [83%-95%] | 51% [32%-54%] |
| thrown: daggers and knives | ybc | 1571 | 96% [95%-97%] | 95% [94%-97%] | 12% [11%-14%] |
| thrown: darts | strong | 591 | 89% [80%-97%] | 80% [60%-95%] | 45% [35%-57%] |
| thrown: darts | ordinary | 297 | 98% [97%-100%] | 97% [95%-100%] | 43% [33%-59%] |
| wand: non-ray (striking) | strong | 217 | 76% [69%-84%] | 62% [50%-73%] | 39% [31%-47%] |
| wand: non-ray (striking) | ordinary | 74 | 93% [87%-98%] | 85% [70%-94%] | 55% [42%-69%] |
| wand: non-ray (teleportation) | strong | 208 | 84% [75%-91%] | 27% [14%-40%] | 78% [68%-86%] |
| wand: ray (cold) | strong | 120 | 78% [67%-87%] | 64% [51%-77%] | 38% [30%-46%] |
| wand: ray (death) | strong | 368 | 91% [88%-94%] | 55% [42%-67%] | 81% [76%-85%] |
| wand: ray (fire) | strong | 146 | 86% [80%-91%] | 71% [61%-81%] | 50% [40%-60%] |
| wand: ray (lightning) | strong | 132 | 83% [76%-89%] | 66% [54%-76%] | 52% [39%-62%] |
| wand: ray (magic missile) | strong | 332 | 83% [75%-91%] | 75% [64%-86%] | 32% [25%-38%] |
| wand: ray (magic missile) | ordinary | 109 | 94% [85%-100%] | 88% [74%-100%] | 45% [34%-56%] |
| wand: ray (sleep) | strong | 160 | 88% [78%-95%] | 76% [60%-90%] | 48% [36%-58%] |
| wand: ray (sleep) | ordinary | 75 | 91% [85%-98%] | 75% [52%-94%] | 63% [50%-73%] |

A ranged attack with no hostile in line is a wasted throw, a miss or a bounce: its share is 100% minus the "in line" column.

### 6b. Distance of the first ranged attack in an episode, and how many were adjacent

| group | first ranged attacks | adjacent | 2-3 squares | 4-5 squares | 6-7 squares | median distance (squares) | a hostile adjacent |
|---|---|---|---|---|---|---|---|
| strong | 7170 | 48% [45%-50%] | 38% [36%-40%] | 11% [10%-12%] | 3% [2%-4%] | 2 | 48% [45%-50%] |
| ordinary | 6679 | 53% [50%-56%] | 35% [32%-37%] | 10% [9%-11%] | 2% [2%-3%] | 1 | 53% [50%-56%] |
| ybc | 1187 | 17% [16%-19%] | 49% [46%-53%] | 19% [17%-22%] | 14% [12%-16%] | 3 | 17% [16%-19%] |

### 6c. What the hero does next, by whether a hostile is in line

Next = what the following key did: ranged attack, melee, an item or other prompt action, step to a square that puts a hostile in line, any other step, or no prompt and no step (wait, search, open a door, pick up, and the like). Rows with the ranged option known only.

| state | group | n | ranged | melee | other action | step to line up | other step | wait, search or other |
|---|---|---|---|---|---|---|---|---|
| hostile in view, none in line | strong | 42198 | 7% [5%-11%] | 37% [34%-39%] | 3% [3%-4%] | 24% [23%-25%] | 19% [17%-20%] | 10% [9%-11%] |
| hostile in view, none in line | ordinary | 14295 | 5% [3%-6%] | 36% [33%-39%] | 2% [2%-3%] | 24% [23%-25%] | 15% [14%-16%] | 18% [16%-20%] |
| hostile in view, none in line | ybc | 3084 | 3% [2%-4%] | 27% [24%-29%] | 1% [0%-1%] | 28% [26%-30%] | 21% [19%-24%] | 20% [16%-23%] |
| hostile in line, none adjacent | strong | 54265 | 16% [12%-20%] | 37% [33%-40%] | 3% [3%-4%] | 0% [0%-0%] | 36% [34%-38%] | 8% [7%-9%] |
| hostile in line, none adjacent | ordinary | 19605 | 28% [24%-32%] | 30% [27%-33%] | 2% [1%-2%] | 0% [0%-0%] | 30% [28%-31%] | 11% [10%-12%] |
| hostile in line, none adjacent | ybc | 4788 | 40% [36%-43%] | 14% [12%-15%] | 0% [0%-1%] | 0% [0%-0%] | 33% [30%-35%] | 13% [12%-15%] |
| hostile adjacent | strong | 239498 | 4% [3%-5%] | 75% [72%-77%] | 2% [2%-2%] | 0% [0%-0%] | 10% [9%-11%] | 9% [8%-11%] |
| hostile adjacent | ordinary | 111195 | 6% [5%-8%] | 75% [73%-77%] | 1% [1%-1%] | 0% [0%-0%] | 8% [7%-8%] | 10% [10%-10%] |
| hostile adjacent | ybc | 11232 | 3% [3%-4%] | 80% [78%-81%] | 2% [2%-3%] | 0% [0%-0%] | 9% [8%-11%] | 5% [4%-7%] |

### 6d. After waiting or stepping with nothing in line: a ranged attack within 3 turns, and was it in line

| next action | group | n | ranged attack within 3 turns | of those, in line |
|---|---|---|---|---|
| wait, search or other | strong | 4235 | 11% [9%-13%] | 66% [59%-72%] |
| wait, search or other | ordinary | 2541 | 15% [12%-19%] | 85% [77%-91%] |
| wait, search or other | ybc | 604 | 22% [18%-27%] | 93% [86%-98%] |
| step that lines one up | strong | 10155 | 8% [7%-10%] | 91% [88%-93%] |
| step that lines one up | ordinary | 3424 | 18% [14%-22%] | 98% [97%-99%] |
| step that lines one up | ybc | 864 | 15% [11%-18%] | 100% [100%-100%] |
| other step | strong | 7828 | 10% [8%-12%] | 61% [55%-68%] |
| other step | ordinary | 2182 | 13% [11%-16%] | 77% [66%-87%] |
| other step | ybc | 660 | 10% [7%-14%] | 84% [74%-98%] |

## 7. Resolution rates

Resolved = the item or effect is named (a wand zapped with no visible effect, a scroll with no effect shown, a spell whose cost fits several spells, an unseen thrown item and a cancelled prompt are counted as follows: cancelled prompts are resolved; the others are not). "Cancelled" is part of resolved.

| verb | group | actions | resolved | by message | by letter map | by quiver | by spell Pw cost | unresolved | cancelled or no such item |
|---|---|---|---|---|---|---|---|---|---|
| apply | strong | 11018 | 94% | 95% | 0% | 0% | 0% | 6% | 3% |
| apply | ordinary | 1113 | 88% | 91% | 0% | 0% | 0% | 12% | 7% |
| apply | ybc | 19 | 100% | 100% | 0% | 0% | 0% | 0% | 0% |
| zap | strong | 5261 | 80% | 97% | 0% | 0% | 0% | 20% | 6% |
| zap | ordinary | 858 | 83% | 97% | 1% | 0% | 0% | 17% | 8% |
| zap | ybc | 103 | 84% | 100% | 0% | 0% | 0% | 16% | 0% |
| read | strong | 776 | 73% | 90% | 4% | 0% | 0% | 27% | 8% |
| read | ordinary | 142 | 87% | 92% | 1% | 0% | 0% | 13% | 10% |
| read | ybc | 21 | 100% | 100% | 0% | 0% | 0% | 0% | 0% |
| quaff | strong | 766 | 96% | 91% | 5% | 0% | 0% | 4% | 7% |
| quaff | ordinary | 236 | 94% | 92% | 2% | 0% | 0% | 6% | 11% |
| quaff | ybc | 26 | 100% | 100% | 0% | 0% | 0% | 0% | 0% |
| throw | strong | 2405 | 77% | 73% | 4% | 0% | 0% | 23% | 0% |
| throw | ordinary | 3073 | 80% | 78% | 2% | 0% | 0% | 20% | 0% |
| throw | ybc | 2439 | 72% | 72% | 1% | 0% | 0% | 28% | 0% |
| fire | strong | 4184 | 99% | 97% | 0% | 2% | 0% | 1% | 0% |
| fire | ordinary | 4374 | 99% | 97% | 0% | 2% | 0% | 1% | 0% |
| cast | strong | 10323 | 96% | 79% | 0% | 0% | 17% | 4% | 0% |
| cast | ordinary | 6957 | 99% | 92% | 0% | 0% | 6% | 1% | 0% |
| wield | strong | 3925 | 98% | 98% | 0% | 0% | 0% | 2% | 59% |
| wield | ordinary | 2818 | 99% | 99% | 0% | 0% | 0% | 1% | 77% |
| wield | ybc | 34 | 100% | 100% | 0% | 0% | 0% | 0% | 0% |
| xswap | strong | 1095 | 9% | 9% | 0% | 0% | 0% | 91% | 0% |
| xswap | ordinary | 303 | 8% | 8% | 0% | 0% | 0% | 92% | 0% |

All nine verbs together: strong 90% resolved of 39753, ordinary 93% of 19874, ybc 74% of 2642.

## Audit

The scan is tools/combat_scan.py, extended to record every menu or list drawn with "x - name" lines (inventory, the "?" list at an item prompt, the spell menu) and the Pw on the status line; it was rerun over the same 1,363 tty pieces (848 strong, 515 ordinary, scan output ~/nao/events/combat/scan3 on quadro) and the 32 ybc terminal recordings. Episodes, decisions and action detection are tools/combat_lib.py unchanged, and the verb totals reproduce the earlier table (apply 22.6, 24.6 and 2.6 per 100 episodes). tools/combat_actions_scan.py extract adds, to each in-combat action, the item and its context; tools/combat_actions_tab.py tabulates; tools/combat_actions_report.py writes this file. An action is in combat when its turn falls inside an episode's window (from one turn before the episode starts to its end), the earlier table's rule; the window runs up to 15 turns past the last attack, so some in-window actions are not during blows.

How items are read. There are no keys, and the tty prompt does not echo the chosen letter, so the item comes from what the game printed next: "Do what with your bag of holding?" for a bag, "Status of the X" for a stethoscope, "You can see again" or "You feel less confused now" for a unicorn horn, "In what direction do you want to dig?" for a pick-axe, a ray name for a wand or spell, "You feel better" for a healing potion, the missile noun in "The dagger hits the X", the "x - name (weapon in hand)" line for a wield, the Pw spent (5 per spell level) matched to the spell menu for a spell. Where no message names the item, the letters the prompt offered ("[hks-uzU-WZ or ?*]") are looked up in the per-game letter map built from inventory menus, "?" lists and pickup or wield messages, and the action is resolved when exactly one offered item is possible; for a fire command with no message the item marked in the quiver is used. The rest are "unresolved" rows, never dropped. Resolution rates are in section 7. Weakest cells: thrown items that kill without a missile message (unresolved missile), wands zapped with a ray-free effect not shown (directional), scrolls whose effect is not printed, and spells at a level shared by several spells ("level N, not told apart"); a spell's Pw cost can also be hidden by regeneration or by a Pw display that had not redrawn.

Known confusions. "Unicorn horn" also takes the unicorn horn's no-effect message, which a few other tools print; "whistle" and "instrument" are told apart only when the message does; "stethoscope" includes the free action used every turn by some accounts; "xswap" counts the screen text "(alternate weapon; not wielded)", which an inventory view also prints, so most of that verb is inventory looks rather than swaps (103 of the strong x actions are true swaps), and one near-ascender account makes most of it; "wield | cancelled" is mostly "You are already bare handed" pressed repeatedly by two accounts. "Create monster" zaps and "light" zaps are often identification by use. Digging down is told from sideways by the pit or hole message. The extended-command row is the "# name" echo; #turn, #monster and #sit are rare enough that they appear only as separate labels in the json ("ext | #name").

What is not known. The target of a throw, zap or cast is not read; "in line" asks whether any engaged hostile was in line at the screen before the key, not whether the shot went along that line. Line-of-fire ignores walls and boulders (only other letters block), so lines through rock are counted as in line. The "ranged option known" flag depends on the letter map and misses items picked up before the recording began; rows without it are listed separately and are few. Peaceful and sleeping monsters in an engaged species' letter are not excluded. The hero's next action is read from the next screen sample: "wait, search or other" includes opening doors, picking up, kicking and any command that leaves no prompt or step. Outcome columns (killed, left, died, HP change) are over the next 5 turns and describe selection: items come out when a fight is going badly or a special monster is in view.

Cohorts. Strong = ascenders plus near-ascenders, 1,000+ turn games, capped accounts excluded, partial recordings (observed turns are listed; every count is a lower bound for a whole game). Ordinary = tools/ordinary_*.py. Intervals resample accounts (1,000 draws, fixed seed) with numpy; a game's pieces stay with its account. Roles are mixed; the role split is in data/combat-analysis.json, and Wizard-dependent rows (cast) and Archeologist or Dwarf-dependent rows (digging) are role effects as much as skill effects. The ybc column is the 32-game Valkyrie panel read from the screen by the same code, not from the game's key logs, so it is not exact: the earlier validation measured 88-100% recall on item prompts (data/combat-ybc-p32.json). ybc threw daggers with t (counted under throw) and had no spells.
