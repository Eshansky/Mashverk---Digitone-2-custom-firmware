from op4_route_frame import *
import sys
alg=int(sys.argv[1])
v=bytearray(patch)
v[0]=alg-1;v[1]=0;v[4]=64;v[7]=2
for i in range(4):
 v[8+8*i:16+8*i]=bytes([0,3+4*i,64,100,0,85,127,64])
for depth in (80,0):
 v[5]=depth
 x=run(v)
 for i in range(4):
  w=v.copy();w[40+i]=2
  y=run(w)
  delta=max(abs(a-b) for a,b in zip(x,y))
  print(alg,'FMAM',depth,'SIN -> SAW','ABCD'[i],round(delta,7),flush=True)
  assert (delta>.0001)==bool(depth or {1:1,5:5,6:7,8:15}[alg]&(1<<i))
