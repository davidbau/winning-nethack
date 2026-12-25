# Before You Play

## The nethackrc {#nethackrc}

The options file can build a lot of improvements into the display that strong players rely on: autopickup rules, colors, and extra information on the screen. Together they do more for a mid-level player than most tactics in this book.

Download [**nethackrc**](nethackrc) and save it as `.nethackrc` in your home directory. It includes settings that mark what is blessed or cursed at a glance, warn you in color before you are in trouble, draw the walls as connected lines, show the turn count, and keep the things that ruin games out of your pack.

{{figure:rc-screen}}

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

Pickup is automatic, and the rules are tuned to be safe. You collect gold, scrolls, potions, rings, wands, amulets, tools and food while unencumbered, and the exception list does the rest. It never picks up chests, gray stones (one kind is a loadstone, which you cannot drop), rocks, scare monster scrolls (they turn to dust if you pick one up twice), or any helmet, cloak, gloves or boots by plain name, since those may be cursed. It always grabs the rare finds: wands you have named for wishing, teleportation, fire, lightning or death, magic markers, amulets of life saving, and armor with the random appearances that belong to magic items. The file is plain text, so change any line you disagree with.
