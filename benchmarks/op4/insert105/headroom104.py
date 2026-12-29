"""One SWARMER voice, max boost and bright bias, compare post-insert and main."""
from engines import *
import dsp97 as d
master=sf.swap16((y.parent/'insert102/app-frames.bin').read_bytes()[-2688:])
assert len(master)==2688
for value in (0,54):
 c=tool(105)
 p=[0,0,0,value,127,0,0,127]
 peaks=[]
 def capture(s,ins):
  if s.pc==d.PC or s.pc==z.FILTER:
   blockdata=as_float(block(c,s.mem.r(P.BUFFERS+4*3)))
   peaks.append(float(np.max(np.abs(blockdata))))
 c.s.on_insn=capture;c.s.on_insn_pcs={d.PC,z.FILTER}
 main=[]
 for j in range(450):
  f=make(0,types,0); f.data[2554:]=master[2554:]
  for t in range(16):
   f.header(FR.FILTER,t,0)
   f.header(FR.NOTE,t,48<<8)
   if t!=3:
    f.header(FR.LEVEL,t,0)
    f.param(t,90,0)
  if j==16:f.trigger(3,masks=(34,38,40))
  f.param(3,65,0x4100|((j%8)<<9)|p[(j+7)%8])
  c.block(f.to_bytes())
  main.extend(as_float(allout(c)[2]))
 main=np.array(main)
 assert np.isfinite(main).all() and np.isfinite(peaks).all() and len(peaks)==900
 print('SAT',value,'peak input',max(peaks[::2]),'post insert',max(peaks[1::2]),'main',abs(main).max(), 'main samples >=1',int((abs(main)>=1).sum()))
 assert max(peaks[::2])>.2 and max(peaks[1::2])>.1 and abs(main).max()>0
print('Single SWARMER trigger, 2 x 450 full frames PASS')
