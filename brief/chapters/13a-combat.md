## Combat tactics {#combat-tactics}

### Handling passive attackers {#passive-attackers}

<!-- 2026-12-30 data/passive-summary.md (tools/passive_scan.py, tools/passive_analysis.py; 463 strong and 279 ordinary games, 90% intervals by account): share of encounters with a melee attack, strong vs ordinary: lichen 86 vs 87, violet fungus 90 vs 80, cockatrice 68 vs 57, ochre jelly 59 vs 53, yellow mold 60 vs 64, red mold 54 vs 45, blue jelly 49 vs 31, floating eye 39 vs 27, acid blob 33 vs 33 (all NOT DIFFERENT); ranged-only at most 24% for any species. Floating eye: 0 of 55 blind exposures froze strong players, 32 of the 55 had put on a blindfold or towel in the previous 150 turns; frozen 33 times in 463 strong games, none died within 50 turns (ordinary 51 times in 279 games, 5 followed by a death to another monster); paralysis median 94 turns, maximum 235; ranged kills 41% strong vs 67% ordinary (strong lower); a melee blow that kills the eye never freezes (uhitm.c passive(): paralysis needs the monster alive). Cold: 116 of 141 strong cold passives resisted vs 31 of 83 ordinary; 97% of strong games end with cold resistance (373 dumplogs, end-of-game state). Acid: about 58% of blows splash (C 1/2), median HP lost 3 blob, 14 ochre jelly, 30 spotted jelly. Gas spore: 41% of strong kills at range (same as ordinary), a melee kill puts the hero in the blast 81% of the time, median 8 HP. Cockatrice and chickatrice: 4.5% of strong games end petrified (live monster 2.8%, corpse 1.7%), ordinary 3.6%, NOT DIFFERENT. Lizard corpse: see Food chapter. -->
Some monsters hurt you for hitting them. Strong players still hit most of them: lichens and violet fungi in about nine encounters in ten, cockatrices in two in three, and yellow molds, red molds and ochre jellies in more than half. No passive monster is always fought at range.

