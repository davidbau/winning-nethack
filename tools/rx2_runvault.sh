#!/usr/bin/env bash
# usage: rx2_runvault.sh old|new  (quadro): gold ledger -> gold audit extract -> vault rows, in the variant's fake home
V=$1; R=/share/u/davidbau/rx2; H=$R/$V; T=$R/tools; X=/share/u/davidbau/nao/xlog500.txt; D=/share/u/davidbau/nao/dumplogs
RAW=$H/nao/events/raw; cd $T
mkdir -p $H/gl $H/ga
HOME=$H python3 gold_ledger.py $RAW $X $H/gl $D > $R/${V}_gl.log 2>&1; tail -1 $R/${V}_gl.log
HOME=$H python3 gold_audit_extract.py $RAW $X $H/gl $H/ga 3 > $R/${V}_ga.log 2>&1; tail -1 $R/${V}_ga.log
HOME=$H python3 optional_vault.py $RAW $H/ga $H/gl $D $H/vault_rows.json > $R/${V}_vault.log 2>&1; tail -2 $R/${V}_vault.log
