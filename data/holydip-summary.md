# Holy water dips: what strong players bless, in what stacks

Source: rawN per-piece message tables, same cohort and de-duplication as `data/holywater-summary.md` (546 games, 212 accounts: 281 ascended, 265 near-ascended). Scanner `tools/holydip_scan.py`, summary `tools/holydip_analyze.py`, numbers `data/holydip-summary.json`. Counts are lower bounds (recordings are partial).

## Rules (potion.c H2Opotion_dip, mkobj.c bless/unbless/curse/uncurse)

A potion of water dipped into holy water (blessed): the whole stack you dip is one object, so the whole stack changes at once and exactly one bottle of the holy water is used up (a stack of holy water dipped into counts as one potion consumed). A cursed stack becomes uncursed ("glows amber"). Anything not cursed and not already blessed becomes blessed ("glows with a light blue aura"). So a cursed stack needs two dips, one for each step; a stack that is already blessed does nothing, and dipping a stack into plain water harms it instead (potions dilute, scrolls and books go blank). Unholy (cursed) water does the opposite: a blessed stack becomes uncursed ("glows brown"), anything else becomes cursed ("glows with a black aura"); it is also one bottle for the whole stack. Because the change applies to the stack and costs one bottle whatever its size, a stack is worth blessing in proportion to its count; and only identical objects stack (same type, same BUC, same dilution), which is why blanking a mixed pile is expensive but a single scroll type is cheap. Blessed water dipped into a stack of water makes N holy waters for one bottle (N-1 net).

## 1. All holy-water dips

* Dips that changed something: **2499** (2379 with holy water, 120 with unholy water), in 220 games from 105 accounts (40.3 of the 546 strong games). Effects: {'blessed': 2155, 'uncursed': 224, 'cursed': 107, 'unblessed': 13}.
* Holy dips (one bottle each) per game with any: median 5.5, quartiles 2.0 to 11.0, max 118 (n=220). Over all 546 games: median 0.0, quartiles 0.0 to 3.75, max 118 (n=546); games recorded from the start: median 0.0, quartiles 0.0 to 1.0, max 118 (n=236).
* Classes of thing blessed in one game (games with any): median 3.0, quartiles 2.0 to 5.0, max 12 (n=220).
* Concentration: top five accounts hold 49.2% of the holy dips ([('rschaff', 384), ('Prowler', 320), ('MrSnide', 173), ('Arakanox', 162), ('antsy', 132)]). Groups: {'ascended': {'games': 281, 'dips': 2042, 'games_with': 149}, 'near': {'games': 265, 'dips': 337, 'games_with': 71}}.
* Dips with no visible change ("Interesting..." right after the dip prompt; holy water on an already blessed thing or plain water on something it cannot harm; not separable): 191 in 55 games.
* Water stacks blessed: 147 dips made 1515 holy waters and used 147 bottles: net 1368.

## 2. By class of the dipped item (holy water only: light blue = blessed, amber = uncursed a cursed item)

| class | dips | share of bottles | games | % of 546 games | accounts | dips per game (games with any) | stack median (quartiles) | max | light blue | amber |
|---|---|---|---|---|---|---|---|---|---|---|
| scroll | 749 | 31.5% | 153 | 28.0% | 80 | 2 | 2 (1.0 to 3.0) | 40 | 679 | 70 |
| other potion | 566 | 23.8% | 130 | 23.8% | 55 | 3.0 | 2.0 (1.0 to 4.0) | 26 | 527 | 39 |
| tool | 339 | 14.2% | 127 | 23.3% | 69 | 2 | 1 (1.0 to 1.0) | 12 | 307 | 32 |
| potion of water | 147 | 6.2% | 89 | 16.3% | 50 | 1 | 8 (5.0 to 13.0) | 52 | 147 | 0 |
| ring | 133 | 5.6% | 45 | 8.2% | 26 | 2 | 1 (1.0 to 1.0) | 1 | 121 | 12 |
| armor | 78 | 3.3% | 38 | 7.0% | 26 | 1.0 | 1.0 (1.0 to 1.0) | 1 | 57 | 21 |
| gem or stone | 77 | 3.2% | 60 | 11.0% | 36 | 1.0 | 1 (1.0 to 1.0) | 4 | 73 | 4 |
| weapon | 59 | 2.5% | 36 | 6.6% | 22 | 1.0 | 1 (1.0 to 19.5) | 330 | 55 | 4 |
| quest artifact (invocation) | 58 | 2.4% | 26 | 4.8% | 18 | 2.0 | 1.0 (1.0 to 1.0) | 1 | 47 | 11 |
| spellbook | 50 | 2.1% | 16 | 2.9% | 13 | 1.5 | 1.0 (1.0 to 1.0) | 1 | 49 | 1 |
| amulet | 48 | 2.0% | 27 | 4.9% | 16 | 1 | 1.0 (1.0 to 1.0) | 1 | 40 | 8 |
| wand | 47 | 2.0% | 30 | 5.5% | 14 | 1.0 | 1 (1.0 to 1.0) | 1 | 32 | 15 |
| food | 19 | 0.8% | 14 | 2.6% | 10 | 1.0 | 3 (1.0 to 9.0) | 57 | 15 | 4 |
| other | 9 | 0.4% | 9 | 1.6% | 9 | 1 | 2 (1.0 to 2.0) | 6 | 6 | 3 |

