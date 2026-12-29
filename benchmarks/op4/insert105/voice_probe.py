"""Capture one isolated note per lane just before the insert, no external input."""
from engines import *
import dsp97 as d
c=tool(105)
hits=[]
def capture(s,ins):
 if s.pc==d.PC:
  hits.append(np.array([as_float(block(c,s.mem.r(P.BUFFERS+4*i))) for i in range(16)]))
c.s.on_insn=capture;c.s.on_insn_pcs={d.PC}
for i in range(2100):
 f=make(i,types,0)
 for t,kind in enumerate(types):
  f.header(FR.FILTER,t,0)
  f.header(FR.NOTE,t,48<<8)
  if kind==1:f.param(t,64,0)
  if kind==12:
   for k,v in [(35,42),(36,101),(45,91),(50,18)]:f.param(t,k,v<<8)
 c.block(f.to_bytes())
X=np.concatenate(hits,axis=1)
assert np.isfinite(X).all() and len(hits)==2100
np.save(y/'dry-voice105.npy',X)
for i,kind in enumerate(types):
 x=X[i].astype(float)
 p=np.abs(np.fft.rfft(x[:24000]*np.hanning(24000)))**2
 print(i,kind, 'peak',round(float(abs(x).max()),4),'tail',round(float(abs(x[-1000:]).max()),4),'fundamental',p.argmax()*2,'bright',round(float(p[1000:].sum()/max(p.sum(),1e-12)),3))
