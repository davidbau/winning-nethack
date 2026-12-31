## The Castle {#castle}

<!-- audit
2026-12-26 data: data/late1-summary.md and data/late1-summary.json (arrival kit n 91 ascender and 57 near-ascender recorded arrivals; observed turns on the level; event counts out of 79 and 57 recorded Castle games; way down; near-ascender death table by killer and stage), data/late1-spot.md, data/late2-timeline.json (wish prompts at the Castle are late1 screen events; the timeline supplied order only). Intervals on kit are 90% account-resampled; shares are 90% Wilson over games (tools/brief_fig_18.py).
2026-12-26 caveats: recordings are partial, so every event count is a lower bound. The late1 detectors (bridge seen, instrument played, tune hints, bridge destroyed, trap door or hole) were spot-checked by reading 12 hits each (data/late1-spot.md) but precision was NOT measured and nothing was replayed on screen frames. First arrival seen: for ascenders the median turn is 57,600, later than the median ascension, so most of their Castle rows are the return climb with the Amulet, when the kit is at its best; near-ascender rows are the first descent. Death tables are the top eight killers per band, so counts are "at least". Drawbridge deaths: 9 "collapsing" with the level unresolved, 3 "collapsing" and 2 "exploding" at the Castle itself, so 12 and 2.
2026-12-26 C source (nethack-c/upstream, re-read for this chapter):
- dat/castle.lua: the level is a maze level with noteleport and noflipy; walls from (0,0) to (62,16) are non-diggable. The drawbridge is at (5,8) facing east, the portcullis is the wall behind it. Giant eels at (5,7), (5,9), (57,7), (57,9) and sharks at the four corners; soldiers, dragons, and the throne room. Arrival regions: from above (1,0)-(10,20), from below (69,0)-(79,20). Five trap doors on row 8 at x 40, 44, 48, 52, 55. The wand is in a locked chest in one of the four towers, together with a potion of gain level; the same square has a scroll of scare monster and an engraved Elbereth.
- dat/dungeon.lua: castle is base -1 (last level of the Dungeons of Doom); trap.c fall_through and do.c goto_level send a hero who falls from the Castle to the Valley of the Dead. dig.c digactualhole: where Can_dig_down is false a hole is turned into a pit, so digging down from the Castle floor gives only a pit; trap doors and holes made by other means are allowed (Can_fall_thru).
- dbridge.c: force bolt and striking destroy the bridge (destroy_drawbridge), opening or knock opens it, wizard lock or locking closes it. If you are on the span when it is destroyed ("collapses") or in the portcullis square ("exploding"), e_died. destroy_drawbridge (re-read in the second pass): the hero or monster in the portcullis square (etmp2) is killed as "exploding drawbridge" unless it passes walls or is noncorporeal; nothing else escapes there. On the span square (etmp1, already turned to moat) e_missed applies: flying 5 in 8, levitating 3 in 8, otherwise 2 in 8 for "sitting ducks" in a pool; the "3 taken off" applies only to is_db_wall squares in the opening and closing routine (do_entity), not here. The old text (5 in 8, 3 in 8, none, minus 3 at the portcullis) was wrong; and the whole-book review's M5 (a 2 in 10 chance to jump clear in the portcullis square) is also wrong for destroy_drawbridge: e_jumps is called only from do_entity (the bridge opening or closing on you), not on destruction. Killer text: "collapsing drawbridge" is the span, "exploding drawbridge" the portcullis.
- music.c do_play_instrument: playing the five-note tune on a wooden flute, magic flute, tooled horn, frost horn, fire horn or bugle near the bridge opens or closes it; a tune guess gives Mastermind feedback ("You hear N tumblers click and M gears turn"). The tune is picked at the level's creation. Prayer is not checked here.
- monmove.c onscary: Elbereth does not scare minotaurs, humans (@), shopkeepers, guards, priests, or anything in Gehennom or the endgame; a scroll of scare monster does scare minotaurs. mkmaze/mklev: maze filler levels below Medusa exist (the Castle is the last of the Dungeons), and minotaurs are generated in them.
- read.c, zap.c: the Castle wand, see [Wishes and genocide](#wishes-and-genocide).
LEFT OUT as unverified: how ascenders enter the Castle (no detector); which tower the wand is in; the "burned Elbereth read" detector as a sign of having reached the wand chest (no evidence the chest was reached); that soldiers drop bugles (not read in this pass); that the cursed ring of levitation cannot be removed at the bridge.
2026-12-26 recheck (second pass): castle.lua giant eels at (5,7), (5,9), (57,7), (57,9): two beside the bridge, two at the far end; sharks at the four corners. The cursed scroll of scare monster (buc="cursed") crumbles when picked up. pray.c pat_on_head case 3: a successful prayer with nothing wrong and Luck of 2 or more (rn2((Luck+6)>>1) reaching 3) can give "Hark, mortal! To enter the castle, thou must play the right tune!" and on the next such prayer "a divine music... it sounds like", skipped once the bridge is open or the hero has been past the Valley. Map: the four towers are the corner rooms, reached only by the long halls along the north and south walls (doors at x=7 and x=55, row 3 and row 13); the halls open from the throne room by the locked doors at (32,4) and (32,12); the trap-door hall (row 8, x 40 to 55) opens from the throne room by the locked door at (38,8). The four dragons are random D at (47,5), (47,6), (47,10), (47,11). The 37 and the minotaur counts: only 7 of 37 deaths at the Castle are minotaur; the band of 155 deaths "castle depth unknown" can be any Dungeon level and the figure shows both separately. The castle has no down stairs (trap doors only). The kit paragraph and panel were cut (ascender rows are the return climb, turn 57,600; near-ascenders' first descent). The late1 detectors have no screen-replay precision.
2026-12-26 rewritten for readers: cut kit and detector counts (bridge seen, instrument played), arrival and time-on-level medians, death counts; moved to a lead on the drawbridge.
2026-12-26 v2 rerun (data/v2/group1/late1-summary.json, dd; figure regenerated; death lists are dumplog based and unchanged): turns on the level 85 / 126 -> 76 / 98 (tty 76 / 118); exits by trap door or hole 21 of 22 / 26 of 27 -> 30 of 30 / 29 of 29 (tty 20 of 20, 23 of 23), so 'nearly all' -> 'every exit seen'. Games with a Castle recording 79 / 57 -> 102 / 64: bridge seen coming down 2 / 7 -> 3 / 10, instrument played 1 / 8 -> 2 / 9, tune hints 0 / 4 -> 1 / 7, bridge destroyed 5 / 2 -> 7 / 3, wish prompt 6 / 5 -> 7 / 5. Soldiers killed 246 / 293 -> 429 / 313 (tty 231 / 274): the ascender jump is curses re-emission, so no comparison is made; 'soldiers are the most common kill' is kept as a ranking only. Arrival kit ascender XL 21 -> 20, AC -36 -> -35.5, HP 273 -> 272; near 15.5 / -19.5 / 146.
-->

{{figure:castle-kit}}

*Near-ascenders who died on the way to the Castle most often met a minotaur, then the drawbridge, a giant eel or a soldier.*

The Castle guards the way into Gehennom. Inside, a locked chest holds a wand of wishing. First you have to get across the moat.

Stand clear of the drawbridge and its portcullis before you start shooting. A single stray force bolt can bring the bridge down on you.

### Get in: open, destroy or cross the drawbridge {#what-the-castle-does-to-you}

The drawbridge is closed. Ways in: open it (knock, a wand of opening, or the tune on an instrument), destroy it (force bolt or striking), or cross the moat by levitation or flying. The walls cannot be dug and you cannot teleport on the level.

Destroying the bridge kills you at once if you stand in the portcullis square. On the span you have only a 2 in 8 chance to escape, 3 in 8 levitating and 5 in 8 flying, and then you are in the moat.

Two giant eels lie beside the bridge, two at the far end, and a shark sits in each corner. A giant eel grabs you on one hit in ten and drowns you on the next; levitation does not stop it. Stay off the squares beside the water.

To open the bridge by ear, apply a flute, horn or bugle near it. Answer no to “Improvise?” and play five notes from A to G. **A gear means the right note in the right place. A tumbler means the right note in the wrong place.** If the tune were ABCDE, a guess of ACBFG would give you one gear and two tumblers. Write down each guess and the reply.

Fight through the entry hall to the throne room. Look for a locked door halfway along each of the north and south walls. Both open onto long halls leading to the corner towers.

One of the four towers holds a locked chest with the [wand of wishing](#wishes-and-genocide) and a potion of gain level. On the floor you’ll find a burned Elbereth and a cursed scroll of scare monster. Stand on the scroll. It keeps minotaurs away even though Elbereth won’t. Neither stops a soldier. Pick up the scroll and it crumbles.

There’s no down staircase. Five trap doors lie in a hall at the east end of the castle, behind a locked door off the throne room. Stop levitating and step on one to drop into the Valley of the Dead, the first level of Gehennom. Digging down on the Castle floor makes only a pit.

Before you step through a trap door, check fire resistance and your [spell list](#wn-spell). The trip from the Valley to the invocation can take 14,000 turns. If you cast [remove curse](#spells), reread its spellbook before you go: a spell fades from memory after 20,000 turns. In [Gehennom](#gehennom) you lose prayer and Elbereth together.

### Leave by trap door within 100 turns {#what-the-numbers-say}

Strong players do not linger. Most spend under a hundred turns on the level, and they all leave by a trap door or hole. Soldiers are the most common kill there.

Near-ascenders who died at the Castle fell to a minotaur, the drawbridge (collapsing or exploding), a giant eel or a lieutenant. On the maze levels above it, minotaurs again lead, then the drawbridge, a cockatrice, a giant eel, an Olog-hai and a mind flayer.

<!-- 2026-12-27 revision: Safety and sequence review against NetHack 5.0. See data/field-notes.md for source checks. -->

<!-- 2026-12-27 revision: Updated equipment counts use handedness. Camp episodes, spell sightings and mechanics in data/field-notes.md. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: music.c do_play_instrument, dat/castle.lua. Passtune prompt and trap doors. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: trap.c fall_through and monmove.c onscary. -->
