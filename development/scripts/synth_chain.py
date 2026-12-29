"""VO-6 A/B through the initialized DSP track chain."""
from pathlib import Path
import tempfile, hashlib, json, math
import synth_lab as lab
import sharc_waverider_m5 as m
from dnfw.mnm import machines as mm

dk = m.m1.Digikit(Path('../emulator/digikit-6f812e9'))
m.fx.bind(str(Path('../emulator/digikit-6f812e9/tools')))
m.m4.IMAGE = Path('../firmware/Digitone_II_OS1.11.syx').resolve()
stock = m.m1.dn2_section7(m.m4.IMAGE)
sound, machines = m.m4.init_sound(m.m4.IMAGE)
with tempfile.TemporaryDirectory(dir=m.OUT) as tmp:
    snap, source = m.snapshot_path(dk, stock, Path(tmp))
data = Path('../builds/reference.syx').read_bytes()
assert hashlib.sha256(data).hexdigest()==lab.REFERENCE
ref = lab.load(data).container.find(7).unpack()
import sys
machine='DPRO-DENS' if '--instrument' in sys.argv else 'VO-6'
k = list(mm.NAMES).index(machine)
def frame(b):
    f = m.base_frame(sound, machines, t0=mm.TYPES[k], trigger=b==1)
    for slot,w in m.mnm_words(k).items():
        f.param(0,slot,w)
    return f.to_bytes()

def run(image):
    init = m.init_on(snap, source, m.Image(dk,image),warm=True)
    rr=m.run_blocks(init,frame,8)
    assert rr['ok'],rr.get('halt')
    peak=max(abs(x) for blk in rr['buffers'] for x in blk[0])
    assert peak>0 and all(math.isfinite(x) for blk in rr['buffers'] for t in blk for x in t)
    print(rr['instructions'],peak,flush=True)
    return rr
if '--instrument' in sys.argv:
    from instrument_lab import build
    ref = lab.variant(ref,False,False,False)
    candidate, _ = build(ref)
    assert candidate==(lab.OUT/'instrument-section7.bin').read_bytes()
    output='instrument-chain.json'
elif '--vo6' in sys.argv:
    from vo6_lab import optimize
    ref = lab.variant(ref,False,False,False)
    candidate, _ = optimize(ref)
    output = 'vo6-chain.json'
else:
    candidate = lab.variant(ref,False,False,False)
    output = 'chain.json'
a=run(ref)
b=run(candidate)
assert a['buffer_bits']==b['buffer_bits']
assert [x[0]['state'] for x in a['perc']]==[x[0]['state'] for x in b['perc']]
report=dict(machine=machine,blocks=8,tracks=16,track_buffers_bit_exact=True,voice_state_equal=True,
            reference=a['instructions'],synth=b['instructions'],saved_per_block=(a['instructions']-b['instructions'])/8)
print(report)
(lab.OUT/output).write_text(json.dumps(report,indent=2)+'\n')
