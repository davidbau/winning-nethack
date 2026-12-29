# Uncursing armor: scrolls, holy water, prayer, altar, stripping

Source: message tables of strong players (ascended and near-ascended games) and of ordinary games, scanned by `tools/uncurse_scan.py` (same cohort filters, de-duplication and readers as `tools/holywater_scan.py` and `tools/ybccheck_items_scan.py`). Numbers: `data/uncurse-summary.json`.

## Cohort and method

* ascended: **231 games from 93 accounts**
* near-ascended: **232 games from 144 accounts**
* strong: **463 games from 200 accounts**
* ordinary: **298 games from 178 accounts**
* Games of 1,000+ turns, accounts over the caps left out ({'capped account': 318, 'legacy or failed status piece': 126, 'under 1000 turns': 1, 'ord capped account': 390}; 79 accounts capped). Strong = rawNs pieces (status-parsed, not legacy layouts); ordinary = rawOrd and rawOrdC pieces (games of 5,000+ turns that ended above Dlvl 20 without Gehennom, not ascended, not near-ascended).
* Recordings are partial (median share of turns observed: strong 7%, ordinary 41%): **every count is a lower bound** and the inventory (which item was cursed, what was worn) is mostly not visible. The scans see only top-line messages, not the inventory menu. A strong-vs-ordinary difference in the share of games with an event is partly a difference in recording length.
* Intervals are 90% Wilson intervals on games; the account-resampled interval is given for the headline shares. "NOT DIFFERENT" = the strong and ordinary intervals overlap.

## What decides what (C rules)

* Scroll of remove curse (read.c seffect_remove_curse): **uncursed or confused scroll uncurses only worn or wielded things (worn armor, rings, amulet, wielded weapon, a quivered stack of missiles, an in-use leash) and loadstones; a blessed scroll uncurses everything in the pack** (a cursed scroll does nothing: "The scroll disintegrates."). Confused: each of the same items is run through blessorcurse(obj, 2): an uncursed item becomes blessed or cursed with probability 1/2, and a cursed item is not uncursed. So **a player wearing the cursed armor does not need to strip for a plain scroll; stripping first makes the scroll skip the pieces taken off.** Take-off is impossible for the cursed piece itself.
* The message is the same for every BUC: "You feel like someone is helping you." (confused: "You feel like you need some help."). Blessed vs uncursed scroll is not visible in the messages; only a holy water dip on a scroll that is named remove curse, or a Priest, shows it.
* Holy water dip (potion.c H2Opotion_dip): "Your X glows amber." uncurses (cursed target); "Your X glows with a light blue aura." blesses a non-blessed target. The dip works on the item in the pack, worn or not; a cursed worn piece does not need to come off.
* Prayer (pray.c): cursed items are a minor trouble (TROUBLE_CURSED_ITEMS). It is fixed only when the prayer is otherwise safe and the god is pleased enough to fix minor trouble (Luck above 0 or alignment good: pat_on_head cases); worst_cursed_item picks ONE item: welded weapon first, then gloves, shield, cloak, suit, helmet, boots, shirt, amulet, rings. Message: "Your X softly glows amber." One item per prayer; the rest stay cursed. No scroll or potion is spent, but the prayer timeout restarts (about 50 to 1000).
* Altar: dropping a cursed item shows "There is a black flash as X hits the altar." (it only identifies; nothing is uncursed).
* Enchant armor (read.c seffect_enchant_armor): an uncursed or blessed scroll read with the piece worn uncurses it (a cursed scroll curses it); "Your X glows silver for a moment." Side effect, counted as a cure below.
* Cancellation (zap.c cancel_item, unbless and uncurse) removes the curse but also the enchantment and hits the whole pile; not measurable here beyond "You are covered in sparkling lights" (self-zap).
* Pet test: a pet steps onto a cursed object reluctantly: "Fido steps reluctantly onto a +0 plate mail." (the message is shown for any remembered object at the square).

## 1. Games with each method (share of games with at least one, lower bounds)

