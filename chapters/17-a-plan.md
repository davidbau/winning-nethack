## A plan for a first ascension

This is the plan I would follow, in order, with the reasons left to the chapters it points at. It is committed on purpose: where good players disagree I pick one. Read it as the book on one page, and as a checklist for the days you play.

{{figure:plan-route}}
*The route, in order; the tinted boxes are the gates where the plan wants something in hand before it goes on.*

### Step one: install the nethackrc

<!-- audit
2026-12-25:
- the book ships its own rc; options are discussed only in that chapter (editor note, 2026-12-25)
-->
Before the first move, put the book's file in place: [the nethackrc](#nethackrc). It does not make you stronger by itself, but a good one makes you see what kills strong players: what is on the floor, what a monster is, what has just changed.

### Be a human Samurai

<!-- audit
2026-12-25:
- Samurai kit: katana, short sword, yumi, 26-45 ya, splint mail (u_init.c:142-149); Fast intrinsic at XL 1, Stealth at 15 (attrib.c:73-75)
- skill caps: long sword, short sword, bow Expert; riding Skilled; martial arts Master (u_init.c:467-489)
- rates from data/analysis.json (games of 1,000+ turns, accounts with at most 100 such games): Samurai 24 of 792 ascended (3.0%, 95% interval 2.0-4.5), Medusa killed in 6.6% (second of 13 roles); Valkyrie 43 of 3,199 (1.3%) and 3.9%; Wizard 54 of 4,853 (1.1%); Caveman 16 of 317 (5.0%, interval 3.1-8.0); Tourist 37 of 995 (3.7%)
- Samurai are human and lawful only (role.c)
-->
{{figure:roles-ascend}}
*Chance of ascending, by role, for a typical player of the pool. Hollow circles are the raw rates.*

{{figure:roles-medusa}}
*Chance of killing Medusa, by role, for a typical player of the pool. Hollow circles are the raw rates.*