Share of items (units) rather than bottles: {'quest artifact (invocation)': 0.7, 'scroll': 28.1, 'potion of water': 19.4, 'ring': 1.7, 'armor': 1.0, 'amulet': 0.6, 'tool': 4.6, 'other potion': 23.3, 'wand': 0.6, 'weapon': 15.6, 'gem or stone': 1.2, 'food': 2.3, 'spellbook': 0.6, 'other': 0.3}.

### scroll

* 749 dips in 153 games from 80 accounts (28.0% of games); dips per game with any: median 2, quartiles 1.0 to 5.0, max 40 (n=153); units blessed 2194; stack size: median 2, quartiles 1.0 to 3.0, max 40 (n=749); shares {'1': '323 (43.1%)', '2-4': '311 (41.5%)', '5-9': '83 (11.1%)', '10+': '32 (4.3%)'}; effects {'uncursed': 70, 'blessed': 679}.
* Types: identify 211 dips / 78 games (stack median 1); enchant weapon 105 dips / 60 games (stack median 2); enchant armor 105 dips / 63 games (stack median 2); remove curse 95 dips / 56 games (stack median 2); blank paper 45 dips / 27 games (stack median 8); charging 41 dips / 34 games (stack median 2); genocide 40 dips / 33 games (stack median 1.0); taming 26 dips / 23 games (stack median 2.5); scare monster 24 dips / 15 games (stack median 1.0); magic mapping 8 dips / 7 games (stack median 2.5).
  * Prowler-1787919973 turn 64670: "What do you want to dip 40 uncursed scrolls of blank paper into? [p or ?*]" then "Your 40 scrolls of blank paper glow with a light blue aura."
  * antsy-1797268281 turn 57483: "What do you want to dip 30 uncursed scrolls of blank paper into? [m or ?*]" then "Your 30 scrolls of blank paper glow with a light blue aura."
  * PawnOfGerald-1797854293 turn 34577: "What do you want to dip 20 uncursed scrolls of blank paper into? [imO or ?*]" then "Your 20 scrolls of blank paper glow with a light blue aura."

### other potion

* 566 dips in 130 games from 55 accounts (23.8% of games); dips per game with any: median 3.0, quartiles 1.0 to 5.0, max 26 (n=130); units blessed 1816; stack size: median 2.0, quartiles 1.0 to 4.0, max 26 (n=566); shares {'1': '245 (43.3%)', '2-4': '202 (35.7%)', '5-9': '86 (15.2%)', '10+': '33 (5.8%)'}; effects {'blessed': 527, 'uncursed': 39}.
* Types: extra healing 141 dips / 75 games (stack median 3); full healing 132 dips / 79 games (stack median 3.0); gain ability 87 dips / 48 games (stack median 1); restore ability 36 dips / 25 games (stack median 1.0); gain level 34 dips / 22 games (stack median 1.0); healing 33 dips / 21 games (stack median 4); gain energy 24 dips / 21 games (stack median 1.0); object detection 16 dips / 7 games (stack median 2.0); enlightenment 15 dips / 11 games (stack median 1); see invisible 9 dips / 9 games (stack median 1).
  * Jinnora-1784239012 turn 58917: "What do you want to dip 26 uncursed potions of healing into? [BEY or ?*]" then "Your 26 potions of healing glow with a light blue aura."
  * Prowler-1789727886 turn 64913: "What do you want to dip 24 diluted potions of extra healing into? [aX or ?*]" then "Your 24 diluted potions of extra healing glow with a light blue aura."
  * bonnien-1788192416 turn 82729: "What do you want to dip 23 uncursed potions of extra healing into? [XY or ?*]" then "Your 23 potions of extra healing glow with a light blue aura."

### tool

