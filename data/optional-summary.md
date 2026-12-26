# Vaults pursued or ignored, and fountains and sinks (ascenders and near-ascenders)

Made by tools/optional_vault.py, optional_vault_analyze.py, optional_replay.py, optional_fs.py, optional_fs_analyze.py.
Raw tables on quadro: ~/nao/events/optional/{vault_rows.json,fs_units.json,feat3/}.
Coverage is partial everywhere, so every count is a lower bound and rates are per observed level.

## Method in one paragraph
A vault is "known" on a level when the hero heard one of the three vault sounds (sounds.c): counting gold coins, someone
searching, or the footsteps of a guard on patrol. A level counts as pursued when the hero took vault gold (the closed-2x2 or
loose test of the gold audit) or made an opening in a wall within 6,000 turns of the first sound. A level is ignored when none
of that happened in at least 300 observed turns after the first sound; with less observation it is left out. Fountains and sinks
are both '{' in this NetHack (defsym.h): bright blue is a fountain, white is a sink. Each '{' cell is a unit that counts if the
glyph stayed on the map for at least 8 distinct game turns and had no letter or digit next to it (menu and shop-price text
such as '{buy 75}' failed that test). A cell is interacted with when a quaff or dip prompt, the water or sink result messages,
or a sink kick message appears with the hero standing on it (kick: within one cell).

