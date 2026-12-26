# Analytics inventory (2026-12-26)

What exists today: 195 scripts in `tools/` (about 1.6 MB), 147 files in `data/` (174 MB, of which two copies of the 77 MB xlog), 21 brief figure scripts, and on quadro (`~/nao`, 32 cores, 60 GB RAM) 14 GB of ttyrec pieces (10,559 files: 10,435 `.ttyrec`, 124 `.bz2`), 3.3 GB of per-piece event tables under `events/`, 954 dumplogs and the xlog. Nothing here is committed. This page is the map: what each group of scripts does, what duplicates what, what is wrong, and what is superseded.

## 1. Data on disk

| Where | What | Size | Notes |
|---|---|---|---|
| quadro `~/nao/ttyrec-cache/` | one file per recording piece, `account-<start>.ttyrec[.bz2]` | 14 GB, 10,559 files | raw layer; only about 1,192 are in the 794-game ascender/near-ascender cohort, about 1,892 in the commands comparison |
| quadro `~/nao/dumplogs/` | `account.<starttime>.txt`, 954 files (383 ascensions, 571 near) | 22 MB | final inventory, attributes, skills, "Major events", dungeon overview |
| quadro `~/nao/xlog500.txt`; local `data/xlogfile.nh500`, `data/xlog-now.nh500` | NAO 5.0 xlogfile | 75 to 78 MB each | **three copies, three dates**; scripts read different ones |
| quadro `~/nao/events/raw/` | per-piece message tables from `events_extract.py` (1,192 files) | most of 3.3 GB | produced by an 80x24 replay (see defects) |
| quadro `~/nao/events/tab/` | per-game trick events from `events_detect.py` (795 files) | | |
| quadro `~/nao/events/<topic>/` | scan outputs, ledgers, spot-check dumps for 30 topics (altar, altar2, armor, armorbuy, cmds, coverage, credclone, early, elb2, extras, firsts, fix, gold, kitskills, late1, late2, loopwatch, ludios, more, nemesis, optional, petsfood, petshop, pipelines, prayer, raw2, rolegroups, scenes, shopbag, shopgold2, sizeaudit) | | no manifest, no versions; some topics hold several generations |
| quadro `~/nao/events/raw2/` | native-size re-extraction of a 200-piece sample (size audit) | small | the only native-size data so far |
| local `data/*.{md,json,txt}` | products: 33 summaries, 105 json, 12 txt, plus xlogs and dumplog copies | 174 MB | what the chapters read |
| local `rcfiles` (research/nao-rcfiles in maud repo) | 136 rc files | | used by `cmds_rc.py` |

## 2. Scripts by topic

Stages: **fetch**, **scan** (per piece or per game extraction from ttyrecs or raw tables), **analyze** (join, cohort, stats), **report** (markdown/json products), **figure**, **spot** (replay a sample and check), **one-off**. Inputs on quadro are `~/nao/...`.