* 339 dips in 127 games from 69 accounts (23.3% of games); dips per game with any: median 2, quartiles 1.0 to 3.0, max 23 (n=127); units blessed 359; stack size: median 1, quartiles 1.0 to 1.0, max 12 (n=339); shares {'1': '337 (99.4%)', '2-4': '0 (0.0%)', '5-9': '0 (0.0%)', '10+': '2 (0.6%)'}; effects {'blessed': 307, 'uncursed': 32}.
* Types: lamp or magic lamp 74 dips / 49 games (stack median 1.0); unicorn horn 58 dips / 52 games (stack median 1.0); bag of holding 50 dips / 41 games (stack median 1.0); magic marker 23 dips / 14 games (stack median 1); stethoscope 15 dips / 11 games (stack median 1); towel 15 dips / 12 games (stack median 1); tinning kit 14 dips / 10 games (stack median 1.0); blindfold 10 dips / 10 games (stack median 1.0); expensive camera 8 dips / 5 games (stack median 1.0); oilskin sack 7 dips / 5 games (stack median 1).
  * Arakanox-1797819077 turn 63259: "What do you want to dip 12 uncursed wax candles into? [fl or ?*]" then "Your 12 wax candles glow with a light blue aura."
  * MrSnide-1783779138 turn 33392: "What do you want to dip 10 uncursed tallow candles into? [L or ?*]" then "Your 10 tallow candles glow with a light blue aura."
  * BaeHund-1780276322 turn 3671: "What do you want to dip an uncursed lamp (lit) into? [jP or ?*]" then "Your lamp glows with a light blue aura."

### potion of water

* 147 dips in 89 games from 50 accounts (16.3% of games); dips per game with any: median 1, quartiles 1.0 to 2.0, max 10 (n=89); units blessed 1515; stack size: median 8, quartiles 5.0 to 13.0, max 52 (n=147); shares {'1': '1 (0.7%)', '2-4': '26 (17.7%)', '5-9': '64 (43.5%)', '10+': '56 (38.1%)'}; effects {'blessed': 147}.
* Types: water 147 dips / 89 games (stack median 8).
  * Prowler-1784030302 turn 54483: "What do you want to dip 52 uncursed potions of water into? [gl or ?*]" then "Your 52 potions of water glow with a light blue aura."
  * aeroX-1782219652 turn 104319: "What do you want to dip 39 uncursed potions of water into? [go or ?*]" then "Your 39 potions of water glow with a light blue aura."
  * Arakanox-1797819077 turn 45501: "What do you want to dip 35 uncursed potions of water into? [fhiqBM-QST or ?*]" then "Your 35 potions of water glow with a light blue aura."

### ring

* 133 dips in 45 games from 26 accounts (8.2% of games); dips per game with any: median 2, quartiles 1.0 to 4.0, max 11 (n=45); units blessed 133; stack size: median 1, quartiles 1.0 to 1.0, max 1 (n=133); shares {'1': '133 (100.0%)', '2-4': '0 (0.0%)', '5-9': '0 (0.0%)', '10+': '0 (0.0%)'}; effects {'uncursed': 12, 'blessed': 121}.
* Types: levitation 25 dips / 23 games (stack median 1); conflict 24 dips / 22 games (stack median 1.0); free action 23 dips / 20 games (stack median 1); regeneration 14 dips / 12 games (stack median 1.0); slow digestion 10 dips / 10 games (stack median 1.0); teleport control 7 dips / 7 games (stack median 1); sustain ability 6 dips / 5 games (stack median 1.0); protection 3 dips / 3 games (stack median 1); polymorph control 2 dips / 2 games (stack median 1.0); increase damage named <brightblue> 2 dips / 1 games (stack median 1.0).
  * Arakanox-1795761802 turn 45036: "What do you want to dip a cursed ring of levitation into? [z or ?*]" then "Your ring of levitation glows amber."
  * Burrrrp-1790612466 turn 39018: "What do you want to dip a cursed ring of conflict into? [B or ?*]" then "Your ring of conflict glows amber."
  * DeathOnAStick-1788480937 turn 76568: "What do you want to dip an uncursed ring of levitation into? [i or ?*]" then "Your ring of levitation glows with a light blue aura."

### armor

* 78 dips in 38 games from 26 accounts (7.0% of games); dips per game with any: median 1.0, quartiles 1.0 to 2.75, max 11 (n=38); units blessed 78; stack size: median 1.0, quartiles 1.0 to 1.0, max 1 (n=78); shares {'1': '78 (100.0%)', '2-4': '0 (0.0%)', '5-9': '0 (0.0%)', '10+': '0 (0.0%)'}; effects {'blessed': 57, 'uncursed': 21}.
* Types: pair of gauntlets of power 13 dips / 10 games (stack median 1); pair of leather gloves 7 dips / 7 games (stack median 1); pair of speed boots 6 dips / 5 games (stack median 1.0); cloak of magic resistance 6 dips / 6 games (stack median 1.0); pair of gauntlets of dexterity 5 dips / 4 games (stack median 1); robe 5 dips / 3 games (stack median 1); helm of brilliance 3 dips / 2 games (stack median 1); Hawaiian shirt 3 dips / 3 games (stack median 1); gray dragon scale mail 3 dips / 2 games (stack median 1); polished silver shield 3 dips / 2 games (stack median 1).
  * Arakanox-1795761802 turn 46120: "What do you want to dip a +3 pair of speed boots (being worn) into? [dkpT or ?*]" then "Your pair of speed boots glows with a light blue aura."
  * Dragonsploder-1792816315 turn 4808: "What do you want to dip a cursed dwarvish mithril-coat into? [fkoqzCER or ?*]" then "Your dwarvish mithril-coat glows amber."
  * Eol01-1794597557 turn 42139: "What do you want to dip a +3 pair of leather gloves (being worn) into? [K or ?*]" then "Your pair of leather gloves glows amber."

