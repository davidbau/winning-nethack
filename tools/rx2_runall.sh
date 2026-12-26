#!/usr/bin/env bash
# usage: rx2_runall.sh old|new   (on quadro) runs the raw-table scans of the at-risk analyses in the fake home for that variant
V=$1; R=/share/u/davidbau/rx2; H=$R/$V; T=$R/tools; X=/share/u/davidbau/nao/xlog500.txt; D=/share/u/davidbau/nao/dumplogs
cd $T
run() { name=$1; shift; echo "== $name"; HOME=$H "$@" > $R/${V}_$name.log 2>&1; tail -2 $R/${V}_$name.log; }
run shop python3 shopgold2_extract.py
run firsts python3 firsts_scan.py
run pipes python3 pipelines_scan.py
run pet python3 petshop_detect.py $H/petshop_out.json
mkdir -p $H/altar2
run altar2 python3 altar2_extract.py $H/nao/events/raw $X $H/altar2
