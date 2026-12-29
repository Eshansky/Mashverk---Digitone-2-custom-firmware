export J="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$J/../guard118/env.sh"
export PYTHONPATH="$J:$PYTHONPATH"
export DT2_SECTIONS="$J/sections107" DT2_MAIN_IMG="$J/cf/cf.bin"