### gem or stone

* 77 dips in 60 games from 36 accounts (11.0% of games); dips per game with any: median 1.0, quartiles 1.0 to 1.0, max 4 (n=60); units blessed 91; stack size: median 1, quartiles 1.0 to 1.0, max 4 (n=77); shares {'1': '69 (89.6%)', '2-4': '8 (10.4%)', '5-9': '0 (0.0%)', '10+': '0 (0.0%)'}; effects {'blessed': 73, 'uncursed': 4}.
* Types: luckstone 50 dips / 49 games (stack median 1.0); touchstone 13 dips / 12 games (stack median 1); gray stone (unidentified) 9 dips / 8 games (stack median 1); stone called likely lucky stone 1 dips / 1 games (stack median 1); stone called likely touchstone 1 dips / 1 games (stack median 1); stone called LOADSTONE 1 dips / 1 games (stack median 1); stone called Luck 1 dips / 1 games (stack median 1); stone called loadstone 1 dips / 1 games (stack median 1).
  * Arakanox-1797819077 turn 46179: "What do you want to dip 4 uncursed luckstones into? [z or ?*]" then "Your 4 luckstones glow with a light blue aura."
  * Jinnora-1784239012 turn 64458: "What do you want to dip 4 uncursed luckstones into? [Y or ?*]" then "Your 4 luckstones glow with a light blue aura."
  * Spelric-1792427475 turn 74867: "What do you want to dip 3 uncursed luckstones into? [h or ?*]" then "Your 3 luckstones glow with a light blue aura."

### weapon

* 59 dips in 36 games from 22 accounts (6.6% of games); dips per game with any: median 1.0, quartiles 1.0 to 2.0, max 7 (n=36); units blessed 1215; stack size: median 1, quartiles 1.0 to 19.5, max 330 (n=59); shares {'1': '33 (55.9%)', '2-4': '0 (0.0%)', '5-9': '1 (1.7%)', '10+': '25 (42.4%)'}; effects {'blessed': 55, 'uncursed': 4}.
* Types: silver saber 13 dips / 11 games (stack median 1); shuriken 11 dips / 8 games (stack median 18); katana 5 dips / 3 games (stack median 1); dagger 4 dips / 4 games (stack median 20.5); dart 4 dips / 3 games (stack median 33.5); elven dagger 3 dips / 3 games (stack median 14); athame named arch lich's 2 dips / 2 games (stack median 1.0); arrow 2 dips / 1 games (stack median 228.0); long sword 2 dips / 2 games (stack median 1.0); spear 2 dips / 2 games (stack median 1.0).
  * Arakanox-1797819077 turn 46040: "What do you want to dip 330 +1 arrows (wielded) into? [Z or ?*]" then "Your 330 arrows glow with a light blue aura."
  * rschaff-1783466588 turn 36457: "What do you want to dip 152 rustproof +6 shuriken (wielded) into? [hA or ?*]" then "Your 152 shuriken glow with a light blue aura."
  * Prowler-1784189499 turn 27745: "What do you want to dip 104 uncursed +0 darts into? [f or ?*]" then "Your 104 darts glow with a light blue aura."

### quest artifact (invocation)

* 58 dips in 26 games from 18 accounts (4.8% of games); dips per game with any: median 2.0, quartiles 1.0 to 2.0, max 8 (n=26); units blessed 58; stack size: median 1.0, quartiles 1.0 to 1.0, max 1 (n=58); shares {'1': '58 (100.0%)', '2-4': '0 (0.0%)', '5-9': '0 (0.0%)', '10+': '0 (0.0%)'}; effects {'blessed': 47, 'uncursed': 11}.
* Types: Amulet of Yendor 18 dips / 13 games (stack median 1.0); Book of the Dead 15 dips / 11 games (stack median 1); Candelabrum 14 dips / 13 games (stack median 1.0); Bell 11 dips / 10 games (stack median 1).
  * Airwolf-1782708291 turn 824015: "What do you want to dip the uncursed Book of the Dead into? [M or ?*]" then "Your Book of the Dead glows with a light blue aura."
  * Arakanox-1795874333 turn 40649: "What do you want to dip the cursed Bell of Opening (0:3) into? [i or ?*]" then "Your Bell of Opening glows amber."
  * Burrrrp-1789135928 turn 77939: "What do you want to dip the Book of the Dead into? [S or ?*]" then "Your Book of the Dead glows amber."

