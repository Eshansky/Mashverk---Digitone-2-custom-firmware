set -eo pipefail
cd "$(dirname "$0")/../../../development"
source ../.venv/bin/activate
source ../benchmarks/op4/mashverk149/env.sh
python -B -u "$CY/cf.py" >"$CY/cf.log" 2>&1 || { tail -12 "$CY/cf.log"|cut -c1-260;exit 1; }
