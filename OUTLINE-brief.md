# Outline: the ascender brief, in the order things happen

Working outline, not book text. Each section follows the same shape:

1. Stats first: what ascenders do, with n, at which Dlvl, turn, XL and HP, beside near-ascenders where it matters.
2. What ascenders do and do not do.
3. Mechanics and tricks, checked against the C source (strings and line numbers go in HTML comments, not visible prose).
4. Then move on.

Every section opens with one lead figure of ascender stats (the key numbers at a glance), then the text. Figures are built by `tools/fig_NN.py` from the `data/` files, one style across the book (use the dataviz skill), ascenders as the main series and near-ascenders as the comparison, with n on the plot and intervals where the data supports them.

Lead figures planned:
- 0 Timeline: one horizontal strip, each milestone a dot at its median turn with an interquartile bar and the share of ascenders who do it.
- 1 Opening: pet kept by Dlvl, early deaths by role.
- 2 Shops: heat strip of buy, sell and theft rates per 1,000 turns by Dlvl 1 to 15, with Dlvl 2 pet thefts marked.
- 3 Fountains: stacked bars of what is dipped, with sinks as a small panel.
- 4 Vaults: share of known vault levels robbed by Dlvl band.
- 5 Altars: offerings per altar by Dlvl (dot per altar, Minetown highlighted) plus conversion funnel.
- 6 Mines and Minetown: median arrival turn by level with protection price curve.
- 7 Holy water: first-time distribution against milestone ticks.
- 8 Sokoban: completion share and turn range.
- 9 Marker: first-write distribution and what is written.
- 10 Armor: slot by slot ladder of end-state share and enchantment.
- 11 to 13: first-time distributions on the shared turn axis, so the reader sees early, mid, late at a glance.
- 14 to 19: arrival kit by stage (XL, HP, AC) for ascenders against near-ascenders at Quest, Medusa, Castle, Gehennom, invocation.
- 20 What sinks near-ascenders: deaths by stage.
- 21 Ranked list: dot plot of ratios with intervals.

Voice (from WRITING.md and earlier feedback): plain and terse, colons not em-dashes, no (GOOD)/(BAD) labels, no source identifiers in visible prose, draft short.

Order follows the median first-time of each thing, so the farming sections sit where ascenders first start them: holy water (about turn 6,800, early), marker scrolls (about 9,900, early to mid), polypiling (16,000 to 22,000, mid), all before the Quest.

## 0. Timeline overview (one page, one figure)

A strip of the major things most ascenders do, with the median turn and Dlvl, n and the share of ascenders who do it:

| Turn (median) | Thing | Source |
|---|---|---|
| 0 to 1,500 | Gold, first shop sale (~1,900) and purchase (~1,550), pet taken down every staircase | events-progression |
| 1,160 | Enter the Mines | events-progression |
| 1,200 to 2,000 | Early pet-theft window (Dlvl 2 to 3); first Elbereth, first prayer | petshop, events |
| 3,500 | Minetown (temple, shops, protection) | events-progression |
| 6,000 to 7,200 | Altar conversion (XL 7, Dlvl 5); first offering (Dlvl 4, XL 5) | altar, altar2 |
| 6,800 | First holy water made (Dlvl 5, XL 8) | firsts |
| 9,500 to 14,800 | Sokoban in, prize; Mines' End luckstone (13,800) | events-progression |
| 9,900 | First marker scroll written (Dlvl 6, XL 9) | firsts |
| 11,300 to 13,100 | First artifact; first sacrifice gift | events-progression, altar |
| 13,200 to 24,000 | Priest protection (late, from deep gold, vaults, Ludios) | gold-audit |
| 16,100 to 22,400 | First polypile (union and hard evidence) | firsts |
| 24,000 | Quest entry | late1 |
| 25,400 | First wish (dragon scale mail first) | events-progression |
| 30,200 | First genocide (liches first) | events-progression |
| 31,800 | Medusa dies | late1 |
| 37,300 | Gehennom | late2 |
| 46,700 to 53,200 | Candelabrum, Book, invocation | late2 |
| 56,200 to 56,400 | Astral, ascension | late2 |

## 1. The opening (Dlvl 1 to 4)

Stats: pet kept (95 to 97% of departures), first gold, first prayer, Elbereth. Early-death rates by role. What does not separate ascenders.

## 2. Shops (Dlvl 2 to 8, mostly)

- Stats by Dlvl band: items and gold bought, sold, stolen, per 1,000 observed turns (shop-by-level table, to be redone without loop accounts).
- What is bought (count and gold) and sold (count and gold): unidentified potions and scrolls for price ID, food rations, lamps and candles (Izchak), identify scrolls; sold: Mines gear (orcish helms, iron shoes, dwarvish cloaks), gems and spellbooks carry the gold.
- Pet theft: 71 thefts, 46% on Dlvl 2, 66% on Dlvl 2 or 3, median XL 2 to 3, one in four games with the pet in a shop. Mostly the hero stands at the door; 85 to 88% not arranged.
- Gold: shop sales fund the first protection purchase; deeper, vaults and Ludios do (gold audit).
- Credit tricks (own subsection, with a pointer from the temple/protection section): gold dropped in a bag in a shop counts as credit (`donate_gold`), and credit can buy back what was just sold. Two forms: pet carries the bag out (clone), and the sack-only resale loop (every ~4 turns). Who does it: 5 ascender and 11 near-ascender games with 5+ credit lines, 11 accounts in all; about 60% of protection money for the heaviest users (beginnerplayer, efot, bobapplepie), under 5% of all protection gold. A known trick used by a few, not a step on the standard route. Explain the mechanics, the price effect (credit does not change prices), and why it funds early protection.
- Armor purchases: cheap, mostly unidentified appearances, 14 of 53 ascender pieces kept; pet theft as a free BUC check ("moves only reluctantly" as a curse veto).