### spellbook

* 50 dips in 16 games from 13 accounts (2.9% of games); dips per game with any: median 1.5, quartiles 1.0 to 4.0, max 15 (n=16); units blessed 50; stack size: median 1.0, quartiles 1.0 to 1.0, max 1 (n=50); shares {'1': '50 (100.0%)', '2-4': '0 (0.0%)', '5-9': '0 (0.0%)', '10+': '0 (0.0%)'}; effects {'blessed': 49, 'uncursed': 1}.
* Types: unidentified 19 dips / 8 games (stack median 1); extra healing 5 dips / 4 games (stack median 1); identify 3 dips / 3 games (stack median 1); charm monster 3 dips / 2 games (stack median 1); cancellation 3 dips / 2 games (stack median 1); dig 3 dips / 2 games (stack median 1); magic mapping 2 dips / 2 games (stack median 1.0); cure sickness 1 dips / 1 games (stack median 1); polymorph 1 dips / 1 games (stack median 1); cone of cold 1 dips / 1 games (stack median 1).
  * Burrrrp-1790612466 turn 43827: "What do you want to dip a papyrus spellbook into? [B or ?*]" then "Your papyrus spellbook glows with a light blue aura."
  * DrabEmordnilap-1797614503 turn 17118: "What do you want to dip an uncursed spellbook of identify into? [K or ?*]" then "Your spellbook of identify glows with a light blue aura."
  * IceCreamJones-1783304550 turn 43310: "What do you want to dip an indigo spellbook into? [M or ?*]" then "Your indigo spellbook glows with a light blue aura."

### amulet

* 48 dips in 27 games from 16 accounts (4.9% of games); dips per game with any: median 1, quartiles 1.0 to 2.0, max 6 (n=27); units blessed 48; stack size: median 1.0, quartiles 1.0 to 1.0, max 1 (n=48); shares {'1': '48 (100.0%)', '2-4': '0 (0.0%)', '5-9': '0 (0.0%)', '10+': '0 (0.0%)'}; effects {'blessed': 40, 'uncursed': 8}.
* Types: life saving 18 dips / 14 games (stack median 1.0); magical breathing 8 dips / 8 games (stack median 1.0); flying 8 dips / 6 games (stack median 1.0); reflection 7 dips / 6 games (stack median 1); unidentified 4 dips / 3 games (stack median 1.0); guarding 2 dips / 2 games (stack median 1.0); strangulation 1 dips / 1 games (stack median 1).
  * Arakanox-1795761802 turn 46121: "What do you want to dip an uncursed amulet of reflection (being worn) into? [dkpT or ?*]" then "Your amulet of reflection glows with a light blue aura."
  * Kinoko-1794027806 turn 38257: "What do you want to dip a cursed amulet of reflection into? [p or ?*]" then "Your amulet of reflection glows amber."
  * Messron-1788983633 turn 85298: "What do you want to dip an amulet of life saving into? [gN or ?*]" then "Your amulet of life saving glows with a light blue aura."

### wand

* 47 dips in 30 games from 14 accounts (5.5% of games); dips per game with any: median 1.0, quartiles 1.0 to 1.75, max 8 (n=30); units blessed 47; stack size: median 1, quartiles 1.0 to 1.0, max 1 (n=47); shares {'1': '47 (100.0%)', '2-4': '0 (0.0%)', '5-9': '0 (0.0%)', '10+': '0 (0.0%)'}; effects {'blessed': 32, 'uncursed': 15}.
* Types: death 21 dips / 19 games (stack median 1); teleportation 7 dips / 6 games (stack median 1); cold 5 dips / 5 games (stack median 1); fire 3 dips / 3 games (stack median 1); polymorph 3 dips / 3 games (stack median 1); stasis 2 dips / 2 games (stack median 1.0); cancellation 2 dips / 2 games (stack median 1.0); death named Rodney killer 1 dips / 1 games (stack median 1); unidentified 1 dips / 1 games (stack median 1); make invisible 1 dips / 1 games (stack median 1).
  * Arakanox-1795874333 turn 41999: "What do you want to dip a wand of death named Rodney killer (1:7) into? [iwPUV or ?*]" then "Your wand of death named Rodney killer glows with a light blue aura."
  * KraJa-1787682010 turn 96010: "What do you want to dip an uncursed wand of teleportation into? [I or ?*]" then "Your wand of teleportation glows with a light blue aura."
  * Messron-1788983633 turn 85572: "What do you want to dip a cursed wand of death into? [N or ?*]" then "Your wand of death glows amber."

### food

