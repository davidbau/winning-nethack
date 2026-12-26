# Analytics pipeline: design

Status: proposal, 2026-12-26. Nothing in `tools/` or `data/` has been moved. See `INVENTORY.md` for what exists.

## Goals

1. New ttyrecs, dumplogs and xlog rows can be added at any time and only the affected work reruns.
2. Every number in the brief traces to one rerunnable script and one data version.
3. When a refresh changes a number, we get a list of the chapters that quote it.
4. The current results survive the migration: each migrated analysis is checked against today's `data/*.json`.
5. The book build never depends on quadro: the local machine builds from `data/` alone.

## Layers and contracts

```
raw  ->  manifest  ->  scan (cached)  ->  cohort  ->  analysis  ->  registry  ->  figures + chapters
```

### a. Raw layer and manifest

Raw stays where it is: ttyrecs, dumplogs and the xlog on quadro. We add two tables, kept on quadro and mirrored (small) to `data/manifest/`:

- `pieces.jsonl`, one row per ttyrec: `piece_id` (file stem, `account-<unix start>`), `path`, `bytes`, `sha1`, `first_turn`, `last_turn`, `rows`, `cols`, `iface` (tty, tty3, curses), `decgraphics`, `account`, `game_key`, `from_start` (first turn <= 300), `ingested`. Size comes from the size audit's `infer_size`.
- `games.jsonl`, one row per xlog row: `game_key` (`account`, `starttime`), role, race, align, outcome, turns, `maxlvl`, achievements, dumplog path, `cohort` (see c), `observed_turns`, `n_pieces`.

`piece_id` to `game_key` is one join rule in one place: same account and piece start inside [starttime, endtime] of an xlog row (today each scanner joins its own way). `python3 -m analytics ingest` reads new files, hashes them, appends to the manifest and never rewrites old rows. The xlog is a single file, `~/nao/xlog500.txt`; `data/xlogfile.nh500` and `xlog-now.nh500` become fetched copies with a recorded date.

### b. Scan layer

A **detector set** is a module `analytics/detectors/<topic>.py` with `NAME`, a list of detectors (name, regex or function, schema) and a `VERSION` that is the sha1 of its source plus the replay-core version. Running it on a piece writes `~/nao/analytics/scan/<NAME>/<VERSION>/<piece_id>.jsonl`. A piece is scanned only if that file is missing, so:

- a new piece scans alone;
- editing one detector set rescans only that set;
- the replay core change (say a fix to relayout) bumps every version and rescans everything, on purpose.

The **replay core** (`core/replay.py`) is the one place that reads a ttyrec (handling `.bz2`), replays it at the piece's **native size** with pyte, and yields a stream of frames: `(t_real, turn, dlvl, hp, mhp, ac, xl, hunger, conditions, message rows, screen)`. Status parsing uses the layout found by the size inference (last two non-empty rows, not rows 22 and 23). Text-only detectors (the `cmds_scan` family that read the raw byte stream) use the same reader and may skip screen work. A relayout function (from `scene_render`) produces the 80x24 view for scenes and spot checks.

**Event record schema:** `{piece, game, t (turn), real_t, dlvl, branch, xl, hp, mhp, ac, det (detector name), x (text), ...fields}`. One schema for all topics; per-topic fields go in named keys.

Scans run on quadro, sharded by piece over the 32 cores (the pattern the scanners already use: `OUT SHARD NSHARDS`).

### c. Cohort layer

`core/cohort.py` is the only definition of groups, used by every analysis. It exposes `games()` with fields: `group` in {ascended, near, ordinary, other}, `role_group` (fighters, casters, skirmishers, weak starts, with the Monk placement as a parameter), `account_cap_ok`, `observed_turns`, `from_start`. The definitions are written once, in code and in the appendix of the book:

- **cohort:** games of 1,000 or more turns by accounts with at most 100 such games;
- **ascended:** `death == ascended`;
- **near-ascender:** not ascended and (`defeated_medusa` or `entered_gehennom` in `achieveX`, or `maxlvl >= 20`);
- **ordinary:** 5,000+ turns, ended above Dlvl 20, never entered Gehennom.

