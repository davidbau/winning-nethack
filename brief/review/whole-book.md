# Whole-book editor review (draft of 2026-12-26)

Scope: assembled brief/brief.md (about 18,700 visible words, 21 chapters), all chapter prose read; lead figures skimmed (timeline-strip, opening-lead, sokoban rendered). Mechanics spot-checked in nethack-c/upstream/src and dat. Nothing under brief/chapters or figures was edited.

## Verdict

The book is accurate in the mechanics (about 35 claims checked, 5 need fixing, listed below) and clean in voice (no em-dashes, no source identifiers, no account names, no contest or judge talk, no GOOD/BAD labels found by grep). Its weak points are editorial: four different cohort definitions never explained to the reader, several numbers that differ between chapters because they come from different data files, a few advice sentences that rest on survivorship, and missing sections the outline promised (ranked list, what sinks near-ascenders, roles and races, early-game contrast).

## BLOCKER

None found that is wrong in the C mechanics. The items below are the closest: they are misleading as written.

### B1. Chapter 02 says nothing separates ascenders in the first 2,000 turns; data/early-summary.md says otherwise
Quoted: "Everyone plays the same first two thousand turns, and nothing in them separates ascenders from the players who nearly made it." and "Once depth is matched, ascenders engrave and pray less per turn, but the intervals include no difference at all".
- early-summary.md (now exists; the TODO in 02 and 09 says it was absent): at turn 2,000 ascenders median XL 5 vs 4, max HP 45 vs 32, AC 2 vs 6 (n 32 vs 430); at 10,000 AC -3 vs -1, HP 80 vs 62. Weak and Faint messages in turns 0 to 5,000: ratio 0.1 and 0.0, intervals exclude 1. Holy altar use 24x, fountain dips 14.6x, bought items 5x in turns 5,000 to 10,000, intervals exclude 1.
- The near-ascender comparison in 02 is true; the ordinary-game comparison is not.
- Replacement for the first sentence: "Near-ascenders play the same first two thousand turns. Ordinary games do not: by turn 2,000 the ascenders are about one experience level ahead (5 against 4), with 13 more hit points and four points better AC, and they are almost never Weak or Fainting from hunger. Sixteen ascender accounts contribute this, so read it as direction." Then add a short paragraph with the pace table (turn 2,000, 5,000, 10,000, 15,000) and the caveat that ordinary games compared at 10,000 and 15,000 are survivors.

### B2. Ch02 and ch13/14 contradict each other on Elbereth
Ch02: ascenders engrave and pray less "but the intervals include no difference at all". Ch13 and ch14: ascenders use Elbereth clusters half as often, "ratio 0.5, interval 0.3 to 0.9", and ch14 says only marker, blank scrolls and Elbereth exclude 1. Source: events-progression.md (ratios 0.67 and 0.44, intervals include 1; engrave events) against pipelines-summary.md (episodes, 0.5 (0.3 to 0.9)). Two measures, both true, never reconciled. Fix: in ch02 say "per engraving prompt the difference is not firm; counted as episodes of three or more it is (ratio 0.5, see Camps)"; or drop the ch02 sentence.

### B3. Ch04 Excalibur odds understated
Quoted: "a non-Knight's chance of getting Excalibur from one fountain is roughly one in ten; a Knight's is about one in three."
- The roll (1 in 30, Knight 1 in 6) happens before the water damage, which is correct. Per dip the fountain dries at 1 in 6 while the sword is still rusting (the half-chance early return after damage, then 1 in 3), and 1 in 3 only after it is thoroughly rusty (three dips). Working that through: Knight about 49%, others about 13%.
- Replacement: "From one fountain a non-Knight has roughly one chance in eight and a Knight about one in two, since a rusting sword is the reason the fountain survives most dips." (fountain.c dipfountain, dryup.)

## MAJOR

