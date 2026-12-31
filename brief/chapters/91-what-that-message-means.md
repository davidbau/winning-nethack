## What that message means {#what-that-message-means}

<!-- audit
2026-12-27 sources and checks:
- data/message-lookup.json holds the entries; tools/message_lookup_build.py checks each message needle against the NetHack 5.0 C source (src/*.c, dat/*.lua), records the file and line in the data file and in the comment inside brief/interactive/message-lookup.html, and refreshes the forty-message list below. Nothing about files or lines is shown to the reader.
- Entries: 404, four countdown warnings repeated below; sounds from the level (sounds.c, hack.c, mkmaze.c), potions, scrolls, wands and engraving tests (potion.c, read.c, engrave.c, zap.c), prayer and altars (pray.c, priest.c), fountains, sinks, thrones, traps, doors, shops, corpses and delayed-death warnings (timeout.c, eat.c, trap.c, mhitu.c, shk.c, spell.c).
- Companion passages used for candidates only; every message and meaning was read in the C source.
- Validation: messages from 160 ascender and 60 near-ascender recording pieces (two random draws of pieces; first draw 55,673 and second draw 75,085 occurrences of notable messages). Notable: the "You hear / feel / smell / sense / notice" family, glow, vibrate and similar item-effect lines, in at least 3 pieces. First draw: 316 distinct notable messages; after adding entries for the frequent misses 99.3% of occurrences match well (top score 800 or more), 0.6% match weakly and 0.1% not at all (8 distinct messages, mostly monster-name variants). Second draw, checked after the entries were written and then used for a few more: 306 distinct, 99.1% match well, 0.3% not at all. Before the added entries the first draw matched well for 44.6% of occurrences.
- Matching: case-insensitive; words are stemmed and a few synonyms are folded; a placeholder such as <armor> stands for one to six words; exact phrase first, then a message found inside the query or the query inside a message, then word overlap, then words in the meaning or the next step.
- Not claimed: that every message in the game is here. Item names, monster names and numbers are matched as any words.
-->

::: {.web-only}
Type a sound, a glow or a feeling, or part of one, and the lookup gives the meaning and what to check next. Item names can be left out: `Your armor glows silver` finds every armor.
:::

{{html:message-lookup}}

### Messages that start a countdown

If you see one of these, act on the first warning. [Check prayer safety](#prayer-and-elbereth) before relying on your god.

<!-- top-list-hand-edited:start -->
- *You are slowing down.* You are turning to stone. Eat a [lizard corpse](#cures) now. If you have none, try an acidic corpse, a potion of acid or a safe prayer.
- *You are turning a little green.* You are turning into green slime. Burn it off now. With fire resistance, zap a wand of fire at yourself. Without resistance the blast can kill you. A safe prayer can also cure sliming outside Gehennom.
- *You feel deathly sick.* You have a fatal illness or food poisoning. Drink a non-cursed potion of extra healing or full healing, or apply a non-cursed unicorn horn. Check the status line. If you’re still sick, try again immediately.
- *Your neck is becoming constricted.* You are strangling. Remove the amulet now. If it’s cursed, read a non-cursed scroll of remove curse while clearheaded, then take it off. A safe prayer can also save you.

<!-- top-list-hand-edited:end -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: timeout.c stoned_dialogue, eat.c and potion.c cures. Added links to remedies. -->
