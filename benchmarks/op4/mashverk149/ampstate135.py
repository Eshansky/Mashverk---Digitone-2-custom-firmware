from bench135 import *
x=setup135()
for b in range(700):
 f=e.frame(b,n=4,note=57)
 for t in range(4):
  f.header(FR.MACHINE,t,19)
  f.param(t,32,15<<11)
  if t==3 and b==1:f.put(34,7);f.put(38,7)
  if t==1:
   f.param(t,85,0)
   if b==78:f.put(36,2)
  if t==2:
   f.param(t,91,0);f.param(t,82,0);f.param(t,83,20<<8)
 x.go(setup(f,b).to_bytes())
 if b in (0,1,2,10,76,78,79,120,200,690):
  for t in range(4):
   print(b,t,' '.join('%08x'%x.r(0x2547a0+44*t+4*i)for i in range(11)),x.r(0x200a7100+4*t))
