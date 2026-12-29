"""Six percussion tracks A/B through the initialized DSP track chain."""
from pathlib import Path
import tempfile, hashlib, json, math
import synth_lab as lab
import sharc_waverider_m5 as m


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
from drum_fast import build
candidate=build((lab.OUT/'clap/clap-section7.bin').read_bytes())
assert candidate==(lab.OUT/'drum-fast-section7.bin').read_bytes()
names=['PI-RS','PI-SD','TRX-CY']*2
def frame(b):
    def controls(name): return m.perc_words(m.PM.NAMES.index(name))
    f=m.base_frame(sound,machines,overrides=controls(names[0]),trigger=b==1,others={t:5 for t in range(1,len(names))},trigger_others=True)
    for t,name in enumerate(names[1:],1):
        f.sound(t,{**machines.get(1,{}),m.TUN1:m.TUN1_ZERO})
        f.header(m.FR.NOTE,t,0x3c00)
        for slot,w in controls(name).items(): f.param(t,slot,w)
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
(lab.OUT/'drum-mix.json').write_text(json.dumps(dict(tracks=names,blocks=6,peaks=peaks[0],perc_peaks=peaks[1],before=a['instructions'],after=b['instructions'],buffers_equal=True),indent=2))
