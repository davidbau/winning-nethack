# Ranged attacks in the early game: summary

Made by `tools/ranged_scan.py` (quadro; reads the rawN and ordinary raw message pieces and the combat scan's tty pieces) and
`tools/ranged_analyze.py` (this file and `data/ranged-summary.json`). Early game = XL under 9 and Dlvl under 10. Strong = ascenders
and near-ascenders, ordinary = the ordinary cohort, games of 1,000+ turns, capped accounts left out. Cells are pooled values with
90% intervals from resampling accounts; "not different" means the intervals overlap. Counts are lower bounds (partial recordings).

## Findings

- Strong players do not throw or fire more than ordinary players: 4.0 actions per 1,000 early turns against 3.9 (intervals 3.1 to 5.2
  and 3.3 to 4.6), 85% of games with any against 81%, 15% of attack actions in both. Missiles make 7% of early kills in both groups.
  The ranged habit belongs to the role: Ranger 14.5 per 1,000 turns, Rogue 9.9, Tourist 6.0, Caveman 4.8, Valkyrie 2.9, Wizard 1.6,
  and strong and ordinary players of the same role match.
- Primary early missile by role (section 4): Ranger arrows from a bow (80% of strong games use them 10+ times), Rogue daggers (71%),
  Tourist darts (63%), Samurai ya (40%), Caveman flint and rocks from the sling (44%), Valkyrie daggers (32%, 78% throw one),
  Wizard daggers (26% throw one, 6% heavily), Archeologist darts. Every multishot arrow line in the strong games (698) is a "You shoot" line:
  none is a "You throw", so no strong player volleyed arrows by hand.
- No missile is a strong-player signature. Daggers (41% of strong games, 42% of ordinary), darts (24% and 29%) and arrows (11% and 9%)
  are used alike. The one missile at 10% or more of strong games that is more common among them is the aklys (11% against 4%, 4%
  after matching the role mix), and the intervals overlap. Within one role the only clear gaps rest on 4 to 7 ordinary games:
  Caveman aklys, Monk darts, Knight daggers and darts.
- Strong players use missiles on monsters that are dangerous to hit: floating eyes are the most common missile kill after gnomes
  (133 early kills), and 19% of strong missile kills are floating eyes, jellies, cockatrices, gas spores or molds (18% for ordinary).
  Strong players kill one of these with a missile in 46% of games against 38% (intervals overlap).
- The aklys is rare and found, never issued: the 5.0 Caveman kit is club, sling, flint and rocks. 13% of strong games show an aklys
  (7 of 16 Caveman games, 13 of 96 Valkyrie), 6% wield it tethered ("tethered to right hand"), 7% throw it, and 6% see "The aklys
  returns to your hand!" 767 times plain and 207 times with a player-given name. It fails to return 10 times in about 980 returns and failures. Throws kill 140
  monsters in 18 strong accounts (floating eye 23, cockatrice 8, blue jelly 6, dwarf 6), against 7 in 4 ordinary accounts.
  Daggers are far commoner: 50% of strong games have a dagger line, 32% throw one, 15% throw 10+; darts 20%, 14%, 8%.
- Daggers: 95% of strong Valkyries and 86% of Rogues hold one in the early game and 78% and 86% throw one; the first throw comes at
  turn 307 (XL 1) for Rogues and turn 1,782 (XL 4) for Valkyries. A Valkyrie throws the dagger with another weapon in hand
  (30 of 32 throwers) and keeps 2 stacks (median); a Rogue keeps 5 stacks, the largest 11 daggers. Wizards find daggers
  (87% show a line) and throw them in 26% of games.
- The ranged habit does not predict getting through the early game. Within role, strong players with 3+ throws per 1,000 early turns
  reach XL 9 in the recording 3 points more often than the rest (interval -11 to +22), ordinary players 1 point (-10 to +10).
  The habit is selection by role (Ranger, Rogue, Tourist 74% to 90%; Healer, Knight, Wizard 8% to 16% in strong games).
- A polearm or grappling hook is applied in 4% of strong early games, 0% of ordinary (6 strong accounts); not different after
  matching the role mix. No hero throws a boulder (only a giant can); cream pies and potions are never thrown by strong players.

