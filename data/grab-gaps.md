# Where the ttyrec grab loses sessions

Measured 2026-12-26 on the cache (10,458 files, spans read from the record timestamps; `tools/nao_cachemap.py`) and by a
dry run of `tools/nao_grab2.py` on the current xlog (`--days 7`, no downloads).

## What the cache shows

| cohort | games in xlog | with any cached file | first file within 180 s of start | first file > 1 h after start |
|---|---|---|---|---|
| ascended | 400 | 212 | 36 | 176 |
| near-ascender | 998 | 462 | 209 | 251 |

- Re-mapping existing cache files to games by time overlap instead of by filename gains **0** ascended and **0** near-ascender
  games that start in the files: the files that matter are already under the right key. (It gains thousands for ordinary
  short games, because one recording spans several of a player's games; those are not our cohort.)
- Two near-ascender games start inside a file that began before `starttime - 120`; no ascension does. The "begins in the
  middle of an earlier file" case is real but small in the cache (a few games), larger in the live listing (below).
- The big loss is retention, not selection: most ascensions are multi-day games (the tail-only ascensions above start 2 to 26 days before the first surviving file), played over many sessions. NAO keeps ttyrecs about 6 days, so when the game ends only the
  last sessions still exist. 176 of 212 cached ascensions are tail-only; the grab cannot recover files that are gone.
- 33 of 212 ascensions and 183 of 462 near-ascenders have a last file that ends more than 120 s before `endtime`
  (the final file was still growing when fetched, or was dropped on a size mismatch).
- 11 ascensions and 11 near-ascenders have gaps over 120 s between consecutive cached files inside the game.

## Hypotheses

- (a) Game starts mid-file: confirmed on the live listing, 7 of 39 games in the last 7 days (18%) have a covering file that
  the old window (`start >= starttime - 120`) skips; in the cache only 2 of 1,400 cohort games, because older games had
  already lost it.
- (b) Reconnect splits: files in between are inside the window and were fetched; the loss is files already expired.
- (c) Restored games: same as the multi-day case; `starttime` is the original start, early sessions expired.
- (d) Size mismatch: confirmed. The three `FAILED (200)` lines in the daily log (2026-12-25 14:07, 15:56, 16:12) are files
  that were still growing; they are fetched on the next run only if the game is still a candidate, and the rule
  `size == listed size` rejects any file that grew between listing and download. `nao_grab2.py` accepts a download at least
  as large as listed (marked `got-growing`) and re-fetches cached files smaller than the current listing.
- (e) Boundary: `endtime + 60` is mostly fine; a long final file extends past it by design and is kept because its start is
  inside the window.

## Dry run of nao_grab2.py (minisforum, xlogfile.nh500, --days 7)

39 candidate games (12 ascensions), 237 files already cached, **10 files / 10.4 MB** to add:
- 7 covering files (started before `starttime - 120`), 3 of the 10 files being new grown files that failed before;
- games whose start is covered after the fix: 16 of 39 (the rest lost their early files to retention).

## The real fix for long games

Selecting by finished game cannot see the first sessions of a multi-week ascension. To keep them, the grab must run on
accounts BEFORE the game ends: fetch the listings of every account with a recent 5.0 game (about a few hundred requests a
day at 0.5 s) and store files for the accounts whose xlog entry or dumplog shows an alive run past some threshold (for
example maxlvl >= 10 or a Medusa kill), then discard what never reaches the cohort. This costs disk, not requests.
Not implemented here; it needs a decision on disk budget.
