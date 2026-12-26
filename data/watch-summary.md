# Watch list: live NAO 5.0 games (2026-12-26)

Exposed by NAO: per-account ttyrec directory listings (file start in the name, size, modification time) and the
files, which accept HTTP range reads. No whereis, no live-game index, no per-game metadata. Turn, Dlvl, HP, max HP,
AC and XL come from the status line at the end of an account's newest file (one 40 KB range read); the branch
does not. Accounts are found by crawling the user directory (157k names; the account directory's own date is
not a liveness signal) and listing ttyrec/ for the 723 accounts with a finished game in 60 days.

Selection is simple: top 20 of the live games by turns, max HP, Dlvl, XL; tiebreak = account ascensions.
No predictor (dropped by decision). Tool: tools/nao_watch.py (dry run default, --apply downloads).
Crawl tools: tools/watch_crawl.py, tools/watch_live.py. Dry-run output: data/watch/dryrun144.txt (json beside it).

Live = unfinished game whose newest file is under 6 days old: 143 accounts, 123 with a readable status line.
By turn band: 0-8k 73, 8-15k 10, 15-30k 8, 30k+ 32. All currently listed files: 425 / 231 / 244 / 870 MB.
Union of the four top-20 lists: 29 games (24 on two or more lists, 9 on all four), 420 files, 0.72 GB
(155 files / 241 MB near expiry, 265 files / 477 MB other); 4 of the 29 have a start file still on NAO.
