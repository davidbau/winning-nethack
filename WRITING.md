# Writing the Briefing

The Briefing is a short, self-contained book on how to win NetHack 5.0.1. It is about a third the
length of the Companion (`spoilers/companion.md` in the teleport repo, about 142,000 words). The
Briefing is about 45,000 words, around 17 chapters of 2,500 to 3,500 words each.

## What the book is for

A reader who already knows the commands and has played some NetHack wants the things they would
not guess: the interactions, the exceptions, the mistakes that feel safe, the changes in 5.0, and
a clear opinion about what to do. Everything obvious stays out. If an experienced player would
say "of course", cut it.

Three kinds of material earn their place:

1. **Non-obvious mechanics**, stated flatly and checked against the C source.
2. **Evidence**: real numbers from NAO's 5.0 games (`data/analysis.json`, charts in `figures/`),
   and diagrams that show what needs what or what covers what.
3. **Opinions about how to win**, plainly stated as advice ("Do Sokoban before Minetown's
   temple", "Never melee a floating eye, and also don't throw things at it from a doorway you
   need to leave"). Say what to do and give the reason in a sentence. Where good players disagree,
   say so in one line and pick one.

The book is self-contained. **Never link to the Companion or the Guidebook, and never say "see the
Companion".** You may link to other chapters of the Briefing with `[text](#anchor)`.

## Voice

Read the voice samples first: `spoilers/companion.md` lines 71-110 (the opening), 301-360 (roles),
810-870 (the Golden Rules) in the teleport repo, at
`/Users/davidbau/git/mazesofmenace/teleport/maud/spoilers/companion.md`. Match their point of view:
a knowledgeable friend talking to you across the table. Second person ("you"), warm, a little
dry, with opinions. The Companion's strengths to keep: concrete examples, a sense of the player's
situation, and short ASCII diagrams where a picture helps. What to change: far fewer words, no
tutorial padding, no lists of everything.

Rules, from the author's standing corrections:

- **Be terse.** Draft each section at 60% of the length you think it needs, then cut again. If a
  sentence could go without confusing a reader who has got this far, delete it.
- **Plain prose.** No dramatic metaphors, no "brilliant/elegant/seamless", no consultant phrases
  ("load-bearing", "force multiplier", "unlock"), no hype. State what a thing does.
- **Colons, not em-dashes.** Prefer a colon for setup and payoff ("Teleport doesn't work here: the
  level forbids it") and a comma for an aside. Use an em-dash only for a real break.
- **No (GOOD)/(BAD) labels.** Let the description carry the conclusion.
- **No source-code words in the prose.** No function names, constants, file names or line numbers
  anywhere visible ("AD_TLPT", "mhitm.c:1972"). Translate to plain English. Put those details in
  the audit comments (below).
- **Vary the phrasing.** Don't repeat the same rhetorical move. Avoid stock phrases.
- **Write for a person.** Picture the reader at a bad moment on Dlvl 7 and say what helps.
- Do not use emoji. Plain ASCII punctuation except where the Companion uses typographic characters.

## Facts must be checked

The C source for 5.0 is at `/Users/davidbau/git/mazesofmenace/teleport/maud/nethack-c/upstream/`
(`src/`, `include/`, `dat/`). **Every mechanical claim is verified there before it goes in**,
especially anything that sounds like folklore. Where 5.0 differs from 3.4.3 or 3.6, say so, because
that is exactly what an experienced reader doesn't know. If you cannot verify a claim, leave it
out and list it in your report.

### Audit comments: carry the research over

The Companion is thoroughly researched, and each section starts with an HTML comment recording what
was checked and what community lore turned out to be wrong:

```
<!-- audit
2026-05-18:
- there is no "helm of holiness"; the artifact is Mitre of Holiness
- prayer CAN cure hunger and uncurse worn items (pray.c)
-->
```

When you take a fact, a correction or a number from a Companion section, **find that section's audit
comments and carry the relevant lines into your chapter**, adapted: keep the finding and the source
reference, drop what you did not use. Add your own checks in the same format. Put the comment
directly under the heading it belongs to. Use today's date (2026-12-25). The comments are invisible
in the book and are the record that the claim was checked.

Search the Companion for your topic: `grep -n -i 'keyword' companion.md`, then read the whole
section and the audit comment above it. Use it as research, not as text to shorten: the Briefing
has a different shape and a different voice.

## Data and figures

- `data/analysis.json` holds the summaries (cohort: games of 1,000+ turns by accounts with at most
  100 such games; 17,558 games, 335 ascensions). `data/xlogfile.nh500` is the raw record; query it
  with `python3 -I` for anything else you need. Every number you quote must come from a query you
  ran. State the cohort when a number needs it, and say when a sample is small. Remember the
  limits: these are NAO players, ascenders are experienced, and role comparisons mix skill with
  role. Don't present correlation as cause.
- A figure is a script in `tools/fig_<chapter>.py` that writes `figures/<name>.svg` using the
  helpers in `tools/svgkit.py` (`hbars`, `dots`, `hist`, `flow`). Add helpers there only if you
  must; keep the same palette. In the chapter, place a figure with `{{figure:name}}` on its own
  line, followed by a one-sentence caption in italics.
- Flowcharts (`flow`) say what needs what or what covers what, with nodes placed on an explicit
  grid. Keep them small enough to read at book width (about 8 columns by 6 rows at most).
  Render with `rsvg-convert -w 900 figures/name.svg -o /tmp/name.png` and **look at the PNG**
  before you rely on it. Overlapping boxes or labels mean it is not finished.
- Small ASCII diagrams in code fences are fine, as in the Companion.
- Use a table only when the content is a table.

## Structure of a chapter

- First line: `## Chapter title` for a chapter, or `# Part N: Title` on the first chapter of a part.
  Use `###` for sections. Give anything you link to an anchor by its heading text.
- Open with the point of the chapter in two or three sentences. No scene-setting.
- Sections are headed by the decision or the surprise, not the topic ("Don't enchant past +3",
  not "Enchanting armor").
- End when you are done. No summary and no "key takeaways".
- Target length is in the plan. Going over is a defect.

## What you deliver

Your chapter files in `chapters/` (named in your assignment), figure scripts in `tools/`, and a short
report to the editor: the claims you dropped because you couldn't verify them, anywhere the Companion
looked wrong when you checked the source, and facts a neighbouring chapter will need. Do not run
`build.sh`, do not edit other chapters, and do not commit.
