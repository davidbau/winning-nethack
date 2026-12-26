## Altars

<!-- audit
2026-12-26 data: data/altar-summary.md (first offerings, streaks, gifts), data/altar2-summary.md and data/altar2-analysis.json (altar classes, heavy altars, conversion attempts and denominators), data/pipelines-summary.md (altar sacrifice episodes), data/events-progression.md (gift timing on 383 dumplogs).
2026-12-26 caveats carried into the text: recordings are partial, so every count is a floor. Offering detector spot-checked on replayed screens (12 of 12, data/altar-spotcheck.txt, data/altar-summary.md). ALTAR IDENTITIES ARE NOT YET SPOT-CHECKED: the class of each altar (Minetown temple, main altar, main temple, quest) comes from the dumplog dungeon overview, an Izchak cue and the status line, and offerings with no dumplog (343 ascender, 689 near-ascender) stay "unresolved". The alignment label at offering time was visible in only 3 of 12 spot-checked frames. The Dlvl 15 to 21 temples are the least certain rows.
2026-12-26 C source (nethack-c/upstream/src), all re-read for this chapter:
- pray.c offer_different_alignment_altar: success is rn2(8 + XL) > 5, so (XL+2) in (XL+8); success Luck +1, failure Luck -1; the corpse is consumed either way; a minion can come only if rnl(XL) > 6 and the alignment record is high (3/4 of the limit on success, 7/8 on failure); on success a priest who is not co-aligned with the hero is angered (angry_priest). The altar glows white (lawful), black (chaotic) or gray (neutral).
- priest.c angry_priest: when the altar was converted the priest stops being tied to the shrine and roams as a minion. priest.c intemple: "forbidding feeling" if there is no shrine, the priest is not co-aligned, or the alignment record is at or below the sinned limit; "sense of peace" otherwise.
- do.c doaltarobj: a dropped item flashes amber if blessed, black if cursed, otherwise "lands on the altar"; any altar, not when blind; coins have their BUC cleared.
- pray.c bestow_artifact: needs XL above 2 and Luck 0 or more, then 1 in (6 + 2 x gifts x artifacts in existence); sets the prayer timeout to rnz(300 + 50 x artifacts). dosacrifice: confused or stunned heroes cannot sacrifice; only corpses and amulets do anything.
- pray.c eval_offering, offer_corpse, sacrifice_value: value is monster difficulty + 1 if killed within 50 turns; angry god first, then alignment, then timeout (value x 300 / 24, 500 for chaotics), then at timeout 0 the gift, then Luck up by value x 10 / 48 capped at the value; a hopeful or reconciliation feeling and +1 Luck when Luck was negative.
- pray.c water_prayer and can_pray: see the holy water chapter.
2026-12-26 (second pass) rechecked after review: pray.c offer_different_alignment_altar read again. A NEGATIVE alignment record (ugod_is_angry) takes the other branch: the first time (alignment base unchanged) it converts the HERO (Luck -3, prayer timeout +300); if the hero has already converted once, or the altar is Moloch's in Gehennom, it rejects (anger +3, alignment -5, Wis -2, Luck -5, angrygods). A non-negative record gets the altar-conversion rite. quest.c is_pure: a changed alignment base gives purity -1, so the Quest leader refuses for good (ch15). Minion: rnl(XL) > 6 needs XL 8 or more; also record above 3/4 (success) or 7/8 (failure) of ALIGNLIM (10 + turn/200). pray.c sacrifice_your_race, offer_corpse (pet: alignment -3, permanent aggravate), eval_offering (unicorn of the altar's alignment: Wis -1, god upset) read for the offering warnings. do.c drop and D read for the BUC test. Numbers rechecked against data/altar2-analysis.json: 60 and 101 heavy altars, 35 of 93 and 11 of 71 (ascenders), 25 of 67 and 18 of 108 (near-ascenders) camping at main-dungeon and Mines altars, max offerings 70 (placed), 240 (unplaced), 283 (near-ascender plain altar), conversions 18 games, 30 tries, 10 games succeeded, 15 of 28 clear tries, median turn 8,009, XL 8; 0 hero conversions found; 0 priest attacks after 5 ascender and 4 near-ascender temple tries. The strip in ch00 uses events-progression (17 games, turn 5,960, 22 of 50 tries): a different detector; the chapter keeps the altar2 counts and says so. Gift counts: altar2/altar-summary 277 of 312 (89%), first at turn 12,815; ch00 uses the dumplog stage 13,100 (92%, 383 games). early-summary.md: holy-altar use in turns 5,000 to 10,000 is 24 times as frequent for ascenders (interval 2.2 to 132, account-resampled) but rests on 156 against 47 events; not used in the text beyond the first-offering line.
LEFT OUT as unverified: (1) whether priests turn hostile after the 6 recorded temple conversions: the detector found no priest attack, but I cannot tell if it could (TODO-data below); (2) any reading of "kill within 5 turns" as "killed at the altar": the data only say a kill preceded the offering by 5 turns or less, and the summary does not say whether the share is per streak or per offering (I wrote per streak); (3) heavy-altar rates by role.
-->