### M1. Cohorts are never defined for the reader
Counts that look like the same thing but are not: 383 ascensions and 571 near-ascenders (dumplogs, ch00 figure, ch07, ch16, ch19, ch20); 334 and 460 (recording games: ch04, ch06, ch10, ch14 table, ch13); 335 and 607 (xlogfile cohort of games 1,000+ turns by accounts with at most 100 such games: ch09 "335 ascensions in the cohort", ch14 "280 of 335 ... 274 of 607"); 377 near-ascenders who entered Gehennom (ch19, ch20). "Ordinary" (ch01, ch02) is defined only in data/early-summary.md. Partial recordings are mentioned chapter by chapter ("lower bound") but never explained once.
Fix: a half-page "How to read the numbers" after the timeline chapter (or as its last section): the three cohorts with n, the definition of ascender / near-ascender / ordinary, what a recording piece is (most are late-game; only 8 ascensions are whole), what "lower bound", "depth-matched ratio" and "interval" mean. Then each chapter can drop its own explanations.

### M2. Numbers that differ between chapters (see table below). The ones a reader will notice
- Dragon scale mail as first wish: ch10 "a third of ascenders", ch16 "42%" (events-story.md says 32%). Pick the livelog value (42%, requests naming scale mail) and say what it counts; change ch10 to "four in ten".
- Marker share of second, third and fourth wishes: ch10 "17%, 24% and 30%"; ch16 17%, 26%, 30% (and 7% first, 39% fifth). Use the ch16 numbers (computed from the same livelog as the first-wish time).
- First sacrifice gift: ch00 "13,100" (events-progression) against ch06 and ch13 "12,800 / 12,815" (dumplog). Use 12,800 or label ch00.
- Gehennom entry 37,300 (ch00, livelog) against 37,400 (ch19, dumplog quartiles); invocation 53,000 (ch00) against 53,200 (ch20); Candelabrum 46,700 (ch20) against the 46,600 livelog. All small, but one book should use one file. Recommend the livelog throughout or the dumplog throughout and say so once in the method section.
- First holy water share: ch00 "at least 63%", ch08 "62%" (20 of 32 = 62.5).
- Altar totals: ch06 "the most at one altar is 70" against ch13 "the longest run at one altar was 41 offerings" (total against streak, unlabelled).

### M3. Protection "paid late" rests on a mismatch of samples
ch00 text and figure give first purchase 13,200 (12 games recorded from turn 1) and "across all purchases ... 27,800 at XL 14: the money comes late". The all-purchase median is dominated by late-game recording pieces (the ascender recordings are mostly late), so it measures where recordings are, not when ascenders pay. Ch07 heading "The priest is paid late" and the line "Ascenders typically came back at XL 14 with about 6,000 gold" inherit this. The advice that follows ("Buy early if you can... If you cannot, do not scrape for it: ascenders did not") is then partly self-contradicting.
Replacement: "In the 12 ascender games recorded from the start, the first purchase is at turn 13,200 (Dlvl 8); near-ascenders buy at 4,700. Later purchases in the recordings are bigger and deeper (median 6,100 gold at XL 14), but most late recordings come from late games, so do not read that as a schedule."

### M4. Chapter 11: magical armor "gains a point one time in three" is true only for an uncursed scroll
Quoted: "Magical armor ... at +3 gains a point one time in three. So you read at +3 to reach +4, and with magical armor you may need three scrolls to do it."
read.c seffect_enchant_armor: s = (4 - spe)/2, plus 1 if not magical, plus 1 if blessed; at +3 magical uncursed s = 0 (gain 1 with chance 1 in spe = 1 in 3); magical blessed s = 1 (always gains 1). The same chapter says blessed scrolls are the normal choice, so the "three scrolls" worry is mostly void. Replacement: "With an uncursed scroll magical armor at +3 gains a point only one time in three; a blessed scroll always gives it. Read blessed." Also "ascenders stop at +4" then reads as a rule rather than the 3 in 4 evaporation (explained, fine).