## Part A: vault pursuit
```
levels dropped because the vault was robbed before the first sound: 22
heist levels in the game data: 142, of which a vault sound was heard on 130 (92%)

== ascended: known vault levels 387 in 65 games; outcomes {'short': 183, 'digging': 32, 'ignored': 130, 'heist': 30, 'opening': 12}
all (heist+opening)    known  387 decidable  204  pursued  42 = 20.6% (90% 14 to 29), games 65
heist only             known  387 decidable  204  pursued  30 = 14.7% (90% 8 to 23), games 65
heist+opening+dig msgs known  387 decidable  204  pursued  74 = 36.3% (90% 29 to 45), games 65
  evidence kinds: Counter({'count': 211, 'foot': 139, 'search': 37})
  by Dlvl
    1-4                    known  143 decidable   85  pursued  19 = 22.4% (90% 11 to 34), games 45
    5-9                    known   91 decidable   55  pursued   7 = 12.7% (90% 3 to 19), games 32
    10-14                  known   74 decidable   33  pursued   7 = 21.2% (90% 10 to 37), games 29
    15-19                  known   31 decidable   12  pursued   5 = 41.7% (90% 0 to 69), games 16
    20+                    known   47 decidable   18  pursued   4 = 22.2% (90% 8 to 43), games 20
  by XL
    1-7                    known  145 decidable   94  pursued  19 = 20.2% (90% 10 to 33), games 46
    8-12                   known   91 decidable   70  pursued  18 = 25.7% (90% 16 to 40), games 18
    13-17                  known   56 decidable   21  pursued   2 =  9.5% (90% 0 to 25), games 13
    18+                    known   95 decidable   19  pursued   3 = 15.8% (90% 4 to 31), games 28
  by time observed after
    300-999                known  301 decidable  118  pursued  27 = 22.9% (90% 12 to 32), games 57
    1000-2999              known   61 decidable   61  pursued  10 = 16.4% (90% 8 to 32), games 22
    3000+                  known   25 decidable   25  pursued   5 = 20.0% (90% 8 to 31), games 13
  by digging tool in final inventory
    tool                   known  299 decidable  154  pursued  29 = 18.8% (90% 12 to 28), games 58
    none                   known   59 decidable   31  pursued   7 = 22.6% (90% 14 to 33), games 8
    no dumplog             known   29 decidable   19  pursued   6 = 31.6% (90% 8 to 70), games 7
  by heard
    counting               known  211 decidable  147  pursued  31 = 21.1% (90% 14 to 31), games 48
    footsteps/search       known  176 decidable   57  pursued  11 = 19.3% (90% 9 to 31), games 47
  by role (>=15 known levels)
    Val                    known   63 decidable   36  pursued  12 = 33.3% (90% 15 to 49), games 21
    Wiz                    known   51 decidable   34  pursued   6 = 17.6% (90% 7 to 29), games 15
    Tou                    known   47 decidable   23  pursued   0 =  0.0% (90% 0 to 0), games 16
    Sam                    known   32 decidable   13  pursued   1 =  7.7% (90% 0 to 29), games 9
    Arc                    known   30 decidable   19  pursued  13 = 68.4% (90% 58 to 80), games 10
    Pri                    known   30 decidable   11  pursued   1 =  9.1% (90% 0 to 15), games 10
    Ran                    known   24 decidable   14  pursued   0 =  0.0% (90% 0 to 0), games 7
    Bar                    known   22 decidable    9  pursued   2 = 22.2% (90% 0 to 38), games 7
    Kni                    known   20 decidable   12  pursued   0 =  0.0% (90% 0 to 0), games 7
    Hea                    known   20 decidable   11  pursued   1 =  9.1% (90% 0 to 29), games 7
    Rog                    known   19 decidable    9  pursued   1 = 11.1% (90% 0 to 60), games 6
    Cav                    known   18 decidable    7  pursued   1 = 14.3% (90% 0 to 50), games 9

== near: known vault levels 564 in 124 games; outcomes {'short': 245, 'opening': 26, 'ignored': 199, 'heist': 62, 'digging': 32}
all (heist+opening)    known  564 decidable  319  pursued  88 = 27.6% (90% 21 to 35), games 124
heist only             known  564 decidable  319  pursued  62 = 19.4% (90% 14 to 25), games 124
heist+opening+dig msgs known  564 decidable  319  pursued 120 = 37.6% (90% 30 to 44), games 124
  evidence kinds: Counter({'count': 364, 'foot': 178, 'search': 22})
  by Dlvl
    1-4                    known  206 decidable  141  pursued  25 = 17.7% (90% 10 to 26), games 80
    5-9                    known  129 decidable   77  pursued  25 = 32.5% (90% 23 to 42), games 61
    10-14                  known   83 decidable   36  pursued  16 = 44.4% (90% 25 to 62), games 41
    15-19                  known   80 decidable   38  pursued  11 = 28.9% (90% 16 to 46), games 44
    20+                    known   64 decidable   26  pursued  11 = 42.3% (90% 24 to 60), games 38
  by XL
    1-7                    known  261 decidable  185  pursued  37 = 20.0% (90% 13 to 28), games 83
    8-12                   known  176 decidable   91  pursued  31 = 34.1% (90% 24 to 45), games 55
    13-17                  known  105 decidable   39  pursued  19 = 48.7% (90% 26 to 67), games 39
    18+                    known   22 decidable    4  pursued   1 = 25.0% (90% 0 to 67), games 13
  by time observed after
    300-999                known  503 decidable  258  pursued  70 = 27.1% (90% 20 to 35), games 123
    1000-2999              known   45 decidable   45  pursued  12 = 26.7% (90% 14 to 38), games 28
    3000+                  known   16 decidable   16  pursued   6 = 37.5% (90% 15 to 53), games 13
  by digging tool in final inventory
    tool                   known  244 decidable  138  pursued  47 = 34.1% (90% 24 to 45), games 69
    none                   known   13 decidable    7  pursued   0 =  0.0% (90% 0 to 0), games 5
    no dumplog             known  307 decidable  174  pursued  41 = 23.6% (90% 16 to 31), games 80
  by heard
    counting               known  364 decidable  243  pursued  61 = 25.1% (90% 18 to 32), games 98
    footsteps/search       known  200 decidable   76  pursued  27 = 35.5% (90% 25 to 46), games 88
  by role (>=15 known levels)
    Val                    known  127 decidable   71  pursued   5 =  7.0% (90% 3 to 13), games 30
    Wiz                    known  123 decidable   80  pursued  18 = 22.5% (90% 13 to 33), games 31
    Sam                    known   63 decidable   30  pursued  12 = 40.0% (90% 0 to 47), games 9
    Arc                    known   45 decidable   38  pursued  26 = 68.4% (90% 50 to 88), games 12
    Kni                    known   33 decidable   13  pursued   4 = 30.8% (90% 12 to 47), games 9
    Rog                    known   28 decidable   14  pursued   3 = 21.4% (90% 5 to 47), games 8
    Cav                    known   28 decidable   10  pursued   4 = 40.0% (90% 14 to 80), games 7
    Tou                    known   28 decidable   11  pursued   1 =  9.1% (90% 0 to 27), games 7
    Pri                    known   25 decidable   18  pursued   9 = 50.0% (90% 28 to 70), games 10
    Ran                    known   20 decidable   11  pursued   0 =  0.0% (90% 0 to 0), games 8
    Hea                    known   18 decidable   11  pursued   2 = 18.2% (90% 0 to 50), games 5
    Mon                    known   16 decidable    9  pursued   4 = 44.4% (90% 0 to 78), games 9
```

