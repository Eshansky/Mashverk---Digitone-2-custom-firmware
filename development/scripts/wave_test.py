"""One triggered voice per fresh isolated DSP run."""
import synth_lab as lab
from synth_lab import dsp, sharcldr, sharc_run, Path, load, json, hashlib, struct
from dnfw.perc import live, program as P, machines as M
from dnfw.md import core
from dnfw.mnm import machines as MN, dpro
import sharc_dn2_fixups as fx
from sharc_waverider_voice import poke, word
fx.bind('../emulator/digikit-6f812e9/tools')

from op4_layout import raw, params, packed
from op4_dsp import patch,out
import math
import op4_image
legacy_words=core.Z_N
op4_image.md_only()
h=live.Harness()
mem=sharcldr.LoadedMemory.from_stream((out/'op4.bin').read_bytes())
def play(m,patch=None,n=4,off=999,md=0,frame=None,inspect=None,trace=None,trigs=(0,),changes=None,capture=None):
    h.mem.w.clear()
    if patch is None:
        h.set_controls(md,live.defaults('TRX-BD'))
        h.mem.put(M.FRAME+148,5)
    else:
        import wave_layout as w
        h.set_mnm(7,[])
        h._half(2,60<<8)
        for i,slot in enumerate(w.slots):h._half(M.frame_offset(slot),w.raw(i,patch[i]))
    r=sharc_run.Runner(m,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
    for a,v in (h.words | h.mem.w).items():poke(r.state,a,v)
    for a,v in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS,live.bits(60.)),(P.BUFFERS,0x270000)]:poke(r.state,a,v)
    if m is not mem:
        # Legacy reference waits for the full MD + MnM bank. Use its own fill count.
        poke(r.state,h.L.md.C['fill'],legacy_words)
    pcm=[];steps=[]
    for i in range(n):
        if changes:
            for j,slot in enumerate(w.slots):h._half(M.frame_offset(slot),w.raw(j,changes[i][j]))
            for a,v in h.mem.w.items():poke(r.state,a,v)
        r.state.pc_sw=dsp.PERC_SW
        from dnfw.perc import guard as G
        poke(r.state,G.BLOCKS,i+1)
        poke(r.state,P.TRIG_WORD,65536 if i in trigs else 0)
        poke(r.state,P.TRIG_WORD+4,(off.get(i,0) if isinstance(off,dict) else int(i==off)))
        status,pc,count=fx.run(r,100000,fx.Fixups(),[dsp.PING_SW])
        assert status=='stop',(status,pc,count)
        if trace is not None:
            def level(k):return struct.unpack('<f',struct.pack('<I',word(r.state,dsp.MNM_RENDER_DM+512+4*k)))[0]
            trace.append((level(4),level(6),level(12)))
        if capture:capture(r.state)
        steps.append(count)
        pcm.extend(struct.unpack('<32f',struct.pack('<32I',*(word(r.state,0x270000+4*k) for k in range(32)))))
    assert all(map(math.isfinite,pcm))
    if inspect:inspect(r.state)
    return pcm,steps

import wave_layout as w
def check(v,n=2):
 x,steps=play(mem,v,n)
 print(max(map(abs,x)),steps,x[:3],flush=True)
 assert any(x) and max(map(abs,x))<1
 return x
if __name__=='__main__':
 v=w.defaults.copy()
 check(v)
 v[20]=63;v[17]=60;v[24]=2;v[28]=0;v[29]=0;v[10]=22;v[11]=9
 x=check(v)
 for j in range(31):
    b=v.copy();b[j]={16:2,23:1,24:1,28:45}.get(j,111 if v[j]!=111 else 10)
    y=check(b)
    assert x!=y,w.labels[j]

    print(w.labels[j],max(abs(a-b) for a,b in zip(x,y)),flush=True)