* 19 dips in 14 games from 10 accounts (2.6% of games); dips per game with any: median 1.0, quartiles 1.0 to 1.0, max 3 (n=14); units blessed 176; stack size: median 3, quartiles 1.0 to 9.0, max 57 (n=19); shares {'1': '7 (36.8%)', '2-4': '5 (26.3%)', '5-9': '2 (10.5%)', '10+': '5 (26.3%)'}; effects {'blessed': 15, 'uncursed': 4}.
* Types: lembas wafer 4 dips / 4 games (stack median 5.0); food ration 3 dips / 3 games (stack median 4); lizard corpse 2 dips / 2 games (stack median 1.0); eucalyptus leaves 2 dips / 2 games (stack median 7.5); tin of displacer beast meat 2 dips / 2 games (stack median 1.0); K-ration 1 dips / 1 games (stack median 46); C-ration 1 dips / 1 games (stack median 57); wraith corpse 1 dips / 1 games (stack median 1); cockatrice corpse 1 dips / 1 games (stack median 1); cram ration 1 dips / 1 games (stack median 5).
  * Arakanox-1797819077 turn 56970: "What do you want to dip 57 uncursed C-rations into? [b or ?*]" then "Your 57 C-rations glow with a light blue aura."
  * antsy-1795604187 turn 61242: "What do you want to dip 16 uncursed lembas wafers into? [z or ?*]" then "Your 16 lembas wafers glow with a light blue aura."
  * Burrrrp-1790612466 turn 45729: "What do you want to dip 11 cursed food rations into? [G or ?*]" then "Your 11 food rations glow amber."

### other

* 9 dips in 9 games from 9 accounts (1.6% of games); dips per game with any: median 1, quartiles 1.0 to 1.0, max 1 (n=9); units blessed 21; stack size: median 2, quartiles 1.0 to 2.0, max 6 (n=9); shares {'1': '4 (44.4%)', '2-4': '3 (33.3%)', '5-9': '2 (22.2%)', '10+': '0 (0.0%)'}; effects {'uncursed': 3, 'blessed': 6}.
* Types: tins of nurse meat 2 dips / 2 games (stack median 3.5); lumps of royal jelly 1 dips / 1 games (stack median 6); tins 1 dips / 1 games (stack median 2); potio┌─┐of full healing 1 dips / 1 games (stack median 2); crysknife 1 dips / 1 games (stack median 1); Orb of Fate 1 dips / 1 games (stack median 1); Eye of the Aethiopica 1 dips / 1 games (stack median 1); worm tooth 1 dips / 1 games (stack median 1).
  * Burrrrp-1791097687 turn 45734: "What do you want to dip 6 lumps of royal jelly into? [R or ?*]" then "Your 6 lumps of royal jelly glow amber."
  * jmst-1792846689 turn 66065: "What do you want to dip 5 uncursed tins of nurse meat into? [D or ?*]" then "Your 5 tins of nurse meat glow with a light blue aura."
  * Eesui-1778725712 turn 4731: "What do you want to dip 2 cursed tins into? [Y or ?*]" then "Your 2 tins glow amber."

## 3. What they bless first

First holy dip of the game, games recorded from the start (first_T <= 100), 69 games: scroll 31 (44.9%); tool 16 (23.2%); potion of water 9 (13.0%); gem or stone 6 (8.7%); armor 2 (2.9%); other potion 2 (2.9%); other 1 (1.4%); spellbook 1 (1.4%); weapon 1 (1.4%).
By type: scroll: identify 18 (26.1%); potion of water: water 9 (13.0%); tool: lamp or magic lamp 6 (8.7%); tool: bag of holding 6 (8.7%); scroll: enchant armor 4 (5.8%); gem or stone: touchstone 3 (4.3%); gem or stone: luckstone 3 (4.3%); tool: unicorn horn 2 (2.9%); scroll: enchant weapon 2 (2.9%); armor: dwarvish mithril-coat 1 (1.4%); other: tins 1 (1.4%); scroll: Identify 1 (1.4%).

First holy dip of the game, all games with a dip, 220 games: scroll 77 (35.0%); other potion 37 (16.8%); tool 35 (15.9%); potion of water 30 (13.6%); gem or stone 10 (4.5%); quest artifact (invocation) 8 (3.6%); armor 5 (2.3%); weapon 5 (2.3%); ring 4 (1.8%); spellbook 4 (1.8%); food 3 (1.4%); other 1 (0.5%); amulet 1 (0.5%).
By type: scroll: identify 30 (13.6%); potion of water: water 30 (13.6%); scroll: enchant armor 14 (6.4%); other potion: extra healing 12 (5.5%); tool: lamp or magic lamp 11 (5.0%); tool: bag of holding 10 (4.5%); tool: unicorn horn 9 (4.1%); other potion: full healing 8 (3.6%); gem or stone: luckstone 7 (3.2%); scroll: enchant weapon 6 (2.7%); other potion: gain ability 6 (2.7%); scroll: blank paper 5 (2.3%).

