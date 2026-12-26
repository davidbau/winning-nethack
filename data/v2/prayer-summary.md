# Prayer (rerun on rawN, tty and curses pieces)

Source: tools/v2_*_scan.py read a message stream built from the rawN records (v2_stream.py), not the ttyrec bytes. Cohorts: ascended, near (defeated_medusa, entered_gehennom or maxlvl >= 20), ordinary (5,000+ turns, accounts with 3+ such games). Legacy 80x24 pieces (121) are excluded. Old values and changes: analysis-compare.md. Menu-title signatures (pickup menu, overview, spell menu, and so on) are counted on tty pieces only, because the curses reader skips menu overlays.

```
ok {'ascended': (310, 112), 'near': (483, 202), 'other': (925, 242)}

{
 "rate_ratio": {
  "asc_vs_ord": [
   0.49,
   [
    0.34,
    0.7
   ]
  ],
  "near_vs_ord": [
   0.79,
   [
    0.58,
    1.07
   ]
  ]
 },
 "altar": {
  "ascended": {
   "prayers": 310,
   "altar_water_prayers": 145,
   "accounts_with_prayers": 46,
   "accounts_with_altar_water_prayer": 27,
   "accounts_with_3plus": 12,
   "top_account_share_of_altar_prayers": 0.441,
   "median_prayers_per_account": 3.0
  },
  "near": {
   "prayers": 483,
   "altar_water_prayers": 89,
   "accounts_with_prayers": 98,
   "accounts_with_altar_water_prayer": 40,
   "accounts_with_3plus": 9,
   "top_account_share_of_altar_prayers": 0.124,
   "median_prayers_per_account": 2.0
  },
  "other": {
   "prayers": 925,
   "altar_water_prayers": 60,
   "accounts_with_prayers": 151,
   "accounts_with_altar_water_prayer": 32,
   "accounts_with_3plus": 6,
   "top_account_share_of_altar_prayers": 0.117,
   "median_prayers_per_account": 3
  }
 },
 "bad": {
  "ascended": [
   {
    "T": 3641,
    "D": 7,
    "XL": 7,
    "HP": 49,
    "MHP": 49,
    "hs": "",
    "out": [
     "displeased",
     "finish"
    ]
   },
   {
    "T": 8741,
    "D": 6,
    "XL": 8,
    "HP": 94,
    "MHP": 95,
    "hs": "",
    "out": [
     "displeased",
     "finish"
    ]
   },
   {
    "T": 2615,
    "D": 5,
    "XL": 5,
    "HP": 52,
    "MHP": 52,
    "hs": "H",
    "out": [
     "displeased",
     "finish"
    ]
   },
   {
    "T": 6346,
    "D": 7,
    "XL": 7,
    "HP": 70,
    "MHP": 70,
    "hs": "",
    "out": [
     "displeased",
     "finish"
    ]
   }
  ],
  "near": [
   {
    "T": 38313,
    "D": 19,
    "XL": 13,
    "HP": 154,
    "MHP": 201,
    "hs": "",
    "out": [
     "displeased",
     "finish"
    ]
   },
   {
    "T": 6283,
    "D": 10,
    "XL": 9,
    "HP": 5,
    "MHP": 73,
    "hs": "",
    "out": [
     "displeased",
     "finish",
     "fix_sick"
    ]
   },
   {
    "T": 8052,
    "D": 6,
    "XL": 9,
    "HP": 99,
    "MHP": 99,
    "hs": "",
    "out": [
     "displeased",
     "finish"
    ]
   },
   {
    "T": 6251,
    "D": 8,
    "XL": 9,
    "HP": 4,
    "MHP": 86,
    "hs": "",
    "out": [
     "displeased",
     "finish",
     "fix_hp",
     "fix_sick"
    ]
   },
   {
    "T": 6183,
    "D": 4,
    "XL": 9,
    "HP": 9,
    "MHP": 87,
    "hs": "H",
    "out": [
     "displeased",
     "finish"
    ]
   },
   {
    "T": 11683,
    "D": 14,
    "XL": 11,
    "HP": 75,
    "MHP": 79,
    "hs": "",
    "out": [
     "blue_aura",
     "displeased",
     "finish"
    ]
   },
   {
    "T": 36826,
    "D": 30,
    "XL": 19,
    "HP": 98,
    "MHP": 98,
    "hs": "",
    "out": [
     "angered",
     "finish",
     "fry",
     "gehennom"
    ]
   },
   {
    "T": 13245,
    "D": 16,
    "XL": 9,
    "HP": 72,
    "MHP": 97,
    "hs": "",
    "out": [
     "displeased",
     "finish"
    ]
   }
  ],
  "other": [
   {
    "T": 7543,
    "D": 3,
    "XL": 7,
    "HP": 42,
    "MHP": 42,
    "hs": "F",
    "out": [
     "finish",
     "fix_blind",
     "fix_sick",
     "relearn"
    ]
   },
   {
    "T": 8015,
    "D": 6,
    "XL": 5,
    "HP": 40,
    "MHP": 40,
    "hs": "W",
    "out": [
     "finish",
     "relearn"
    ]
   },
   {
    "T": 25550,
    "D": 8,
    "XL": 10,
    "HP": 71,
    "MHP": 73,
    "hs": "",
    "out": [
     "displeased",
     "finish"
    ]
   },
   {
    "T": 7928,
    "D": 7,
    "XL": 7,
    "HP": 60,
    "MHP": 60,
    "hs": "W",
    "out": [
     "finish",
     "relearn"
    ]
   },
   {
    "T": 5689,
    "D": 7,
    "X

```
