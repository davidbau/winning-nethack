# Vaults, fountains and sinks: rerun on rawN

Rerun of the group on rawN (data/v2/rawn-MANIFEST.json): 708 games (277 ascender, 431 near-ascender) with at least one native-size tty or curses piece, against 794 (334, 460) before; the 86 games that have only 80x24 legacy pieces are out.  Records are split into one message each.  Detectors that replayed on 80x24 now replay at the recorded size (tty: tools/sizeaudit_extract.Ctx; curses: tools/curses_extract.CCtx) through tools/v2_replay.py.

Vault part: optional_vault.py on rawNs (unchanged) and v2_optional_vault_analyze.py.  Fountain and sink part: tools/v2_screens.py (one pass over all 1,071 tty and curses pieces; FountainScan reads the "{" glyph and its colour on every chunk, with the map in tty coordinates) then optional_fs.py and v2_optional_fs_analyze.py.

## Vault tables

```
levels dropped because the vault was robbed before the first sound: 24
heist levels in the game data: 164, of which a vault sound was heard on 148 (90%)

== ascended: known vault levels 513 in 74 games; outcomes {'short': 229, 'digging': 29, 'ignored': 180, 'opening': 41, 'heist': 34}
all (heist+opening)    known  513 decidable  284  pursued  75 = 26.4% (90% 21 to 34), games 74
heist only             known  513 decidable  284  pursued  34 = 12.0% (90% 6 to 20), games 74
heist+opening+dig msgs known  513 decidable  284  pursued 104 = 36.6% (90% 31 to 45), games 74
  evidence kinds: Counter({'count': 317, 'foot': 153, 'search': 43})
  by Dlvl
    1-4                    known  201 decidable  134  pursued  30 = 22.4% (90% 15 to 33), games 55
    5-9                    known  118 decidable   80  pursued  26 = 32.5% (90% 18 to 41), games 37
    10-14                  known   88 decidable   34  pursued  10 = 29.4% (90% 18 to 45), games 30
    15-19                  known   49 decidable   19  pursued   5 = 26.3% (90% 0 to 59), games 20
    20+                    known   57 decidable   17  pursued   4 = 23.5% (90% 8 to 50), games 21
  by XL
    1-7                    known  206 decidable  152  pursued  40 = 26.3% (90% 19 to 36), games 53
    8-12                   known  111 decidable   87  pursued  27 = 31.0% (90% 24 to 43), games 21
    13-17                  known   77 decidable   26  pursued   4 = 15.4% (90% 5 to 45), games 16
    18+                    known  119 decidable   19  pursued   4 = 21.1% (90% 6 to 36), games 32
  by time observed after
    300-999                known  415 decidable  186  pursued  45 = 24.2% (90% 18 to 33), games 70
    1000-2999              known   75 decidable   75  pursued  23 = 30.7% (90% 20 to 45), games 26
    3000+                  known   23 decidable   23  pursued   7 = 30.4% (90% 16 to 43), games 11
  by digging tool in final inventory
    tool                   known  422 decidable  234  pursued  58 = 24.8% (90% 19 to 34), games 67
    none                   known   63 decidable   32  pursued  10 = 31.2% (90% 19 to 58), games 10
    no dumplog             known   28 decidable   18  pursued   7 = 38.9% (90% 18 to 75), games 7
  by heard
    counting               known  317 decidable  229  pursued  55 = 24.0% (90% 19 to 33), games 55
    footsteps/search       known  196 decidable   55  pursued  20 = 36.4% (90% 21 to 51), games 51
  by role (>=15 known levels)
    Val                    known   82 decidable   52  pursued  23 = 44.2% (90% 31 to 60), games 21
    Tou                    known   72 decidable   37  pursued   4 = 10.8% (90% 3 to 21), games 18
    Wiz                    known   54 decidable   36  pursued   8 = 22.2% (90% 14 to 33), games 16
    Sam                    known   42 decidable   21  pursued   3 = 14.3% (90% 0 to 38), games 11
    Arc                    known   36 decidable   21  pursued  16 = 76.2% (90% 63 to 90), games 11
    Pri                    known   35 decidable   17  pursued   2 = 11.8% (90% 0 to 17), games 10
    Rog                    known   34 decidable   16  pursued   1 =  6.2% (90% 0 to 25), games 9
    Hea                    known   32 decidable   18  pursued   3 = 16.7% (90% 0 to 29), games 9
    Ran                    known   30 decidable   19  pursued   1 =  5.3% (90% 0 to 10), games 7
    Bar                    known   30 decidable   13  pursued   3 = 23.1% (90% 0 to 31), games 9
    Kni                    known   30 decidable   15  pursued   5 = 33.3% (90% 0 to 60), games 8
    Cav                    known   19 decidable    9  pursued   2 = 22.2% (90% 0 to 44), games 9
    Mon                    known   17 decidable   10  pursued   4 = 40.0% (90% 0 to 80), games 8

== near: known vault levels 688 in 134 games; outcomes {'short': 292, 'opening': 59, 'ignored': 239, 'heist': 72, 'digging': 26}
all (heist+opening)    known  688 decidable  396  pursued 131 = 33.1% (90% 27 to 39), games 134
heist only             known  688 decidable  396  pursued  72 = 18.2% (90% 13 to 23), games 134
heist+opening+dig msgs known  688 decidable  396  pursued 157 = 39.6% (90% 33 to 46), games 134
  evidence kinds: Counter({'count': 460, 'foot': 204, 'search': 24})
  by Dlvl
    1-4                    known  245 decidable  173  pursued  40 = 23.1% (90% 16 to 31), games 92
    5-9                    known  160 decidable   98  pursued  39 = 39.8% (90% 30 to 49), games 69
    10-14                  known  100 decidable   41  pursued  19 = 46.3% (90% 29 to 62), games 45
    15-19                  known   96 decidable   46  pursued  15 = 32.6% (90% 22 to 46), games 48
    20+                    known   87 decidable   38  pursued  18 = 47.4% (90% 33 to 61), games 48
  by XL
    1-7                    known  304 decidable  226  pursued  56 = 24.8% (90% 17 to 32), games 92
    8-12                   known  217 decidable  115  pursued  43 = 37.4% (90% 29 to 47), games 61
    13-17                  known  142 decidable   51  pursued  29 = 56.9% (90% 40 to 72), games 46
    18+                    known   25 decidable    4  pursued   3 = 75.0% (90% 33 to 100), games 12
  by time observed after
    300-999                known  611 decidable  319  pursued 105 = 32.9% (90% 26 to 39), games 132
    1000-2999              known   64 decidable   64  pursued  19 = 29.7% (90% 20 to 38), games 41
    3000+                  known   13 decidable   13  pursued   7 = 53.8% (90% 33 to 73), games 10
  by digging tool in final inventory
    tool                   known  311 decidable  173  pursued  68 = 39.3% (90% 30 to 49), games 77
    none                   known   13 decidable    7  pursued   0 =  0.0% (90% 0 to 0), games 5
    no dumplog             known  364 decidable  216  pursued  63 = 29.2% (90% 22 to 37), games 85
  by heard
    counting               known  460 decidable  313  pursued  92 = 29.4% (90% 23 to 35), games 112
    footsteps/search       known  228 decidable   83  pursued  39 = 47.0% (90% 37 to 57), games 88
  by role (>=15 known levels)
    Val                    known  145 decidable   87  pursued  12 = 13.8% (90% 6 to 22), games 34
    Wiz                    known  144 decidable   89  pursued  29 = 32.6% (90% 22 to 44), games 32
    Sam                    known   72 decidable   39  pursued  14 = 35.9% (90% 7 to 44), games 10
    Arc                    known   59 decidable   47  pursued  38 = 80.9% (90% 65 to 96), games 14
    Kni                    known   47 decidable   22  pursued   4 = 18.2% (90% 5 to 36), games 10
    Tou                    known   41 decidable   21  pursued   4 = 19.0% (90% 0 to 30), games 7
    Ran                    known   33 decidable   16  pursued   4 = 25.0% (90% 0 to 57), games 9
    Rog                    known   29 decidable   14  pursued   3 = 21.4% (90% 6 to 45), games 8
    Cav                    known   29 decidable   12  pursued   4 = 33.3% (90% 9 to 64), games 7
    Mon                    known   28 decidable   11  pursued   6 = 54.5% (90% 14 to 82), games 10
    Pri                    known   27 decidable   18  pursued  10 = 55.6% (90% 28 to 81), games 11
    Hea                    known   19 decidable   13  pursued   3 = 23.1% (90% 10 to 50), games 6
    Bar                    known   15 decidable    7  pursued   0 =  0.0% (90% 0 to 0), games 8
```

