#!/usr/bin/env bash
# usage: v2_chain.sh VARIANT   (on quadro; one process at a time; VARIANT = dd | tty | raw, see v2_prep.py)
# Runs every group-1 analysis on the merged native-size raw directory and leaves the outputs in
# ~/nao/v2home_VARIANT/nao/events/.  Log: ~/nao/events/v2/chain_VARIANT.log
V=$1
set -x
cd ~/nao/tools
export RAWN=~/nao/events/rawN
python3 v2_prep.py $V
export HOME=/share/u/davidbau/nao/v2home_$V
cd /share/u/davidbau/nao/tools
EV=/share/u/davidbau/nao/events/v2/ev_$V
R=$HOME/nao/events; X=/share/u/davidbau/nao/xlog500.txt; D=/share/u/davidbau/nao/dumplogs
L=/share/u/davidbau/nao/events/v2/late2-timeline.json
mkdir -p $R/altar $R/late1 $R/late2 $R/gold $R/extras
# first-time medians, pace, pipelines and camps
python3 rx2_pace.py $EV/raw $EV/pieces.json $R/pace.json
python3 firsts_scan.py
python3 pipelines_scan.py
python3 pipelines_analyze.py
# altars
python3 altar_extract.py $EV/raw $X $R/altar
python3 altar_analyze.py $R/altar $D $R/altar/analysis.json $R/altar/summary.md
python3 altar2_extract.py $EV/raw $X $R/altar2
python3 altar2_analyze.py $R/altar2 $D $R/altar2/analysis.json
# event tables and depth-matched ratios
python3 v2_events_detect.py $EV/raw $EV/tab $X
python3 events_fix.py $EV $EV/pieces.json
python3 events_more.py $EV $EV/pieces.json
python3 events_report.py $EV $EV/pieces.json $R/events-report.json
python3 events_analyze.py $EV/tab $R/events-summary.json
python3 events_story_data.py $EV/tab $R/events-story-data.json
python3 events_matched.py $EV $EV/pieces.json $R/events-matched.json --reps 300
python3 v2_extras_farms.py $EV/raw $X $R/extras/farms.json
python3 extras_farms2.py $EV/raw $X $R/extras/farms2.json
# late game
cp /tmp/quest_sig.json $R/late1/quest_sig.json
python3 late1_detect.py $EV/raw $X $D $R/late1/quest_sig.json $R/late1
cat $R/late1/events/*.jsonl | gzip > $R/late1/events.jsonl.gz
python3 late1_analyze.py $R/late1/games.json $R/late1/events.jsonl.gz $X $D $R/late1/late1
python3 late2_detect.py $L $EV/raw $R/late2 1
python3 late2_milestones.py $L $EV/raw $R/late2/milestones.jsonl
python3 late2_analyze.py $R/late2 $L $R/late2/summary.json
# gold
python3 gold_ledger.py $EV/raw $X $R/gold/games $D
python3 gold_analyze.py $R/gold/games $R/gold/summary.json
python3 gold_audit_extract.py $EV/raw $X $R/gold/games $R/gold/audit/games 1
python3 gold_audit_analyze.py $R/gold/audit/games $R/gold/games $R/gold/audit/gold-audit.json
echo CHAINDONE