| Topic | Scripts (stage) | Reads | Writes | Used by brief chapter |
|---|---|---|---|---|
| core cohort and xlog | `cohort_util`, `brief_xlog` (lib), `analyze`, `adjust`, `timeline` (analyze) | xlog, dumplogs | `data/analysis.json`, `adjusted.json`, `timeline.*` | roles and races, timeline, old book |
| events (the first pass) | `events_extract` (scan, 80x24 replay), `events_detect`, `events_fix`, `events_more` (scan), `events_analyze`, `events_matched`, `events_report`, `events_story_data` (analyze/report) | ttyrec pieces; raw tables | `events/raw`, `events/tab`, `data/events-*.{md,json}`, `data/tricks.json` | timeline, opening, many |
| fetch | `nao_grab` | alt.org (generic UA) | ttyrec-cache, dumplogs | all |
| extras and pipelines | `extras_extract`, `extras_farms`, `extras_farms2`, `extras_elbereth`; `pipelines_scan`, `pipelines_analyze`, `pipelines_verify` | raw tables, pieces | `data/extras-summary.md`, `data/pipelines-summary.*` | holy water, marker, camps, polypile |
| firsts | `firsts_scan`, `firsts_analyze` | raw tables | `data/firsts-*` | timeline, holy water, marker, polypile |
| gold and shops | `gold_ledger`, `gold_audit_extract`, `gold_audit_analyze`, `gold_analyze`; `shopbag_ledger/analyze/screens`; `shopgold2_extract/windows/gold/analyze/report` | raw tables, dumplogs | `data/gold-*`, `shopbag-*`, `shopgold2-*` | shops, Mines and Minetown, vaults |
| pets and shop theft | `petshop_detect/replay/analyze/report/containers/spot`; `credclone_replay/detect/analyze`; `loopwatch_tape/scan/rounds/md/misc/view` | raw tables, pieces | `data/petshop-*`, `credclone-*`, `loopwatch-*` | shops |
| armor | `armor_extract/ledger/screens/end/enchant_*/report/analyze/lib`; `armorbuy_extract/acq/buc/pet/routes/routes2/vocab/spot/lib` | raw tables, screens, dumplogs | `data/armor-*`, `armorbuy-*` | armor and enchantment, shops |
| altars | `altar_*` (superseded), `altar2_extract/analyze` | raw tables, dumplogs | `data/altar2-*` | altars, Mines and Minetown |
| fountains and vaults | `optional_replay/fs/fs_analyze/vault/vault_analyze/spot` | pieces, gold audit | `data/optional-*` | fountains, vaults |
| commands and early game | `cmds_scan/analyze/dump/rc`; `coverage_scan/analyze/dumplog/topics/brief`; `early_scan/analyze/report/spot` | raw text of pieces, rc files, dumplogs | `data/cmds-*`, `coverage-*`, `early-*` | nethackrc and commands, opening |
| Elbereth | `elb2_scan/analyze/extra/fs/spot` | pieces | `data/elb2-*` | opening, camps |
| role groups | `rolegroups_lib/static/rec/elb/report` | xlog, dumplogs, scans | `data/rolegroups-*` | roles and races |
| prayer, pets and food, kit and skills | `prayer_*` (5), `petsfood_*` (3), `kitskills_*` (6) | scans, dumplogs | `data/prayer-*`, `petsfood-*`, `kitskills-*` | prayer, pets and food, kit |
| late game | `late1_detect/analyze`, `late2_detect/analyze/milestones/timeline/spot`; `nemesis_*` (5); `ludios_*` (4) | dumplogs, raw tables, pieces | `data/late1-*`, `late2-*`, `nemesis-*`, `ludios-*` | Quest, wishes, Medusa, Castle, Gehennom, invocation, Ludios |
| scenes | `scene_render/size/build/find/pick/peek/resolve/stats` | pieces | `brief/scenes/*` | scenes in chapters |
| size audit | `sizeaudit_*` (12) | all pieces | `data/sizeaudit-*`, `events/raw2` | cross-cutting |
| figures and build | `brief_fig_00..20`, `brief_svgkit*`, `brief_late_data`, `brief_figs`, `brief_assemble`; legacy `fig_*`, `figures`, `svgkit`, `assemble` | `data/*.json` | `brief/figures/*.svg`, `brief/brief.md` | all |

Counts by stage (name-rule, approximate): analyze 64, scan/extract 53, figure 32, spot-check 19, shared-lib 14, report 9, build 3, fetch 1 (195).

## 3. Duplicated logic

