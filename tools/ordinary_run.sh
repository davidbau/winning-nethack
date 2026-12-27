#!/usr/bin/env bash
# Ordinary-play comparison: every step that makes data/ordinary-*.json, in order.  Steps 1-6 run on quadro (they need the raw corpora, the ttyrec
# cache and pyte); step 7 runs here.  Python for the replay steps is plain `python3` (pyte lives in the user site, which `-I` hides); the steps that
# only read json use `python3 -I`.
#   usage on quadro:   mkdir -p ~/scratch-ordinary && cd ~/scratch-ordinary && tar xf tools.tar && bash tools/ordinary_run.sh
#   then pull:         scp quadro:scratch-ordinary/PULL/* WORKDIR/ ; python3 tools/ordinary_collect.py WORKDIR   (repository root)
# Inputs on quadro: ~/nao/events/v2/{ord_pieces.json,rawOrd,rawOrdC} (the ordinary cohort and its native-size extraction), ~/nao/events/v2/{rawNs,fount,ev_dd,gold}
# (the strong players' inputs, used only to check that the code reproduces the committed numbers), ~/nao/xlog500.txt, ~/nao/ttyrec-cache.
set -ex
cd ~/scratch-ordinary
PULL=PULL; mkdir -p $PULL

# 1. ordinary pieces: status test, curses dedupe, one record per message (the rule of v2_prep.py, variant dd); self-test against 12 strong pieces
python3 -I tools/ordinary_prep.py --check 6                         # expect: 12 of 12 identical
python3 -I tools/ordinary_prep.py ord                               # 656 pieces kept (515 tty, 141 curses), 233 accounts

# 2. fountains and sinks: glyph sightings by replay, then units (cell seen, walked onto, used)
python3 tools/ordinary_fountain_check.py 8 fountcheck               # expect: 16 of 16 identical to ~/nao/events/v2/fount
python3 tools/ordinary_fountain_scan.py ord fount 12 > fount.log
python3 -I tools/optional_fs.py fount ord/raw ord/games $PULL/ord-fs-units.json
python3 -I tools/optional_fs.py ~/nao/events/v2/fount ~/nao/events/v2/rawNs ~/nao/events/v2/gold/games $PULL/strong-fs-units.json   # identical to data/v2/optional-fs-units.json

# 3. shops: the unmodified v2 extractor, run with HOME pointing at a fake home whose rawNs and gold/games are the ordinary pieces
mkdir -p home/nao/events/v2/gold; ln -sfn $PWD/ord/raw home/nao/events/v2/rawNs; ln -sfn $PWD/ord/games home/nao/events/v2/gold/games; ln -sfn ~/nao/xlog500.txt home/nao/xlog500.txt
HOME=$PWD/home python3 tools/v2_shopgold2_extract.py
cp home/nao/events/v2/shopgold2/events.json $PULL/ord-events.json
cp ~/nao/events/v2/shopgold2/events.json $PULL/strong-events.json     # strong: byte-identical to a rerun of the extractor on rawNs

# 4. vaults: levels with a vault sound and the outcome, raw heist detector, ordinary and strong
python3 -I tools/ordinary_vault.py scan ord/raw ord/games $PULL/ord-vault-rows.json ordinary
python3 -I tools/ordinary_vault.py scan ~/nao/events/v2/rawNs ~/nao/events/v2/gold/games $PULL/strong-vault-rows.json strong

# 5. altars: extractor and analysis with the group switches (ALTAR2_ORDINARY, ALTAR2_KINDS); no dumplogs exist for ordinary games
mkdir -p nodump
python3 -I tools/altar2_extract.py ~/nao/events/v2/ev_dd/raw ~/nao/xlog500.txt strong-altar2
python3 -I tools/altar2_analyze.py strong-altar2 ~/nao/dumplogs strong-altar2-analysis.json      # altars and attempts identical to data/v2/group1/altar2-analysis.json
ALTAR2_ORDINARY=1 python3 -I tools/altar2_extract.py ord/raw ~/nao/xlog500.txt ord-altar2
ALTAR2_KINDS=ordinary python3 -I tools/altar2_analyze.py ord-altar2 nodump $PULL/ord-altar2-analysis.json

# 6. first holy water: firsts_scan with FIRSTS_ORDINARY, then the v2 analysis with FIRSTS_KINDS
mkdir -p homef/nao/events homes/nao/events
ln -sfn $PWD/ord/raw homef/nao/events/raw; ln -sfn ~/nao/xlog500.txt homef/nao/xlog500.txt
ln -sfn ~/nao/events/v2/ev_dd/raw homes/nao/events/raw; ln -sfn ~/nao/xlog500.txt homes/nao/xlog500.txt
HOME=$PWD/homef FIRSTS_ORDINARY=1 python3 tools/firsts_scan.py
HOME=$PWD/homes python3 tools/firsts_scan.py
cmp homes/nao/events/firsts/firsts.json ~/nao/v2home_dd/nao/events/firsts/firsts.json            # expect: identical
FIRSTS_KINDS=ordinary python3 -I tools/v2_firsts_analyze.py homef/nao/events/firsts/firsts.json $PULL/ord-firsts-summary.json
cp homef/nao/events/firsts/firsts.json $PULL/ord-firsts.json; cp homes/nao/events/firsts/firsts.json $PULL/strong-firsts.json

# 7. (here) python3 tools/ordinary_collect.py WORKDIR; then python3 -IB tools/brief_fig_03.py brief_fig_04.py brief_fig_05.py brief_fig_06.py brief_fig_08.py
