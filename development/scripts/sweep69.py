"""Modulate both EQ sections and switch to LPG and back in the running SHARC filter."""
from ana_test import *
import lpg_dsp as F
import random
rng=random.Random(606)
track=15
r=sharc_run.Runner(mem,F.SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
st=r.state
ptr=0x270000
poke(st,P.BUFFERS+4*track,ptr)
for b in range(240):
 h.mem.w.clear()
 ft=6 if 120<=b<144 else 7
 h._half(180+2*track,ft)
 for j,k in enumerate((67,68,66,69,72,71,74,73)):
  if b<100:v=rng.randrange(128)
  elif b<144:v=127 if j%2 or b%2 else 0
  elif b<151:v=0
  elif b<175:v=127
  else:v=0
  h._half(M.frame_offset(k)+146*track,v<<8)
 for a,v in h.mem.w.items():poke(st,a,v)
 st.pc_sw=F.SW
 inp=[.45*math.sin(.093*(j+b*32))+.25*math.sin(.77*(j+b*32)) for j in range(32)]
 for j,v in enumerate(inp):poke(st,ptr+4*j,live.bits(v))
 poke(st,P.TRIG_WORD,65536<<track if b==120 else 0)
 status,pc,count=fx.run(r,25000,fx.Fixups(),[dsp.SMP_SW])
 assert status=='stop',(status,pc,count)
 vals=[word(st,ptr+j*4) or 0 for j in range(32)]
 y=[struct.unpack('<f',struct.pack('<I',w))[0] for w in vals]
 assert all(math.isfinite(z) and abs(z)<=1 for z in y),b
 if 144<=b<151 or b>225:assert vals==list(map(live.bits,inp)),b
print('240 frames, LPG switch and neutral bypass PASS')