| method | strong | ordinary | strong vs ordinary | |
|---|---|---|---|---|
| remove curse scroll read (any) | 154 of 463 (33%, 90% interval 30 to 37) | 22 of 298 (7%, 90% interval 5 to 10) | differs |  |
|   read confused | 14 of 463 (3%, 90% interval 2 to 5) | 0 of 298 (0%, 90% interval 0 to 1) | differs |  |
|   scroll disintegrated (cursed) | 2 of 463 (0%, 90% interval 0 to 1) | 1 of 298 (0%, 90% interval 0 to 1) | NOT DIFFERENT |  |
|   scroll blessed first (named remove curse, dip) | 49 of 463 (11%, 90% interval 8 to 13) | 0 of 298 (0%, 90% interval 0 to 1) | differs |  |
|   any scroll blessed by dip | 153 of 463 (33%, 90% interval 30 to 37) | 10 of 298 (3%, 90% interval 2 to 6) | differs |  |
| holy water dip, amber glow on ARMOR (uncursed) | 15 of 463 (3%, 90% interval 2 to 5) | 6 of 298 (2%, 90% interval 1 to 4) | NOT DIFFERENT |  |
| holy water dip, light blue aura on armor (blessed) | 31 of 463 (7%, 90% interval 5 to 9) | 0 of 298 (0%, 90% interval 0 to 1) | differs |  |
| holy water dip, amber glow on non-armor | 83 of 463 (18%, 90% interval 15 to 21) | 2 of 298 (1%, 90% interval 0 to 2) | differs |  |
| holy water dip, light blue aura on non-armor | 213 of 463 (46%, 90% interval 42 to 50) | 27 of 298 (9%, 90% interval 7 to 12) | differs |  |
| prayer fix on armor ("softly glows amber") | 7 of 463 (2%, 90% interval 1 to 3) | 3 of 298 (1%, 90% interval 0 to 2) | NOT DIFFERENT |  |
| prayer fix on non-armor | 23 of 463 (5%, 90% interval 4 to 7) | 4 of 298 (1%, 90% interval 1 to 3) | differs |  |
| "You can't. It is cursed." (stuck) | 50 of 463 (11%, 90% interval 9 to 13) | 19 of 298 (6%, 90% interval 4 to 9) | NOT DIFFERENT |  |
| black flash of an armor piece on an altar | 109 of 463 (24%, 90% interval 20 to 27) | 52 of 298 (17%, 90% interval 14 to 21) | NOT DIFFERENT |  |
| pet "steps reluctantly onto" an object | 118 of 463 (25%, 90% interval 22 to 29) | 116 of 298 (39%, 90% interval 34 to 44) | differs |  |
| enchant armor read on armor (uncurses worn piece as a side effect) | 106 of 463 (23%, 90% interval 20 to 26) | 34 of 298 (11%, 90% interval 9 to 15) | differs |  |
| self-cancellation | 0 of 463 (0%, 90% interval 0 to 1) | 0 of 298 (0%, 90% interval 0 to 1) | NOT DIFFERENT |  |

Account-resampled 90% intervals for the share of games with: reads strong 28% to 38% vs ordinary 5% to 10%; dip_armor_amber strong 1% to 5% vs ordinary 1% to 4%; pray_fix_armor strong 1% to 2% vs ordinary 0% to 2%; stuck strong 8% to 14% vs ordinary 4% to 9%; reads_conf strong 1% to 5% vs ordinary 0% to 0%; stripall strong 1% to 5% vs ordinary 0% to 1%.

## 2. Per game counts, among games with at least one (median, quartiles, max)

