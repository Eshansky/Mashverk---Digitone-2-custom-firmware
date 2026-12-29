#!/bin/bash
set -eu
r=../builds/HW69/checks
testone() {
    local f="$1"
    shift
    if ! python -u "scripts/$f.py" "$@" >"$r/$f${1:-}.log" 2>&1; then
        tail -10 "$r/$f${1:-}.log"
        exit 1
    fi
    echo "$f $* OK"
}
case "$1" in
a) for t in accel69_test gate69_test frame69_test panels69_test env22_test lpg_ui diff54_cf_test diff68_test;do testone "$t";done
   for mode in save restore;do testone diff68_restore "$mode" "$r/diff.bin";done;;
b) for t in op4_hw_gate init69_test stock48 slide52_test panel48 snap55_panel accel65_test accel66_test popup62_test popup62_width pixel57_test init69_audio;do testone "$t";done;;
c) for k in 5 11 12;do testone drum_persist "$k";done
   for t in op4_persist chip_persist wave_persist west_persist cz17_persist kick52_persist ep49_persist lpg_verify lpg_sweep44;do testone "$t";done;;
esac