{{figure:altars-heavy}}

*Ascenders camp at one altar for a dozen offerings, usually a plain altar they return to late, sometimes Minetown's early. About one in nine ever tries to convert one; the tries succeed about as often as the formula allows.*

Altars are where ascenders turn fresh kills into Luck, artifacts and holy water. Half the games that offer at all settle at one altar and stay. Converting an altar is rarer than the advice suggests, and nothing in the data says it separates the winners.

Placement of altars comes from the dumplog's dungeon overview and message cues, and has not been checked frame by frame. "Unplaced" below means no overview was recorded to say where the offering was made.

### Who offers, and when

The recordings show offerings in at least 103 of 334 ascender games and 153 of 460 near-ascender games. In games recorded from the start, the first offering comes at median turn 7,200 for ascenders (Dlvl 4, XL 5; 61 of 142 games) and 6,000 for near-ascenders (Dlvl 5, XL 6; 98 of 207): early and cheap, though ascenders start about 1,200 turns later.

A single visit is short. Offerings at one altar with gaps under 200 turns make a streak: the median streak is 2 offerings, a quarter reach 4, one in twelve reaches 10 (464 ascender streaks in 103 games). In 50% of ascender streaks, and 59% of near-ascender ones, a kill came within 5 turns of the offering: usually a fresh kill.

### Camps: where the long runs happen

Half the offering games (49 of 103 for ascenders, 75 of 153 for near-ascenders) include an altar with 4 or more offerings, and 31 ascender games have one with 10 or more. The most offerings at one altar over a whole game is 70 at a placed altar; one unplaced altar has 240, and a near-ascender's plain altar has 283. (That counts the whole game; a single visit is much shorter.) The 60 heavy ascender altars:

| Where | Altars | Median offerings | First offering, median turn (XL) |
|---|---|---|---|
| Plain altar in the main dungeon | 40 | 12.5 | 22,300 (XL 10 to 11) |
| Minetown temple | 11 | 12 | 6,000 (XL 7) |
| Temple in the main dungeon, Dlvl 15 to 21 | 4 | 14.5 | 56,900 (XL 23) |
| Unplaced | 5 | 17 | 24,600 (XL 13) |

Near-ascenders have 101 heavy altars: 35 plain, 18 in Minetown, 2 main temples, 41 unplaced and 5 in the Quest or ambiguous. Their Minetown camps start earlier (median first offering at turn 3,900, XL 6 to 7) and are smaller (median 7 offerings).

Most heavy camps are not in Minetown. Of the 93 ascender games that saw a main-dungeon altar, 35 (38%) camped at one; of the 71 that saw an altar or temple in the Mines, 11 (15%) did. Near-ascenders show the same lean: 25 of 67 (37%) against 18 of 108 (17%). A Minetown camp lasts about 3,800 turns for a dozen offerings. The plain altars look like return trips: 18 of the 40 sit on Dlvl 1 to 5, yet the median first offering at them is turn 22,300. The data do not say why they return, and nothing links camping at either place to winning.

### What it pays

