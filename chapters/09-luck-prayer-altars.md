## Luck, prayer and altars

<!-- audit
2026-12-25: all claims below re-read in the 5.0 source (pray.c, timeout.c, attrib.c, mon.c, do.c, sit.c, uhitm.c, dothrow.c, insight.c), not copied from the Companion. Carried over and re-checked:
- timeout.c nh_timeout: baseline Luck is +1 on a full moon, -1 on Friday the 13th, -4 after killing your quest leader, +1 for an Archeologist wearing a fedora. Luck moves one point toward baseline every 600 turns (300 with the Amulet or an angry god). A luckstone changes which direction may time out: stone_luck(FALSE) is blessed minus cursed. Blessed: good Luck stays, bad Luck recovers. Uncursed: both stay. Cursed: bad stays, good decays. [Companion audit 2026-09-27, confirmed.]
- attrib.c: u.uluck is clamped to +-10 (change_luck); a luckstone or luck artifact adds u.moreluck of +-3 (set_moreluck); Luck is the sum, so the range is -13..+13. Several luck items never exceed 3; a cursed one cancels the others. confers_luck(): any LUCKSTONE or an artifact with SPFX_LUCK (Heart of Ahriman, Tsurugi of Muramasa, Orb of Fate).
- Mines' End and the Sokoban prize luckstones are created "not-cursed" (minend-*.lua, sp_lev.c): uncursed, not blessed.
- Luck effects checked: to-hit adds sgn(Luck)*((|Luck|+2)/3) (uhitm.c find_roll_to_hit); rnl() shifts by Luck/3 for ranges up to 15 and by Luck for larger ones, and is used by about 40 call sites (untrapping, lock work, #force, thrown holy water, prayer action). [Companion audit 2026-07-30 removed enchant-scroll success, wand wresting and fountain wishes from the list of things Luck helps: those use plain rn2. Confirmed.]
- Luck losses: killing a peaceful -1 half the time and a pet -1 always (mon.c xkilled); "You murderer!" -2 (lawful/neutral killing an always-peaceful human or a pet) plus loss of telepathy; killing a co-aligned unicorn -5; killing the quest leader -20 immediately and +7 anger; breaking a mirror -2; Sokoban cheats -1 each (sokoban_guilt); cannibalism -2..-5 (eat.c); breaking an egg you laid -1 each (max -5). No Sokoban-stairs penalty exists. [Companion audit 2026-05-19.]
- Gems to unicorns: identified real gem to a co-aligned unicorn +5, cross-aligned -3..+3; a gem type you have merely named +2 (co-aligned) or -1..+1; unknown +1 or -1..+1 (dothrow.c gem_accept). The has_oname/oc_uname branch means naming the gem type is enough. Glass never changes Luck.
- Companion audit 2026-05-19 "ID gems for shopkeeper +1 is fabricated": confirmed, nothing in shk.c touches Luck.
-->

<!-- audit
2026-12-25 (prayer and sacrifice, pray.c re-read):
- can_pray: p_type 0 "too soon" when ublesscnt > 200 (major trouble), > 100 (minor), > 0 (none); p_type 1 "too naughty" when Luck < 0 (the total, with the luckstone's 3), god angry, or alignment < 0. Timeout starts at 300 (u_init.c) and falls 1 a turn (allmain.c). [Companion audit 2026-12-03, confirmed.]
- On an altar of a different, non-opposite alignment the alignment test uses record/2; on the opposite one it uses -record (can_pray). A p_type 2 prayer reaches pleased(), which prints "well-pleased", does adjalign(-1) and returns before the timeout is reset or any trouble is fixed.
- pleased(): off an altar action = rn1(Luck+2,1) capped at 3; below alignment 4 action is 1 if record > 0, else 1 or 0 by rnl(2). Case 1 fixes the worst major trouble, case 2 all major troubles, case 3 also the worst trouble (so a minor one if no major remains). Minor troubles are therefore never fixed at Luck 0 off an altar. Timeout after success is rnz(350). [Companion audits 2026-12-03, confirmed.]
- in_trouble() lists, critically_low_hp() thresholds (maximum capped at 15*XL; divisors 5,6,7,8,9 by rank): confirmed. Hungry is minor, Weak major.
- angrygods maxanger = 3*ugangr + (-Luck/3 if Luck > 0 or alignment >= 4, else -Luck), clamped 1..15; rn2(maxanger): 0-1 "displeased", 2-3 lose Wis and a level, 4-5 curse items, 6 punishment, 7-8 minion, higher: lightning and disintegration. Every call first sets u.ublessed = 0. A first too-soon prayer sets Luck -3 and anger +1 before this roll. [Companion audit 2026-12-03, confirmed; the outcome odds are new.]
- Prayer in Gehennom: "can't help you", angrygods unless rnl(record) is 0. Undead form with a lawful god (always) or neutral (1 in 10): p_type -1, rehumanize and rnd(20) damage. The Companion says "kills you": it does not, it injures.
- "shimmering light" and u.uinvulnerable only when p_type == 3 (dopray); nomul(-3) makes the prayer last 3 turns.
- Enlightenment: "You can/cannot safely pray" is printed only by magic enlightenment (wand, potion, end of game, wizard and explore modes); the ^X attributes screen in a normal game is basic only (insight.c doattributes).
- zap.c makewish: every wish ends with u.ublesscnt += rn1(100,50) ("the gods take notice").
- Sacrifice (pray.c dosacrifice, sacrifice_value, eval_offering): value = difficulty+1 if killed within 50 turns (acid blob exempt); anger falls by value*3/24 (chaotic *2/24); negative alignment gains the value; otherwise timeout falls by value*300/24 (chaotic 500/24); at timeout 0, not angry: artifact gift first (needs XL 3 and uluck >= 0, 1 in 6+2*gifts*existing artifacts), then Luck += value*10/48, capped so Luck never exceeds the value. Unicorn neither yours nor the altar's, on your co-aligned altar: +3 value, +5 alignment. Cannibalism exemption: Caveman role or orc race (eat.c CANNIBAL_ALLOWED). Gift cap: gift_value > value excluded unless it is the role's own artifact (artifact.c mk_artifact).
- Altar conversion (offer_different_alignment_altar): success when rn2(8+XL) > 5; Luck +1 or -1; minion needs rnl(XL) > 6 and a high alignment record (3/4 of the limit on success, 7/8 on failure); priest angry only on success. Negative alignment: you convert once (Luck -3, timeout +300), afterwards -5 Luck and +3 anger. [Companion audit 2026-12-03, confirmed with the corrected minion condition.]
- NAO cohort (17,558 games of 1,000+ turns): 45 "killed by the wrath of ..." deaths, 17 of them Valkyries (18.2% of games), median 2,728 turns.
-->

Luck is a hidden number that the game checks in prayer, in combat and in a few dozen small rolls. You can't see it, so you manage it by knowing what moves it. Prayer is the one place where bad Luck kills you, and a co-aligned altar is how you repair both.

### Luck is hidden, and a luckstone is the cure

Luck runs from -13 to +13. Every 600 turns it moves one point back toward its baseline, which is 0, or +1 on a full moon and -1 on Friday the 13th. The game reads the real date, so on those days you simply start with that Luck. Carrying the Amulet or having an angry god halves the interval to 300 turns.

Luck adds to your to-hit (+1 at Luck 1 to 3, +2 at 4 to 6, up to +5 at 13) and shifts a good many small rolls, such as untrapping and forcing locks. Negative Luck spoils wishes, and any negative value makes prayer unsafe. Nothing on the status line shows it. A potion or wand of enlightenment says "lucky", "very lucky" (5 or more) or "extremely lucky" (10 or more), with "un" in front if it is bad.

A luckstone adds 3 to Luck while it sits in your main inventory (not in a bag), and it changes what times out:

| Luckstone | Luck | Good Luck | Bad Luck |
|---|---|---|---|
| Blessed | +3 | stays | wears off |
| Uncursed | +3 | stays | stays |
| Cursed | -3 | wears off | stays |

Bless it. The stones at Mines' End and in Sokoban come uncursed, which also locks in any bad Luck you pick up by mistake, so dip yours in holy water. Never carry a cursed one: it holds you at -3 or worse and makes every prayer unsafe. The Heart of Ahriman, the Tsurugi of Muramasa and the Orb of Fate count as luckstones too. Several never add more than 3, and a cursed one cancels a blessed one.

A gray stone you haven't identified may be a loadstone. Kick it first. A luckstone, a touchstone or flint slides away; a loadstone only goes "Thump!". In the cohort 1,197 of 17,558 games (6.8%) picked up the Mines' End stone, and 296 of the 335 ascenders did.

### What costs Luck

Most of these feel harmless when you do them.

- Killing a peaceful: -1, half the time. Killing your pet: -1 every time, plus 15 points of alignment. A lawful or neutral hero who kills a peaceful human takes -2 more, loses telepathy, and is called a murderer.
- Killing a unicorn of your own alignment: -5.
- Breaking a mirror, by kicking, throwing or hitting with it: -2.
- Sokoban shortcuts (squeezing past a boulder, breaking one, reading earth): -1 each.
- Eating your own race: -2 to -5, and permanent aggravate monster. Cavemen and orcs are exempt.
- A prayer that is too soon: -3. Failing to convert an altar: -1.
- Breaking an egg you laid: -1 each, to -5.

Killing your quest leader is the worst by far: Luck drops 20 at once (it floors at -10), your god becomes very angry, and your baseline falls by 4 for the rest of the game. Never attack him, even when he turns you away.

### What gives Luck

Unicorns are the strongest source. Throw a real gem at a unicorn of your alignment: +5 if you have identified that kind of gem, +2 if you have only named the type (`#name` anything), +1 if you know nothing. A unicorn of another alignment gives a random result from -3 to +3, so don't. Glass changes nothing either way, which makes it a safe present for a unicorn you want gone. The unicorn keeps the gem, turns peaceful and leaves.

Sacrifice is the other source, but only once your prayer timeout is zero, and it never lifts Luck above the value of the offering. That limit makes it a late-game tool (details below).

### What prayer fixes

Prayer is free healing that works with the monster still adjacent. Your god fixes the worst trouble you have. These are the major ones:

- stoning, sliming, strangulation, lava, illness
- Weak or Fainting from hunger
- standing in a stinking cloud
- low hit points: 5 or fewer, or at most 1/5 of your maximum at XL 1 to 5, 1/6 at XL 6 to 13, 1/7 at XL 14 to 21, then 1/8 and 1/9 (the maximum is counted as at most 15 per level)
- lycanthropy, being Overtaxed with Strength drained by more than 3, stuck in a wall, cursed levitation, a cursed two-hander welded to you, a cursed blindfold

Everything else is minor: plain Hungry, blindness, stun, confusion, hallucination, wounded legs, drained attributes, fumble gear, cursed worn items, being punished.

With Luck 0 off an altar the god picks a number from 1 to 2. On a 1 he fixes your worst major trouble. On a 2 he fixes all of them. A minor trouble gets fixed only on a 3, which needs Luck 1 or more, so at Luck 0 a prayer for minor trouble alone fixes nothing and still uses up your prayer. Alignment matters too: below 4 you get at most the worst major trouble, and at 0 or below the god helps only about half the time. Cavemen, Priests, Tourists, Valkyries and Wizards start at exactly 0, so kill some hostile monsters before your first emergency.

If nothing is wrong and your alignment is 14 or higher, the god may do you a favor instead: mend or bless your weapon, uncurse your pack, grant telepathy, speed or stealth, or at 20 crown you.

### Four things make prayer unsafe

Prayer works when none of these is true:

1. **Luck is below zero.** That includes the -1 of Friday the 13th and the -3 of a cursed luckstone. The luckstone's +3 counts, so a blessed one makes a bad day safe.
2. **Your god is angry.** Too-soon prayers cause it, and so do same-race sacrifices and killing quest guardians. It never wears off. Only sacrifice at a co-aligned altar reduces it.
3. **Alignment is below zero.** Apply a stethoscope to yourself: "nominally" is exactly zero, "insufficiently" is negative, anything else is fine.
4. **The timeout is too high.** It starts at 300 and falls by 1 a turn. The god listens at 200 or less when you are in major trouble, 100 or less for minor, 0 for none. So the first prayer is safe from turn 100 if you are in real trouble. After a successful prayer the timeout resets to a random number with a median of 350 and a long tail: under 890 nine times in ten, over 1,200 about once in twenty (below XL 15; above it the tail is longer).

How likely the timeout has dropped far enough, by turns since your last prayer:

| Turns since | Major trouble | Minor trouble | Nothing wrong |
|---|---|---|---|
| 100 | 44% | 22% | 5% |
| 300 | 66% | 55% | 44% |
| 500 | 87% | 77% | 66% |
| 1,000 | 95% | 93% | 92% |
| 1,500 | 98% | 98% | 98% |

Wait 1,000 turns when you can afford to and 500 when you can't. Two things push the timeout up that you might forget: every wish adds 50 to 149, and an artifact gift resets it to a fresh random number. Don't plan an emergency prayer right after either.

Gehennom is closed to you: your god "can't help", and usually gets angry at the attempt. An undead form is refused too (a lawful god always, a neutral one one time in ten) and you are torn out of it and hurt for up to 20 points.

### What a failed prayer costs

First, every failed prayer strips the divine protection you bought from priests, however mild the god's reply. Two thousand zorkmids of AC can go in one impatient prayer.

A first prayer that is merely too soon takes 3 Luck, makes your god angry, and rolls on the anger table. With decent alignment that is about a coin flip between "You feel that your god is displeased" and losing a level and a point of Wisdom. Below alignment 4, cursed items join the list. Every later prayer is now "too naughty" and rolls with a bigger number, which runs through lightning and disintegration. In the cohort, 45 of 17,558 games ended "killed by the wrath of" a god. 17 of them were Valkyries, who are 18% of the games. Their median death was on Dlvl 5 around turn 2,700, and 32 of the 45 died on Dlvl 6 or above. I can't say why Valkyries lead the list. They start at alignment 0, which is one candidate, and the sample is small.

### How to know without testing

The game shows you three of the four conditions:

- **Timeout:** offer a corpse at a co-aligned altar. "You have a hopeful feeling" means the timeout dropped but isn't zero. "A feeling of reconciliation" means zero. Otherwise count turns.
- **Alignment:** the stethoscope.
- **Luck and anger:** enlightenment, from a wand or a potion, says "You can safely pray" or "You cannot safely pray" in plain words and mentions an angry god. The attributes screen in an ordinary game does not.

A safe prayer shows "You are surrounded by a shimmering light" when it begins, and you can't leave once it has. If you don't see the light, you have already lost.

{{figure:prayer-safe}}
*The whole decision. The last box depends on how bad your trouble is.*

### A cross-aligned altar helps with nothing

Use another god's altar to test curses and for nothing else. If your alignment is the opposite of the altar's (lawful against chaotic), your alignment is counted backwards, so the prayer is "too naughty". On an altar one step away from yours (a neutral hero at a lawful altar) it is counted at half, and a prayer that would otherwise be safe achieves nothing: the altar's god is "well-pleased", fixes nothing, costs you a point of alignment, and leaves your timeout alone. An unsafe prayer there is unsafe in the usual way.

### Sacrifice

Use `#offer` on a fresh corpse at a co-aligned altar. Fresh means killed in the last 50 turns (an acid blob never spoils). The value is the monster's difficulty plus 1: a soldier ant is 8, a troll 10, an ettin 14, a minotaur 18. Pick up a cockatrice corpse only with gloves. Your own race, a former pet, and a unicorn of the altar's alignment are all forbidden, and the first costs a non-chaotic hero 5 Luck and a lot of trouble. A unicorn that matches neither your alignment nor the altar's, offered on your own altar, is worth three extra value points and +5 alignment, so keep the hostile ones.

What the offering does depends on your state, in this order:

1. **God angry:** anger falls by value times 3 divided by 24, rounded down (times 2 for a chaotic). A troll takes one point off. "A feeling of inadequacy" means the offering was too small. When the anger is gone entirely, negative Luck returns to 0.
2. **Alignment negative:** the value is added to it.
3. **Timeout above zero:** it drops by about 12 per value point (20 for a chaotic): a troll takes off about 125. This is why you sacrifice early.
4. **Everything in order:** a chance of an artifact, then Luck.

The gift needs XL 3 and Luck 0 or more. The chance is 1 in 6 for the first, then 1 in (6 + twice your gifts times the artifacts in the game), so it thins out. A role with its own artifact gets that one first, whatever the offering; otherwise the corpse's value caps what can appear. A gift resets your timeout.

If no gift comes, Luck goes up by the value times 10 divided by 48, never past the value: +1 for values 5 to 9, +2 for 10 to 14, +3 for 15 to 19, +4 for 20 to 23, +5 for 24. A kobold never helps. A single big kill does.

### Converting an altar

Offering on an altar of another alignment tries to convert it. The chance is (XL + 2) in (XL + 8): one in three at XL 1, 54% at XL 5, two in three at XL 10, three in four at XL 15. Success gives +1 Luck and the altar becomes yours. Failure costs 1 Luck. Converting an altar in a temple turns the priest hostile, and temple priests hit hard. At XL 8 and above with excellent alignment, either result can bring a minion of the god you displaced.

If your alignment is negative the altar converts you instead, once: Luck -3, timeout +300, and you serve a god you did not choose. Later tries just cost Luck and anger. You never need to convert an altar to learn curses: any altar flashes amber for blessed and black for cursed, and shows nothing for uncursed.

### A routine that keeps the button working

Treat prayer as one emergency heal every thousand turns, and play as if you don't have it for the turns after you use it.

- In the first 100 turns you can't use it at all. Fight hostile things in that stretch so your alignment is above 3 when you need it.
- Don't spend it on Hungry. Eat, or wait for Weak. A hunger prayer in the middle of a fight leaves you with no answer to the soldier ants twenty turns later.
- When hit points hit the line (1/6 or 1/7 of your maximum in the middle game), decide in that turn: prayer if the timeout is likely fine, otherwise stairs or Elbereth. A prayer you hesitate over is one you make at 2 hit points.
- Before you drop into the Valley of the Dead, remember that prayer ends there. Everything below the Castle needs another way to heal: potions, a unicorn horn, spells, and an escape item. The last safe prayer is on the Castle's level.
- If you found a co-aligned altar, bring corpses of anything tough to it. Sacrificing is how you find out the timeout is zero, and a troll corpse takes 125 turns off a bad one.

### Mistakes that cost a prayer

- Praying while Hungry. Hungry is minor, so at Luck 0 nothing is fixed and the prayer is spent. Wait for Weak, or eat.
- Reading "hopeful feeling" as "safe". Only "reconciliation" means zero.
- Praying with a cursed luckstone you never tested, or on Friday the 13th without a blessed one.
- Praying again because the first one "did nothing". It did something: it reset the timeout.
- Praying after a wish. The wish added up to 149 turns.
