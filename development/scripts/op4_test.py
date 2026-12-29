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
def play(m,patch=None,n=4,off=999,md=0,frame=None,inspect=None):
    h.mem.w.clear()
    if patch is None:
        h.set_controls(md,live.defaults('TRX-BD'))
        h.mem.put(M.FRAME+148,5)
    else:
        h.set_mnm(6,[])
        h._half(2,60<<8)
        for i,(slot,*_) in enumerate(params):
            h._half(M.frame_offset(slot),packed(i,patch) if frame is None else struct.unpack_from(">H",frame,2*(slot-25))[0])
    r=sharc_run.Runner(m,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
    for a,v in (h.words | h.mem.w).items():poke(r.state,a,v)
    for a,v in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS,live.bits(60.)),(P.BUFFERS,0x270000)]:poke(r.state,a,v)
    if m is not mem:
        # Legacy reference waits for the full MD + MnM bank. Use its own fill count.
        poke(r.state,h.L.md.C['fill'],legacy_words)
    pcm=[];steps=[]
    for i in range(n):
        r.state.pc_sw=dsp.PERC_SW
        from dnfw.perc import guard as G
        poke(r.state,G.BLOCKS,i+1)
        poke(r.state,P.TRIG_WORD,65536 if not i else 0)
        poke(r.state,P.TRIG_WORD+4,int(i==off))
        status,pc,count=fx.run(r,100000,fx.Fixups(),[dsp.PING_SW])
        assert status=='stop',(status,pc,count)
        steps.append(count)
        pcm.extend(struct.unpack('<32f',struct.pack('<32I',*(word(r.state,0x270000+4*k) for k in range(32)))))
    if patch is not None:
        for i,(_,_,lo,hi,top) in enumerate(params):
            got=word(r.state,dsp.MNM_RENDER_DM+i*4)
            assert abs(got-patch[i])<=1,(i,got,patch[i])
    assert all(map(math.isfinite,pcm))
    if inspect:inspect(r.state)
    return pcm,steps
if __name__=='__main__':
 x,s=play(mem,patch)
 print('OP4',max(map(abs,x)),s,x[:5],flush=True);assert any(x)
 ref=sharcldr.LoadedMemory.from_stream(load(Path('../builds/reference.syx').read_bytes()).container.find(7).unpack())
 assert play(mem)[0]==play(ref)[0]
 print('TRX-BD equal',flush=True)
 for alg in range(12):
    v=bytearray(patch)
    v[0]=alg
    for j in range(4):
        v[8+j*8]=j%2
        v[9+j*8]=87 if j%2 else 3
        v[11+j*8]=95
    v[1]=100;v[2]=alg%4;v[3]=alg%5;v[7]=alg%3
    x,s=play(mem,v,2);assert max(map(abs,x))>.0001
    print(alg,round(max(map(abs,x)),4),s,flush=True)
 v=bytearray(patch);v[7]=1;v[11]=127;v[19]=v[27]=v[35]=0
 v[8]=1;v[9]=87;v[12:16]=bytes([0,0,0,127])
 x,s=play(mem,v,10,4)
 assert max(map(abs,x[-32:]))>.1
 print('Trig continues after note-off')