The payoff we can see is gifts. Among ascender games with a dumplog and recorded offerings, 277 of 312 (89%) were given at least one artifact by sacrifice, 2.2 on average, the first at median turn 12,800 (the timeline strip's 13,100 and 92% come from all 383 dumplogs). Near-ascenders: 207 of 250 (83%), 1.9, turn 9,400. Ascenders are later and collect more; the two groups are not compared at equal depth.

### Sacrificing well

The corpse must be fresh, killed in the last 50 turns, and the altar must be yours. You cannot offer while confused or stunned, and only corpses and amulets do anything. What a good offering does depends on your state, in this order: it softens an angry god; with a negative alignment record it partly absolves you; it lowers a running prayer timeout (the value of the kill times 300 divided by 24, or times 500 divided by 24 for chaotic heroes: about 12 turns per point of difficulty, about 21 for chaotics); and only when the timeout is zero does it do the part ascenders camp for. Then there is a chance of an artifact gift: one in six for the first, if you are XL 3 or better with Luck 0 or more, and rarer for each later one. A gift puts the timeout back up. If no gift comes, Luck rises with the value of the kill, never past the value itself, so a kobold does nothing and a troll something.

A negative Luck is repaired by the same offerings, one point at a time while the timeout runs down. This is why a hero with bad Luck sacrifices before praying. The same timeout gates praying for [holy water](#holy-water): a gift or a prayer resets it.

Three offerings go wrong:

- Your own race (a human hero offering a human). A non-chaotic hero angers the god (anger +3, Luck -5, alignment -5) and ruins the altar; a chaotic hero is not punished and summons a demon.
- A former pet's corpse: "So this is how you repay loyalty?", alignment -3 and permanent aggravate monster.
- A unicorn of your own alignment on your own altar: an insult, Wisdom -1 and the god upset. A unicorn of another alignment on your altar is worth extra.

An old corpse does nothing. Farlook (`;`) an altar to read its alignment before you step on it.

### How conversion works

You offer a fresh corpse on the other god's altar. With a record of 0 or better, the chance of success is (XL + 2) in (XL + 8): 54% at XL 5, 62% at XL 8, 67% at XL 10, 73% at XL 14. Success is +1 Luck and the altar is yours. Failure is -1 Luck. The corpse is gone either way, so a failure costs a good kill. A high level and a record near its cap also raise the chance that the offering, successful or not, brings a hostile minion of the altar's god: it needs XL 8 or more, so higher levels make the try safer to win but not safer to survive.

In a temple the priest does not forgive it. When you convert an altar whose priest serves the other god, he turns hostile and becomes a roaming monster, and the protection you could have bought from him goes with him. Convert an altar in a temple only when you will never need that priest again.

On another god's altar with a negative alignment record the offering converts you, not the altar: Luck -3, 300 turns added to the prayer timeout, and a changed alignment closes the [Quest](#quest) for good. Do it a second time and the altar rejects you instead: Luck -5, alignment -5, Wisdom -2 and an angry god. Fix your alignment first by killing hostile monsters.

### Conversion in the data

A cross-aligned altar shows up in 162 of 322 recorded ascender games and 138 of 449 near-ascender games. Ascenders tried to convert one in 11% of those (90% interval 7 to 16%) and succeeded in 6%. Near-ascenders tried in 20% (12 to 27%) and succeeded in 14%. This count (18 ascender games, 30 tries) comes from the offering log; the timeline strip uses another count (17 games, turn 6,000, 22 of 50 tries). Both say early, XL 7 to 8, and a gamble.

Observed rates sit inside the range the formula allows, with wide margins. Ascenders: 15 of 28 clear tries, 54% (37 to 71%), against 57% expected for their experience levels. Near-ascenders: 29 of 44, 66% (50 to 79%), against 61%. Median ascender try: turn 8,000, Dlvl 5 to 6, XL 8. Twenty-five of 30 tries were at an altar outside a temple. No game shows the hero's own alignment changing, and no priest attacked after the five ascender and four near-ascender tries in a temple; both from the recordings, which are partial.

What ascenders do not do is convert for its own sake. They use the altar they find: a co-aligned one for sacrifice, any one for testing curses.

### Free information from any altar

Drop an item on any altar, of any god, and it tells you its curse state: amber flash for blessed, black for cursed, a plain "lands on the altar" for uncursed. It does not work blind. Dropping the whole pack with `D` takes one move and one pickup takes it all back: it is the only free curse test in the game.

Walking into a temple is a second test, on alignment. "You have a forbidding feeling" means the priest and shrine are not yours, or your alignment record is bad. "You experience a sense of peace" means the temple is yours and you are in good standing. Read it before you spend a corpse.

### What to do

Sacrifice wherever you have a co-aligned altar. Minetown's is early and convenient (ascenders who camped there started near turn 6,000 at XL 7), but most heavy camps are elsewhere and the data show no benefit to either. If the Minetown altar is not yours, find a co-aligned altar before you spend effort; do not convert the temple's altar unless you have given up on its priest.

If you do convert a free-standing altar, bring a spare corpse: a failed try costs the kill and a point of Luck, and success is two in three at XL 10.

Use every altar you pass to test the curse state of anything unknown: drop the pack, read the flashes, pick it up.

<!-- TODO-data: whether priests actually turned hostile after the 9 recorded temple conversion tries (5 ascender, 4 near-ascender); the detector found no priest hit, but replayed frames are needed to see whether it could. -->
<!-- TODO-data: altar identities (Minetown versus main temple versus plain altar) need a frame spot-check before the table above is final; 343 ascender and 689 near-ascender offerings have no dumplog and stay unplaced. -->
