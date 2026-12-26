# Kit and event milestones (ascenders)

Timing: Kaplan-Meier first turn among ascender games recorded from the start, conditional on ever having it (median of those who do it). Items timed at first appearance in the pack under the identified name; starting-inventory games (Healer stethoscope, Wizard cloak) excluded from timing, kept for share.

| row | q1 | median | q3 | n at risk / events | recommended share | end-state share | cov>=80% share | near-asc median | 90% CI on median |
|---|---|---|---|---|---|---|---|---|---|
| get a unicorn horn | 6174 | 8482 | 11141 | 134/56 | 0.99 | 0.9948 | 0.9286 | 8351 | [7194, 9698] |
| get a stethoscope | 4311 | 11034 | 15564 | 125/40 | 0.6 | 0.5379 | 0.6429 | 7570 | [6943, 14791] |
| read charging | 25525 | 30288 | 39416 | 134/21 | 0.9 | 0.0496 | 0.9286 | 21562 | [25525, 39416] |
| get a lizard corpse | 5094 | 7356 | 10719 | 134/58 | 0.85 | 0.6188 | 0.8571 | 8321 | [6372, 8871] |
| eat a giant | 14759 | 21060 | 27539 | 134/19 | 0.7 | None | 0.7143 | 23735 | [20355, 22956] |
| get a wand of death | 28014 | 33927 | 50913 | 134/14 | 0.9 | 0.8799 | 1.0 | 28491 | [28014, 50913] |
| get a wand of teleportation | 11283 | 15117 | 21219 | 134/30 | 0.9 | 0.846 | 1.0 | 15458 | [12058, 16027] |
| get life saving | 30523 | 40917 | 49498 | 134/12 | 0.85 | 0.8094 | 0.7857 | 40293 | [32230, 49498] |
| get a ring of conflict | 22132 | 29626 | 42076 | 134/15 | 0.8 | 0.7572 | 0.7857 | 22109 | [22132, 42076] |
| bribe a demon prince | 32431 | 39507 | 48925 | 165/165 | 0.43 | 0.4308 | None | 38225.5 |  |
| polymorph yourself | 7773 | 15255 | 25516 | 134/18 | 0.41 | 0.4125 | 0.4286 | 13445 | [7815, 25516] |
| get reflection | 14965 | 21461 | 34074 | 134/30 | 0.85 | 0.8303 | 0.9286 | 20927 | [18361, 29132] |
| get magic resistance | 19263 | 27626 | 31831 | 115/22 | 0.98 | 0.9843 | 0.9286 | 17772 | [23202, 42077] |
| get speed | 4872 | 14490 | 35309 | 134/50 | 0.98 | 0.9791 | 0.9286 | 5277 | [11777, 17176] |
| get free action | 17921 | 24237 | 35176 | 134/26 | 0.8 | 0.7467 | 0.9286 | 34089 | [21724, 33076] |

Labels for the three speed/MR/reflection rows use pack OR effect-message evidence; item-only medians in the JSON (`km_item_only`).

## Paste-ready rows
```python
{'label': 'get a unicorn horn', 'med': 8482, 'q1': 6174, 'q3': 11141, 'share': 0.99, 'n': 134, 'href': None},
{'label': 'get a stethoscope', 'med': 11034, 'q1': 4311, 'q3': 15564, 'share': 0.6, 'n': 125, 'href': None},
{'label': 'read charging', 'med': 30288, 'q1': 25525, 'q3': 39416, 'share': 0.9, 'n': 134, 'href': None},
{'label': 'get a lizard corpse', 'med': 7356, 'q1': 5094, 'q3': 10719, 'share': 0.85, 'n': 134, 'href': None},
{'label': 'eat a giant', 'med': 21060, 'q1': 14759, 'q3': 27539, 'share': 0.7, 'n': 134, 'href': None},
{'label': 'get a wand of death', 'med': 33927, 'q1': 28014, 'q3': 50913, 'share': 0.9, 'n': 134, 'href': None},
{'label': 'get a wand of teleportation', 'med': 15117, 'q1': 11283, 'q3': 21219, 'share': 0.9, 'n': 134, 'href': None},
{'label': 'get life saving', 'med': 40917, 'q1': 30523, 'q3': 49498, 'share': 0.85, 'n': 134, 'href': None},
{'label': 'get a ring of conflict', 'med': 29626, 'q1': 22132, 'q3': 42076, 'share': 0.8, 'n': 134, 'href': None},
{'label': 'bribe a demon prince', 'med': 39507, 'q1': 32431, 'q3': 48925, 'share': 0.43, 'n': 165, 'href': None},
{'label': 'polymorph yourself', 'med': 15255, 'q1': 7773, 'q3': 25516, 'share': 0.41, 'n': 134, 'href': None},
{'label': 'get reflection', 'med': 21461, 'q1': 14965, 'q3': 34074, 'share': 0.85, 'n': 134, 'href': 'armor-and-enchantment'},
{'label': 'get magic resistance', 'med': 27626, 'q1': 19263, 'q3': 31831, 'share': 0.98, 'n': 115, 'href': 'armor-and-enchantment'},
{'label': 'get speed', 'med': 14490, 'q1': 4872, 'q3': 35309, 'share': 0.98, 'n': 134, 'href': 'armor-and-enchantment'},
{'label': 'get free action', 'med': 24237, 'q1': 17921, 'q3': 35176, 'share': 0.8, 'n': 134, 'href': None},
```

## Method notes and checks
- Share basis: dumplog end-state (inventory / Final Attributes / Major events / conduct), then well-covered recordings (cov>=80%, n=14, wide). Bribe share and timing are exact from Major events (165 of 383). Polymorph share = 1 - polyselfless conduct. Life saving = inventory + averted-death + wished lines. Reflection, MR, very fast, free action = Final Attributes. Items that are consumed or left behind (charging, lizard, giants) are undercounted at end, so their recommended shares are recording-based and rougher.
- Spot checks: 84 detections (6 per row) in data/kitmile-spotcheck.txt; every one read was a true event; about a dozen are bag-contents lines (Take out / Put in menus), so the item was already owned and timing lags. Two stethoscope hits at T<=2 are Healer starts (excluded from timing). One shop-unpaid stethoscope was a false positive; scan now skips `(for sale` and `(unpaid`.
- Recall vs end-state (games >=90% covered): uhorn 9/10, stethoscope 4/5, lizard 8/9, wand of death 8/8, teleportation 7/7, life saving 7/8, conflict 7/8, reflection 4/5, MR 10/10, speed 8/9, free action 6/7.
- Timing is censored: only 14 ascenders are recorded past turn 30,000 from the start, so late rows (wand of death, life saving, conflict, charging) have 12 to 21 events and wide intervals.
- Not given a section link yet: all rows except reflection, MR and speed (armor-and-enchantment).