| Logic | Where it is repeated | Consequence |
|---|---|---|
| Cohort and group definition (turns >= 1000, accounts with <= 100 such games, ascended / near / ordinary) | 19 scripts parse the xlog themselves; `cohort_util.py` and `brief_xlog.py` are two libraries | three xlog copies, two near-ascender variants, silent drift (see defects) |
| Near-ascender test (`defeated_medusa`, `entered_gehennom`, maxlvl >= 20) | about 28 scripts, in at least three spellings | one of them is wrong |
| Account-resampled intervals / bootstrap | about 35 scripts, each its own loop and seed | intervals not reproducible; different resample counts |
| Wilson interval | `analyze.py`, `brief_svgkit.py`, `brief_svgkit_late.py`, `brief_svgkit_timeline.py` | four copies |
| ttyrec record reader (`<III` header) | `events_extract`, `cmds_scan`, `petsfood_scan`, `scene_render`, `elb2_spot`, `prayer_spot` | six readers; only some handle `.bz2` |
| pyte replay at a fixed 24x80 | `events_extract` and everything that imports it (armor_screens, extras_extract, petshop_replay, optional_replay, pipelines_verify, spot checks) | see defects |
| Status-line parsing (`T:`, `HP:`, `AC:`, `Xp:`, `Dlvl:`) | `events_extract`, `scene_render`, `coverage_scan`, `ludios_pieces`, `sizeaudit_t*` | row 22 and 23 hard-wired |
| Message regex libraries | spread over `events_detect`, `events_fix`, `events_more`, `late*_detect`, `*_scan` | the same message (e.g. "You begin praying") matched with different patterns |
| Game-to-piece join (piece start versus xlog starttime) | each scanner | exact-match in some, window in others |
| Ledger items (armor stems, item names) | `armor_lib`, `armorbuy_lib` | two vocabularies |

## 4. Known defects

1. **80x24 replay on larger terminals.** The size audit (`sizeaudit_dist`, `events/sizeaudit/dist4.json`) infers sizes for 10,294 pieces: only 232 (2%) fit 80x24; 7,979 are taller and wider, 1,966 wider only, 117 taller only (97.7% exceed 80x24; the inference is a lower bound). In the 1,047 cohort recording pieces, 880 are taller and wider and 139 wider only. 7,475 pieces are tty, 341 curses, 2,478 unclassified; 3,357 use DEC graphics. `events_extract.py` fixes `ROWS, COLS = 24, 80`, reads status from rows 22 and 23 (line one of the status is lost on taller terminals), clamps right-aligned menus, and wraps long messages differently. Everything built on `events/raw` (1,192 pieces) and every scanner that imports `events_extract` is affected until re-extracted at native size. `sizeaudit_*` and `events/raw2` (200 pieces) measure and start to repair this. The scene tools relay frames to 80x24 correctly (about 83% of frames clean).
2. **`brief_xlog.py` tests `killed_medusa`**; the xlog field is `defeated_medusa` (964 occurrences, none of the other). Its near-ascender set therefore loses the Medusa killers. It feeds `brief_fig_09` (Sokoban) and `brief_fig_14` (polypile); check those two figures.
3. **Elbereth:** `extras_elbereth` and the `engrave_elb` detector in `early_scan` undercounted by 16 to 56 times (split typed letters); `elb2_*` matches the "Elb" prefix and replaces them. `rolegroups_elb` still reads the old list.
4. **`cmds_dump.py`** misses "(weapon in right hand)" and "(weapon in left hand)": the wield and swap tables from it are wrong; `kitskills_dump` and `rolegroups_static` parse it correctly.
5. **Shop and gold tables** (`shopbag_*`, `gold_*` sales and credit rows, protection traceback) were contaminated by credit-cloning and resale loops; `shopgold2_*` replaces them. The clone detector is only partly validated.
6. **Early detectors** (`kick`, `eat_done`, `pray_good`, `gray_see`, `gray_pick`, `engrave_elb`, `fountain_quaff`, `shop_enter`) failed spot checks and are excluded from rankings.
7. **Late-game detectors** (`late1_*`, `late2_*`) have no screen-replay precision measurement.
8. **Altar identities** (`altar2`) are not spot-checked on frames; "main temples" at Dlvl 15 to 21 are suspicious.
9. **First-prayer spot check** ran on the first scan, not the deduplicated one.
10. **Seeds:** bootstrap calls use unseeded or ad hoc seeds, so intervals change run to run.
11. **One-account dominance:** several tallies are dominated by one account (altar-water prayers 59%, Ludios gold 72%, Elbereth 91%); analyses that report pooled rates must also report account shares. This is a method rule, not a bug.
12. `tools/gold_audit_analyze.py.bak` and `tools/__pycache__` are stray files.

