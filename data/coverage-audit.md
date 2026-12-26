# Coverage audit: what ascenders do, in order, against what the brief says

Built 2026-12-26 from: the 954 dumplogs (383 ascensions, 571 near-ascenders; `data/coverage-dumplog.json`), a keyword scan of 1,892 ttyrec pieces (373 accounts with 2,000+ observed turns: 52 ascender, 130 near, 191 ordinary; `data/coverage-msgs.json`, and `coverage-msgs-early.json` restricted to Dlvl 1 to 14 with 27, 95 and 191 accounts), the 129-trick catalog (`data/tricks.json`), and the current draft chapters (`brief/chapters/*.md`, visible prose only). Scripts: `tools/coverage_dumplog.py`, `coverage_scan.py`, `coverage_analyze.py`, `coverage_topics.py`, `coverage_brief.py`.

How to read it:
- "Share" for dumplog rows is the share of the 383 ascensions (near-ascender share beside it). For message rows it is the share of accounts that show the message at least once, so it is a lower bound.
- Message-scan ratios against ordinary players are confounded by stage (ascenders spend their time at Dlvl 25+). The `hear` sounds and corpse-eating rows in the full-game table mostly measure that. The early table (Dlvl 1 to 14) is the fairer one, though its ascender n is small (27 accounts).
- Keyword coverage is crude: "mentions" counts visible-prose hits, not whether the point is made well.

## 1. Chronological checklist

| Stage | What ascenders do | Share of ascenders (near, ordinary) and source | In the brief? | Worth a mention? |
|---|---|---|---|---|
| Start | Set up rc, travel and farlook, pickup menu | travel 84% of accounts, farlook 84% (cmds) | 01 | yes, done |
| Start | Keep the pet near, swap places | pet swap 96% (all groups equal) | 02 (one line) | no difference, skip |
| Start | Eat rations, avoid Weak/Faint | Faint 7% vs 34% ordinary early; Weak 30% vs 36% (msgs-early). Food ration eaten by 70 to 77% of ascender accounts vs 93% ordinary | 02 (hunger separator) | yes: needs a food paragraph |
| Early | Feed the pet, let it fight, use whistle | pet eats on screen 70%; no ascender difference; whistle carried by 42% (32%) at the end | no | one pet section: see 4 |
| Early | Elbereth | 62% of accounts by turn 5,000 (elb2) | 02, 13 | done |
| Early | Price-ID, sell Mines gear and gems, buy lamps and rations | shops: 99.5% enter a shop | 03 | done |
| Early | Stethoscope on unknown monsters | 82% of ascender accounts vs 34% near, 26% ordinary (early; ratio 34, interval 9 to 110); 53% carry one at the end | no | yes |
| Early | Camera flash to blind | 78% vs 28% near, 24% ordinary early; 26% carry one | no | maybe: one line under combat tools |
| Early | Charging scrolls read | 85% vs 21% near, 6% ordinary (prompt, early); 19% carry blessed charging in the bag | 10 and 16 (mentions of charging) | check it is explained as a habit |
| Early | Dip into fountains; blank scrolls | 96% of accounts show a dip prompt early vs 49% ordinary (ratio 31) | 04 | done |
| 1,000 to 3,500 | Mines, Minetown | 99.7%, 99.5% | 07 | done |
| 3,500 to 7,000 | Temple entered, altar used, offerings | temple 96% of accounts vs 68% ordinary | 06, 07 | done |
| 6,000 to 10,000 | Holy water, first marker writing | holy water 56% of ascender accounts vs 13% ordinary by turn 15,000; marker prompt 78% vs 13% | 08, 10 | done |
| 7,000 to 15,000 | Sokoban, prize (49% amulet of reflection, 39% bag of holding) and luckstone 88% | 99.2%, prize 88% | 09 | done |
| Early to mid | Sit on thrones | sit prompt in 33% of accounts (near 42%, ordinary 12%); throne room seen by 30% | 16 (throne wishes) | one line |
| Early to mid | Treasure zoos, beehives, graveyards | zoo seen by 56% (34%, 15%); beehive 50% full-game | no | one line under gold and food (royal jelly 4% of ascenders end with some) |
| Mid | Dig down with wand or pick-axe, trapdoors | dig messages 31% (29%, 16%); 70% fall through a trap door | 05, 07, 19 | exists |
| Mid | Take off and put on armor with a plan | remove prompt 96% vs 55% ordinary early (ratio 77); wear 100% | 11 | done |
| Mid | Remove curse, reading blessed | remove curse effect shown 96% vs 25% ordinary early | 11, 12 | done |
| Mid | Eat giants and trolls | troll corpse eaten by 40% of accounts (28% near, 4% ordinary); hill giant 15%; flesh golem 31% vs 0%; gelatinous cube 48% | no | yes: food section (strength, intrinsics) |
| 13,000 to 25,000 | Priest protection | see 07 | 07 | done |
| Mid | Polypile, polymorph objects | 83% of ascenders polymorphed an object vs 56% near (dumplog conducts) | 14 | done (note: the 83% is the better number than the zap detector) |
| Mid | Change form (self-polymorph) | 41% of ascenders changed form (near 49%) | no | one paragraph: how and why |
| 20,000 to 25,000 | Quest, nemesis | 99.7% enter; nemesis kill 99% | 15 | done |
| 23,000 to 32,000 | Wishes (5 on average; 8% used none) | prompt 92% vs 15% ordinary; 31% wished for an artifact | 16 | done |
| 25,000 to 32,000 | Genocide | 87% genocided something (near 58%); only 12% never | 16 | done |
| 30,000 | Medusa | killed 99% | 17 | done |
| 32,000 to 37,000 | Castle, wand of wishing | wand in the bag at the end 29% (17%) | 18 | done |
| 33,000 to 50,000 | Demon princes | Orcus 97%, Juiblex 97%, Baalzebub 66%, Asmodeus 62%, Yeenoghu 50%; bribed Asmodeus 36% (17%), Baalzebub 31% (16%) | 19 (thin) | yes: bribing is 0 mentions |
| 33,000 to 50,000 | Vlad, Candelabrum, Bell, Book | 99% each | 19, 20 | done |
| 33,000 to 50,000 | Fort Ludios (Croesus killed) | 43% (25%) | 05 | thin |
| 40,000 to 53,000 | Invocation, Wizard of Yendor killed 3 to 4 times | 99.7% (22%) | 20 | check the Wizard section is explicit |
| 53,000 to 56,000 | Astral, Riders (Famine 66%, Death 54%, Pestilence 55%), high priest of Moloch 51% | 20 | done |
| Whole game | Carry a unicorn horn | 99% (94%) | no | yes: essential and not mentioned |
| Whole game | Carry a lizard corpse | 59% (50%) | no | yes: stoning |
| Whole game | Wand of death (88% vs 42%), wand of teleportation (85% vs 64%), ring of conflict (76% vs 36%), amulet of life saving (77% vs 15%) | dumplog inventory | partial | yes: a late-game "carry" list |

