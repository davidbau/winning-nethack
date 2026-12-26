## The nethackrc and the commands ascenders use more {#nethackrc}

<!-- audit
2026-12-26 sources and checks:
- Rates: data/cmds-rates-median.json (median over accounts of each account's rate per 1,000 observed turns; 45 ascender, 104 near-ascender, 170 ordinary-game accounts with enough observation) and data/cmds-summary.md (same table, share of accounts). Method: message and prompt text in ttyrec scans, keys are not recorded; ascender pieces are mostly late game; end-of-game disclosure cut off. rc files: 136 files from 27 ascender, 48 near-ascender and 64 other accounts (cmds-summary.md). Dumplog end states: two-weapon active at death 38% of 383 ascenders against 17% of 571 near-ascenders; alternate weapon seen at the end 19% against 25%; ascender alternates include a bow (8), silver saber, Stormbringer; near-ascender alternates include a pick-axe (36).
- Travel (cmd.c dotravel, dotravel_target): the cursor starts at the last destination (iflags.travelcc), which is cleared on arrival and on a level change (hack.c, do.c), so it only helps after an interrupted trip. Rechecked 2026-12-26: dotravel_target sets context.nopick = 1, which stays set until rhack resets it at the next command, and pickup() returns before autopicking when nopick is set (pickup.c, no autopickup if nopick), so nothing is autopicked on the way or on the destination square; `,` picks up by hand. `m` before `_` gives a menu of interesting places in view (cmd.c dotravel, getpos_menu with GFILTER_VIEW); #terrain (doterrain) and #chronicle (do_gamelog) exist in this source; autodescribe is on by default (optlist.h). Moves up to max(COLNO, ROWNO) steps per command and is interrupted like a run. The prompt text (getpos.c help) says: m/M monsters, o/O objects, d/D doors, x/X "unexplored", a/A "anything interesting" (defaults in cmd.c), and typing a map symbol such as < jumps to it.
- Farlook at a priest (pager.c look_at_monster, priest.c priestname): the name is built with "of <god>", the god of the priest's alignment, so "peaceful priest of X" tells the temple's alignment without entering. A high priest's god is hidden on the Astral Plane unless adjacent.
- #overview (cmd.c, bound to Ctrl-O; dungeon.c print_mapseen): lists, per level seen, shops (with shop type if only one), temples and altars, fountains, thrones, sinks, graves, trees, plus your own annotation in quotes. "to <your god>" is printed only when all altars on that level match your alignment.
- #name menu (do_name.c docallcmd): a monster, an object in inventory, the type of an inventory object, the type of an object on the floor, an entry on the discoveries list, or "record an annotation for the current level". 585 of 636 ascender prompts (92%) were level annotations, 42 objects, 9 monster or pet (events-story-data.json name).
- Annotation names work at the controlled level-teleport prompt (teleport.c level_tele calls lev_by_name; dungeon.c lev_by_name looks at the player's annotations first).
- #twoweapon, X (wield.c can_twoweapon, dotwoweapon): fails with a shield, with a two-handed weapon in either hand, if the secondary is an artifact (it resists) or cursed (it drops), or with slippery fingers; both weapons must be suitable; starting is free unless rnd(20) > Dex, then it costs the turn; switching off is always free. To-hit (weapon.c weapon_hit_bonus): penalty -9 unskilled or restricted, -7 basic, -5 skilled, -3 expert, using the lower of the two-weapon skill and the skill of the weapon being swung.
- Swap, x (wield.c doswapweapon): refused if the wielded weapon is welded (cursed); if you have no secondary, you end up bare-handed and are told so.
- Autopickup exceptions: each new line is added at the head of the list (options.c add_autopickup_exception) and the first match from the head wins (pickup.c check_autopickup_exceptions), so the LAST matching line in the file wins; "<" means pick up, ">" never.
- Scare monster (pickup.c pickup_object), rechecked 2026-12-26: blessed becomes uncursed and survives; uncursed with spe 0 gets spe 1 and survives; anything else, cursed included, turns to dust at once. So one pickup for an uncursed scroll, two for a blessed one, none for a cursed one.
- Rechecked 2026-12-26: rc files are 136 from 27 ascender, 48 near-ascender and 64 other accounts that publish one, a selected group; autopickup_exception is in 26% / 38% / 6% of files (cmds-summary.md). pickup_types has no `*`, so the `> rock` and `> gray stone` exceptions change nothing for plain stones, while `< luckstone` picks up an identified luckstone. The percentages in the text are from data/cmds-rates-median.json (the figure); cmds-summary.md rounds a few differently (farlook at a priest by near-ascenders 30% against 29%, overview 59%, swap 75%).
- Weapon skill in two-weapon fighting (weapon.c weapon_hit_bonus): the penalty uses the lower of the two-weapon skill and the skill of the weapon being swung.
- Carried over from the old chapter's audit of 2026-12-25 (re-read today, unchanged): the boulder's default symbol is the rock-class backtick; "<" and ">" prefixes; the "+" in disclose means show without asking; with implicit_uncursed off a known-uncursed item always says "uncursed"; 325 of 335 NAO ascensions kept the starting inventory unrerolled.
- Left out as unverifiable here: that the options themselves help win (the data shows no difference between groups; see the text); getpos hotkeys and shift-run use (not observable in the recordings).
-->

{{figure:command-rates}}

*Median uses per 1,000 turns of nine commands, by account, for 45 ascender, 104 near-ascender and 170 ordinary-game accounts, with the share of accounts that use each at all. Recordings are partial and the ascender pieces come mostly from late game.*

Ascenders do not play with different options, with one exception. In 136 rc files, from the 27 ascender, 48 near-ascender and 64 other accounts that publish one, the groups match on autopickup, autoopen, autodig, showexp and number_pad, at 44%, 48% and 42% for autopickup. Autopickup exceptions are the difference: 26% of ascender files and 38% of near-ascender files have them, against 6% of the others. What separates the groups in play shows in the figure: ascenders use a few commands several times as often, and travel is the largest gap at about 13 uses per 1,000 turns against 3 and 2. The recordings are partial and ascender pieces come mostly from the late game, where long walks are more common, so the gap is partly depth. The file below is not what wins. It is a convenience: it marks what is cursed and keeps the things that ruin games out of your pack.

### The file

Download [**nethackrc**](nethackrc) and save it as `.nethackrc` in your home directory. It marks blessed and cursed items by color, warns you in color before you are in trouble, draws walls as connected lines, shows the turn count, and keeps the things that ruin games out of your pack.

{{figure:rc-screen}}

*A mock-up of the screen the file gives you.*

Pickup is automatic and the rules are strict. You take gold, scrolls, potions, rings, wands, amulets, tools and food while unencumbered. You never take chests, rocks, unidentified gray stones (one kind is a loadstone, always generated cursed, and a cursed one cannot be dropped), scare monster scrolls once you know them (a scroll survives being picked up once, twice if blessed, and a cursed one crumbles at once), or any helmet, cloak, gloves or boots by plain name, since those may be cursed. You always take what is rare, including an identified luckstone: wands you have named for wishing, teleportation, fire, lightning or death, magic markers, amulets of life saving, and armor with the odd appearances that belong to magic items. When two lines match, the one lower in the file wins, which the file relies on: it forbids corpses first and then allows the safe ones. The file is plain text. Change any line you disagree with. If the walls show as letters on your terminal, comment out the `symset` line.

### Travel: type `_`

Ascenders travel at 13 uses per 1,000 turns against 3 for near-ascenders, and 84% of them use it at all. `_` asks for a destination and walks you there, up to 80 squares a command, stopping the way a run does when something appears. If something interrupts a trip, the cursor starts on the old destination, so `_` and `.` finishes it. Inside the prompt, `<` and `>` jump to a staircase, and `m`, `o`, `d`, `x` and `a` step through monsters, objects, doors, unexplored spots and anything notable. Travel never autopicks up, even on the square where it ends: press `,` there. `m` before `_` lists the interesting places in view as a menu. Use it for any walk you would otherwise make with six key presses.

### Look at things with `;`

Farlook is used 4.3 times per 1,000 turns against 1.4 and 0.8. The gap is widest on two targets. Ascenders look at objects on the floor three times as often. And 71% of ascender accounts farlook a priest, against 30% and 19%, though that is partly who finds a temple. The name reads "peaceful priest of" and then the god, so you can tell whose temple it is before you go in. My advice: look at every priest. It costs no time.

### `Ctrl-O` and `#name`

The overview lists every shop, temple, altar and fountain you have seen, by level, and your own notes. It says "to" and your god only if every altar on the level is your alignment, so it answers "where is my altar?" in one screen. Ascenders open it 0.24 times per 1,000 turns against 0.12. Two more commands show the map's history: `#terrain` draws the level without monsters and objects, and `#chronicle` lists the major events so far.

`#name` looks like a command for naming potions, and 92% of ascender uses are something else: a note on the level. Choose the last menu line and type "shop, Izchak" or "co-aligned temple". The note appears in the overview. If you have a way to control level teleports, the prompt accepts it as a destination, so "temple" is a place you can go.

### Two weapons and `x`

Swapping weapons with `x` is 0.78 uses per 1,000 turns for ascenders, against 0.47 and 0.14. Two-weapon fighting with `X` is stranger: 60% of ascender accounts begin it, against 20% and 7%, and 38% of ascenders have it on at the end, against 17%. It does not work with a shield, a two-handed weapon, an artifact as the second weapon (it resists), or a cursed second weapon (it drops). Starting costs the turn with a chance of (20 minus Dexterity) in 20, about one in ten at Dexterity 18. The price is to-hit: minus 9 unskilled, 7 at basic, 5 skilled and 3 expert, using the lower of your two-weapon skill and the skill of the weapon you swing. The 38% is confounded by role: some roles ascend more and also use two weapons more. Ascenders also end with an alternate weapon set less often than near-ascenders (19% against 25%), so I would not call `x` a winning habit. Do not start two-weapon fighting before you have trained the skill with `#enhance`, and keep the second weapon known and uncursed.

### What to do

Install the file before turn 1. Then change four habits. Walk with `_`. Farlook priests, floor items and unexplored corners. Press `Ctrl-O` when you enter a level and when you want the altar. Annotate any level you will want again. Learn `x` if you fight with more than one weapon.
