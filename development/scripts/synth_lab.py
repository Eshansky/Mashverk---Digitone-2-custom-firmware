"""Offline v1.09 DSP experiment. Produces no installer. Run with bash bench.sh."""
import hashlib
import json
from pathlib import Path
import struct
import sharcldr
import sharc_run
from dnfw.firmware.load import load
from dnfw.image import bootstream
from dnfw.waverider import dsp

OUT = Path('../benchmarks')
REFERENCE = '3ffb81bc7f39c84bf4c70573172a2eb897e11903f63cd0a49f8491efefae3e63'
SMP = '4c5cabd1c71141f9c69dadd5bd544d9bdf5d1e55b97b9829aca287c466687d38'
# v1.09 smp.asm lines 441, 1613, 2129 and 5161, in 16-bit program words.
REC, PROBE, SLOTS, END_MARK = 0xbd82e8, 0xbd8c1a, 0xbd9004, 0xbda485

# perc.asm lines 3992..4105. RESERVE has just been zeroed. Keep LIMIT and all voice guards.
SCAN, LIMIT = 0xbe1998, 0xbe1a52

def variant(stream, voices=True, recorder=True, scan=True):
    out = bytearray(stream)
    code = bootstream.read_span(stream, dsp.SMP_L2_LOAD, len(dsp.objects()['smp']))
    if hashlib.sha256(code).hexdigest() != SMP:
        raise ValueError('Unknown sampler object')
    perc = bootstream.read_span(stream, dsp.PERC_L2_LOAD, len(dsp.objects()['perc']))
    if hashlib.sha256(perc).hexdigest() != '39d5170e1150b21a532456d97455522ad72d75f48364b434c84cfbbf60315115':
        raise ValueError('Unknown PERC object')
    for start, target, enabled in [(SCAN, LIMIT, scan), (REC, PROBE, recorder), (SLOTS, END_MARK, voices)]:
        if enabled:
            continue
        # Absolute 48-bit JUMP. Keep all other addresses, table RX/TX and guard timing.
        jump = struct.pack('<HHH', 0x063e, target >> 16, target & 65535)
        bootstream.write_span(out, dsp.l2_sw_to_load(start), jump)
    return bytes(out)

def measure(stream, voices, recorder, scan):
    memory = sharcldr.LoadedMemory.from_stream(stream)
    r = sharc_run.Runner(memory, dsp.PERC_SW, regs={'I6':0x2d5000,'I7':0x2d5000},
                         explicit_memory_model=True, approx_recips=True)
    trace = []
    for _ in range(30000):
        pc = r.state.pc_sw
        if pc == dsp.PING_SW:
            break
        trace.append(pc)
        r.step()
    else:
        raise RuntimeError('No return to PING')
    for entry, end, enabled in [(SCAN, LIMIT, scan), (REC, PROBE, recorder), (SLOTS, END_MARK, voices)]:
        assert entry in trace and end in trace
        assert any(entry < x < end for x in trace) == enabled
    assert trace[-3:] == [END_MARK, END_MARK+2, END_MARK+5]
    return trace

def main():
    data = Path('../builds/reference.syx').read_bytes()
    if hashlib.sha256(data).hexdigest() != REFERENCE:
        raise ValueError('Need exact LINK v1.09')
    stream = load(data).container.find(7).unpack()
    rows = {}
    for name, voices, recorder, scan in [('reference',True,True,True), ('no_slots',False,True,True), ('no_rec',False,False,True), ('synth',False,False,False)]:
        image = variant(stream, voices, recorder, scan)
        trace = measure(image, voices, recorder, scan)
        if name == 'reference':
            baseline = trace
        # Every PC outside the two excluded bodies must remain in the same order.
        expected = [x for x in baseline if (scan or not SCAN<x<LIMIT) and (voices or not SLOTS<x<END_MARK) and (recorder or not REC<x<PROBE)]
        assert trace == expected
        rows[name] = dict(instructions=len(trace), saved=len(baseline)-len(trace))
        if name == 'synth':
            (OUT/'synth-section7.bin').write_bytes(image)
    result = dict(scope='SHARC wr_perc to wr_ping, isolated idle entry, one block, no engine init',
                  reference_sha256=REFERENCE, results=rows)
    print(json.dumps(result, indent=2))
    (OUT/'idle.json').write_text(json.dumps(result, indent=2)+'\n')

if __name__ == '__main__':
    main()
