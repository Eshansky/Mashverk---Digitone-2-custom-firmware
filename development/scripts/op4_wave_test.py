from op4_test import *
v=bytearray(patch)
v[0]=7;v[3]=0;v[7]=0;v[4]=64
for j in range(4):
 v[8+j*8:16+j*8]=bytes([1,87,64,127 if not j else 0,0,0,127,0])
v[40:48]=bytes(8)
seen=set()
for k in range(10):
 v[40]=k
 x,s=play(mem,v,2)
 assert tuple(x) not in seen and any(x)
 seen.add(tuple(x))
 print(k,round(min(x),4),round(max(x),4),s,flush=True)
v[40]=0
for j in range(4):
 v[11]=0;v[11+j*8]=127;v[44+j]=32
 x,s=play(mem,v,1)
 assert abs(x[0]-.25)<.001,(j,x[0])
 v[44+j]=0;v[11+j*8]=0
 print('quarter turn',j,x[0],flush=True)
