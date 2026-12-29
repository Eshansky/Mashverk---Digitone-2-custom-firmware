set -eu
x=../builds/HW51/checks
side=$1
k=$2
export TAG=$side-$k
n=5;mode=$k;blocks=8;ty=7
case $k in
 mixed) n=8;ty=0;blocks=6;;
 direct) n=10;blocks=5;;
 busy) n=6;blocks=6;;
 shared) n=8;;
esac
if [ "$side" = ref ];then export TEST_BIN=../backups/pre-hw51/op4.bin;else export TEST_BIN=../benchmarks/op4/op4.bin;fi
python scripts/hw51_profile.py 6 64 50 $n $mode $blocks $ty >$x/$TAG.log 2>&1 || tail -6 $x/$TAG.log
