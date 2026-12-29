from op4_test import *
from dnfw.perc import guard
v=bytearray(patch)
v[:8]=bytes([7,0,1,0,64,100,64,0])
for i in range(4):v[8+8*i:16+8*i]=bytes([0,3,64,100 if i<2 else 0,0,0,85,127])
v[40:48]=bytes(8)
r=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
for a,k in h.words.items():poke(r.state,a,k)
for a,k in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS,live.bits(60.)),(P.BUFFERS,0x270000)]:poke(r.state,a,k)
# Follow one sustained voice without resetting the runner between frames.
v[8]=v[16]=1;v[9]=v[17]=87
previous=None
for b,ph in enumerate([0,64,64,64,64,64,0,0,0,0,0,127,0,64,0]):
 trig=int(b in (0,13,14))
 v[45]=ph
 v[46]=v[47]=ph
 h.mem.w.clear();h.set_mnm(6,[]);h._half(2,60<<8)
 for i,(slot,*_) in enumerate(params):h._half(M.frame_offset(slot),packed(i,v))
 for a,k in h.mem.w.items():poke(r.state,a,k)
 r.state.pc_sw=dsp.PERC_SW
 # This isolated runner starts after the clock stub. Supply consecutive frame numbers.
 poke(r.state,guard.BLOCKS,b+1)
 poke(r.state,P.TRIG_WORD,trig<<16);poke(r.state,P.TRIG_WORD+4,0)
 status,pc,count=fx.run(r,100000,fx.Fixups(),[dsp.PING_SW])
 assert status=='stop'
 def f(a):return struct.unpack('<f',struct.pack('<I',word(r.state,a)))[0]
 audio=[f(0x270000+4*k) for k in range(32)]
 peak=max(map(abs,audio))
 state=dsp.MNM_RENDER_DM+512
 applied=[f(state+4*(44+i)) for i in range(4)]
 expected=[0,16,32,48,64,64,48,32,16,0,0,127,0,64,0][b]/128
 assert applied==[0,expected,expected,expected],(b,applied)
 assert (peak<.00001)==(b in (5,13)),(b,peak)
 if not trig:
  assert max(abs(x-y) for x,y in zip([previous]+audio,audio))<.035
 previous=audio[-1]
 print('block',b,'target',ph,'trig',trig,'end',applied[1]*360,'peak',peak,flush=True)
