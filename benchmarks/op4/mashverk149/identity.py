"""Local 7-bit Elektron SysEx framing helpers. No device access."""
from pathlib import Path
import time
HERE=Path(__file__).resolve().parent
HDR=bytes.fromhex('f0 00 20 3c 10 00')
# Local subset of development/scripts/midi_probe.py, so no platform MIDI driver is imported.
def encode87(src: bytes) -> bytes:
    """Elektron's 8-in-7 packing: one MSB byte then seven cleared bytes."""
    out = bytearray()
    for j in range(0, len(src), 7):
        group = src[j:j + 7]
        accum = 0
        for k in range(7):
            accum <<= 1
            if k < len(group) and group[k] & 0x80:
                accum |= 1
        out.append(accum)
        out.extend(b & 0x7F for b in group)
    return bytes(out)


def decode87(src: bytes) -> bytes:
    """Inverse of encode87."""
    out = bytearray()
    i = 0
    while i < len(src):
        accum = src[i]
        chunk = src[i + 1:i + 8]
        for k, b in enumerate(chunk):
            out.append(b | (0x80 if accum & (1 << (6 - k)) else 0))
        i += 8
    return bytes(out)


def packet(raw):return HDR+encode87(raw)+b'\xf7'