| count | strong games | strong per game | ordinary games | ordinary per game |
|---|---|---|---|---|
| remove curse reads | 154 | 2.0 (1.0 to 3.0, max 30) | 22 | 1.0 (1.0 to 1.0, max 1) |
|   unconfused | 151 | 2 (1.0 to 3.0, max 28) | 22 | 1.0 (1.0 to 1.0, max 1) |
|   confused | 14 | 1.0 (1.0 to 1.75, max 2) | 0 | - |
|   cursed scroll | 2 | 1.0 (1.0 to 1.0, max 1) | 1 | 1 (1 to 1, max 1) |
| dips of armor into holy water: amber (uncurse) | 15 | 1 (1.0 to 1.0, max 3) | 6 | 1.0 (1.0 to 1.0, max 1) |
| dips of armor: light blue (bless) | 31 | 1 (1.0 to 2.0, max 8) | 0 | - |
| dips of non-armor: amber | 83 | 2 (1.0 to 2.0, max 12) | 2 | 3.0 (2.0 to 4.0, max 5) |
| dips of non-armor: light blue | 213 | 5 (2.0 to 11.0, max 93) | 27 | 2 (1.0 to 2.5, max 6) |
| prayer fixes of cursed armor | 7 | 1 (1.0 to 2.0, max 3) | 3 | 1 (1.0 to 1.0, max 1) |
| prayer fixes of non-armor | 23 | 1 (1.0 to 1.5, max 6) | 4 | 1.0 (1.0 to 1.0, max 1) |
| "You can't. It is cursed." events | 50 | 1.0 (1.0 to 1.0, max 8) | 19 | 1 (1.0 to 2.0, max 3) |
| prayers (all, begin praying) | 169 | 2 (1.0 to 3.0, max 38) | 138 | 2.0 (1.0 to 3.0, max 8) |
| prayers with a fix glow | 26 | 1.0 (1.0 to 1.0, max 5) | 7 | 1 (1.0 to 1.0, max 1) |

## 3. The remove curse reads themselves

Reads counted: unconfused "someone is helping you" lines (cursed scrolls: also "disintegrates"). A read is "scroll" when "As you read the scroll, it disappears." comes just before; the other reads could be the spell, but the message is not always captured.

| | strong | ordinary |
|---|---|---|
| reads | 449 | 22 |
| unconfused, scroll not cursed | 429 | 21 |
| confused | 18 | 0 |
| cursed scroll | 2 | 1 |
| blessed first (a scroll named remove curse dipped into holy water earlier in the game) (of unconfused reads) | 171 of 429 (40%) | 0 of 21 (0%) |
| worn armor, AC at the read below 10 (of unconfused reads) | 428 of 429 (100%) | 20 of 21 (95%) |
| AC at the read 10 or more (naked, or armor off) (of unconfused reads) | 1 of 429 (0%) | 1 of 21 (5%) |
| take-off message within the 20 turns before (of unconfused reads) | 40 of 429 (9%) | 3 of 21 (14%) |
| 3+ take-off messages in the 20 turns before (stripped) (of unconfused reads) | 10 of 429 (2%) | 1 of 21 (5%) |
| AC rose by 2+ within 40 turns before the read (of unconfused reads) | 19 of 429 (4%) | 3 of 21 (14%) |
| ...and fell again after (of unconfused reads) | 19 of 429 (4%) | 2 of 21 (10%) |
| "You can't. It is cursed." within 1,500 turns before (of unconfused reads) | 22 of 429 (5%) | 3 of 21 (14%) |

Games: remove curse read while armor is evidently worn (AC below 10 at the read): strong 153 of 154 (99%, 90% interval 97 to 100), ordinary 21 of 22 (95%, 90% interval 82 to 99) (of games with a read).
Games with at least one read after a take-off within 20 turns: strong 36 of 154 (23%, 90% interval 18 to 29), ordinary 4 of 22 (18%, 90% interval 8 to 35); stripped to the skin (3+ take-offs, or 2 with AC 10+): strong 13 of 154 (8%, 90% interval 5 to 13), ordinary 1 of 22 (5%, 90% interval 1 to 18) (of games with a read).

## 4. Cursed armor discovered, and how it was cured

Discovery = any of: "You can't. It is cursed." (a worn armor piece, ring or amulet; the text does not say which, "They are cursed" means boots, gloves, lenses or a stack); an inventory line "cursed ... (being worn)" for an armor piece; "Your <armor> glows amber" (dip or prayer). Cure = the first successful uncurse after the first discovery: an unconfused remove curse read, a dip glow, a prayer fix.

