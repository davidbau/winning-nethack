## Skills, attributes and spells

<!-- audit
2026-12-25: verified against the 5.0 source (weapon.c, attrib.c, spell.c, u_init.c, objects.h, read.c, mkobj.c). Carried over and checked:
- practice_needed_to_advance(level) = level*level*20 (weapon.c): to Basic 20, Skilled 80, Expert 180, Master 320, Grand Master 500. Skills a role starts at Basic are credited with 20. Practice comes from a hit that does more than 1 damage (melee and thrown), 1 point per hit; bare hands and martial arts train on a share of hits; riding 1 per 100 squares; spell schools by spell level per successful cast. [Companion 2026-05-18 and 2026-12-03: confirmed; the "dmg > 1" requirement is new.]
- Slot cost (slots_required): weapons and two-weapon cost the current skill number (Unskilled to Basic 1, Basic to Skilled 2, Skilled to Expert 3); riding, bare hands, martial arts and the spell schools cost (skill+1)/2, i.e. 1,1,2,2,3. Slots: 2 at the start, +1 per experience level, +1 when crowned; losing a level takes a slot back.
- Weapon to-hit/damage: Unskilled -4/-2, Basic 0/0, Skilled +2/+1, Expert +3/+2. Two-weapon: Unskilled -9/-3, Basic -7/-1, Skilled -5/0, Expert -3/+1. Martial arts users (Monk, Samurai) get +3 to hit and +3 damage at Basic rising to +7/+9 at Grand Master; plain bare hands +1/+1 at Basic and +3/+2 at Master.
- Role caps from the Skill_* tables in u_init.c: see the section on each role below. Valkyrie two-weapon is capped at Skilled; Samurai martial arts at Master; Monk at Grand Master; Wizard has no long sword skill; Healer's healing spells are Expert.
- Attribute exercise (attrib.c): exerper() every 10 turns for hunger and encumbrance and every 5 for status; exerchk() every rn1(200,800) turns; per stat, changes when rn2(50) <= |ax|*2/3 (Wisdom |ax|), and afterwards the counter halves. Int and Cha never exercise. Exercise cannot take a stat above 18; abuse never takes it below the stat's minimum. Per event: not hungry exercises Con, Satiated abuses Dex (Monk also Wis), Weak abuses Str, Fainting Con; Stressed exercises Str, Strained exercises Str and abuses Dex, Overtaxed abuses Dex and Con; Burdened does nothing. Melee exercises Str on every attack and Dex on every hit. [Companion 2026-05-18, confirmed.]
- Spell failure (spell.c percent_success): splcaster = role base + 4 metal helmet + 6 metal gloves + 2 metal boots + role body-armor penalty for metal body armor (halved if you wear a robe over it; a robe without metal armor subtracts it) + role shield penalty - 3 if wielding a quarterstaff - 4 for the role's special spell, + the healing modifier for healing spells; capped at 20. chance = 11*stat/2; difficulty = (level-1)*4 - (skill*6 + XL/3 + 1) with skill 0 for Unskilled to 3 for Expert; if positive chance -= isqrt(900*difficulty+2000), else chance += min(20, 15*(-difficulty)/level); clamp 0..120; shield bigger than a small shield: /4 (/2 for the special spell); final = chance*(20-splcaster)/15 - splcaster clamped 0..100. All table values below were computed with that formula at XL 10, not copied.
- Casting cost: 5*level Pw; hunger 2*Pw, reduced for Wizards by Int (0 at 17+, 1/4 at 16, 1/2 at 15). Spell memory 20,000 turns. Spell levels in 5.0: sleep is level 3 (was 1); stone to flesh and extra healing 3; detect unseen 3; flame and freeze spheres level 1.
- Amnesia in 5.0: forget spells and skills, not the map (read.c forget).
- Not verified here, so left out: spell damage bonus table (Int/XL), Pw regeneration timings, exact book-reading failure effects. Pw regeneration depends on level, Wis and Int and I did not re-derive it.
-->

Skills and attributes are the part of the game where nothing shows up on the screen and everything adds up. Pick one weapon and put every slot you get into it. Keep your stats from being abused, because exercise only moves them slowly. Casting is worth it for exactly three kinds of character, and everyone else should leave the spellbooks alone.

### Skills: how they work

