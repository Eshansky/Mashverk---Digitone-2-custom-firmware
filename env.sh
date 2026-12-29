cd "$(dirname "${BASH_SOURCE[0]}")"
source .venv/bin/activate
export MD_OS_BIN="$PWD/firmware/cache/md_os163.bin" MNM_OS="$PWD/firmware/cache/mnm_os132b.syx" DT2_SECTION7="$PWD/firmware/cache/dt2_section7.bin"
export PYTHONPATH="$PWD/development/src:$PWD/development/tools/patcher:$PWD/emulator/digikit-6f812e9:$PWD/emulator/digikit-6f812e9/tools"
cd development