### M5. Chapter 18 drawbridge survival "none otherwise"
Quoted: "you get a 5 in 8 chance to escape if you are flying, 3 in 8 if levitating, and none otherwise, with 3 taken off at the portcullis."
dbridge.c: after e_missed fails, the hero standing in the portcullis square gets e_jumps (4 in 10, minus 2 in the wall, so 2 in 10; minus more if confused or stunned) to leap clear. Replacement: "...and otherwise none, except that in the portcullis square you also get a 2 in 10 chance to jump clear." (Span case: a lowered span crushes the unmissed hero outright; a raised span has no hero on it.)

### M6. Missing explanation: where the first wishes come from
Median first wish 23,700, 63% of ascenders wish before Medusa dies, median five wishes, "3 more once in Gehennom". Ch16 and ch18 discuss only the Castle wand and the Amulet (one wish on first pickup, verified in allmain.c). A reader asks: what gave the wish at turn 9,200 (the lower quartile)? Candidates the book never names: magic lamps, fountain demons (ch04 mentions the chance), thrones, wishing from a djinni bottle. Check which of these the livelog text shows and add a short "Where wishes come from" subsection with counts, or state that the data cannot say.

### M7. Sokoban: two statistics that do not support the sentence they are in
- "The three in ten who did break one went on to win anyway." Every ascender won by definition. Delete, or say "Rule breakers also ascended, but the data cannot say how many others died from the lost Luck."
- "Only two ascensions came out of the 14,270 games that never went in." The 14,270 are all games of 1,000+ turns in the xlog cohort, most of which died long before Sokoban. As an odds statement it is meaningless. Replace with "Two of the 335 ascensions never entered Sokoban."
- Also: "Go in at experience level 6 or higher" is advice with no data behind it; ascenders enter at 9,500 turns (about XL 9). Say what ascenders do and give the reason (top floor difficulty), not a threshold the data did not measure. Also "four floors deeper than the entrance" should be "four levels beyond the Oracle-side staircase, three beyond the entry floor" (dungeon.c example: entry floor difficulty depth + 2, top floor + 8, entrance depth fixed).

