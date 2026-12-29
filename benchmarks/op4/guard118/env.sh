export Q="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$Q/../weights117/env.sh"
export PYTHONPATH="$Q:$PYTHONPATH"
