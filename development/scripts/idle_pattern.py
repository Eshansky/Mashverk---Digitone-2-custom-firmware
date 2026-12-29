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
init=m.init_on(snap,source,m.Image(dk,image),warm=True)
def frame(typ,trigger=False,midi=False):
    f=m.FR.init_frame(sound,typ,trigger=trigger)
    for t in range(16):
        k=typ if t==0 else (4 if midi else 0)
        f.header(m.FR.MACHINE,t,k)
        f.sound(t,machines.get(k,{}))
    if typ==5: f.sound(0,m.perc_words(m.PM.NAMES.index('TRX-BD')))
    if typ==6: f.sound(0,m.mnm_words(list(mm.NAMES).index('SID 6581')))
    if typ==7: f.sound(0,m.mnm_words(list(mm.NAMES).index('DPRO-WAVE')))
    return f.to_bytes()
counts,undo=m._count_memory()
try:
    result={}
    cases=[('FM16',0,False),('WAVE+FM15',7,False),('BD+FM15',5,False),('MIDI16',4,True),('WAVE+MIDI15',7,True)]
    suffix=''
    if len(sys.argv)>2:
        sim.MEM_SCALE=float(sys.argv[2])
        suffix=f'-scale-{sim.MEM_SCALE}'
        cases=cases[:2]
    if len(sys.argv)>3 and sys.argv[3]=='sid':
        suffix+='-sid'
        cases=[('SID+MIDI15',6,True)]
    for name,typ,midi in cases:
        rr=sim.run(init,lambda b:frame(typ,b==3 and typ!=4,midi),10 if typ==6 else (4 if typ==4 else 6),counts)
        assert rr['ok'],rr.get('halt')
        result[name]=rr['rows']
        print(name,[(r['load'],r['skips']) for r in rr['rows']],flush=True)
        (lab.OUT/f'idle-pattern-{version}{suffix}.json').write_text(json.dumps(result,indent=2))
finally:
    undo()
