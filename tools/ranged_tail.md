## Caveats

- Coverage: of 463 strong games only 210 have 300+ recorded early turns (ascender recordings are weighted to late play); ordinary
  243 of 279. Per-role cells hold 8 to 41 strong games and 3 to 68 ordinary games, so role intervals are wide; Ranger n=10, Caveman n=9.
- The game prints "You throw N daggers." only for a multishot; a single throw at nothing prints nothing. Actions are counted from
  the prompts ("What do you want to throw?", "What do you want to fire?") and from a direction prompt followed by a missile line, so a
  quivered single shot that misses everything is not seen.
- The object of a throw is named in the text for 80% of dagger actions, 84% of dart, 97% of arrow, 84% of aklys ("The dagger hits the
  jackal.", "You throw 2 daggers."). A kill by one missile prints only "You kill the X!", so the rest take the next weapon pickup line
  within 40 turns or the last missile named. The first Valkyrie dagger throws are mostly resolved this way.
- The ordinary cohort is games of 5,000+ turns, so ordinary players are already people who got through the early game: "lasting 5,000
  turns" cannot be compared, and the XL 9 and Dlvl 10 shares are limited by recordings that end early.
- "Ranged share of combat decisions" counts only screens with an episode monster adjacent (combat_lib), so shooting from range is
  not in it; use the share of attack actions (throws over throws plus melee lines) instead. The decision and combat_lib kill
  rows use tty pieces only (the combat scan's); every other row uses tty and curses pieces.
- One account makes a large share of some aklys rows ("Prowler": 46 of the 140 aklys kills); the interval resampling counts
  accounts, and accounts are listed next to the counts.
- Wielding is read from inventory lines ("(weapon in right hand)", "(tethered to right hand)") that the game prints when an item is
  picked up, wielded, or merged; the starting weapon is assumed (Ranger dagger; Tourist and Monk none; the rest not a dagger).
- "Where do you want to hit?" is printed for a polearm and for a grappling hook. Aklys lines also match monsters' aklys messages;
  only "returns to your hand" lines (hero's) and the inventory lines count in the aklys rows.
- The brief expected a Caveman to start with an aklys; in 5.0 the Caveman kit has none.

## Source checks (nethack-c/upstream)

| fact | file:line |
|---|---|
| "You shoot N arrows." / "You throw N daggers." printed only when multishot > 1 or a count was given; "shoot" iff ammo_and_launcher | src/dothrow.c:243-246 |
| an aklys returns only when wielded as primary (AutoReturn: W_WEP and AKLYS, Mjollnir for a Valkyrie, or a boomerang) | src/dothrow.c:30-35, 1564 |
| "The aklys returns to your hand!" (rn2(100) and, unimpaired, rn2(100) again: 98% of throws); lands at your feet or hits your arm when impaired or 1% of throws; "The aklys fails to return!" 1% | src/dothrow.c:1710-1748, 1770 |
| thrown at the ceiling: "The aklys hits the ceiling and returns to your hand!" | src/dothrow.c:1585 |
| a wielded aklys is shown "(tethered to right hand)", other weapons "(weapon in right hand)"; a quivered non-ammo weapon "(at the ready)", ammo "(in quiver)" | src/objnam.c:1590-1594, 1627-1645 |
| stack merge on pickup prints "(N in total)" | src/invent.c:2886 |
| aklys unidentified name is "thonged club" | include/objects.h:381-383 |
| Caveman kit: club, sling, flint, rocks, leather armor (no aklys) | src/u_init.c:68-75 |
| Valkyrie kit: +1 spear, dagger, small shield; Ranger: dagger, bow, arrows; Rogue: daggers 6-15; Samurai: ya and yumi; Tourist: darts | src/u_init.c:160-166, 124-130, 133, 142-146, 150-151 |
| the first weapon of a kit is wielded | src/u_init.c:1290-1291 |
| "Where do you want to hit?" for a polearm and a grappling hook | src/apply.c:3275, 3454, 3754 |
| a boulder can be thrown only by a creature that throws rocks | src/dothrow.c:128, 344 |
| a throw prompt: getobj("throw", ...) ; fire: doquiver_core("fire") | src/dothrow.c:371, 550 |

## Candidate book sentences

- Strong players do not throw more than ordinary players: 15% of their attacks are throws or shots, the same as everyone else's,
  and the number depends on the role (Rangers 14 per 1,000 turns, Wizards under 2).
- No missile marks a strong player: daggers, darts and arrows are used by strong and ordinary players alike, and the differences
  that remain are a few percent in games with an aklys.
- Missiles are for the monsters you cannot touch: floating eyes are the commonest missile kill after gnomes, and 19% of a strong
  player's missile kills are floating eyes, jellies, cockatrices, gas spores and molds.
- The aklys is never in the starting kit, 13% of strong games find one, and a wielded aklys comes back to the hand on 98 throws in 100.