Every time you hit with a weapon for more than one point of damage, that skill gets one point of practice. Bare hands and martial arts train on a share of your hits, spell schools by the level of each spell you cast successfully, and riding by distance. When the total reaches the next threshold the game says "You feel more confident in your weapon skills" and you may `#enhance` it.

| Skill level | Practice needed (total) | Slots for a weapon | Slots for martial arts, spells, riding |
|---|---:|---:|---:|
| Basic | 20 | 1 | 1 |
| Skilled | 80 | 2 | 1 |
| Expert | 180 | 3 | 2 |
| Master | 320 | | 2 |
| Grand Master | 500 | | 3 |

You start with two slots, gain one for each experience level, and one more when you are crowned. If you lose a level you lose a slot, and the last skill you raised goes back down. Going from Unskilled to Expert in a weapon takes 6 slots, and from Basic 5. By XL 8 you have 9 slots: that is one weapon at Expert and some of a second.

What the levels buy you, as to-hit and damage:

| | Unskilled | Basic | Skilled | Expert |
|---|---|---|---|---|
| Weapon | -4 / -2 | 0 / 0 | +2 / +1 | +3 / +2 |
| Two weapons | -9 / -3 | -7 / -1 | -5 / 0 | -3 / +1 |

Martial arts are far stronger, starting at +3/+3 at Basic and climbing to +7/+9 at Grand Master. That is why a Monk can fight at XL 1.

### When to enhance

As soon as the game offers. A slot kept in reserve earns nothing, and the weapon you use all the time is the only one worth reserving for. The exception is the first levels: when you have two slots and your starting weapon is already at Basic, raise it to Skilled and keep fighting with it. Do not move to another weapon because it is a little better in the table. Starting an Unskilled weapon costs you four to hit and two damage until it reaches Basic, which takes 20 hits that do more than one point.

Three skills tempt you into a wrong buy:

- **Two-weapon fighting.** At Skilled it still costs 5 to hit. Valkyries can't get past Skilled anyway. Samurai, Rogues and Wizards can reach Expert and the cost for a good pair is not worth it before the main weapon is Expert.
- **Riding.** Skip it unless you are a Knight.
- **Spell schools** that you can't cast. Don't put slots into a school until a book from it is in your pack and the failure rate is below 30%.

### Weapon skills, by role

These are the caps from the role tables, and what I would train.

- **Archeologist.** Pick-axe Expert. Apply it to dig, wield it to fight, and it trains in both. Saber and whip are poorer choices.
- **Barbarian.** Two-handed sword Expert, but axe is also Expert and an axe lets you chop through the early game. Pick one.
- **Caveman.** Club, mace, quarterstaff, spear, sling Expert. Train what you start with, the club, and move to a mace when you find one.
- **Healer.** Poor at everything. Train the quarterstaff and let your pets fight; spend the rest on healing.
- **Knight.** Long sword Expert and lance Expert; riding Expert. Fight with the long sword and ride only when the pony is a reliable fighter.
- **Monk.** Martial arts to Grand Master. There is nothing else to decide.
- **Priest.** Mace Expert. You see BUC, so you can pick up any weapon safely, but a mace is the one to train.
- **Ranger.** Bow Expert. Wield the bow, fire stacks of arrows, and carry a dagger for the rest.
- **Rogue.** Dagger Expert. Throw them in volleys. Two-weapon Expert is available, but daggers thrown are the better use of the slots.
- **Samurai.** Long sword Expert, with martial arts to Master as a fallback. Bow Expert too: the yumi and ya do real damage. Start with the long sword.
- **Tourist.** Darts Expert. Throw them; they are your only decent offense.
- **Valkyrie.** Long sword Expert and dagger, axe, hammer, two-handed sword, spear Expert. Wield the long sword and put every slot there.
- **Wizard.** Quarterstaff Expert, dagger Expert, but the weapon barely matters. Force bolt is the weapon. Spend slots on attack spells.

### Attributes

Your stats move only when you exercise or abuse them. The game checks every 800 to 1,000 turns; each stat has a counter between -50 and +50 that rises when you do something good for it and falls on something bad, and at the check the stat changes by one with a chance that grows with the counter. Then the counter halves. You see "You must have been working on your reflexes" when it works.

