export W="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$W/../opt114/env.sh"
export V="$W/../v115" TEST=final
export PYTHONPATH="$W:$V:$PYTHONPATH"
