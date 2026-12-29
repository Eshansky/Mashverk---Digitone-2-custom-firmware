"""Differential SHARC test of the idle gate, first input and subsequent decay."""
from plate_idle import OUT,build,warm,dsp,json
from synth_lab import sharc_run,sharcldr
import sharc_dn2_fixups as fx
from sharc_waverider_voice import poke,word
fx.bind('../emulator/digikit-6f812e9/tools')
ref=(OUT/'digi-fast-section7.bin').read_bytes()
fast=build(ref)
def make(image):
    r=sharc_run.Runner(sharcldr.LoadedMemory.from_stream(image),dsp.PLATE_SW,regs={'M6':1,'M14':1,'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
    warm(r.state,poke)
    for a,v in [(0x25cea4,0),(0x25cea8,0x40006000),(0x25ceac,0x3000),(dsp.PLATE_DDR+8,0xffffe0)]:
        poke(r.state,a,v)
    return r
def step(r,b):
    for k in range(32):
        v=0x3f000000 if (k==31 and b==3) else 0
        poke(r.state,0x80058778+4*k,v)
    r.state.pc_sw=dsp.PLATE_SW
    status,pc,n=fx.run(r,60000,fx.Fixups(),[dsp.PLATE_RESUME_SW])
    assert status=='stop',(b,pc,n)
    def read(base,size): return [word(r.state,base+k*4) for k in range(size)]
    return n,read(0x800587f8,64),read(dsp.PLATE_DDR,8)
pair=[make(x) for x in (ref,fast)]
rows=[]
for b in range(50):
    a,z=[step(r,b) for r in pair]
    assert a[1:]==z[1:],(b,a[2],z[2],a[1][:4],z[1][:4])
    rows.append([b,a[0],z[0],sum(bool(x & 0x7fffffff) for x in z[1])])
    if b<5 or b%10==0: print(rows[-1],flush=True)
assert rows[0][2]<rows[0][1] and any(x[3] for x in rows[4:])
(OUT/'plate-impulse.json').write_text(json.dumps(rows,indent=2))
(OUT/'plate-idle-section7.bin').write_bytes(fast)
