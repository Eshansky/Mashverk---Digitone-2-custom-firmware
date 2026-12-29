set -eo pipefail
cd "$(dirname "$0")/../../../development"
source ../.venv/bin/activate
source ../benchmarks/op4/mashverk149/env.sh
python -B -u "$CY/cf.py" >"$CY/cf.log" 2>&1 || { tail -16 "$CY/cf.log" |cut -c1-260;exit 1; }
python -B -u "$CY/bus145.py" >"$CY/image144.log" 2>&1 || { tail -16 "$CY/image144.log";exit 1; }
bash "$CY/build.sh"
