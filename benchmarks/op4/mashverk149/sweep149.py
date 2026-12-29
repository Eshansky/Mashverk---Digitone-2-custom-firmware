"""Exercise full frame, two processors, input vs filtered output at both BASE placements."""
from scene148 import *
from candidate129 import syx
assert file==syx
for post in (0,1):
 def knob(j):
  for k,v in [(65,64),(76,1 if j<20 else (j-20)//2 if j<276 else (531-j)//2 if j<532 else 0),(77,127),(78,post)]:
   half(snd(1)+20+2*k,v<<8)
  return 0,(0,0,0,0)
 a,z,c=run(1,0,frames=560,ctl=knob)
 for l,h in [(6,20),(20,40),(276,320),(415,490),(540,560)]:
  assert abs(a[l:h,2]).max()>1e-6 and abs(a[l:h,6]).max()>1e-6,(l,h)
 assert abs(a[540:,0]-a[540:,2]).max()<1e-6
 assert np.max(abs(a[:,2]))<.12 and np.max(abs(a[:,6]))<.24
 if not post:ref=a
 else: assert np.array_equal(ref,a)
 print('BASE 1 at start, 0 -> 127 -> 0, POST',post,'resume exact after sweep. peak',c.max())
def stress(j):
 for t in range(1,5):
  for k,v in [(65,[64,1,127,0][t-1]),(76,((j*31+t*23)%128 if j<208 else 0)),(77,(j*3+t*3)%128 if j<208 else 127),(78,t%2)]:
   half(snd(t)+20+k*2,v<<8)
 return (31,(44,63,127,127))
a,z,c=run(4,31,n=16,frames=256,ctl=stress)
assert abs(a[220:,0]-a[220:,2]).max()<1e-6 and abs(a[220:,6]).max()>1e-5
assert c.max()<95
print('16 CYCLE + 4 BUS simultaneous BASE/WIDTH, opposite spread, PERFORM. mean',c[32:208].mean(),'peak',c.max(),'skips 0')
print('Sweep PASS')
