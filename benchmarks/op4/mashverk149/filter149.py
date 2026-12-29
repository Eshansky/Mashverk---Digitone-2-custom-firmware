from scene148 import *
from candidate129 import syx
from testcf145 import hit
assert syx==file
def setparam(t,k,v):
 half(snd(t)+20+2*k,v<<8)
def combined(j):
 if j==0:
  for t in range(1,5):
   for k,v in [(81,0),(82,127),(84,127),(85,0),(90,110),(65,64),(76,1),(77,127),(78,t%2)]:setparam(t,k,v)
   half(pat+1701*t,0x7801);half(pat+1701*t+16,0x381)
   half(pat+76368+256*t+16,t)
   u.mem_write(pat+27216+6*t,bytes([t,8,60,100,16,0]))
  for _ in range(48):call(rcv['twin_poll'],0)
  assert rd(SH+52)==30
 for t in range(1,5):
  if j in (35,127): hit(t,length=120,full=True)
  if j==57: hit(t,flags=0x7801,locks=[(76,82<<8),(77,37<<8),(65,t*29<<8)],full=True)
  if j==88: hit(t,flags=0x7801,locks=[(90,0)],full=True)
  if j>=128:setparam(t,76,(196-j)*2 if 134<=j<196 else 1)
 if j in (58,128):
  desc=[rd(CTRL+8+96*k+9*4) for k in range(4)]
  assert [v>>8 for v in desc]==[82 if j==58 else 1]*4,desc
  print('resolved BASE',j,desc)
 return 31,(-18,63,127,127)
a,z,c=run(4,31,frames=215,n=4,ctl=combined)
for start,end,active in ((15,33,0),(40,56,1),(65,85,1),(101,121,0),(155,203,1)):
 assert bool(abs(a[start:end,2]).max()>0)==bool(active)
print('4 GATED BUS BASE/WIDTH locks, close, new note, reset PASS')
for fl in range(11):
 def turn(j):
  if j==0:
   u.mem_write(snd(1)+223,bytes([fl]))
   for k,v in ((67,81),(68,48),(66,63),(70,54),(71,70),(72,61),(73,70),(74,77),(69,63)):setparam(1,k,v)
  for k,v in [(65,[64,2,126,0][j//32]),(76,1 if j<12 else j*17%128 if j<92 else 0),(77,127 if j<44 or j>=92 else 36),(78,(j//13)%2)]:setparam(1,k,v)
  return 0,(0,0,0,0)
 a,z,c=run(1,0,frames=115,ctl=turn)
 print('filter',fl,'early / late peaks',np.max(abs(a[8:24,2])),np.max(abs(a[98:,2])))
 assert abs(a[8:24,2]).max()>1e-8 and abs(a[98:,2]).max()>1e-8 and abs(a[:,2]).max()<2 and abs(a[98:,6]).max()>1e-8
print('BASE with all 11 filters PASS')
