## The marker

<!-- audit
2026-12-26 second pass: wish shares now use the livelog counts everywhere (data/late2-summary.md, same as the wishes chapter): dragon scale mail named in 42% of ascenders' first wishes (data/events-progression.md says 32% from a smaller dumplog reading and is not used); marker 7% of first wishes, 17%, 26%, 30%, 39% of the second to fifth; 62% of ascenders wished for one at least once (28% near). Marker carried at the end: 82% of 318 ascender dumplogs against 58% of 358 near-ascenders (data/rolegroups-summary.md section 6, intervals 77-87 and 53-63). Fountain: fountain.c dryup(): warned fountain (Minetown) dries for certain on the next call that reaches it, not 1 in 3; dipfountain returns early half the time after a damaging dip, so the next qualifying dip is the one that dries it. write.c: by_descr needs oc_encountered, and a type name given with #name also counts as by_descr (scrolls only; books fail); a blessed scroll of genocide takes a whole class (read.c). read.c MAGIC_MARKER recharge: uncursed lifts to 50 if spe+n <= 50, blessed to 50 or 75, otherwise adds n; so a nearly empty marker gets the most from it. Episode and median dates from the recordings (51,600 / 24,300) are no longer quoted: ascender recordings are mostly late-game pieces, so the dates show where the recordings are. The marker is the strongest depth-matched result in the data (3.2x, 95 against 58 games); it is correlation from partial recordings.
2026-12-26 numbers: data/firsts-summary.md (first scroll written from recordings that start by turn 300: ascenders median 9,900, IQR 5,200 to 15,100, Dlvl 6, XL 9, n=15; near-ascenders 8,100, Dlvl 7, XL 9, n=20; well-covered games (50%+ of turns recorded) with a marker write: 14 of 32 ascender, 16 of 63 near; counts are lower bounds; detector reads message text, not screens). data/events-progression.md: depth-matched writing 3.2x (1.6 to 6.2; 95 ascender games / 49 accounts against 58 games / 37 accounts), dry-outs 3.8x (1.7 to 9.3); what is written; marker is the wish choice from the second wish on (17%, 24%, 30% in the dumplog reading; the livelog says 17%, 26%, 30%, which the text uses). data/pipelines-summary.md: marker-writing episodes (4+ in 300-turn gaps) 32 of 214 ascender games against 8 of 308, ratio 7.2 (2.9 to 19.4); blank-scroll episodes 17 of 214 against 6 of 308, ratio 3.7 (1.1 to 21.6); ascenders' blank-scroll runs median XL 18.
2026-12-26 checked in upstream src:
- mkobj.c: a marker is created with ink rn1(70,30), so 30 to 99.
- write.c cost(): base costs enchant armor, enchant weapon, remove curse, charging 16; identify 14; scare monster, teleportation, stinking cloud, taming 20; genocide 30; magic mapping, gold detection, light, food detection, earth, fire, amnesia 8; confuse monster 12; destroy armor, create monster, punishment 10. A spellbook costs 10 per level.
- Actual cost = rn1(base/2, base/2) = base/2 + rn2(base/2); you need at least base/2 ink to try; if ink is below the rolled cost the marker is zeroed ("dries out") and the scroll is lost.
- Writing an unidentified scroll by name needs known type, else an rnl(15) roll (rnl(5) for a Wizard writing scrolls); by label works for any type you have encountered (oc_encountered) without a roll. Spellbooks only by name. Fail: scroll lost, ink spent.
- New scroll is blessed if bcsign(marker)+bcsign(paper) > 0, cursed if < 0 (so a blessed blank scroll writes blessed).
- Writing while blind needs rnl(3) == 0.
- read.c seffect_charging: a marker can be recharged once; a second try does nothing ("permanently dried out" under 3 ink); blessed charge adds 15..30 (sets ink to 50 or 75 if under), uncursed 10..20 (sets 50 if under).
- trap.c water_damage(): scroll in a fountain dip (force=TRUE) always becomes blank paper (blank paper and mail excepted); the whole stack changes type. Potion dipped: first diluted, second time water. fountain.c dipfountain(): after a damaging dip, half the time nothing more; otherwise rnd(30) effects (1/30 each: curse, water demon, water nymph, snakes ...) and then dryup 1 in 3. Minetown: first would-be dry-up only warns the Watch (flag), the next dries up and angers the Watch.
- polymorph keeps magic marker recharged=1 (zap.c poly_obj).
Left out: price of markers at shops (not checked); wishing for a marker's starting ink.
2026-12-26 rewritten for readers: cut from visible text: depth-matched ratio intervals and game counts, recording caveats, episode counts. Marker carried at end is 82% of 318 ascender dumplogs (data/rolegroups-summary.md; brief quotes about 83%), but writing seen in only 14 of 32 well-covered ascender games (44%); the two are not equated.. Heading ids unchanged.
2026-12-26 v2 rerun (native-size, dd; tty-only control in brackets): first scroll written, games recorded from the start: ascender median 9,900 -> 12,233 (tty 9,654; IQR 6,117 to 18,729; n 15 -> 23; Dlvl 6 -> 5, XL 9), near 8,055 -> 7,138 (n 22); the figure row uses the dd value, visible prose 12,200. Well-covered games with a marker write 14 of 32 / 16 of 63 -> 18 of 20 / 16 of 45: the old visible sentence 'writing shows up in only about 44% of ascender games' is dropped (it no longer holds; carried at end 82% is dumplog and unchanged). Depth-matched write_prompt ratio 3.17 (1.64-6.18) -> 3.75 (2.33-6.74), games 102 / 61; marker_dry 3.79 -> 4.38 (2.71-8.55), games 37 / 12; blank-scroll runs 17/6, 3.74 -> 22/9, 3.22 (1.37-10.97); marker-writing runs 32/8 (7.15, 2.9-19.4) -> 42/9, 7.50 (3.99-15.95) of 231 / 323 games. Write types shares are unchanged (enchant armor 30%, charging 15%, genocide 9% of 1,363 ascender writes). The timeline chart row (data/kitmile) was left alone.
-->

