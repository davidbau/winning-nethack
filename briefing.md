# NetHack Briefing

```{=html}
<p style="text-align: center; font-style: italic; margin: 1.5em 0;">Updated for NetHack 5.0.1</p>
```

(front matter to come)

# Before You Play

## Your options file

Download [**nethackrc**](nethackrc), save it as `.nethackrc` in your home directory, and play with it. A well-chosen options file does more for a mid-level player than most tactics in this book: it keeps cursed armor and loadstones out of your pack, shows you which items are blessed or cursed at a glance, and turns your status line red before you are in trouble, not after.

<!-- audit
2026-12-25: every option below checked against the 5.0 option table and source.
- scare monster pickup (pickup.c): a blessed scroll becomes uncursed; an uncursed scroll with spe 0 gets marked spe 1 and survives; anything else turns to dust as you pick it up.
- the boulder's default symbol is the rock-class backtick (defsym.h); statues display as monsters.
- autopickup exceptions are tried newest-first: the LAST matching line in the file wins (options.c adds each new exception at the head of the list; pickup.c takes the first match). The file relies on this: "never pick up corpses" comes first and the safe-corpse lines after it override it.
- "<pattern" means always pick up, ">pattern" means never (options.c, add_autopickup_exception; the list display reads "Always pickup '<'; never pickup '>'").
- the disclose letters with a "+" prefix mean "show without asking" (options.c, DISCLOSE_YES_WITHOUT_PROMPT).
- with implicit_uncursed off, a known-uncursed item is always written "uncursed" (objnam.c); with it on, the word is dropped when the enchantment or charges are known.
- "reroll" lets you reroll your starting inventory after character creation and flags the game; the game records an "unrerolled" achievement/conduct for games without it (topten.c). 325 of the 335 ascensions in the NAO cohort (see the data section) kept it.
-->

### What I changed from the site default

The file is the default options file of the Teleport site, with three changes:

- The extension line is gone. It enables a site-only module that stock NetHack doesn't have.
- `reroll` is gone. It lets you reroll your starting inventory, and the game marks the game as rerolled. Nearly every ascender didn't use it, and you shouldn't either.
- The random character line is commented out. The site picks your role, race, gender and alignment at random each game. Put your own choice on the `#OPTIONS=role:...` line.

### What it sets

**Information on the screen.** `showexp` and `time` put your experience points and the turn counter in the status line, and `showscore` adds the score. `mention_walls` tells you when you bump into one, and `autodescribe` names whatever your cursor is on when you pick a location. `perm_invent` with `perminv_mode:all` keeps a full inventory on the side of the screen, which is worth the width. `hilite_pile` marks squares with objects, and `hilite_pet` with `petattr:underline` underlines your pet so you never attack the wrong dog.

**Display.** `symset:DECGraphics` draws walls as lines, and the `SYMBOLS` lines draw boulders as `0` (the default is the backtick, shared with rocks and statues of stone) and altars as `_`. `sortpack` groups your pack by class, and `sortloot:full` sorts piles and menus.

**Silence.** `!tutorial` and `!cmdassist` turn off the tutorial offer and the prompts that explain a command the first time you misuse it. Turn `cmdassist` back on if you are new.

**Pickup.** The game picks things up as you walk: gold, amulets, rings, wands, scrolls, potions, tools and food (`pickup_types`), but only while you are unencumbered (`pickup_burden`). A long list of exceptions refines that. Because the last matching line wins, the file reads from general to specific:

- *Never* picks up chests and boxes, items you have named "empty" or "nothing", anything shown with no charges left, scrolls of scare monster, oil lamps, corpses, rocks, gray stones (a gray stone can be a loadstone, which you cannot drop), and every helmet, cloak, pair of gloves or boots by its plain name. A scare monster scroll is delicate: an uncursed one survives its first pickup, a blessed one loses its blessing, and a cursed one, or any one picked up a second time, turns to dust.
- *Always* picks up the things worth taking without a second look: lichen, lizard, newt, floating eye and wraith corpses; wands you have named or identified as wishing, create monster, teleportation, fire, lightning or death; magic markers, other lamps, amulets of life saving, an athame; and armor shown under one of the random appearances ("tattered cape", "opera cloak", "mud boots", "plumed helmet"). Those appearances belong to the magic items, so an unidentified piece worn that way is worth examining.

You will meet exceptions you disagree with. The file is plain text: change it.

**Menu colors.** `menucolors` turns the feature on. `!implicit_uncursed` makes the game write "uncursed" in full whenever you know it, which the colors rely on: blessed items are cyan, uncursed gray, cursed red, with holy and unholy water in bold. Worn and wielded items are green, a cursed one you are wearing is red and underlined, artifacts are yellow and bold. An item with no BUC word at all is one whose status you haven't learned.

**Status line.** `statushilites` is on, and the rules color the condition: red and inverse for terminal illness, food poisoning and sliming; the hunger states from yellow through red and blinking; encumbrance; hallucination, confusion and stun; hit points turning yellow below two thirds, orange below half, bold red below a third and inverse red below fifteen percent; and power following the first three. A color change warns you faster than reading the number.

**After you die.** `disclose` is set to show your inventory, attributes, vanquished monsters, genocides, conduct and overview at the end of every game without asking, so that you see what you did.
