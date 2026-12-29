"""Compare stereo BUS, detector, voice-occupancy bits and MAIN using the two packed DSP images."""
from bench135 import *
from sharc114 import capture
from dnfw.sampler import machines as SM
from dnfw.firmware.load import load
import hashlib
class Old:
 p=p.parent/'wt137r'
 dsp=(p/'final7.bin').read_bytes()
for ver,fw in [(137,Old),(143,local127)]:
 assert load((fw.p/f'stage/DN2-HW{ver}-OS1.11.syx').read_bytes()).container.find(7).unpack()==fw.dsp
 print(ver,hashlib.sha256(fw.dsp).hexdigest())
def compare(n,fx=0):
 xs=[Run(im) for im in (Old,local127)]
 caps=[capture(x.x)for x in xs]
 for x in xs:
  put(x.x,0,np.random.default_rng(127).integers(-32512,32513,size=2048*4,dtype='i2'))
  put(x.x,127,tone())
 totals=[];nonzero=np.zeros(2)
 for j in range(144):
  f=e.frame(j,n=n+2,note=57,trig=False)
  for h in range(n+2):
   f.header(148,h,18 if h<n else 19);f.header(116,h,68<<8)
   if h<n:
    f.header(2,h,(42+h)<<8)
    vals={3:127 if h%3==2 else 0,2:((j*3+h*17)%128),5:67,6:42,7:11,11:127,9:78,10:53,15:1,17:88}
    f.param(h,41,0)  # Legacy octave register had a separate physical slot.
    for k,(s,v) in enumerate(zip(ly.slots,ly.initial)):f.param(h,s,int(256*vals.get(k,v)))
    f.param(h,89,((h*23+3*j)%128)<<8)
   else:
    f.param(h,32,0);f.param(h,40,(h-n)<<14);f.param(h,43,((j+103)%128)<<8)
    f.param(h,89,(127 if h-n else 0)<<8)
    if fx:f.put(298+146*h,fx|((j%8)<<9)|[65,37,78,27,68,56,37,90][(j+7)%8])
   if j in [2,43,94]:f.trigger(h,masks=(34,38))
   if h<n and j in [39,88,131]:f.trigger(h,masks=(36,40))
  f.put(44,1);setup(f,j)
  for h in range(16):f.put(2650+2*h,0 if h<n else 1 if h<n+2 else h)
  data=f.to_bytes()
  cost=[];result=[]
  for x,cap in zip(xs,caps):
   if x is xs[1]:
    # The legacy default SUB pitch was -12. Match it explicitly on the new oscillator.
    for k in range(n):f.param(k,ly.slots[16],52<<8)
    data=f.to_bytes()
   cost.append(x.go(data)*.00015)
   pkt=[x.r(SM.LINK_BUF+4*i) for i in range(1,18)]
   assert not (x.r(G.SKIPMASK)|x.r(G.BLOWN_COUNT)|pkt[16]),(j,pkt[16])
   st=floats(x,0x258f68+256,64)
   assert np.isfinite(st).all()
   nonzero+=np.max(np.abs(st.reshape(2,32)),axis=1)
   result.append((st.tobytes(),cap.pop().tobytes(),pkt))
  assert result[0]==result[1],(n,j,[a==b for a,b in zip(*result)])
  totals.append(cost)
 rates=np.array(totals)
 assert np.all(nonzero>0)
 print('CYCLE',n,'FX',fx,'HW137/138 mean',rates[24:].mean(axis=0).round(4),'peak',rates.max(axis=0).round(4),'saves',np.mean(rates[:,0]-rates[:,1]),flush=True)
for n,m in [(2,0x5000),(2,0x4000),(2,0x6080),(2,0x7000)]:compare(n,m)
print('PASS 576 blocks stereo BUS, all widths, main, 16 meters and activity exact')