{{figure:marker}}

*Ascenders write about four times as much as near-ascenders at the same depth, and the first scroll comes near turn 12,000.*

I’d spend a second wish on a marker. Start saving blank paper before you find one.

### When it starts, and when it matters

Near-ascenders start writing just as early. Winners keep going. Look for a run of four or more scrolls in quick succession and you’re much more likely to find it in a winning game.

A marker is the most popular [second, third and fourth wish](#wishes-and-genocide).

### Enchant armor, charging and genocide

Charging turns up in the most winning games. [Enchant armor](#armor-and-enchantment) gets the most requests. A marker takes one recharge. You may be wearing seven pieces of armor.

{{field:ink}}

Save some ink for [gold detection on the planes](#finding-the-portals). It’s one of the cheapest scrolls you can write.

### Ink runs out: write the expensive one first

A marker starts with 30 to 99 charges. A scroll costs between half its base price and just under the full price, rolled at random:

| scroll | ink |
|---|---|
| magic mapping, gold detection | 4 to 7 |
| identify | 7 to 13 |
| enchant armor, enchant weapon, remove curse, charging | 8 to 15 |
| scare monster, teleportation | 10 to 19 |
| genocide | 15 to 29 |

Your marker has 12 charges. You can start enchant armor, but a roll of 13, 14 or 15 will cost you the paper and the last of the ink. The low number lets you start. The high number guarantees enough ink to finish.

**Keep 15 charges in reserve** if you’ll have to write your own scroll of charging. Use blessed paper with an uncursed marker. Read the scroll on the marker itself. It takes one recharge in its lifetime, so check the first number in the identified marker’s `(0:12)`. A 1 there means you’ve used your chance.

{{scene:marker-write}}

### You can write what you have only seen

You can write a scroll you have identified by its name. You can write one you have only seen by its label, the random title on the scroll, or by a name you gave the type with #name. If you have never seen the type, a Luck roll decides, and at Luck 0 it succeeds one time in 15 (one in five for a Wizard). A miss costs the scroll and the ink. So write the types you have seen by label, and #name a type once you have seen it. Never write by a guess.

An uncursed marker keeps the blessing on a blank scroll. Think twice before using blessed paper for [genocide](#wishes-and-genocide). Do you want to wipe out a whole class or just one species?

### Making blank paper

To make blank paper, dip expendable scrolls in water. One dip blanks the stack. Keep your useful scrolls dry and check the [fountain risks](#holy-water) first.

Blank a stack in one dip. Bless it in one more.

<!-- 2026-12-27 revision: New dip, request and equipment signals supersede the old grouped target counts. See data/field-notes.md. -->
