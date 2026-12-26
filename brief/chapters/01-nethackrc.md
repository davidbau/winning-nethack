## Winning options and commands {#nethackrc}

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
- 2026-12-26 rewritten for readers: cut from visible text the per-1,000-turn rates and account shares, the 60%/38%/19% two-weapon end-state percentages and confounding discussion, the Dlvl/ranges of rc-file sampling, the scare-monster and pickup details kept shorter, source function names. Removed the claim that ascenders open the overview 2x as often (kept in audit rates). Two-weapon text keeps only the role-confound caveat.
- 2026-12-26 v2 refresh (rawN native-size data, tty plus curses, legacy 80x24 pieces out; data/v2/cmds-rates-median.json, analysis-compare.md): accounts 45/104/170 -> 72/106/169. Travel median 13.3/2.98/1.68 -> 9.43/3.23/1.54 per 1,000 turns (tty only 4.9/0.27/0.30; ratio over 2.5 in every version), visible "about four times as often" -> "three to six times". Farlook 4.32/1.43/0.84 -> 2.18/1.21/0.62 (tty only 1.6/0.6/0.5), "about three times" -> "two to three times". Floor objects 2.41/0.75/0.34 -> 1.48/0.72/0.47: no longer a larger gap than farlook overall, so "floor objects most of all" dropped. Swap x 0.78/0.47/0.14 -> 0.55/0.47/0.13 (near gap closes). Two-weapon begun: share of accounts 60/20/7% -> 47/20/7%, medians 0 in all groups, so that row is dropped from the figure (nothing in the text rests on it). #overview: all-piece medians are 0 (menus are not read in curses), figure uses the tty-only medians 0.116/0.056/0 (old 0.236/0.117/0). #name 0.287/0.121/0.046 -> 0.194/0.147/0.022. Fire 0.05/0/0 unchanged. rc files: 27/59/53 accounts, autopickup 44/47/42%, exceptions 26/34/4% (old 38% near came from a script that looked for Medusa in achieveX); no visible text uses them. Curses counts are upper bounds (message-window repaint); rates and ratios used.
-->

There are a couple of things about the game that you should know.

First: strong players use a handful of commands much more often than beginners.

{{figure:command-rates}}

*How often each command is used by strong players, by players who got deep, and by ordinary players.*

`_` is travel: pick a destination and the game walks you there. `;` is farlook: it tells you what any symbol on the map is, and `;o` jumps straight to the nearest object. `Ctrl-O` is the overview of every shop, temple and altar you have seen. `x` swaps your two weapons. `X` fights with both at once. `f` fires a volley from your quiver. `#name` lets you leave notes on a level. Each has a short section below.

The other thing to know: experienced players use a detailed nethackrc file to warn you about danger and to tune autopickup so that bad items stay out of your pack. The file and what it does are next.

### The file

Download [**nethackrc**](nethackrc) and save it as `.nethackrc` in your home directory. It marks blessed and cursed items by color, warns you in color before you are in trouble, draws walls as connected lines and shows the turn count.

{{figure:rc-screen}}

*A mock-up of the screen the file gives you.*

Pickup is automatic and strict. You take gold, scrolls, potions, rings, wands, amulets, tools and food while unencumbered. You never take chests, rocks, unidentified gray stones (one kind is a loadstone, always cursed and impossible to drop), scare monster scrolls once you know them, or any helmet, cloak, gloves or boots by plain name, since those may be cursed. A scare monster scroll survives one pickup if uncursed and two if blessed; a cursed one crumbles at once. You always take what is rare: an identified luckstone, wands you have named for wishing, teleportation, fire, lightning or death, magic markers, amulets of life saving, and armor with the odd appearances of magic items. When two lines match, the one lower in the file wins, and the file relies on that. The file is plain text: change any line you disagree with. If the walls show as letters on your terminal, comment out the `symset` line.

### Travel: type `_`

`_` asks for a destination and walks you there, up to 80 squares a command, stopping the way a run does when something appears. Use it for any walk you would otherwise make with six key presses. Strong players use it three to six times as often as the rest.

In the prompt, `<` and `>` jump to a staircase, and `m`, `o`, `d`, `x` and `a` step through monsters, objects, doors, unexplored spots and anything notable. Pressing `m` before `_` lists the interesting places in view as a menu. If something interrupts a trip, the cursor starts on the old destination, so `_` then `.` finishes it. Travel never picks anything up, even where it ends: press `,` there.

### Look at things with `;`

Press `;` and look at every object you cannot name before you walk over it, and every monster you do not recognize. It costs no time. Strong players farlook two to three times as often as others, floor objects included.

In the prompt, `o` jumps the cursor to the nearest object (`O` goes back), `m` to the next monster, `d` to doors, `x` to unexplored places and `a` to anything of interest; `.` reads what is there.

### `Ctrl-O` and `#name`

Press `Ctrl-O` when you enter a level and whenever you want an altar. The overview lists every shop, temple, altar and fountain you have seen, by level, with your own notes. It shows "to" and your god only if every altar on that level is your alignment, so it answers "where is my altar?" in one screen. `#terrain` draws the level without monsters and objects, and `#chronicle` lists the major events so far.

`#name` looks like a command for naming potions, but nearly all ascender uses are something else: a note on the level. Choose the last menu line and type "shop, Izchak" or "co-aligned temple". The note appears in the overview, and if you have a controlled level teleport, the prompt accepts it as a destination.

### Two weapons and `x`

Press `x` to swap primary and alternate weapons at no cost to your turn; it is how strong players move between a melee weapon and a bow or a silver weapon. If the wielded weapon is cursed it will not let go.

`#twoweapon` (`X`) is more of a gamble. It fails with a shield, a two-handed weapon, an artifact as the second weapon (it resists), or a cursed second weapon (it drops). Starting costs your turn with a chance of (20 minus Dexterity) in 20, about one in ten at Dexterity 18; stopping is free. The price is to-hit: minus 9 unskilled, 7 at basic, 5 skilled and 3 expert, using the lower of your two-weapon skill and the skill of the weapon you swing. Many ascenders end the game fighting with two weapons, but some roles do this more and also ascend more, so I would not call it a winning habit. Train the skill with `#enhance` first, and keep the second weapon known and uncursed.

### What to do

Install the file before turn 1. Walk with `_`. Farlook floor items and unknown monsters. Press `Ctrl-O` on arriving at a level. Annotate any level you will want again. Learn `x` if you fight with more than one weapon.

### On screen

{{scene:travel}}
