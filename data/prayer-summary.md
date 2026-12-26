# Prayer and Luck: what ascenders do

Sources: 1,892 ttyrec pieces (637 ascender, 555 near-ascender, 700 ordinary: 5,000+ turn games that ended above Dlvl 20 without Gehennom), the 954 dumplogs for end states, and `pray.c` and `rnd.c` in the 5.0 source. Scans: `tools/prayer_scan.py` (on quadro `~/nao/events/prayer/`), analysis `tools/prayer_analyze.py`, `prayer_extra.py`, `prayer_timeout.py`. Numbers: `data/prayer-analysis.json`, `prayer-extra.json`, `prayer-timeout.json`, `prayer-dumplog.json`, spot check `prayer-spotcheck.txt`.

One prayer is counted once: the "You begin praying" line is redrawn on later frames, so prayers within 40 turns of each other with the same god are merged. Everything is a lower bound (partial recordings). Only 22 ascender accounts have a recorded prayer, and one of them holds 48% of the ascender prayers (the top three hold 66%), so use the per-account shares, not the pooled counts.

## First prayer: when and why

Games recorded from the start (first frame before turn 300). Exact first prayer in the piece, from the "You begin praying" line, with the state at that moment.

| | Ascenders | Near-ascenders | Ordinary |
|---|---|---|---|
| From-start games | 36 | 210 | 608 |
| ...with a prayer recorded | 23 | 121 | 319 |
| Median first prayer, turn (middle half) | 2,271 (1,493 to 5,847) | 2,095 (1,056 to 3,385) | 2,235 (1,137 to 3,782) |
| Had prayed by turn 2,000 (of games observed that long) | 8 of 27 (30%) | 55 of 168 (33%) | 137 of 463 (30%) |
| Had prayed by turn 5,000 | 12 of 23 (52%) | 70 of 112 (63%) | 180 of 297 (61%) |
| Median Dlvl and XL at the first prayer | 4 and 5 | 4 and 5 | 3 and 4 |

Why (state before the prayer, classified by the C rules: HP at or below 1/5 of max at XL 1 to 5, 1/6 at XL 6 to 13 (max capped at 15 per level), or 5 or less; Weak or Fainting hunger is major trouble; Hungry is minor):

| First prayer | Ascenders (n=23) | Near (n=121) | Ordinary (n=319) |
|---|---|---|---|
| Low HP | 6 (26%) | 41 (34%) | 133 (42%) |
| Weak or Fainting hunger | 5 (22%) | 24 (20%) | 90 (28%) |
| Other major trouble | 1 | 6 | 10 |
| Minor trouble (Hungry, cursed item, etc.) | 5 (22%) | 11 (9%) | 17 (5%) |
| No trouble visible | 6 (26%) | 39 (32%) | 69 (22%) |
| Of those: potions of water on the altar | 9 of 23 prayers (39%) | 28 of 121 (23%) | 28 of 319 (9%) |

So the first prayer comes at about the same time for everyone, about turn 2,200, and about half the time it is an emergency or a hunger prayer. Hunger prayers as a food substitute are as common among ascenders' first prayers (22%) as among the others (20% and 28%). What differs is the share of first prayers that are altar water prayers (the ascender sample is 23 games: direction only). Median HP at the first prayer is full in all groups: more than half of first prayers are not low-HP.

## All prayers

| | Ascenders | Near | Ordinary |
|---|---|---|---|
| Prayers recorded (accounts) | 198 (22) | 489 (99) | 903 (153) |
| Per 1,000 observed turns, accounts with 1,000+ turns | 0.14 (0.07 to 0.22) | 0.22 (0.17 to 0.28) | 0.27 (0.23 to 0.32) |
| Ratio to ordinary | 0.50 (0.27 to 0.81) | 0.82 (0.58 to 1.08) | 1 |
| Share of accounts that ever pray | 34% | 56% | 70% |
| Median gap between prayers (turns) | 2,149 (n=143) | 1,026 (n=316) | 1,029 (n=540) |
| Pray at 99%+ of max HP | 73% | 52% | 48% |
| Pray at 1/3 of max HP or less | 9% | 25% | 35% |
| Hunger state Weak or Fainting at the prayer | 3% | 27% | 31% |
| Reason: low HP | 15 (8%) | 118 (24%) | 294 (33%) |
| Reason: Weak or Fainting hunger | 12 (6%) | 163 (33%) | 374 (41%) |
| Reason: minor trouble | 46 (23%) | 45 (9%) | 42 (5%) |
| Reason: no trouble visible | 122 (62%) | 149 (30%) | 171 (19%) |
| Prayers with potions of water on the altar | 111 (56%) | 83 (17%) | 60 (7%) |
| Accounts that ever prayed with Weak hunger | 23% | 28% | 49% |
| Accounts that ever prayed at low HP | 32% | 58% | 61% |
| Accounts that prayed on an altar with water | 16 of 22 (7 with 3+) | 38 of 99 | 31 of 153 |
| Bad outcome (no shimmering light and an angry message) | 0 | 9 (1.8%) | 33 (3.7%) |

Reading: ascenders pray half as often, wait twice as long between prayers, almost never pray for hunger or HP, and more than half of their prayers are on an altar with potions of water (holy water making): 16 of the 22 ascender accounts did it at least once, and 7 did it three or more times. One account makes 59% of the ascender altar-water prayers. Near-ascenders and ordinary players pray the traditional way: low HP and Weak hunger, a third each.

By stage (rate per 1,000 observed turns, accounts with 1,000+ turns in the window):

