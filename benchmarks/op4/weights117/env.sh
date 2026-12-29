export N="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$N/../opt116b/env.sh"
export BOOT116=1 PYTHONPATH="$N:$PYTHONPATH"
