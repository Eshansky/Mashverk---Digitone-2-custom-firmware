# Source map

[README](README.md) · [Credits](CREDITS.md)

**Modification notice · 2026-12-29**

Mashverk 1.0.3 HW149 changes the machine set, adds synthesis, insert effects, group routing and sequencer tools, and revises DSP scheduling and display code. These modifications are distributed under [AGPL-3.0-or-later](LICENSE).

## Reading the code

| Topic | Start here |
| --- | --- |
| Machine menu and controls | [op4_cf.py](benchmarks/op4/mashverk149/op4_cf.py) · [mod136.py](benchmarks/op4/mashverk149/mod136.py) |
| Synthesis | [CYCLE](benchmarks/op4/mashverk149/kernel.py) · [SPECTRAL](benchmarks/op4/mashverk149/spec141.py) · [STRING and LOGIC](benchmarks/op4/mashverk149/synth143.py) |
| Sample and wavetable banks | [twin.c](benchmarks/op4/mashverk149/twin.c) |
| Audio routing | [BUS](benchmarks/op4/mashverk149/bus145.py) · [Stereo processing](benchmarks/op4/mashverk149/chain145.py) |
| Sequencing | [TRANSFORM](benchmarks/op4/mashverk149/transform139.inc) · [Insert locks](benchmarks/op4/mashverk149/plock146.py) |
| Display | [Startup mark](benchmarks/op4/mashverk149/mashmark.py) · [PERFORM](design/Perform/pixels.js) |

Numbered modules often retain the number of the build in which they first appeared. The current working sources are in [mashverk149](benchmarks/op4/mashverk149/). Earlier directories contain shared modules and experiments. Some tests expect private laboratory resources.

## Changes relative to De-Pattern

The reference is [DN2 mk2 mod v1.09 LINK](https://github.com/De-Pattern/dn2mk2-firmware/tree/84f81a63e082dafffa37a28ed644cc7927bbd00e). The table compares files at matching paths under `development/` with that source archive. New files and generated working copies outside those paths are additional material. Unchanged upstream files are omitted.

| Modified file | Upstream reference |
| --- | --- |
| [scripts/sharc_waverider_m5.py](development/scripts/sharc_waverider_m5.py) | [Original](https://github.com/De-Pattern/dn2mk2-firmware/blob/84f81a63e082dafffa37a28ed644cc7927bbd00e/scripts/sharc_waverider_m5.py) |
| [scripts/sharc_waverider_render.py](development/scripts/sharc_waverider_render.py) | [Original](https://github.com/De-Pattern/dn2mk2-firmware/blob/84f81a63e082dafffa37a28ed644cc7927bbd00e/scripts/sharc_waverider_render.py) |
| [src/dnfw/md/voice.py](development/src/dnfw/md/voice.py) | [Original](https://github.com/De-Pattern/dn2mk2-firmware/blob/84f81a63e082dafffa37a28ed644cc7927bbd00e/src/dnfw/md/voice.py) |
| [src/dnfw/perc/costs.py](development/src/dnfw/perc/costs.py) | [Original](https://github.com/De-Pattern/dn2mk2-firmware/blob/84f81a63e082dafffa37a28ed644cc7927bbd00e/src/dnfw/perc/costs.py) |
| [src/dnfw/perc/guard.py](development/src/dnfw/perc/guard.py) | [Original](https://github.com/De-Pattern/dn2mk2-firmware/blob/84f81a63e082dafffa37a28ed644cc7927bbd00e/src/dnfw/perc/guard.py) |
| [src/dnfw/perc/live.py](development/src/dnfw/perc/live.py) | [Original](https://github.com/De-Pattern/dn2mk2-firmware/blob/84f81a63e082dafffa37a28ed644cc7927bbd00e/src/dnfw/perc/live.py) |
| [src/dnfw/perc/program.py](development/src/dnfw/perc/program.py) | [Original](https://github.com/De-Pattern/dn2mk2-firmware/blob/84f81a63e082dafffa37a28ed644cc7927bbd00e/src/dnfw/perc/program.py) |
| [src/dnfw/sampler/program.py](development/src/dnfw/sampler/program.py) | [Original](https://github.com/De-Pattern/dn2mk2-firmware/blob/84f81a63e082dafffa37a28ed644cc7927bbd00e/src/dnfw/sampler/program.py) |
| [src/dnfw/waverider/coldfire.py](development/src/dnfw/waverider/coldfire.py) | [Original](https://github.com/De-Pattern/dn2mk2-firmware/blob/84f81a63e082dafffa37a28ed644cc7927bbd00e/src/dnfw/waverider/coldfire.py) |

## Reproducibility

This is a source snapshot for review. The private build used the base source, vendor OS inputs and intermediate images from development. Those inputs and the complete laboratory are outside this repository. The build scripts retain their original path expectations. A checkout will fail its input checks without the private dependencies.

[BUILD-INPUTS.sha256](BUILD-INPUTS.sha256) identifies the omitted inputs by digest. [HW149.sha256](HW149.sha256) records the reference outputs. Neither file contains the images. To verify the files in this snapshot without connecting an instrument, run `python3 verify.py` from the repository root.
