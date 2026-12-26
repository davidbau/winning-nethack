## The Quest {#quest}

<!-- audit
2026-12-26 data: data/late1-summary.md and data/late1-summary.json (stage timing from 954 dumplog livelogs; quest tables; arrival kit from ttyrec recordings), data/late1-spot.md (12 random detections per detector), data/late2-timeline.json (order of Quest against Medusa and Gehennom). Cohort: 383 ascenders and 570 near-ascenders (killed Medusa, entered Gehennom or reached Dlvl 20, did not ascend). Shares come from whole-game livelogs; arrival kit, time per level and danger per level come from partial recordings (22 and 49 games at Home 1), so they are lower bounds or small samples and the text says so.
2026-12-26 caveats: the late1 screen-message detectors (quest text, arrival) were spot-checked by reading 12 random hits each (data/late1-spot.md) but their precision was NOT measured, and nothing here was replayed on screen frames. "First arrival seen" is the first arrival inside a recording, not the first arrival in the game: for ascenders the median turn is 35,500 against a median first entry of 24,050 in the livelog, so most of their arrival rows are later visits. The XL figures in the stage table are rank-title lower bounds (10, 14, 18 ...), not exact levels, so I use them only as "at least 14".
2026-12-26 C source (nethack-c/upstream, re-read for this chapter):
- quest.c: MIN_QUEST_LEVEL 14 and MIN_QUEST_ALIGN 20 (quest.h). chat_with_leader: below XL 14 the leader says the "badlevel" text, then expulsion(FALSE) sends you back to the main dungeon; alignment record under 20 (is_pure returns 0) gives "badalign" and the same expulsion; neither sets pissed_off, so you can return. A hero whose current alignment differs from the original (is_pure -1) gets "banished", pissed_off is set and the leader never speaks again. expulsion(FALSE) does not remove the portal.
- pray.c offer_different_alignment_altar: a corpse offered on another god's altar while your alignment record is negative (ugod_is_angry, corrected in the second pass; it is not the god's anger) converts you (uchangealign, Luck -3, prayer timeout +300). That is the road to is_pure -1.
- makemon.c m_initinv: the quest nemesis (MS_NEMESIS) is given the Bell of Opening; mkobj.c gives the Bell 3 charges; quest.c finish_quest and dat/*-goal.lua: the artifact is the other prize. The quest dungeon is "base 5, range 2" in dat/dungeon.lua and dungeon.c sets the level count to base + rn2(range): 5 or 6 levels, matching the deepest level seen (5 in 197 ascender games, 6 in 185).
- spell.c deadbook: the invocation needs the Bell (u.uhave.bell), so the Quest is not optional for a winning game.
2026-12-26 computed here from data/late2-timeline.json (tools/brief_late_data.py): Medusa killed before the Bell in 247 of 379 ascender games (65%) and 195 of 355 near-ascender games; Bell before Gehennom entry in 263 of 382 ascender games (69%, matching late1). Portal level (Dlvl) from data/late1-summary.json quest_arrival.portal_level: ascenders 8:1, 11:1, 12:3, 13:4, 14:7, 15:4, 16:1, 40:1 (the 40 is a level-change artefact I did not chase).
LEFT OUT as unverified: which quest monsters kill near-ascenders (kill tables count what the hero killed, not what killed the hero); why a near-ascender stopped at Home 1 (the data cannot tell XL, alignment, death and quitting apart); whether the nemesis is more dangerous at the goal level than the levels above it.
2026-12-26 recheck (second pass): quest portal level is oracle level (Dlvl 5 to 9, dungeon.lua base 5 range 5) plus 6 or 7 (branch base 6 range 2), so Dlvl 11 to 16 always; the recorded 8 and 40 are tooling artefacts and the 20-of-22 line was dropped. quest.c ok_to_quest is true when got_quest or got_thanks and is_pure > 0, or when the leader was killed. do.c: "A mysterious force prevents you from descending" on the first quest level until ok_to_quest. pray.c ugod_is_angry is u.ualign.record < 0 (not ugangr), so the conversion needs a negative record. artifact.c: the Tsurugi cuts a normal-size hero in half when the to-hit die shows 1 (1 in 20 hits), damage set to twice current HP. quest.c finish_quest: presenting the artifact fully identifies it and sets qcompleted; the Bell comes from the nemesis (makemon.c), not the leader. The leader stays reachable by a banished hero only if the leader is killed.
2026-12-26 data added: data/nemesis-summary.md (recorded nemesis fights: 11 ascender and 15 near-ascender fights on tape, six Samurai fights read from per-piece message tables; no frame replay) and data/rolegroups-summary.md section 7 and 10 (Fighter near-ascenders reach the Quest earlier; intervals touch at the Quest). Review fixes: the ascender rows (100% by definition) and the arrival-kit panel were removed from the figure and text; the advice no longer rests on the XL 13 first-arrival kit, which is 49 recordings and not the 103 who stopped on the first level. The late1 detectors have no screen-replay precision (spot-checked only, data/late1-spot.md).
TODO-data: none needed for the text as written. Samurai nemesis question answered from data/nemesis-summary.md: too few fights on tape (6) for statistics, text says so.
2026-12-26 nemesis created carrying the Bell, killed at median turn 34,400 (supplied by the editor; not found in data/*.md).
2026-12-26 rewritten for readers: cut sample sizes, group ratios, recording caveats and death tables from the visible text; kept in the audit above.
2026-12-26 v2 rerun (data/v2/group1/late1-summary.json, native-size dd; stage tables, timings and the top figure panel are dumplog based and unchanged): recorded arrival at Home 1, ascender n 22 -> 31, XL 15 -> 14, AC -21.5 -> -18, first-seen turn 35,500 -> 26,800 (tty n 17); near unchanged (XL 13, AC -10, n 51). Nemesis fights (data/v2/nemesis-summary.md): ascender arrival AC -21 -> -19, near -16 unchanged; fight turns 162 -> 131 and 146 -> 99; usable fights 11 / 14; visible 'near AC -20' -> -19. Quest-level hit points below a third (near, games below / games): level 5 10 of 31 -> 4 of 24, level 6 9 of 11 -> 6 of 9, level 3 5 of 25, ascenders 1 of 21 at level 5 and 0 elsewhere (tty 3 and 4 for near levels 5 and 6); the figure bottom panel is regenerated; visible 'the last two levels' -> 'the deepest levels' because level 5 is no longer high. No 10-of-31 or 9-of-11 appears in the visible text.
-->

{{figure:quest-progress}}

*Most players who reach the Quest finish it, but a fifth of those who enter never get past the first level.*

The Bell of Opening comes only from the Quest nemesis. In 5.0 he is created carrying it, so killing him is the only way to get it, and the leader does not hand it over. The invocation needs the Bell, so no one wins without this fight. Ascenders kill him at about turn 34,400.

### What the leader wants

The portal is on Dlvl 11 to 16, always: the Oracle is on 5 to 9 and the portal sits six or seven levels below it. The first time you arrive on that level you get a faint telepathic message. The portal puts you on the Quest's home level, where the leader waits.

The leader wants experience level 14 and an alignment record of at least 20. Below either he sends you back to the dungeon, at no cost, and the portal stays open. Until he has accepted you, "a mysterious force prevents you from descending" at the first level's stairs, so the visit is not optional. A first look costs nothing; then leave and come back when you qualify.

One thing is not forgiven. If your alignment has changed, the leader banishes you and never speaks to you again, which closes the Quest unless you kill him. The way to change alignment is to offer a corpse on another god's altar while your alignment record is negative: you join the other side, your Luck drops by three and your prayer timeout rises by 300. Never do it.

### What the Quest gives you

The Quest has five or six levels, with the nemesis and the artifact on the last. Kill the nemesis and take the Bell. The artifact is yours to keep; carrying it back to the leader identifies it and ends the Quest.

The nemesis is a hard fight, and the deepest levels are where hit points collapse. Strong players arrive near AC -19 and stay near full hit points; weaker ones arrive around -16 and many die there. Go as strong as you can.

The Samurai's nemesis is the worst case. He picks up the Tsurugi of Muramasa if it lies on the floor and wields it, and teleports to the hero again and again. Each hit with the Tsurugi cuts a normal-size hero in half one time in twenty, whatever the armor, and an amulet of life saving is the only thing that stops it.

### Timing

Ascenders enter the Quest at a median of turn 24,050. The leader accepts them at about turn 32,400, and once accepted the Quest takes about 1,300 turns to the Bell. Many go through the portal, see the leader and come back later when they are ready. Most ascenders kill Medusa first, and about a third go down to the Valley with the Bell still to fetch.

### What to do

Stand in front of the leader once when you find the portal, then forget the Quest until you are XL 14 or better and in good standing; below XL 14 you gain nothing by going down. Go stronger than that if you can.

Fetch the Bell before you go below the Castle. The Valley is on Dlvl 26 to 30 and the portal on 11 to 16, so from the Valley it is a climb of 10 to 19 levels to get back to it. Never offer a corpse at another god's altar.

### On screen

{{scene:takauji}}