**Blind yourself for a floating eye.** An eye can only freeze a hero who can see it. Of 55 times strong players meleed an eye while blind, none froze, and 32 of those had put on a blindfold or towel in the previous 150 turns. A blow that kills the eye never freezes you, but one that leaves it alive can: paralysis lasts a median of 94 turns, and up to 235. Free action and reflection also protect you; see [Speed and resistances](#free-action). The alternative is a missile, wand or spell: strong players kill 41% of their eyes at range.

**Get cold resistance before you fight a blue jelly.** Strong players resist 82% of the cold attacks they provoke, ordinary players 37%. Nearly all strong players end the game with cold resistance. Even a miss can hurt: two times in three the jelly hits back for about 5d6 cold damage (five rolls of a six-sided die).

**Take the acid.** About half your blows on an acid blob, green mold, ochre jelly or spotted jelly splash you. The cost is small from a blob (a median of 3 HP) and large from an ochre jelly (14) or a spotted jelly (30). Fight the jellies at full HP.

**A gas spore explodes when it dies.** Strong players kill 41% of gas spores from a distance. When they kill one in melee they are in the blast 81% of the time and lose a median of 8 HP. Back off two squares and throw something.

**The cockatrice is the one that still ends games.** 4.5% of strong games end petrified by a cockatrice or chickatrice, about a third of those from the corpse. Hit it with a wielded weapon, wear gloves before you pick up the corpse, and keep a lizard corpse (see [Food](#food-corpses-and-cures)).

### Use your resources {#use-your-resources}

<!-- 2026-12-30 data/combat-actions-summary.md (tools/combat_actions_scan.py, combat_actions_tab.py, combat_actions_report.py; 203 strong accounts, 123,289 fights, 186 ordinary accounts, 51,745 fights; 90% intervals by account; items read from prompts and messages, no key logs). Per 100 fights strong vs ordinary: apply 23.5 vs 2.6 (bag 4.24 vs 0.43, stethoscope 4.36 vs 0.37, unicorn horn 3.51 vs 0.13, whistle 2.16 vs 0.32, polearm 0.30 vs 0), zap 10.3 vs 2.2, quaff healing 0.87 vs 0.42, pray 0.31 vs 0.94, fire 4.3 vs 9.2, throw 2.2 vs 6.4 (per 1,000 turns the missile rates overlap), Elbereth 0.39 vs 0.96. Wand zaps per 1,000 turns strong vs ordinary: death 0.13 vs 0.00, teleportation 0.08 vs 0.00, fire 0.06 vs 0.01, lightning 0.05 vs 0.01, cold 0.04 vs 0.01, magic missile 0.12 vs 0.05, striking 0.09 vs 0.03, sleep 0.06 vs 0.03 (overlap), create monster 0.35 vs 0.04. Timing (strong): unicorn horn 78% in the first 3 turns, 81% above 2/3 HP; stethoscope 76% first 3 turns, 79% with a hostile adjacent (ordinary 36% first 3 turns); healing 42% at or below 1/3 HP (ordinary 71%), 14% above 2/3 (ordinary 8%), hero died within 5 turns after 1% vs 5%; wand of death 96% first 3 turns, 74% with a hostile adjacent, monster killed within 5 turns 84%; striking kill within 5 turns 78%, magic missile 59%, sleep 43% with 24% leaving; teleportation zapped with a hostile adjacent 78%; ray wands in line 83-91%; bag 72% in first 3 turns, 82% above 2/3 HP. Missiles: first ranged attack median 2 squares strong vs 1 ordinary; hostile in line, none adjacent, next key is a ranged attack 16% strong vs 28% ordinary, melee 37% vs 30%. Equipment per 1,000 turns: put on 0.34 vs 0.04 (9x), remove 0.32 vs 0.02 (16x), wear 0.21 vs 0.07 (3x), take off 0.15 vs 0.05 (3x), drop 0.31 vs 0.12, dip 0.14 vs 0.02; blindfold or towel applied 0.09 vs 0.01. Wielded in fights (strong n): Excalibur 101, cockatrice corpse 89 (ordinary 3), pick-axe 55, Magicbane 53, Stormbringer 82, Grayswandir 48, Mjollnir 42. Caveats kept out of the prose: stethoscope 37% from one account, Excalibur 57% and pick-axe 82% from one account each; cast rows follow role (force bolt is a beginner Wizard row); create monster zaps are often identification by use; the unicorn horn row also catches other tools' no-effect message; outcome columns (killed, left, died) describe why the item was chosen, not what it did; peaceful and sleeping monsters are not told apart from hostile ones; the whistle is assumed to be a magic whistle (a tin whistle would only be told apart by its message). Not verified against C: unicorn horn cures confusion, stun, blindness, sickness (standard); stethoscope first use each turn is free (standard). -->
Strong players do more with their pack in the same fights. Per hundred fights they apply something 23 times against 3, zap a wand 10 times against 2 and quaff healing potions twice as often. They do not shoot more: ordinary players fire and throw about twice as often per fight, and per hour of play the two groups shoot equally. What differs is the tool, and when it comes out: usually in the first three turns, while the hero is still healthy.

**Cure yourself at once.** The unicorn horn is the biggest single difference: strong players apply one 3.5 times per hundred fights, ordinary players once in 800. Four applications in five come above two thirds HP. A [non-cursed horn](#cures) can clear confusion, stun, blindness or sickness. Apply it at once and check what’s still wrong.

**Use the free look.** Apply a stethoscope toward the monster beside you to see its HP and AC. The first use each turn takes no time. Strong players use it about once every 23 fights, ordinary players once every 270. Check while you still have a choice between fighting and leaving.

**Drink early.** Strong players quaff healing at one third HP or lower in 42% of cases and while still above two thirds in 14%. Ordinary players wait until one third in 71%, and 5% of them are dead within five turns of drinking, against 1%. Drink at half health and you may live to drink a second one. Prayer is the opposite kind of resource: strong players pray a third as often per fight, so it is still there when nothing else works.

**Know your wands.** The wands strong players zap far more than ordinary players:

| wand | strong, per 1,000 turns | ordinary | what the fights look like |
|---|---|---|---|
| death | 0.13 | 0.00 | opening move on the dangerous monster beside you: 84% of targets are dead within five turns |
| teleportation | 0.08 | 0.00 | zapped at an adjacent monster in 78% of uses: you send away what you cannot beat |
| fire, lightning, cold | 0.04 to 0.06 | 0.01 | rays: the target is in line 83% to 91% of the time; they bounce, so mind what is behind it |
| magic missile | 0.12 | 0.05 | 59% of targets dead within five turns |
| striking | 0.09 | 0.03 | 78% dead within five turns; the cheap one |
| sleep | 0.06 | 0.03 | stops a fight rather than winning it: 43% die within five turns, and in 24% the hero leaves |

[Test unknown wands by engraving](#the-engrave-test) early, so the one you need in a bad fight is already known. Strong players also zap create monster about nine times as often, nearly always at the start of a fight with the hero healthy: that is identification by use, not a tactic.

**Cast the strong spell.** Ordinary players' spell is force bolt, 12 casts per hundred fights, mostly early Wizards. Strong players cast magic missile (9 against 1), and a few reach finger of death. A spell works like a wand that costs only Pw: once you can, move past force bolt.

**Fire when you see it, not when it arrives.** A strong player's first ranged attack in a fight is at a median of 2 squares; an ordinary player's is at 1, which is a melee blow with extra steps. With a monster in line and none adjacent, strong players fire 16% of the time, close in 37% and step 36%; ordinary players fire 28% and close in 30%. Both groups line shots up well: about nine ranged attacks in ten go along a line with a hostile in it.

**Change equipment in the fight.** Strong players put on and take off rings, amulets and armor during fights 3 to 16 times as often, and wear a blindfold or towel to meet a floating eye. They open a bag mid-fight ten times as often, early and while healthy: they are fetching what they want before they need it. Ascending players wield Excalibur, Magicbane, Stormbringer, Grayswandir or Mjollnir when they have them; a pick-axe turns up 55 times in strong fights, and a cockatrice corpse 89 times against 3. With gloves on, you can wield the corpse and turn a monster to stone with one hit. Put it down before you take the stairs. If you fall on it, the gloves won’t save you.

**Bring the pet and the polearm.** A magic whistle brings pets on this level to your side. Strong players use whistles about four times as often per hour, mostly in the first three turns. A polearm user applies one at two squares: 94% of those targets die within five turns.

**Elbereth is not a first resort.** Ordinary players engrave it two and a half times as often per fight. Strong players do it 0.4 times per hundred fights, mostly at full health, and in a third of those fights they end by walking away. Use it to buy a turn or a prayer.

<!-- 2026-12-31 Reader pass, NetHack 5.0: apply.c use_stethoscope, magic_whistled and use_unicorn_horn. read.c and zap.c. See identification chapter. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: uhitm.c corpse hits. Petrification. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: trap.c selftouch and do.c falling. -->

<!-- 2026-12-31 Reader pass, NetHack 5.0: data/combat-actions-summary.md §2, stethoscope applications per 100 combat episodes 4.36 vs 0.37. Adjacency and timing are separate measures. -->
