# Curses reader (status: partial run, 36 of 229 cohort curses pieces when written)

Tools: tools/curses_replay.py (pyte plus the REP sequence), curses_layout.py (window rectangles), curses_extract.py (reader, writes the standard schema to quadro ~/nao/events/raw3/), curses_validate.py (checks against dumplog Major events), curses_report.py (coverage and usable-turn weights), curses_spot.py (eyeball spot check).

Key finding: pyte ignores the REP control sequence (CSI n b) that ncurses uses for long runs, so borders collapsed and blanks never erased. The replay needs curses_replay.RScreen; any other tool that replays curses pieces with plain pyte reads garbage.

Validation on the first 36 pieces: rank-up turns ("Welcome to experience level N" message vs dumplog) match exactly in 29 of 35, within 2 turns in 35 of 35; location events within 3 turns 6 of 6.
Coverage: 32 of 36 pieces read cleanly (layout found, T parsed on at least 95% of messages). 4 failures: layout not detected (no usable borders in the sampled frames). Clean share of observed turns: ascender 100% (15 of 15 pieces), near-ascender 86%.
Message-window heights vary from 3 to 25 lines; 29 of 36 have the inventory panel on the right.
Method: message window read as a list of lines and diffed, menu or text overlays (box characters inside the message window) skipped; status parsed from the status window; map exposed as 80 columns with tty row and column numbering so the existing hero and neighbor helpers work.
