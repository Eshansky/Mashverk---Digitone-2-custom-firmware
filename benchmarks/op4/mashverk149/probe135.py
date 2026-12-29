from notes131 import *
import inspect,loc115 as loc,struct
from dnfw.perc import costs as cc
print(cc.MNM_BASE,cc.WORDS,FR.__file__)
print(inspect.getsource(loc.asm))
print('slots',[(k,v)for k,v in vars(FR).items() if type(v)==int and k.isupper()][:28])
x=new();put(x,0,tone())
for b in range(52):
 f=e.frame(b,n=1,note=57);f.header(FR.MACHINE,0,18)
 for s,v in zip(ly.slots,ly.initial):f.param(0,s,v*256)
 for t in range(16):f.put(84+2*t,t)
 f.put(2646,65535);f.put(2686,65535)
 meter(x,setup(f,b).to_bytes())
 if b in (9,51):
  m=x.s.mem
  for start,n in [(0x257898,8),(0x25c48c,30),(0x257ea8,16)]:
   print(hex(start),[hex(m.r(start+4*k))for k in range(n)])
  for start in [m.r(0x257ea8),0x257ee8,0x258f68,0x259f68,0x268438]:
   print(hex(start),[round(float(np.max(abs(e.as_float([m.r(start+128*j+4*i) for i in range(32)])))),7)for j in range(2 if start==0x268438 else 4)])