| Window | Ascenders | Near | Ordinary |
|---|---|---|---|
| Turns 0 to 5,000 | 0.19 (16 accounts) | 0.21 (100) | 0.23 (193) |
| 5,000 to 10,000 | 0.18 (11) | 0.20 (56) | 0.35 (117) |
| 10,000 to 15,000 | 0.32 (10) | 0.33 (33) | 0.30 (30) |
| 15,000 to 30,000 | 0.14 (12) | 0.29 (47) | 0.40 (21) |
| 30,000 and later | 0.10 (60) | 0.15 (80) | too few |
| Dlvl 26 and deeper | 1 prayer in 477,000 turns | 10 prayers in 201,000 turns | none |

In Gehennom prayer never works (verified): the god says it cannot help, and the hero is angered unless the alignment record roll saves them. One near-ascender at Dlvl 30 was killed by the god.

Bad outcomes: all nine near-ascender and most ordinary ones are "displeased" (the mild branch of the angry-god roll) or "relearn thy lessons" (lost level), usually a second prayer soon after the first or one too soon after a long gap. None among ascenders.

## Luck and the crown (dumplogs)

End-of-game Luck: extremely lucky 80% of ascenders (307 of 383), very lucky 13%, lucky 6%; near-ascenders 51%, 21%, 18%, with 8% neutral and 2% unlucky. Crowned (Hand of Elbereth, Envoy of Balance or Glory of Arioch): 180 of 383 ascenders (47%: lawful 49%, neutral 44%, chaotic 48%) against 123 of 571 near-ascenders (22%: 19%, 18%, 28%). Crowning needs no trouble, an alignment record of 20 or more, Luck 10 or more, and a prayer with the timeout at zero; each such prayer then has a 1 in 8 chance at Luck 10 (2 in 9 at 13 with a luckstone). That is the use of the water prayers: a safe prayer every 1,000 turns or more, with the water blessed on the way. The drawbridge tune hint came from a prayer in 6 ascender games.

## C facts used (checked in pray.c and rnd.c)

- Timeout starts at 300 and drops 1 per turn. A prayer is safe with Luck 0 or better, an alignment record of 0 or better and no anger when the timeout is 0 (no trouble), 100 or less (minor trouble) or 200 or less (major trouble). So from turn 100 a hero in major trouble can pray, and from turn 300 a hero with none.
- A good prayer resets the timeout to rnz(350): median 350, 90% under 890, 95% under 1,230, 99% under 1,900. Simulated chance a prayer is safe after a gap (major trouble / no trouble): 300 turns 66% and 44%; 500 turns 87% and 66%; 700 turns 90% and 87%; 1,000 turns 94.5% and 91.5%; 1,500 turns 98%; 2,000 turns 99.6%. The thousand-turn rule is a 5 to 9% risk, not a guarantee.
- Praying too soon is not mild: the timeout goes up, Luck drops by 3, the god's anger goes up by one, and then the angry-god roll runs. "You feel that the god is displeased" is its mildest result.
- Low HP means 5 or less, or at most 1/5 of max (XL 1 to 5), 1/6 (6 to 13), 1/7 (14 to 21), 1/8 (22 to 29), 1/9 (30), with max HP capped at 15 per level.
- Weak hunger is major trouble; Hungry is minor. Major trouble includes low HP, Weak, being sick, stoned, slimed or strangled. A safe prayer fixes the worst major trouble and, depending on Luck and alignment, more.
- A prayer with no trouble and an alignment record of 14 or more gives a favour: nothing, a blessed or repaired weapon, a golden glow (full HP, +5 max HP), uncursing, intrinsics (telepathy, speed, stealth, protection), a spellbook or the crown, chosen by Luck. The crown needs Luck 10 or more and a record of 20 or more; a pat on the head with Luck 4 or more can give the castle tune hint twice.
- Luck times out toward 0 every 600 turns (every 300 with the Amulet or an angry god), unless a luckstone holds it.
- An altar prayer on a coaligned altar blesses water on the altar ("glows light blue"); on an altar of another alignment, it curses it and the prayer is worse.

## Detector precision

Replayed 30 random detections with pyte (`prayer-spotcheck.txt`): 24 found at the recorded turn, 6 not matched (turn mismatch in the replay). Of the 24, HP and max HP matched on 22 (the 2 others had the status row hidden by a menu), the hunger token matched on 20 (4 were Hungry cases where the status row showed no token), and every one of the shimmering-light cases that the scan reported was a real prayer that began with "You begin praying". The shimmering light means the prayer was safe: it appears only when the god can be pleased, so safe prayers are exact except when the hero is blind (no message) or the line is hidden by a message filter (many players hide the follow-up lines, so the fix messages are used only as corroboration and the reason comes from the HP and hunger shown on the status line). Prayers whose outcome could not be read (no shimmering light and no message): 5 ascender, 21 near, 24 ordinary.

## What the chapter should say

- Prayer is mostly an emergency tool for everyone else; ascenders use it as a production line. More than half of their recorded prayers are on an altar with potions of water, a quarter are for a minor trouble, and under a tenth are for low HP. They also pray half as often and wait twice as long.
- They never get the prayer wrong: no bad outcome in 198 prayers; the others have 2 to 4 per hundred, mostly a second prayer too close to the first.
- Against common wisdom: the thousand-turn rule is 91 to 95% safe, not safe. The failure costs Luck 3 and an anger point, and it is what ends a run when the next prayer is the only way out.
- First prayer is at about turn 2,200 for everyone; whether it is for hunger or HP is no different for ascenders.
- Luck is the ascender signature: 80% end extremely lucky (against 51%) and 47% are crowned (against 22%), and the crown comes from the repeated safe altar prayers.
- Never pray in Gehennom.
