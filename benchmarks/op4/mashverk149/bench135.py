from notes131 import *
import local127
from timed117 import Run,measure
from settings135 import *
def floats(x,a,n=32):return e.as_float([x.r(a+4*i)for i in range(n)])
def setup135():
 x=Run(local127);put(x.x,0,np.concatenate([tone(),-tone()]));put(x.x,127,tone())
 return x
def play(x,b,types,source=0,width=127,fl=0,fx=0,controls={},srclev=100,amp=None,tr=None,srcpan=None):
 f=e.frame(b,n=len(types),note=57)

 for j,k in enumerate(types):
  f.header(FR.MACHINE,j,k)
  if k==18:
   for i,(s,v) in enumerate(zip(ly.slots,ly.initial)): f.param(j,s,int(controls.get(i,v)*256))
   f.header(FR.LEVEL,j,srclev<<8)
   if srcpan is not None:f.param(j,89,srcpan<<8)
  if k==19:
   f.param(j,32,source<<11);f.param(j,43,width<<8)
  if k==19 or 19 not in types:
   if fl:
    f.header(FR.FILTER,j,fl)
    for i,w in enumerate([32,42,72,64,0,0,127,100,72,1,0,127,0,0]):f.param(j,66+i,w<<8)
   if fx:
    fs=[96,99,69,55,23,89,12,127]
    f.put(298+146*j,fx|((b%8)<<9)|fs[(b+7)%8])
   if amp is not None:f.param(j,*amp)
 f.put(216,14400);f.put(2646,65535);f.put(2686,65535)
 setup(f,b)
 for j in range(16):f.put(2650+2*j,tr[j] if tr else j)
 cost=x.go(f.to_bytes());v=measure(x)
 return cost*.00015,v,x.r(G.SKIPMASK)
if __name__=='__main__':
 for types in ([18,19],[19,18],[18,18],[19,19]):
  x=setup135()
  for j in range(24):
   cost,v,skip=play(x,j,types,source=types.index(18) if 18 in types else 0)
   if j in (1,5,22):
    print(types,j,round(cost,1),v,skip,[x.r(MAP+4*i)for i in range(4)], [round(max(abs(floats(x,a))),6) for a in (0x259f68,0x25a068,0x257ee8,0x257f68,0x257fe8,0x258068,x.r(0x257ea8),x.r(0x257eac))])
