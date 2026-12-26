# Elbereth (rerun on rawN, tty and curses pieces)

Source: tools/v2_*_scan.py read a message stream built from the rawN records (v2_stream.py), not the ttyrec bytes. Cohorts: ascended, near (defeated_medusa, entered_gehennom or maxlvl >= 20), ordinary (5,000+ turns, accounts with 3+ such games). Legacy 80x24 pieces (121) are excluded. Old values and changes: analysis-compare.md. Menu-title signatures (pickup menu, overview, spell menu, and so on) are counted on tty pieces only, because the curses reader skips menu overlays.

```
done 9189 events

{
 "concentration": {
  "ascended": {
   "events": 1787,
   "accounts_total": 112,
   "accounts_with_any": 41,
   "top1_share": 0.6,
   "top3_share": 0.732,
   "top5": [
    [
     "acct0",
     1073,
     480820
    ],
    [
     "acct1",
     137,
     262253
    ],
    [
     "acct2",
     98,
     13195
    ],
    [
     "acct3",
     75,
     68531
    ],
    [
     "acct4",
     44,
     59269
    ]
   ]
  },
  "near": {
   "events": 3863,
   "accounts_total": 202,
   "accounts_with_any": 73,
   "top1_share": 0.298,
   "top3_share": 0.596,
   "top5": [
    [
     "acct0",
     1153,
     22676
    ],
    [
     "acct1",
     881,
     14420
    ],
    [
     "acct2",
     269,
     6680
    ],
    [
     "acct3",
     190,
     50772
    ],
    [
     "acct4",
     157,
     28692
    ]
   ]
  },
  "other": {
   "events": 3539,
   "accounts_total": 242,
   "accounts_with_any": 110,
   "top1_share": 0.233,
   "top3_share": 0.373,
   "top5": [
    [
     "acct0",
     826,
     8648
    ],
    [
     "acct1",
     298,
     9409
    ],
    [
     "acct2",
     195,
     78948
    ],
    [
     "acct3",
     190,
     190270
    ],
    [
     "acct4",
     176,
     54967
    ]
   ]
  }
 },
 "fromstart": {
  "ascended": {
   "pieces": 157,
   "1000": [
    35,
    132,
    0.265
   ],
   "2000": [
    45,
    110,
    0.409
   ],
   "5000": [
    52,
    77,
    0.675
   ],
   "10000": [
    31,
    39,
    0.795
   ]
  },
  "near": {
   "pieces": 242,
   "1000": [
    34,
    188,
    0.181
   ],
   "2000": [
    50,
    168,
    0.298
   ],
   "5000": [
    53,
    110,
    0.482
   ],
   "10000": [
    27,
    43,
    0.628
   ]
  },
  "other": {
   "pieces": 597,
   "1000": [
    70,
    518,
    0.135
   ],
   "2000": [
    103,
    466,
    0.221
   ],
   "5000": [
    119,
    306,
    0.389
   ],
   "10000": [
    25,
    51,
    0.49
   ]
  }
 },
 "old_vs_new_0_15k": {
  "ascended": {
   "old_pieces": 189,
   "old_turns": 1062265,
   "old_elb": 98,
   "old_elb_accounts": 12,
   "old_dust_prompts": 1493,
   "new_pieces": 547,
   "new_turns_0_15k": 1062265,
   "new_elb": 1477,
   "new_elb_accounts": 34,
   "new_prompts_0_15k": null
  },
  "near": {
   "old_pieces": 277,
   "old_turns": 1353357,
   "old_elb": 43,
   "old_elb_accounts": 16,
   "old_dust_prompts": 3782,
   "new_pieces": 524,
   "new_turns_0_15k": 1353357,
   "new_elb": 3432,
   "new_elb_accounts": 53,
   "new_prompts_0_15k": null
  },
  "other": {
   "old_pieces": 674,
   "old_turns": 3189940,
   "old_elb": 230,
   "old_elb_accounts": 36,
   "old_dust_prompts": 5051,
   "new_pieces": 688,
   "new_turns_0_15k": 3189940,
   "new_elb": 3500,
   "new_elb_accounts": 108,
   "new_prompts_0_15k": null
  }
 },
 "trimmed_all_turns": {
  "ascended": {
   "rate_without_top_account": 0.397,
   "rate_all": 0.785
  },
  "near": {
   "rate_without_top_account": 1.252,
   "rate_all": 1.766
  },
  "other": {
   "rate_without_top_account": 0.817,
   "rate_all": 1.063
  }
 }
}

{"ascended": {"accounts": 72, "pieces": 157, "roles": {"Wiz": 24, "Tou": 23, "Val": 19, "Sam": 14, "Bar": 13, "Arc": 12}, "1000": {"hit": 35, "n": 132, "accts": 62, "share": 0.265, "ci": [0.144, 0.355]}, "2000": {"hit": 45, "n": 110, "accts": 52, "share": 0.409, "ci": [0.232, 0.53]}, "5000": {"hit": 52, "n": 77, "accts": 38, "share": 0.675, "ci": [0.481, 0.811]}, "10000": {"hit": 31, "n": 39, "accts": 22, "share": 0.795, "ci": [0.56, 0.913]}, "first_turn": {"n": 87, "median": 1190, "q1": 512, "q3": 2393}}, "near": {"accounts": 110, "pieces": 242, "roles": {"Wiz": 71, "Val": 55, "Sam": 17, "Arc": 13, "Mon": 12, "Rog": 12}, "1000": {"hit": 34, "n": 188, "accts": 102, "share": 0.181, "ci": [0.121, 0.244]}, "2000": {"hit": 50, "n": 168, "accts": 89, "share": 0.298, "ci": [0.213, 0.379]}, "5000": {"hit": 53, "n": 110, "accts": 63, "share": 0.482, "ci": [0.355, 0.58]}, "10000": {"hit": 27, "n": 43, "accts": 30, "share": 0.628, "ci": [0.444, 0.759]}, "first_turn": {"n": 93, "median": 1219, "q1": 465, "q3": 2905}}, "other": {"accounts": 205, "pieces": 597, "roles": {"Wiz": 158, "Val": 80, "Arc": 75, "Tou": 62, "Pri": 55, "Rog": 41}, "1000": {"hit": 70, "n": 518, "accts": 182, "share": 0.135, "ci": [0.104, 0.17]}, "2000": {"hit": 103, "n": 466, "accts": 165, "share": 0.221, "ci": [0.178, 0.273]}, "5000": {"hit": 119, "n": 306, "accts": 123, "share": 0.389, "ci": [0.306, 0.476]}, "10000": {"hit": 25, "n": 51, "accts": 29, "share": 0.49, "ci": [0.291, 0.673]}, "first_turn": {"n": 198, "median": 1693, "q1": 429, "q3": 3067}}}

```
