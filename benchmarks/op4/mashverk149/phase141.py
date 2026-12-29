from bench135 import *
from dnfw.perc import live
from timed117 import trace
from hashlib import sha256
import drum_layout as dr
C=live.layout(sin=0).C
print(sha256(local127.dsp).hexdigest())
def run(t,ctrl,n=1,frames=32):
 x=setup135();costs=[];ph=[];signal=[];peak=0;maxmiss=0
 for j in range(frames):
  b=ctrl(j) if callable(ctrl) else ctrl
  f=e.frame(j,n=n,note=57,trig=False)
  for lane in range(n):
   f.header(FR.MACHINE,lane,t)
   if t==17:
    for idx,(slot,v) in enumerate(zip(dr.slots+[25,64],[64,51,72,0,64,64,0,106]+[127]*8+[64,0])):f.param(lane,slot,int(b.get(idx,v)*256))
   if t==18:
    for idx,(slot,v) in enumerate(zip(ly.slots,ly.initial)):f.param(lane,slot,int(b.get(idx,v)*256))
   if j==1:f.trigger(lane,masks=(34,38))
  costs.append(x.go(setup(f,j).to_bytes())*.00015)
  a=x.r(C['sbase']);ph.append([x.r(a+4*h)for h in range(14,30)])
  signal.append(floats(x,0x257ee8,64*n))
  assert not x.r(G.BLOWN_COUNT) and not x.r(G.SKIPMASK) and not x.r(G.SKIPS)
  if sum(i==0xbe8554 for i,_ in trace())==n:peak=max(peak,max(measure(x)))
 sig=np.array(signal)
 assert np.isfinite(sig).all()
 print('id',t,n,'mean/max',round(np.mean(costs[8:]),3),round(max(costs),3),'SKIPS',x.r(G.SKIPS),'peak',peak,'audio',np.max(abs(sig)),flush=True)
 return np.array(ph),sig
if __name__=='__main__':
 for m in (0,127):
  a,s=run(18,{1:0,8:71,9:94,18:m})
  print('sample phases',a[5:12,[0,6]].tolist())
  a,s=run(17,{16:64 if not m else 127,17:m})
  print('spectral delta',(a[15,:8]-a[14,:8])%2**32*48000/2**32,'lev',a[15,8:])
 run(7,{})
