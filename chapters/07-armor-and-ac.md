# Part Three: Building a Character

## Armor, AC and enchanting

<!-- audit
2026-12-25 (checked against NetHack-5.0 source):
- Enchant armor (read.c, seffect_enchant_armor): the piece evaporates when its enchantment s > 3 (> 5 for elven armor and a Wizard's cornuthaum) and rn2(s) != 0, so survival at +4 is 1/4, at +5 1/5. At +3 or below the scroll never destroys anything; the limit is a limit on reading, not on owning. This matches the Companion's thresholds ("above +3, above +5 for special armor"), but the Companion does not say that survival is 1/s, nor that a read AT +3 is safe.
- Amount gained (read.c): base (4 - spe)/2, +1 for elven/cornuthaum-Wizard, +1 if the armor is not magical (oc_magic), +1 if the scroll is blessed; result rnd(s). If s <= 0 the gain is 1 with chance 1/spe (only when spe > 0), else 0. Cursed scroll negates it.
- The "suddenly vibrates unexpectedly" warning prints only if the NEW enchantment exceeds the limit, always for special armor but with chance 1/7 for ordinary armor (read.c, end of seffect_enchant_armor). Silence is not safety.
- Dragon scales -> dragon scale mail merge requires s >= 0 after the roll (read.c): an uncursed or blessed scroll merges; blessed adds +1 and blesses the result; a cursed scroll does not. The merge check comes after the evaporation check; scales at +0 are not at risk.
- some_armor (do_wear.c): the scroll picks the cloak if you wear one, else the suit, else the shirt; then each of helmet, gloves, boots, shield in turn replaces that choice with chance 1/4 (always, if nothing was chosen yet). It is not a uniform pick.
- A non-cursed scroll also uncurses the piece it hits (read.c).
- Confused read: erodeproofs (non-cursed scroll) and repairs existing erosion; cursed removes proofing (read.c). Companion confirmed.
- Monster to-hit (mhitu.c, mattacku): tmp = AC_VALUE(u.uac) + 10 + monster level, hits if tmp > rnd(20 + attack index); AC_VALUE of a negative AC is -rnd(-AC). Damage (mhitu.c, hitmu): if u.uac < 0, damage -= rnd(-u.uac), minimum 1. Rays (zap.c, zap_hit): with chance 1 in 20 the roll is rnd(10) < ac; otherwise hit if 3 - rn2(20) < AC_VALUE(ac). AC is capped at +/-99 in 5.0 (do_wear.c, find_ac; it was +127/-128 earlier).
- Erosion reduces armor value by at most the item's base AC, never below it (hack.h ARM_BONUS); enchantment still counts.
- Dragon scale mail: AC 9, weight 40, material dragon hide (objects.h). Scales AC 3, weight 40. Plate mail AC 7, weight 450, iron. Dragon hide is below iron in the material list, so is_metallic is false and the casting penalty does not apply (objclass.h, spell.c:2191). Companion audit "DSM +3 vs mail +9" confirmed.
- Spellcasting (spell.c percent_success): metallic suit adds the role's armor penalty (halved under a robe; a robe over a non-metal suit SUBTRACTS the full penalty); any shield adds the role's shield penalty and one heavier than a small shield (weight > 30) quarters the final chance (halves for the role's special spell); metallic helmet +4, metallic gloves +6, metallic boots +2; Knights are exempt for clerical spells. Wizard: base 1, shield 3, armor 10 (role.c). Helm of brilliance is glass, not iron, so it is exempt. Companion audits (2026-05-18, 2026-07-30, 2026-12-05) agree.
- Monk: any body armor, dragon scale mail included, takes the role's armor penalty (20) off martial-arts to-hit (uhitm.c:397). Companion audit confirmed. 5.0 has no Monk AC bonus in find_ac; the unarmored bonus is to hit.
- Floor armor generation (mkobj.c:1085-1097): fumble boots, levitation boots, gauntlets of fumbling and helm of opposite alignment are cursed 9 times in 10; every other piece is cursed with -rne(3) enchantment 9/10 * 1/11 of the time, plus a further 5% from blessorcurse. Overall about 12% of ordinary armor is cursed.
- Rust trap (trap.c, trapeffect_rust_trap): five outcomes: head, left arm (shield, else two-hander, then gloves), right arm (weapon, then gloves), and two outcomes that hit the cloak, or the suit if there is no cloak, or the shirt. Iron rusts; iron and copper also corrode (objclass.h).
- Grease (trap.c, erode_obj, grease_protect): protects against rust and corrosion from water, rust monsters and acid; it does NOT protect against burning (erode_obj clears the grease check for fire), and each protection use has a 50% chance to wear the grease off. Blessed items also resist erosion 1 time in 4 at Luck 0 (rnl(4) == 0). Companion's "grease does not stop theft" confirmed in steal.c.
- Theft (steal.c, steal): worn armor and accessories count 5 each in the draw, other items 1. A nymph asked for body armor under a cloak takes the cloak; shirt under suit takes the suit. Curses do not stop a nymph; they only stop monkeys.
- Priest protection (priest.c:631-700): each chat draws a suggested donation of peak-XL times 150-250 (+40 per earlier cheapskate refusal); an offer of at least twice, less than three times, the suggested amount gives protection: the first purchase 2-4 AC, later ones +1 each while below 9 (above that, with chance 1/current value). Most older guides say 400 x XL; in 5.0 the prompt names the amount.
- MC: Companion audit (uhitm.c:87 and armor-table facts) taken as written: MC1 30%, MC2 60%, MC3 90%.
- Dragon scale drop rate (mon.c:597): one in three for a fresh kill, one in twenty for a revived dragon.
- Not verified and left out: whether crystal plate mail cracks from impacts in practice; exact fire-burn order of worn pieces.
-->

Armor decides how often monsters hit you, and below about -10 it decides mostly how hard they hit. Most of this chapter is arithmetic you can do at the keyboard, and a few rules that cost people their best item: when to stop reading enchant armor, why dragon scale mail beats everything else you can find, and which armor to leave on the floor.

### Read the scroll at +3, and then stop

The famous safe limit is +3. Here is what it means exactly. When you read a scroll of enchant armor, the game looks at the piece it picked. If that piece is already above +3, it evaporates unless a die roll of one in its enchantment level comes up. At +4 you keep the armor one time in four. At +5, one in five. At +3 or below nothing can go wrong. So the limit is on when you read, not on what you may own: a +3 piece can take one more scroll safely, and ends up at +4 or +5.

Elven armor, and a Wizard's cornuthaum, have a limit of +5 in place of +3. Those pieces, and only those, also warn you: after a scroll takes them above the limit, they "vibrate unexpectedly." Ordinary armor gives the warning one time in seven, so seeing nothing does not mean you are safe. Count the plusses yourself, because you will not get a reliable alarm.

How much a scroll adds depends on the armor.

| Armor now | Uncursed scroll | Blessed scroll |
|---|---|---|
| Plain armor at -1 or +0 | 1 to 3 | 1 to 4 |
| Plain armor at +1 or +2 | 1 to 2 | 1 to 3 |
| Plain armor at +3 | 1 | 1 to 2 |
| Magical armor at +0 | 1 to 2 | 1 to 3 |
| Magical armor at +1 or +2 | 1 | 1 to 2 |
| Magical armor at +3 | 1 in 3 chance of +1, else nothing | 1 |

"Magical" means anything with a power: a cloak of magic resistance, a shield of reflection, speed boots and dragon scale mail. They take less from each scroll. Elven armor gets one more point. The practical result: put your scrolls into plain, non-magical pieces first, and read blessed scrolls on magical ones. A cloak of magic resistance that is already +3 will eat two uncursed scrolls on average for each point.

Three more rules about the scroll.

**It picks the piece for you.** If you wear a cloak, the scroll goes to the cloak. With no cloak, it goes to the suit, and with no suit, to the shirt. Each of your helmet, gloves, boots and shield then has a one in four chance, in turn, of taking over. So to enchant your dragon scale mail you take off the cloak, and everything else you don't want hit, before you read. People forget this and waste a scroll on a +0 pair of low boots.

**An uncursed scroll also uncurses the piece it enchants.** A cursed -2 helmet becomes a plain -1 helmet that you can take off. If you wear a lot of unknown armor, this is the cheapest remove curse you will find.

**Read it confused to proof iron.** An uncursed scroll read while confused makes the piece rustproof, burnproof or corrosion-proof as appropriate and repairs old damage; it adds no enchantment, and so risks nothing. Use one on the iron suit or helmet you plan to wear all game. A cursed scroll read confused strips the protection.

Don't read one while wearing nothing: with no armor on, the scroll is wasted.

### What AC does and doesn't do

AC works against two separate rolls, and the second one is the surprise.

The first roll is whether a monster hits you. A monster hits if ten plus its level plus your AC beats a d20. When your AC is zero or positive, that number is exact. When it is negative, the game takes a random number from 1 up to your AC, in the other direction. So at AC -20 your AC for the purpose of that roll is anything from -1 to -20, evenly, and averages about -10.

The second roll is damage. Every hit that does damage is reduced by a random number from 1 up to your negative AC, and does at least 1. At AC -20, each hit loses 10 points on average.

Here is what those rules give, for the percentage of a monster's attacks that hit:

| Your AC | Level 3 | Level 8 | Level 13 | Level 20 |
|---|---|---|---|---|
| 10 | 100 | 100 | 100 | 100 |
| 0 | 60 | 85 | 100 | 100 |
| -10 | 32 | 57 | 82 | 99 |
| -20 | 16 | 34 | 57 | 84 |
| -30 | 11 | 23 | 38 | 62 |

Read across the bottom of the table. Against a level 20 monster, AC -20 still lets 84 attacks in 100 land, and AC -30 still lets 62 through. Medusa is level 20, and so are many things in Gehennom. You do not become untouchable. What a low AC gives you is two things: a big drop in hits from the many low-level monsters, and, against everything, a large cut in damage per hit. The cut is bigger than the table suggests, because damage reduction is applied on every hit that does land. At AC -20 a soldier ant's 2d4 bite does 1 damage almost every time, and a minotaur's 3d10 claw drops from about 16 to about 6.

Rays work a little differently. A wand, a spell or a breath weapon has to beat your AC on a d20 roll, with the same randomising for a negative AC. The result is that AC -20 lets a ray hit you about 30 times in 100, and AC -10 about 52. Those are still large chances to take a death ray. Armor does not replace reflection or magic resistance, whatever its number says.

There is a cap, at plus or minus 99, that you will never see.

One more fact about armor and damage: erosion lowers a piece's value by up to its base AC, never below it, and the enchantment still counts. A +3 plate mail that is "very rusty" (two levels) loses two of its seven points and keeps its +3. Rust hurts, but it does not undo your enchantments.

### Dragon scale mail beats the alternatives

Dragon scale mail gives 9 points of AC, more than plate mail's 7, at a weight of 40 against plate mail's 450. It is not metal, so wearing it does not hurt your spellcasting, which plate and mithril do. It never rusts. And it carries one defense: gray gives magic resistance, silver gives reflection, orange gives sleep resistance and free action, blue gives shock resistance and speed, black gives disintegration and drain resistance, green gives poison and sickness resistance, yellow gives acid and stoning resistance, white gives cold resistance and slow digestion, red gives fire resistance. Nothing else you can wear packs that much into one slot.

Scales, the thing dragons leave behind, have the same defense and only 3 points of AC, at the same weight. Wear the scales, then read a non-cursed scroll of enchant armor on them (with the cloak off): they merge into dragon scale mail at the same enchantment as before. A blessed scroll adds a point and blesses the result. A cursed scroll does nothing of the kind. A dragon drops scales one time in three when you kill it, and one in twenty if it was revived, so don't count on them: most dragon scale mail in the dungeon comes from a wish.

Which color? The two worth a wish or a dragon fight are gray and silver, and the choice is about which slot you want free.

- **Gray** gives magic resistance in the suit slot. That frees your cloak slot for a cloak of protection, whose magic cancellation is the best in the game (see below).
- **Silver** gives reflection in the suit slot. That frees your shield slot, and leaves the cloak slot to a cloak of magic resistance.

If you already have reflection from Sokoban's amulet or a shield, take gray. If you have a cloak of magic resistance and nothing to reflect with, take silver. For the other colors, a ring or an intrinsic can do the same job for less: fire, cold, shock, poison and sleep resistance all come off corpses, and free action and speed have other sources. Don't spend a dragon on orange or blue when a ring of free action is lying in a shop.

Two cautions. A Monk who wears any body armor, dragon scale mail included, loses 20 to hit with martial arts. The armor is not worth that to a Monk until very late, when AC matters more than accuracy. And dragon scale mail is magical, so it follows the lower row of the enchantment table: it needs more scrolls per point, and past +3 it evaporates like anything else.

### The other pieces, in the order I'd wear them

Take stock of the AC each slot offers at +0:

- **Body.** Dragon scale mail 9. Plate mail 7. Dwarvish mithril 6, elven mithril 5, and splint and banded mail 6. Chain mail 5, scale mail 4. Below that is ring mail and leather at 1 to 3.
- **Cloak.** 0 to 3. Cloak of protection 3, with 3 magic cancellation. Oilskin cloak 1 with 2. Robe 2 with 2. Cloak of magic resistance, displacement, invisibility, alchemy smock and the elven cloak 1 each.
- **Shield.** Shield of reflection 2. Large shield and the dwarvish roundshield 2. The rest 1. A shield rules out two-handed weapons.
- **Helmet.** Dwarvish iron helm 2. The rest 1. Helm of telepathy, caution and brilliance 1 and a power.
- **Gloves.** 1. Gauntlets of power set your Strength to 25; gauntlets of dexterity add their enchantment to Dexterity.
- **Boots.** Iron shoes and high boots 2. The rest 1, with powers on speed, water walking, jumping and elven boots.
- **Shirt.** 0 at +0, and not worth the trouble until you have enchantment to spare.

Total these for about the best you are likely to find and you get 19: dragon scale mail 9, cloak of protection 3, dwarvish helm 2, gloves 1, high boots 2, shield of reflection 2. That leaves you at AC -9. To reach -20 you need eleven more points, from enchantment, a ring of protection or a temple priest. The base values alone will not take you there.

The sensible order, if you are choosing what to enchant: the pieces you will keep until the end, which means the suit, the cloak, the helmet, the boots, the gloves and the shield you will wear all game. Don't spend a scroll on a +0 helmet you intend to replace.

Wear what you find, with two exceptions. **About one piece of floor armor in eight is cursed**, and the curse usually comes with a -1 to -3. That is a small price when your AC is 6 or worse, so put on ordinary body armor, helmets, shields and cloaks without testing them. But test boots, gloves and conical hats first: fumble boots, levitation boots, gauntlets of fumbling and the helm of opposite alignment are cursed nine times out of ten, and each is a disaster. Levitation boots you can't take off leave you floating, unable to go down stairs, with no way to pick up anything. An altar, or your pet's refusal to step on them, tells you what you need to know. If you have neither, leave unidentified boots and gloves behind until you do.

### Body armor and spellcasters

Metal body armor has a fixed price that depends on your role. For a Wizard it adds 10 to the penalty, and in a formula where the penalty comes off the top, it is like losing half your spell power and then ten points more. Here is a concrete case. A Wizard whose spell has a base chance of 70 percent casts it 88 percent of the time in cloth, and 31 percent of the time in plate mail. In dragon scale mail the Wizard is back to 88.

So the costs, for a caster:

- **A metal suit** pays the role's full armor penalty, halved if you wear a robe over it. Plate mail, mithril and chain mail all count. Mithril counts: it is metal in the game's eyes.
- **A robe over no metal at all** actually lowers the penalty, by the role's full armor amount. A Wizard who wears a robe and no metal armor casts better than one who wears nothing.
- **A metal helmet** costs 4, **metal gloves** 6, and **metal boots** 2. Leather, cloth and glass cost nothing. A helm of brilliance is glass, and it gives you Intelligence and Wisdom. Leather gloves, elven boots and an elven leather helm cost nothing.
- **Any shield** costs a flat amount (3 for a Wizard), and a shield heavier than a small shield cuts your chance to a quarter. A small shield and the two light resistance shields avoid the quartering and pay the flat cost.

The opinion: a Wizard should not wear metal body armor, ever. Wear dragon scale mail or crystal plate mail (glass), or nothing, and put the AC into cloak, robe, boots and enchantment. A Knight casting clerical spells pays no metal penalty at all.

### Magic cancellation matters more than it looks

Your worn armor gives you a magic cancellation number from 0 to 3, the highest among the pieces you wear. Whenever a monster's attack tries to do something more than damage (drain a level, poison you, paralyze, put you to sleep, slow you, turn you into a werewolf, give you a disease, slime you, teleport you) that number is the chance it fails: 0, 30, 60 or 90 percent. It does not stop gazes, breath, a cockatrice's touch or a mind flayer's tentacles.

The cloak of protection gives 3 by itself. Most other cloaks give 1; the oilskin cloak and robe give 2. An amulet of guarding adds 2. So the plan for the late game is a cloak of protection at 90%: the effects that kill you quietly stop happening nine times in ten. It is a separate defense from magic resistance, and you want both.

### Protection from a temple priest

If you find a temple with a peaceful priest, and you have gold, chat to him. In 5.0 the priest asks for a donation, and the prompt tells you the amount. He draws a figure of your highest experience level times a number from 150 to 250, and offers you two figures: the suggestion, and twice the suggestion. Offer twice the suggestion, or more but less than three times, and you get protection. The first purchase is worth two to four points, and each later one a point (while you are below 9). If you offer too little and still have gold, he calls you a cheapskate and raises the next figure by 40 per level.

At experience level 8 that means about 3,200 gold for the first purchase, which is why this works best in Minetown at XL 5 or 6. The old rule of 400 times your level is a good rule of thumb for the average draw. The first purchase is the best price in the game: two to four AC for the gold you probably spent on nothing.

### Rust, fire and theft

Know what each of these can reach.

**Rust** attacks iron only: plate mail, chain mail, helmets and iron shoes. Iron also corrodes. Mithril, dragon hide, leather, cloth and glass pieces are safe from both. Water rusts your iron: a fountain dip, a pool you crawl out of, and a rust trap, which hits your head, a shield or gloves, your weapon, or with three chances in five your cloak first, then your suit if you wear no cloak. So a cloak over an iron suit absorbs most trap hits, and the cloak doesn't rust.

**Fire** burns cloth, leather and wood: your cloak, robe, shirt, leather gloves and boots. Grease won't stop it.

**Grease** works against rust and corrosion, from water, rust monsters and acid, and it doesn't last: each time it blocks something there is a coin-flip chance it wears off. It is worth putting on iron armor before a swim, and not worth much more.

**Proofing** is better. Blessed armor resists erosion one time in four by itself, and a confused read of enchant armor (above) makes the damage permanent-proof. Do that to your iron suit once and forget it.

**Nymphs and theft.** A nymph picks what to steal at random, but your worn armor and accessories count five times as much as anything in your pack. If you wear body armor under a cloak she takes the cloak, and she takes a shirt only after the suit. A curse on the item does not protect it; a curse stops only animals like monkeys. So the cloak is the piece that gets lost most: if it is your cloak of magic resistance, you lose your magic resistance at the worst moment. Kill nymphs from a distance, with a thrown or fired weapon or a wand. Never melee one while wearing something you can't spare: she teleports away with the item.

### What AC to have, and when

Humans who ascend take a long time to get to low AC. The figures in this paragraph come from the NAO calibration records of 89 ascended games, sampled from recordings (so they are sparse, and mix every role: read them as a shape, not a measurement). At game turns 5,000 to 10,000, human ascenders are on about Dlvl 6, experience level 7, at AC 1. At 10,000 to 15,000: Dlvl 6, level 9, AC 1. At 15,000 to 20,000: Dlvl 7, level 10, AC -1. Only between 20,000 and 25,000 turns does the typical AC fall, to about -8, and the AC of those ascenders goes to -20 or lower after that. In the data used for this book, the median ascension takes 56,967 turns. They spend the first 20,000 to 25,000 turns of their game on Dlvl 1 to 8: the Mines, Minetown, Sokoban and the Oracle. They build the kit first and go deep afterward.

That is the pattern to copy. My targets, and the reasons from the tables above:

- **Dlvl 1 to 4:** whatever you have. A helmet, boots and the armor you find; AC 6 or better.
- **Sokoban and the Mines:** AC 4 or better by Minetown, with a body armor and a shield or helmet. Buy protection if you have the gold.
- **Dlvl 10 to 12, the Quest portal level, the big room:** AC 0 to -3. Monsters of level 3 to 8, the ordinary run of this depth, hit 60 to 85 times in 100 at AC 0, and 32 to 57 at -10.
- **Medusa, around Dlvl 21 to 24:** AC -10, and reflection or a blindfold.
- **The Castle and the Valley:** AC -15, the cloak of protection on, and magic resistance. The Castle's soldiers are level 6 and up, its dragons level 15.
- **Gehennom:** AC -20 and the rest of the chapter's kit. Below -25 you are paying a scroll for a point of damage reduction.

The point of all of it is that AC is bought with time spent on the early levels, in scrolls and gold you pick up, and no cleverness gets it faster. Going down early with AC 0 doesn't save time. It moves the fight to a place where each hit does twice the damage.
