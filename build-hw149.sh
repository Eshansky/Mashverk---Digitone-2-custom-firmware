#!/bin/bash
set -eo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
cd "$root"
tools="${MASHVERK_TOOLS:-$root/local-tools}"
if [[ -d "$tools" ]]; then tools="$(cd "$tools" && pwd)"; fi
if [[ -z "${MASHVERK_TOOLS:-}" && ! -d "$tools/gnu/bin" ]]; then
  for p in "$root/../../.." "$root/../.." "$root/.."; do
    if [[ -d "$p/local-tools/gnu/bin" ]]; then tools="$(cd "$p/local-tools" && pwd)"; break; fi
  done
fi
if [[ -d "$tools/../.venv/bin" ]]; then export PATH="$tools/../.venv/bin:$PATH"; fi
if [[ -d "$root/.venv/bin" ]]; then export PATH="$root/.venv/bin:$PATH"; fi
if [[ -d /Applications/ChatGPT.app/Contents/Resources ]] && ! command -v node >/dev/null; then export PATH="$PATH:/Applications/ChatGPT.app/Contents/Resources"; fi
export PATH="$tools/m68k-elf-gcc/16.2.0/bin:$tools/gnu/bin:$root/local-tools/selache-2b26d3b/target/release:$tools/selache-2b26d3b/target/release:$PATH"
if [[ -d "$tools/gmp" ]]; then
  export DYLD_LIBRARY_PATH="$(echo "$tools"/gmp/*/lib):$(echo "$tools"/isl/*/lib):$(echo "$tools"/mpfr/*/lib):$(echo "$tools"/libmpc/*/lib):$(echo "$tools"/zstd/*/lib)${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}"
fi
for cmd in python3 node selas m68k-elf-{gcc,ld,as,objcopy,size,nm,objdump}; do
  command -v "$cmd" >/dev/null || { echo "Missing $cmd" >&2; exit 1; }
done
python3 -B verify.py --inputs
work="$(mktemp -d "$root/work.XXXXXX")"
echo "Work directory $work"
for d in development benchmarks emulator design; do cp -R "$root/$d" "$work/"; done
cp -R "$root/build-inputs/." "$work/"
cd "$work"
mkdir -p firmware/cache
export MD_OS_BIN="$work/firmware/cache/md_os163.bin" MNM_OS="$work/firmware/cache/mnm_os132b.syx"
cp firmware/Digitone_II_OS1.11.syx firmware/cache/dn2.syx
ln -s ../firmware development/00_Resources
export CY="$work/benchmarks/op4/mashverk149" H="$work/benchmarks/op4" B="$work/benchmarks/op4/machines123"
export J="$H/ui121" Q="$H/guard118" N="$H/weights117" W="$H/opt116b" V="$H/v115" Z="$H/opt114" Y="$H/icons113a" R="$H/resources113a"
export D="$H/diagnostic126" C="$H/cycle-lab" TEST=final BOOT116=1
export DT2_MAIN_IMG="$CY/cf.bin" DT2_SECTIONS="$CY/sections107"
export PYTHONPATH="$CY:$B:$H/opt122c:$J:$Q:$N:$W:$V:$Z:$Y:$work/development/scripts:$work/development/src:$work/development/tools/patcher:$work/emulator/digikit-6f812e9:$work/emulator/digikit-6f812e9/tools:$H/insert105:$H/twin107:$H/twin-lab:$R"
export PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
cd development
echo '1/4  ColdFire'
python3 -B "$CY/cf.py" > "$work/cf.log" || { tail -10 "$work/cf.log"; exit 1; }
echo '2/4  SHARC'
python3 -B "$CY/bus145.py" > "$work/dsp.log" || { tail -10 "$work/dsp.log"; exit 1; }
tail -1 "$work/dsp.log"
echo '3/4  TWIN + CYCLE'
bash "$CY/compile.sh"
echo '4/4  HW149'
python3 -B "$CY/pack129.py" > "$work/package.log" || { tail -10 "$work/package.log"; exit 1; }
tail -2 "$work/package.log"
python3 -B "$root/verify.py" "$work"
