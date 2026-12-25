## Wishes

<!-- audit
2026-12-25: verified against the 5.0 source (zap.c makewish, objnam.c readobjnam, read.c recharge, mkobj.c, sit.c, fountain.c, apply.c, potion.c, allmain.c, dat/castle.lua, dat/tower1.lua, dat/orcus.lua).
- Wand of wishing: created with spe 1 (mkobj.c), not 1-3. Castle (castle.lua): one wand, in one of the four towers. recharge() (read.c): wishing has a limit of 1, so a first charge sets spe to 1; an uncursed or blessed charging adds the charge only when spe is 0; a second recharge always explodes (n > 0 for WAN_WISHING). A wand of wishing that is itself wished for is made with spe -1 90% of the time (0 otherwise) and recharged=1, so it is useless. The source comment says wands cannot give more than three wishes. Wrest: 1/121 per zap at spe 0, then the wand turns to dust. [Companion 2026-12-03: confirmed.]
- orcus.lua: Orcus Town gives either a magic marker or a magic lamp (a coin flip) as compensation for the reduced wishes at the Castle. The Companion says "guaranteed marker or lamp": one of the two, never both.
- Amulet of Yendor: the first time you pick it up, allmain.c offers a wish (5.0 only). Answering "nothing" skips it without counting against the conduct.
- Vlad's Tower: tower1.lua places a throne at the top. sit.c special_throne_effect: each sit has a 1 in 3 chance of an effect (rnd(6) > 4), effect rnd(13): 1 to 4 give a wish and the throne vanishes (no Luck check); 5 permanent level loss; 6 grease; 7 lose an intrinsic; 8 level teleport to the Vibrating Square level; 9 summon three demons; 10 confused remove curse; 11 polymorph; 12 acid, rnd(80) damage; 13 attribute shuffle. So 4/13 per effective sit and about 10% per sit. The Companion's "about one in ten" is right.
- Ordinary throne: same 1 in 3 gate, effect rnd(13), case 6 is the wish, and it asks Luck + rn2(5) < 0 first (a bad-Luck wish is turned into +1 Luck). The throne vanishes with 1 in 3 chance after every sit that has an effect (see sit.c). I counted about 7.7% wish per throne; not simulated.
- Magic lamp: dorub/apply.c, 1 in 3 per rub to release the djinni when spe > 0 and the lamp is not cursed. Djinni (potion.c djinni_from_bottle, chance = rn2(5)): blessed: wish 80%, 5% each tame, peaceful, vanishes, hostile; uncursed: 20% each of the five; cursed: hostile 80%, 5% each of the others including the wish. Lamps found are blessorcurse(2): 25% blessed, 25% cursed. Smoky potion: 1/(13+2*born) chance per quaff of a smoky potion. [Companion 2026-12-03: confirmed.]
- Fountain: quaff rnd(30) == 23 water demon, dip rnd(30) == 21; wish if rnd(100) > 80 + level_difficulty(); so (20 - difficulty)% and never at difficulty 20 or deeper. Companion has the same, "stop at about Dlvl 20".
- makewish: Luck + rn2(5) < 0 on a wand wish gives "Nothing happens" and spends the charge (zapwand only). It prints "The gods take notice" and adds rn1(100,50) to the prayer timeout (50 to 149) for every wish. Wishing for "nothing" returns without counting.
- Parsing (objnam.c readobjnam): quantity honored when cnt < rnd(6), or candles up to 7, or rocks, gems, ammo and missiles up to 20; otherwise the default quantity (the C comment says this is deliberate). Enchantment of weapons, armor, weapon-tools and charged rings: if spe > rnd(5) and spe > the random object's spe it becomes 0, so +1 always, +2 4/5, +3 3/5, +4 2/5, +5 1/5, +6 or more never. Companion's "+3 is the practical maximum" is true for expectation; the table is new. Luck below zero: blessed becomes cursed, erodeproof fails, spe above 2 goes negative. Wands: spe capped at the random default. Silent substitutions: Amulet of Yendor to a cheap plastic imitation, Candelabrum to a candle, Bell of Opening to a bell, Book of the Dead to a blank paper, magic lamp to oil lamp. Artifacts: quest artifacts and "rn2(nartifact_exist()) > 1" are denied ("you feel something in your hands, but it disappears"; the wish is spent, but artifact_exists(..., FALSE) un-registers it, so the artifact stays available); it counts as one already existing, so denial is (n-2)/n, never with n 1 or 2. wisharti counts even when denied.
- NAO cohort (WRITING.md): 17,558 games of 1,000+ turns by accounts with at most 100 such games; 335 ascensions. Wish counts for ascenders: 0:26, 1:2, 2:20, 3:37, 4:51, 5:60, 6:52, 7:35, 8:27, 9:12, 10:3, 11:3, 12:5, 13:1, 208:1 (a bot). Gehennom entrants who did not ascend (240): median 3, 30 zero. Of the 407 who obtained the Amulet 32 made no wish.
- Not verified, so left out: charges of a wished magic marker; charge counts of a wished wand of death; the shop price of a magic lamp (base 50 here, so it is rarely for sale and I give no price); the chance a wish with no BUC word comes out cursed.
-->

