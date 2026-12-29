set -eo pipefail
cd "$(dirname "$0")/../../../development"
source ../.venv/bin/activate
source ../benchmarks/op4/mashverk149/env.sh
bash "$CY/compile.sh"
python -B "$CY/pack129.py" > "$CY/package.log" || { tail -12 "$CY/package.log"; exit 1; }
tail -2 "$CY/package.log"