Changing a definition bumps a `COHORT_VERSION` that invalidates analyses (not scans).

### d. Analysis layer

One module per topic in `analytics/analyses/<topic>.py` with `INPUTS` (detector sets, dumplog parts, cohort fields), `run(ctx)` and `OUTPUTS` (`data/<topic>-summary.json` and `.md`). `core/stats.py` holds the shared methods: account-resampled bootstrap with a fixed seed and a stated number of resamples, per-account medians, one-account-share reporting, Wilson interval, depth-matched ratio. Analyses read only scan output, cohort and dumplogs. Each result row carries `n_games`, `n_accounts` and `top_account_share`. An analysis reruns only when an input's version or the set of pieces in its cohort changed (a stamp file `data/.stamps/<topic>.json` holds input hashes).

### e. Registry, figures, chapters

`data/registry.json`: key to `{value, text, lo, hi, n, n_accounts, source (analysis, script, data version)}`, written by each analysis through `register(key, ...)`. Keys are short and stable (`altar.minetown.heavy.asc`, `pray.first.median_turn.asc`).

- Figure scripts read the registry or the topic JSON, never raw tables.
- Chapters cite headline numbers as `{{num:key}}`; `brief_assemble.py` expands them to the registry text (for example "7,200") and fails on an unknown key. Numbers not yet tagged are listed by `python3 -m analytics untagged`, which scans chapters for numerals so tagging can proceed chapter by chapter.
- `python3 -m analytics changes` compares the previous registry snapshot with the new one and prints keys whose value moved beyond a threshold (default 5% or an interval no longer overlapping) together with the chapters that cite them. That list is the revision to-do after each refresh.

### f. Refresh workflow

```
python3 -m analytics refresh [--topics a,b] [--no-scan]
  1 ingest     new ttyrecs, dumplogs, xlog rows -> manifest
  2 scan       missing (piece, detector-set, version) on quadro, sharded
  3 pull       small scan summaries and topic JSON -> local data/_work
  4 analyze    topics whose inputs changed
  5 registry   rewrite registry.json, snapshot the old one
  6 figures    tools/brief_figs.py (only figures whose inputs changed)
  7 report     data/CHANGELOG.md entry: data version, n_pieces, n_games, new accounts, changed keys, chapters to revise
```

`data/VERSION.json` holds `{date, n_pieces, n_games, n_xlog_rows, manifest_sha1, cohort_version}`. Every figure and summary file embeds it in a header comment, so a stale chapter number shows its data date.

Quadro runs steps 1 to 4 (the raw is 14 GB there and the scan tables are 3.3 GB and growing); the laptop runs 5 to 7 from small JSON pulled over ssh. The ssh alias and paths live in `analytics/config.toml` (`mode = "quadro"` or `"local"`), so the same commands work in either place.

## Directory layout

```
analytics/
  README.md  DESIGN.md  INVENTORY.md  config.toml  __main__.py (cli)
  core/        paths  manifest  ttyrec  size  replay  relayout  cohort  stats  rx (message regexes)  registry  cache
  detectors/   cmds  prayer  altar  shop  pets  food  armor  kit  late  ...   (one module per set)
  analyses/    one per topic (current topics: see INVENTORY)
  figures/     brief_fig_NN.py + svg helpers (moved from tools/)
  tests/       fixtures (3 pieces + a 20-row xlog + 2 dumplogs), golden/
  regress/     legacy-snapshots/ (copies of today's data/*.json) + compare.py
  archive/     superseded scripts and data, with a README of what replaced them
data/          products only (summary.{json,md}, registry.json, VERSION.json, CHANGELOG.md, manifest/)
```

`tools/` stays untouched until phase 5; the `analytics/` modules import nothing from it.

## Tests and regression

- **Fixtures:** three small pieces (an 80x24 tty, a tall wide tty with DEC graphics, a curses piece), a 20-row xlog and two dumplogs, with golden scan output for each detector set. `pytest` runs in seconds.
- **Regression harness:** `python3 -m analytics regress <topic>` reruns a migrated analysis on the current data and compares it with the snapshot of today's `data/<topic>-*.json`: counts and medians must match exactly when the inputs are unchanged; resampled intervals within 2% of width (the seed is now fixed, the old runs were not). Where a migration intentionally changes a number (native-size replay, fixed `brief_xlog` bug), the harness records an expected-change entry with the reason; unexplained differences fail.
- **Build guard:** `brief_assemble.py` fails on unresolved `{{num:...}}` and on missing figures; CI-style command `python3 -m analytics check` runs the registry check, figure rebuild and assembly.