- **Strength** rises from fighting in melee (every swing), carrying a heavy load (Stressed and Strained count, Burdened doesn't), and from regeneration. It falls from being Weak with hunger.
- **Dexterity** rises from every melee hit, from kicking and from throwing. It falls from being Satiated, from fumbling, wounded legs or stun, and from being Strained or Overtaxed.
- **Constitution** rises from not being hungry (most of the game, if you eat on time), and falls from fainting, illness and being Overtaxed.
- **Wisdom** rises from praying, sacrificing, casting, reading spellbooks and discovering things at fountains, and falls from confusion and hallucination. A Monk loses it for being Satiated.
- **Intelligence and Charisma** never exercise. Raise them with potions and wishes.

Exercise doesn't raise a stat above 18 and abuse won't drop it below its minimum. So a fighter drifts toward 18 in Strength and Dexterity just by playing, and the thing to avoid is staying Satiated or going Weak. Don't eat until you can't move: it costs Dexterity.

### Casting: who should

The failure rate comes from the role's base number, the armor you wear, your Intelligence or Wisdom, your level and your skill in the school. These are my computed rates at XL 10, with a spell of the stated level at Basic skill (Skilled for level 5):

| Role (typical stat) | Level 1 | Level 3 | Level 5 | Metal body armor, L1 | with small shield, L1 |
|---|---:|---:|---:|---:|---:|
| Wizard (Int 18) | 0 | 0 | 0 | 40 | 0 |
| Priest (Wis 18) | 0 | 0 | 0 | 58 | 0 |
| Healer (Wis 16) | 0 | 0 | 4 | 63 | 0 |
| Monk (Wis 16) | 22 | 30 | 38 | 100 | 38 |
| Archeologist (Int 14) | 8 | 18 | 28 | 83 | 23 |
| Knight (Wis 12) | 40 | 48 | 56 | 100 | 40 |
| Valkyrie (Wis 11) | 57 | 64 | 70 | 100 | 57 |
| Samurai (Int 10) | 60 | 67 | 74 | 100 | 60 |

The rule is plain: **Wizards, Priests and Healers cast; nobody else is reliable.** Even they pay for armor, and a Wizard in metal body armor fails 40% of the first-level spells, though a robe over it halves the penalty. A shield bigger than a small one wrecks casting for everyone: the Wizard's first-level failure goes from 0 to 74%, the Priest's to 76%. Metal helmets, gloves and boots add small penalties too, so a Wizard wears a leather helm and cloth.

Fighters shouldn't bother. A Valkyrie with Wisdom 11 fails 57% of first-level spells with no armor on, which means she is a worse caster than she is a fighter. Knights, at Wisdom 12, still fail 40%.

Casting costs 5 energy per spell level and hunger of twice that; a Wizard with Intelligence 17 pays no hunger at all, 16 a quarter, 15 half. Everyone else pays in full, ten nutrition per spell level. You can't cast when hungry enough, and the Amulet of Yendor drains your energy.

### The spells that matter

- **Force bolt** (attack, level 1). It does 2d12, breaks boulders and statues, and is the Wizard's main weapon early. It can miss, but it costs only 5 energy.
- **Sleep** (enchantment, level 3 in 5.0). A Wizard at Skilled will put most things to sleep and kill them in their bed. It is the best thing most Wizards have access to.
- **Magic missile** and **finger of death.** Finger of death is level 7, and a Wizard at XL 8 fails 62% of the time, at XL 14 43%, and at XL 20 never. Plan to reach it.
- **Healing, extra healing, cure sickness.** A Healer or Priest who has them doesn't need potions for ordinary damage, and cure sickness fixes a danger that kills often.
- **Remove curse** (cleric, level 3). Priests have it as their special spell. It is worth the book.
- **Identify** (divination, level 3). It saves you scrolls.
- **Haste self, levitation, teleport away.** Escape spells for roles that can cast them.
- **Dig** (matter, level 5) and **magic mapping** (divination, level 5). Strong, and slow to get to.

Everything else is a convenience. If you never see a book for a spell in the list, don't go looking.

### Spellbooks

Reading an unknown book can go wrong in ways that get worse with the book's level: paralysis, a teleport, a stat loss, and at the top of the range an explosion. The odds depend on your Intelligence and level against the book's level. A blessed book never fails. So never read a spellbook unless it is blessed or the price says it is low: a $100 book is level 1 and costs you little to try. The price tells you the level, and the level tells you how much you can lose.

A spell fades after about 20,000 turns, which is longer than most games last. A scroll of amnesia can still make you forget some or all of them at once, and it drains your skills with it. If you cast, don't read unidentified $200 scrolls.
