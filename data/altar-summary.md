# Altar offerings, NAO 5.0 ascenders vs near-ascenders

Lower bounds: recordings are partial. Detector: 'Your sacrifice is consumed/disappears' (3,819 deduped offerings, 256 games). Spot check on replayed screens: 12/12 for each of offering, hopeful, clover, gift, conversion, prompt-without-offering; altar-alignment label only 3/12 visible (the 'There is an altar' line is not on screen at offering time), so branch/alignment labels are weak.

First offering, games recorded from the start (Kaplan-Meier, censored at end of contiguous coverage):
- ascended: 61/142 games seen; KM median turn 7243; Dlvl mean 4.07 median 4.0 (90% [3.0, 5]); XL median 5; with 10k-turn coverage, 20/38 offered by T10000, Dlvl median 4.5
- near: 98/207 games seen; KM median turn 6045; Dlvl mean 5.14 median 5 (90% [4.0, 6]); XL median 6.0; with 10k-turn coverage, 34/53 offered by T10000, Dlvl median 5.0

Streaks (same altar, gaps under 200 turns):
- ascended: 464 streaks in 103 games, median 2.0, mean 3.44, max 41, >=4 25%, >=10 8%; kill within 5 turns 50%
- near: 660 streaks in 153 games, median 2.0, mean 3.35, max 34, >=4 28%, >=10 7%; kill within 5 turns 59%

First altar reaching N cumulative offerings:
- ascended >= 4: 51 games (50% of offering games), Dlvl median 6 (90% [5.0, 9]), turn median 25945, XL 13
- ascended >= 7: 40 games (39% of offering games), Dlvl median 6.0 (90% [5.0, 10]), turn median 21939.0, XL 13.0
- ascended >= 10: 34 games (33% of offering games), Dlvl median 7.0 (90% [5.0, 12.0]), turn median 25356.0, XL 14.0
- near >= 4: 81 games (53% of offering games), Dlvl median 6 (90% [5, 8]), turn median 6861, XL 9
- near >= 7: 59 games (39% of offering games), Dlvl median 6 (90% [5.0, 7]), turn median 8928, XL 9
- near >= 10: 41 games (27% of offering games), Dlvl median 6 (90% [5, 8]), turn median 10233, XL 9

Gifts (dumplogs):
- ascended: 277/312 games got a gift, mean 2.2, first gift turn median 12815
- near: 207/250 games got a gift, mean 1.88, first gift turn median 9379
