## What that message means {#what-that-message-means}

<!-- audit
2026-12-27 sources and checks:
- data/message-lookup.json holds the entries; tools/message_lookup_build.py checks each message needle against the NetHack 5.0 C source (src/*.c, dat/*.lua), records the file and line in the data file and in the comment inside brief/interactive/message-lookup.html, and refreshes the forty-message list below. Nothing about files or lines is shown to the reader.
- Entries: 400, 40 of them in the list below; sounds from the level (sounds.c, hack.c, mkmaze.c), potions, scrolls, wands and engraving tests (potion.c, read.c, engrave.c, zap.c), prayer and altars (pray.c, priest.c), fountains, sinks, thrones, traps, doors, shops, corpses and delayed-death warnings (timeout.c, eat.c, trap.c, mhitu.c, shk.c, spell.c).
- Companion passages used for candidates only; every message and meaning was read in the C source.
- Validation: messages from 160 ascender and 60 near-ascender recording pieces (two random draws of pieces; first draw 55,673 and second draw 75,085 occurrences of notable messages). Notable: the "You hear / feel / smell / sense / notice" family, glow, vibrate and similar item-effect lines, in at least 3 pieces. First draw: 316 distinct notable messages; after adding entries for the frequent misses 99.3% of occurrences match well (top score 800 or more), 0.6% match weakly and 0.1% not at all (8 distinct messages, mostly monster-name variants). Second draw, checked after the entries were written and then used for a few more: 306 distinct, 99.1% match well, 0.3% not at all. Before the added entries the first draw matched well for 44.6% of occurrences.
- Matching: case-insensitive; words are stemmed and a few synonyms are folded; a placeholder such as <armor> stands for one to six words; exact phrase first, then a message found inside the query or the query inside a message, then word overlap, then words in the meaning or the next step.
- Not claimed: that every message in the game is here. Item names, monster names and numbers are matched as any words.
-->

Type a sound, a glow or a feeling, or part of one, and the lookup gives the meaning and what to check next. Item names can be left out: `Your armor glows silver` finds every armor.

{{html:message-lookup}}

### The forty that matter most

Without the lookup, this is the list to know. The first group starts a countdown.

<!-- top40:start -->
**Warnings that run on a clock**

- *You are slowing down.* Delayed stoning: you have about five turns.
- *You are turning a little green.* Sliming (green slime): about ten turns.
- *You feel deathly sick.* Food poisoning from a bad corpse or a tainted item: you die in 10 to 20 turns.
- *Your neck is becoming constricted.* You are strangling: about six turns left.
- *You feel feverish.* You caught lycanthropy from a were creature's bite.
- *You have a sad feeling for a moment, then it passes.* Your pet died out of your sight.
- *You are beginning to feel weak.* Weak: about 50 nutrition.
- *You faint from lack of food.* Fainting: you are helpless for several turns.

**Sounds of the level**

- *You hear a strange wind.* The Oracle is on this level.
- *You hear bubbling water.* There is a fountain on this level.
- *You hear the tones of courtly conversation.* A throne room is on this level, and its court is asleep.
- *You hear someone counting gold coins.* A closed vault with gold in it is on this level.
- *You hear a low buzzing.* A beehive is on this level.
- *You suddenly realize it is unnaturally quiet.* A graveyard is on this level.
- *You hear a sound reminiscent of an elephant stepping on a peanut.* A zoo is on this level, with its monsters asleep.
- *You hear a deafening roar!* A magic trap: you are deaf for a while and monsters nearby wake up.

**Prayer and altars**

- *You are surrounded by a shimmering light.* The prayer will succeed: you are invulnerable while it lasts.
- *You feel that <god> is well-pleased.* The prayer worked.
- *You feel that <god> is displeased.* The prayer was too early or your alignment or Luck was poor: you got a warning, not a blow.
- *A black glow surrounds you.* The angry god cursed items in your pack.
- *Suddenly, a bolt of lightning strikes you!* The god is furious: lightning, then a disintegration beam.

**Wands, potions and scrolls**

- *For some reason, you feel your presence is known.* A cursed potion of invisibility woke the whole level up.
- *You are motionlessly suspended.* A potion of paralysis.
- *You suddenly fall asleep!* A potion of sleeping.
- *In a cloud of smoke, a djinni emerges!* A smoky potion held a djinni.
- *Your <armor> glows silver for a moment.* Enchant armor: one point added.
- *Your <armor> violently glows silver for a while, then evaporates.* Enchant armor on armor above +3 (above +5 for elven armor): the armor was destroyed.
- *Your <weapon> violently glows blue for a while, then evaporates.* Enchant weapon on a weapon above +5: it was destroyed.
- *You are being punished for your misbehavior!* A scroll of punishment: a ball and chain are attached to you.
- *You feel a wrenching sensation.* A teleport or level teleport trap failed because of magic resistance or no-teleport.
- *A mysterious force prevents you from teleporting!* Teleportation is not allowed on this level (Sokoban, the Wizard's Tower, Vlad's Tower, the Castle and so on).
- *The engraving on the floor vanishes!* You engraved with a wand of cancellation, make invisible or teleportation (on an existing engraving).
- *The bugs on the floor stop moving!* You engraved with a wand of sleep or death.
- *A few ice cubes drop from the wand.* You engraved with a wand of cold.
- *Flames fly from the wand.* You engraved with a wand of fire.
- *Lightning arcs from the wand.* You engraved with a wand of lightning: you burn a permanent engraving and are blinded for some turns.

**Everything else**

- *You unleash a water demon!* A water demon came out of the fountain.
- *A cloud of gas puts you to sleep!* A sleeping gas trap.
- *KAABLAMM!!! You triggered a land mine!* A land mine: damage and wounded legs.
- *You are a thief!* You stole from a shopkeeper: he is hostile.
<!-- top40:end -->
