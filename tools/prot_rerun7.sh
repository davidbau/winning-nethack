#!/bin/bash
# Rerun the 7 funded no-trip heroes on the debug build of main a045c70dca, one game at a time,
# starting each role only when agent:cleaver is under its 8-game cap.
source /scratch/cleaver/env.sh
cd /scratch/cleaver/tactics/wt2
D=/scratch/cleaver/tactics/prot/rerun
wait_slot() { for i in $(seq 1 240); do n=$(ps -u $USER -o args= | grep -c '[i]nstall/nethack'); [ "$n" -lt 7 ] && return 0; sleep 30; done; return 1; }
run() { wait_slot || { echo "no slot for $1"; return; }
  node scripts/ybc-play.mjs --ybc-install /scratch/cleaver/tactics/build_pd2/install --seeds $2 --role $1 --turns 20000 --steps 0 --wall-timeout 1500 --workers 2 \
    --env YBC_BELIEF_DEBUG_MESSAGES=1 --env YBC_STRATEGY_TRACE=1 --env YBC_PRIEST_DEBUG=1 --games-out $D/$3.jsonl --trace-dir $D/$3 > $D/$3.log 2>&1; echo "$3 exit $?"; }
#run Valkyrie 1500010251 v251
run Valkyrie 1500010251,1500010197,1500010225,1500010264 val2
run Monk 1500010484,1500010531,1500010575 mon2
