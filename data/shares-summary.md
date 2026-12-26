# Shares of ascenders who do each thing

Floors and estimates from the 383 ascender dumplogs, the xlog conducts and the existing recording summaries. `tools/shares_dumplogs.py` writes `data/shares-dumplogs.json` (counts per evidence type, ascenders and 571 near-ascenders).

| Row | Floor % | Best estimate % | Evidence | How robust |
|---|---|---|---|---|
| Elbereth | - | 90 | No end-of-game evidence: 5.0 has no Elbereth conduct (the "illiterate" conduct also counts reading). Recordings: 19 of 22 start-covered ascender games had engraved by turn 5,000 (86%, 58-97%), 10 of 11 by turn 10,000; ascender games run to turn 56,000. | weak (small, Wizard-heavy sample); a floor of 86% by turn 5,000 |
| Shop purchase | 99.5 | 90 | Achievement "You entered a shop": 381 of 383. Buying is not recorded at the end; entering is. | floor is entry only; purchase estimate is judgement |
| Shop sale | 99.5 | 80 | Same entry floor. Recordings: ascenders and near-ascenders both sell at about 0.6 to 0.8 items per 1,000 turns on Dlvl 2 to 8. | weak |
| Prayer | 99.0 | 99 | Atheist conduct kept by 4 of 383 dumplogs (6 of 336 in the xlog cohort). | strong |
| Altar conversion | 5.5 | 12 | Floor: final alignment differs from starting alignment in the xlog (align vs align0): 21 of 383, successful and not reversed. Attempts: 17 of the 138 start-covered ascender games (12%). | the row is "attempted", so the recording share is used; moderate |
| Make holy water | 98.3 | 98 | Potions of holy water in the pack or a container at the end: 377 of 383; 354 of 360 non-Priests (Priests start with holy water). | floor is ownership, not making; strong |
| Altar offering | 93.2 | 93 | An artifact gift needs a sacrifice: "was bestowed with" in Major events for 353 of 383 (92%); 357 counting crowning. | strong floor |
| Marker scroll written | 82.8 | 80 | Magic marker in the pack or a container at the end: 317 of 383. A marker not used up almost always was written with. | moderate; ownership not writing |
| Artifact | 98 | 98 | Carried over from the progression table (dumplogs). | strong |
| Sacrifice gift | 92.2 | 92 | As above. | strong |
| Priest protection | 7.0 | 11 | "You were protected" in the final attributes with no cloak or ring of protection or amulet of guarding worn: 27 of 383 (7%); excluding only cloak wearers (74 of 383) it is 34 of 309 (11%). Divine protection is permanent, so it shows at the end. Wearers of a cloak of protection cannot be told apart, so 11% assumes they buy at the same rate. The old 35% was far too high. | floor 7%, estimate 11%; moderate |
| Polypile | - | 65 | Upper bound: 83% broke the "never polymorphed an object" conduct (64 of 383 kept it), including one-item polymorphs. 200 of 383 (52%) carry a wand of polymorph at the end. Provisional 65% until the polypile2 recordings analysis lands. | provisional |
| Vault heist | 9 | 60 | No end-of-game evidence (the dumplog overview does not mention vaults). Recordings: lower bound 9% (30 of 334), coverage-adjusted 41-71% (data/vaultheist-summary.md). | weak |
| Genocide | 88.0 | 88 | Genocideless conduct kept by 46 of 383. | strong |
| Wish | 91.6 | 92 | Wishless conduct kept by 32 of 383. | strong |

## Ascender against near-ascender (same evidence)

| Evidence | Ascenders | Near-ascenders |
|---|---|---|
| entered a shop | 99.5% | 99.8% |
| ever prayed | 99.0% | 97.9% |
| artifact gift | 92.2% | 82.8% |
| holy water at end | 98.4% | 73.7% |
| magic marker at end | 82.8% | 61.5% |
| protected, no worn source | 7.0% | 4.4% |
| alignment changed | 5.5% | 1.1% |
| never polymorphed an object (upper-bound complement) | 16.7% | 43.8% |
| never genocided | 12.0% | 35.4% |
| never wished | 8.4% | 24.7% |

## Paste into tools/brief_fig_00.py

```
SH = {'first Elbereth (users)': 0.9, 'first shop purchase': 0.9, 'first shop sale': 0.8, 'first prayer': 0.99, 'altar conversion tried': 0.12, 'first holy water': 0.98, 'first altar offering': 0.93, 'first marker scroll written': 0.8, 'first artifact': 0.98, 'first sacrifice gift': 0.92, 'first priest protection': 0.11, 'first polypile (zap, hard evidence)': 0.65}
```

Priest protection and altar conversion moved the most: 35% down to 11%, and 25% to 12%. Altar offering, holy water, prayer and shop rows move up.
