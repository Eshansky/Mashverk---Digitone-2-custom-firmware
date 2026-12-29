from pathlib import Path
exec(Path(__file__).with_name('feedback141.py').read_text().split('for n in (1,16):')[0])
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
   if t==18:
    for a,v in zip(ly.slots,[63,105,(j+lane)%128,0,0,125,103,j%12,75,92,119,127,4,92,122,(j+4)%12,64,115,127,86,105,84,105,4]):f.param(lane,a,int(v*256))
   elif t==6:
    for a,v in dense(t,j,lane).items():f.param(lane,a,v)
   else:
    for a,v in zip(dr.slots+[25,64],[64,51,72,30,64,64,47,106]+[127]*8+[(j*7)%128,75]):f.param(lane,a,v<<8)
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
proto=make(.8,8000)
for t,n in [(18,16),(6,13),(17,16)]:
 batch(local127,t,n);batch(proto,t,n)
print('PASS stacked ACID LP, SPRD, retriggers, Wavefold and separate prototype')