## What runs where

| Step | Where | Why |
|---|---|---|
| ingest, scan, analysis that reads scan tables | quadro | raw and scan data are there (14 GB and 3.3 GB), 32 cores, 60 GB RAM |
| analysis of dumplogs and xlog only | either | small |
| registry, figures, chapters, scenes build | local | needs only `data/`; scenes need a few pieces fetched on demand |

## Migration plan

| Phase | Work | Risk | Cost (agent runs) |
|---|---|---|---|
| 0 | Commit the current tree in logical groups; snapshot `data/*.json` to `regress/legacy-snapshots/`; record the xlog copy dates | none | 1 |
| 1 | `core/cohort.py` and `core/stats.py` (replace the 19 xlog parsers and 35 bootstrap loops; fix the `killed_medusa` bug and regenerate figures 09 and 14); `core/ttyrec.py`; manifest and ingest | low; numbers change only where the bug matters | 2 to 3 |
| 2 | `core/replay.py` at native size with status layout from the size inference; scan cache; rescan the cohort pieces (about 1,200) and comparison pieces (about 1,900) | medium: many numbers move (menu and status detectors); expected-change entries | 3 to 4, plus a day of scan time on quadro |
| 3 | Migrate topics in brief order: timeline/events, shops and gold (shopgold2), altars (altar2), commands and early, prayer, pets and food, kit and skills, Elbereth (elb2), role groups, late game, Ludios, nemesis, fountains and vaults, armor | medium per topic; each guarded by the regression harness | 8 to 12 |
| 4 | Registry, `{{num:}}` tags in chapters (headline numbers first), `changes` report, `refresh` command, VERSION and CHANGELOG | low | 3 |
| 5 | Move superseded scripts and data to `archive/`, move legacy-book tools under `legacy/` | low | 1 |

Phases 1 and 2 matter most: they remove the two defects (cohort drift and 80x24 replay) that make today's numbers uncertain.

## Decisions for the user

1. **Compute host.** Keep quadro as the compute and raw host and the laptop as build host (recommended): the raw is 14 GB and the 3.3 GB scan tables are there. Alternative: copy everything locally; not worth it.
2. **What goes in git.** Commit `analytics/`, `tools/`, `brief/`, small `data/*.json|md`, registry, manifest and golden fixtures; do not commit the xlog copies (77 MB each), scan outputs or ttyrecs (recommended: fetch the xlog on demand; `.gitignore` the rest). Decide if the repo gets a private GitHub remote for backup and collaboration (recommended: yes, private, because player names appear in raw data and manifests).
3. **Privacy of account names.** Raw data and manifests contain NAO account names; chapters never print them. Recommended: keep manifests and scans private; scenes and figures are redacted by the renderer.
4. **Native-size re-extraction.** Rescan about 3,100 pieces (1,192 cohort, 1,892 comparison) at native size (recommended, since 98% of pieces exceed 80x24) instead of patching the old tables. Cost estimate to be taken from the size audit's timing for `raw2` (200 pieces).
5. **Freeze the cohort definitions** listed above, especially the near-ascender test and the ordinary group (5,000+ turns, ended above Dlvl 20, no Gehennom); then changes are explicit version bumps.
6. **Detector version policy.** Hash of source (recommended) versus manual version numbers.
7. **Retention.** Keep the 124 `.bz2` pieces and the whole ttyrec cache as is; keep old `events/raw` until phase 3 finishes, then archive.
8. **Naming.** Keep `piece_id` as the existing file stem (recommended), topics as the names in `INVENTORY.md`.
9. **Tolerance** for the regression harness: exact on counts and medians, 2% on interval widths (recommended).
10. **Python environment.** One venv on quadro and one local with the same pinned `pyte`; currently Python 3.14.4 on quadro, and `pyte` unpinned.
