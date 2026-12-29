set -eo pipefail
cd "$(dirname "$0")/../../../development"
source ../.venv/bin/activate
source ../benchmarks/op4/ui121/env.sh
export B="$J/../machines123"
export U="$J/../mashverk149"
export PYTHONPATH="$U:$J/../opt124d:$B:$J/../opt122c:$PYTHONPATH"
mkdir -p "$U/sections107"
cp "$U/final7.bin" "$U/sections107/section_7_BLOB.bin"
export DT2_SECTIONS="$U/sections107" DT2_MAIN_IMG="$U/cf.bin"
python -u "$U/bootcf119.py" 149 128 450000000 > "$U/cold-128.log" 2>&1 &
seed=$!
python -u "$U/bootcf119.py" 149 zero 450000000 > "$U/cold-zero.log" 2>&1 &
zero=$!
python -u "$U/bootdsp119.py" > "$U/dsp.log" 2>&1
cp "$U/pack.snap.gz" "$U/final.snap.gz"
wait "$zero"
python -u "$U/auto119.py" >"$U/automatic.log" 2>&1
wait "$seed"
tail -n 2 "$U"/{cold-zero,cold-128,dsp,automatic}.log
