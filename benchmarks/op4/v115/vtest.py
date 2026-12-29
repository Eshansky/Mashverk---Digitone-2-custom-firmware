from ab115 import *
from panels115 import init
from meter114 import meter,cm
from dnfw.perc import machines as M
def packet(t,b,n=1,params=None,note=57,fx=None):
 f=e.frame(b,n=n,note=note)
 for j in range(n):
  k=t[j] if type(t)==list else t
  f.header(FR.MACHINE,j,k)
  v=params if params is not None else init[k-16]
  for s,x in zip(e.dr.slots[:16],v):f.param(j,s,int(x*256))
  if fx:
   ix=(b+7)%8
   f.put(298+146*j,0x5000|(b%8)<<9|fx[ix])
 return setup(f,b).to_bytes()
def cycles(r):return r[0]+.9*(4*r[-1]+10*r[-2])
def render(x,t,b,n=1,**kw):
 raw=packet(t,b,n,**kw)
 res=meter(x,raw)
 assert not x.s.pcstk and not x.s.loopstk
 f=np.stack([e.as_float(a) for a in e.allout(x)[1]])
 assert np.isfinite(f).all()
 return f,cycles(res),x.s.mem.r(G.SKIPMASK)
if __name__=='__main__':
 for t in (16,17):
  x=new115(cm.CSim);pcm=[];cost=[]
  for b in range(120):
   f,c,skip=render(x,t,b)
   if b in [1,2,10,70]:print(t,b,c,skip,abs(f).max(),e.as_float([x.s.mem.r(e.C['lev'])]),hex(x.s.mem.r(e.C['mnm'])))
   pcm.extend(f[0]);cost.append(c)
  freq=np.argmax(abs(np.fft.rfft(np.hanning(len(pcm))*pcm,48000)))
  print(t,'peak',max(map(abs,pcm)),'rms',np.std(pcm),'freq',freq,'cost',np.mean(cost),max(cost),flush=True)
