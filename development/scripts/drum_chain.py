"""Single percussion track A/B through the initialized DSP track chain."""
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
ref=(lab.OUT/'clap/clap-section7.bin').read_bytes()
candidate=build(ref)
results={}
for name in ('TRX-CY','PI-SD','PI-RS'):
    def frame(b):
        return m.base_frame(sound,machines,overrides=m.perc_words(m.PM.NAMES.index(name)),trigger=b==1).to_bytes()
    def run(image):
        init=m.init_on(snap,source,m.Image(dk,image),warm=True)
        rr=m.run_blocks(init,frame,5)
        assert rr['ok'],rr.get('halt')
        peak=max(abs(x) for blk in rr['buffers'] for x in blk[0])
        assert peak>0 and all(math.isfinite(x) for blk in rr['buffers'] for t in blk for x in t)
        print(name,rr['instructions'],peak,flush=True)
        return rr
    a,b=run(ref),run(candidate)
    assert a['buffer_bits']==b['buffer_bits']
    results[name]=[a['instructions'],b['instructions']]
    (lab.OUT/'drum-chain.json').write_text(json.dumps(results,indent=2))