Median turn of the first holy dip of each kind (games recorded from the start, at least 5 games):

* scroll: identify: turn 8858.5 (quartiles 5316.0 to 13059.0), 42 games
* scroll: unidentified: turn 10368.5 (quartiles 7786.5 to 13024.0), 6 games
* tool: turn 10589.5 (quartiles 5039.75 to 14803.5), 44 games
* gem or stone: turn 11228.5 (quartiles 7623.25 to 14668.75), 40 games
* potion of water: turn 12055 (quartiles 7924.0 to 26873.0), 27 games
* scroll: blank paper (unlabeled): turn 13223 (quartiles 8988.0 to 15838.0), 7 games
* scroll: remove curse: turn 13495.0 (quartiles 7057.5 to 23547.0), 26 games
* scroll: enchant weapon: turn 14539.0 (quartiles 8015.25 to 20336.0), 30 games
* scroll: enchant armor: turn 14775.5 (quartiles 7987.0 to 23091.0), 28 games
* other potion: gain ability: turn 16716.5 (quartiles 12097.25 to 23183.75), 26 games
* spellbook: turn 18309 (quartiles 14570.0 to 22023.0), 9 games
* scroll: scare monster: turn 18823.5 (quartiles 7637.0 to 21974.5), 8 games
* scroll: genocide: turn 18936.0 (quartiles 15050.0 to 28923.25), 16 games
* other potion: see invisible: turn 20745 (quartiles 18812.0 to 31861.0), 5 games
* weapon: turn 21025.5 (quartiles 11094.0 to 27810.0), 12 games
* armor: turn 21731 (quartiles 7415.0 to 26822.0), 13 games
* other potion: extra healing: turn 24193.0 (quartiles 14052.5 to 34405.0), 18 games
* other potion: enlightenment: turn 24742 (quartiles 19240.0 to 35447.0), 5 games
* other potion: restore ability: turn 27520.0 (quartiles 17934.25 to 34121.5), 8 games
* other potion: full healing: turn 27916.0 (quartiles 21593.5 to 39807.75), 14 games
* other potion: gain level: turn 28282.0 (quartiles 22895.5 to 42653.5), 8 games
* scroll: blank paper: turn 34577 (quartiles 19619.0 to 42491.0), 9 games
* other potion: healing: turn 35145.5 (quartiles 26992.0 to 47681.5), 8 games
* scroll: charging: turn 36515.5 (quartiles 26794.0 to 47987.0), 10 games
* ring: turn 43585.5 (quartiles 34743.25 to 52267.5), 10 games
* amulet: turn 43650.0 (quartiles 36565.0 to 52376.0), 6 games
* other potion: gain energy: turn 45952 (quartiles 39405.0 to 56977.5), 7 games
* scroll: taming: turn 47268 (quartiles 46433.0 to 55167.0), 5 games
* quest artifact (invocation): turn 47592.5 (quartiles 39587.75 to 53121.5), 6 games
* wand: turn 53943.5 (quartiles 49702.5 to 58401.25), 6 games

## 4. Ranking by type (all classes)

| class | type | dips | games | % games | stack median | units |
|---|---|---|---|---|---|---|
| scroll | identify | 211 | 78 | 14.3% | 1 | 480 |
| potion of water | water | 147 | 89 | 16.3% | 8 | 1515 |
| other potion | extra healing | 141 | 75 | 13.7% | 3 | 687 |
| other potion | full healing | 132 | 79 | 14.5% | 3.0 | 526 |
| scroll | enchant weapon | 105 | 60 | 11.0% | 2 | 266 |
| scroll | enchant armor | 105 | 63 | 11.5% | 2 | 250 |
| scroll | remove curse | 95 | 56 | 10.3% | 2 | 251 |
| other potion | gain ability | 87 | 48 | 8.8% | 1 | 152 |
| tool | lamp or magic lamp | 74 | 49 | 9.0% | 1.0 | 74 |
| tool | unicorn horn | 58 | 52 | 9.5% | 1.0 | 58 |
| gem or stone | luckstone | 50 | 49 | 9.0% | 1.0 | 64 |
| tool | bag of holding | 50 | 41 | 7.5% | 1.0 | 50 |
| scroll | blank paper | 45 | 27 | 4.9% | 8 | 507 |
| scroll | charging | 41 | 34 | 6.2% | 2 | 99 |
| scroll | genocide | 40 | 33 | 6.0% | 1.0 | 52 |
| other potion | restore ability | 36 | 25 | 4.6% | 1.0 | 56 |
| other potion | gain level | 34 | 22 | 4.0% | 1.0 | 59 |
| other potion | healing | 33 | 21 | 3.8% | 4 | 151 |
| scroll | taming | 26 | 23 | 4.2% | 2.5 | 80 |
| ring | levitation | 25 | 23 | 4.2% | 1 | 25 |
| ring | conflict | 24 | 22 | 4.0% | 1.0 | 24 |
| other potion | gain energy | 24 | 21 | 3.8% | 1.0 | 38 |
| scroll | scare monster | 24 | 15 | 2.7% | 1.0 | 34 |
| ring | free action | 23 | 20 | 3.7% | 1 | 23 |
| tool | magic marker | 23 | 14 | 2.6% | 1 | 23 |
| wand | death | 21 | 19 | 3.5% | 1 | 21 |
| spellbook | unidentified | 19 | 8 | 1.5% | 1 | 19 |
| quest artifact (invocation) | Amulet of Yendor | 18 | 13 | 2.4% | 1.0 | 18 |
| amulet | life saving | 18 | 14 | 2.6% | 1.0 | 18 |
| other potion | object detection | 16 | 7 | 1.3% | 2.0 | 42 |
Worn or wielded when dipped (from the dip prompt): {'armor': {'dips': 78, 'marked': {'being worn': 54}}, 'ring': {'dips': 133, 'marked': {}}, 'amulet': {'dips': 48, 'marked': {'being worn': 21}}, 'weapon': {'dips': 59, 'marked': {'wielded': 9, 'in quiver': 1, 'alternate weapon; not wielded': 2}}, 'tool': {'dips': 339, 'marked': {'lit': 28, 'being worn': 4}}}.