### M8. Wrong cross-links
- ch08 "See [Fountains](#fountains)": no such id; the heading is "Fountains and sinks". Fix: add {#fountains} to the ch04 heading or link #fountains-and-sinks. This is the only broken anchor of 16 distinct targets used.
- ch10 "the holy-water pipeline starts from (see [Polypiling and the other pipelines](#polypiling-and-the-other-pipelines))" and ch13 "making holy water on the altar (see Polypiling ...)" point to the wrong chapter; both should link [Holy water](#holy-water).
- Chapters 10, 11, 14 link forward to each other, but ch04 mentions "the marker" before it is introduced and ch10 refers to "second wish" before the wish chapter without a link.

### M9. Chapter 14 re-explains holy water
"What they are" repeats ch08's making and using, with the same 6,800 number. Cut to one sentence and a link. The same holds for: gray stones (ch02, ch12; also pointed to in ch01), sinks (ch04 and ch12 "Rings and sinks", which is a two-sentence stub), shop armor and the pet curse test (ch03 and ch11, same 28 episodes, same 53 pieces and 14 kept), altar offering mechanics (ch06 "Sacrificing well" against ch13 "How the camp works": the 12-per-point drain, the 1 in 6 gift, luck cap, all twice), first-offering turn (ch00, ch06, ch13), marker blank-paper dips (ch04, ch10), farlook and travel rates (ch01, ch12). About 1,000 words can go.

### M10. Chapter 15 "while your own god is angry"
Quoted: "offer a corpse on another god's altar while your own god is angry". pray.c offer_different_alignment_altar tests ugod_is_angry(), which is a negative alignment record, not the anger counter. Say "while your alignment record is negative". Ch06 states this correctly ("A negative alignment record changes the rite entirely").

### M11. Gehennom prayer advice is incomplete
Ch19: "Prayer does not help here: the game tells you your god 'can't help you'." pray.c: in Gehennom, after that message, the god is angered if your alignment record is 0 or less or rnl(record) is nonzero (angrygods also zeroes protection). Add "and it will usually anger him: do not pray in Gehennom at all".

### M12. Chapter 12 duplicates ch01 and offers little; "Identification" has no identification data
The chapter itself says "There is no safe measure of identification in this data". The lead figure and first paragraph restate ch01's travel and farlook rates. The useful content (price table, gray stones, engrave test) is mechanics and stands without the stats. Retitle "Prices, stones and wands", drop the duplicated stats, add the formula note that the sell offer is 1/2 (1/3 with dunce cap, Tourist below 15 or visible shirt), and that unidentified goods sell at 3/4 of that for one shopkeeper in four (shk.c set_cost; the chapter has this).

## MINOR

- Ch00 audit comment claims "The text says both" for first wish 23,700 and 25,400. Visible text gives only 23,700 (consistent across ch00 and ch16, and recomputed by me from late2-timeline.json: 351 ascender games, median 23,736, quartiles 9,101 and 36,969; near 429 games, 13,210). The audit comment should say so.
- Ch00 table lists first polypile 22,400 "(16,100 to 33,000)". Data: hard-evidence median 22,400 (quartiles 16,130 to 32,965, n=9). The 16,100 coincides with the loose reading's median, which ch14 also quotes; add "n=9" to the table cell so no one confuses the two.
- Ch00: "At almost every stage ... the near-ascenders arrive earlier": exception is first polypile (37,500, n=8). Say so or drop "almost".
- Ch00 "Enter the Quest 24,100" invites reading the Quest as done at 24,000; ch15 shows the leader accepts at about 32,400 and the Bell comes at 34,400. Add "leader accepts hero" (32,400) to the strip or the table.
- Ch01 "30%" farlook of priests for near-ascenders; cmds-summary.md has 29%.
- Ch02 "They pray seldom" compares ascender rate per 1,000 turns with near-ascender rate; lower prayer rate is also a mark of a game that does not run into trouble. Fine as description, not as advice, and the "What to do" ("pray at Weak... wait about 1,000 turns") is mechanics-based, which is right.
- Ch02 pet advice ("Walk with the pet until Minetown") rests on data showing no difference (events-progression: "no sign it matters"). Keep it as an opinion and say it is one.
- Ch03 "Stand at the door and let the pet shop": 28% theft rate per game with a pet visit, but 71 thefts do not show it helps win. Say it is cheap loot, not a winning habit. Also "shop credit trick... nearly everyone who wins skips it" is fine.
- Ch04 "four giant eels beside the bridge" (ch18): castle.lua places two giant eels at each end of the moat (x=5 and x=57); only two flank the drawbridge.
- Ch05 vault gold: "The recorded takes run higher than this, and I could not explain why." Either explain (several visits per vault, gold dropped by the guard) or cut: the sentence invites distrust.
- Ch07 "(a spell of clairvoyance)": it is temporary clairvoyance, not a spell. Say "a stretch of clairvoyance".
- Ch08 "The game's luck protection is skipped for this dip": unclear and I could not find what it refers to; the dip always works. Delete the clause.
- Ch09 "four floors deeper than the entrance": see M7.
- Ch13 "Camps ... about a third each" (figure caption) against text "Sokoban and the Mines are 32% each": the caption says altars; the text says Mines. Align.
- Ch14 table: the "marker writing 7.2" ratio and ch10 "3.2 times as often" are different measures (runs of four writes against writes per turn). Add one sentence in ch14 under the table.
- Ch16 "Genocide L before you go down the Castle trap doors": check against the 30,200 median (Medusa at 31,800, Castle later): fine, but state that most ascenders genocide first liches before Medusa.
- Ch17: "Ascenders ... no recorded ascender died on her level" is true of recordings only (and an ascender can't die and ascend, unless life saved): tautology. The informative contrast is the 10% against 36% below a third of HP.
- Ch19: "Twenty-two near-ascender games ended with a quit during the descent; do not be one of them" is a cheap line. Cut.
- Ch20: "every recorded near-ascender who reached the Astral Plane died there" (true: 77 of 77, by definition near-ascender = did not ascend). Survivorship again: the question is why, and the chapter answers (Riders, 42 of 77).
- Passive or stat-heavy openings: ch17, ch18, ch19 and ch20 each begin "What the numbers say" with a wall of percentages; lead with the practical consequence first.

## Table: numbers that appear in two or more chapters

| Number | Where | Status |
|---|---|---|
| 383 ascensions / 571 near | ch00 fig, 07, 16, 19, 20 | consistent (dumplog cohort) |
| 334 / 460 recording games | ch04, 06, 10, 13, 14 | consistent; different cohort from above |
| 335 / 607 cohort | ch09, ch14 | third cohort, undefined; 607 appears nowhere else |
| Mines entry 1,160; Minetown 3,500 (near 1,200 / 3,270) | ch00, 02, 07 | consistent |
| First prayer about 2,000, Elbereth 1,200, first purchase 1,550, first sale 1,900 | ch00, 02 | consistent |
| Pet with hero 96% / 95% | ch02, fig | consistent; fig also shows 94% Dlvl 10 to 14 |
| Holy water first 6,800, XL 8, Dlvl 5 (n=27) | ch00, 08, 14 | consistent; share 63% (ch00) vs 62% (ch08) |
| Marker first 9,900 (n=15), 14 of 32 | ch00, 10 | consistent |
| Marker ratio 3.2 vs 7.2 | ch10, ch14 | different measures, not labelled in ch14 |
| Marker share of 2nd to 4th wish | ch10 17/24/30; ch16 17/26/30 | CONFLICT |
| First-wish DSM | ch10 "a third"; ch16 42% | CONFLICT |
| First wish 23,700 (near 13,200) | ch00, 16 | consistent; 25,400 only in data file |
| First protection 13,200 (n=12), later 27,800 | ch00, 07 | both stated; see M3 |
| First altar offering 7,200 / 6,000 | ch00, 06, 13 | consistent (7,243 vs 7,200 rounding) |
| First artifact gift 12,800 vs 13,100 | ch06, 13 vs ch00 | CONFLICT |
| Artifact gift 277 of 312 (89%) | ch06, 13 | consistent |
| Luckstone 13,800, prize 14,800; 88% | ch00, 07, 09 | consistent; ch09 297/335 and ch07 338/383 both 88% |
| Blessed luckstone 90% vs 67% | ch07, 09 | consistent |
| Heaviest altar 70 offerings vs 41-run | ch06, 13 | different measures, unlabelled |
| Camps 62 vs 55 | ch07, 09, 13, 14 | consistent |
| Armor 53 pieces, 14 kept, 28 pet episodes | ch03, 11 | consistent, duplicated text |
| Quest entry 24,000/24,050/24,100 | ch00, 15 | rounding |
| Gehennom 37,300 vs 37,400; invocation 53,000 vs 53,200 | ch00 vs 19, 20 | small CONFLICT (livelog vs dumplog) |
| Astral 56,200; ascension 56,400 | ch00, 20 | consistent |
| 99% Vlad, 48% near | ch19 | single |
| Bell 34,400 | ch00 text, fig | consistent |
| XL at Castle, Medusa etc. | ch17, 18, 19, 20 | each single, but all "first arrival seen" with the late-recording bias flagged in each; one general sentence in the method section would do |

Definition drift: "near-ascender" is defined fully only in ch15; ch00 gives a shorter form; ch09 and ch14 use a different one (xlog cohort: Medusa, Gehennom or Dlvl 20) without saying it is not the dumplog set. "Ordinary" is never defined in prose. "Lower bound" appears in about ten chapters, each time explained in a different way. "Camp" is defined twice (ch07 and ch13).

## Claims checked in C (whole-book spot checks, beyond the chapter reviewers)

Correct: Excalibur 1 in 30 and Knight 1 in 6, XL 5 (fountain.c, the outline's concern is settled); Sokoban top-floor prize: bag percent(75) in one map and percent(25) in the other, hence one in two overall (soko1-1.lua, soko1-2.lua), so ch09's correction of the three-in-four folklore stands; protection quote base 150 to 250 per peak level, cheapskate +40, quan = gold / (3 x base), 2 to 4 points on first purchase (priest.c); one Minetown variant in seven is Orcish Town (minetn-1, range 7); dryup 1 in 3 and the warned-fountain rule; polypile shudder odds 1/8, 1/12, 1/3, wands 1/3, halved above four, 5% resist (zap.c obj_shudders, obj_unpolyable); wand of wishing recharge gives 2 and explodes on a second charge (read.c, lim 1); Amulet wish once (allmain.c); conversion chance (XL+2)/(XL+8) and negative alignment rite (pray.c); gift chance 1/(6+2 gifts x artifacts) (pray.c bestow_artifact); sink kick odds (4/5 Klunk, 1/15 pudding, about 1/22 demon, about 3% ring); vault guard at 30 turns then every 15, vault gold 51 to 50+100 x depth; two-weapon start costs (20-Dex)/20 and penalties -9/-7/-5/-3; nemesis hoards the Bell (makemon.c); Quest has 5 or 6 levels; Medusa asleep, six electric eels only in medusa-2; Castle wand in locked chest with gain level, burned Elbereth and cursed scare monster, five trap doors, Castle floor pit only (dig.c: bottom level); invocation sequence and the cursed-Book, lit-Candelabrum, bell-age-under-5 rules (spell.c, apply.c); candelabrum burn time halved off the vibrating square (apply.c, age rounded up); demon summon chances (mon.c msummon); Elbereth ignored by @, uniques, minotaurs, shopkeepers, peacefuls, blind; attacking from it erases it and costs 5 alignment (rnd(5) when record is 5 or less) only if the target would respect it or is peaceful (mon.c setmangry); Gehennom teleport block (teleport.c); invocation chill vs "amiss" vs raise dead and the 1 in 3 master lich or nalfeshnee (spell.c).

Needs the fix above: Excalibur odds (B3), magical-armor scroll odds (M4), drawbridge jump (M5), angry god wording (M10), Gehennom prayer (M11).

## Figures (lead figures skimmed)

- timeline-strip: legible, honest axis (0 to 70,000), n and share columns present, median-only rows marked. Improvements: add n for the median-only rows (blank now, the TODO in the audit); add "leader accepts" (32,400) and "first protection" caveat; separate near-ascender n (diamonds have none); the row order puts "first polypile" (22,400, n=9) above "first wish" though its sample is tiny: grey the row or add n in the label.
- opening-lead: clear; role panel is a good graphic. The note that early deaths before turn 1,000 are missing is in the figure but not in the text. The pet-kept panel has a different x-range from 80% to 100% so the 95 against 99% gaps look big; state the share in the caption.
- sokoban: honest 0 to 100 axis; the 88% against 81% gap has no interval (the text admits this); the third panel is a different cohort and the label says so. Fine.
- Not opened (skimmed names only): others should be checked for the same n-on-plot rule.

## What a first-time reader is lost on

- What an "ascender" and a "near-ascender" are, and that the data are partial recordings; first stated in ch00 in one clause, not defined.
- "Depth-matched ratio" is used from ch02 on, explained nowhere.
- Dumplog versus recording versus livelog: three sources, never named for the reader.
- Why a book of advice keeps saying "this is not what separates winners": good honesty, but the reader needs the promise reset: the book's list is what ascenders do, not proven causes.

## Does the book deliver its promise?

Partly. "What ascenders do by stage" is delivered chapter by chapter, with the timeline strip as spine. "What they do not do" is delivered unevenly (ch02, ch07, ch12 say it well; later chapters rarely do). The book lacks a place that says what actually separates ascenders (marker, genocide, wishes after the Valley, the Medusa and Castle kit) in one view; the outline's ranked list was meant to do that and does not exist. The data (events-progression.md "Ranked by importance") already has it.

## Missing sections

1. Ranked list (outline section 21; events-progression.md ranking: marker 3.2x, genocide 3.1x, full kit, blessed bag/holy water/luckstone, Sokoban and luckstone, unicorn horn 1.7x/1.5x, gifts, holy water 1.9x (interval includes 1), life saving carried but not used, pet).
2. What sinks near-ascenders (outline section 20): the book scatters it (Medusa petrification, Castle minotaur 35 and drawbridge 14, Gehennom deaths by level, Astral Riders); one summary page with a deaths-by-stage figure.
3. Roles and races: only the early-death/ascension-rate-by-role figure in ch02. Add what role changes (Elbereth for Samurai?), not a role guide: ascension share by role with n (Caveman 5.0% of 317, Tourist 3.7% of 995, Valkyrie 1.3%, Wizard 1.1%) and a clear warning that choice of role confounds it.
4. Early ordinary-versus-ascender contrast (data/early-summary.md): the pace table, Weak/Faint, and by-turn milestones (temple entered 68% against 34% by turn 5,000; Sokoban entered by 5,000: 100% of games reaching it against 38%).
5. Elbereth: data/elb2-summary.md does not exist; data/extras-summary.md and extras-elbereth.json are used in ch13 only. Elbereth needs one section (what it stops, I looked for the 3.6 rule that a scared monster has a 1 in 7 chance of erasing the engraving and did not find it in this 5.0 source (monmove.c distfleeck only makes the monster flee), so the book is right to omit it; a dust engraving still scuffs when monsters walk on it and when you fight; ascenders use it half as often; used for work 17% against 7%).
6. Unicorn horn and life saving: both are on the data's ranked list and absent from the book.
7. Prayer by stage after the first prayer (what ascenders do about the timeout in the mid-game; ch02 covers only the early prayer).
8. Fort Ludios, the Big Room and the Oracle appear only as asides.
9. Practical advice per stage that a reader can follow: a one-page "checklist by turn range" at the end that mirrors ch00 (the current ch00 "What to do with this" is only a paragraph).
10. Glossary or a short note on Luck, which drives half the chapters (Sokoban, altars, wishes, holy water, prayer) without a single place that explains how Luck and the prayer timeout interact.

## Length and balance

About 1,200 to 1,800 visible words per chapter, evenly spread; ch06, ch07, ch08 and ch03 are the longest. Ch00 (1,185 words) and ch09 (1,237) are tight; ch12 and ch13 are the weakest per word. Total about 18,700 visible words against 45,000 planned in WRITING.md: shorter than the stated target but fits "terse". After cutting about 1,000 words of duplication and adding the missing sections (about 2,500 words), about 20,000.

## Proposed final table of contents

Part 1: Orientation
0. The shape of a winning game (strip and table)
0a. How to read the numbers (cohorts, partial recordings, ratios) [new]
1. The nethackrc and the commands ascenders use more
Part 2: Dlvl 1 to 10, turns 0 to 15,000
2. The opening: Dlvl 1 to 4 (with the early ordinary-versus-ascender contrast [revised])
3. Shops
4. Fountains and sinks
5. Vaults
6. The Mines and Minetown (move before Altars: reached first)
7. Altars (with camps merged in: drop ch13 as a separate chapter)
8. Holy water
9. Sokoban
10. The marker
Part 3: The long middle, turns 15,000 to 35,000
11. Armor and enchantment
12. Prices, stones and wands (was Identification)
13. Polypiling and the other pipelines
14. The Quest
15. Wishes and genocide (with a new "where wishes come from")
Part 4: The descent
16. Medusa
17. The Castle
18. Gehennom
19. The invocation and the planes
Part 5: Putting it together
20. What sinks near-ascenders [new]
21. Roles and races [new]
22. Ranked by importance (with unicorn horn and life saving) [new]
23. A checklist by stage [new]
