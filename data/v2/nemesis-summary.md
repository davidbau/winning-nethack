# Nemesis fights (rerun on rawN, tty and curses pieces)

Source: tools/v2_*_scan.py read a message stream built from the rawN records (v2_stream.py), not the ttyrec bytes. Cohorts: ascended, near (defeated_medusa, entered_gehennom or maxlvl >= 20), ordinary (5,000+ turns, accounts with 3+ such games). Legacy 80x24 pieces (121) are excluded. Old values and changes: analysis-compare.md. Menu-title signatures (pickup menu, overview, spell menu, and so on) are counted on tty pieces only, because the curses reader skips menu overlays.

```
ROLE   asc: games dumpkill fight | near: games dumpkill died fight
Arc 27 27 0 | 29 12 1 2
Bar 23 21 0 | 23 8 0 0
Cav 15 15 0 | 12 2 1 1
Hea 19 12 0 | 19 7 0 0
Kni 16 14 1 | 21 9 0 0
Mon 15 13 0 | 31 12 2 2
Pri 21 18 0 | 25 9 0 0
Ran 13 12 0 | 15 5 0 0
Rog 25 22 1 | 24 4 0 1
Sam 22 22 2 | 40 15 2 3
Tou 36 34 2 | 24 9 2 0
Val 48 44 2 | 111 30 4 3
Wiz 54 52 3 | 86 38 0 2
TOTAL {'nea_games': 460, 'nea_dumpkill': 160, 'asc_games': 334, 'asc_dumpkill': 306, 'nea_fight': 14, 'nea_died': 12, 'asc_fight': 11}

FIGHTS: key role kind outcome arrive_xl hp/mhp ac fight_t min_hp low_turns escorts_killed
KnightLite Sam asc killed 15 178/178 -18 138 168 0 44
rschaff Sam asc killed 17 176/176 -21 92 162 0 35
choedev Sam nea killed 14 128/138 -12 146 94 0 35
jannesarvi Sam nea killed 17 171/171 -27 54 127 0 15
samic Sam nea HERO DIED 14 160/160 -10 410 0 15 67
choedev Arc nea killed 14 147/147 -34 55 136 0 34
choedev Arc nea killed 16 173/173 -25 301 172 0 40
vonNeumann Cav nea HERO DIED 23 213/213 -15 46 0 5 28
Prowler Kni asc killed 14 94/104 -21 58 79 0 44
KnightLite Mon nea killed 15 160/167 -16 16 160 0 13
recuerdo Mon nea HERO DIED 16 105/105 0 3 0 1 36
MrSnide Rog asc killed 15 151/151 -18 270 132 0 26
levoittiel Rog nea killed 17 166/166 -34 113 160 0 27
MrSnide Tou asc killed 15 251/251 -27 420 238 0 101
Prowler Tou asc killed 19 134/134 -19 36 100 0 15
Yurla Val asc killed 16 216/218 -17 131 211 0 31
rschaff Val asc killed 16 160/161 -13 244 95 0 35
Sillyplaye Val nea HERO DIED 14 90/159 5 371 0 124 61
Silvie Val nea killed 16 161/161 -24 125 138 0 704
jorgejarai Val nea killed 15 139/157 -23 85 124 0 232
Prowler Wiz asc killed 14 91/91 -17 5 89 0 1
Yurla Wiz asc killed 17 161/161 -22 230 148 0 38
bwv Wiz asc killed 14 113/113 -21 39 89 0 9
marzhikh Wiz nea killed 12 60/60 -14 174 45 0 29
marzhikh Wiz nea killed 12 43/43 -16 45 36 0 45

 asc 11 fights; arrival XL (15, 11) mhp (161, 11) AC (-19, 11) fight turns (131, 11) min hp frac (0.92, 11)

 nea 14 fights; arrival XL (15.0, 14) mhp (159.5, 14) AC (-16.0, 14) fight turns (99.0, 14) min hp frac (0.77, 14)

```
