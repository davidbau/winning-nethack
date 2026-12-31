# Winning NetHack

*How to Get the Amulet and Live*

A guide to NetHack 5.0 for players who know how to move around the dungeon
and keep dying there. It follows a game from the first few turns to the
Astral Plane. Short terminal replays show the decisions, and interactive
charts compare how different players handle them.

**Expect spoilers.** The book includes Sokoban solutions, special-level
maps, the invocation, and the endgame.

## Read the book

[Download the repository](https://github.com/davidbau/winning-nethack/archive/refs/heads/main.zip),
unzip it, and open `index.html` in a browser. Keep the stylesheet, fonts,
and [sample configuration](nethackrc) beside the book. No server is needed.

For a quick look on GitHub, try [combat](brief/chapters/13a-combat.md),
[food and cures](brief/chapters/15-food-corpses-and-cures.md), or
[the Mines and Minetown](brief/chapters/17-mines.md). The browser edition
adds the maps, charts, and replays.

## Build the HTML

Use Bash, Python 3.10 or newer, and Pandoc 3. The regular build uses the
Python standard library and the data and illustrations in this checkout.

```sh
bash build.sh
python3 -B tools/check_winning.py
```

The build assembles `brief/brief.md` and writes `index.html`. The checks
cover internal links, chart data, and terminal graphics.

## Print edition

Install Chrome or Chromium and Poppler's `pdftotext`, then run the following
after the HTML build.

```sh
python3 -B tools/make_pdf.py
```

Set `CHROME` to the browser executable if it isn't detected. The script
renders the book twice and checks the page numbers against the final PDF.
It writes `winning-nethack.pdf` in the repository root. The A5 edition uses
selected stills, annotated diagrams, and short transcripts in place of replays.

## Editing

- Edit the Markdown in [brief/chapters](brief/chapters), in filename order.
  See the [style guide](brief/STYLE.md) for details.
- [brief/interactive](brief/interactive), [brief/figures](brief/figures), and
  [brief/scenes](brief/scenes) supply the book's illustrations and widgets.
  The page layout, navigation, and search live in [template.html](template.html)
  and [style.css](style.css).
- Rebuild after editing and include the generated Markdown and HTML with
  the source changes. Keep heading IDs stable so saved links still work.
- The root-level `chapters/` and `briefing.md` belong to an
  [earlier manuscript](previous/README.md). The current book starts at
  the root `index.html`.

## Research and credits

The [methods appendix](brief/chapters/90-appendix-how-to-read-the-numbers.md) explains the player
groups and the limits of the comparisons. The analysis uses public game
records from [NetHack on alt.org](https://www.alt.org/nethack/). Historical
data include player handles, timestamps, and individual game results.
The repository includes analysis scripts and snapshots, but only part of
the original recording archive. See [analytics](analytics) for research notes.

The optional `bash build.sh --refresh` reruns figure generators. It requires
additional research inputs, including `data/xlogfile.nh500`. For tools that
read NetHack's level files and C sources, set `NETHACK_ROOT` to the NetHack
5.0 source directory containing `dat/`, `include/`, and `src/`. The town
map generator also uses Lua.

[NetHack](https://www.nethack.org/) is a project of the NetHack DevTeam.
See the [NetHack license](licenses/NetHack.txt) for the game material.
The bundled fonts are [EB Garamond](fonts/EBGaramond-OFL.txt) and
[Source Code Pro](fonts/SourceCodePro-OFL.txt).