## 3. Fountains (sinks as an aside)

Stats: fountains seen in 75 of 334 ascender games, 12% of cells used, mostly dips (potions, swords, scrolls), quaffing rare. Excalibur: XL 5, lawful, 1 in 30 (1 in 6 for Knights in this build). Dilution and blank scrolls (leads into sections 7 and 9). Sinks: kick for a ring ("Klunk" then "Flupp"), ring drops for identification, rarely used.

## 4. Vaults

Stats: about one level in five (21%) of known vault levels is robbed; flat across Dlvl; heist, not guard. How vaults are known (noises), how they are entered (dig), why the guard is skipped. Gold per visit.

## 5. Altars (major section)

Stats: first offering around Dlvl 4, turn 6,000 to 7,200; streaks (median 2, 25% reach 4+, max 70 at one altar); where the heavy altars are (Minetown 11 and 18, main dungeon 40 and 35); camping at Minetown (12 offerings over about 3,800 turns). Conversion: 11% and 20% of games with a cross-aligned altar try; 54 to 66% succeed (`rn2(8 + XL) > 5`). BUC testing, gifts (89% of ascenders get an artifact gift), luck, the priest. Temple protection: price about 300 to 500 per level, bought late (median XL 14, Dlvl 12) from deep gold; short note that a few players fund it early with the shop credit trick (see section 2).

## 6. The Mines and Minetown

Stats: Mines in at turn 1,160, Minetown 3,500. Temple, co-aligned or not, protection prices (about 300 to 500 per level), shops (Izchak's), Mines' End luckstone, what is sold off.

## 7. Holy water (turn about 6,800, Dlvl 5, XL 8)

Early, next to the first altar offering. How it is made (altar prayer with water on it, dipping into holy water), the dilute-then-bless pipeline, batch sizes, what is blessed first, what ascenders carry at the end (98%).

## 8. Sokoban

Stats: in at 9,500, prize at 14,800 (88%). Rules, prize choice, what they skip.

## 9. The marker (first scroll about turn 9,900, Dlvl 6, XL 9)

Early to mid. Scrolls blanked at fountains, what is written first (enchant armor, genocide, gold detection), what ascenders write (3.2x depth-matched, dry-outs 3.8x), spellbook writing (rare, mostly Wizards).

## 10. Armor and enchantment

Armor ladder by slot, time to first kept piece, try-ons. Enchantment to +4 (and why, `read.c`), strip before reading, blessed scrolls, holy water, weapon to +5 and +6. Spend, do not hoard.

## 11. Identification and naming

Price ID, naming behaviour (2,130 episodes), gray stones, wands by engrave test.

## 12. Camps and long stays

Where ascenders camp (Sokoban, Mines, temples), how long, why.

## 13. Polypiling and the other pipelines (turn 16,000 to 22,000)

Mid-game: zap polymorph at a dropped pile. First polypile, pile size, sessions, what is destroyed ("shuddering vibrations"), wand source, the wand of polymorph carried at the end (203 of 383). Other pipelines: blank scrolls, protection maxing, nurse dancing, special rooms.

## 14. Mid-dungeon, Quest, Big Room

Quest entry 24,000, leader rejection (near-ascenders fail 28%), nemesis, artifact.

## 15. Wishes and genocide

Wishes by order and timing (first at 25,400; dragon scale mail first; marker wishes 17 to 30% of the second to fourth); genocide order (liches, h, sea monsters).

## 16. Medusa

Stats: killed at 31,800; crossing 20 of 25 levitating or flying; reflection or blindfold; where near-ascenders arrive weaker.

## 17. The Castle

Drawbridge, the wand, wish burst, trapdoor down. What ascenders skip.

## 18. Gehennom

Entry 37,300, 14,400 turns to the invocation, level changes by stairs, level teleport share, Wizard of Yendor (3 to 4 kills), Vlad, the princes (ascenders avoid melee), bones.

## 19. Invocation, Amulet and the Planes

Timeline, kit at the invocation (XL 20, HP 303, AC -38), Astral deaths, life saving not needed.

## 20. What sinks near-ascenders

Deaths by stage, depth-matched differences.

## 21. Ranked by importance

The ranked list, after all sections.

## Data to redo before drafting

- Shop by level, gold ledger and protection traceback without the loop and credit-cloning rounds.
- Spot-check altar identities and the Dlvl 15 to 21 temples.
- Holy water, marker and polypile detectors were checked by reading message context, not screen replay: spot-check on frames. Polypile union is about 55% precise, so use the hard-evidence row.
- Mines and Sokoban sections are thin: the events table has timing but not behaviours.
- Merge the late1, late2 and per-topic catalogs into `data/tricks.json`.