## 5. Unholy water (black = cursed, brown = unblessed)

* 120 dips in 53 games from 25 accounts; by class {'potion of water': 18, 'scroll': 75, 'other potion': 24, 'other': 1, 'tool': 2}; top [['scroll: teleportation', 22], ['scroll: destroy armor', 21], ['potion of water: water', 18], ['other potion: gain level', 16], ['scroll: genocide', 13], ['scroll: gold detection', 7], ['other potion: invisibility', 6], ['scroll: confuse monster', 5]]; stack median 3.0, quartiles 1.0 to 5.0, max 17 (n=120).
  * Prowler-1789727886 turn 64702: "What do you want to dip 17 uncursed scrolls of teleportation into? [j or ?*]" then "Your 17 scrolls of teleportation glow with a black aura."
  * antsy-1797268281 turn 52967: "What do you want to dip 17 uncursed scrolls of teleportation into? [i or ?*]" then "Your 17 scrolls of teleportation glow with a black aura."
  * Silvie-1794570390 turn 19036: "What do you want to dip 11 uncursed scrolls of teleportation into? [i or ?*]" then "Your 11 scrolls of teleportation glow with a black aura."
  * rschaff-1783832013 turn 47207: "What do you want to dip 10 uncursed scrolls of blank paper into? [V or ?*]" then "Your 10 scrolls of blank paper glow with a black aura."

## 6. Drinking

* purified_other_source: 24 events in 21 games (20 accounts). e.g. ['Arakanox-1794874283 turn 8160: "You feel purified."']
* awe: 5 events in 4 games (4 accounts). e.g. ['Spelric-1783706748 turn 83070: "You feel full of awe."']
* tastes: 2 events in 2 games (2 accounts). e.g. ['eddiesitnik18-1797145650 turn 40906: "This tastes like water."']
* burns: 2 events in 2 games (2 accounts). e.g. ['pugman-1779031988 turn 2401: "This burns like acid!"']

Throwing holy water and holy water used on monsters leave no distinctive message line in these tables and are not counted. "full of awe" is holy water drunk by a non-chaotic living hero; "purified" follows it when lycanthropy is cured; "burns like acid" is ambiguous (holy water for a chaotic or undead hero, unholy for a lawful one).

## Caveats

* The dip prompt does not name the water, and the effect text names the colour only: a dip with holy water on an already blessed item shows nothing and reads like a plain-water dip. Only dips that changed something are counted: every number is a floor of the bottles used.
* Classes are read from the item name in the glow message, which carries the stack count; worn, wielded or lit state comes from the dip prompt ("(being worn)"), which shows it only for items the hero has identified as such. Cursed-versus-uncursed before the dip is the colour (amber = was cursed).
* Curses-layout pieces repaint old lines; the scan keeps the first sighting inside 30 turns. Non-curses sensitivity: 1517 dips, classes {'scroll': 451, 'other potion': 391, 'tool': 218, 'potion of water': 94, 'ring': 84, 'armor': 56, 'gem or stone': 45, 'weapon': 43, 'quest artifact (invocation)': 33, 'spellbook': 30, 'wand': 28, 'amulet': 27, 'food': 12, 'other': 5}.
* Audit of class "other": [('tins of nurse meat', 2), ('lumps of royal jelly', 1), ('tins', 1), ('potio┌─┐of full healing', 1), ('crysknife', 1), ('Orb of Fate', 1), ('Eye of the Aethiopica', 1), ('worm tooth', 1)].