* ascended: any discovery in 42 of 231 (18%, 90% interval 14 to 23); with armor evidence (armor glow, cursed (being worn) line, or "They are cursed"): 21 of 231 (9%, 90% interval 6 to 13)
* near-ascended: any discovery in 25 of 232 (11%, 90% interval 8 to 15); with armor evidence (armor glow, cursed (being worn) line, or "They are cursed"): 12 of 232 (5%, 90% interval 3 to 8)
* strong: any discovery in 67 of 463 (14%, 90% interval 12 to 17); with armor evidence (armor glow, cursed (being worn) line, or "They are cursed"): 33 of 463 (7%, 90% interval 5 to 9)
* ordinary: any discovery in 23 of 298 (8%, 90% interval 6 to 11); with armor evidence (armor glow, cursed (being worn) line, or "They are cursed"): 12 of 298 (4%, 90% interval 3 to 6)

First cure after the first discovery (games with a discovery):

| cure | strong | ordinary |
|---|---|---|
| remove curse scroll read | 18 | 4 |
| no cure seen | 18 | 11 |
| holy water dip on armor | 14 | 4 |
| prayer fix on armor | 6 | 2 |
| remove curse scroll read (blessed first) | 4 | 0 |
| holy water dip on non-armor | 4 | 0 |
| enchant armor read (side effect: uncurses) | 2 | 2 |
| prayer fix on non-armor | 1 | 0 |

Ascender dumplogs (end of game inventory, all BUC known): ascended: 231 dumplogs, cursed item worn in 38, cursed armor worn in 33 (24 not counting a helm of opposite alignment, which prayer will not fix and which is cursed when found; slots {'shirt': 7, 'cloak': 5, 'shield': 2, 'gloves': 3, 'body': 4, 'boots': 5, 'helm': 2}), cursed armor carried in 3; near-ascended: 143 dumplogs, cursed item worn in 15, cursed armor worn in 11 (11 not counting a helm of opposite alignment, which prayer will not fix and which is cursed when found; slots {'boots': 2, 'cloak': 1, 'body': 2, 'shield': 4, 'helm': 1, 'gloves': 1, 'shirt': 2}), cursed armor carried in 5; strong: 374 dumplogs, cursed item worn in 53, cursed armor worn in 44 (35 not counting a helm of opposite alignment, which prayer will not fix and which is cursed when found; slots {'shirt': 9, 'cloak': 6, 'shield': 6, 'boots': 7, 'body': 6, 'gloves': 4, 'helm': 3}), cursed armor carried in 8.

## 5. Not answerable from the messages

* Whether a cursed armor piece was worn by choice (the cursed state is invisible until it is noticed), and the share of games in which some armor piece ever was cursed: the recordings show only the cases the player found out about.
* Scroll BUC when read (blessed vs uncursed): decided by C only by the scroll's own BUC; the messages show it only after a holy dip on a scroll that is already named remove curse. The "blessed first" figures are lower bounds.
* Whether the player stripped to keep non-worn armor out of the way: under C rules an uncursed scroll skips what is not worn, so a stripped player has chosen to NOT uncurse those pieces (useful only with a confused read, where stripping avoids the random cursing of worn pieces), whereas a blessed scroll ignores it.
* The pet test and the altar are information, not cures: they show the item is cursed. What was done next appears only if a cure follows in the record.

## Verbatim examples

* rc:
  * Chickenmagic-1791666111 turn 36084: You feel like someone is helping you.
  * DrabEmordnilap-1792088589 turn 34380: You feel like someone is helping you.
  * Burrrrp-1789135928 turn 77750: You feel like someone is helping you.
  * CyberFan-1781664560 turn 5935: You feel like someone is helping you.
  * CyberFan-1781884649 turn 15783: You feel like someone is helping you.
  * DeathOnAStick-1788480937 turn 74368: You feel like someone is helping you.
* conf:
  * Burrrrp-1790612466 turn 41677: You feel like you need some help.
  * Prowler-1779748768 turn 15312: You feel like you need some help.
  * Arakanox-1797819077 turn 45444: You feel like you need some help.
* disint:
  * dutu-1785119811 turn 140: The scroll disintegrates.
  * pakka-1786476650 turn 3902: The scroll disintegrates.
  * woody2-1786243396 turn 3656: The scroll disintegrates.
* stuck:
  * Arakanox-1794332898 turn 2580: It is cursed.
  * BaeHund-1781228197 turn 5576: It is cursed.
  * Arakanox-1794874283 turn 6292: It is cursed.
  * Arakanox-1795615133 turn 2819: It is cursed.
  * DrabEmordnilap-1790085435 turn 659: It is cursed.
  * CyberFan-1781664560 turn 5917: It is cursed.
