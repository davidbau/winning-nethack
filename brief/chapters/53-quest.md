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

*A quarter of winners got the leader’s permission within 350 turns of entering the Quest. Another quarter took over 13,000.*

Each role has its own Quest. Your leader sends you after an artifact guarded by a particular enemy, your nemesis.

If your leader sends you away, go back to building your character. You can even kill [Medusa](#medusa) first. But you’ll have to return for the Bell of Opening. The Quest nemesis carries it, and you need it for the [invocation](#invocation-and-planes).

### Return at experience level 14 with alignment 20 {#what-the-leader-wants}

Six or seven levels below the Oracle, on Dlvl 11 to 16, you’ll get a faint telepathic message. Search that level for the portal. Find your leader on the other side and use `#chat`.

**Come back at experience level 14 with an alignment record of at least 20.** To check your record, apply a stethoscope to yourself (`.` for direction). “Piously” means you have the 20 points. “Devoutly” is close.

Fall short on either count and the leader sends you back to the dungeon. The portal stays open. If “a mysterious force prevents you from descending” on the first Quest level, check whether the leader has given you the assignment.

**Keep your original alignment.** If your alignment has changed, the leader banishes you and never speaks to you again, which closes the Quest unless you kill him. You change alignment by offering a corpse on another god's altar while your alignment record is negative: you join the other side, your Luck drops by three and your prayer timeout rises by 300. Leave another god’s altar alone if your record is poor.

### Kill the nemesis, take the Bell {#what-the-quest-gives-you}

The Quest has five or six levels, with the nemesis and the artifact on the last. Kill the nemesis and take the Bell. The artifact is yours to keep. When you carry the artifact back to the leader, the Quest ends and the artifact is identified.

The nemesis is a hard fight, and the deepest levels are where hit points collapse. Ascenders arrive near AC -19 and stay near full hit points; near-ascenders arrive around -16 and many die there. Go as strong as you can.

The Samurai's nemesis is the worst case. He picks up the Tsurugi of Muramasa if it lies on the floor and wields it, and teleports to the hero again and again. Each hit with the Tsurugi cuts a normal-size hero in half one time in twenty, whatever the armor, and an amulet of life saving is the only thing that stops it.

{{scene:takauji}}

### Expect about 7,300 turns to win permission {#timing}

Winners waited a median of about 7,300 turns from first entry to the leader’s permission. After that, fetching the Bell took just 1,300.

Of the 513 heroes who entered the Quest and later lost the game, 20% never got past the home level. About a third of winners entered the Valley with the Bell still to fetch.

<!-- 2026-12-27: data/late1-summary.md section 2, paired elapsed times in 381 wins and deepest level among 513 near-ascenders. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: quest.c chat_with_leader, apply.c use_stethoscope, insight.c ustatusline, piousness and include/quest.h. -->