## 2. Missing from the brief, ranked

By how many ascenders do it and how much they differ from the others:

1. **Food and eating** (no chapter): ration, lembas and K-ration use, giants and trolls for strength, faint and Weak avoidance. 100% of accounts eat.
2. **Unicorn horn:** 99% carry one. 0 mentions.
3. **Stethoscope:** 82% of accounts use it early (ratio 34). 0 mentions.
4. **Wand of death and wand of teleportation:** 88% and 85% carry them (42% and 64% near). 0 mentions.
5. **Bribing demon princes:** 36% and 31%. 0 mentions.
6. **Lizard corpse and the stoning cure:** 59% carry one. 0 mentions.
7. **Ring of conflict:** 76% carry one (36% near). 1 mention.
8. **Life saving amulet:** 77% (15% near), used in 65% of ascensions ("life would have been saved"). 3 mentions.
9. **Pets** (no chapter): see 4 below.
10. **Prayer and Luck** (no chapter; being analysed).
11. **Resistances and intrinsics by stage** (being analysed).
12. **Skills and weapons** (being analysed).
13. **Magic lamp:** 61% carry one (32% near), 65% of accounts rub one. 2 mentions.
14. **Camera:** flash to blind: 26% carry, 78% use it early.
15. **Treasure zoos and beehives** as gold and food sources.
16. **Self-polymorph:** 41% changed form.
17. **Atheist, vegan and other conducts:** 1 to 4% each. Not worth it.

## 3. In the brief but done by few ascenders (candidates to cut or shrink)

- Credit trick (3 accounts) and pet shoplifting: keep the pet-steals-from-shops facts because they are against common wisdom, but cut the loop details.
- Vault heist (about 21% of known vault levels).
- Sink rings and kicks (10% of ascender accounts).
- Spellbook writing (5 ascender games), Excalibur gifts (3 gifts), altar conversion (6% of cross-aligned games succeed).
- Riding: 8% of accounts.
- Early Sokoban rule breaking (about a third break a rule): fine, but short.

## 4. Food, pets, prayer, intrinsics

- **Food.** No chapter. Data in hand: 70 to 77% of ascender accounts eat food rations (ordinary 93%), lembas 52% (31% ordinary), cram 29%. Weak or Faint is rare for ascenders. The most-eaten corpses are ordinary ones early (rothe, lichen, newt, jackal, gnome), then trolls, giants and golems late. An analysis of hunger state and what rescues it is not done.
- **Pets.** No chapter. The pet-related facts we have: swap places 96% (same for all), eats on screen 65 to 70%, riding 8%, "sad feeling" (pet lost) shown by 46% of ascender accounts against 15% ordinary (early 37% vs 15%): ascenders lose pets more often or go on without them. First pet kill and pet feeding times are not measured; pet kills did not match in the scan (pattern needs checking).
- **Prayer and Luck.** An analysis is running. Brief mentions prayer in 02, 07 and 19.
- **Intrinsics.** An analysis is running. End-state shares are known (fire, poison, cold 99%; sleep 99%; shock 97%; magic resistance 98%; very fast 98%; reflection 83%; see invisible 83%; free action 75%).

## 5. Files

- `data/coverage-dumplog.json`: ascender and near-ascender tallies of Major events, inventory, bag contents, conducts, final attributes.
- `data/coverage-msgs.json`, `data/coverage-msgs-early.json`: per-key account shares, median rates per 1,000 turns and pooled ratios with account-resampled intervals.
- `data/coverage-topics.json`, `data/coverage-brief.json`: topic and trick coverage against the draft.
