# Patch proposals (not applied)

0001-pipeline-covering-file.patch: `chooseTtyrecsInGameWindow` in
`gameserver/scripts/nao-trajectory-pipeline.mjs` (the gameserver repo belongs to the gameserver agent; apply there).
It keeps the last recording that began at or before `starttime - startWindowSec`, which is the file that holds the
start of a game begun in the middle of a recording. Also raises the upper bound to `endtime + 60`.

Note: the weekly harvest passes `--game-window-fallback` but not `--game-window-files`, so for a game with no file
named within 180 s of starttime it picks ONE file (the latest in the window). To benefit from the patch, the harvest
needs `--game-window-files` (all files) and the same size rule as `nao_grab2.py` (accept a download at least as large
as the listed size; retry later otherwise). The simplest route is to let the harvest read `tools/nao_grab2.py`'s
`GRAB-MANIFEST.jsonl` instead of fetching on its own.

`nao_grab.py` itself needs no patch: `tools/nao_grab2.py` replaces it (same options, same cache names).
