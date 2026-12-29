"""One simultaneous voice per PHAS mode. Test reset and filter state separately."""
from op4_test import *
from dnfw.perc import guard
r=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
for a,k in h.words.items():poke(r.state,a,k)
poke(r.state,h.L.md.C['fill'],core.Z_N)
for t in range(5):
 poke(r.state,P.NOTE_CELLS+4*t,live.bits(60.))
 poke(r.state,P.BUFFERS+4*t,0x270000+128*t)
def f(a):return struct.unpack('<f',struct.pack('<I',word(r.state,a)))[0]
for b in range(4):
 h.mem.w.clear()
 for t in range(5):
  h.t=t;h.set_mnm(6,[])
  a=M.FRAME+2+2*t
  h.mem.put(a&~3,h.mem.get(a&~3)|(60<<(8+8*(a&2))))
  v=bytearray(patch)
  v[:8]=bytes([0,0,1,t,64,70,64,0])
  for i in range(4):v[8+8*i:16+8*i]=bytes([1,87,64,85,0,0,85,127])
  v[40:44]=bytes([0,1,2,3])
  v[44:48]=bytes([0,0,0,0] if b==0 else [16,8,4,2])
  for i,(slot,*_) in enumerate(params):h._half(M.frame_offset(slot),packed(i,v))
 for a,k in h.mem.w.items():poke(r.state,a,k)
 r.state.pc_sw=dsp.PERC_SW
 poke(r.state,guard.BLOCKS,b+1)
 poke(r.state,P.TRIG_WORD,31<<16 if b in (0,3) else 0)
 poke(r.state,P.TRIG_WORD+4,0)
 status,pc,count=fx.run(r,500000,fx.Fixups(),[dsp.PING_SW])
 assert status=='stop'
 for t in range(5):
  state=dsp.MNM_RENDER_DM+512+224*t
  phases=[f(state+24*i) for i in range(4)]
  assert [word(r.state,state+4*(52+i)) for i in range(4)]==[min(x,b*2) if b<3 else x for x in v[44:48]]
  assert all(math.isfinite(f(0x270000+128*t+4*i)) for i in range(32))
  if b==3:
   print(['ALL','CAR','MOD','FREE','RAND'][t],phases,flush=True)
   if t==4:assert len(set(phases))==4
   else:
    for i,x in enumerate(phases):
     reset=t==0 or (t==1 and i==0) or (t==2 and i!=0)
     assert abs(x-((1 if reset else 4)*32*440/48000)%1)<.00001
