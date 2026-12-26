# Pets and food (rerun on rawN, tty and curses pieces)

Source: tools/v2_*_scan.py read a message stream built from the rawN records (v2_stream.py), not the ttyrec bytes. Cohorts: ascended, near (defeated_medusa, entered_gehennom or maxlvl >= 20), ordinary (5,000+ turns, accounts with 3+ such games). Legacy 80x24 pieces (121) are excluded. Old values and changes: analysis-compare.md. Menu-title signatures (pickup menu, overview, spell menu, and so on) are counted on tty pieces only, because the curses reader skips menu overlays.

```
games {'ascended': 277, 'near': 431, 'other': 688} accounts {'ascended': 112, 'near': 202, 'other': 242} fromstart {'ascended': 148, 'near': 212, 'other': 597}

```