## 5. Superseded: old to new

| Old | Replaced by | Keep? |
|---|---|---|
| `shopbag-*`, sales/credit rows of `gold-summary.md`, protection rows of `gold-audit.md` | `shopgold2-summary.md`, `shopgold2-detail.md` | archive old tables; keep `shopbag_ledger` (imported) |
| Elbereth in `extras-summary.md`, `early-summary.md` (engrave_dust proxy) | `elb2-summary.md` | archive old Elbereth rows |
| `altar-summary.*`, `altar-spotcheck.txt` | `altar2-summary.md`, `altar2-analysis.json` | archive |
| first-wish, holy-water, polypile and conversion medians in `events-progression.md` and `pipelines-summary.md` | `firsts-summary.md`, livelog (`late2-timeline.json`), `altar2-summary.md` | keep the rest of events-progression |
| credit-cloning "none found" in `petshop-summary.md` | `credclone-summary.md`, `shopgold2-summary.md` | keep theft counts |
| weapon/swap rows in `cmds-summary.md` | `kitskills-summary.md`, `rolegroups-summary.md` | fix `cmds_dump`, then archive |
| all numbers from `events/raw` | native-size re-extraction | after migration |
| `tools/assemble.py`, `figures.py`, `fig_*`, `svgkit.py` | stay: they build the old 18-chapter book (`chapters/`) | keep, move under `legacy/` later |

**Safe to archive now** (no imports, no brief use): `loopwatch_misc`, `loopwatch_view`, `late1_quest_sig`, `late1_quest_text`, `nemesis_cov`, `nemesis_list`, `nemesis_trace`, `gold_audit_analyze.py.bak`, `altar_extract/analyze/spot`, `extras_elbereth` (after the registry cites elb2), `shopbag_analyze`, `shopbag_screens`.

## Appendix: every script

"Status": current = feeds the brief now; superseded/defect = see the note; legacy-book = feeds the old 18-chapter book in chapters/; one-off = safe to archive. Stage is assigned by a name rule and is approximate.