* dip_armor:
  * Dragonsploder-1792816315 turn 4808: Your dwarvish mithril-coat glows amber.
  * Eol01-1794597557 turn 42139: Your pair of leather gloves glows amber.
  * Kinoko-1794027806 turn 38232: Your gray dragon scale mail glows amber.
  * KnightLite-1783995100 turn 54186: Your Hawaiian shirt glows amber.
  * SlipperyJim-1780167992 turn 17181: Your dwarvish mithril-coat glows amber.
  * Rohain-1790636777 turn 26318: Your polished silver shield glows amber.
* dip_blue_scroll:
  * DrabEmordnilap-1783623795 turn 43817: Your 5 scrolls of remove curse glow with a light blue aura.
  * Arakanox-1795874333 turn 42890: Your 2 scrolls of remove curse glow with a light blue aura.
  * Coineanach-1795985666 turn 44093: Your scroll of remove curse glows with a light blue aura.
  * Jamcb-1792767447 turn 64154: Your 3 scrolls of remove curse glow with a light blue aura.
  * Jinnora-1784239012 turn 65341: Your 11 scrolls of remove curse glow with a light blue aura.
  * Katti-1796582249 turn 6652: Your scroll of remove curse glows with a light blue aura.
* pray_fix:
  * Prowler-1780006637 turn 5187: Your cloak called magic resistance softly glows amber.
  * Rohain-1790636777 turn 10583: Your helmet softly glows amber.
  * Spelric-1782400127 turn 71526: Your elven shield softly glows amber.
  * jdjenk-1797990336 turn 8768: Your wooden shield softly glows amber.
  * samic-1790730631 turn 10054: Your pair of gauntlets of dexterity softly glows amber.
* black_flash:
  * BaeHund-1782153043 turn 2479: There is a black flash as a tattered cape hits the altar.
  * BaeHund-1780276322 turn 6811: There is a black flash as a leather hat hits the altar.
  * BaeHund-1780530579 turn 1048: There is a black flash as a pair of buckled boots hits the altar.
  * BaeHund-1781228197 turn 6307: There is a black flash as a dwarvish iron helm hits the altar.
  * Dragonsploder-1792816315 turn 2695: There is a black flash as an orcish helm hits the altar.
  * DrabEmordnilap-1797614503 turn 9544: There is a black flash as an apron hits the altar.
* cursed_worn:
  * Arakanox-1795615133 turn 5010: B - a cursed -1 cloak of displacement (being worn).
  * Corncycle-1779828313 turn 12058: I - a cursed +0 dwarvish iron helm (being worn).
  * PawnOfGerald-1797854293 turn 19841: T - a cursed greased rusty +0 orcish helm (being worn).
  * Prowler-1784030302 turn 17975: z - a cursed +0 gray dragon scale mail (being worn).
  * appleslushie-1792755373 turn 33653: b - a cursed greased +0 helm of brilliance (being worn).
* pet:
  * Airwolf-1782708291 turn 824015: Your owlbear steps reluctantly onto a giant beetle corpse.
  * BaeHund-1782153043 turn 941: Hachi steps reluctantly onto a dwarvish roundshield.
  * Arakanox-1794332898 turn 1335: Sirius steps reluctantly onto a sling.
* strip_then_read:
  * KnightLite-1783995100 turn 15831 (ascended): You finish taking off your shoes. | You were wearing a blessed fireproof +4 cloak of protection. then You feel like someone is helping you.
  * MrSnide-1783779138 turn 35715 (ascended): You were wearing a blessed +5 Hawaiian shirt named fixed. | You were wearing a blessed +2 robe named fixed. then You feel like someone is helping you.
  * Prowler-1784623595 turn 6595 (ascended): You were wearing a blessed +4 dwarvish cloak. | You were wearing an uncursed +0 large round shield. then You feel like someone is helping you.
  * Prowler-1783672302 turn 5449 (ascended): You were wearing an uncursed +0 dwarvish cloak. | You were wearing an uncursed +0 piece of cloth. | You were wearing an uncursed +0 cloak of invisibility. then You feel like someone is helping you.

