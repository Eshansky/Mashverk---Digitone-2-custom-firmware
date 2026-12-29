from bench135 import *
from patches82 import patch82,dense,pitch
from timed117 import scene,P,trace
import hashlib
from pathlib import Path
print('DSP',hashlib.sha256(local127.dsp).hexdigest())
def packet(t,b,n,d):
 if t in (16,17):return scene(t,b,n,'motion' if d else 'dense',False)
 f=e.frame(b,n=n,note=pitch(b),trig=False)
 for j in range(n):
  f.header(FR.MACHINE,j,t)
  if t in range(5,15):
   raw=dense(t,b,j) if d else patch82(t,b*3+j)
   for k,v in raw.items():f.param(j,k,v)
  if t==18:
   for s,v in zip(ly.slots,[63,105,b%128,0,0,125,103,b%12,75,92,119,127,4,92,122,b%12,64,115,127,86,105,84,105,4]):f.param(j,s,int(v*256))
  if b==1 or b>=4 and b%5==0:f.trigger(j,masks=(34,38,40))
 return setup(f,b).to_bytes()
for t in [0,1,2,3,*range(5,19)]:
 if t==7:continue
 for d in (0,1):
  if d and t not in [*range(5,15),16,17]:continue
  x=setup135();costs=[];ps=[];skip=0
  for j in range(64):
   costs.append(x.go(packet(t,j,4,d)))
   ps+=measure(x)
   skip|=x.r(G.SKIPMASK)
   assert np.isfinite(floats(x,0x257ee8,256)).all()
  print('machine',t,'dense',d,'timed',len(ps),'peak',max(ps,default=0),'mean total %.2f peak %.2f'%(np.mean(costs[16:])*100/P,max(costs)*100/P),'skip',skip,flush=True)
print('PASS')
