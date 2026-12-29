set -eo pipefail
cd "$(dirname "$0")/../../../development"
source ../.venv/bin/activate
source ../benchmarks/op4/mashverk149/env.sh
for name in "$@";do
 echo "$name"
 python -B -u "$CY/$name.py" > "$CY/$name.log" 2>&1 || { tail -14 "$CY/$name.log"|cut -c1-200;exit 1; }
 tail -2 "$CY/$name.log"|cut -c1-175
done
