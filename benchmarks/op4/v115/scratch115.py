from ab115 import *
x=new115()
y=new114()
for a in [0x2e5260,0x2e5300,0x200ac908,0x200e9000]:
 for m in (x,y):
  n=1232 if a==0x200ac908 else 32
  start=0x80459388 if m==y and n==1232 else a
  print(hex(start),[(i,hex(m.s.mem.r(start+4*i))) for i in range(n) if m.s.mem.r(start+4*i)][:7])
print('init diff',[(i,hex(x.s.mem.r(0x200ac908+4*i)),hex(y.s.mem.r(0x80459388+4*i)))for i in range(1232) if x.s.mem.r(0x200ac908+4*i)!=y.s.mem.r(0x80459388+4*i)][:18])
