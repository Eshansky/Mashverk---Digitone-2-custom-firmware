"""Same note streams on the old and new SHARC kernels, without simulated clock jitter."""
from op4_test import *
before=load(Path('../builds/OP4-startup-emulator-only.syx').read_bytes()).container.find(7).unpack()
def sequence(image,sweep=False):
 r=sharc_run.Runner(sharcldr.LoadedMemory.from_stream(image),dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 for a,v in h.words.items():poke(r.state,a,v)
 poke(r.state,h.L.md.C['fill'],core.Z_N)
 notes=[60,64,67,71,74]
 slots=[0,1,2,3,4]
 for t,n in zip(slots,notes):
  poke(r.state,P.NOTE_CELLS+4*t,live.bits(float(n)))
  poke(r.state,P.BUFFERS+4*t,0x270000+128*t)
 h.mem.w.clear()
 for b in range(9 if sweep else 5):
  for t in slots:
   h.t=t
   v=bytearray(patch)
   if sweep:
    # Fade CENV while bringing up previously silent operators without retriggering.
    v[1]=100;v[2]=t%4
    if b>=2:v[27]=95;v[35]=84
    if b>=3:v[7]=0
    if b>=7:v[0]=4;v[7]=2
   elif b>=2:
    v[0]=7;v[1]=100;v[2]=3
    for j in range(4):
     v[11+8*j]=90;v[12+8*j]=0;v[40+j]=(t*4+j)%10
   h.set_mnm(6,[])
   a=M.FRAME+2+2*t
   h.mem.put(a&~3,h.mem.get(a&~3) | (notes[t]<<(8+8*(a&2))))
   for i,(slot,*_) in enumerate(params):h._half(M.frame_offset(slot),packed(i,v))
  for a,v in h.mem.w.items():poke(r.state,a,v)
  r.state.pc_sw=dsp.PERC_SW
  poke(r.state,P.TRIG_WORD,31<<16 if b in ((0,) if sweep else (0,2)) else 0)
  poke(r.state,P.TRIG_WORD+4,31 if b==(8 if sweep else 4) else 0)
  status,pc,count=fx.run(r,500000,fx.Fixups(),[dsp.PING_SW])
  assert status=='stop',(status,pc,count)
  pcm=struct.pack('<160I',*(word(r.state,0x270000+4*k) for k in range(160)))
  assert all(map(math.isfinite,struct.unpack('<160f',pcm)))
  assert all(any(pcm[j:j+128]) for j in range(0,640,128))
  yield pcm,count
for b,((a,c),(x,d)) in enumerate(zip(sequence(before),sequence((out/'op4.bin').read_bytes()))):
 assert a==x,(b,c,d)
 print(b,'5 x 32 bit-exact',c,d,flush=True)

for b,((a,c),(x,d)) in enumerate(zip(sequence(before,True),sequence((out/'op4.bin').read_bytes(),True))):
 assert a==x,(b,c,d)
 print(b,'unmute and CENV bit-exact',c,d,flush=True)