A wish is the largest single decision you make in a game, and the game gives you more of them than you probably think. The ascenders in the NAO data made a median of five. The skill is spending them in the right order on the right things, and knowing which sources are worth the risk.

### How many wishes people really get

Of the 335 ascensions in the cohort, 26 made no wish at all. The median ascender made five. The distribution is lumpy where the sources are:

{{figure:ascension-wishes}}
*Wishes made by the 335 ascenders, 0 to 13; one outlier with 208 is not drawn.*

The shape follows from where wishes come from. The Castle wand is the main one: it has one charge, a scroll of charging gives it one more, and wresting gets a last one before it turns to dust, which is up to three. Add the Amulet of Yendor, which in 5.0 offers a wish the first time you pick it up, and the throne at the top of Vlad's Tower, which is one more. The median of five is close to the sum of those fixed sources. Only two ascenders had exactly one wish, because anyone who makes a wish at all gets at least two from the Castle wand and the Amulet. About 41% made six or more, and the extras came from magic lamps, fountains and thrones.

The 26 who made none declined everything, most likely the Amulet's too, and some of them won anyway: by roles, four Samurai, four Wizards, three Tourists, three Rangers, two each of Rogues, Valkyries, Priests, Monks and Healers. Thirty of the 240 non-ascenders who reached Gehennom made none either. A wish is not required.

### Where wishes come from

**Magic lamp.** It is worth finding because you control its odds. Each rub has a one in three chance of releasing the djinni, and the lamp then turns into an oil lamp. A blessed lamp gives a wish 80% of the time; an uncursed one only 20%, and a cursed one 5%, with an 80% chance of a hostile djinni. So bless it before you rub. A lamp that you just found is cursed one time in four. Check the BUC with an altar or a pet, and use holy water on an uncursed one.