## Fountain and sink tables

```
cells counted only if the glyph was seen on at least 8 distinct game turns

######## FOUNTAINS

== ascended: 2022 fountain cells seen on 833 (game,level) in 95 games of 277 with replays
    cell walked onto       n=2022 games= 95  39.1% (90% 32 to 45)
    cell interacted        n=2022 games= 95  14.2% (90% 10 to 19)
    interacted: quaff      n=2022 games= 95   0.7% (90% 0 to 1)
    interacted: dip        n=2022 games= 95  13.7% (90% 9 to 18)
    interacted: other result n=2022 games= 95  11.0% (90% 7 to 15)
  per level: 153 of 833 levels with a seen fountain had an interaction (18.4%)
  per game: 33 of 95 games that saw a fountain interacted at least once (34.7%)
  by Dlvl: share of levels (game,loc) with an interaction
    1-4        levels  172 interacted   44 = 25.6%
    5-9        levels  198 interacted   47 = 23.7%
    10-14      levels  117 interacted   27 = 23.1%
    15-19      levels   85 interacted    9 = 10.6%
    20+        levels  261 interacted   26 = 10.0%
  by XL when first seen: share of levels (game,loc) with an interaction
    1-7        levels  237 interacted   67 = 28.3%
    8-12       levels  151 interacted   66 = 43.7%
    13-17      levels  157 interacted   24 = 15.3%
    18+        levels  429 interacted   14 =  3.3%
  by game turn when first seen: share of levels (game,loc) with an interaction
    <5k        levels  226 interacted   65 = 28.8%
    5k-20k     levels  137 interacted   49 = 35.8%
    20k+       levels  578 interacted   58 = 10.0%

== near: 2336 fountain cells seen on 1074 (game,level) in 162 games of 431 with replays
    cell walked onto       n=2336 games=162  41.1% (90% 37 to 45)
    cell interacted        n=2336 games=162  13.0% (90% 9 to 16)
    interacted: quaff      n=2336 games=162   2.4% (90% 1 to 4)
    interacted: dip        n=2336 games=162  10.4% (90% 7 to 14)
    interacted: other result n=2336 games=162   9.4% (90% 6 to 12)
  per level: 171 of 1074 levels with a seen fountain had an interaction (15.9%)
  per game: 59 of 162 games that saw a fountain interacted at least once (36.4%)
  by Dlvl: share of levels (game,loc) with an interaction
    1-4        levels  259 interacted   49 = 18.9%
    5-9        levels  279 interacted   62 = 22.2%
    10-14      levels  166 interacted   29 = 17.5%
    15-19      levels  125 interacted   11 =  8.8%
    20+        levels  245 interacted   20 =  8.2%
  by XL when first seen: share of levels (game,loc) with an interaction
    1-7        levels  429 interacted   84 = 19.6%
    8-12       levels  372 interacted   74 = 19.9%
    13-17      levels  287 interacted   24 =  8.4%
    18+        levels  126 interacted    5 =  4.0%
  by game turn when first seen: share of levels (game,loc) with an interaction
    <5k        levels  425 interacted   83 = 19.5%
    5k-20k     levels  282 interacted   62 = 22.0%
    20k+       levels  488 interacted   43 =  8.8%

######## SINKS

== ascended: 295 sink cells seen on 228 (game,level) in 70 games of 277 with replays
    cell walked onto       n= 295 games= 70  33.2% (90% 24 to 42)
    cell interacted        n= 295 games= 70   4.7% (90% 2 to 8)
    interacted: quaff      n= 295 games= 70   0.0% (90% 0 to 0)
    interacted: dip        n= 295 games= 70   1.0% (90% 0 to 2)
    interacted: other result n= 295 games= 70   4.7% (90% 2 to 8)
  per level: 13 of 228 levels with a seen sink had an interaction (5.7%)
  per game: 9 of 70 games that saw a sink interacted at least once (12.9%)
  by Dlvl: share of levels (game,loc) with an interaction
    1-4        levels   75 interacted    6 =  8.0%
    5-9        levels   48 interacted    3 =  6.2%
    10-14      levels   38 interacted    1 =  2.6%
    15-19      levels   26 interacted    2 =  7.7%
    20+        levels   41 interacted    1 =  2.4%
  by XL when first seen: share of levels (game,loc) with an interaction
    1-7        levels   66 interacted    8 = 12.1%
    8-12       levels   41 interacted    4 =  9.8%
    13-17      levels   37 interacted    0 =  0.0%
    18+        levels  106 interacted    1 =  0.9%
  by game turn when first seen: share of levels (game,loc) with an interaction
    <5k        levels   63 interacted    8 = 12.7%
    5k-20k     levels   35 interacted    2 =  5.7%
    20k+       levels  152 interacted    3 =  2.0%

== near: 293 sink cells seen on 256 (game,level) in 103 games of 431 with replays
    cell walked onto       n= 293 games=103  41.6% (90% 35 to 48)
    cell interacted        n= 293 games=103   7.5% (90% 4 to 11)
    interacted: quaff      n= 293 games=103   2.0% (90% 0 to 5)
    interacted: dip        n= 293 games=103   0.7% (90% 0 to 1)
    interacted: other result n= 293 games=103   6.5% (90% 3 to 10)
  per level: 21 of 256 levels with a seen sink had an interaction (8.2%)
  per game: 12 of 103 games that saw a sink interacted at least once (11.7%)
  by Dlvl: share of levels (game,loc) with an interaction
    1-4        levels   77 interacted    5 =  6.5%
    5-9        levels   68 interacted    6 =  8.8%
    10-14      levels   46 interacted    4 =  8.7%
    15-19      levels   29 interacted    4 = 13.8%
    20+        levels   36 interacted    2 =  5.6%
  by XL when first seen: share of levels (game,loc) with an interaction
    1-7        levels   93 interacted    7 =  7.5%
    8-12       levels   82 interacted   11 = 13.4%
    13-17      levels   61 interacted    3 =  4.9%
    18+        levels   24 interacted    0 =  0.0%
  by game turn when first seen: share of levels (game,loc) with an interaction
    <5k        levels   89 interacted    8 =  9.0%
    5k-20k     levels   62 interacted    7 = 11.3%
    20k+       levels  108 interacted    6 =  5.6%

######## EXCALIBUR attempts (dip prompt naming a long sword, or the Lady messages)
  ascended: 12 of 277 games with a long-sword dip or Lady message; blessed 9, denied 0; median XL 11
  near: 16 of 431 games with a long-sword dip or Lady message; blessed 10, denied 0; median XL 9
```
