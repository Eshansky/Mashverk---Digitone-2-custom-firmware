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
from collections import Counter
import collections
def profile(state,f,name):
    counts,undo=m._count_memory()
    counts['hist']={}
    hist=collections.defaultdict(Counter)
    seq=[]
    class Hooks(dict):
        prev=None
        def __contains__(self,pc):
            if self.prev is not None:
                h=hist[self.prev]
                h['n']+=1
                for k in ('DDR','L2','L1'): h[k]+=counts[k]-self.last[k]
            self.prev=pc
            self.last=counts.copy()
            seq.append(pc)
            return super().__contains__(pc)
    try:
        fix=m.fixups({})
        fix.hooks=Hooks(fix.hooks)
        r=m.m4.unpack_call(state,f)
        counts['on']=True
        res=m.fx.run(r,8000000,fix)
        counts['on']=False
        assert res[0]=='halt' and res[1].pc_sw==m.m4.UNPACK_RETURN
    finally:
        undo()
    phases={}
    for tag,a in [('dispatch',m.m3.DISPATCH),('custom',m.dsp.PERC_SW),('ping',m.dsp.PING_SW),('resume',m.LOOP_RESUME),('amp',m.m3.AMP_STAGE)]:
        phases[tag]=[k for k,x in enumerate(seq) if x==a]
    base=lab.OUT/f'steady-profile-{version}-{name}'
    base.with_suffix('.json').write_text(json.dumps(dict(hist=hist,phases=phases,counts=counts,n=res[2])))
    import struct
    base.with_suffix('.trace').write_bytes(struct.pack(f'<{len(seq)}I',*seq))
    print(name,res[2],phases,Counter(counts['hist']).most_common(8),flush=True)
    for k in ['n','DDR']:
        c=Counter()
        for a,w in hist.items(): c[a&~255]+=w[k]
        print(k,[(hex(a),v) for a,v in c.most_common(14)],flush=True)
    return r
from plate_idle import warm
warm(init.state,m.m2.poke)
for kind in sys.argv[2:] or ['midi']:
    f=frame({'midi':4,'wave':7,'fm':0}[kind],False,kind!='fm')
    state=m.run_blocks(init,lambda b:f,1)['state']
    profile(state,f,kind)
