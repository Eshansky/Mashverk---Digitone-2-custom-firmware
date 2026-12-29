# Mashverk

**Digitone II · 1.0.3 · HW149** &nbsp; [По-русски](README.ru.md) · [Source map](SOURCE.md) · [Credits](CREDITS.md) · [License](LICENSE)

Mashverk is an independent modification of [**DN2 mk2 mod**](https://github.com/De-Pattern/dn2mk2-firmware) by [**De-Pattern**](https://github.com/De-Pattern). It started with [v1.09 LINK · 84f81a6](https://github.com/De-Pattern/dn2mk2-firmware/tree/84f81a63e082dafffa37a28ed644cc7927bbd00e).

**Thank you, De-Pattern, for sharing your work.** Being able to study how you put a new sound engine on the DSP, gave it a page on the display and connected it to the sequencer made Mashverk possible.

## What you can explore

| Area | Examples in this revision |
| --- | --- |
| Synthesis | OP-4, CHIP, CZ PHASE, WEST, EP-73, VECTOR, SPECTRAL, STRING and LOGIC |
| Drums | KICK, PERC, SNARE and METAL |
| Samples and wavetables | TWIN layers two samples. CYCLE combines two wavetables and a sub oscillator. |
| Routing | BUS processes a stereo group with its own filter, envelopes and effects. |
| Inserts | Pulse Gate, Freq Shift, Tape, Reverse, Disperser, Compressor, Wavefold and Dub Echo |
| Performance | PERFORM, track selection, sequencer transforms and transpose controls |

## Scope

This repository contains the Mashverk source changes. The [source map](SOURCE.md) lists the modified upstream files and links to the synthesis, routing and display code. Unchanged upstream source, Elektron OS images, intermediate firmware images and personal banks are excluded. **A clean checkout alone cannot reproduce HW149.** No installable firmware is distributed here.

## Attribution and license

Mashverk modifications dated **2026-12-29**. The Mashverk modifications are released under the [GNU Affero General Public License, version 3 or later](LICENSE). The [original third-party notices](THIRD-PARTY.md) and [additional credits](CREDITS.md) identify earlier contributions and their terms.

Mashverk is maintained independently of De-Pattern and Elektron. This software comes without warranty. Please keep Mashverk-specific issues here.
