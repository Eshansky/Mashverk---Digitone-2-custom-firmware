from test142 import *
from spread140d import SP
from patches82 import dense
import drum_layout as dr
from timed117 import trace
def tag(k):return 0x80 if k==4 else 0x4000|((k>>1)<<9)|((k&1)<<7)
def batch(fw,t,n):
 x=Run(fw)
 for k in (0,127):put(x.x,k,np.concatenate([tone(),-tone(),tone(),-tone()]))
 costs=[];signal=[];peaks=[];skip=0
 for j in range(128):
  f=e.frame(j,n=n,note=57,trig=False)
  for lane in range(n):
   f.header(FR.MACHINE,lane,t)
   f.header(FR.FILTER,lane,10)
   for a,v in enumerate([32,42,72,64,0,0,127,100,72,1,0,127,0,0]):f.param(lane,66+a,v<<8)
   k=(j+7)%8;f.put(298+146*lane,0x6000|((j%8)<<9)|[96,79,77,117,23,99,12,127][k])
   ctrl=df[t].copy()
   ctrl[0]=64+(j%24)-12
   if t==20:ctrl[6]=127;ctrl[5]=(3*j)%128
   else:ctrl[3]=32*((j//8)%4);ctrl[6]=16*((j//12)%8)
   for a,v in zip(dr.slots,ctrl):f.param(lane,a,v<<8)
   if j in (1,51,67,88,103,114,119,126):f.trigger(lane,masks=(34,38,40))
  setup(f,j)
  if j<2*n and not j%2:f.put(2570,tag(j//2)|127)
  costs.append(x.go(f.to_bytes())*.00015)
  if sum(i==0xbe8554 for i,_ in trace())==n:peaks.extend(measure(x))
  skip|=x.r(G.SKIPMASK)
  assert not x.r(G.BLOWN_COUNT)
  signal.append(floats(x,0x257ee8,64*n))
 assert np.isfinite(signal).all() and np.max(np.abs(signal))>0
 levels=floats(x,SP,64).reshape(16,4)[:n,0]
 print('machine',t,'n',n,'proto',fw!=local127,'SPRD count',np.count_nonzero(levels),'mean, peak, steady peak',np.round([np.mean(costs[35:]),max(costs),max(costs[35:])],3),'voice peak',max(peaks,default=0),'skip',skip,flush=True)
 assert np.all(levels==127/128) and not skip
for t in (20,21):batch(local127,t,16)
print("PASS stacked ACID LP, SPRD, retriggers, WAVEFOLD")
