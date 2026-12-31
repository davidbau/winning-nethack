## Prayer and Elbereth {#prayer-and-elbereth}

At 4 HP, `#pray` can save your life. Your god can protect you while you pray and leave you at full health. But what if it’s only turn 120?

### The first prayer works earlier than you think {#the-first-prayer-works-earlier-than-you-think}

**At 4 HP, the timer lets you pray. If you’re just Hungry, it’s too soon.** You start with a hidden prayer timeout of 300. Each turn knocks off one. Serious trouble lets you pray with 200 left, minor trouble with 100 left. So Weak qualifies around turn 100, Hungry around turn 200 and a healthy hero around turn 300.

A successful prayer resets the timer to about 350, but the roll is wide. Half the time it is under 350, and one time in four under 210, which already allows another prayer in serious trouble. One time in ten it is over 900, and one time in twenty over 1,200, which means a wait of a thousand turns. Because you cannot see the timer, do not count on praying twice in a thousand turns.

{{figure:prayer-timeout}}
*The thick black line is your first 300 turns. After a prayer that works, the timeout jumps to a random value and starts falling again. The numbers beside the middle line count turns after the prayer: when serious trouble, minor trouble and nothing at all each become safe to pray for. While the line is above your level of trouble, the prayer is too soon.*

<!-- 2026-12-31 prayer-timeout figure (tools/brief_fig_21.py): can_pray cutoffs 200/100/0 (pray.c:2151), start 300 (u_init.c:1005), one a turn (allmain.c:276), reset rnz(350) (pray.c:1356) with rne(4) capped at 5 below XL 15 (rnd.c); percentiles 138, 210, 350, 583, 886 computed exactly from the rnz definition, not simulated. Wish +rn1(100,50) (zap.c:6421), artifact gift rnz(300+50*artifacts) (pray.c:1819), too-soon prayer +rnz(250) and Luck -3 (pray.c:2319), angrygods sets at least rnz(300) (pray.c:780). -->

**Do not spend a prayer on Hungry alone.** Away from an altar, at zero Luck, you can pray on time and still go hungry. Weak counts as serious trouble, so the very same prayer can feed you. Eat if you can.

<!-- 2026-12-28 crowning: pray.c pleased() pat_on_head, rn2((Luck+6)>>1) cases 7 and 8 call gcrownu() if ualign.record >= PIOUS (20) and not already crowned; udemigod set in wizard.c wizdeadorgone(); both add rnz(1000) at pray.c:1357. 2026-12-28 reset timer: pray.c pleased() u.ublesscnt = rnz(350), plus rnz(1000) each for udemigod and uhand_of_elbereth; rnz percentiles simulated from rnd.c (5%: 99, 10%: 138, 25%: 210, 50%: 350, 75%: 583, 90%: 886, 95%: 1231, 99%: 1900; demigod sum median about 1,490).
-->
<!-- Mechanic check, 2026-12-27. NetHack 5.0.1, 08eef34d84.
pray.c in_trouble checks WEAK before HUNGRY. can_pray sets the timer cutoffs (200 major, 100 minor). In pleased, off an altar at Luck 0 the action roll is 1 or 2. Neither fixes a minor trouble. Low alignment can reduce it further. This concerns relief, separate from whether prayer is premature.
Cross-check: Companion 3b089ac, Divine Relations, lines 4599–4610. -->

Five HP or fewer counts as serious trouble. So does having at most a fifth of your maximum at levels 1–5, a sixth at 6–13, a seventh at 14–21, an eighth at 22–29 or a ninth at 30. For this calculation, count at most 15 maximum HP per experience level.

<!-- 2026-12-29 data/ybccheck-items.md: lycanthropy cured by prayer in 12 ascender, 10 near and 18 ordinary games; prayers within 500 turns of a previous prayer: ordinary 38 with 10 bad (26%), ascenders 0 of 28, near-ascenders 1 of 23; pray.c angrygods ('Thou art arrogant', 'relearn thy lessons'). -->
After a successful prayer, allow about 1,000 turns before the next. That includes a prayer to cure lycanthropy, the affliction that can turn you into a werecreature. Ordinary players who prayed again within 500 turns were punished one time in four; strong players almost never did it. Bad Luck or an angry god can spoil even a well-timed prayer. In Gehennom your god can’t help you.

Your alignment is lawful, neutral or chaotic. Your *alignment record* is a score for how well you’ve lived up to it. Cavemen, Priests, Tourists, Valkyries and Wizards start at 0. At 0 with ordinary Luck, even a timely prayer in serious trouble has only an even chance of help. Kill hostile monsters while you’re healthy to build up your record.

Two events lengthen every later wait by a typical 1,000 turns or more. One is killing the Wizard of Yendor, which makes you a demigod. The other is being crowned. Your god may crown you when a prayer has fixed all your troubles, your Luck is 10 or higher and your alignment record is at least 20: about one such prayer in eight at Luck 10, and two in nine at Luck 12 or more. It happens only once, and you get see invisible, fire, cold, shock, sleep and poison resistance in return, plus a gift that depends on your role. A lawful gets Excalibur if you wield a long sword, a neutral gets the Vorpal Blade and a chaotic gets Stormbringer. A Wizard instead gets a spellbook of finger of death, and a Monk a spellbook of restore ability. The crown itself is a prize, but afterward expect to wait much longer between emergency prayers.

### Engrave Elbereth, check it, and never attack from it {#attacking-from-elbereth-erases-it}

Write **Elbereth** on the floor and stand on it. Most monsters that come within reach turn and flee. That gives you time to drink a potion or slip away.

Press `E`, then `-` for your fingers. Type `Elbereth` and check the floor with `:`. About one dust inscription in four comes out wrong. Even a perfect *Elbereth* will not work if you’ve added it to an old message. Give it a square of its own. If you stay put, check again. You can scuff the letters just by standing there.

<!-- Mechanic check, 2026-12-27. NetHack 5.0.1, 08eef34d84.
cmd.c commands E and colon. engrave.c doengrave rolls 1/25 per non-space character in dust even unimpaired. Eight letters give a 27.9% chance of at least one reroll, slightly less of a wrong spelling since a replacement can match. monmove.c onscary calls sengr_at with strict matching. engrave.c compares the entire completed engraving ignoring case.
Cross-check: Companion 3b089ac, Engravings and Elbereth, lines 2706–2715 and 2815. -->

Humans, elves, minotaurs, shopkeepers, guards, unique monsters and blind or peaceful monsters ignore Elbereth, and it does nothing in Gehennom or on the planes. Attack a monster that fears the word, or a peaceful one, and you erase it. “You feel like a hypocrite” costs you up to 5 points of alignment. Strong players first engrave it around turn 1,100 to 1,200, mostly on Dlvl 1 to 10, as a way to stop for a breath.

{{scene:elbereth}}

<!-- 2026-12-31 Reader pass, NetHack 5.0: pray.c dopray, fix_worst_trouble, pleased. monmove.c onscary and distfleeck. Adjacent monsters flee. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: mon.c setmangry. Peaceful targets count too, penalty randomized at low alignment. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: invent.c HANDS_SYM, engrave.c doengrave, allmain.c u_wipe_engr, were.c you_were. -->
