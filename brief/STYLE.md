# Style brief for rewriting the chapters

This is a guide to playing NetHack, not a paper about how we measured. The reader wants to know what strong players
do, why it works, and what to do differently tomorrow. Each chapter is rewritten to give the bottom line.

## What a chapter is
- Open with the single most surprising or useful fact, then one concrete tip. No preamble, no "this chapter".
- Then the knowledge and observations that change how someone plays: what ascenders do, what they do not do, how the
  mechanic works (only as much as the player needs), numbers that carry advice (when, how many, what share, how much gold).
- End with "What to do": a few plain imperatives.
- Let figures and scenes carry statistics. Prose cites a number only when it supports a decision.

## What to cut
- How we collected the data: recordings, pieces, samples, coverage, lower bounds, intervals, cohorts, ratios against
  other groups, "in games recorded from the start", sample sizes. Delete from the visible text. Keep them in the HTML
  audit comment at the top of the chapter (add lines there if useful; never delete audit content).
- Hedging about sample size. Drop claims that rest on a handful of games.
- Differences that are not advice. If ascenders and everyone else do the same thing, leave it out unless it is against
  common wisdom (then say so in one sentence).
- Source identifiers in visible prose: function names, file names, line numbers, internal tool names. Mechanics are
  described in game terms (audit comment may keep the source reference).
- Account names, (scene screenshots now show the real hero names, 2026-12-29) "recorded games", "dumplog", "xlog", "livelog", "NAO" in prose. Say "ascenders", "near-ascenders" only
  where the contrast helps; prefer "strong players" or just the behaviour.
- Labels such as (GOOD)/(BAD), em-dashes (use a colon or a period), stock words ("load-bearing", "notably", "crucially").

- Scenes show every changed screen in the web view, one frame per keystroke or turn, with a lead-in that sets the scene and the result at the end. Only the print version picks one or two frames (`paper` entries in tools/brief_assemble.py). Scene sources keep full frames; the page packs them (tools/scene_pack.py).

## Voice
Plain, terse, concrete English. Short paragraphs. Active voice; "you". Understated, no dramatic metaphors. Where the book
speaks as the author, first person active ("I would", "my advice"). Keep commands in `code`. Keep it correct against the
NetHack 5.0 rules; do not add mechanics you have not verified in the C source (nethack-c/upstream) or the data summaries
(data/*.md, referenced in each chapter's audit comment).

## Keep intact
- Every figure and scene placeholder: `{{figure:name}}` and `{{scene:name}}` lines (and their captions: tighten the caption
  to one plain sentence about what the picture shows, no sample counts).
- Heading ids that other places link to. Each of these must still exist after your edit (add `{#id}` to a renamed heading):
  nethackrc, opening, attacking-from-elbereth-erases-it, the-first-prayer-works-earlier-than-you-think, shops, vaults,
  altars, the-mines-and-minetown, protection-from-the-priest, holy-water, sokoban, the-marker,
  polypiling-and-the-other-pipelines, quest, wishes-and-genocide, medusa, castle, gehennom, invocation-and-planes,
  fountains-and-sinks, how-to-read-the-numbers, armor-and-enchantment. Also keep internal `](#...)` links valid
  (grep all brief/chapters for `](#` and check the targets).
- The audit comments and TODO-data comments at the top and bottom (append a line "2026-12-26 rewritten for readers: ..."
  noting what you cut from the visible text).
- Facts: do not change a fact or number without checking it against the audit comment or the data summary it came from.
  If a number is shaky, drop the sentence from the visible text rather than hedging it.
- The chapter's length should drop by about a third. Shorter is better if it keeps the advice.

## Output
Edit the chapter file(s) in place under brief/chapters/. Touch no other file. Do not commit. Report in under 150 words:
what you cut, what you led with, any claim you dropped as unverified, any heading id you had to add.
