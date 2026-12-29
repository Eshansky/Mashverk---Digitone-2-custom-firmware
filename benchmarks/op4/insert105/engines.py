from lab97 import *
import numpy as np
import struct
src=(y.parent/'insert-lab/slots.py').read_text()
exec(src[src.index('import numpy as np'):src.index('def transport()')])
def tool(which):
 if which==105:return sf.Frame(image,y/'c-105-main.snap.gz',cls=simc.CSim)
 return sf.Frame(sf.image_from_sec7(load(Path('../builds/HW96/DN2-HW96-OS1.11.syx').read_bytes()).container.find(7).unpack()),y/'c-96-main.snap.gz',cls=simc.CSim)
def track(t,b):return 0x200d3200+t*64+b*4
def example():
 ps=[0]*16
 a,b,c=tool(96),tool(105),tool(105)
 import dsp97 as d
 hits=set();taps={};prior=0
 def observe(s,ins):
  if s.pc in [d.PC,z.FILTER]:taps[s.pc]=allout(c)[1]
 c.s.on_insn=observe;c.s.on_insn_pcs={d.PC,z.FILTER}
 for i in range(44):
  frame=make(i,types,0)
  if i==1:frame.trigger(15,masks=(34,38,40))
  raw=frame.to_bytes()
  a.block(raw);b.block(raw)
  exp,actual=allout(a),allout(b)
  assert exp==actual,('bypass',i)
  if 0<=i<22:
   mask=0x5555
  elif i<36:mask=0xaaaa
  else:mask=0
  for t in range(16):
   if mask&(1<<t):frame.param(t,65,0xff00|((50+t*5)%127))
  taps.clear();c.block(frame.to_bytes());wet=allout(c)
  for t in range(16):
   aa=actual[1][t];ww=wet[1][t]
   assert np.isfinite(as_float(ww)).all()
   if not mask&(1<<t):
    assert taps[d.PC][t]==taps[z.FILTER][t],('disabled still processed',i,t)
    if not prior&(1<<t):assert aa==ww,('cross voice',i,t)
    elif t==0 and i in (22,23,30,43):
     print('After bypass, block',i,'insert input=output, delta at end of voice vs always dry',float(max(abs(as_float(aa)-as_float(ww)))))
    assert c.s.mem.r(track(t,15))==0
   elif taps[d.PC][t]!=taps[z.FILTER][t]:hits.add(types[t])
  prior |= mask
 assert len(hits)==14,hits
 print('14 machines: 44 block pairs bit exact bypass vs HW96, alternate active voices, release, isolated voices, finite PASS',sorted(hits))
if __name__=='__main__':example()
