set -eu
x=../builds/HW50/checks
side=$1
k=$2
export TAG=$side-stock$k STOCK=1
n=8; mode=repeat;blocks=5;ty=$k
if [ "$k" = swap ];then mode=swap;ty=13;blocks=6;fi
if [ "$side" = ref ];then export TEST_BIN=../backups/pre-hw50/op4.bin;else export TEST_BIN=../benchmarks/op4/op4.bin;fi
python scripts/hw50_profile.py 0 64 49 $n $mode $blocks $ty >$x/$TAG.log 2>&1 || tail -6 $x/$TAG.log
