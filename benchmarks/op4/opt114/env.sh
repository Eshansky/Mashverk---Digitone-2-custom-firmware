# Source from bash, cwd independent.
export Z="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$Z/../../.."
source ./op4-env.sh
export Y="$Z/../icons113a" R="$Z/../resources113a" PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$Z:$Y:$PYTHONPATH:$Z/../insert105:$Z/../twin107:$Z/../twin-lab:$PWD/../music/Snowglass/.audiolibs:$R"
export LIBUNICORN_PATH="$PWD/../local-tools/uc22-ok"
export DT2_SECTIONS="$Y/sections107" DT2_MAIN_IMG="$Y/cf/cf.bin"
