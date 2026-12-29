from live136 import *
from profile143 import Old
from dnfw.firmware.load import load
assert load(next((y/'stage').glob('*.syx')).read_bytes()).container.find(7).unpack()==b.local127.dsp
setup136();tables()
xs=[b.Run(q) for q in (Old,b.local127)]
for x in xs:b.put(x.x,0,np.r_[b.tone(),-b.tone()])
track=[1,1,10,5,15,3,4,9]; cost=[[],[]]; meters=[];sent=[];pending=[0]*16
put(SH+64,1,18)
def packet(x):return [x.r(SM.LINK_BUF+4*i) for i in range(64)]
for j in range(152):
 f=b.e.frame(j,n=len(track),note=57,trig=False)
 for l,t in enumerate(track):
  f.header(148,l,18);f.header(116,l,60<<8)
  for slot,z in zip(b.ly.slots,b.ly.initial):f.param(l,slot,int(z*256))
  if j in (1,72):f.trigger(l,masks=(34,38))
  v=[127 if l in (1,2) else 0,0 if l==3 else 127,0,0,0,0 if l==5 else 127,0,0 if l==6 else 127]
  if l!=7 and j<110:f.put(298+146*l,0x5080|((j%8)<<9)|v[(j+7)%8])
 b.setup(f,j)
 for k,t in enumerate(track):f.put(2650+2*k,t)
 msg=f.to_bytes()
 for k,x in enumerate(xs):cost[k].append(x.go(msg)*.00015);assert not x.r(b.G.SKIPMASK) and not x.r(b.G.BLOWN_COUNT)
 old,x=xs;pk=packet(x);prev=packet(old)
 assert b.floats(x,0x257ee8,16*64).tobytes()==b.floats(old,0x257ee8,16*64).tobytes(),j
 assert prev[:18]==pk[:18] and prev[19:24]==pk[19:24] and prev[56]==pk[56] and pk[61:63]==[0,0],(j,prev,pk)
 if pk[0]!=SM.POS_MAGIC:continue
 # Units 24..55 contain rotating live cost snapshots. Cycles differ by design.
 assert 0<=pk[23]<5 and len(pk[24:56])==32
 assert ((sum(pk[:63])+0x1d0f)&65535)==pk[63],(j,pk)
 current=[(pk[57+t//4]>>(t%4*4))&15 for t in range(16)]
 if rx(x,j):
  m=[(rd(SH+96+4*(t//4))>>(t%4*4))&15 for t in range(16)]
  # The CPU reads the completed (previous) TDM half while the DSP fills the next.
  assert m==pending,(j,m,pending)
  meters.append(m);sent.append(j)
 pending=current
 if j in (18,45,75,105,124,151):
  print(j,'telemetry',pk[57:61],'latest',meters[-1:] or None,'GR',np.round([b.floats(x,0x200de000+256*l+88,1)[0] for l in range(len(track))],4),'meter',rd(SH+120))
print('one block latency, sent',len(sent),'cost before and after',np.mean(cost,1))
assert len(sent)>=140
z=np.array(meters)
assert z[-1].max()==0
assert z[40:100,1].max()>0 and z[40:100,15].max()>0
assert np.max(z[40:100,[0,3,4,5,9,10]])==0
print('PASS polyphonic meter via stereo TDM left/right alignment, no cross-track, transparent audio, MIX/RNG/RAT controls, bypass and checksum')
