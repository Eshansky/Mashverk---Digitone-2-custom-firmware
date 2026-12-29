from profile143 import *
from synth143 import tables,LUT
import struct
ct=0
for t in (20,21):
 a=Run(Old);b=Run(local127)
 lut=tables()
 assert all(b.r(LUT+4*i)==n[0] for i,n in enumerate(struct.iter_unpack('<I',lut)))
 print('L1 verified after cold start')
 for j in range(44):
  f=packet143(t,j,1)
  costs=[]
  for x in [a,b]:x.go(f);costs.append(measure(x))
  for base,n in ((0x257ee8,64),(b.r(C['sbase'])+4*14,16),(0x200ee000+32*(j%16)*4,32)):
   for h in range(base,base+4*n,4):
    assert a.r(h)==b.r(h),(t,j,hex(h),hex(a.r(h)),hex(b.r(h)))
  assert not b.r(G.SKIPMASK)
  ct+=1
 print('identical',t,ct,*costs)
 profile(local127,t)
