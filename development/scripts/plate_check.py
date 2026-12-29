"""Synthetic silent slots and one note. Model costs do not predict the hardware meter."""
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
import emu_cushion as sim
import sys
version=sys.argv[1]
assert version in ('reference','digi-fast')
image=ref if version=='reference' else (lab.OUT/'digi-fast-section7.bin').read_bytes()
from plate_idle import warm,build
candidate=build(image)
def run(section,inject):
    state=m.init_on(snap,source,m.Image(dk,section),warm=True)
    warm(state.state,m.m2.poke)
    rows=[]
    def before(r):
        if inject:
            for i in range(32):
                m.m2.poke(r.state,m.PLATE_IN_BUF+i*4,0xbf000000 if i==31 and len(rows)==1 else 0)
        rows.append([r.steps_n, sum(bool((m.m2.word(r.state,m.PLATE_IN_BUF+i*4) or 0)&0x7fffffff) for i in range(32))])
    def after(r):
        rows[-1][0]=r.steps_n-rows[-1][0]
        rows[-1].append(m.m2.word(r.state,m.dsp.PLATE_DDR+32))
    f=m.FR.init_frame(sound,4).to_bytes()
    rr=m.run_blocks(state,lambda b:f,4 if inject else 3,extra_hooks={m.dsp.PLATE_SW:before,m.dsp.PLATE_RESUME_SW:after})
    assert rr['ok'],rr.get('halt')
    print(inject,rows,rr['instructions'],flush=True)
    return rows,rr
results={}
for inject in (False,True):
    a,x=run(image,inject)
    b,y=run(candidate,inject)
    assert x['buffer_bits']==y['buffer_bits']
    assert [v[1] for v in a]==[v[1] for v in b]
    assert b[0][0]<a[0][0] and (not inject or all(v[2] for v in b[1:]))
    results[str(inject)]=dict(before=a,after=b,block_totals=[x['instructions'],y['instructions']])
(lab.OUT/'plate-idle.json').write_text(json.dumps(results,indent=2))