**Fountain.** Quaffing from a fountain has a 1 in 30 chance of a water demon, and dipping 1 in 30 too. The demon grants a wish with probability (20 minus the level's difficulty) percent, and never below difficulty 20. At Dlvl 1 that is 19%, and by mid-game it is about 10% or less. A demon that doesn't grant it attacks, and it is strong. This is a source for the first few levels of an ordinary game and not worth it later.

**Smoky potion.** Each one has a small chance of a djinni, with the same table as the lamp; blessed is again the one to drink.

**Thrones.** Any throne is a gamble. A third of sits have an effect, and a wish is one of thirteen effects, and after any sit the throne may vanish. That is about one wish per thirteen throne rooms, with level drain, summoned minions and damage along the way. If your Luck is negative the wish turns into +1 Luck. Don't plan on it. The throne at the top of Vlad's Tower works better: each effective sit is a wish in four out of thirteen, and nothing there checks Luck. Expect to sit about ten times for a wish. The other nine in thirteen include a permanent level loss, three demons, and 80 points of acid.

**The Castle wand.** One wand of wishing lies in one of the four towers, with one charge. You must cross the drawbridge and the moat to get it. Zap it once, then read a scroll of charging at it, which leaves it with one more charge. A second recharge makes it explode, and a cursed scroll strips the charge. When the wand shows "You wrest one last charge", you have got the last wish, and the wand is gone. Wresting takes about 120 zaps on average, so plan to fill the wait with something.

**The Amulet.** The first time you pick up the Amulet of Yendor you are offered a wish, and you can say "nothing" to refuse it. Take it: this is the cleanest wish in the game, because by then you know what you are missing.

**Orcus Town.** If you go through it you can find a magic marker or a magic lamp (the game picks one). The level's script says it makes up for the reduced wishes at the Castle.

### Phrasing

The parser is forgiving about words and strict about numbers.

- **Quantity.** You get as many as you asked for only if the number is smaller than a six-sided die roll: two work 4 times in 6, three 3 in 6, four 2 in 6, five 1 in 6, and six or more never. Otherwise you get one. Candles go up to seven; stones, gems, arrows, darts and other missiles up to twenty. This is not worth the gamble for anything but ammunition.
- **Enchantment.** Armor, weapons and rings are limited by a similar roll. A +1 always lands, +2 four times in five, +3 three in five, +4 two in five, +5 one in five. If the roll fails the item is +0, not +1. The expected enchantment is 1.6 for +2 and 1.8 for +3. Ask for +2 and be done.
- **Say everything you want.** "Blessed greased fixed +2 gray dragon scale mail" gets a blessed, greased, rustproof, +2 piece of armor. Leave out "blessed" and you get whatever the game rolls, which can be cursed. Leave out "fixed" and it can rust or burn.
- **Bad Luck sabotages it.** With negative Luck your blessed becomes cursed, the erodeproofing fails and anything above +2 goes negative. Fix your Luck first.
- **Wands and tools.** The charges are limited to the random default, so a wished wand has an ordinary number of charges. A wand of wishing is made nearly empty and is useless. Don't wish for one.
- **Silently substituted.** The Amulet of Yendor becomes a fake, the Candelabrum a candle, the Bell of Opening a plain bell, the Book of the Dead blank paper, a magic lamp an oil lamp. The game doesn't tell you.
- **Artifacts.** Quest artifacts are always refused, and others are refused more and more often as artifacts come into existence in the game, including the ones you were given: the chance is (n minus 2) in n for n existing, nothing at all for the first two. A denied wish is spent: "you feel something in your hands, but it disappears", and you have nothing.

### What to wish for

I would put survival ahead of damage, and permanent items ahead of everything else.

**Reflection and magic resistance, in different slots.** Both come as armor, and the game makes the pair easy: a cloak of magic resistance and silver dragon scale mail (reflection plus body armor). Neither uses the amulet slot, which you leave for life saving. If you can wish for only one, take magic resistance, because reflection has more substitutes: a shield, an amulet, or a dragon.

**Gray dragon scale mail** does magic resistance and armor in one piece, and then you need reflection from somewhere else. It's the right first wish if you are short of both and the Castle is distant. If you already have a source of reflection, this is the best single wish in the game.

**A blessed amulet of life saving.** It is the wish for the Amulet of Yendor's offer or a lamp. It pays back the moment you would have died, and nothing else you can find does that.

**What not to wish for.** A wand of wishing, a magic lamp (it is an oil lamp), the Amulet of Yendor (it is a fake), a stack of anything larger than two, and anything a few levels of digging will find: a pick-axe, a bag of holding, speed boots at a shop. Don't wish for an artifact once several exist: the refusal rate climbs with each, and the wish is lost.

### What the ascenders asked for

The cohort data can't say what was wished for, only how many wishes and how many were for artifacts. Of the 335 ascenders, 195 never wished for an artifact, 140 did at least once, and 45 did it twice or more. So most winning games used their wishes on plain armor, jewelry and tools, and the artifact wish is the minority play. I would read that as permission to skip it. An artifact weapon costs you a wish that could have been the cloak, and a role without a good artifact weapon gets more from armor.

### Spending them in order

The order matters more than the list, because each item protects you on the way to the next source.

1. **The first wish should cover your biggest gap, not your favorite item.** If you reach the Castle without magic resistance, you want it before you fight anything else, and the wand is the thing in the tower that gives it. Zap the wand in the tower, wish for the armor, and put it on at once.
2. **Recharge once and only once, with a scroll that isn't cursed.** The first recharge is always safe and the second always blows the wand up. A blessed scroll gives no more than an uncursed one. Use up the charges before you start wresting, since wresting works only on an empty wand.
3. **Save the wrest for last.** The wand turns to dust on that last charge. It is also the wish you wait longest for, so make the earlier ones count.
4. **Check Luck before every wish that you control.** Carry a blessed luckstone, or at least know your Luck isn't negative. Negative Luck can cost you the whole wand charge or turn a blessed item cursed.
5. **Don't skip the Amulet wish.** 32 of the 407 players who picked up the Amulet had made no wish at all. Take it, and ask for life saving or whatever Gehennom will demand that you lack.

### A few specific calls

- **Dragon scale mail beats dragon scales.** The mail is body armor and gives the resistance; the scales are a spare you'd have to enchant and wear separately. Say "mail".
- **Greased and fixed cost nothing to ask for.** They are words in the same wish, not extra wishes. A greased cloak is hard to grab or drain, and a fixed one doesn't rust, burn or corrode.
- **Ask for one of anything that matters.** Two works four times in six and three half the time, so a single blessed scroll of genocide is the reliable form of that wish.
- **Cursed is a word.** If you want a cursed item (rarely), say it; otherwise name "blessed" every time.

### The plans

**Three wishes (Castle wand, scroll of charging).** Wish 1: blessed gray dragon scale mail, +2, greased and fixed, unless you have reflection already. Wish 2: a blessed cloak of magic resistance if you chose silver instead, else a blessed amulet of life saving. Wish 3, the wrested one: whatever you lacked. Wrest last, because the wrest ends the wand.

**Two wishes.** Cloak plus dragon armor, or dragon armor plus life saving.

**One wish.** Gray dragon scale mail.

### Traps

- **Praying afterward.** Each wish adds up to 150 turns to the prayer timeout. If you use all three at the Castle, you are not safe to pray for several hundred turns.
- **Wishing with bad Luck.** A wand wish fails one time in five at Luck -1, and more often below that, and spends the charge. Wish with Luck of zero or better.
- **Naming the wrong thing.** "Dragon scale mail" gives a random color, so say which.
- **An unknown wand.** Engraving with a wand that turns out to be wishing asks for the wish on the spot and spends the charge. Have your list ready before you engrave anything in the Castle.
- **Wishing for stacks.** Five potions of gain level will most likely give you one.