| script | topic | stage | lines | status |
|---|---|---|---|---|
| adjust.py | core | analyze | 56 | legacy-book |
| altar2_analyze.py | altar2 | analyze | 378 | current |
| altar2_extract.py | altar2 | scan/extract | 170 | current |
| altar_analyze.py | altar | analyze | 248 | superseded by altar2_analyze |
| altar_extract.py | altar | scan/extract | 95 | superseded by altar2_extract (altar identity) |
| altar_spot.py | altar | spot-check | 45 | superseded by altar2 checks |
| analyze.py | core | analyze | 110 | legacy-book |
| armor_analyze.py | armor | analyze | 160 | current |
| armor_enchant_analyze.py | armor | analyze | 187 | current |
| armor_enchant_extract.py | armor | scan/extract | 52 | current |
| armor_end.py | armor | analyze | 39 | current |
| armor_extract.py | armor | scan/extract | 140 | current |
| armor_ledger.py | armor | analyze | 180 | current |
| armor_lib.py | armor | shared-lib | 38 | current |
| armor_report.py | armor | report | 94 | current |
| armor_screens.py | armor | spot-check | 61 | current |
| armorbuy_acq.py | armorbuy | analyze | 95 | current |
| armorbuy_buc.py | armorbuy | analyze | 90 | current |
| armorbuy_extract.py | armorbuy | scan/extract | 128 | current |
| armorbuy_lib.py | armorbuy | shared-lib | 52 | current |
| armorbuy_pet.py | armorbuy | analyze | 120 | current |
| armorbuy_routes.py | armorbuy | analyze | 66 | current |
| armorbuy_routes2.py | armorbuy | analyze | 75 | current |
| armorbuy_spot.py | armorbuy | spot-check | 73 | current |
| armorbuy_vocab.py | armorbuy | analyze | 30 | current |
| assemble.py | core | build | 10 | legacy-book |
| brief_assemble.py | brief | build | 11 | current |
| brief_fig_00.py | brief | figure | 81 | current |
| brief_fig_01.py | brief | figure | 21 | current |
| brief_fig_02.py | brief | figure | 64 | current |
| brief_fig_03.py | brief | figure | 24 | current |
| brief_fig_04.py | brief | figure | 55 | current |
| brief_fig_05.py | brief | figure | 17 | current |
| brief_fig_06.py | brief | figure | 70 | current |
| brief_fig_07.py | brief | figure | 65 | current |
| brief_fig_08.py | brief | figure | 59 | current |
| brief_fig_09.py | brief | figure | 31 | current |
| brief_fig_10.py | brief | figure | 21 | current |
| brief_fig_11.py | brief | figure | 18 | current |
| brief_fig_12.py | brief | figure | 18 | current |
| brief_fig_13.py | brief | figure | 17 | current |
| brief_fig_14.py | brief | figure | 26 | current |
| brief_fig_15.py | brief | figure | 25 | current |
| brief_fig_16.py | brief | figure | 38 | current |
| brief_fig_17.py | brief | figure | 25 | current |
| brief_fig_18.py | brief | figure | 27 | current |
| brief_fig_19.py | brief | figure | 31 | current |
| brief_fig_20.py | brief | figure | 25 | current |
| brief_figs.py | brief | build | 11 | current |
| brief_late_data.py | brief | shared-lib | 35 | current |
| brief_svgkit.py | brief | shared-lib | 240 | current |
| brief_svgkit_altars.py | brief | shared-lib | 52 | current |
| brief_svgkit_late.py | brief | shared-lib | 151 | current |
| brief_svgkit_timeline.py | brief | shared-lib | 62 | current |
| brief_xlog.py | brief | shared-lib | 18 | DEFECT: tests "killed_medusa", the xlog field is "defeated_medusa": near-ascender set loses the Medusa killers (used by brief_fig_09, brief_fig_14) |
| cmds_analyze.py | cmds | analyze | 86 | current |
| cmds_dump.py | cmds | analyze | 42 | weapon parse misses "(weapon in right hand)" / "(weapon in left hand)": use kitskills_dump / rolegroups_static |
| cmds_rc.py | cmds | analyze | 57 | current |
| cmds_scan.py | cmds | scan/extract | 94 | current |
| cohort_util.py | core | shared-lib | 15 | current |
| coverage_analyze.py | coverage | analyze | 44 | current |
| coverage_brief.py | coverage | analyze | 43 | current |
| coverage_dumplog.py | coverage | scan/extract | 70 | current |
| coverage_scan.py | coverage | scan/extract | 112 | current |
| coverage_topics.py | coverage | analyze | 43 | current |
| credclone_analyze.py | credclone | analyze | 102 | current |
| credclone_detect.py | credclone | scan/extract | 209 | current |
| credclone_replay.py | credclone | scan/extract | 80 | current |
| early_analyze.py | early | analyze | 176 | same caveat as early_scan |
| early_report.py | early | report | 120 | same caveat as early_scan |
| early_scan.py | early | scan/extract | 104 | engrave_elb / fountain_quaff / kick / eat_done / pray_good / gray_* / shop_enter detectors unreliable (see early-spotcheck); Elbereth superseded by elb2 |
| early_spot.py | early | spot-check | 24 | current |
| elb2_analyze.py | elb2 | analyze | 133 | current |
| elb2_extra.py | elb2 | analyze | 56 | current |
| elb2_fs.py | elb2 | analyze | 28 | current |
| elb2_scan.py | elb2 | scan/extract | 99 | current |
| elb2_spot.py | elb2 | spot-check | 44 | current |
| events_analyze.py | events | analyze | 93 | current |
| events_detect.py | events | scan/extract | 226 | current |
| events_extract.py | events | scan/extract | 197 | current |
| events_fix.py | events | scan/extract | 165 | current |
| events_matched.py | events | analyze | 134 | current |
| events_more.py | events | scan/extract | 83 | current |
| events_report.py | events | report | 109 | first-wish, first-holy-water, polypile and conversion medians superseded by firsts / altar2 / livelog numbers |
| events_story_data.py | events | analyze | 94 | Elbereth and prayer rows superseded by elb2 / prayer |
| extras_elbereth.py | extras | scan/extract | 132 | Elbereth counts superseded by elb2 (old counts 16 to 56 times too low) |
| extras_extract.py | extras | scan/extract | 43 | current |
| extras_farms.py | extras | scan/extract | 147 | current |
| extras_farms2.py | extras | scan/extract | 129 | current |
| fig_00.py | fig | figure | 109 | legacy-book |
| fig_08.py | fig | figure | 63 | legacy-book |
| fig_09.py | fig | figure | 24 | legacy-book |
| fig_14.py | fig | figure | 25 | legacy-book |
| fig_15.py | fig | figure | 11 | legacy-book |
| fig_16.py | fig | figure | 34 | legacy-book |
| fig_17.py | fig | figure | 19 | legacy-book |
| fig_killers.py | fig | figure | 9 | legacy-book |
| fig_mines.py | fig | figure | 13 | legacy-book |
| fig_opening.py | fig | figure | 16 | legacy-book |
| figures.py | core | figure | 101 | legacy-book |
| firsts_analyze.py | firsts | analyze | 100 | current |
| firsts_scan.py | firsts | scan/extract | 78 | current |
| gold_analyze.py | gold | analyze | 207 | sales and credit rows superseded by shopgold2_gold |
| gold_audit_analyze.py | gold | analyze | 417 | sales and protection traceback superseded by shopgold2_gold; source mix for pickups still valid |
| gold_audit_extract.py | gold | scan/extract | 368 | current |
| gold_ledger.py | gold | scan/extract | 395 | current |
| kitskills_analyze_a.py | kitskills | analyze | 211 | current |
| kitskills_analyze_b.py | kitskills | analyze | 94 | current |
| kitskills_dump.py | kitskills | analyze | 54 | current |
| kitskills_report.py | kitskills | report | 49 | current |
| kitskills_scan.py | kitskills | scan/extract | 52 | current |
| kitskills_wear.py | kitskills | analyze | 59 | current |
| late1_analyze.py | late1 | analyze | 626 | current |
| late1_detect.py | late1 | scan/extract | 413 | current |
| late1_quest_sig.py | late1 | scan/extract | 18 | one-off |
| late1_quest_text.py | late1 | scan/extract | 24 | one-off |
| late2_analyze.py | late2 | analyze | 414 | current |
| late2_detect.py | late2 | scan/extract | 266 | current |
| late2_milestones.py | late2 | scan/extract | 54 | current |
| late2_spot.py | late2 | spot-check | 43 | current |
| late2_timeline.py | late2 | analyze | 127 | current |
| loopwatch_md.py | loopwatch | report | 43 | current |
| loopwatch_misc.py | loopwatch | scan/extract | 16 | one-off |
| loopwatch_rounds.py | loopwatch | analyze | 26 | current |
| loopwatch_scan.py | loopwatch | scan/extract | 29 | current |
| loopwatch_tape.py | loopwatch | scan/extract | 24 | current |
| loopwatch_view.py | loopwatch | scan/extract | 10 | one-off |
| ludios_dumplog.py | ludios | analyze | 71 | current |
| ludios_order.py | ludios | analyze | 41 | current |
| ludios_pieces.py | ludios | scan/extract | 98 | current |
| ludios_scan.py | ludios | scan/extract | 82 | current |
| nao_grab.py | nao | fetch | 118 | current |
| nemesis_analyze.py | nemesis | analyze | 24 | thin wrapper |
| nemesis_cov.py | nemesis | scan/extract | 18 | one-off |
| nemesis_list.py | nemesis | scan/extract | 8 | one-off |
| nemesis_scan.py | nemesis | scan/extract | 104 | current |
| nemesis_trace.py | nemesis | scan/extract | 14 | one-off |
| optional_fs.py | optional | analyze | 84 | current |
| optional_fs_analyze.py | optional | analyze | 69 | current |
| optional_replay.py | optional | scan/extract | 83 | current |
| optional_spot.py | optional | spot-check | 27 | current |
| optional_vault.py | optional | scan/extract | 108 | current |
| optional_vault_analyze.py | optional | analyze | 57 | current |
| petsfood_analyze.py | petsfood | analyze | 195 | current |
| petsfood_scan.py | petsfood | scan/extract | 97 | current |
| petsfood_spot.py | petsfood | spot-check | 43 | current |
| petshop_analyze.py | petshop | analyze | 189 | credit-cloning verdict (zero) was wrong: superseded by credclone_*; theft counts still valid |
| petshop_containers.py | petshop | analyze | 52 | current |
| petshop_detect.py | petshop | scan/extract | 156 | current |
| petshop_replay.py | petshop | scan/extract | 69 | current |
| petshop_report.py | petshop | report | 97 | same as petshop_analyze |
| petshop_spot.py | petshop | spot-check | 33 | current |
| pipelines_analyze.py | pipelines | analyze | 269 | holy-water first times superseded by firsts; polypile from firsts hard-evidence row |
| pipelines_scan.py | pipelines | scan/extract | 144 | current |
| pipelines_verify.py | pipelines | spot-check | 94 | current |
| prayer_analyze.py | prayer | analyze | 225 | current |
| prayer_extra.py | prayer | analyze | 48 | current |
| prayer_scan.py | prayer | scan/extract | 155 | current |
| prayer_spot.py | prayer | spot-check | 65 | current |
| prayer_timeout.py | prayer | analyze | 22 | current |
| rolegroups_elb.py | rolegroups | analyze | 33 | current |
| rolegroups_lib.py | rolegroups | shared-lib | 55 | current |
| rolegroups_rec.py | rolegroups | analyze | 212 | current |
| rolegroups_report.py | rolegroups | report | 211 | current |
| rolegroups_static.py | rolegroups | analyze | 177 | current |
| scene_build.py | scene | scan/extract | 68 | current |
| scene_find.py | scene | spot-check | 35 | current |
| scene_peek.py | scene | spot-check | 17 | current |
| scene_pick.py | scene | spot-check | 42 | current |
| scene_render.py | scene | shared-lib | 334 | current |
| scene_resolve.py | scene | spot-check | 17 | current |
| scene_size.py | scene | shared-lib | 48 | current |
| scene_stats.py | scene | spot-check | 37 | current |
| shopbag_analyze.py | shopbag | analyze | 97 | tables superseded by shopgold2 (bag buy-backs and credit loops contaminated them) |
| shopbag_ledger.py | shopbag | scan/extract | 141 | current |
| shopbag_screens.py | shopbag | spot-check | 41 | current |
| shopgold2_analyze.py | shopgold2 | analyze | 208 | current |
| shopgold2_extract.py | shopgold2 | scan/extract | 68 | current |
| shopgold2_gold.py | shopgold2 | scan/extract | 440 | current |
| shopgold2_report.py | shopgold2 | report | 95 | current |
| shopgold2_windows.py | shopgold2 | scan/extract | 49 | current |
| sizeaudit_compare.py | sizeaudit | analyze | 146 | current |
| sizeaudit_dist.py | sizeaudit | analyze | 46 | current |
| sizeaudit_downstream.py | sizeaudit | analyze | 37 | current |
| sizeaudit_equiv.py | sizeaudit | spot-check | 16 | current |
| sizeaudit_exposure.py | sizeaudit | analyze | 41 | current |
| sizeaudit_extract.py | sizeaudit | scan/extract | 244 | current |
| sizeaudit_select_raw2.py | sizeaudit | analyze | 26 | current |
| sizeaudit_size.py | sizeaudit | shared-lib | 103 | current |
| sizeaudit_tcheck.py | sizeaudit | spot-check | 33 | current |
| sizeaudit_tscan.py | sizeaudit | scan/extract | 19 | current |
| sizeaudit_tscan_report.py | sizeaudit | report | 27 | current |
| sizeaudit_xtab.py | sizeaudit | analyze | 30 | current |
| svgkit.py | core | shared-lib | 105 | current |
| timeline.py | core | analyze | 51 | legacy-book |

