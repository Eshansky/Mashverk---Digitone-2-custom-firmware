from bench135 import *
from sharc114 import capture
from dnfw.sampler import machines as SM
from hashlib import sha256
from pathlib import Path
from dnfw.firmware.load import load
p=Path(__file__).parent
assert load((p/'stage/DN2-HW143-OS1.11.syx').read_bytes()).container.find(7).unpack()==local127.dsp
print('DSP',sha256(local127.dsp).hexdigest())
def run(n,mode):
 x=setup135();cap=capture(x.x)
 values=[79,64,80,64,0,64,14,127]
 loads=[];audio=[];stats=[]
 for j in range(128):
  f=e.frame(j,n=n,note=57,trig=False)
  for t in range(n):
   f.header(148,t,18);f.header(116,t,43<<8);f.header(2,t,(41+t)<<8)
   for k,(s,v) in enumerate(zip(ly.slots,ly.initial)):
    f.param(t,s,int(256*{3:0,2:(32+t)%128,11:127,5:83,6:51,7:9,15:0,17:60}.get(k,v)))
   f.param(t,89,((t*27+12)%128)<<8)
   tag=0 if not mode else 0x5080
   if mode==2:tag=[0x5000,0x5080,0x6000,0x5080,0x6080,0x7000,0x4000,0x5080][(j//16+t)%8]
   if j in (3,44,97):f.trigger(t,masks=(34,38))
   if j in (39,88,119):f.trigger(t,masks=(36,40))
   if tag:
    v=values[(j+7)%8]
    if mode==3:v=127 if t%2==0 else 0
    if mode==4:v=0 if j%8==0 else v
    f.put(298+146*t,tag|((j%8)<<9)|v)
  setup(f,j)
  for t in range(16):f.put(2650+2*t,t)
  loads.append(x.go(f.to_bytes())*.00015)
  assert not (x.r(G.SKIPMASK)|x.r(G.BLOWN_COUNT)|x.r(SM.LINK_BUF+4*17)),(j,t,loads[-1])
  a=np.asarray(cap.pop());audio.append(a)
  if mode==1 and j>30:stats.append(np.array([floats(x,0x200de000+256*t+22*4,1)[0] for t in range(n)]))
 assert np.isfinite(audio).all() and np.max(np.abs(audio))>0
 if stats:assert np.max(stats)>0 and (n<2 or np.max(np.ptp(stats,axis=1))>.01)
 print(n,'CYCLE voices, mode',mode,'avg',round(np.mean(loads[20:]),3),'max',round(max(loads),3),'skips 0','peak',np.max(abs(np.array(audio))),flush=True)
 return np.stack(audio)
a=run(1,0);b=run(1,1);assert not np.array_equal(a,b)
a=run(16,0);b=run(16,1);assert not np.array_equal(a,b)
assert np.array_equal(a,run(16,4))
run(16,2);run(16,3)
print('PASS 1/16 CYCLE, independent COMP states, MIX 0, extrema, switching effects')
