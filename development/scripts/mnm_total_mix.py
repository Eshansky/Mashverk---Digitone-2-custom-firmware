"""Monomachine A/B through the initialized DSP track chain."""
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
data=Path('../builds/reference.syx').read_bytes()
assert hashlib.sha256(data).hexdigest()==lab.REFERENCE
ref=lab.load(data).container.find(7).unpack()
candidate=(lab.OUT/'digi-fast-section7.bin').read_bytes()
assert hashlib.sha256(candidate).hexdigest()=='384e8eeff5d952ad21a34497e6624e348cf12e3eaa93e77e95d4f7976d5878de'
names=['DPRO-DDRW','DPRO-DENS','FM+PAR','FM+DYN','FM+STAT','DPRO-WAVE','SID 6581']
types=[mm.TYPES[list(mm.NAMES).index(name)] for name in names]
def frame(b):
    f=m.base_frame(sound,machines,t0=types[0],trigger=b==1,others=dict(enumerate(types[1:],1)),trigger_others=True)
    for t,name in enumerate(names):
        f.header(m.FR.NOTE,t,[36,48,55,60,67,72,84][t]<<8)
        for slot,w in m.mnm_words(list(mm.NAMES).index(name)).items(): f.param(t,slot,w)
    return f.to_bytes()
def run(image):
    init=m.init_on(snap,source,m.Image(dk,image),warm=True)
    r=m.run_blocks(init,frame,6)
    assert r['ok'],r.get('halt')
    peaks=[max(abs(v) for blk in r['buffers'] for v in blk[t]) for t in range(len(names))]
    raw=[max(map(abs,m.perc_series(r,t)),default=0) for t in range(len(names))]
    print(r['instructions'],peaks,raw,flush=True)
    assert min(raw)>0 and all(math.isfinite(x) for blk in r['buffers'] for t in blk for x in t)
    return r,(peaks,raw)
a,peaks=run(ref)
b,_=run(candidate)
assert all(m.perc_series(a,t)==m.perc_series(b,t) for t in range(len(names)))
assert a['buffer_bits']==b['buffer_bits']
(lab.OUT/'mnm-total-mix.json').write_text(json.dumps(dict(tracks=names,blocks=6,peaks=peaks[0],perc_peaks=peaks[1],before=a['instructions'],after=b['instructions'],buffers_equal=True),indent=2))
