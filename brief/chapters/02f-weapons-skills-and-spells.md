## Weapons, skills and spells {#weapons-skills-and-spells}

<!-- audit
2026-12-27 new chapter. All numbers: data/weapons-summary.md (tools/weapons_dump.py over 383 ascender and 571 near-ascender dumplogs, data/weapons-dump.json; tools/weapons_scan.py, data/weapons-acq.jsonl for the timing check; data/kitskills-tables.md, data/cmds-summary.md). End-state numbers are complete for the games they cover; the dumplog lists the hero's items and spell failure rates at death, with whatever was worn then.
- Weapon: primary weapon with a shown enchantment, ascenders 322 games mean +6.3, 92% at +6 or +7 (295), near-ascenders 440 games mean +4.6, 50% at +6 or +7, 30% at +3 or less. Named artifact in hand: 80% of ascenders (Monks left out) against 71%. Table: primary artifact counts from the same dumplogs (Ranger: the bow in hand is the Longbow of Diana in 9 of 14, data/kitskills-tables.md); main skill at Expert or better from data/kitskills-tables.md (Valkyrie: hammer 50%, long sword 40%); two weapons = an item "wielded in left hand" at the end.
- Two weapons: seven roles whose player monster has two weapon attacks (include/monsters.h) 147 of 222 ascenders (66%) against 95 of 337 (28%); all roles 38% against 17%. Silver saber is the secondary of 101 of 147 ascender dual-wielders (69%; near 54%). Valkyrie saber is Basic in 17 of 18 such games (cap).
- Skill timing: first skill taken to its cap ("most skilled") at median turn 6,310, quartiles 4,048 to 8,253 (41 of 142 ascender games recorded from the start); per role and skill n is 4 to 6, so no timeline row is proposed. First seen "begin two-weapon combat" is too gappy to time (15 of 88 from-start games).
- Spells: known spells median 21 against 9; castable = known, not forgotten, fail 30% or less. Examples of failure are percent_success recomputed (Basic skill, XL 10 to 12, stat 18), not read from games.
Source checks (nethack-c/upstream/src): read.c seffect_enchant_weapon ~1668 (blessed rnd(3 - spe/3), spe >= 9 only 1/spe) and wield.c chwepon ~918 (spe > 5 and rn2(3) evaporates); wield.c can_twoweapon ~190 (two weapon attacks, one-handed weapons, no shield, secondary not an artifact, not cursed), dotwoweapon; weapon.c weapon_hit_bonus ~1578 and weapon_dam_bonus ~1680 (two-weapon uses the lower of two-weapon skill and the weapon's skill), uwep_skill_type 1532 (training goes to two-weapon combat), skill_advance ("more" or "most" skilled), slots_required, add_weapon_skill; skills.h practice_needed_to_advance; uhitm.c ~1376 silver rnd(20); spell.c percent_success 2173 and use_skill(skill, spellev) ~1599; role.c spell numbers; objects.h (helm of brilliance is glass, gauntlets of power iron); objclass.h is_metallic (iron through mithril). No Wizard or Priest "emergency" bonus exists in percent_success; the only role bonus is the healing-spell one (Healer -3, Knight, Monk, Priest, Valkyrie -2).
-->

Ascenders do not train skills better than near-ascenders: nine in ten of both reach Expert in something. They differ in three ways: the wielded weapon is enchanted as far as is safe, they fight with two weapons more often, and even non-casters end with spells they can cast.

### The weapon

Nine in ten ascenders (92%) end with their weapon at +6 or +7; half of the near-ascenders do. A weapon is safe to read at +5 or lower, and a blessed scroll at +5 adds one or two points. That makes +6 or +7, and they stop: at +6 or above, two reads in three destroy the weapon. Four in five hold a named artifact at the end.

| Role | Usual weapon | Expert in | Two weapons (others) |
|---|---|---|---|
| Archeologist | Grayswandir | saber 68% | 68% (22%) |
| Barbarian | Cleaver, Grayswandir | axe 67% | 37% (21%) |
| Caveman | Sceptre of Might | mace 94% | cannot |
| Healer | Staff of Aesculapius | quarterstaff 86% | cannot |
| Knight | Excalibur | long sword 82% | 86% (34%) |
| Monk | bare hands | martial arts 89% | cannot |
| Priest | Demonbane, Stormbringer | mace 78% | cannot |
| Ranger | Longbow of Diana | bow 79% | cannot |
| Rogue | Stormbringer | dagger 100% | 78% (55%) |
| Samurai | Snickersnee, Excalibur | long sword 100% | 69% (40%) |
| Tourist | Grayswandir, Vorpal Blade | dagger 38% | 80% (35%) |
| Valkyrie | Mjollnir, Excalibur | hammer 50% | 54% (19%) |
| Wizard | Magicbane | dagger 89% | cannot |

### Two weapons

Of the seven roles that can, two in three ascenders end the game fighting with two weapons, against fewer than three in ten near-ascenders. Seven in ten hold a silver saber in the second hand, for the extra d20 against demons, undead and werecreatures. The second weapon cannot be an artifact, so the artifact goes in the main hand.

Each weapon's to-hit uses the lower of your two-weapon skill and that weapon's own skill, so a Valkyrie's saber (capped at Basic) hits at minus 7. Hits train only two-weapon combat, so advance the main weapon first. Commands: [Two weapons, x and X](#two-weapons).

### Spells

Ascenders know twice as many spells as near-ascenders (median 21 against 9). Even fighters end with spells they can cast: nine in ten Knights, one in four Valkyries and Samurai. What decides it is armor:

- **Metal body armor** adds your role's penalty: a Valkyrie with Wisdom 18 fails force bolt 31% bare and 100% in chain mail. Dragon scale mail is not metal. Mithril is.
- **Shields** bigger than a small shield divide your chance by four.
- **Healing spells** get a role bonus, so a fighter casts healing first.

At the end, ascenders can cast magic missile (46%), force bolt (41%), remove curse (40%) and identify (39%). See [Armor and enchantment](#armor-and-enchantment).
