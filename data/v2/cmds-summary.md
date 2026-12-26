# Commands (rerun on rawN, tty and curses pieces)

Source: tools/v2_*_scan.py read a message stream built from the rawN records (v2_stream.py), not the ttyrec bytes. Cohorts: ascended, near (defeated_medusa, entered_gehennom or maxlvl >= 20), ordinary (5,000+ turns, accounts with 3+ such games). Legacy 80x24 pieces (121) are excluded. Old values and changes: analysis-compare.md. Menu-title signatures (pickup menu, overview, spell menu, and so on) are counted on tty pieces only, because the curses reader skips menu overlays.

```
{'ascended': 112, 'near': 202, 'other': 242} {'ascended': 2.28, 'near': 2.19, 'other': 3.33}
signal (per 1k turns)      ascended               near                   other                 
cmd:twoweap_on              0.96 [ 0.54- 1.69] n=2178 |  0.24 [ 0.14- 0.39] n=521 |  0.01 [ 0.01- 0.02] n=38
farlook:priest              0.88 [ 0.46- 1.65] n=1999 |  0.15 [ 0.09- 0.24] n=329 |  0.05 [ 0.03- 0.07] n=165
cmd:apply_prompt           60.77 [41.74-91.38] n=138160 | 26.63 [20.53-36.25] n=58173 |  8.47 [ 6.42-11.01] n=28186
cmd:spellmenu               0.18 [ 0.07- 0.33] n=420 |  0.06 [ 0.03- 0.11] n=135 |  0.04 [ 0.03- 0.06] n=144
farlook:unexplored          0.84 [ 0.57- 1.27] n=1911 |  0.65 [ 0.43- 0.99] n=1423 |  0.28 [ 0.21- 0.36] n=932
cmd:callmon                 2.33 [ 1.33- 3.65] n=5301 |  0.96 [ 0.61- 1.37] n=2106 |  0.80 [ 0.41- 1.23] n=2675
cmd:travel                 21.15 [13.14-28.42] n=48095 | 15.61 [10.99-22.94] n=34110 |  7.42 [ 5.06- 9.84] n=24695
cmd:autopickup_toggle       0.47 [ 0.15- 1.12] n=1059 |  0.28 [ 0.18- 0.42] n=601 |  0.19 [ 0.12- 0.27] n=634
cmd:kick                    0.01 [ 0.00- 0.02] n=18 |  0.00 [ 0.00- 0.01] n=9 |  0.00 [ 0.00- 0.01] n=11
farlook:trap                0.80 [ 0.55- 1.22] n=1829 |  0.56 [ 0.40- 0.80] n=1227 |  0.36 [ 0.26- 0.49] n=1205
farlook:shk                 0.00 [ 0.00- 0.01] n=9 |  0.01 [ 0.00- 0.02] n=17 |  0.00 [ 0.00- 0.00] n=6
farlook:stairs              0.35 [ 0.25- 0.48] n=790 |  0.36 [ 0.26- 0.49] n=779 |  0.17 [ 0.11- 0.25] n=580
farlook:mon_class           0.48 [ 0.29- 0.79] n=1084 |  0.66 [ 0.21- 1.44] n=1446 |  0.26 [ 0.16- 0.36] n=850
cmd:pickup_menu             6.94 [ 4.43-10.06] n=15787 |  6.25 [ 5.49- 7.03] n=13649 |  3.78 [ 3.29- 4.31] n=12593
farlook:watch               0.29 [ 0.19- 0.46] n=656 |  0.17 [ 0.10- 0.27] n=361 |  0.16 [ 0.10- 0.22] n=534
cmd:farlook                 5.18 [ 3.37- 8.13] n=11785 |  4.87 [ 3.13- 8.06] n=10633 |  2.91 [ 2.05- 3.85] n=9691
farlook:floor_obj           3.03 [ 2.08- 4.66] n=6891 |  2.81 [ 1.90- 4.44] n=6141 |  1.81 [ 1.27- 2.43] n=6025
cmd:msghist                 1.02 [ 0.64- 1.58] n=2328 |  0.96 [ 0.72- 1.17] n=2094 |  0.62 [ 0.49- 0.79] n=2073
farlook:peaceful            0.47 [ 0.33- 0.67] n=1059 |  0.50 [ 0.32- 0.82] n=1098 |  0.29 [ 0.19- 0.41] n=976
cmd:multishot               2.95 [ 1.30- 5.94] n=6707 |  1.06 [ 0.71- 1.55] n=2318 |  1.90 [ 0.99- 3.12] n=6324
cmd:overview                0.16 [ 0.11- 0.22] n=355 |  0.18 [ 0.13- 0.24] n=394 |  0.10 [ 0.07- 0.14] n=338
cmd:vanquished              0.00 [ 0.00- 0.00] n=4 |  0.00 [ 0.00- 0.00] n=1 |  0.00 [ 0.00- 0.00] n=4
farlook:altar               0.22 [ 0.16- 0.32] n=498 |  0.26 [ 0.18- 0.37] n=569 |  0.16 [ 0.11- 0.22] n=530
farlook:tame                0.10 [ 0.06- 0.16] n=218 |  0.09 [ 0.06- 0.13] n=192 |  0.07 [ 0.05- 0.09] n=234
farlook:door                1.02 [ 0.75- 1.45] n=2329 |  1.03 [ 0.73- 1.53] n=2247 |  0.87 [ 0.62- 1.15] n=2891
cmd:swap_none               0.10 [ 0.07- 0.15] n=234 |  0.08 [ 0.06- 0.12] n=185 |  0.10 [ 0.05- 0.16] n=324
cmd:annotate                0.63 [ 0.25- 0.94] n=1443 |  0.63 [ 0.40- 0.98] n=1376 |  0.65 [ 0.32- 1.00] n=2151
cmd:swap                    1.68 [ 1.09- 2.27] n=3826 |  1.44 [ 1.01- 1.99] n=3140 |  1.87 [ 0.95- 3.04] n=6218
cmd:conduct                 0.01 [ 0.00- 0.02] n=22 |  0.02 [ 0.01- 0.04] n=49 |  0.01 [ 0.00- 0.02] n=39
cmd:no_ammo                 0.15 [ 0.07- 0.34] n=344 |  0.14 [ 0.09- 0.20] n=299 |  0.21 [ 0.15- 0.28] n=696
cmd:twohand_wield           0.19 [ 0.09- 0.29] n=438 |  0.16 [ 0.08- 0.28] n=353 |  0.27 [ 0.17- 0.39] n=901
cmd:count                   3.09 [ 2.38- 3.75] n=7027 |  4.19 [ 2.29- 6.59] n=9158 |  4.88 [ 3.74- 6.06] n=16241
farlook:forsale             0.26 [ 0.13- 0.37] n=582 |  0.43 [ 0.26- 0.60] n=931 |  0.41 [ 0.25- 0.65] n=1374
cmd:pray                    0.17 [ 0.12- 0.22] n=393 |  0.31 [ 0.24- 0.40] n=686 |  0.46 [ 0.32- 0.61] n=1535
cmd:shield_twohand_block    0.00 [ 0.00- 0.00] n=5 |  0.02 [ 0.01- 0.05] n=45 |  0.01 [ 0.00- 0.01] n=23

Per-account median rate per 1k turns (accounts with >=3000 observed turns) and share of accounts with any use
annotate                  0.00 used  31% (n=72) |  0.00 used  41% (n=106) |  0.00 used  34% (n=169)
apply_prompt             26.27 used  95% (n=72) | 13.63 used  94% (n=106) |  2.90 used  94% (n=169)
autopickup_toggle         0.00 used  44% (n=72) |  0.00 used  39% (n=106) |  0.00 used  28% (n=169)
callmon                   0.19 used  72% (n=72) |  0.15 used  55% (n=106) |  0.02 used  51% (n=169)
conduct                   0.00 used   6% (n=72) |  0.00 used   9% (n=106) |  0.00 used   4% (n=169)
count                     1.71 used  77% (n=72) |  1.34 used  78% (n=106) |  1.85 used  77% (n=169)
farlook                   2.18 used  86% (n=72) |  1.21 used  78% (n=106) |  0.62 used  78% (n=169)
kick                      0.00 used   4% (n=72) |  0.00 used   2% (n=106) |  0.00 used   4% (n=169)
msghist                   0.55 used  63% (n=72) |  0.55 used  66% (n=106) |  0.51 used  72% (n=169)
multishot                 0.05 used  50% (n=72) |  0.00 used  33% (n=106) |  0.00 used  27% (n=169)
no_ammo                   0.00 used  41% (n=72) |  0.00 used  35% (n=106) |  0.00 used  42% (n=169)
overview                  0.00 used  45% (n=72) |  0.00 used  43% (n=106) |  0.00 used  33% (n=169)
pickup_menu               7.43 used  70% (n=72) |  6.42 used  74% (n=106) |  3.81 used  81% (n=169)
pray                      0.08 used  61% (n=72) |  0.15 used  71% (n=106) |  0.21 used  75% (n=169)
shield_twohand_block      0.00 used   6% (n=72) |  0.00 used   6% (n=106) |  0.00 used   5% (n=169)
spellmenu                 0.00 used  20% (n=72) |  0.00 used  18% (n=106) |  0.00 used  16% (n=169)
swap                      0.55 used  77% (n=72) |  0.47 used  66% (n=106) |  0.13 used  58% (n=169)
swap_none                 0.00 used  47% (n=72) |  0.00 used  28% (n=106) |  0.00 used  23% (n=169)
travel                    9.43 used  76% (n=72) |  3.23 used  66% (n=106) |  1.54 used  60% (n=169)
twohand_wield             0.00 used  29% (n=72) |  0.00 used  27% (n=106) |  0.00 used  38% (n=169)
twoweap_on                0.00 used  47% (n=72) |  0.00 used  19% (n=106) |  0.00 used   7% (n=169)
vanquished                0.00 used   1% (n=72) |  0.00 used   0% (n=106) |  0.00 used   2% (n=169)
fl:altar                  0.13 used  68% (n=72) |  0.00 used  49% (n=106) |  0.00 used  44% (n=169)
fl:door                   0.69 used  83% (n=72) |  0.31 used  73% (n=106) |  0.28 used  68% (n=169)
fl:floor_obj              1.48 used  86% (n=72) |  0.72 used  77% (n=106) |  0.47 used  77% (n=169)
fl:forsale                0.01 used  50% (n=72) |  0.00 used  37% (n=106) |  0.00 used  47% (n=169)
fl:mon_class              0.13 used  62% (n=72) |  0.01 used  50% (n=106) |  0.00 used  46% (n=169)
fl:peaceful               0.26 used  66% (n=72) |  0.09 used  57% (n=106) |  0.02 used  52% (n=169)
fl:priest                 0.11 used  61% (n=72) |  0.00 used  33% (n=106) |  0.00 used  23% (n=169)
fl:shk                    0.00 used   8% (n=72) |  0.00 used   4% (n=106) |  0.00 used   3% (n=169)
fl:stairs                 0.13 used  61% (n=72) |  0.05 used  51% (n=106) |  0.00 used  44% (n=169)
fl:tame                   0.00 used  43% (n=72) |  0.00 used  35% (n=106) |  0.00 used  36% (n=169)
fl:trap                   0.28 used  72% (n=72) |  0.23 used  66% (n=106) |  0.10 used  60% (n=169)
fl:unexplored             0.41 used  77% (n=72) |  0.12 used  61% (n=106) |  0.09 used  62% (n=169)
fl:watch                  0.03 used  51% (n=72) |  0.00 used  41% (n=106) |  0.00 used  40% (n=169)

{'near': 59, 'ascender': 27, 'other': 53, 'few': 1}
autopickup             ascender 12/27  near 28/59  other 22/53  few 0/1
pickup_types           ascender 12/27  near 32/59  other 21/53  few 0/1
pickup_burden          ascender 5/27  near 17/59  other 6/53  few 0/1
autoopen               ascender 7/27  near 21/59  other 18/53  few 0/1
autodig                ascender 9/27  near 17/59  other 15/53  few 0/1
safe_pet               ascender 0/27  near 2/59  other 3/53  few 0/1
safe_wait              ascender 0/27  near 0/59  other 1/53  few 0/1
travel                 ascender 0/27  near 0/59  other 0/53  few 0/1
number_pad             ascender 18/27  near 36/59  other 34/53  few 0/1
runmode                ascender 2/27  near 4/59  other 2/53  few 0/1
mention_walls          ascender 0/27  near 0/59  other 0/53  few 0/1
verbose                ascender 0/27  near 0/59  other 2/53  few 0/1
showexp                ascender 11/27  near 19/59  other 18/53  few 0/1
showscore              ascender 3/27  near 4/59  other 7/53  few 0/1
time                   ascender 8/27  near 13/59  other 8/53  few 0/1
hilite_pet             ascender 11/27  near 23/59  other 18/53  few 0/1
whatis_coord           ascender 0/27  near 2/59  other 1/53  few 0/1
whatis_filter          ascender 0/27  near 0/59  other 0/53  few 0/1
force_invmenu          ascender 0/27  near 3/59  other 2/53  few 0/1
menucolors             ascender 25/27  near 59/59  other 51/53  few 1/1
msg_window             ascender 8/27  near 13/59  other 10/53  few 0/1
autoquiver             ascender 2/27  near 5/59  other 6/53  few 0/1
sortloot               ascender 6/27  near 9/59  other 5/53  few 0/1
paranoid_confirmation  ascender 6/27  near 10/59  other 13/53  few 0/1
disclose               ascender 3/27  near 7/59  other 2/53  few 0/1
dumplog                ascender 0/27  near 0/59  other 0/53  few 0/1
autodescribe           ascender 0/27  near 2/59  other 2/53  few 0/1
pile_limit             ascender 1/27  near 2/59  other 1/53  few 0/1
hilite_pile            ascender 9/27  near 14/59  other 13/53  few 0/1
color                  ascender 5/27  near 7/59  other 5/53  few 0/1
lit_corridor           ascender 6/27  near 7/59  other 6/53  few 0/1
dark_room              ascender 6/27  near 10/59  other 8/53  few 0/1
implicit_uncursed      ascender 0/27  near 0/59  other 1/53  few 0/1
mention_decor          ascender 1/27  near 0/59  other 2/53  few 0/1
rest_on_space          ascender 1/27  near 0/59  other 1/53  few 0/1
pushweapon             ascender 1/27  near 4/59  other 4/53  few 0/1
fixinv                 ascender 0/27  near 3/59  other 2/53  few 0/1
bones                  ascender 5/27  near 17/59  other 15/53  few 0/1
checkpoint             ascender 1/27  near 1/59  other 0/53  few 0/1
sparkle                ascender 0/27  near 0/59  other 0/53  few 0/1
confirm                ascender 0/27  near 1/59  other 1/53  few 0/1
query_menu             ascender 1/27  near 0/59  other 2/53  few 0/1
use_inverse            ascender 0/27  near 0/59  other 0/53  few 0/1
hitpointbar            ascender 24/27  near 56/59  other 50/53  few 1/1
status_updates         ascender 0/27  near 0/59  other 0/53  few 0/1
cmdassist              ascender 0/27  near 0/59  other 0/53  few 0/1
help                   ascender 0/27  near 0/59  other 0/53  few 0/1
tombstone              ascender 0/27  near 0/59  other 1/53  few 0/1
MSGTYPE                ascender 8/27  near 13/59  other 12/53  few 0/1
MENUCOLOR              ascender 25/27  near 59/59  other 51/53  few 1/1
autopickup_exception   ascender 7/27  near 20/59  other 2/53  few 0/1
BIND                   ascender 0/27  near 3/59  other 1/53  few 0/1

travel {'ascended': (72, 9.08, 10.02, 4.92), 'near': (106, 3.12, 2.88, 0.27), 'other': (169, 1.54, 1.01, 0.3)}
farlook {'ascended': (72, 1.95, 2.57, 1.58), 'near': (106, 1.18, 1.08, 0.59), 'other': (169, 0.62, 0.62, 0.51)}
pickup_menu {'ascended': (72, 7.41, 8.57, 9.69), 'near': (106, 6.39, 7.62, 8.37), 'other': (169, 3.81, 4.63, 4.68)}

```
