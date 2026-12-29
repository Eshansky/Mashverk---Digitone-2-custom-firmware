"""Drive the assembled per-voice effect directly at its entry with a single impulse."""
from bench115 import *
from dnfw.perc import program as P
from dnfw.waverider import dsp as D
import struct
wp=D.L2_SW+(0x200a8000-D.L2_LOAD)//2
ep=0xbed4be
def impulse(parameters,n=320):
 x=new();y=[];hits=0
 def tap(s,ins):
  nonlocal hits
  a=s.mem.r(P.BUFFERS)
  if s.pc==wp:
   for i in range(32):s.mem.w(a+i*4,0x3f800000 if hits==3 and not i else 0)
   hits+=1
  elif hits>=4:y.extend(e.as_float([s.mem.r(a+i*4)for i in range(32)]))
 x.s.on_insn=tap;x.s.on_insn_pcs={wp,ep}
 for b in range(n):
  x.block(packet(16,b,1,fx=parameters))
  assert not x.s.mem.r(G.SKIPMASK)
 assert hits>=n-10 and (hits-3)*32==len(y),(hits,len(y))
 y=np.array(y,np.float64)
 out=abs(np.fft.rfft(y))
 print('stg',parameters[2],parameters[6],'energy',round(np.dot(y,y),7),'peak error dB',round(max(abs(20*np.log10(out))),5),'first',y[:3],flush=True)
 assert np.isfinite(y).all() and abs(np.dot(y,y)-1)<.001 and max(abs(20*np.log10(out)))<.12
 return y
dry=impulse([45,55,0,127,76,78,0,127],32)
assert dry[0]==1.0 and not dry[1:].any()
a=impulse([45,55,127,127,76,78,127,127])
b=impulse([41,95,127,127,89,77,127,127])
assert np.linalg.norm(a-b)>.1
print('Normalized phase cascade impulse response PASS')
