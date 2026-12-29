"""Transport from booted ColdFire. Use a synthetic note on each of the physical voices."""
from engines import *
import dsp97 as d
import struct
raw=(y/'route97.bin').read_bytes()
assert len(raw)==32*2688
c=tool(105)
taps={}
def observe(s,ins):
 if s.pc in (d.PC,z.FILTER):taps[s.pc]=allout(c)[1]
c.s.on_insn=observe
c.s.on_insn_pcs={d.PC,z.FILTER}
for b in range(32):
 source=sf.swap16(raw[b*2688:(b+1)*2688])
 frame=make(b,types,0);n=[0,16,8,0][b//8]
 for t in range(16):
  off=FR.slot_offset(t,65)
  frame.param(t,65,struct.unpack_from('<H',source,off)[0])
 taps.clear();c.block(frame.to_bytes())
 for t in range(16):
  active=c.s.mem.r(track(t,15))
  before=taps[d.PC][t];after=taps[z.FILTER][t]
  if t<n:
   mix=(127-5*t)/127
   assert abs(struct.unpack('<f',struct.pack('<I',active))[0]-mix)<1.e-6,(b,t,hex(active))
   assert before!=after,(b,t)
  else:assert not active and before==after
print('Booted CF controls into 32 SHARC frames, simulated notes on all machines: mix and bypass immediate on 0/16/8/0 voices PASS')
