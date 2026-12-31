## Weapons, skills and spells {#weapons-skills-and-spells}

<!-- 2026-12-29 Monk martial arts at the end (data/kitskills-dump.json): ascended 19 = 16 Grand Master (84%), 1 Expert, 2 Skilled, so Expert or better is 17 of 19 (89%); near-ascended 48 = 43 Grand Master (90%), 2 Master, 1 Expert, 2 Skilled. Two-weapon column = share of the role's ascender dumplogs whose status shows two weapons, near-ascenders in brackets: Knight 19 of 22 (86%) against 11 of 32 (34%). -->
<!-- audit
2026-12-28 off-hand rewrite: chart rows are saber 107, katana 20, other 20 of 147 (tools/field_reduce.py offhand from weapons-dump.json). Other = long sword 6, silver spear 5, dagger 4 (elven, plain, silver), silver mace 2, crysknife 2, lance 1. Katana partners by main hand: Excalibur 8, Grayswandir 5, Snickersnee 4, Vorpal Blade, Frost Brand, Magicbane 1 each; 10 of the katana users were Samurai. Katana d10/d12, +1 to hit, long sword skill; long sword d8/d12 (objects.h). Silver spear and mace are an inference from silver damage, not measured as a reason.
2026-12-27 new chapter. All numbers: data/weapons-summary.md (tools/weapons_dump.py over 383 ascender and 571 near-ascender dumplogs, data/weapons-dump.json; tools/weapons_scan.py, data/weapons-acq.jsonl for the timing check; data/kitskills-tables.md, data/cmds-summary.md). End-state numbers are complete for the games they cover; the dumplog lists the hero's items and spell failure rates at death, with whatever was worn then.
- Weapon: primary weapon with a shown enchantment, ascenders 322 games mean +6.3, 92% at +6 or +7 (295), near-ascenders 440 games mean +4.6, 50% at +6 or +7, 30% at +3 or less. Named artifact in hand: 80% of ascenders (Monks left out) against 71%. Table: primary artifact counts from the same dumplogs (Ranger: the bow in hand is the Longbow of Diana in 9 of 14, data/kitskills-tables.md); main skill at Expert or better from data/kitskills-tables.md (Valkyrie: hammer 50%, long sword 40%); two weapons = an item "wielded in left hand" at the end.
- Two weapons: seven roles whose player monster has two weapon attacks (include/monsters.h) 147 of 222 ascenders (66%) against 95 of 337 (28%); all roles 38% against 17%. Silver saber is the secondary of 107 of 147 ascender dual-wielders (73%, near 58%, using handedness). Valkyrie saber is Basic in 19 of 20 such games (cap).
- Skill timing: first skill taken to its cap ("most skilled") at median turn 6,310, quartiles 4,048 to 8,253 (41 of 142 ascender games recorded from the start); per role and skill n is 4 to 6, so no timeline row is proposed. First seen "begin two-weapon combat" is too gappy to time (15 of 88 from-start games).
- Spells: known spells median 21 against 9; castable = known, not forgotten, fail 30% or less. Examples of failure are percent_success recomputed (Basic skill, XL 10 to 12, stat 18), not read from games.
Source checks (nethack-c/upstream/src): read.c seffect_enchant_weapon ~1668 (blessed rnd(3 - spe/3), spe >= 9 only 1/spe) and wield.c chwepon ~918 (spe > 5 and rn2(3) evaporates); wield.c can_twoweapon ~190 (two weapon attacks, one-handed weapons, no shield, secondary not an artifact, not cursed), dotwoweapon; weapon.c weapon_hit_bonus ~1578 and weapon_dam_bonus ~1680 (two-weapon uses the lower of two-weapon skill and the weapon's skill), uwep_skill_type 1532 (training goes to two-weapon combat), skill_advance ("more" or "most" skilled), slots_required, add_weapon_skill; skills.h practice_needed_to_advance; uhitm.c ~1376 silver rnd(20); spell.c percent_success 2173 and use_skill(skill, spellev) ~1599; role.c spell numbers; objects.h (helm of brilliance is glass, gauntlets of power iron); objclass.h is_metallic (iron through mithril). No Wizard or Priest "emergency" bonus exists in percent_success; the only role bonus is the healing-spell one (Healer -3, Knight, Monk, Priest, Valkyrie -2).
-->

Skill with a weapon helps you hit more often and do more damage. Nine in ten strong heroes reach Expert in something. Hitting monsters gives you practice. Gaining a level gives you a skill slot. When you feel “more confident,” type `#enhance`. Raising a weapon skill to Basic costs one slot, to Skilled two more and to Expert another three.

### Enchant your weapon to +6 or +7, then stop {#the-weapon}

Wield the weapon you want to improve in your main hand. At +5, read a blessed scroll of enchant weapon. You’ll get +6 or +7. **Stop there.** Another scroll risks destroying the weapon, with odds of two in three. 92% of winners finish with a +6 or +7 weapon, against half of near-ascenders.

| Role | Expert or better in | Two weapons, winners (others) |
|---|---|---|
| Archeologist | saber 68% | 68% (22%) |
| Barbarian | axe 67% | 37% (21%) |
| Caveman | mace 94% | cannot |
| Healer | quarterstaff 86% | cannot |
| Knight | long sword 82% | 86% (34%) |
| Monk | martial arts 89% (Grand Master 84%) | cannot |
| Priest | mace 78% | cannot |
| Ranger | bow 79% | cannot |
| Rogue | dagger 100% | 78% (55%) |
| Samurai | long sword 100% | 69% (40%) |
| Tourist | dagger 38% | 80% (35%) |
| Valkyrie | hammer 50% | 54% (19%) |
| Wizard | dagger 89% | cannot |

The two-weapon column shows the share of winners who ended the game fighting with two weapons. In brackets is the same share for heroes who got deep and died.

### Pair your artifact with a silver saber {#two-weapons-1}

Check your row above. If your role can fight with two weapons, put your artifact in your main hand. A second artifact will resist, so the other hand takes an ordinary weapon. Winners pick it one of two ways.

**Hold silver.** A silver weapon does an extra 1d20 damage against demons, vampires and shades. Bless the weapon for another 1d4 against demons and undead. Nearly 75% of winners with two weapons hold a captain’s silver saber. A few use a silver spear (five winners) or a silver mace (two) instead.

**Use the same skill as your main weapon.** A katana is a popular partner for long sword experts whose main hand holds Excalibur or Snickersnee. A katana is slightly more deadly than a long sword (d10 against small monsters instead of d8, and +1 to hit) but trains the same skill. Twenty winners held a katana in the other hand, eight of them opposite Excalibur.

{{field:saber}}

Enchantment improves the ordinary hit against everything, silver or not. Of 107 off-hand sabers at ascension, 98 were +6 or +7. The most common partner for a silver saber is another silver saber, the artifact Grayswandir.

Two-weapon combat uses the lower of your two-weapon skill and the weapon’s own skill. A Valkyrie’s saber caps at Basic, so she still takes a −7 penalty to hit with it. [How to switch hands and fight with both](#two-weapons).

### Fix a failing spell with your outfit {#spells}

Read a spellbook with `r` to learn a spell. Cast it with `Z`. Each spell costs magical power (Pw), and even with power to spare you can fail. What you’re wearing matters.

- **Metal body armor** adds your role's penalty: a Valkyrie with Wisdom 18 fails force bolt 31% bare and 100% in chain mail. Dragon scale mail is not metal. Mithril is.
- **Shields** bigger than a small shield divide your chance by four.

**Check the failure rate twice.** Press `+` in your fighting gear and look at the chance of failing to cast identify. At camp, take off your shield and metal armor and look again.

Practice pays too. At Skilled in divination, one casting of identify can identify your whole pack. At Skilled in clerical magic, remove curse reaches even the things you aren’t wearing.

{{field:spell}}

One Ranger learned healing around turn 3,000 and detect monsters around 10,000. At turn 28,585 the Ranger learned identify, then went back over those first two books. Magic missile came nearly 12,000 turns later.

Keep books you’ll want again in your [camp](#camps-and-long-stays). A spell lasts about 20,000 turns. Casting it does not renew it. “Your knowledge of this spell is growing faint” means you have at most 1,000 turns left. Reread before a long trip.

**Apply the book** (`a`) to check the print without using up a reading. A fresh book gives you four readings if you learn the spell once and refresh it three times. “Extremely faded” can mean you have one left or none. Try it at camp while you can still fetch a spare.

<!-- Mechanic check, 2026-12-27. NetHack 5.0.1, 08eef34d84.
apply.c flip_through_book (sighted, sober, ordinary spellbook) caps the label index at MAX_SPELL_STUDY (3, include/spell.h). In spell.c learn, a spell already on the list blanks the book above 3 prior studies, a new spell at 3 or more.
Cross-check: Companion 3b089ac, Spellcasting, lines 8326–8332. -->

<!-- 2026-12-27 revision: Updated equipment counts use handedness. Camp episodes, spell sightings and mechanics in data/field-notes.md. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: wield.c chwepon, weapon.c use_skill, include/artilist.h Grayswandir, read.c seffects. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: Katana count includes all main hands, see 2026-12-28 audit above. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: attrib.c adjabil, weapon.c slots_required and give_may_advance_msg. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: cmd.c docast and dovspell, spell.c.  -->
