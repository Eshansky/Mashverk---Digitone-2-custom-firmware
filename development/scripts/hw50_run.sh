set -eu
x=../builds/HW50/checks
side=$1
k=$2
export TAG=$side-$k
n=8; mode=repeat;blocks=4;ty=$k;ft=6
case $k in
 13) n=12;blocks=6;;
 mixed) mode=mixed;ty=0;blocks=6;;
 swap) mode=swap;ty=13;blocks=6;ft=0;;
esac
if [ "$side" = ref ];then export TEST_BIN=../backups/pre-hw50/op4.bin;else export TEST_BIN=../benchmarks/op4/op4.bin;fi
python scripts/hw50_profile.py $ft 64 49 $n $mode $blocks $ty >$x/$TAG.log 2>&1 || tail -6 $x/$TAG.log
