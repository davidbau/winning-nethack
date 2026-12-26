# Production pipelines and camps: first pass

Source: 794 games (334 ascensions, 460 near-ascenders), 17,604 pipeline events from recording pieces; 214 ascension and 308 near-ascender games have at least 1,000 observed turns. Numbers behind this are in pipelines-summary.json; screen checks in pipelines-verify.json. Scripts: tools/pipelines_scan.py, pipelines_analyze.py, pipelines_verify.py.

Detector messages (checked in the 5.0 C source): potions "dilute(s)[ further]", scrolls and spellbooks "fade(s)" (water damage), "potion(s) on the altar glow(s) light blue/black" (water prayer), "Thou hast been rewarded for thy devotion" (a protection point bought), "Thy selfless generosity..." (no point gained), "Your sacrifice is consumed in a flash of light/plume of smoke/burst of flame", "You feel more experienced" with a wraith corpse just before, "divides as you hit it", "rises from the dead" (troll), "You feel charged up", marker prompts, "accepts your gift", the Elbereth engrave prompt. Screen check: 10 random hits per detector replayed; the expected text was on the top rows in 10 of 10 for every detector with enough hits (charged 2 of 2, unicorn 7 of 7).

Episode = at least N events on one level of one recording piece with gaps under G turns. Ratios are Mantel-Haenszel rate ratios of episodes per observed turn across Dlvl bands, ascenders over near-ascenders, with intervals from resampling accounts (400 draws). Games with 1,000 or more observed turns only.

| Pipeline | Episode rule | Ascender games with episode | Near-ascender games | Ratio (interval) |
|---|---|---:|---:|---|
| Dilute potions | 4 in 150-turn gaps | 57 of 214 | 60 of 308 | 1.7 (0.9 to 3.1) |
| Blank scrolls and books | 4 | 17 of 214 | 6 of 308 | 3.7 (1.1 to 21.6) |
| Holy water batches | 2 within 3,000 turns | 15 of 214 | 11 of 308 | 2.8 (0.3 to 8.9) |
| Protection purchases | 2 within 400 turns | 7 of 214 | 12 of 308 | 0.8 (0.1 to 2.9) |
| Altar sacrifice | 5 | 42 of 214 | 55 of 308 | 0.9 (0.3 to 2.9) |
| Wraith experience | 2 | 13 of 214 | 8 of 308 | 1.0 (0.3 to 4.2) |
| Troll revival farm | 3 | 14 of 214 | 11 of 308 | 1.2 (0.3 to 4.1) |
| Marker writing | 4 | 32 of 214 | 8 of 308 | 7.2 (2.9 to 19.4) |
| Charging loop | 2 | 5 of 214 | 0 of 308 | none |
| Elbereth cluster | 3 | 32 of 214 | 62 of 308 | 0.5 (0.3 to 0.9) |

Camps (2,500 or more turns on one level in one piece): 62 for ascenders (21 accounts), 55 for near-ascenders (26 accounts). Classified: 92% and 98%.
