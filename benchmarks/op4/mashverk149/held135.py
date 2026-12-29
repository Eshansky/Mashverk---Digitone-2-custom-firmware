"""Voice idling regression. Each BUS listens to T1, including the last voice."""
from bench135 import *
import hashlib
print(hashlib.sha256(local127.dsp).hexdigest())
from dnfw.perc import program as pp
def test():
 x=setup135(); previous=0
 for b in range(930):
  f=e.frame(b,n=16,note=57)
  f.header(FR.MACHINE,0,18)
  for s,v in zip(ly.slots,ly.initial):f.param(0,s,int(v*256))
  f.header(FR.LEVEL,0,0)
  for t in range(1,16):
   f.header(FR.MACHINE,t,19)
   f.param(t,32,0);f.param(t,43,127<<8)
   f.param(t,85,0)
   if t==7:
    f.param(t,91,0);f.param(t,82,0);f.param(t,83,0)
  if b==1:
   f.put(34,0xfffe);f.put(38,0xfffe)
  if b==500:f.put(34,1);f.put(38,1)
  if b==620:f.put(36,0xfffe)
  f.put(216,14400);f.put(2646,65535);f.put(2686,65535)
  setup(f,b)
  for j in range(16):f.put(2650+2*j,j)
  cost=x.go(f.to_bytes())
  assert not x.r(G.SKIPMASK) and not x.r(G.BLOWN_COUNT)
  if b in (5,65,120,255,499,517,583,621,750,929):
   masks=x.r(MAP+4)
   rests=[x.r(pp.MNM_SCRATCH+pp.RESTS_OFF+4*i) for i in range(16)]
   levels=np.max(abs(floats(x,0x258f68,16*64).reshape(16,64)),axis=1)
   print(b,hex(masks),rests,'levels',np.round(levels[[0,1,7,15]],7),flush=True)
   if b==499:
    assert masks==0xff7e and max(levels)<1.e-8
   if b==583:assert min(levels[t]for t in range(1,16) if t!=7)>0.001 and levels[7]==0
   if b==929:assert masks==0 and min(rests[1:])>=64
 print('PASS late source after silence, sustained ADSR and idle after release, AHD at rest, no skips')
test()