## Part B: fountains and sinks (cells seen at least 8 turns)
```
cells counted only if the glyph was seen on at least 8 distinct game turns

######## FOUNTAINS

== ascended: 1524 fountain cells seen on 612 (game,level) in 75 games of 334 with replays
    cell walked onto       n=1524 games= 75  33.5% (90% 26 to 39)
    cell interacted        n=1524 games= 75  12.1% (90% 7 to 17)
    interacted: quaff      n=1524 games= 75   0.6% (90% 0 to 1)
    interacted: dip        n=1524 games= 75  11.5% (90% 6 to 16)
    interacted: other result n=1524 games= 75   8.7% (90% 5 to 12)
  per level: 103 of 612 levels with a seen fountain had an interaction (16.8%)
  per game: 23 of 75 games that saw a fountain interacted at least once (30.7%)
  by Dlvl: share of levels (game,loc) with an interaction
    1-4        levels  136 interacted   33 = 24.3%
    5-9        levels  141 interacted   29 = 20.6%
    10-14      levels   96 interacted   15 = 15.6%
    15-19      levels   65 interacted    7 = 10.8%
    20+        levels  174 interacted   19 = 10.9%
  by XL when first seen: share of levels (game,loc) with an interaction
    1-7        levels  167 interacted   45 = 26.9%
    8-12       levels  114 interacted   37 = 32.5%
    13-17      levels   95 interacted   20 = 21.1%
    18+        levels  337 interacted   10 =  3.0%
  by game turn when first seen: share of levels (game,loc) with an interaction
    <5k        levels  160 interacted   46 = 28.8%
    5k-20k     levels   96 interacted   27 = 28.1%
    20k+       levels  429 interacted   41 =  9.6%

== near: 2165 fountain cells seen on 826 (game,level) in 135 games of 460 with replays
    cell walked onto       n=2165 games=135  37.8% (90% 33 to 42)
    cell interacted        n=2165 games=135  12.3% (90% 8 to 16)
    interacted: quaff      n=2165 games=135   2.5% (90% 1 to 4)
    interacted: dip        n=2165 games=135  10.1% (90% 7 to 14)
    interacted: other result n=2165 games=135   8.3% (90% 5 to 11)
  per level: 143 of 826 levels with a seen fountain had an interaction (17.3%)
  per game: 42 of 135 games that saw a fountain interacted at least once (31.1%)
  by Dlvl: share of levels (game,loc) with an interaction
    1-4        levels  217 interacted   41 = 18.9%
    5-9        levels  215 interacted   52 = 24.2%
    10-14      levels  125 interacted   24 = 19.2%
    15-19      levels   91 interacted   10 = 11.0%
    20+        levels  178 interacted   16 =  9.0%
  by XL when first seen: share of levels (game,loc) with an interaction
    1-7        levels  356 interacted   73 = 20.5%
    8-12       levels  301 interacted   65 = 21.6%
    13-17      levels  208 interacted   19 =  9.1%
    18+        levels   88 interacted    4 =  4.5%
  by game turn when first seen: share of levels (game,loc) with an interaction
    <5k        levels  352 interacted   71 = 20.2%
    5k-20k     levels  242 interacted   54 = 22.3%
    20k+       levels  345 interacted   35 = 10.1%

######## SINKS

== ascended: 233 sink cells seen on 166 (game,level) in 58 games of 334 with replays
    cell walked onto       n= 233 games= 58  21.0% (90% 15 to 26)
    cell interacted        n= 233 games= 58   3.4% (90% 1 to 7)
    interacted: quaff      n= 233 games= 58   0.0% (90% 0 to 0)
    interacted: dip        n= 233 games= 58   0.4% (90% 0 to 1)
    interacted: other result n= 233 games= 58   3.4% (90% 1 to 7)
  per level: 7 of 166 levels with a seen sink had an interaction (4.2%)
  per game: 5 of 58 games that saw a sink interacted at least once (8.6%)
  by Dlvl: share of levels (game,loc) with an interaction
    1-4        levels   51 interacted    3 =  5.9%
    5-9        levels   38 interacted    1 =  2.6%
    10-14      levels   27 interacted    1 =  3.7%
    15-19      levels   17 interacted    1 =  5.9%
    20+        levels   33 interacted    1 =  3.0%
  by XL when first seen: share of levels (game,loc) with an interaction
    1-7        levels   43 interacted    3 =  7.0%
    8-12       levels   27 interacted    3 = 11.1%
    13-17      levels   25 interacted    0 =  0.0%
    18+        levels   87 interacted    1 =  1.1%
  by game turn when first seen: share of levels (game,loc) with an interaction
    <5k        levels   41 interacted    3 =  7.3%
    5k-20k     levels   22 interacted    1 =  4.5%
    20k+       levels  115 interacted    3 =  2.6%

== near: 302 sink cells seen on 217 (game,level) in 79 games of 460 with replays
    cell walked onto       n= 302 games= 79  32.5% (90% 27 to 39)
    cell interacted        n= 302 games= 79   6.3% (90% 3 to 11)
    interacted: quaff      n= 302 games= 79   2.0% (90% 0 to 5)
    interacted: dip        n= 302 games= 79   0.7% (90% 0 to 1)
    interacted: other result n= 302 games= 79   5.6% (90% 2 to 10)
  per level: 18 of 217 levels with a seen sink had an interaction (8.3%)
  per game: 9 of 79 games that saw a sink interacted at least once (11.4%)
  by Dlvl: share of levels (game,loc) with an interaction
    1-4        levels   65 interacted    4 =  6.2%
    5-9        levels   62 interacted    5 =  8.1%
    10-14      levels   39 interacted    3 =  7.7%
    15-19      levels   24 interacted    4 = 16.7%
    20+        levels   27 interacted    2 =  7.4%
  by XL when first seen: share of levels (game,loc) with an interaction
    1-7        levels   82 interacted    6 =  7.3%
    8-12       levels   83 interacted   10 = 12.0%
    13-17      levels   46 interacted    2 =  4.3%
    18+        levels   16 interacted    0 =  0.0%
  by game turn when first seen: share of levels (game,loc) with an interaction
    <5k        levels   75 interacted    6 =  8.0%
    5k-20k     levels   71 interacted    7 =  9.9%
    20k+       levels   78 interacted    5 =  6.4%

######## EXCALIBUR attempts (dip prompt naming a long sword, or the Lady messages)
  ascended: 10 of 334 games with a long-sword dip or Lady message; blessed 7, denied 0; median XL 12
  near: 15 of 460 games with a long-sword dip or Lady message; blessed 9, denied 0; median XL 9
```