Take a human Samurai. You are fast from turn 1 (only Monks share that), you begin in splint mail, and the katana can be trained to Expert. The bow and a stack of ya let you kill floating eyes, cockatrices and gas spores from a distance, which is how you want to meet all three ([the opening turns](#the-opening-turns)). For a typical player Samurai reach Medusa more often than any other role (7.1%, against 5.2% for Valkyries and 2.8% for Wizards) and ascend in about 2.7% of games, against 1.9% for Valkyries and 1.4% for Wizards. The raw numbers make the Valkyrie look worse than she is, because she is the role beginners pick. I would still choose speed and a real weapon, and take a Valkyrie second.

Caveman's raw 5.0% ascension rate comes from 317 games and from players who had already ascended other roles; adjusted for the player, it is about the same as Samurai, Rogue and Barbarian. Wizards make up the most ascensions (54) because so many people play them, not because they win often.

### The first twenty thousand turns belong to Dlvl 1 through 8

<!-- audit
2026-12-25:
- human rows from ybc/ASCENSION_GAP_REVIEW.md section 1: NAO calibration corpus, 60,384 checkpoints from 8,839 games, 89 ascended games with depth rows; rows are sparse samples from ttyrecs and all roles, "shapes, not exact values"
- later human figures, same file: Medusa arrival XL 15-20, AC -20 to -35; invocation XL 25-30, 300-500 max HP, AC about -24
- NAO ascension turns: median 56,967, quartiles 46,178 and 69,138 (335 ascensions, data/analysis.json)
-->
Winning is slow at the start. These are human ascenders, sampled from recordings at several points of the game:

| Game turn | Depth | XL | AC |
|---|---|---|---|
| 5,000 to 10,000 | Dlvl 6 | 7 | 1 |
| 10,000 to 15,000 | Dlvl 6 | 9 | 1 |
| 15,000 to 20,000 | Dlvl 7 | 10 | -1 |
| 20,000 to 25,000 | Dlvl 7.5 | 9 | -8.5 |

These are medians over all roles, from sparse samples of about 89 ascended games, so they give the shape and not exact values. The shape: ascenders stay above Dlvl 8 for the first 20,000 to 25,000 turns, working through Sokoban, the Mines and the Oracle. Only then does their AC fall to -20 or below and their depth climb. They reach Medusa at level 15 to 20 and AC -20 to -35, and the invocation at level 25 to 30 with 300 to 500 HP. The median ascension in the NAO data takes 56,967 turns. Do not dive to get ahead of that schedule.

### Dlvl 1 to 4: clear them

Explore every room, fight at corridor mouths, and keep the pet beside you. Aim for experience level 5 before you leave the top of the dungeon, and note where the stairs are on each level, because you will come back. The method is in [the opening turns](#the-opening-turns), and the mistakes that cost the most this early, mounting, old corpses, gas spores, unknown potions, are in [mistakes that feel safe](#mistakes-that-feel-safe).

### Sokoban, then Minetown, then Mines' End

<!-- audit
2026-12-25:
- 335 ascensions in the cohort: 333 killed Medusa, 333 entered Sokoban, 297 (88.7%) got the Sokoban prize, 296 (88.4%) the Mines' End luckstone, 335 reached Minetown and entered a temple; all committed games: 6.3% and 6.8% (data/analysis.json funnel; xlogfile achieveX)
- priest.c, 5.0: the suggested donation is peak experience level times a random 150-250, shown at the prompt; protection comes from an offer of at least twice the suggested amount (and below three times), several points if the offer is much larger (priest.c:628-700)
- Sokoban prize is a bag of holding 75% or an amulet of reflection 25% (Companion audit 1855); entrance on the level below the Oracle (dungeon.lua)
-->
Nearly every ascender did both side branches: of the 335 ascensions, 297 took the Sokoban prize and 296 the Mines' End luckstone. Across all committed games the rates are 6.3% and 6.8%. I read that as a requirement. Do Sokoban first, from the level below the Oracle ([Mines, Sokoban and the order to do them](#mines-sokoban-and-the-order-to-do-them)). The prize is a bag of holding or an amulet of reflection, and the puzzle cannot be lost to a bad roll. Then go to Minetown with your gold. In 5.0 the temple priest names two donation amounts at the prompt, scaled to the highest level you have reached, and the larger one buys protection: give the larger one, and do it again whenever you have the gold. Finish with Mines' End and the luckstone.

### Dlvl 5 to 20: three things before Medusa

Back in the main dungeon, collect in this order: magic resistance ([resistances and what needs what](#resistances-and-what-needs-what)); armor that takes you to about AC -10 ([armor, AC and enchanting](#armor-ac-and-enchanting)); and a way past Medusa's gaze. Work out what your finds are by price and by testing ([identification without scrolls of identify](#identification-without-scrolls-of-identify)). Use an altar of your own alignment for BUC and for prayer, and keep the prayer routine strict: once per thousand turns and only when truly low ([luck, prayer and altars](#luck-prayer-and-altars)).

Put your skill slots into the katana until it is Expert, then the bow, and spend attribute gains where [skills, attributes and spells](#skills-attributes-and-spells) says. Keep the pet while it can keep up. It is worth more than a level on Dlvl 3 and worth little by Dlvl 15.

### Medusa and the Castle

<!-- audit
2026-12-25:
- Medusa's gaze: a reflecting hero turns her to stone (mhitu.c:1722-1747); if she cannot see, or you cannot see her, there is no gaze (mhitu.c:1705-1721)
- 333 of 335 ascenders killed Medusa; 119 learned the drawbridge tune (xlogfile achieveX); 3.96% of all committed games kill Medusa (funnel)
-->
Only 4.0% of games kill Medusa, and 333 of the 335 ascenders did. Cross with reflection, which in 5.0 turns her gaze back on her, or with a blindfold and telepathy, and cross the water by levitation or water walking, not by hoping ([Medusa, the Castle and the way down](#medusa-the-castle-and-the-way-down)). The Castle is the second gate and gives the wand of wishing. Spend the wishes from the list in [wishes](#wishes). The median ascender made 5 wishes and 26 of the 335 made none, so the wand matters but is not a requirement.

### Gehennom

<!-- audit
2026-12-25:
- funnel: 575 of 17,558 games entered Gehennom (3.3%), 420 performed the invocation (2.4%), 335 ascended
-->
Only 3.3% of games get this far, and of the 420 that performed the invocation, 335 ascended, so the people who reach it mostly finish. Go down with your escapes in hand and your prayer clear ([Gehennom](#gehennom)). Collect the Bell, the Candelabrum and the Book in whatever order the levels allow, and don't clear what you can cross.

### The invocation and the Planes

Rest first, then do the ritual, take the Amulet, and climb. The Planes come next and are covered in [the invocation and the planes](#the-invocation-and-the-planes). Bring everything you saved.

### What to skip

<!-- audit
2026-12-25:
- 152 of 335 ascenders entered the Big Room (xlogfile achieveX); it exists in only some dungeons
-->
Skip the Big Room unless you land in it: 152 of the 335 ascenders entered it, and it is not in every dungeon. Skip fountain quaffing and dipping for anything but Excalibur. Skip polymorph, and skip every shortcut that costs Luck. Skip raising pets for their own sake. None of these is on the route, and each is in [mistakes that feel safe](#mistakes-that-feel-safe).

### The one-page checklist

| When | Do this | Chapter |
|---|---|---|
| Before turn 1 | Install the nethackrc; start a human Samurai | [the nethackrc](#nethackrc) |
| Dlvl 1-4 | Explore every room; fight at corridors; reach XL 5 | [the opening turns](#the-opening-turns) |
| Dlvl 2-4 | Find the Mines branch, but do not go in yet | [Mines, Sokoban and the order](#mines-sokoban-and-the-order-to-do-them) |
| Below the Oracle | Climb Sokoban to the prize | [Mines, Sokoban and the order](#mines-sokoban-and-the-order-to-do-them) |
| Minetown | Donate the larger suggested amount; repeat | [armor, AC and enchanting](#armor-ac-and-enchanting) |
| Mines' End | Take the luckstone | [luck, prayer and altars](#luck-prayer-and-altars) |
| Dlvl 5-20 | Magic resistance, AC -10, an altar, identify by price | [resistances](#resistances-and-what-needs-what), [identification](#identification-without-scrolls-of-identify) |
| Always | Pray once per thousand turns, only when truly low | [luck, prayer and altars](#luck-prayer-and-altars) |
| Skill slots | Katana to Expert, then bow | [skills, attributes and spells](#skills-attributes-and-spells) |
| Medusa | Reflection or blindfold; levitation or water walking | [Medusa, the Castle and the way down](#medusa-the-castle-and-the-way-down) |
| Castle | Take the wand of wishing; spend the wishes in order | [wishes](#wishes) |
| Gehennom | Bell, Candelabrum, Book; keep escapes | [Gehennom](#gehennom) |
| Sanctum | Full health, invoke, take the Amulet, climb | [the invocation and the planes](#the-invocation-and-the-planes) |
